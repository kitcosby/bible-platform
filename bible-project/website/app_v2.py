#!/usr/bin/env python3
"""Bible translation-builder website — v2 corpus port.

Faithful port of app.py (v1) to the normalized bible_v2.db corpus.
Behavior preserved exactly:
- bible_v2.db opened READ-ONLY (corpus).
- website/app.db holds app_user, translation, other_option (unchanged schema).
- Per-word choices: website/user_data/translation_<id>.choices, 264,217
  bytes, ONE BYTE PER WORD at offset (word_id - 1); the byte is the item
  number of the word's drop-down, rebuilt identically on every call as
  [KJV renderings | Young's-computed renderings | this translation's Other
  options]. word_id values are stable across the v1->v2 migration.
- Routes, forms, redirects, export format, and choice-file format unchanged.

What changed vs app.py:
- Queries read the normalized v2 tables (verses, root_form, morph_patterns/
  morph_segments, strongs_sources, lexicon_* child tables) instead of the
  v1 flat columns and ' | '/' ‖ ' blobs. Child-table row order preserves the
  v1 blob item order, so drop-downs render identically.
- Mount-prefix aware: every link/form/redirect goes through u(), driven by
  the WSGI SCRIPT_NAME (set by PrefixMiddleware from the X-Script-Name
  header Apache sends, or an explicit SCRIPT_NAME). This fixes the /bible
  "Books" link bug the v1 app has live.
- word detail additionally shows the parsed morphology segments and glosses,
  which only exist because of normalization; YLT contexts and found verses
  render from their child tables with resolved verse references.
"""
import html
import os
import base64
import json
import time
import re
import hmac
import secrets
from datetime import timedelta
import psycopg2
import psycopg2.extras
import psycopg2.errors
from flask import Flask, request, redirect, render_template_string, Response, g, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash

BASE = os.path.dirname(os.path.abspath(__file__))
# PostgreSQL databases on the lampy distro (Kit 2026-10-09): the website
# now reads from PG instead of SQLite so it can be administered via the
# Lampy admin tool. BIBLE_DB/APP_DB env vars are kept for override.
PG_HOST = os.environ.get('PG_HOST', '/tmp')
PG_USER = os.environ.get('PG_USER', 'postgres')
BIBLE_DB = os.environ.get('BIBLE_DB', 'bible')
APP_DB = os.environ.get('APP_DB', 'bible_app')
# Optional connection URLs make the corpus and application databases
# independently deployable. Keep these values in the process environment or
# a secret manager; never commit them or log them.
BIBLE_DATABASE_URL = os.environ.get('BIBLE_DATABASE_URL')
BIBLE_APP_DATABASE_URL = os.environ.get('BIBLE_APP_DATABASE_URL')
BIBLE_VARIANT_SEARCH_DATABASE_URL = os.environ.get('BIBLE_VARIANT_SEARCH_DATABASE_URL')
SCHEMA = os.path.join(BASE, 'schema.sql')

app = Flask(__name__)

@app.after_request
def _variant_search_no_store(response):
    # Search responses, including validation and failure responses, must not
    # be retained by browsers, proxies, or service-worker integrations.
    if request.path == '/api/search/variants':
        response.headers['Cache-Control'] = 'no-store'
    return response

# Browser-session defaults. Set BIBLEAPP_COOKIE_SECURE=1 behind HTTPS.
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
    SESSION_COOKIE_SECURE=os.environ.get('BIBLEAPP_COOKIE_SECURE', '0').lower()
        in ('1', 'true', 'yes', 'on'),
    PERMANENT_SESSION_LIFETIME=timedelta(hours=12),
    SESSION_REFRESH_EACH_REQUEST=False,
)


def _load_secret():
    """Flask session secret, generated once and kept next to app.db so
    logins survive restarts."""
    p = os.path.join(os.path.dirname(APP_DB), 'secret.key')
    if os.path.exists(p):
        with open(p, 'rb') as f:
            return f.read()
    key = os.urandom(32)
    try:
        with open(p, 'wb') as f:
            f.write(key)
    except OSError:
        pass
    return key


SESSION_SECRET = os.environ.get('BIBLEAPP_SESSION_SECRET')
if SESSION_SECRET and len(SESSION_SECRET.encode('utf-8')) < 32:
    raise RuntimeError('BIBLEAPP_SESSION_SECRET must be at least 32 bytes')
app.secret_key = SESSION_SECRET or _load_secret()

# ---------------------------------------------------------------- mount prefix
class PrefixMiddleware:
    """Honor the mount point Apache serves us under. Apache sets
    X-Script-Name (RequestHeader set X-Script-Name /bible); explicit
    SCRIPT_NAME env wins when set (local dev / staging)."""
    def __init__(self, wsgi_app):
        self.wsgi_app = wsgi_app
    def __call__(self, environ, start_response):
        prefix = (os.environ.get('SCRIPT_NAME')
                  or environ.get('HTTP_X_SCRIPT_NAME', ''))
        environ['SCRIPT_NAME'] = prefix.rstrip('/')
        return self.wsgi_app(environ, start_response)

app.wsgi_app = PrefixMiddleware(app.wsgi_app)

def u(path):
    """Prefix-aware URL: '/verse/1/1/1' -> '/bible/verse/1/1/1' under /bible."""
    root = (request.script_root or '').rstrip('/')
    return root + path

# ---------------------------------------------------------------- databases
class PGWrapper:
    """Thin wrapper around a psycopg2 connection mimicking the sqlite3
    connection API used throughout the app: .execute() returns a
    RealDictCursor, plus .commit(), .rollback(), .close()."""
    def __init__(self, con):
        self._con = con
    def execute(self, *a, **kw):
        cur = self._con.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        cur.execute(*a, **kw)
        return cur
    def commit(self):
        self._con.commit()
    def rollback(self):
        self._con.rollback()
    def close(self):
        self._con.close()

def bible():
    """Read-only corpus database (PostgreSQL `bible`). Uses RealDictCursor
    so row['col'] access works as before. Kit 2026-10-01's fold_finals is
    now a native PL/pgSQL function in the database."""
    if 'bible' not in g:
        if BIBLE_DATABASE_URL:
            con = psycopg2.connect(
                BIBLE_DATABASE_URL, connect_timeout=10,
                application_name='bibleapp-corpus')
        else:
            con = psycopg2.connect(
                dbname=BIBLE_DB, host=PG_HOST, user=PG_USER,
                connect_timeout=10, application_name='bibleapp-corpus')
        g.bible = PGWrapper(con)
    return g.bible


def variant_search_db():
    """Read-only, separately deployable database containing the Hebrew
    spelling-variant vector index. This is optional; passage search continues
    to use the primary corpus database."""
    if not BIBLE_VARIANT_SEARCH_DATABASE_URL:
        raise RuntimeError('Hebrew variant embedding search is not configured')
    if 'variant_search_db' not in g:
        con = psycopg2.connect(
            BIBLE_VARIANT_SEARCH_DATABASE_URL, connect_timeout=10,
            application_name='bibleapp-variant-search')
        g.variant_search_db = PGWrapper(con)
    return g.variant_search_db

def appdb():
    """Application database (PostgreSQL `bible_app`): user accounts,
    translations, lemma defaults, reading positions."""
    if 'appdb' not in g:
        if BIBLE_APP_DATABASE_URL:
            con = psycopg2.connect(
                BIBLE_APP_DATABASE_URL, connect_timeout=10,
                application_name='bibleapp-authoring')
        else:
            con = psycopg2.connect(
                dbname=APP_DB, host=PG_HOST, user=PG_USER,
                connect_timeout=10, application_name='bibleapp-authoring')
        db = PGWrapper(con)
        # migration: lemma defaults for sticky choices (2026-09-30);
        # idempotent so existing databases pick it up.
        db.execute('''CREATE TABLE IF NOT EXISTS lemma_default(
            translation_id INTEGER NOT NULL, lemma TEXT NOT NULL,
            rendering TEXT NOT NULL, from_word_id INTEGER NOT NULL,
            PRIMARY KEY(translation_id, lemma))''')
        # migration (2026-09-30, Kit): user accounts + translation-source
        # tracking (1=KJV, 2=Young's, 3=user-defined) + translation owners.
        # PG: AUTOINCREMENT -> SERIAL; datetime('now') -> CURRENT_TIMESTAMP.
        db.execute('''CREATE TABLE IF NOT EXISTS user_accounts(
            user_id SERIAL PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            email TEXT,
            display_name TEXT,
            is_active INTEGER NOT NULL DEFAULT 1,
            created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            last_login_at TIMESTAMP)''')
        # migration (2026-10-09, Kit): normalized per-word translation choices.
        # Replaces the translation_<id>.choices flat files (264,217 bytes each).
        # Sparse: only non-default choices are rows; absent row = choice 0.
        db.execute('''CREATE TABLE IF NOT EXISTS word_choice(
            translation_id INTEGER NOT NULL,
            word_id INTEGER NOT NULL,
            choice SMALLINT NOT NULL CHECK (choice BETWEEN 1 AND 255),
            PRIMARY KEY (translation_id, word_id))''')
        db.execute('''CREATE INDEX IF NOT EXISTS idx_word_choice_trans
            ON word_choice(translation_id)''')
        for ddl in (
            'ALTER TABLE lemma_default ADD COLUMN source INTEGER',
            'ALTER TABLE lemma_default ADD COLUMN other_option_id INTEGER',
            'ALTER TABLE translation ADD COLUMN owner_id INTEGER',
        ):
            try:
                db.execute(ddl)
            except psycopg2.Error:
                db.rollback()  # already migrated; clear the failed txn
        # migration (2026-10-08, Kit): per-user daily-reading position for
        # the Read door's "continue where you left off".
        db.execute('''CREATE TABLE IF NOT EXISTS reading_position(
            user_id INTEGER PRIMARY KEY,
            book_id INTEGER NOT NULL,
            chapter INTEGER NOT NULL,
            translation_id INTEGER NOT NULL,
            updated TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP)''')
        # base app tables from schema.sql if the database is fresh
        db.execute('''CREATE TABLE IF NOT EXISTS app_user(
            user_id SERIAL PRIMARY KEY, name TEXT NOT NULL)''')
        db.execute('''CREATE TABLE IF NOT EXISTS translation(
            translation_id SERIAL PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES app_user(user_id),
            name TEXT NOT NULL, description TEXT NOT NULL DEFAULT '',
            created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            owner_id INTEGER REFERENCES user_accounts(user_id) ON DELETE SET NULL)''')
        db.execute('''CREATE TABLE IF NOT EXISTS other_option(
            option_id SERIAL PRIMARY KEY,
            translation_id INTEGER NOT NULL REFERENCES translation(translation_id),
            idx INTEGER NOT NULL, text TEXT NOT NULL)''')
        db.commit()
        g.appdb = db
        _backfill_lemma_source(db)
    return g.appdb

@app.teardown_appcontext
def close_dbs(exc):
    for k in ('bible', 'appdb', 'variant_search_db', 'meqdb'):
        con = g.pop(k, None)
        if con is not None:
            con.close()

# ---------------------------------------------------------------- helpers
def book_name(n):
    r = bible().execute('SELECT name_en FROM books WHERE book_id=%s', (n,)).fetchone()
    return r['name_en'] if r else f'Book {n}'

BUILTIN_TRANSLATION_IDS = (1, 2)  # KJV and Young's; public corpus resources, never editable.

def accessible_translation(tid):
    """Return a built-in read-only translation or the current user's own translation."""
    try:
        tid = int(tid)
    except (TypeError, ValueError):
        return None
    row = appdb().execute(
        'SELECT * FROM translation WHERE translation_id=%s', (tid,)).fetchone()
    if not row:
        return None
    owner_id = row['owner_id']
    if owner_id is None:
        expected_name = {1: 'KJV', 2: "Young's"}.get(tid)
        return row if expected_name and row['name'] == expected_name else None
    user = current_user()
    if not user or int(owner_id) != int(user['user_id']):
        return None
    return row


def current_translation():
    tid = request.args.get('t')
    return accessible_translation(tid) if tid and tid.isdigit() else None


# ---------------------------------------------------------------- user accounts
def current_user():
    uid = session.get('user_id')
    if not uid:
        return None
    return appdb().execute(
        'SELECT * FROM user_accounts WHERE user_id=%s AND is_active=1',
        (uid,)).fetchone()


def csrf_token():
    """Return the session-bound CSRF token, creating it when needed."""
    token = session.get('_csrf_token')
    if not token:
        token = secrets.token_urlsafe(32)
        session['_csrf_token'] = token
    return token


def _csrf_valid():
    expected = session.get('_csrf_token', '')
    supplied = (request.headers.get('X-CSRF-Token')
                or request.form.get('csrf_token', ''))
    return bool(expected and supplied and hmac.compare_digest(expected, supplied))


def _allowed_auth_origin():
    """Return an explicitly allowed browser Origin, or None."""
    origin = request.headers.get('Origin', '').rstrip('/')
    if not origin:
        return None
    configured = [x.strip().rstrip('/') for x in
                  os.environ.get('BIBLEAPP_ALLOWED_ORIGINS', '').split(',')
                  if x.strip()]
    if configured:
        return origin if origin in configured else None
    # Safe same-origin default for local/single-origin deployments.
    return origin if origin == request.host_url.rstrip('/') else None


def _auth_cors(response, origin):
    if origin:
        response.headers['Access-Control-Allow-Origin'] = origin
        response.headers['Access-Control-Allow-Credentials'] = 'true'
        response.headers['Vary'] = 'Origin'
    response.headers['Cache-Control'] = 'no-store'
    return response


def _identity_token(user_id):
    """Mint a five-minute HS256 token for the Express API; secret is env-only."""
    secret = os.environ.get('BIBLEAPP_IDENTITY_TOKEN_SECRET', '')
    if len(secret.encode('utf-8')) < 32:
        raise RuntimeError('BIBLEAPP_IDENTITY_TOKEN_SECRET must be at least 32 bytes')
    now = int(time.time())
    def enc(value):
        return base64.urlsafe_b64encode(
            json.dumps(value, separators=(',', ':')).encode('utf-8')
        ).rstrip(b'=').decode('ascii')
    header = enc({'alg': 'HS256', 'typ': 'JWT'})
    payload = enc({
        'iss': 'bibleapp-flask',
        'aud': 'bibleapp-api',
        'sub': str(int(user_id)),
        'iat': now,
        'exp': now + 300,
        'jti': secrets.token_urlsafe(16),
    })
    signing_input = header + '.' + payload
    signature = hmac.new(secret.encode('utf-8'),
                         signing_input.encode('ascii'), 'sha256').digest()
    encoded_signature = base64.urlsafe_b64encode(signature).rstrip(b'=').decode('ascii')
    return signing_input + '.' + encoded_signature



def _auth_json_origin():
    """Require an explicitly allowed Origin for browser auth mutations."""
    origin = _allowed_auth_origin()
    if not origin:
        return None
    return origin


def _auth_json_preflight(origin, methods='POST, OPTIONS'):
    response = Response(status=204)
    response.headers['Access-Control-Allow-Methods'] = methods
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, X-CSRF-Token'
    response.headers['Access-Control-Max-Age'] = '300'
    return _auth_cors(response, origin)


def _auth_json_error(message, status, origin):
    return _auth_cors(jsonify({'error': message}), origin), status


def _auth_json_payload():
    if not request.is_json:
        return None
    payload = request.get_json(silent=True)
    return payload if isinstance(payload, dict) else None


def _auth_json_user(user):
    return {
        'user_id': int(user['user_id']),
        'username': user['username'],
        'display_name': user.get('display_name') or user['username'],
    }


@app.route('/api/auth/bootstrap', methods=['GET', 'OPTIONS'])
def api_auth_bootstrap():
    """Create a pre-auth session and CSRF token for the PWA login flow."""
    origin = _allowed_auth_origin()
    if request.headers.get('Origin') and not origin:
        return _auth_json_error('Origin not allowed', 403, None)
    if request.method == 'OPTIONS':
        return _auth_json_preflight(origin, 'GET, POST, OPTIONS')
    user = current_user()
    payload = {
        'csrf_token': csrf_token(),
        'authenticated': bool(user),
        'user': _auth_json_user(user) if user else None,
    }
    return _auth_cors(jsonify(payload), origin)


@app.route('/api/auth/login', methods=['POST', 'OPTIONS'])
def api_auth_login():
    origin = _auth_json_origin()
    if not origin:
        return _auth_json_error('Origin not allowed', 403, None)
    if request.method == 'OPTIONS':
        return _auth_json_preflight(origin)
    if not _csrf_valid():
        return _auth_json_error('CSRF validation failed', 400, origin)
    payload = _auth_json_payload()
    if payload is None:
        return _auth_json_error('JSON object required', 400, origin)
    username = str(payload.get('username') or '').strip()
    password = payload.get('password')
    if not username or not isinstance(password, str) or not password:
        return _auth_json_error('Username and password are required', 400, origin)
    db = appdb()
    row = db.execute(
        'SELECT * FROM user_accounts WHERE username=%s AND is_active=1',
        (username,)).fetchone()
    if not row or not check_password_hash(row['password_hash'], password):
        return _auth_json_error('Incorrect username or password', 401, origin)
    session.clear()
    session['user_id'] = row['user_id']
    session.permanent = True
    rotated_csrf = csrf_token()
    db.execute("UPDATE user_accounts SET last_login_at=now() WHERE user_id=%s",
               (row['user_id'],))
    db.commit()
    user = current_user()
    return _auth_cors(jsonify({
        'authenticated': True,
        'user': _auth_json_user(user),
        'csrf_token': rotated_csrf,
    }), origin)


@app.route('/api/auth/signup', methods=['POST', 'OPTIONS'])
def api_auth_signup():
    origin = _auth_json_origin()
    if not origin:
        return _auth_json_error('Origin not allowed', 403, None)
    if request.method == 'OPTIONS':
        return _auth_json_preflight(origin)
    if not _csrf_valid():
        return _auth_json_error('CSRF validation failed', 400, origin)
    payload = _auth_json_payload()
    if payload is None:
        return _auth_json_error('JSON object required', 400, origin)
    username = str(payload.get('username') or '').strip()
    password = payload.get('password')
    if not username or not isinstance(password, str):
        return _auth_json_error('Username and password are required', 400, origin)
    if len(password) < 12 or len(password) > 1024:
        return _auth_json_error(
            'Use a password or passphrase between 12 and 1024 characters',
            400, origin)
    db = appdb()
    try:
        cur = db.execute(
            'INSERT INTO user_accounts(username, password_hash, display_name) '
            'VALUES(%s,%s,%s) RETURNING user_id',
            (username, generate_password_hash(password), username))
        new_uid = cur.fetchone()['user_id']
        db.commit()
    except psycopg2.IntegrityError:
        db.rollback()
        return _auth_json_error('That username is taken', 409, origin)
    session.clear()
    session['user_id'] = new_uid
    session.permanent = True
    rotated_csrf = csrf_token()
    db.execute("UPDATE user_accounts SET last_login_at=now() WHERE user_id=%s",
               (new_uid,))
    db.commit()
    user = current_user()
    return _auth_cors(jsonify({
        'authenticated': True,
        'user': _auth_json_user(user),
        'csrf_token': rotated_csrf,
    }), origin), 201


@app.route('/api/auth/logout', methods=['POST', 'OPTIONS'])
def api_auth_logout():
    origin = _auth_json_origin()
    if not origin:
        return _auth_json_error('Origin not allowed', 403, None)
    if request.method == 'OPTIONS':
        return _auth_json_preflight(origin)
    if not _csrf_valid():
        return _auth_json_error('CSRF validation failed', 400, origin)
    session.clear()
    rotated_csrf = csrf_token()
    return _auth_cors(jsonify({
        'authenticated': False,
        'user': None,
        'csrf_token': rotated_csrf,
    }), origin)


@app.route('/api/auth/csrf', methods=['GET', 'OPTIONS'])
def api_auth_csrf():
    origin = _allowed_auth_origin()
    if request.headers.get('Origin') and not origin:
        return jsonify({'error': 'Origin not allowed'}), 403
    if request.method == 'OPTIONS':
        response = Response(status=204)
        if origin:
            response.headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS'
            response.headers['Access-Control-Allow-Headers'] = 'Content-Type, X-CSRF-Token'
            response.headers['Access-Control-Max-Age'] = '300'
        return _auth_cors(response, origin)
    user = current_user()
    if not user:
        return _auth_cors(jsonify({'error': 'Authentication required'}), origin), 401
    return _auth_cors(jsonify({'csrf_token': csrf_token()}), origin)


@app.route('/api/auth/token', methods=['POST', 'OPTIONS'])
def api_auth_token():
    origin = _allowed_auth_origin()
    if not origin:
        return jsonify({'error': 'Origin not allowed'}), 403
    if request.method == 'OPTIONS':
        response = Response(status=204)
        response.headers['Access-Control-Allow-Methods'] = 'POST, OPTIONS'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type, X-CSRF-Token'
        response.headers['Access-Control-Max-Age'] = '300'
        return _auth_cors(response, origin)
    user = current_user()
    if not user:
        return _auth_cors(jsonify({'error': 'Authentication required'}), origin), 401
    if not _csrf_valid():
        return _auth_cors(jsonify({'error': 'CSRF validation failed'}), origin), 400
    try:
        token = _identity_token(user['user_id'])
    except RuntimeError:
        return _auth_cors(jsonify({'error': 'Identity service unavailable'}), origin), 503
    return _auth_cors(jsonify({
        'access_token': token,
        'token_type': 'Bearer',
        'expires_in': 300,
    }), origin)


def _auth_form(action, legend):
    return f'''<h2>{legend}</h2>
<form method="post" action="{u(action)}">
<input type="hidden" name="csrf_token" value="{html.escape(csrf_token(), quote=True)}">
<label>Username: <input type="text" name="username" autocomplete="username"></label><br>
<label>Password: <input type="password" name="password" autocomplete="current-password"></label><br>
<button type="submit">{legend}</button></form>'''


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        if not _csrf_valid():
            return render('Security check failed', '<p>Please reload the page and try again.</p>'), 400
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        db = appdb()
        if not username or not password:
            return render('Sign up',
                          '<p>Username and password are required.</p>'
                          + _auth_form('/signup', 'Sign up'))
        if len(password) < 12 or len(password) > 1024:
            return render('Sign up',
                          '<p>Use a password or passphrase between 12 and 1024 characters.</p>'
                          + _auth_form('/signup', 'Sign up'))
        try:
            cur = db.execute(
                'INSERT INTO user_accounts(username, password_hash, display_name)'
                ' VALUES(%s,%s,%s) RETURNING user_id',
                (username, generate_password_hash(password), username))
            new_uid = cur.fetchone()['user_id']
            db.commit()
        except psycopg2.IntegrityError:
            db.rollback()
            return render('Sign up',
                          '<p>That username is taken.</p>'
                          + _auth_form('/signup', 'Sign up'))
        session.clear()
        session['user_id'] = new_uid
        session.permanent = True
        csrf_token()  # rotate the pre-authentication token at the login boundary
        db.execute("UPDATE user_accounts SET last_login_at=now()"
                   ' WHERE user_id=%s', (new_uid,))
        db.commit()
        return redirect(u('/'))
    return render('Sign up', _auth_form('/signup', 'Sign up'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if not _csrf_valid():
            return render('Security check failed', '<p>Please reload the page and try again.</p>'), 400
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        db = appdb()
        row = db.execute(
            'SELECT * FROM user_accounts WHERE username=%s AND is_active=1',
            (username,)).fetchone()
        if not row or not check_password_hash(row['password_hash'], password):
            return render('Login',
                          '<p>Incorrect username or password.</p>'
                          + _auth_form('/login', 'Login'))
        session.clear()
        session['user_id'] = row['user_id']
        session.permanent = True
        csrf_token()  # rotate the pre-authentication token at the login boundary
        db.execute("UPDATE user_accounts SET last_login_at=now()"
                   ' WHERE user_id=%s', (row['user_id'],))
        db.commit()
        return redirect(u('/'))
    return render('Login', _auth_form('/login', 'Login'))


@app.route('/logout', methods=['POST'])
def logout():
    if not _csrf_valid():
        return render('Security check failed', '<p>Please reload the page and try again.</p>'), 400
    session.clear()
    return redirect(u('/'))

# ---------------------------------------------------------------- choice index: 1 byte per word
# website/user_data/translation_<id>.choices: 264,217 bytes, byte at offset
# (word_id - 1). The byte is the item number of the word's drop-down that was
# selected: 0 = default (no choice); the rest index into dropdown_items(),
# rebuilt identically on every call as [KJV renderings | Young's-computed
# renderings | this translation's Other options].
N_WORDS = 264217
USER_DATA = os.environ.get('USER_DIR', os.path.join(BASE, 'user_data'))
MAX_ITEMS = 255    # must fit in one byte
MAX_OTHERS = 230   # headroom so KJV + Young's items always fit in the byte

def choices_path(tid):
    # Legacy flat-file path (pre-2026-10-09). Choices now live in the
    # word_choice table; this is kept for the one-time migration only.
    return os.path.join(USER_DATA, f'translation_{tid}.choices')

def read_choices(tid):
    """Whole choice set as a mutable bytearray (zeros = all default).
    Kit 2026-10-09: normalized into the word_choice table — sparse storage,
    only non-default choices are rows; absent = 0."""
    data = bytearray(N_WORDS)
    for r in appdb().execute(
            'SELECT word_id, choice FROM word_choice WHERE translation_id=%s',
            (tid,)).fetchall():
        if 1 <= r['word_id'] <= N_WORDS:
            data[r['word_id'] - 1] = r['choice'] & 0xFF
    return data

def write_choice(tid, word_id, val):
    """Write within the caller's transaction; authorization and commit belong to the route."""
    val = val & 0xFF
    db = appdb()
    if val == 0:
        db.execute('DELETE FROM word_choice WHERE translation_id=%s AND word_id=%s',
                   (tid, word_id))
    else:
        db.execute('''INSERT INTO word_choice (translation_id, word_id, choice)
                      VALUES (%s,%s,%s)
                      ON CONFLICT (translation_id, word_id)
                      DO UPDATE SET choice=excluded.choice''',
                   (tid, word_id, val))

def other_options(tid):
    return appdb().execute(
        'SELECT * FROM other_option WHERE translation_id=%s ORDER BY idx', (tid,)).fetchall()

# ---------------------------------------------------------------- lexicon child tables (cached)
_LEX_CACHE = {}
def lex_renderings():
    """(kjv_map, ylt_map): (root_id, root_form_seq, vowel_seq) -> ordered
    rendering lists. Cached per corpus path; the corpus is read-only so the
    cache never goes stale. Row order matches the v1 blob item order."""
    if BIBLE_DB not in _LEX_CACHE:
        kjv, ylt = {}, {}
        db = bible()
        # PG rows are dicts — read fields by name (the tuple unpack
        # originally used here silently unpacked dict keys and left
        # these maps keyed by column names; same bug class as
        # _build_phrase_map, found 2026-11-03).
        for r in db.execute(
                'SELECT root_id, root_form_seq, vowel_seq, rendering'
                ' FROM lexicon_kjv_rendering'
                ' ORDER BY root_id, root_form_seq, vowel_seq, seq'):
            kjv.setdefault(
                (r['root_id'], r['root_form_seq'], r['vowel_seq']),
                []).append(r['rendering'])
        for r in db.execute(
                'SELECT root_id, root_form_seq, vowel_seq, rendering'
                ' FROM lexicon_ylt_rendering'
                ' ORDER BY root_id, root_form_seq, vowel_seq, seq'):
            ylt.setdefault(
                (r['root_id'], r['root_form_seq'], r['vowel_seq']),
                []).append(r['rendering'])
        _LEX_CACHE[BIBLE_DB] = (kjv, ylt)
    return _LEX_CACHE[BIBLE_DB]

# ---------------------------------------------------------------- per-occurrence translation phrases
# Kit 2026-10-01: a Hebrew word's KJV/Young's translation is often a
# multi-word phrase ("In the beginning"), and one lemma can have several
# distinct phrases across verses. The drop-down must offer each FULL phrase
# as ONE choice — never split a phrase into separate one-word lines (the
# old lexicon-fragment lists did exactly that, and the single-byte choice
# could not hold a multi-word translation as a unit). Storage is unchanged:
# one byte per word indexing into dropdown_items().
N_PHRASES = 12   # per-group cap, as the old lexicon lists
_PHRASE_CACHE = {}

def lemma_phrases(db=None):
    """(kjv_map, ylt_map, kjv_word, ylt_word). kjv_map/ylt_map: lemma_key ->
    [distinct phrases, most frequent first], built from the per-occurrence
    kjv_renderings/ylt_renderings tables (each occurrence's English words
    joined in order). kjv_word/ylt_word: word_id -> this occurrence's
    phrase (or missing). Cached per corpus path; the corpus is read-only so
    the cache never goes stale. Pass an explicit db to avoid needing the
    Flask request context (used by the QA driver)."""
    if BIBLE_DB not in _PHRASE_CACHE:
        db = db or bible()
        _PHRASE_CACHE[BIBLE_DB] = (
            _build_phrase_map(db, 'kjv_renderings', 'kjv_word', 'rendering_id')
            + _build_phrase_map(db, 'ylt_renderings', 'ylt_word', 'ylt_word_pos'))
    return _PHRASE_CACHE[BIBLE_DB]


def _build_phrase_map(db, table, wcol, poscol):
    """(lemma_map, word_map) for one renderings table."""
    from collections import defaultdict
    freq = defaultdict(lambda: defaultdict(int))
    word_phrase = {}
    cur_wid, cur, cur_key = None, [], None
    q = (f'SELECT w.word_id, w.strongs,'
         f' (w.root_id || \'.\' || w.root_form_seq || \'.\' || w.root_vowel_seq) AS rc,'
         f' r.{wcol} AS txt FROM words w JOIN {table} r ON r.word_id=w.word_id'
         f' ORDER BY w.word_id, r.{poscol}')
    # PG rows are dicts (the sqlite3-tuple unpack this loop originally
    # used silently unpacked dict KEYS — the phrase maps came out as
    # garbage and every KJV/Young's drop-down on the site was empty;
    # found 2026-11-03 building the BYOT API). Read fields by name.
    for row in db.execute(q):
        wid, strongs, rc, txt = (row['word_id'], row['strongs'],
                                 row['rc'], row['txt'])
        if wid != cur_wid:
            if cur_wid is not None:
                phrase = ' '.join(cur)
                word_phrase[cur_wid] = phrase
                freq[cur_key][phrase] += 1
            cur_wid, cur = wid, []
            cur_key = strongs or ('root:' + (rc or ''))
        cur.append(txt or '')
    if cur_wid is not None:
        phrase = ' '.join(cur)
        word_phrase[cur_wid] = phrase
        freq[cur_key][phrase] += 1
    lemma_map = {k: sorted(v, key=lambda p: -v[p]) for k, v in freq.items()}
    return lemma_map, word_phrase


def _phrase_options(phrases, here, prefix):
    """This occurrence's phrase first, then the lemma's other phrases by
    frequency, capped — each a single one-line option."""
    ordered = ([here] if here else []) + [p for p in phrases if p != here]
    return [(f'{prefix}: {p}', p) for p in ordered[:N_PHRASES]]


def dropdown_items(w, others):
    """The word's drop-down list, built identically on every call. The list
    index IS the byte value stored in the choices file (0 = default).
    KJV/Young's groups hold the lemma's full phrases — one option per
    phrase, this occurrence's phrase first. Kit 2026-10-01: the old
    lexicon-fragment fallback (which split phrases like "In the beginning"
    into separate one-word lines) is removed — lemmas with no per-occurrence
    phrase data offer no KJV/Young's options rather than broken fragments."""
    kjv_lp, kjv_wp, ylt_lp, ylt_wp = lemma_phrases()
    lk = lemma_key(w)
    items = [('— default —', None)]
    kp = kjv_lp.get(lk)
    if kp:
        items.extend(_phrase_options(kp, kjv_wp.get(w['word_id']), 'KJV'))
    yp = ylt_lp.get(lk)
    if yp:
        items.extend(_phrase_options(yp, ylt_wp.get(w['word_id']), "Young's"))
    for o in others:
        items.append((f"Other: {o['text']}", o['text']))
    return items[:MAX_ITEMS]

# ---------------------------------------------------------------- v2 word queries
# (v2 words has no affix/base columns; they come from root_form/root_entry)
WORD_COLS = '''w.word_id, w.word_pos, w.pointed, w.unpointed, w.letters,
    rf.prefix1, rf.prefix2, rf.prefix3, e.root AS base_word, rf.suffix1, rf.suffix2,
    rf.prefix1_disp, rf.prefix2_disp, rf.prefix3_disp,
    rf.suffix1_disp, rf.suffix2_disp,
    w.strongs, ss.source AS strongs_source,
    m.pattern AS morph, m.parse_status AS morph_status,
    w.is_aramaic, w.root_id, w.root_form_seq, w.root_vowel_seq,
    (w.root_id || '.' || w.root_form_seq || '.' || w.root_vowel_seq) AS root_code,
    v.book_id, v.chapter, v.verse'''
WORD_JOINS = '''FROM words w
    JOIN verses v ON v.verse_id=w.verse_id
    JOIN root_entry e ON e.root_id=w.root_id
    JOIN root_form rf ON rf.root_id=w.root_id AND rf.form_seq=w.root_form_seq
    LEFT JOIN strongs_sources ss ON ss.source_id=w.strongs_source_id
    LEFT JOIN morph_patterns m ON m.pattern_id=w.morph_pattern_id'''

def word_with_lex(wid):
    return bible().execute(
        f'SELECT {WORD_COLS} {WORD_JOINS} WHERE w.word_id=%s', (wid,)).fetchone()

def resolve_choice(w, others, byte):
    """Byte -> chosen rendering text, or None for default/stale."""
    items = dropdown_items(w, others)
    if 0 < byte < len(items):
        return items[byte][1]
    return None

def lemma_key(w):
    """Identity a choice propagates under: Strong's number, else the
    word's root_code. (Same Strong's, different inflections, have
    different drop-downs — matching is by rendering text.)"""
    return w['strongs'] or ('root:' + str(w['root_code'] or ''))

def effective_item(tid, w, others, byte):
    """Drop-down index in effect for this word: the explicit per-word byte
    when set, else the translation's lemma default for this word's lemma
    (matched by rendering text against this word's own drop-down) when the
    word is at/after the default's from_word_id, else 0 (default)."""
    items = dropdown_items(w, others)
    if 0 < byte < len(items):
        return byte
    if tid:
        r = appdb().execute(
            'SELECT rendering, from_word_id FROM lemma_default'
            ' WHERE translation_id=%s AND lemma=%s', (tid, lemma_key(w))).fetchone()
        if r and w['word_id'] >= r['from_word_id']:
            for i in range(1, len(items)):
                if items[i][1] == r['rendering']:
                    return i
    return 0

def resolve_effective(tid, w, others, byte):
    """Effective choice -> rendering text, or None for default/stale."""
    items = dropdown_items(w, others)
    idx = effective_item(tid, w, others, byte)
    if 0 < idx < len(items):
        return items[idx][1]
    return None

# Kit's translation-source integer (2026-09-30): 1=KJV, 2=Young's,
# 3=user-defined. Source 3 renderings link to other_option (the user's
# custom-renderings table): lemma_default.other_option_id points at the row.
SRC_KJV, SRC_YLT, SRC_USER = 1, 2, 3


def _source_of(w, others, rendering):
    """Classify a rendering into Kit's source integer from the word's own
    drop-down groups: 1=KJV, 2=Young's (computed), 3=user-defined (Other).
    Checks the per-occurrence phrase lists first, then the lexicon fragment
    lists (for choices saved before the 2026-10-01 phrase change)."""
    if rendering is None:
        return None
    kjv_lp, _, ylt_lp, _ = lemma_phrases()
    lk = lemma_key(w)
    if rendering in kjv_lp.get(lk, []):
        return SRC_KJV
    if rendering in ylt_lp.get(lk, []):
        return SRC_YLT
    kjv_map, ylt_map = lex_renderings()
    key = (w['root_id'], w['root_form_seq'], w['root_vowel_seq'])
    if rendering in kjv_map.get(key, []):
        return SRC_KJV
    if rendering in ylt_map.get(key, []):
        return SRC_YLT
    if any(o['text'] == rendering for o in others):
        return SRC_USER
    return None


def _backfill_lemma_source(db):
    """One-time: fill source for lemma defaults saved before source
    tracking existed. Best-effort — skips silently on any error."""
    try:
        rows = db.execute(
            'SELECT translation_id, lemma, rendering, from_word_id'
            ' FROM lemma_default WHERE source IS NULL').fetchall()
        for r in rows:
            w = word_with_lex(r['from_word_id'])
            if not w:
                continue
            others = other_options(r['translation_id'])
            src = _source_of(w, others, r['rendering'])
            db.execute(
                'UPDATE lemma_default SET source=%s'
                ' WHERE translation_id=%s AND lemma=%s',
                (src, r['translation_id'], r['lemma']))
        db.commit()
    except Exception:
        pass


def record_lemma_default(tid, w, others, item, source=None, other_option_id=None):
    """A non-default choice becomes the new lemma default (forward-only)
    for the rest of the text for that word's lemma. Records Kit's
    translation-source integer (1=KJV, 2=Young's, 3=user-defined)."""
    items = dropdown_items(w, others)
    if 0 < item < len(items) and items[item][1]:
        if source is None:
            source = _source_of(w, others, items[item][1])
        appdb().execute(
            '''INSERT INTO lemma_default(translation_id, lemma, rendering,
                   from_word_id, source, other_option_id)
               VALUES(%s,%s,%s,%s,%s,%s)
               ON CONFLICT(translation_id, lemma) DO UPDATE SET
                 rendering=excluded.rendering,
                 from_word_id=excluded.from_word_id,
                 source=excluded.source,
                 other_option_id=excluded.other_option_id''',
            (tid, lemma_key(w), items[item][1], w['word_id'],
             source, other_option_id))

def morph_segments_html(wid):
    rows = bible().execute('''SELECT s.seq, s.code, s.pos_name, s.stem_name, s.conj_name,
        s.type_name, s.person_name, s.gender_name, s.number_name, s.state_name,
        m.parse_status
        FROM words w
        JOIN morph_patterns m ON m.pattern_id=w.morph_pattern_id
        JOIN morph_segments s ON s.pattern_id=m.pattern_id
        WHERE w.word_id=%s ORDER BY s.seq''', (wid,)).fetchall()
    if not rows:
        return ''
    if rows[0]['parse_status'] != 'parsed':
        return '<i>morphology pattern not parsed (see raw pattern above)</i>'
    out = ['<ul>']
    for r in rows:
        feats = [x for x in (r['stem_name'], r['conj_name'], r['type_name'],
                             r['person_name'], r['gender_name'],
                             r['number_name'], r['state_name']) if x]
        out.append(f'<li><b>{html.escape(r["pos_name"])}</b> '
                   f'({html.escape(r["code"])}): {html.escape(", ".join(feats))}</li>')
    out.append('</ul>')
    return ''.join(out)

NAV = '''
<div class="navbar">
<a href="{{u0}}/">Books</a>
 | <a href="{{u0}}/interlinear">Interlinear</a>
 | <a href="{{u0}}/variants">Word variants</a>
 | <a href="{{u0}}/translations">My translations</a>
{% if user %} | logged in as <b>{{user['display_name'] or user['username']}}</b>
 <form method="post" action="{{u0}}/logout" style="display:inline">
 <input type="hidden" name="csrf_token" value="{{csrf_token}}">
 <button type="submit">logout</button></form>
{% else %} | <a href="{{u0}}/login">login</a> | <a href="{{u0}}/signup">sign up</a>{% endif %}
{% if trans %} | working on translation: <b>{{trans['name']}}</b>
  (<a href="{{u0}}/translations?t={{trans['translation_id']}}">switch</a>){% endif %}
</div>'''

PAGE = '''<!doctype html><html><head><meta charset="utf-8">
<title>{{title}}</title>
<style>
body{font-family:Georgia,serif;max-width:900px;margin:0 auto;padding:12px;line-height:1.5;color:#2a1f0d;background-color:#e8d5a3;background-image:url("{{tile}}");background-repeat:repeat}
.navbar{margin:10px 0;padding:8px 12px;background:rgba(238,238,255,.9);border:1px solid #b89b5e;border-radius:8px;box-shadow:0 2px 6px rgba(90,60,10,.15)}
.heb{direction:rtl;font-size:1.6em}
.wordbox{border:1px solid #b89b5e;margin:8px 0;padding:8px;background:rgba(255,252,240,.88);border-radius:8px;box-shadow:0 2px 6px rgba(90,60,10,.15)}
select,input[type=text]{font-size:1em;max-width:220px}
.saved{color:green;font-size:.9em}
table{border-collapse:collapse;background:rgba(255,252,240,.88)} td,th{border:1px solid #b89b5e;padding:4px 8px}
.dim{color:#777}
h1{color:#2a1f0d}
a{color:#5a3c0a}
</style></head><body>''' + NAV + '''
<h1>{{title}}</h1>
{{body|safe}}
</body></html>'''

def render(title, body, trans=None):
    return render_template_string(PAGE, title=title, body=body, trans=trans,
                                   user=current_user(),
                                   csrf_token=csrf_token(),
                                   u0=request.script_root or '',
                                   tile=u('/papyrus-tile.png'))

# ---------------------------------------------------------------- routes
# ---------------------------------------------------------------- two doors
# Kit 2026-10-08: the Bible website opens with two doors — Study (the
# interlinear, brought forward) and Read (clean daily reading). The old
# book index moves to /books.

DOORS_CSS = '''
.doors{display:flex;gap:24px;flex-wrap:wrap;margin:32px 0}
.door{flex:1;min-width:260px;background:rgba(255,252,240,.92);border:2px solid #b89b5e;
border-radius:12px;padding:32px 24px;text-align:center;box-shadow:0 4px 12px rgba(90,60,10,.2);
text-decoration:none;color:#2a1f0d;display:block}
.door:hover{border-color:#5a3c0a;box-shadow:0 6px 18px rgba(90,60,10,.3)}
.door h2{margin:0 0 12px 0;font-size:1.8em;color:#5a3c0a}
.door p{margin:0;color:#5a4a2a;font-size:1.05em;line-height:1.6}
.door .heb{font-size:2em;display:block;margin-bottom:12px}
.continue{margin:24px 0;padding:16px;background:rgba(255,252,240,.92);border:1px solid #b89b5e;
border-radius:8px;text-align:center}
'''

def get_reading_position():
    """(book_id, chapter, translation_id) or None. Per-user in appdb;
    anonymous users get session storage."""
    u = current_user()
    if u:
        r = appdb().execute(
            'SELECT book_id, chapter, translation_id FROM reading_position WHERE user_id=%s',
            (u['user_id'],)).fetchone()
        if r and accessible_translation(r['translation_id']):
            return (r['book_id'], r['chapter'], r['translation_id'])
    pos = tuple(session.get('reading_position', ())) or None
    if pos and len(pos) == 3 and accessible_translation(pos[2]):
        return pos
    return None

def save_reading_position(n, c, tid):
    u = current_user()
    if u:
        appdb().execute('''INSERT INTO reading_position (user_id, book_id, chapter, translation_id, updated)
            VALUES (%s,%s,%s,%s,now())
            ON CONFLICT(user_id) DO UPDATE SET book_id=excluded.book_id, chapter=excluded.chapter,
            translation_id=excluded.translation_id, updated=excluded.updated''',
            (u['user_id'], n, c, tid))
        appdb().commit()
    else:
        session['reading_position'] = [n, c, tid]

@app.route('/')
def index():
    pos = get_reading_position()
    cont = ''
    if pos:
        n, c, tid = pos
        cont = (f'<div class="continue">Continue reading: '
                f'<a href="{u("/read/" + str(n) + "/" + str(c) + "?t=" + str(tid))}">'
                f'{html.escape(book_name(n))} {c}</a></div>')
    body = f'''<style>{DOORS_CSS}</style>
{cont}
<div class="doors">
<a class="door" href="{u("/interlinear")}">
<span class="heb">למד</span>
<h2>Study</h2>
<p>The interlinear — every Hebrew word with its variants and translation
choices, word details, and cross-references. For deep digging.</p>
</a>
<a class="door" href="{u("/read")}">
<span class="heb">קרא</span>
<h2>Read</h2>
<p>Clean, quiet English for daily reading. Pick up where you left off,
chapter by chapter, nothing between you and the text.</p>
</a>
</div>
<p style="text-align:center"><a href="{u("/books")}">Browse all books</a> |
<a href="{u("/variants")}">Word variants</a> |
<a href="{u("/translations")}">My translations</a></p>'''
    return render('Hebrew Bible', body, current_translation())

@app.route('/books')
def books():
    books = bible().execute('SELECT book_id, name_en, name_he FROM books ORDER BY book_id').fetchall()
    items = ''.join(
        f'<li><a href="{u("/book/" + str(b["book_id"]))}">{html.escape(b["name_en"])}</a> '
        f'<span class="heb">{b["name_he"]}</span></li>'
        for b in books)
    body = (f'<ul>{items}</ul><p><a href="{u("/interlinear")}">Interlinear</a> | '
            f'<a href="{u("/variants")}">Word variants</a> | '
            f'<a href="{u("/translations")}">My translations</a></p>')
    return render('Hebrew Bible — books', body, current_translation())

@app.route('/book/<int:n>')
def book(n):
    trans = current_translation()
    chaps = bible().execute('''SELECT DISTINCT v.chapter FROM verses v
        WHERE v.book_id=%s AND EXISTS (SELECT 1 FROM words w WHERE w.verse_id=v.verse_id)
        ORDER BY v.chapter''', (n,)).fetchall()
    items = ''.join(f'<li><a href="{u("/chapter/" + str(n) + "/" + str(c["chapter"]) + tqs(trans))}">'
                    f'Chapter {c["chapter"]}</a></li>' for c in chaps)
    return render(f'{book_name(n)} — chapters', f'<ul>{items}</ul>', trans)

def tqs(trans):
    return '?t=' + str(trans['translation_id']) if trans else ''

@app.route('/chapter/<int:n>/<int:c>')
def chapter(n, c):
    trans = current_translation()
    verses = bible().execute('''SELECT v.verse FROM verses v
        WHERE v.book_id=%s AND v.chapter=%s AND EXISTS (SELECT 1 FROM words w WHERE w.verse_id=v.verse_id)
        ORDER BY v.verse''', (n, c)).fetchall()
    items = ''.join(
        f'<li><a href="{u("/verse/" + str(n) + "/" + str(c) + "/" + str(v["verse"]) + tqs(trans))}">Verse {v["verse"]}</a></li>'
        for v in verses)
    return render(f'{book_name(n)} {c} — verses', f'<ul>{items}</ul>', trans)

@app.route('/verse/<int:n>/<int:c>/<int:v>')
def verse(n, c, v):
    trans = current_translation()
    b = bible()
    verse_exists = b.execute(
        'SELECT 1 FROM verses WHERE book_id=%s AND chapter=%s AND verse=%s',
        (n, c, v)).fetchone()
    if verse_exists is None:
        return 'Verse not found', 404
    words = b.execute(f'''SELECT {WORD_COLS} {WORD_JOINS}
        JOIN verses vv ON vv.verse_id=w.verse_id
        WHERE vv.book_id=%s AND vv.chapter=%s AND vv.verse=%s
        ORDER BY w.word_pos''', (n, c, v)).fetchall()
    tid = trans['translation_id'] if trans else None
    choice_bytes = read_choices(tid) if tid else None
    others = other_options(tid) if tid else []
    parts = []
    if not trans:
        parts.append(f'<p><b><a href="{u("/translations")}">Pick or create a translation</a></b> '
                     'to start choosing word renderings.</p>')
    for w in words:
        wid = w['word_id']
        items = dropdown_items(w, others)
        byte = choice_bytes[wid - 1] if choice_bytes is not None else 0
        cur = effective_item(tid, w, others, byte) if trans else 0
        opts = []
        for i, (label, _text) in enumerate(items):
            sel = ' selected' if i == cur else ''
            opts.append(f'<option value="{i}"{sel}>{html.escape(label)}</option>')
        ctl = ''
        if trans and trans['owner_id'] is not None:
            ctl = f'''<form method="post" action="{u("/choice" + tqs(trans))}" style="display:inline">
<input type="hidden" name="csrf_token" value="{html.escape(csrf_token(), quote=True)}">
<input type="hidden" name="word_id" value="{wid}">
<input type="hidden" name="next" value="/verse/{n}/{c}/{v}{tqs(trans)}">
<select name="item">{"".join(opts)}</select>
<input type="text" name="other_txt" placeholder="new Other rendering (optional)">
<button type="submit">save</button>
{"<span class='saved'>✓</span>" if cur else ""}
</form>'''
        parts.append(f'''<div class="wordbox"><span class="heb">{w["pointed"] or w["unpointed"]}</span>
 <a href="{u("/word/" + str(wid) + tqs(trans))}" style="font-size:.85em">detail</a><br>{ctl}</div>''')
    nav = ''
    if trans:
        nav = (f'<p><a href="{u("/reading/" + str(trans["translation_id"]) + "/" + str(n) + "/" + str(c) + "/" + str(v))}">reading view</a> | '
               f'<a href="{u("/export/" + str(trans["translation_id"]))}">export translation</a></p>')
    return render(f'{book_name(n)} {c}:{v}',
                  nav + ''.join(parts) + _kindred_section_html(n, c, v),
                  trans)

@app.route('/choice', methods=['POST'])
def choice():
    """Save a word choice only for a translation owned by the authenticated account."""
    user = current_user()
    if not user:
        return 'Authentication required', 401
    if not _csrf_valid():
        return 'Security check failed', 400
    raw_tid = request.args.get('t', '')
    if not raw_tid.isdigit():
        return 'Translation not found', 404
    tid = int(raw_tid)
    try:
        wid = int(request.form.get('word_id', ''))
    except ValueError:
        return 'Invalid word_id', 400
    if not 1 <= wid <= N_WORDS:
        return 'Invalid word_id', 400

    db = appdb()
    # Lock the translation row so ownership cannot change between authorization
    # and the choice/option/lemma-default writes in this transaction.
    trans = db.execute(
        'SELECT * FROM translation WHERE translation_id=%s FOR UPDATE',
        (tid,)).fetchone()
    if not trans or trans['owner_id'] is None or int(trans['owner_id']) != int(user['user_id']):
        return 'Translation not found', 404

    new_other = request.form.get('other_txt', '').strip()
    others = other_options(tid)
    if new_other:
        match = next((o for o in others if o['text'] == new_other), None)
        if match is None:
            if len(others) >= MAX_OTHERS:
                return f'Other-option limit reached ({MAX_OTHERS})', 400
            idx = max([o['idx'] for o in others] + [0]) + 1
            db.execute('INSERT INTO other_option(translation_id, idx, text) VALUES (%s,%s,%s)',
                       (tid, idx, new_other))
            others = other_options(tid)

    w = word_with_lex(wid)
    if not w:
        return 'Unknown word', 404
    items = dropdown_items(w, others)
    if new_other:
        item = next(i for i, (lab, txt) in enumerate(items)
                    if txt == new_other and lab.startswith('Other:'))
    else:
        try:
            item = int(request.form.get('item', '0'))
        except ValueError:
            item = 0
        if not 0 <= item < len(items):
            item = 0
    write_choice(tid, wid, item)
    # Kit's translation-source integer: 1=KJV, 2=Young's, 3=user-defined.
    src, ooid = None, None
    if 0 < item < len(items):
        label = items[item][0]
        if label.startswith('KJV:'):
            src = SRC_KJV
        elif label.startswith("Young's"):
            src = SRC_YLT
        elif label.startswith('Other:'):
            src = SRC_USER
            m = next((o for o in others if o['text'] == items[item][1]), None)
            ooid = m['option_id'] if m else None
    record_lemma_default(tid, w, others, item, source=src,
                         other_option_id=ooid)
    db.execute("UPDATE translation SET updated_at=now() WHERE translation_id=%s", (tid,))
    db.commit()
    return redirect(u(request.form.get('next', '/')))


@app.route('/translations', methods=['GET', 'POST'])
def translations():
    db = appdb()
    user = current_user()
    if request.method == 'POST':
        if not user:
            return 'Authentication required', 401
        if not _csrf_valid():
            return 'Security check failed', 400
        name = request.form.get('name', '').strip() or 'Untitled'
        desc = request.form.get('description', '').strip()
        urow = db.execute('SELECT user_id FROM app_user LIMIT 1').fetchone()
        if not urow:
            cur = db.execute("INSERT INTO app_user(name) VALUES('Kit') RETURNING user_id")
            uid = cur.fetchone()['user_id']
        else:
            uid = urow['user_id']
        cur = db.execute(
            'INSERT INTO translation(user_id, name, description, owner_id)'
            ' VALUES(%s,%s,%s,%s) RETURNING translation_id',
            (uid, name, desc, user['user_id']))
        new_tid = cur.fetchone()['translation_id']
        db.commit()
        return redirect(u(f'/translations?t={new_tid}'))
    trans = current_translation()
    rows = db.execute('''SELECT t.*, a.display_name AS owner_name
        FROM translation t LEFT JOIN user_accounts a
          ON a.user_id=t.owner_id
        WHERE (t.owner_id IS NULL AND
               ((t.translation_id=1 AND t.name='KJV') OR
                (t.translation_id=2 AND t.name='Young''s')))
           OR t.owner_id=%s
        ORDER BY t.updated_at DESC''',
        (user['user_id'] if user else -1,)).fetchall()
    items = []
    for r in rows:
        tid = r['translation_id']
        n_chosen = db.execute(
            'SELECT COUNT(*) c FROM word_choice WHERE translation_id=%s',
            (tid,)).fetchone()['c']
        n_other = db.execute('SELECT COUNT(*) c FROM other_option WHERE translation_id=%s', (tid,)).fetchone()['c']
        owner_txt = (' (built-in; read-only)'
                     if r['owner_id'] is None and tid in BUILTIN_TRANSLATION_IDS
                     else (f' by {html.escape(r["owner_name"])}'
                           if r['owner_name'] else ''))
        items.append(
            f'<li><a href="{u("/verse/1/1/1?t=" + str(tid))}">{html.escape(r["name"])}</a>'
            f' <span style="color:#666">{html.escape(r["description"])}'
            f' (updated {r["updated_at"]}; {n_chosen} words chosen, {n_other} Other options)'
            f'{owner_txt}</span>'
            f' | <a href="{u("/export/" + str(tid))}">export</a></li>')
    create_form = (f'''<h2>New translation</h2>
<form method="post">
<input type="hidden" name="csrf_token" value="{html.escape(csrf_token(), quote=True)}">
<input type="text" name="name" placeholder="name">
<input type="text" name="description" placeholder="description">
<button type="submit">create</button></form>'''
        if user else '<p><a href="' + u('/login') + '">Log in</a> to create your own translation.</p>')
    body = f'<ul>{"".join(items)}</ul>{create_form}'
    return render('My translations', body, trans)

# ---------------------------------------------------------------- clean reading
# Kit 2026-09-30: a page that is NOTHING but the English translation as it
# would appear in an exported text file — no interlinear, no drop-downs, no
# Hebrew spans, no navigation chrome. Just the readable text.
READING_CLEAN = '''<!doctype html><html><head><meta charset="utf-8">
<title>{{title}}</title>
<style>
body{font-family:Georgia,serif;max-width:700px;margin:2.5em auto;padding:0 1.2em;
line-height:1.9;font-size:1.3em;color:#1a1a1a;background:#fdfbf5}
.ref{color:#777;font-size:.72em;margin-bottom:1.2em}
</style></head><body>
<p class="ref">{{ref}}</p>
<p>{{text|safe}}</p>
</body></html>'''


@app.route('/reading/<int:tid>/<int:n>/<int:c>/<int:v>')
def reading(tid, n, c, v):
    trans = accessible_translation(tid)
    if not trans:
        return 'Translation not found', 404
    choices = read_choices(tid)
    others = other_options(tid)
    words = bible().execute(f'''SELECT {WORD_COLS} {WORD_JOINS}
        WHERE v.book_id=%s AND v.chapter=%s AND v.verse=%s ORDER BY w.word_pos''',
        (n, c, v)).fetchall()
    if not words:
        return 'Unknown verse', 404
    out = []
    for w in words:
        txt = resolve_effective(tid, w, others, choices[w['word_id'] - 1])
        if txt:
            out.append(html.escape(txt))
        else:
            # as exported: unchosen words keep their Hebrew in brackets
            out.append(f'[{html.escape(w["pointed"] or w["unpointed"])}]')
    return render_template_string(
        READING_CLEAN,
        title=f'{trans["name"]} — {book_name(n)} {c}:{v}',
        ref=f'{book_name(n)} {c}:{v} — {html.escape(trans["name"])}',
        text=' '.join(out))

# ---------------------------------------------------------------- daily reading
# Kit 2026-10-08: the Read door — chapter-at-a-time clean English for daily
# reading, with translation picker, prev/next chapter, and per-user
# "continue where you left off".

READ_CSS = '''
.read-chapter{max-width:640px;margin:0 auto;font-size:1.25em;line-height:1.9;color:#2a1f0d}
.read-chapter .vnum{font-size:.7em;color:#8a6d3b;vertical-align:super;margin-right:6px}
.read-nav{display:flex;justify-content:space-between;margin:24px 0;max-width:640px;margin-left:auto;margin-right:auto}
.read-nav a{background:rgba(255,252,240,.92);border:1px solid #b89b5e;border-radius:8px;
padding:10px 20px;text-decoration:none;color:#5a3c0a}
.read-head{text-align:center;margin-bottom:8px}
.read-head h2{margin-bottom:4px}
.trans-picker{text-align:center;margin:16px 0}
.trans-picker select{font-size:1em}
'''

def _chapter_verses(n, c):
    return bible().execute('''SELECT v.verse FROM verses v
        WHERE v.book_id=%s AND v.chapter=%s AND EXISTS
        (SELECT 1 FROM words w WHERE w.verse_id=v.verse_id)
        ORDER BY v.verse''', (n, c)).fetchall()

def _chapter_bounds(n, c):
    """(prev, next) as (book_id, chapter) tuples or None."""
    books = [r['book_id'] for r in bible().execute(
        'SELECT book_id FROM books ORDER BY book_id').fetchall()]
    chaps = [r['chapter'] for r in bible().execute(
        'SELECT DISTINCT chapter FROM verses WHERE book_id=%s ORDER BY chapter', (n,)).fetchall()]
    bi, ci = books.index(n), chaps.index(c)
    prev = (books[bi - 1], _last_chapter(books[bi - 1])) if ci == 0 and bi > 0 else \
           (n, chaps[ci - 1]) if ci > 0 else None
    prev = None if (ci == 0 and bi == 0) else prev
    if ci == len(chaps) - 1:
        nxt = (books[bi + 1], 1) if bi < len(books) - 1 else None
    else:
        nxt = (n, chaps[ci + 1])
    # fix prev when at first chapter of a book
    if ci == 0 and bi > 0:
        prev = (books[bi - 1], _last_chapter(books[bi - 1]))
    elif ci == 0:
        prev = None
    return prev, nxt

def _last_chapter(n):
    r = bible().execute('SELECT MAX(chapter) AS mc FROM verses WHERE book_id=%s', (n,)).fetchone()
    return r['mc'] or 1

@app.route('/read')
def read_default():
    pos = get_reading_position()
    if pos:
        n, c, tid = pos
        return redirect(u(f'/read/{n}/{c}?t={tid}'))
    return redirect(u('/read/1/1'))

@app.route('/read/<int:n>/<int:c>')
def read_chapter(n, c):
    if 't' in request.args:
        trans = current_translation()
        if not trans:
            return 'Translation not found', 404
    else:
        # KJV is a built-in public read-only corpus resource.
        trans = accessible_translation(1)
    if not trans:
        return 'No translations available', 500
    tid = trans['translation_id']
    verses = _chapter_verses(n, c)
    if not verses:
        return 'Unknown chapter', 404
    save_reading_position(n, c, tid)
    choices = read_choices(tid)
    others = other_options(tid)
    paras = []
    for vr in verses:
        v = vr['verse']
        words = bible().execute(f'''SELECT {WORD_COLS} {WORD_JOINS}
            WHERE v.book_id=%s AND v.chapter=%s AND v.verse=%s ORDER BY w.word_pos''',
            (n, c, v)).fetchall()
        out = []
        for w in words:
            txt = resolve_effective(tid, w, others, choices[w['word_id'] - 1])
            out.append(html.escape(txt) if txt else
                       f'[{html.escape(w["pointed"] or w["unpointed"])}]')
        paras.append(f'<p><span class="vnum">{v}</span>{" ".join(out)}</p>')
    prev, nxt = _chapter_bounds(n, c)
    nav = '<div class="read-nav">'
    nav += (f'<a href="{u(f"/read/{prev[0]}/{prev[1]}?t={tid}")}">← {html.escape(book_name(prev[0]))} {prev[1]}</a>'
            if prev else '<span></span>')
    nav += (f'<a href="{u(f"/read/{nxt[0]}/{nxt[1]}?t={tid}")}">{html.escape(book_name(nxt[0]))} {nxt[1]} →</a>'
            if nxt else '<span></span>')
    nav += '</div>'
    # translation picker
    user = current_user()
    alltrans = appdb().execute('''SELECT translation_id, name FROM translation
        WHERE (owner_id IS NULL AND
               ((translation_id=1 AND name='KJV') OR
                (translation_id=2 AND name='Young''s')))
           OR owner_id=%s
        ORDER BY translation_id''',
        (user['user_id'] if user else -1,)).fetchall()
    opts = ''.join(f'<option value="{t["translation_id"]}"{" selected" if t["translation_id"] == tid else ""}>'
                   f'{html.escape(t["name"])}</option>' for t in alltrans)
    picker = (f'<div class="trans-picker"><label>Translation: '
              f'<select onchange="location.href=\'{u(f"/read/{n}/{c}")}?t=\'+this.value\">'
              f'{opts}</select></label></div>')
    # study this chapter link
    study = (f'<p style="text-align:center"><a href="{u(f"/interlinear/{n}/{c}/1")}">'
             f'Study this chapter in the interlinear →</a> | '
             f'<a href="{u(f"/trilinear/{n}/{c}")}">Trilinear reader →</a></p>')
    body = (f'<style>{READ_CSS}</style>{picker}'
            f'<div class="read-head"><h2>{html.escape(book_name(n))} {c}</h2>'
            f'<div class="dim">{html.escape(trans["name"])}</div></div>'
            f'<div class="read-chapter">{"".join(paras)}</div>{nav}{study}'
            f'<p style="text-align:center"><a href="{u("/")}">&larr; Study or Read</a></p>')
    return render(f'{book_name(n)} {c} — Read', body, trans)

@app.route('/export/<int:tid>')
def export(tid):
    trans = accessible_translation(tid)
    if not trans:
        return 'Translation not found', 404
    choices = read_choices(tid)
    others = other_options(tid)
    b = bible()
    lines = [f'# {trans["name"]}', f'# {trans["description"]}']
    fmt = request.args.get('format')
    if fmt:
        # Kit 2026-09-28: an unrecognized format is not invalid (possibly a
        # highly archaic vowel structure) — never reject it. Flag it for
        # further research and keep rendering the full text, special
        # characters as-is.
        lines.append(f"# flagged for research: unrecognized export format {fmt!r}")
    lines.append('')
    verses = b.execute('''SELECT v.book_id, v.chapter, v.verse FROM verses v
        WHERE EXISTS (SELECT 1 FROM words w WHERE w.verse_id=v.verse_id)
        ORDER BY v.book_id, v.chapter, v.verse''').fetchall()
    for vr in verses:
        words = b.execute(f'''SELECT {WORD_COLS} {WORD_JOINS}
            WHERE v.book_id=%s AND v.chapter=%s AND v.verse=%s ORDER BY w.word_pos''',
            (vr['book_id'], vr['chapter'], vr['verse'])).fetchall()
        parts = []
        for w in words:
            txt = resolve_effective(tid, w, others, choices[w['word_id'] - 1])
            parts.append(txt if txt else f'[{w["pointed"] or w["unpointed"]}]')
        lines.append(f'{book_name(vr["book_id"])} {vr["chapter"]}:{vr["verse"]}\n{" ".join(parts)}\n')
    return Response('\n'.join(lines), mimetype='text/plain',
                    headers={'Content-Disposition': f'attachment; filename=translation_{tid}.txt'})

@app.route('/word/<int:wid>')
def word_detail(wid):
    trans = current_translation()
    b = bible()
    w = word_with_lex(wid)
    if not w:
        return 'Unknown word', 404
    letters = (w['letters'] or '').strip()
    letter_list = ' · '.join(letters.split()) if letters else '(no letter data)'
    affix_prefix = ' '.join((w[f'prefix{i}_disp'] or '').strip() for i in (1, 2, 3)).strip()
    affix_suffix = ' '.join((w[f'suffix{i}_disp'] or '').strip() for i in (1, 2)).strip()
    affix_parts = []
    if affix_prefix:
        affix_parts.append(f'prefix: {affix_prefix}')
    if affix_suffix:
        affix_parts.append(f'suffix: {affix_suffix}')
    affix_disp = f'<span class="heb">{" / ".join(affix_parts)}</span>' if affix_parts else '(none)'
    # lexicon children for this root vowel; re-aggregate in seq order to
    # reproduce the v1 blobs byte-for-byte (verified lossless in migration)
    kjv_map, ylt_map = lex_renderings()
    key = (w['root_id'], w['root_form_seq'], w['root_vowel_seq'])
    kjv_list = kjv_map.get(key, [])
    ylt_list = ylt_map.get(key, [])
    ctx_rows = b.execute('''SELECT vv.book_id, vv.chapter, vv.verse, c.context_text
        FROM lexicon_ylt_context c JOIN verses vv ON vv.verse_id=c.verse_id
        WHERE c.root_id=%s AND c.root_form_seq=%s AND c.vowel_seq=%s
        ORDER BY c.seq''', key).fetchall()
    ylt_contexts = ' \u2016 '.join(
        f'{book_name(r["book_id"])} {r["chapter"]}:{r["verse"]} \u2014 {r["context_text"]}'
        for r in ctx_rows)
    fv_rows = b.execute('''SELECT vv.book_id, vv.chapter, vv.verse
        FROM lexicon_found_verse f JOIN verses vv ON vv.verse_id=f.verse_id
        WHERE f.root_id=%s AND f.root_form_seq=%s AND f.vowel_seq=%s
        ORDER BY vv.book_id, vv.chapter, vv.verse''', key).fetchall()
    # (PG migration fix 2026-10-17: SQLite's implicit f.rowid — insertion
    # order — has no PG counterpart; verse order is the same list.)
    found_verses = '; '.join(
        f'{book_name(r["book_id"])} {r["chapter"]}:{r["verse"]}' for r in fv_rows)
    rows = [
        ('Pointed', w['pointed']),
        ('Unpointed', w['unpointed']),
        ('Letters', f'<span class="heb">{letter_list}</span>'),
        ('Affixes', affix_disp),
        ('Root code', w['root_code']),
        ('Strong\u2019s', f"{w['strongs'] or '(none)'} "
                          f"<span style='color:#666'>source: {w['strongs_source'] or '?'}</span>"),
        ('Morphology', w['morph'] or '(none)'),
        ('KJV renderings', '<br>'.join(kjv_list) if kjv_list else '(none)'),
        ('Young\u2019s renderings (computed)', '<br>'.join(ylt_list) if ylt_list else '(none)'),
        ('YLT verse contexts', (ylt_contexts or '(none)')[:2000]),
        ('Found verses', (found_verses or '(none)')[:1500]),
    ]
    body = '<table>' + ''.join(f'<tr><th>{k}</th><td>{v or "(none)"}</td></tr>' for k, v in rows) + '</table>'
    # bibliomancy: every verse using this word form, each linking to its verse page
    unp = w['unpointed']
    bib_cnt = b.execute('''SELECT COUNT(DISTINCT vv.verse_id) AS count
        FROM words w2 JOIN verses vv ON vv.verse_id=w2.verse_id
        WHERE w2.unpointed=%s''', (unp,)).fetchone()['count']
    bib_rows = b.execute('''SELECT DISTINCT vv.book_id, vv.chapter, vv.verse
        FROM words w2 JOIN verses vv ON vv.verse_id=w2.verse_id
        WHERE w2.unpointed=%s
        ORDER BY vv.book_id, vv.chapter, vv.verse LIMIT 200''', (unp,)).fetchall()
    bib_items = ''.join(
        f'<li><a href="{u("/verse/" + str(r["book_id"]) + "/" + str(r["chapter"]) + "/" + str(r["verse"]) + tqs(trans))}">'
        f'{book_name(r["book_id"])} {r["chapter"]}:{r["verse"]}</a></li>'
        for r in bib_rows)
    body += (f'<h2>Bibliomancy — verses using this word</h2>'
             f'<p>{bib_cnt} verse(s) use <span class="heb">{html.escape(unp or "")}</span>'
             + (' (showing first 200)' if bib_cnt > 200 else '') + '</p>'
             f'<ul>{bib_items}</ul>')
    # item 6: machine neighbours below the attested verse list;
    # '' unless WORD_CONSTELLATION_ENABLED=1 (flag-off cards are
    # byte-identical to before).
    body += _constellation_section_html(
        'he', w['book_id'], w['chapter'], w['verse'], w['word_pos'])
    body += f'<p><a href="{u("/verse/" + str(w["book_id"]) + "/" + str(w["chapter"]) + "/" + str(w["verse"]) + tqs(trans))}">back to verse</a></p>'
    return render(f'Word {wid} — {w["pointed"] or w["unpointed"]}', body, trans)

@app.route('/variants')
def variants():
    """Hebrew word variants explorer: pick a word from the drop-down (optionally
    filtered by a Hebrew text search) and see all its variant readings."""
    trans = current_translation()
    b = bible()
    q = request.args.get('q', '').strip()
    sel = request.args.get('word_id', '').strip()
    sel_wid = int(sel) if sel.isdigit() else None
    # word list for the drop-down: only words that actually HAVE variance
    # (two or more distinct academic/textual readings post medial/final fold,
    # v1 data-artifact rows excluded — Kit 2026-10-01). Empty until real
    # textual-apparatus variants are loaded into the corpus.
    vids = variant_word_ids()
    in_list = ",".join(str(v) for v in vids) or "-1"
    if q:
        qq = q.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_')
        words = b.execute(f'''SELECT word_id, pointed, unpointed FROM words
            WHERE (pointed LIKE %s ESCAPE '\\' OR unpointed LIKE %s ESCAPE '\\')
              AND word_id IN ({in_list})
            ORDER BY word_id LIMIT 500''', (f'%{qq}%', f'%{qq}%')).fetchall()
    else:
        words = b.execute(f'''SELECT word_id, pointed, unpointed FROM words
            WHERE word_id IN ({in_list}) ORDER BY word_id''').fetchall()
    # make sure the currently selected word is in the list even when it falls
    # outside the variant-word list (direct links still resolve)
    if sel_wid and not any(w['word_id'] == sel_wid for w in words):
        w0 = b.execute('SELECT word_id, pointed, unpointed FROM words WHERE word_id=%s',
                       (sel_wid,)).fetchone()
        if w0:
            words = [w0] + list(words)
    opts = []
    for w in words:
        s = ' selected' if sel_wid == w['word_id'] else ''
        disp = w['pointed'] or w['unpointed'] or f'word {w["word_id"]}'
        opts.append(f'<option value="{w["word_id"]}"{s}>'
                    f'{w["word_id"]}: {html.escape(disp)}</option>')
    search_form = f'''<form method="get" action="{u("/variants")}">
<input type="text" name="q" value="{html.escape(q)}" placeholder="search Hebrew text…"
       class="heb" style="font-size:1.1em">
<button type="submit">search</button>
</form>'''
    pick_form = f'''<form method="get" action="{u("/variants")}">
<label>Hebrew word:
<select name="word_id" class="heb" style="font-size:1.2em;max-width:340px">
{"".join(opts)}</select>
</label>
<button type="submit">show variants</button>
</form>'''
    body = search_form + pick_form
    if not vids and not sel_wid:
        body += ('<p><i>No manuscript variants are loaded in the corpus yet. '
                 'The v1 data-artifact rows are excluded by Kit\'s 2026-10-01 '
                 'direction; only academic/textual variants will appear here '
                 'once loaded.</i></p>')
    if sel_wid:
        w = b.execute('SELECT word_id, pointed, unpointed FROM words WHERE word_id=%s',
                      (sel_wid,)).fetchone()
        if not w:
            body += f'<p>Unknown word id {sel_wid}.</p>'
        else:
            rows_all = b.execute('''SELECT COUNT(*) AS count FROM word_variants
                WHERE word_id=%s''', (sel_wid,)).fetchone()['count']
            rows = word_variant_rows(sel_wid)
            heb = w['pointed'] or w['unpointed'] or ''
            body += (f'<h2><span class="heb">{html.escape(heb)}</span> '
                     f'(word {sel_wid}) — {len(rows)} variant(s)</h2>')
            hidden = rows_all - len(rows)
            if hidden:
                body += (f'<p class="dim">{hidden} duplicate row(s) differing'
                         ' only by medial/final letterforms are folded away'
                         ' (study-tool artifacts, not real variance).</p>')
            if rows:
                hdr = ['seq', 'kind', 'unpointed', 'letters', 'variant text',
                       'convention', 'source', 'witness', 'variant type', 'basis']
                body += '<table><tr>' + ''.join(f'<th>{h}</th>' for h in hdr) + '</tr>'
                for r in rows:
                    cells = [r['variant_seq'], r['variant_kind'], r['unpointed'],
                             r['letters'], r['variant_text'], r['convention'],
                             r['source'], r['witness'], r['variant_type'], r['basis']]
                    tds = []
                    for i, c in enumerate(cells):
                        val = (html.escape(str(c)) if c is not None else '<i>—</i>')
                        if i in (2, 3, 4) and c is not None:
                            val = f'<span class="heb">{val}</span>'
                        tds.append(f'<td>{val}</td>')
                    body += '<tr>' + ''.join(tds) + '</tr>'
                body += '</table>'
            else:
                body += '<p>No variants recorded for this word.</p>'
    return render('Word variants', body, trans)

# ---------------------------------------------------------------- interlinear
# Word-level interlinear view (Kit 2026-09-30, from the approved wireframe):
# Hebrew words in Hebrew word order (RTL), each with its variant drop-down and
# translation drop-down; below, the English sentence in English word order from
# word_alignment/kjv_words, with KJV words lacking a Hebrew alignment italicized
# (KJV print convention for supplied words). Book/Chapter/Verse drop-downs are
# dynamic (chapter list depends on book, verse list on chapter) via /api/*.
# Prev/Next verse links roll over chapter and book boundaries.

INTER_PAGE = '''<!doctype html><html><head><meta charset="utf-8">
<title>{{title}}</title>
<style>
body{font-family:Georgia,serif;max-width:1200px;margin:0 auto;padding:12px;line-height:1.5;color:#2a1f0d;background-color:#e8d5a3;background-image:url("{{tile}}");background-repeat:repeat}
.heb{direction:rtl;unicode-bidi:embed}
.big{font-size:1.9em}
.wpos{color:#888;font-size:.85em}
.strongs{color:#666;font-size:.8em}
.dim{color:#999}
.interlinear{display:flex;flex-wrap:wrap;direction:rtl;gap:.6em;margin:1em 0;align-items:stretch}
.icol{flex:0 1 200px;min-width:150px;max-width:240px;border:1px solid #b89b5e;border-radius:8px;padding:.6em;background:rgba(255,252,240,.88);display:flex;flex-direction:column;gap:.35em;box-shadow:0 2px 6px rgba(90,60,10,.18)}
.iheb{text-align:center;padding:.2em 0}
.imeta{text-align:center}
.ilabel{display:block;font-size:.82em;color:#444}
.ilabel select{width:100%;margin-top:.15em;font-size:.95em}
.english{direction:ltr;text-align:left;background:rgba(247,247,247,.92);padding:1em 1.2em;border-radius:8px;margin:1.2em 0;font-size:1.35em;line-height:2;border:1px solid #b89b5e}
.enw{white-space:nowrap;margin-right:.15em}
.wnum{font-size:.55em;color:#888;margin-left:.1em}
.legend{font-size:.9em;color:#555;margin:.5em 0 1.5em}
.nbar{display:flex;flex-wrap:wrap;gap:.6em;align-items:center;background:rgba(238,238,255,.9);padding:.7em 1em;border-radius:8px;margin:1em 0;border:1px solid #b89b5e}
.nbar label{font-size:.9em}
.nbar select{font-size:1em;padding:.2em .4em}
.prevnext{margin-left:auto;display:flex;gap:.8em}
.saved{color:green;font-size:.9em}
table{border-collapse:collapse} td,th{border:1px solid #ccc;padding:4px 8px}
</style></head><body>''' + NAV + '''
<h1>{{title}}</h1>
{{body|safe}}
</body></html>'''

def render_interlinear(title, body, trans=None):
    return render_template_string(INTER_PAGE, title=title, body=body,
                                   trans=trans, user=current_user(),
                                   u0=request.script_root or '',
                                   tile=u('/papyrus-tile.png'))

@app.route('/papyrus-tile.png')
def papyrus_tile():
    p = os.path.join(BASE, 'papyrus-tile.png')
    if not os.path.exists(p):
        return 'Not found', 404
    with open(p, 'rb') as f:
        return Response(f.read(), mimetype='image/png')

_WORDS_EXIST = ('AND (EXISTS (SELECT 1 FROM words w WHERE w.verse_id=vv.verse_id)'
                ' OR EXISTS (SELECT 1 FROM gnt_verses gv'
                ' WHERE gv.corpus_verse_id=vv.verse_id))')

def verse_row(n, c, v):
    return bible().execute(
        f'''SELECT verse_id FROM verses vv WHERE vv.book_id=%s AND vv.chapter=%s
            AND vv.verse=%s {_WORDS_EXIST}''', (n, c, v)).fetchone()

def adjacent_verse(n, c, v, d):
    """Prev/next verse with rollover: next chapter when the chapter's verses
    are exhausted, next book when its chapters are exhausted (and mirrored
    for prev). Only verses that have words. Returns (book, chapter, verse)
    or None at the ends of the corpus."""
    b = bible()
    if d > 0:
        r = b.execute(f'''SELECT MIN(vv.verse) m FROM verses vv
            WHERE vv.book_id=%s AND vv.chapter=%s AND vv.verse>%s {_WORDS_EXIST}''',
            (n, c, v)).fetchone()
        if r['m']:
            return (n, c, r['m'])
        r = b.execute(f'''SELECT MIN(vv.chapter) m FROM verses vv
            WHERE vv.book_id=%s AND vv.chapter>%s {_WORDS_EXIST}''', (n, c)).fetchone()
        if r['m']:
            nc = r['m']
            rv = b.execute(f'''SELECT MIN(vv.verse) m FROM verses vv
                WHERE vv.book_id=%s AND vv.chapter=%s {_WORDS_EXIST}''', (n, nc)).fetchone()
            return (n, nc, rv['m'])
        r = b.execute(f'''SELECT MIN(vv.book_id) m FROM verses vv
            WHERE vv.book_id>%s {_WORDS_EXIST}''', (n,)).fetchone()
        if r['m']:
            nb = r['m']
            rc = b.execute(f'''SELECT MIN(vv.chapter) m FROM verses vv
                WHERE vv.book_id=%s {_WORDS_EXIST}''', (nb,)).fetchone()
            nc = rc['m']
            rv = b.execute(f'''SELECT MIN(vv.verse) m FROM verses vv
                WHERE vv.book_id=%s AND vv.chapter=%s {_WORDS_EXIST}''', (nb, nc)).fetchone()
            return (nb, nc, rv['m'])
        return None
    r = b.execute(f'''SELECT MAX(vv.verse) m FROM verses vv
        WHERE vv.book_id=%s AND vv.chapter=%s AND vv.verse<%s {_WORDS_EXIST}''',
        (n, c, v)).fetchone()
    if r['m']:
        return (n, c, r['m'])
    r = b.execute(f'''SELECT MAX(vv.chapter) m FROM verses vv
        WHERE vv.book_id=%s AND vv.chapter<%s {_WORDS_EXIST}''', (n, c)).fetchone()
    if r['m']:
        nc = r['m']
        rv = b.execute(f'''SELECT MAX(vv.verse) m FROM verses vv
            WHERE vv.book_id=%s AND vv.chapter=%s {_WORDS_EXIST}''', (n, nc)).fetchone()
        return (n, nc, rv['m'])
    r = b.execute(f'''SELECT MAX(vv.book_id) m FROM verses vv
        WHERE vv.book_id<%s {_WORDS_EXIST}''', (n,)).fetchone()
    if r['m']:
        nb = r['m']
        rc = b.execute(f'''SELECT MAX(vv.chapter) m FROM verses vv
            WHERE vv.book_id=%s {_WORDS_EXIST}''', (nb,)).fetchone()
        nc = rc['m']
        rv = b.execute(f'''SELECT MAX(vv.verse) m FROM verses vv
            WHERE vv.book_id=%s AND vv.chapter=%s {_WORDS_EXIST}''', (nb, nc)).fetchone()
        return (nb, nc, rv['m'])
    return None

# Kit 2026-09-30: the v1-medial vs academic-final "variants" are NOT real
# manuscript variance — that's dirty data from the study tool, which ignored
# special characters when a letter appears at the end of the word (final
# letterforms ךםןףץ vs medial כמנפצ). Rows differing ONLY by medial/final
# letterforms are folded together here so they are never baked into the UI.
_FINALS_FOLD = str.maketrans('ךםןףץ', 'כמנפצ')


def fold_finals(s):
    """Fold Hebrew final letterforms to their medial equivalents."""
    return (s or '').translate(_FINALS_FOLD)


def word_variant_rows(wid, prefer_letters=None):
    """Variant rows for a word, de-duplicated: rows whose letters (and
    variant text) are identical after final-letterform folding are the same
    reading — keep one, preferring the row whose letters match the word's
    own corpus form, else the lowest variant_seq. Kit 2026-10-01: v1
    data-artifact rows (basis marking anomaly= or ARTIFACT) are excluded —
    only academic/textual manuscript variants are shown. Returns the
    survivors in variant_seq order."""
    rows = bible().execute('''SELECT variant_seq, variant_kind, unpointed,
        letters, variant_text, convention, source, witness, variant_type, basis
        FROM word_variants WHERE word_id=%s
          AND basis NOT LIKE '%%anomaly=%%'
          AND basis NOT LIKE '%%ARTIFACT%%'
        ORDER BY variant_seq''',
        (wid,)).fetchall()
    best = {}
    for r in rows:
        key = (r['variant_kind'], fold_finals(r['letters']),
               fold_finals(r['variant_text']))
        if key not in best:
            best[key] = r
        elif (prefer_letters and r['letters'] == prefer_letters
              and best[key]['letters'] != prefer_letters):
            best[key] = r
    return sorted(best.values(), key=lambda r: r['variant_seq'])

_WITNESS_LABELS = {'Syr': 'Syriac (Peshitta)',
                   'SP': 'Samaritan Pentateuch', 'MT': 'Masoretic Text'}
_NOTE_KIND_LABELS = {'no_counterpart': 'reference note',
                     'length_divergence': 'length divergence'}


def verse_witness_rows(verse_id):
    """Verse-scale witness texts (variants campaign, Kit 2026-10-17):
    the full text of a verse in a witness tradition (today: the Syriac
    Peshitta), from witness_verses. The table arrives with the campaign
    data sync; on installs without it, no rows — and the request
    transaction is rolled back so later queries are unaffected."""
    try:
        return bible().execute(
            'SELECT witness, words, text_syr, text_translit'
            ' FROM witness_verses WHERE verse_id=%s ORDER BY witness',
            (verse_id,)).fetchall()
    except Exception:
        try:
            bible().rollback()
        except Exception:
            pass
        return []


def verse_note_rows(verse_id):
    """Verse-scale apparatus notes (verse_notes): measured facts about
    a witness at this verse (reference mismatches, length divergence).
    Same absent-table behavior as verse_witness_rows."""
    try:
        return bible().execute(
            'SELECT witness, note_kind, note_text FROM verse_notes'
            ' WHERE verse_id=%s ORDER BY witness, note_kind',
            (verse_id,)).fetchall()
    except Exception:
        try:
            bible().rollback()
        except Exception:
            pass
        return []


def verse_scale_html(verse_id):
    """The verse-scale block for the interlinear page: witness verse
    texts + verse notes. Word-scale variants live in the word frames;
    this is the verse scale (Kit 2026-10-17)."""
    wits = verse_witness_rows(verse_id)
    notes = verse_note_rows(verse_id)
    if not wits and not notes:
        return ''
    out = ['<h2>Verse scale — witnesses &amp; notes</h2>']
    for wr in wits:
        label = _WITNESS_LABELS.get(wr['witness'], wr['witness'])
        out.append(
            '<div class="witness-verse"><div>'
            f'<b>{html.escape(label)}</b> · {wr["words"]} words</div>'
            '<div class="syr" dir="rtl" lang="syc"'
            ' style="font-size:1.25em">'
            f'{html.escape(wr["text_syr"] or "")}</div>'
            '<div class="translit" style="color:#444">'
            f'{html.escape(wr["text_translit"] or "")}</div></div>')
    for nr in notes:
        label = _WITNESS_LABELS.get(nr['witness'], nr['witness'])
        kind = _NOTE_KIND_LABELS.get(nr['note_kind'], nr['note_kind'])
        out.append(
            f'<p class="verse-note"><b>{html.escape(label)} — '
            f'{html.escape(kind)}:</b> '
            f'{html.escape(nr["note_text"])}</p>')
    return ''.join(out)

# Kit 2026-10-01: the /variants drop-down must list only words that actually
# HAVE variance — two or more distinct readings after the medial/final
# letterform fold. (Every word has >=2 raw rows; the fold is the real test.)
_VARIANT_WORD_IDS = {}

def variant_word_ids():
    """Sorted word_ids having >=2 distinct REAL variant readings (post
    medial/final fold, same de-dup rule as word_variant_rows). Kit 2026-10-01:
    v1 data-artifact rows (basis marking anomaly= or ARTIFACT) are excluded —
    only academic/textual manuscript variants count. Cached per corpus path;
    the corpus is read-only so the cache never goes stale."""
    if BIBLE_DB not in _VARIANT_WORD_IDS:
        rows = bible().execute('''SELECT word_id FROM word_variants
            WHERE basis NOT LIKE '%%anomaly=%%'
              AND basis NOT LIKE '%%ARTIFACT%%'
            GROUP BY word_id
            HAVING COUNT(DISTINCT
                COALESCE(variant_kind, '') || chr(31) ||
                fold_finals(letters) || chr(31) ||
                fold_finals(variant_text)) >= 2
            ORDER BY word_id''').fetchall()
        _VARIANT_WORD_IDS[BIBLE_DB] = [r['word_id'] for r in rows]
    return _VARIANT_WORD_IDS[BIBLE_DB]


def parse_variant_params():
    sel = {}
    for p in request.args.getlist('wv'):
        if ':' in p:
            wid, seq = p.split(':', 1)
            if wid.isdigit() and seq.isdigit():
                sel[int(wid)] = int(seq)
    return sel

def english_sentence_html(verse_id):
    """KJV words in KJV (English) word order. A KJV word with no Hebrew
    alignment in word_alignment is italicized (KJV print convention for
    supplied words); aligned words carry their Hebrew word position as a
    superscript. Hebrew words with no KJV alignment are listed after."""
    b = bible()
    kws = b.execute('''SELECT kjv_word_id, kjv_pos, kjv_word FROM kjv_words
        WHERE verse_id=%s ORDER BY kjv_pos''', (verse_id,)).fetchall()
    if not kws:
        return '<p><i>No KJV text for this verse.</i></p>'
    al = {r['kjv_word_id']: r['hebrew_word_id'] for r in b.execute(
        'SELECT kjv_word_id, hebrew_word_id FROM word_alignment '
        'WHERE verse_id=%s AND kjv_word_id IS NOT NULL', (verse_id,))}
    poss = {r['word_id']: r['word_pos'] for r in b.execute(
        'SELECT word_id, word_pos FROM words WHERE verse_id=%s', (verse_id,))}
    parts = []
    for k in kws:
        wtxt = html.escape(k['kjv_word'])
        hid = al.get(k['kjv_word_id'])
        if hid is None:
            parts.append(f'<span class="enw"><i>{wtxt}</i></span>')
        else:
            pos = poss.get(hid, '?')
            parts.append(
                f'<span class="enw">{wtxt}<sup class="wnum">{pos}</sup></span>')
    out = ['<h2>English (KJV word order)</h2>',
           '<p class="english">' + ' '.join(parts) + '</p>',
           '<p class="legend"><i>Italics</i> = KJV word with no Hebrew word '
           'aligned in word_alignment (supplied for English grammar, per KJV '
           'print convention). Superscript = Hebrew word position above.</p>']
    untr = b.execute('''SELECT w.word_pos, w.pointed, w.unpointed FROM words w
        WHERE w.verse_id=%s
        AND NOT EXISTS (SELECT 1 FROM word_alignment a
            WHERE a.verse_id=w.verse_id AND a.hebrew_word_id=w.word_id
            AND a.kjv_word_id IS NOT NULL)
        ORDER BY w.word_pos''', (verse_id,)).fetchall()
    if untr:
        ulist = ', '.join(
            f'<span class="heb">{html.escape(r["pointed"] or r["unpointed"])}</span>'
            f' (#{r["word_pos"]})' for r in untr)
        out.append(f'<p class="legend">Hebrew with no KJV alignment: {ulist}</p>')
    return ''.join(out)

@app.route('/api/books')
def api_books():
    rows = bible().execute(
        'SELECT book_id, name_en FROM books ORDER BY book_id').fetchall()
    return _api_json([{'book_id': r['book_id'], 'name_en': r['name_en'],
                       'testament': 'OT' if r['book_id'] <= 39 else 'NT'}
                      for r in rows])

@app.route('/api/chapters/<int:n>')
def api_chapters(n):
    rows = bible().execute(
        f'''SELECT DISTINCT vv.chapter FROM verses vv
            WHERE vv.book_id=%s {_WORDS_EXIST} ORDER BY vv.chapter''',
        (n,)).fetchall()
    return _api_json([r['chapter'] for r in rows])

@app.route('/api/verses/<int:n>/<int:c>')
def api_verses(n, c):
    rows = bible().execute(
        f'''SELECT vv.verse FROM verses vv
            WHERE vv.book_id=%s AND vv.chapter=%s {_WORDS_EXIST}
            ORDER BY vv.verse''', (n, c)).fetchall()
    return _api_json([r['verse'] for r in rows])

# ---------------------------------------------------------------- BYOT PWA JSON API
# Phase 3 (2026-11-03): content endpoints for the Build Your Own
# Translation PWA, built to the contract in
# round4-proto/DATABASE_PROMPT_CODESNACK.md. Read-only. Data assembly
# reuses the interlinear page's own machinery (WORD_COLS queries,
# lemma_phrases per-occurrence KJV/Young's phrases, word_variant_rows,
# verse witness/note rows) so the API can never drift from the site.
# Honesty rules: the corpus carries no Hebrew transliteration, so
# 'xlit' is null rather than invented; Young's renderings are COMPUTED
# and stay labeled as such; search snippets are the computed YLT verse
# text the embeddings were built over, labeled via 'source'.

def _api_json(data, status=200):
    resp = jsonify(data)
    resp.status_code = status
    resp.headers['Access-Control-Allow-Origin'] = '*'
    return resp


def _api_gloss(w, sent_text=None):
    """Short rendering for the word: the lemma's most frequent KJV
    phrase, else its most frequent computed-Young's phrase, else the
    lexicon's first KJV fragment, else ''. (Lexicon fragments rank
    last: they split phrases like "In the beginning" into pieces —
    the fragmentation Kit's 2026-10-01 phrase ruling removed.)

    When the verse's KJV sentence text is given, the lemma's phrase
    candidates are context-ranked: the first candidate that actually
    appears in this verse's sentence wins over the bare frequency
    winner (CodeSnack audit 2026-11-03: H7225's lemma gloss is "the
    firstfruits" from offering contexts, but Gen 1:1 needs the
    candidate "In the beginning" that the verse itself contains)."""
    kjv_lp, _, ylt_lp, _ = lemma_phrases()
    lk = lemma_key(w)
    if kjv_lp.get(lk):
        cands = kjv_lp[lk]
        if sent_text:
            import re as _re
            for cand in cands:
                pat = _re.escape(cand.lower())
                if _re.search(r'(?<![a-z])' + pat + r'(?![a-z])',
                               sent_text):
                    return cand
        return cands[0]
    if ylt_lp.get(lk):
        return ylt_lp[lk][0]
    frag_map, _ = lex_renderings()
    frag = frag_map.get(
        (w['root_id'], w['root_form_seq'], w['root_vowel_seq']), [])
    return frag[0] if frag else ''



# ---------------------------------------------------------------- gloss number
# Kit flagged Eccl 1:2 in the BYOT app (2026-11-03): the Study frame for
# the plural form of H1892 showed the singular gloss "vanity". The lemma gloss
# (_api_gloss) is number-blind; this layer inflects it for plural nouns
# only, and only when the gloss's last word is an allowlisted countable
# noun. The unrestricted version was censused and rejected: it would
# corrupt Elohim ("God"), panim ("before"), mayim ("water") and the
# pluralia tantum. Prototype + census: gloss_plural_proto.py.

_PLURAL_ALLOW = {
    # curated 2026-11-03 from the plural-noun gloss census: ordinary
    # countable common nouns only. Divine names (God, Lord), mass nouns
    # (water, blood, bread), pluralia tantum with singular sense (life,
    # heaven, youth), proper/ethnic names, adjectives, and already-
    # plural forms (men, children, brethren) are deliberately absent.
    'adder', 'altar', 'ant', 'arm', 'arrow', 'basket', 'bason', 'bat',
    'beast', 'bed', 'bell', 'blessing', 'board', 'bolster',
    'book', 'border', 'bowl', 'breach', 'breast', 'brick', 'bullock',
    'buryingplace', 'cake', 'calf', 'camp', 'captain', 'cedar', 'censer',
    'chamber', 'chariot', 'child', 'city', 'cloud', 'coat', 'congregation',
    'corner', 'cornet', 'course', 'court', 'crown', 'cup', 'curse',
    'damsel', 'decree', 'disease', 'dog', 'door', 'dream', 'duke',
    'dunghill', 'eagle', 'enemy', 'feast', 'field', 'finger', 'fir',
    'firebrand', 'flame', 'flock', 'flower', 'fool', 'forest', 'fountain',
    'garden', 'garment', 'gate', 'goat', 'governor', 'grasshopper',
    'hammer', 'hand', 'handmaid', 'hart', 'heap', 'heel', 'heifer',
    'helmet', 'highway', 'hill', 'house', 'image', 'judgment', 'kid',
    'king', 'knife', 'knop', 'land', 'laver', 'law', 'lion', 'locust',
    'lot', 'magician', 'man', 'moment', 'month', 'mouse', 'multitude',
    'neighbour', 'nest', 'net', 'network', 'night', 'oak', 'offering',
    'olive', 'oppressor', 'oven', 'ox', 'parable', 'parlour', 'part',
    'passover', 'path', 'piece', 'pigeon', 'pillar', 'pitcher', 'pit',
    'place', 'plain', 'plant', 'plague', 'pool', 'portion', 'pound',
    'priest', 'prince', 'queen', 'raven', 'reproach', 'riddle', 'river',
    'robber', 'rock', 'roof', 'ruler', 'sabbath', 'sacrifice', 'sanctuary',
    'scribe', 'secret', 'serpent', 'sheaf', 'shield', 'shoe',
    'side', 'sign', 'sin', 'sister', 'snare', 'sojourner', 'spear',
    'spoon', 'spot', 'spouse', 'standard', 'stranger', 'sword', 'table',
    'tabernacle', 'temple', 'thanksgiving', 'thief', 'threshingfloor',
    'thistle', 'throne', 'time', 'tithe', 'tongue', 'top', 'tortoise',
    'tower', 'treasure', 'tree', 'tribe', 'trumpet', 'unicorn', 'vanity',
    'vow', 'wafer', 'wall', 'watch', 'web', 'well', 'whirlwind', 'widow',
    'wife', 'wolf', 'wound', 'whelp', 'year', 'yoke',
    # abstract but regularly counted in KJV English
    'abomination', 'calamity', 'charge', 'generation', 'iniquity',
    'kingdom', 'soul', 'vision',
}
_PLURAL_IRREG = {
    'man': 'men', 'child': 'children', 'ox': 'oxen', 'mouse': 'mice',
    'wife': 'wives', 'hoof': 'hoofs',
}
_F_VES = {'calf', 'wolf', 'leaf', 'loaf', 'shelf', 'half', 'sheaf',
          'thief', 'knife', 'life'}


def _plural_word(word):
    low = word.lower()
    if low in _PLURAL_IRREG:
        pl = _PLURAL_IRREG[low]
    elif low.endswith(('s', 'x', 'z', 'ch', 'sh')):
        pl = low + 'es'
    elif low.endswith('y') and low[-2:-1] not in ('a', 'e', 'i', 'o', 'u'):
        pl = low[:-1] + 'ies'
    elif low.endswith('fe') and low in _F_VES:
        pl = low[:-2] + 'ves'
    elif low.endswith('f') and low in _F_VES:
        pl = low[:-1] + 'ves'
    else:
        pl = low + 's'
    return pl.capitalize() if word[:1].isupper() else pl


_POSSESSIVE_HEADS = {'my', 'thy', 'his', 'her', 'our', 'your', 'their'}


def _gloss_for_number(gloss, noun_number):
    """Plural-aware gloss: only for plural nouns, only when the gloss's
    last word is allowlisted. Dual is untouched (body-pair duals carry
    idiomatic glosses). Returns the gloss unchanged otherwise.

    Guards from the 2026-11-03 change census:
    - possessive-headed glosses are skipped ("my soul" is a phrase from
      singular contexts; "my souls" would be wrong);
    - a gloss whose last word also appears earlier is an idiom or a
      junk repeated phrase ("from generation to generation",
      "boards board board") — skipped;
    - an indefinite article governing the head is dropped when
      pluralizing ("a sign" -> "signs", "for a sin offering" ->
      "for sin offerings")."""
    if noun_number != 'plural' or not gloss:
        return gloss
    m = re.search(r"([A-Za-z']+)([^A-Za-z']*)$", gloss)
    if not m or m.group(1).lower() not in _PLURAL_ALLOW:
        return gloss
    words = re.findall(r"[A-Za-z']+", gloss)
    lows = [w.lower() for w in words]
    if words and lows[0] in _POSSESSIVE_HEADS:
        return gloss
    if sum(1 for w in lows if w == m.group(1).lower()) > 1:
        return gloss
    # plural form already present in the gloss ("firebrands firebrand",
    # "the thrones his throne") — junk phrase, leave it alone
    if _plural_word(m.group(1)).lower() in lows:
        return gloss
    # a determiner that forces singular directly before the head
    # ("every corner", "this disease", "the other side", "the same time")
    if len(lows) >= 2 and lows[-2] in ('every', 'this', 'that', 'same',
                                       'other'):
        return gloss
    # predicative singular ("thou art a stranger") — pluralizing the
    # complement breaks subject agreement
    if re.search(r"\b(art|is|was|am)\s+(a|an)\s+[A-Za-z']+$", gloss):
        return gloss
    # an indefinite article must sit within the final three words to be
    # the head's own article ("for a sin offering"); a distant one
    # belongs to another noun ("the tithes a tenth of the tithe") —
    # skip the change entirely in that case
    if any(w in ('a', 'an') for w in lows[:-3]):
        return gloss
    out = gloss[:m.start(1)] + _plural_word(m.group(1)) + m.group(2)
    # drop the indefinite article that governs the final noun phrase:
    # the last ' a '/' an ' before the pluralized word
    head_at = out.rfind(_plural_word(m.group(1)))
    arts = [a for a in re.finditer(r'\b(a|an)\s+', out[:head_at])]
    if arts:
        a = arts[-1]
        out = out[:a.start()] + out[a.end():]
    return out

def _api_word(w, kjv_wp, ylt_wp, with_variants=True, noun_number=None,
              sent_text=None):
    gloss = _gloss_for_number(_api_gloss(w, sent_text), noun_number)
    kjv_phrase = kjv_wp.get(w['word_id'])
    if w['strongs'] == 'H853':
        # The definite object marker is untranslated; the corpus's
        # automatic KJV alignment misanchors it (Gen 1:1 aligns it to
        # "and") and phrase expansion then lends it a neighbour's
        # words ("created and" — CodeSnack audit 2026-11-03). Its
        # computed-Young's rows are the gated bridge's own (sparse:
        # 10 in the corpus) and stay. The parenthesised gloss makes
        # the Study sentence skip it, as it should.
        gloss = '(object marker)'
        kjv_phrase = None
    out = {
        'wid': w['word_id'], 'pos': w['word_pos'],
        'hebrew': w['pointed'] or w['unpointed'],
        'unpointed': w['unpointed'],
        'xlit': None,
        'strongs': w['strongs'],
        'gloss': gloss,
        'morph': w['morph'],
        'root': w['base_word'],
        'kjv': kjv_phrase,
        'ylt': ylt_wp.get(w['word_id']),
        'ylt_computed': True,
    }
    if with_variants:
        vrows = word_variant_rows(w['word_id'], w['letters'])
        out['variants'] = [
            {'seq': r['variant_seq'], 'kind': r['variant_kind'],
             'type': r['variant_type'], 'witness': r['witness'],
             'convention': r['convention'],
             'text': r['variant_text'] or r['unpointed']}
            for r in vrows] if len(vrows) > 1 else []
    return out


# ---------------------------------------------------------------- Greek / NT API
# Added 2026-11-03 with the NT extension (TR primary; Byzantine + SBL
# witnesses; LXX on OT verses). Greek lemma/gloss are DERIVED from the
# LXX word data (most frequent lemma/gloss per Strong's G number) --
# computed reference data, labeled by the 'greek_lexicon' note in the
# payloads, never presented as a published lexicon.

_GREEK_LEMMA_GLOSS = None


def _greek_lemma_gloss():
    """lemma -> most frequent LXX gloss (for SBLGNT words, which carry
    lemmas but no Strong's numbers)."""
    global _GREEK_LEMMA_GLOSS
    if _GREEK_LEMMA_GLOSS is not None:
        return _GREEK_LEMMA_GLOSS
    b = bible()
    best = {}
    for r in b.execute(
            'SELECT lemma, gloss, COUNT(*) AS n FROM lxx_words '
            'WHERE lemma IS NOT NULL AND gloss IS NOT NULL '
            'AND gloss <> %s GROUP BY lemma, gloss', ('',)):
        if r['lemma'] not in best or r['n'] > best[r['lemma']][0]:
            best[r['lemma']] = (r['n'], r['gloss'])
    _GREEK_LEMMA_GLOSS = {k: v[1] for k, v in best.items()}
    return _GREEK_LEMMA_GLOSS


_GNTS_BRIDGE_GLOSS = None


def _gnts_bridge_gloss():
    """lemma_source -> gloss via the gnts_lemma_strongs bridge
    (build_gnts_strongs_bridge.py, CR-009): lemma -> Strong's ->
    most frequent LXX gloss for that Strong's (the gloss_of pattern
    of build_gntb_bridge.py). Disputed and unassigned lemmas are
    absent from the map, so their gloss stays ''. Degrades to {}
    if the bridge table is missing.

    Pass 5 (CR-009, 2026-12-09): when a lemma's Strong's has no
    LXX gloss at all, the Dodson fallback table
    (strongs_gloss_fallback, build_strongs_gloss_fallback.py;
    Dodson Greek-English Lexicon, public domain) supplies the
    gloss -- gloss_brief when non-empty, else gloss_long. The
    LXX gloss always wins where it exists. A missing fallback
    table degrades to the pre-pass-5 behaviour.

    Pass 6 phase 2 (CR-009, 2026-12-10): for proper-name
    lemmas, the name's literal meaning is appended in
    parentheses after the gloss -- 'Dorcas (a gazelle)' --
    from the strongs_name_meaning table
    (build_strongs_name_meaning.py; meanings stated in so
    many words by the TBESG Meaning field, STEP Bible /
    Tyndale House, CC BY 4.0, or by Dodson). Only names
    whose lexicon entry states a meaning carry one; a
    missing meaning table degrades to the pass-5
    behaviour.

    Pass 7 (CR-009, 2026-12-11): when a lemma's Strong's
    has no LXX gloss and no Dodson fallback entry either,
    the TBESG fallback table (strongs_gloss_fallback_tbesg,
    build_strongs_gloss_fallback_tbesg.py; the TBESG brief
    gloss, STEP Bible / Tyndale House, CC BY 4.0, with
    Kit-approved typo corrections recorded in that table)
    supplies the gloss. This tier exists for the TBESG
    extended Strong's numbers (> G5624) and the few classic
    numbers no other house source glosses. A missing TBESG
    table degrades to the pass-6 behaviour.
    Pass 9 (CR-009, 2026-12-13): two ruled display steps
    run last. (a) The dual step: a lemma whose Strong's
    carries a row in strongs_gloss_dual
    (build_gnts_strongs_ruling_phrase.py) displays the
    stored sense pair joined with ' - ' INSTEAD of the
    machinery gloss -- built for the epistasis homograph
    (G1999 'a gathering, concourse, tumult' - G20447
    'superintendence, attention'); any future homograph
    reuses it by adding a row. (b) The phrase step: a
    lemma listed in gnts_phrase_display displays the
    ruled phrase string INSTEAD of its per-lemma gloss
    -- Kit's interjection display ruling (2026-12-13):
    the spoken-cry phrases (the cry from the cross,
    Talitha cumi, Maranatha, Corban) display as a phrase
    unit, translation followed by the original in
    parentheses. A missing table degrades to the pass-8
    behaviour in both steps.

    Pass 11 (CR-009, 2026-12-13): one further ruled
    step runs after the phrase step. A lemma listed in
    gnts_lemma_gloss_ruling
    (build_gnts_strongs_ruling_correction.py) displays
    Kit's ruled gloss INSTEAD of the machinery gloss --
    built for the koprion correction: koprion's
    pass-10 assignment to G8071 (korion, 'coriander')
    was a false friend, and Kit ruled the rendering
    'shit' (the number is now G2874, kopria, whose
    TBESG/Abbott-Smith entry carries koprion as the
    neuter dung word, Luk.13:8). The step is
    lemma-keyed, so the machinery gloss of the shared
    number is untouched -- kopria still displays
    'dung hill'. A missing ruling table degrades to
    the pass-10 behaviour."""
    global _GNTS_BRIDGE_GLOSS
    if _GNTS_BRIDGE_GLOSS is not None:
        return _GNTS_BRIDGE_GLOSS
    b = bible()
    try:
        gloss_of = {}
        for r in b.execute(
                'SELECT strongs, gloss, COUNT(*) AS n FROM lxx_words '
                'WHERE strongs IS NOT NULL AND gloss IS NOT NULL '
                'AND gloss <> %s GROUP BY strongs, gloss', ('',)):
            if r['strongs'] not in gloss_of or \
                    r['n'] > gloss_of[r['strongs']][0]:
                gloss_of[r['strongs']] = (r['n'], r['gloss'])
        bridge_rows = b.execute(
            'SELECT lemma, strongs FROM gnts_lemma_strongs '
            'WHERE strongs IS NOT NULL').fetchall()
        out = {}
        for r in bridge_rows:
            g = gloss_of.get(r['strongs'])
            if g:
                out[r['lemma']] = g[1]
        try:
            fallback_of = {}
            for r in b.execute(
                    'SELECT strongs, gloss_brief, gloss_long '
                    'FROM strongs_gloss_fallback'):
                fb = r['gloss_brief'] or r['gloss_long']
                if fb:
                    fallback_of[r['strongs']] = fb
            for r in bridge_rows:
                if r['lemma'] not in out:
                    fb = fallback_of.get(r['strongs'])
                    if fb:
                        out[r['lemma']] = fb
        except Exception:
            try:
                b.rollback()
            except Exception:
                pass
        try:
            tbesg_of = {}
            for r in b.execute(
                    'SELECT strongs, gloss '
                    'FROM strongs_gloss_fallback_tbesg'):
                if r['gloss']:
                    tbesg_of[r['strongs']] = r['gloss']
            for r in bridge_rows:
                if r['lemma'] not in out:
                    tg = tbesg_of.get(r['strongs'])
                    if tg:
                        out[r['lemma']] = tg
        except Exception:
            try:
                b.rollback()
            except Exception:
                pass
        try:
            meaning_of = {}
            for r in b.execute(
                    'SELECT strongs, meaning '
                    'FROM strongs_name_meaning'):
                if r['meaning']:
                    meaning_of[r['strongs']] = r['meaning']
            for r in bridge_rows:
                if r['lemma'] in out:
                    mn = meaning_of.get(r['strongs'])
                    if mn:
                        out[r['lemma']] = out[r['lemma']] + \
                            ' (' + mn + ')'
        except Exception:
            try:
                b.rollback()
            except Exception:
                pass
        try:
            dual_of = {}
            for r in b.execute(
                    'SELECT strongs, gloss_primary, '
                    'gloss_secondary FROM strongs_gloss_dual'):
                if r['gloss_primary'] and r['gloss_secondary']:
                    dual_of[r['strongs']] = (r['gloss_primary'],
                                              r['gloss_secondary'])
            for r in bridge_rows:
                d = dual_of.get(r['strongs'])
                if d:
                    out[r['lemma']] = d[0] + ' - ' + d[1]
        except Exception:
            try:
                b.rollback()
            except Exception:
                pass
        try:
            phrase_of = {}
            for r in b.execute(
                    'SELECT lemma, display '
                    'FROM gnts_phrase_display'):
                if r['display']:
                    phrase_of[r['lemma']] = r['display']
            for r in bridge_rows:
                pd = phrase_of.get(r['lemma'])
                if pd:
                    out[r['lemma']] = pd
        except Exception:
            try:
                b.rollback()
            except Exception:
                pass
        try:
            ruling_of = {}
            for r in b.execute(
                    'SELECT lemma, gloss '
                    'FROM gnts_lemma_gloss_ruling'):
                if r['gloss']:
                    ruling_of[r['lemma']] = r['gloss']
            for r in bridge_rows:
                rg = ruling_of.get(r['lemma'])
                if rg:
                    out[r['lemma']] = rg
        except Exception:
            try:
                b.rollback()
            except Exception:
                pass
        _GNTS_BRIDGE_GLOSS = out
    except Exception:
        _GNTS_BRIDGE_GLOSS = {}
    return _GNTS_BRIDGE_GLOSS


_GREEK_LEX = None


def _greek_lex():
    global _GREEK_LEX
    if _GREEK_LEX is not None:
        return _GREEK_LEX
    from collections import Counter
    b = bible()
    best = {}
    for col in ('lemma', 'gloss'):
        cnt = {}
        for r in b.execute(
                f'SELECT strongs, {col} AS val, COUNT(*) AS n '
                f'FROM lxx_words WHERE strongs IS NOT NULL '
                f'AND {col} IS NOT NULL AND {col} <> %s '
                f'GROUP BY strongs, {col}', ('',)):
            key = (r['strongs'], col)
            if key not in cnt or r['n'] > cnt[key][0]:
                cnt[key] = (r['n'], r['val'])
        for (strongs, _c), (_n, val) in cnt.items():
            best.setdefault(strongs, {})[col] = val
    _GREEK_LEX = best
    return best


_GREEK_PHRASES = None


# ---------------------------------------------------------------------------
# Word-page rendering-list cleanup (QA audit 2026-11-11, defects CR-1/CR-3).
#
# The aggregated phrase lists behind /api/word carried ~19.5% noise
# (graded sample, n=430): the phrase builders shed a clause's function
# words onto content words, so cards offered "of", "that", "If", "who"
# as renderings of G2424 and 12/12 debris for H3068. Two display-layer
# rules, applied ONLY at the /api/word serve sites (the editor's
# drop-down indices are stored choice bytes and must never shift):
#   CR-1  drop a phrase made only of closed-class function tokens,
#         unless the Strong's itself is a function-class lexeme
#         (kai -> "and" is a real rendering; David -> "of" is not).
#   CR-3  drop a phrase that merely repeats a shorter token block
#         ("Holy holy holy", "month the month") -- one occurrence's
#         phrase absorbing its neighbours; the single form is listed
#         on its own line.
# Function-class lexemes are derived from the corpus itself (>=90% of a
# Strong's occurrences carry a function part of speech: OSHB head POS
# for Hebrew/Aramaic, Robinson morph class for Greek), cached per DB
# like the phrase maps. Some ambiguous English tokens are deliberately
# NOT treated as function words because they carry content for real
# lexemes: "one" (numerals), "said"/"saith" (H559), "do" (G4160,
# H6213), "will" (G2307/G2309), "behold" (G2657).
_FUNC_TOKENS = frozenset("""
a an the of to in on for by with from at into unto upon over under
through against among between before after about as and or but that if
when while because than he she it they we you i him her them us me his hers
its their our your my mine who whom whose which this these those
himself herself itself themselves is are was were be been being am
does did have has had shall would can could may might must let not no
even also then there here so yet now thee thou thy thine ye o oh per
via toward towards within without beside besides off up down out away
since until till lest either neither both each every any some none
nor""".split())
_DUP_JOINERS = frozenset({'and', 'the', 'to'})
_OT_FUNC_POS = frozenset('CRTPDS')
_NT_FUNC_CLASS = frozenset({
    'CONJ', 'PREP', 'PRT', 'ADV', 'P', 'T', 'D', 'C', 'COND', 'K', 'S',
    'I', 'Q', 'R', 'X', 'INJ'})
_FUNCTION_LEXEMES = {}


def _phrase_tokens(phrase):
    return [t for t in re.split(r"[^a-z']+", phrase.lower())
            if t and t != "'"]


def _oshb_head_pos(pattern):
    """Head part of speech of an OSHB morph pattern: the main segment's
    POS letter, skipping prefix clitics and stopping at a suffix."""
    head = None
    for seg in pattern[1:].split('/'):
        if not seg:
            continue
        letter = seg[0]
        if letter == 'S':
            break
        if letter in 'VNAPD':
            head = letter
        elif head is None:
            head = letter
    return head


def _function_lexemes(db=None):
    if BIBLE_DB not in _FUNCTION_LEXEMES:
        db = db or bible()
        counts = {}
        for row in db.execute(
                'SELECT w.strongs AS s, mp.pattern AS p, COUNT(*) AS n '
                'FROM words w JOIN morph_patterns mp '
                'ON mp.pattern_id = w.morph_pattern_id '
                'WHERE w.strongs IS NOT NULL AND mp.pattern IS NOT NULL '
                'GROUP BY w.strongs, mp.pattern'):
            head = _oshb_head_pos(row['p'])
            if head:
                c = counts.setdefault(row['s'], [0, 0])
                c[1] += row['n']
                if head in _OT_FUNC_POS:
                    c[0] += row['n']
        for row in db.execute(
                'SELECT strongs AS s, morph AS m, COUNT(*) AS n '
                'FROM gnt_words WHERE strongs IS NOT NULL '
                'AND morph IS NOT NULL GROUP BY strongs, morph'):
            c = counts.setdefault(row['s'], [0, 0])
            c[1] += row['n']
            if row['m'].split('-')[0] in _NT_FUNC_CLASS:
                c[0] += row['n']
        _FUNCTION_LEXEMES[BIBLE_DB] = {
            s for s, (f, t) in counts.items() if t and f / t >= 0.9}
    return _FUNCTION_LEXEMES[BIBLE_DB]


def _is_dup_phrase(phrase):
    t = [x for x in _phrase_tokens(phrase) if x not in _DUP_JOINERS]
    n = len(t)
    if n < 2:
        return False
    for m in range(1, n // 2 + 1):
        if n % m == 0 and t == t[:m] * (n // m):
            return True
    return False


def _clean_phrases(phrases, strongs):
    """CR-1/CR-3 filter for one word-page rendering list. Order and the
    surviving phrases are untouched; callers slice to 12 afterwards so
    deeper legitimate phrases backfill the freed slots."""
    func = strongs in _function_lexemes()
    out = []
    for p in phrases:
        if _is_dup_phrase(p):
            continue
        if not func:
            t = _phrase_tokens(p)
            if t and all(x in _FUNC_TOKENS for x in t):
                continue
        out.append(p)
    return out


def _greek_phrases():
    """Strong's -> {'kjv': [phrases by frequency], 'ylt': [...]} for NT
    words, aggregated corpus-wide from the CrossWire alignment (KJV)
    and the computed bridge (Young's). Feeds the word page's Renderings
    panel so it no longer depends on which verses the reader happened
    to open first (Kit's 1 Cor 1:11 screenshot, 2026-11-03: G4012's
    Young's panel was empty although the word occurs 304 times)."""
    global _GREEK_PHRASES
    if _GREEK_PHRASES is not None:
        return _GREEK_PHRASES
    from collections import Counter, defaultdict
    b = bible()
    kjv_acc = defaultdict(Counter)
    slots = defaultdict(list)
    s_of = {}
    for r in b.execute(
            'SELECT a.corpus_verse_id AS vid, a.gnt_position AS pos, '
            'a.kjv_pos AS kp, k.kjv_word AS word, gw.strongs AS s '
            'FROM gnt_alignment a '
            'JOIN kjv_words k ON k.verse_id=a.corpus_verse_id '
            'AND k.kjv_pos=a.kjv_pos '
            'JOIN gnt_verses gv ON gv.corpus_verse_id=a.corpus_verse_id '
            'JOIN gnt_words gw ON gw.gnt_verse_id=gv.gnt_verse_id '
            'AND gw.position=a.gnt_position'):
        slots[(r['vid'], r['pos'])].append((r['kp'], r['word']))
        s_of[(r['vid'], r['pos'])] = r['s']
    for key, toks in slots.items():
        phrase = ' '.join(w for _kp, w in sorted(toks))
        if phrase:
            kjv_acc[s_of[key]][phrase] += 1
    ylt_acc = defaultdict(Counter)
    slots = defaultdict(list)
    s_of = {}
    for r in b.execute(
            'SELECT y.gnt_verse_id AS gid, y.gnt_position AS pos, '
            'y.ylt_word_pos AS yp, y.ylt_word AS word, gw.strongs AS s '
            'FROM gnt_ylt_renderings y '
            'JOIN gnt_words gw ON gw.gnt_verse_id=y.gnt_verse_id '
            'AND gw.position=y.gnt_position'):
        slots[(r['gid'], r['pos'])].append((r['yp'], r['word']))
        s_of[(r['gid'], r['pos'])] = r['s']
    for key, toks in slots.items():
        phrase = ' '.join(w for _yp, w in sorted(toks))
        if phrase:
            ylt_acc[s_of[key]][phrase] += 1
    out = {}
    for s in set(kjv_acc) | set(ylt_acc):
        out[s] = {
            # Retain 48, not 12: api_word cleans the lists (CR-1/CR-3)
            # and slices to 12, so legitimate phrases backfill.
            'kjv': [p for p, _n in kjv_acc[s].most_common(48)],
            'ylt': [p for p, _n in ylt_acc[s].most_common(48)],
        }
    _GREEK_PHRASES = out
    return out


def _api_verse_nt(n, c, v, vrow, with_variants=True):
    verse_id = vrow['verse_id']
    b = bible()
    gv = b.execute(
        'SELECT gnt_verse_id, text FROM gnt_verses '
        'WHERE corpus_verse_id=%s', (verse_id,)).fetchone()
    greek_words = []
    kjv_sentence = []
    variants = []
    if gv:
        gid = gv['gnt_verse_id']
        al = {}
        for r in b.execute(
                'SELECT a.gnt_position, k.kjv_word FROM gnt_alignment a '
                'JOIN kjv_words k ON k.verse_id=a.corpus_verse_id '
                'AND k.kjv_pos=a.kjv_pos WHERE a.corpus_verse_id=%s '
                'ORDER BY a.gnt_position, k.kjv_pos', (verse_id,)):
            al.setdefault(r['gnt_position'], []).append(r['kjv_word'])
        yl = {}
        for r in b.execute(
                'SELECT gnt_position, ylt_word FROM gnt_ylt_renderings '
                'WHERE gnt_verse_id=%s ORDER BY gnt_position, '
                'ylt_word_pos', (gid,)):
            yl.setdefault(r['gnt_position'], []).append(r['ylt_word'])
        lex = _greek_lex()
        for w in b.execute(
                'SELECT position, surface, beta, strongs, morph '
                'FROM gnt_words WHERE gnt_verse_id=%s ORDER BY position',
                (gid,)):
            entry = lex.get(w['strongs'], {})
            greek_words.append({
                'pos': w['position'], 'greek': w['surface'],
                'translit': w['beta'], 'strongs': w['strongs'],
                'morph': w['morph'], 'lemma': entry.get('lemma'),
                'gloss': entry.get('gloss', ''),
                'kjv': ' '.join(al.get(w['position'], [])) or None,
                'ylt': ' '.join(yl.get(w['position'], [])) or None,
                'ylt_computed': True})
        gal = {}
        for r in b.execute(
                'SELECT kjv_pos, MIN(gnt_position) AS gp '
                'FROM gnt_alignment WHERE corpus_verse_id=%s '
                'GROUP BY kjv_pos', (verse_id,)):
            gal[r['kjv_pos']] = r['gp']
        kjv_sentence = [
            {'word': k['kjv_word'],
             'supplied': k['kjv_pos'] not in gal,
             'greek_pos': gal.get(k['kjv_pos'])}
            for k in b.execute(
                'SELECT kjv_pos, kjv_word FROM kjv_words '
                'WHERE verse_id=%s ORDER BY kjv_pos',
                (verse_id,)).fetchall()]
        if with_variants:
            texts = {}
            for tbl, trad in (('gntb_verses', 'byz'),
                              ('gnts_verses', 'sbl')):
                r = b.execute(
                    f'SELECT text FROM {tbl} WHERE corpus_verse_id=%s',
                    (verse_id,)).fetchone()
                texts[trad] = r['text'] if r else None
            for r in b.execute(
                    'SELECT tradition, status, detail FROM gnt_variants '
                    'WHERE corpus_verse_id=%s ORDER BY tradition',
                    (verse_id,)):
                variants.append({
                    'tradition': r['tradition'], 'status': r['status'],
                    'detail': r['detail'],
                    'text': texts.get(r['tradition'])
                    if r['status'] == 'variant' else None})
    ylt_row = b.execute('SELECT text FROM ylt_verses WHERE verse_id=%s',
                        (verse_id,)).fetchone()
    greek_words_variants = None
    if gv and with_variants:
        greek_words_variants = {}
        lex = _greek_lex()
        lemma_gloss = _greek_lemma_gloss()
        for tbl, key in (('gntb', 'byz'), ('gnts', 'sbl')):
            vr = b.execute(
                f'SELECT gnt_verse_id FROM {tbl}_verses '
                'WHERE corpus_verse_id=%s', (verse_id,)).fetchone()
            if not vr:
                greek_words_variants[key] = None
                continue
            # The tradition's own phrases, from its alignment bridge
            # ({tbl}_alignment -> KJV words; {tbl}_ylt_renderings ->
            # computed Young's), mirroring the TR construction above.
            tal = {}
            for r in b.execute(
                    f'SELECT a.{tbl}_position AS pos, k.kjv_word '
                    f'FROM {tbl}_alignment a '
                    'JOIN kjv_words k ON k.verse_id=a.corpus_verse_id '
                    'AND k.kjv_pos=a.kjv_pos WHERE a.corpus_verse_id=%s '
                    f'ORDER BY a.{tbl}_position, k.kjv_pos', (verse_id,)):
                tal.setdefault(r['pos'], []).append(r['kjv_word'])
            tyl = {}
            for r in b.execute(
                    f'SELECT {tbl}_position AS pos, ylt_word '
                    f'FROM {tbl}_ylt_renderings '
                    f'WHERE {tbl}_verse_id=%s '
                    f'ORDER BY {tbl}_position, ylt_word_pos',
                    (vr['gnt_verse_id'],)):
                tyl.setdefault(r['pos'], []).append(r['ylt_word'])
            if key == 'byz':
                rows = b.execute(
                    'SELECT position, surface, strongs, morph '
                    'FROM gntb_words WHERE gnt_verse_id=%s '
                    'ORDER BY position', (vr['gnt_verse_id'],)).fetchall()
                greek_words_variants[key] = [
                    {'pos': w['position'], 'greek': w['surface'],
                     'translit': None, 'strongs': w['strongs'],
                     'morph': w['morph'], 'lemma': None,
                     'gloss': lex.get(w['strongs'], {}).get('gloss', ''),
                     'kjv': ' '.join(tal.get(w['position'], [])) or None,
                     'ylt': ' '.join(tyl.get(w['position'], [])) or None,
                     'ylt_computed': True}
                    for w in rows]
            else:
                rows = b.execute(
                    'SELECT position, surface, lemma_source, morph '
                    'FROM gnts_words WHERE gnt_verse_id=%s '
                    'ORDER BY position', (vr['gnt_verse_id'],)).fetchall()
                greek_words_variants[key] = [
                    {'pos': w['position'], 'greek': w['surface'],
                     'translit': None, 'strongs': None,
                     'morph': w['morph'], 'lemma': w['lemma_source'],
                     'gloss': _gnts_bridge_gloss().get(
                         w['lemma_source'],
                         lemma_gloss.get(w['lemma_source'], '')),
                     'kjv': ' '.join(tal.get(w['position'], [])) or None,
                     'ylt': ' '.join(tyl.get(w['position'], [])) or None,
                     'ylt_computed': True}
                    for w in rows]
    return {
        'book_id': n, 'book_name': book_name(n), 'chapter': c,
        'verse': v, 'ref': f'{book_name(n)} {c}:{v}',
        'testament': 'NT',
        'words': [],
        'greek_tradition': 'TR',
        'greek_text': gv['text'] if gv else None,
        'greek_words': greek_words,
        'greek_words_variants': greek_words_variants,
        'greek_lexicon': 'derived from LXX word data (most frequent '
                         'lemma/gloss per Strong\'s number)',
        'kjv_sentence': kjv_sentence,
        'ylt_text': ylt_row['text'] if ylt_row else None,
        'greek_variants': variants,
        'witnesses': [],
    }


def _api_lxx_field(verse_id):
    """LXX witness for an OT verse via the numbering crosswalk.
    Daniel (book 27) has two mapped traditions: DanTh is primary
    (Kit's ruling), the Old Greek rides as 'lxx_alt'."""
    b = bible()
    rows = b.execute(
        'SELECT x.osis, x.lxx_verse_id, lb.tradition, lv.text '
        'FROM lxx_crosswalk x '
        'JOIN lxx_books lb ON lb.osis = x.osis '
        'JOIN lxx_verses lv ON lv.verse_id = x.lxx_verse_id '
        'WHERE x.mt_verse_id=%s AND x.relation=%s',
        (verse_id, 'same')).fetchall()
    if not rows:
        return None, None
    primary = next((r for r in rows if r['osis'] == 'DanTh'), rows[0])
    alt = next((r for r in rows if r is not primary), None)

    def pack(r):
        return {'osis': r['osis'], 'tradition': r['tradition'],
                'text': r['text'],
                'text_note': 'assembled from word surfaces'}
    return pack(primary), (pack(alt) if alt else None)


def _api_verse(n, c, v, with_variants=True):
    vrow = verse_row(n, c, v)
    if not vrow:
        return None
    if n >= 40:
        return _api_verse_nt(n, c, v, vrow, with_variants)
    verse_id = vrow['verse_id']
    b = bible()
    words = b.execute(f'''SELECT {WORD_COLS} {WORD_JOINS}
        JOIN verses vv ON vv.verse_id=w.verse_id
        WHERE vv.book_id=%s AND vv.chapter=%s AND vv.verse=%s
        ORDER BY w.word_pos''', (n, c, v)).fetchall()
    _, kjv_wp, _, ylt_wp = lemma_phrases()
    # noun number per word (for the number-aware gloss), one query
    noun_num = {}
    if words:
        ids = [w['word_id'] for w in words]
        ph = ', '.join(['%s'] * len(ids))
        for r in b.execute(
                'SELECT w.word_id, s.number_name FROM words w '
                'JOIN morph_segments s ON s.pattern_id=w.morph_pattern_id '
                f'WHERE s.pos_name=%s AND w.word_id IN ({ph})',
                ['noun'] + ids):
            noun_num[r['word_id']] = r['number_name']
    # KJV sentence in English word order; supplied = no Hebrew alignment
    al = {r['kjv_word_id']: r['hebrew_word_id'] for r in b.execute(
        'SELECT kjv_word_id, hebrew_word_id FROM word_alignment '
        'WHERE verse_id=%s AND kjv_word_id IS NOT NULL', (verse_id,))}
    poss = {r['word_id']: r['word_pos'] for r in words}
    kjv_sentence = [
        {'word': k['kjv_word'],
         'supplied': k['kjv_word_id'] not in al,
         'heb_pos': poss.get(al.get(k['kjv_word_id']))}
        for k in b.execute(
            'SELECT kjv_word_id, kjv_word FROM kjv_words '
            'WHERE verse_id=%s ORDER BY kjv_pos', (verse_id,)).fetchall()]
    witnesses = [
        {'witness': r['witness'],
         'label': _WITNESS_LABELS.get(r['witness'], r['witness']),
         'kind': 'verse_text', 'words': r['words'],
         'note': r['text_translit'] or ''}
        for r in verse_witness_rows(verse_id)]
    witnesses += [
        {'witness': r['witness'],
         'label': _WITNESS_LABELS.get(r['witness'], r['witness']),
         'kind': r['note_kind'], 'note': r['note_text']}
        for r in verse_note_rows(verse_id)]
    lxx, lxx_alt = (_api_lxx_field(verse_id) if with_variants
                    else (None, None))
    sent_text = ' '.join(k['word'] for k in kjv_sentence).lower()
    ylt_row = b.execute('SELECT text FROM ylt_verses WHERE verse_id=%s',
                        (verse_id,)).fetchone()
    return {
        'book_id': n, 'book_name': book_name(n), 'chapter': c, 'verse': v,
        'ref': f'{book_name(n)} {c}:{v}',
        'testament': 'OT',
        'ylt_text': ylt_row['text'] if ylt_row else None,
        'words': [_api_word(w, kjv_wp, ylt_wp, with_variants,
                            noun_num.get(w['word_id']), sent_text)
                  for w in words],
        'kjv_sentence': kjv_sentence,
        'witnesses': witnesses,
        'lxx': lxx,
        'lxx_alt': lxx_alt,
    }


@app.route('/api/verse/<int:n>/<int:c>/<int:v>')
def api_verse(n, c, v):
    data = _api_verse(n, c, v)
    if data is None:
        return _api_json({'error': 'not found', 'detail': 'unknown verse'}, 404)
    return _api_json(data)


@app.route('/api/chapter/<int:n>/<int:c>')
def api_chapter(n, c):
    rows = bible().execute(
        f'''SELECT vv.verse FROM verses vv
            WHERE vv.book_id=%s AND vv.chapter=%s {_WORDS_EXIST}
            ORDER BY vv.verse''', (n, c)).fetchall()
    if not rows:
        return _api_json({'error': 'not found', 'detail': 'unknown chapter'}, 404)
    # per-word variants omitted in chapter payloads (size); the verse
    # endpoint carries them
    return _api_json({
        'book_id': n, 'book_name': book_name(n), 'chapter': c,
        'verses': [_api_verse(n, c, r['verse'], with_variants=False)
                   for r in rows]})


@app.route('/api/word/<strongs>')
def api_word(strongs):
    b = bible()
    s = strongs.strip()
    if s.upper().startswith('G') and s[1:].isdigit():
        s = 'G' + s[1:]
        entry = _greek_lex().get(s, {})
        occ_rows = b.execute(
            'SELECT gv.book_id, gv.chapter, gv.verse, COUNT(*) AS n '
            'FROM gnt_words w JOIN gnt_verses gv '
            'ON gv.gnt_verse_id = w.gnt_verse_id '
            'WHERE w.strongs=%s GROUP BY gv.book_id, gv.chapter, '
            'gv.verse ORDER BY gv.book_id, gv.chapter, gv.verse '
            'LIMIT 500', (s,)).fetchall()
        if not occ_rows:
            return _api_json({'error': 'not found',
                              'detail': 'unknown strongs'}, 404)
        surf = b.execute(
            'SELECT surface, COUNT(*) AS n FROM gnt_words '
            'WHERE strongs=%s GROUP BY surface ORDER BY n DESC '
            'LIMIT 1', (s,)).fetchone()
        total = b.execute(
            'SELECT COUNT(DISTINCT gv.gnt_verse_id) AS n FROM gnt_words w '
            'JOIN gnt_verses gv ON gv.gnt_verse_id = w.gnt_verse_id '
            'WHERE w.strongs=%s', (s,)).fetchone()['n']
        lxx_n = b.execute(
            'SELECT COUNT(*) AS n FROM lxx_words WHERE strongs=%s',
            (s,)).fetchone()['n']
        gph = _greek_phrases().get(s, {})
        return _api_json({
            'strongs': s,
            'greek': surf['surface'] if surf else None,
            'lemma': entry.get('lemma'),
            'gloss': entry.get('gloss', ''),
            'kjv_phrases': _clean_phrases(gph.get('kjv', []), s)[:12],
            'ylt_phrases': _clean_phrases(gph.get('ylt', []), s)[:12],
            'ylt_computed': True,
            'greek_lexicon': 'derived from LXX word data (most '
                             'frequent lemma/gloss per Strong\'s '
                             'number)',
            'occurrence_count': total,
            'lxx_occurrence_count': lxx_n,
            'occurrences': [
                {'book_id': r['book_id'], 'chapter': r['chapter'],
                 'verse': r['verse'],
                 'ref': f"{book_name(r['book_id'])} {r['chapter']}:"
                        f"{r['verse']}"}
                for r in occ_rows]})
    w = b.execute(f'SELECT {WORD_COLS} {WORD_JOINS} WHERE w.strongs=%s '
                  'ORDER BY w.word_id LIMIT 1', (s,)).fetchone()
    if not w and s.isdigit():
        s = 'H' + s
        w = b.execute(f'SELECT {WORD_COLS} {WORD_JOINS} WHERE w.strongs=%s '
                      'ORDER BY w.word_id LIMIT 1', (s,)).fetchone()
    if not w:
        return _api_json({'error': 'not found', 'detail': 'unknown strongs'}, 404)
    kjv_lp, _, ylt_lp, _ = lemma_phrases()
    lk = lemma_key(w)
    gloss = _api_gloss(w)
    occ = b.execute('''SELECT COUNT(DISTINCT vv.verse_id) AS n
        FROM words w2 JOIN verses vv ON vv.verse_id=w2.verse_id
        WHERE w2.strongs=%s''', (s,)).fetchone()['n']
    occ_rows = b.execute('''SELECT DISTINCT vv.book_id, vv.chapter, vv.verse
        FROM words w2 JOIN verses vv ON vv.verse_id=w2.verse_id
        WHERE w2.strongs=%s
        ORDER BY vv.book_id, vv.chapter, vv.verse LIMIT 500''',
        (s,)).fetchall()
    # Word-page variants are a LEXEME-level summary: variant rows are
    # stored per occurrence, so aggregate the distinct textual rows
    # over the first 50 occurrences (verse payloads stay exact).
    agg, seen = [], set()
    for ow in b.execute(
            f'SELECT {WORD_COLS} {WORD_JOINS} WHERE w.strongs=%s '
            'ORDER BY w.word_id LIMIT 50', (s,)).fetchall():
        for r in word_variant_rows(ow['word_id'], ow['letters']):
            if r['variant_kind'] != 'textual':
                continue
            key = (r['witness'], r['variant_text'] or r['unpointed'])
            if key in seen:
                continue
            seen.add(key)
            agg.append({'seq': r['variant_seq'],
                        'kind': r['variant_kind'],
                        'type': r['variant_type'],
                        'witness': r['witness'],
                        'convention': r['convention'],
                        'text': r['variant_text'] or r['unpointed']})
        if len(agg) >= 12:
            break
    return _api_json({
        'strongs': s,
        'hebrew': w['pointed'] or w['unpointed'],
        'unpointed': w['unpointed'],
        'xlit': None,
        'gloss': gloss,
        'morph': w['morph'],
        'root': w['base_word'],
        'variants': agg[:12],
        'kjv_phrases': _clean_phrases(kjv_lp.get(lk, []), s)[:12],
        'ylt_phrases': _clean_phrases(ylt_lp.get(lk, []), s)[:12],
        'ylt_computed': True,
        'occurrence_count': occ,
        'occurrences': [
            {'book_id': r['book_id'], 'chapter': r['chapter'],
             'verse': r['verse'],
             'ref': f"{book_name(r['book_id'])} {r['chapter']}:{r['verse']}"}
            for r in occ_rows]})


@app.route('/api/word-options')
def api_word_options():
    """Return legacy dropdown phrase groups for a bounded set of Hebrew word IDs.

    This is a public, read-only corpus endpoint. It deliberately returns the
    lemma key as well as phrase groups so clients can preserve root-code
    fallback semantics for Hebrew words without a Strong's identifier.
    """
    raw_ids = (request.args.get('wordIds') or '').split(',')
    if not raw_ids or len(raw_ids) > 100 or any(not x.isdigit() for x in raw_ids):
        return _api_json({'error': 'wordIds must contain 1–100 numeric IDs'}, 400)
    word_ids = sorted({int(x) for x in raw_ids})
    if not word_ids or any(not 1 <= wid <= N_WORDS for wid in word_ids):
        return _api_json({'error': 'wordIds contains an out-of-range word ID'}, 400)

    db = bible()
    rows = db.execute(
        f'SELECT {WORD_COLS} {WORD_JOINS} WHERE w.word_id = ANY(%s) ORDER BY w.word_id',
        (word_ids,)).fetchall()
    kjv_lp, _, ylt_lp, _ = lemma_phrases(db)
    response = _api_json({
        'words': [{
            'wid': row['word_id'],
            'lemma': lemma_key(row),
            'strongs': row['strongs'],
            'kjv_phrases': kjv_lp.get(lemma_key(row), [])[:N_PHRASES],
            'ylt_phrases': ylt_lp.get(lemma_key(row), [])[:N_PHRASES],
        } for row in rows]
    })
    # The byte choice index depends on the exact phrase ordering. Do not let
    # browser or service-worker caches serve an older ordering to an editor.
    response.headers['Cache-Control'] = 'no-store'
    return response


@app.route('/api/search')
def api_search():
    import json as _json
    import urllib.request
    q = (request.args.get('q') or '').strip()
    if not q:
        return _api_json({'error': 'q required'}, 400)
    corpus = (request.args.get('corpus') or 'en').strip().lower()
    if corpus not in ('en', 'he', 'el'):
        return _api_json({'error': 'corpus must be en, he or el'}, 400)
    try:
        limit = max(1, min(25, int(request.args.get('limit', 10))))
    except ValueError:
        limit = 10
    try:
        req = urllib.request.Request(
            'http://127.0.0.1:11434/api/embeddings',
            data=_json.dumps({'model': 'bge-m3',
                              'prompt': q}).encode(),
            headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=20) as resp:
            emb = _json.loads(resp.read())['embedding']
        # The verse stores queried below were rebuilt with bge-m3
        # (1024-dim) on 2026-12-21; the nomic-embed-text vectors
        # (768-dim) survive only in the *_nomic768 archive tables.
        # Embedding this query with nomic made pgvector raise
        # "different vector dimensions 1024 and 768" -> HTTP 500.
        if len(emb) != 1024:
            raise ValueError('unexpected embedding dimensions')
    except Exception:
        return _api_json(
            {'error': 'embedding service unavailable'}, 503)
    vec = '[' + ','.join(repr(float(x)) for x in emb) + ']'
    if corpus == 'en':
        rows = bible().execute('''SELECT s.verse_id, s.chunk,
                1 - (s.embedding <=> %s::vector) AS score,
                vv.book_id, vv.chapter, vv.verse, bk.name_en
            FROM ylt_verses_embedding_store s
            JOIN verses vv ON vv.verse_id=s.verse_id
            JOIN books bk ON bk.book_id=vv.book_id
            ORDER BY s.embedding <=> %s::vector LIMIT %s''',
            (vec, vec, limit)).fetchall()
        return _api_json([
            {'book_id': r['book_id'], 'chapter': r['chapter'],
             'verse': r['verse'],
             'ref': f"{r['name_en']} {r['chapter']}:{r['verse']}",
             'score': round(float(r['score']), 4),
             'snippet': r['chunk'], 'source': 'ylt-computed'}
            for r in rows])
    store = ('hebrew_verses_embedding_store' if corpus == 'he'
             else 'greek_verses_embedding_store')
    source = 'hebrew-text' if corpus == 'he' else 'greek-text'
    rows = bible().execute(f'''SELECT t.verse_id, t.chunk, t.score,
                vv.book_id, vv.chapter, vv.verse, bk.name_en,
                y.chunk AS ylt_chunk
            FROM (SELECT DISTINCT ON (s.verse_id) s.verse_id, s.chunk,
                    1 - (s.embedding <=> %s::vector) AS score,
                    s.embedding <=> %s::vector AS dist
                FROM {store} s
                ORDER BY s.verse_id, s.embedding <=> %s::vector) t
            JOIN verses vv ON vv.verse_id = t.verse_id
            JOIN books bk ON bk.book_id = vv.book_id
            LEFT JOIN ylt_verses_embedding_store y
                ON y.verse_id = t.verse_id AND y.chunk_seq = 0
            ORDER BY t.dist LIMIT %s''',
        (vec, vec, vec, limit)).fetchall()
    return _api_json([
        {'book_id': r['book_id'], 'chapter': r['chapter'],
         'verse': r['verse'],
         'ref': f"{r['name_en']} {r['chapter']}:{r['verse']}",
         'score': round(float(r['score']), 4),
         'snippet': r['chunk'], 'source': source,
         'ylt_snippet': r['ylt_chunk']}
        for r in rows])

@app.route('/api/search/variants')
def api_search_variants():
    """Search reconstructed Hebrew spelling-variant embeddings.

    The index is separate from the YLT verse index. It contains one 768-dim
    vector per spelling-variant key and is queried only when the deployment
    explicitly configures BIBLE_VARIANT_SEARCH_DATABASE_URL.
    """
    import json as _json
    import unicodedata
    import urllib.request

    q = (request.args.get('q') or '').strip()
    if not q:
        return _api_json({'error': 'q required'}, 400)

    # Embeddings were built from unpointed letters. Strip Hebrew combining
    # marks so pointed user input is embedded in the same representation.
    normalized_q = ''.join(
        ch for ch in unicodedata.normalize('NFKC', q)
        if unicodedata.category(ch) != 'Mn').strip()
    if not any('\u05D0' <= ch <= '\u05EA' or '\u05F0' <= ch <= '\u05F4'
               for ch in normalized_q):
        return _api_json({'error': 'Hebrew spelling query required'}, 400)

    try:
        limit = max(1, min(25, int(request.args.get('limit', 10))))
    except ValueError:
        limit = 10

    if not BIBLE_VARIANT_SEARCH_DATABASE_URL:
        return _api_json({'error': 'Hebrew variant search is not configured'}, 503)

    # Exact matching is independent of Ollama. Query PostgreSQL first so a
    # temporary embedding-service outage does not hide known spellings.
    try:
        db = variant_search_db()
        db.execute('SET ivfflat.probes = 16')

        select_fields = """
            v.word_id, v.variant_seq,
            COALESCE(NULLIF(v.letters, ''), NULLIF(v.unpointed, ''),
                     NULLIF(v.variant_text, ''), w.pointed) AS spelling,
            v.letters, v.unpointed, v.variant_text, v.variant_kind,
            v.source AS variant_source, v.witness, v.convention,
            v.variant_type, v.basis,
            w.pointed, w.strongs, w.word_pos,
            vv.book_id, vv.chapter, vv.verse, bk.name_en
        """
        joins = """
            FROM word_variants v
            JOIN words w ON w.word_id = v.word_id
            JOIN verses vv ON vv.verse_id = w.verse_id
            JOIN books bk ON bk.book_id = vv.book_id
        """
        exact_rows = db.execute(
            'SELECT ' + select_fields + joins + """
            WHERE v.variant_kind = 'spelling'
              AND (v.letters = %s OR v.unpointed = %s
                   OR v.variant_text = %s
                   OR (COALESCE(v.letters, '') = ''
                       AND COALESCE(v.unpointed, '') = ''
                       AND COALESCE(v.variant_text, '') = ''
                       AND w.pointed = %s))
            ORDER BY v.word_id, v.variant_seq
            LIMIT %s
            """,
            (normalized_q, normalized_q, normalized_q, normalized_q, limit)
        ).fetchall()
    except Exception:
        return _api_json({'error': 'Hebrew variant search unavailable'}, 503)

    semantic_rows = []
    semantic_unavailable = False
    try:
        req = urllib.request.Request(
            'http://127.0.0.1:11434/api/embeddings',
            data=_json.dumps({
                'model': 'nomic-embed-text:latest',
                'prompt': normalized_q,
                # Keep the small embedding model resident between searches.
                # Measured (D3, 2026-12-18): Ollama's default 5-minute
                # unload was the dominant latency term — endpoint 6.5s
                # with a cold model vs 0.4-1.3s warm, while the exact and
                # IVFFlat SQL stages are ~0.05-0.1s warm.
                'keep_alive': '30m',
            }).encode(),
            headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=30) as resp:
            emb = _json.loads(resp.read())['embedding']
        if len(emb) != 768:
            raise ValueError('unexpected embedding dimensions')
        vec = '[' + ','.join(repr(float(x)) for x in emb) + ']'
        semantic_rows = db.execute(
            'SELECT ' + select_fields + """,
                1 - (e.embedding <=> %s::vector) AS score
            FROM word_variant_embeddings e
            JOIN word_variants v
              ON v.word_id = e.word_id AND v.variant_seq = e.variant_seq
            JOIN words w ON w.word_id = v.word_id
            JOIN verses vv ON vv.verse_id = w.verse_id
            JOIN books bk ON bk.book_id = vv.book_id
            WHERE v.variant_kind = 'spelling'
            ORDER BY e.embedding <=> %s::vector
            LIMIT %s
            """,
            (vec, vec, limit * 3)
        ).fetchall()
    except Exception as exc:
        semantic_unavailable = True
        if not exact_rows:
            if isinstance(exc, ValueError):
                return _api_json({'error': 'unexpected embedding dimensions'}, 502)
            return _api_json({'error': 'Hebrew variant embedding search unavailable'}, 503)

    results = []
    seen = set()

    def pack(row, match_type, score=None):
        spelling = row['spelling'] or ''
        return {
            'word_id': row['word_id'],
            'variant_seq': row['variant_seq'],
            'spelling': spelling,
            'letters': row['letters'],
            'unpointed': row['unpointed'],
            'variant_text': row['variant_text'],
            'pointed': row['pointed'],
            'strongs': row['strongs'],
            'word_pos': row['word_pos'],
            'book_id': row['book_id'],
            'chapter': row['chapter'],
            'verse': row['verse'],
            'ref': f"{row['name_en']} {row['chapter']}:{row['verse']}",
            'score': (round(float(score), 4) if score is not None else None),
            'match_type': match_type,
            'source': 'hebrew-variant-embedding',
            'variant_source': row['variant_source'],
            'witness': row['witness'],
            'convention': row['convention'],
            'variant_type': row['variant_type'],
            'basis': row['basis'],
            'snippet': spelling,
        }

    for row in exact_rows:
        key = (row['word_id'], row['spelling'])
        if key not in seen:
            results.append(pack(row, 'exact'))
            seen.add(key)

    for row in semantic_rows:
        key = (row['word_id'], row['spelling'])
        if key not in seen:
            results.append(pack(row, 'embedding', row['score']))
            seen.add(key)
        if len(results) >= limit:
            break

    response = _api_json(results[:limit])
    if semantic_unavailable:
        response.headers['X-Hebrew-Semantic-Search'] = 'unavailable'
        response.headers['Access-Control-Expose-Headers'] = 'X-Hebrew-Semantic-Search'
    response.headers['Cache-Control'] = 'no-store'
    return response


@app.route('/interlinear')
def interlinear_default():
    return redirect(u('/interlinear/1/1/1'))

@app.route('/interlinear/<int:n>/<int:c>/<int:v>')
def interlinear(n, c, v):
    trans = current_translation()
    b = bible()
    vrow = verse_row(n, c, v)
    if not vrow:
        return 'Unknown verse', 404
    verse_id = vrow['verse_id']
    words = b.execute(f'''SELECT {WORD_COLS} {WORD_JOINS}
        JOIN verses vv ON vv.verse_id=w.verse_id
        WHERE vv.book_id=%s AND vv.chapter=%s AND vv.verse=%s
        ORDER BY w.word_pos''', (n, c, v)).fetchall()
    tid = trans['translation_id'] if trans else None
    choice_bytes = read_choices(tid) if tid else None
    others = other_options(tid) if tid else []
    var_sel = parse_variant_params()
    # resolved display Hebrew for variant-selected words
    var_text = {}
    for wid, seq in var_sel.items():
        r = b.execute('''SELECT variant_text, unpointed FROM word_variants
            WHERE word_id=%s AND variant_seq=%s''', (wid, seq)).fetchone()
        if r:
            var_text[wid] = r['variant_text'] or r['unpointed']
    wv_qs = ''.join(f'&wv={wid}:{seq}' for wid, seq in sorted(var_sel.items()))
    t_qs = f'?t={tid}' if tid else ''
    # nav drop-downs (server-rendered; JS re-fills chapter/verse dynamically)
    books = b.execute('SELECT book_id, name_en FROM books ORDER BY book_id').fetchall()
    chaps = b.execute(f'''SELECT DISTINCT vv.chapter FROM verses vv
        WHERE vv.book_id=%s {_WORDS_EXIST} ORDER BY vv.chapter''', (n,)).fetchall()
    vss = b.execute(f'''SELECT vv.verse FROM verses vv
        WHERE vv.book_id=%s AND vv.chapter=%s {_WORDS_EXIST} ORDER BY vv.verse''',
        (n, c)).fetchall()
    bopts = ''.join(f'<option value="{r["book_id"]}"'
                    f'{" selected" if r["book_id"] == n else ""}>'
                    f'{html.escape(r["name_en"])}</option>' for r in books)
    copts = ''.join(f'<option value="{r["chapter"]}"'
                    f'{" selected" if r["chapter"] == c else ""}>'
                    f'{r["chapter"]}</option>' for r in chaps)
    vopts = ''.join(f'<option value="{r["verse"]}"'
                    f'{" selected" if r["verse"] == v else ""}>'
                    f'{r["verse"]}</option>' for r in vss)
    prev = adjacent_verse(n, c, v, -1)
    nxt = adjacent_verse(n, c, v, +1)
    prev_html = (f'<a id="prev-link" href="{u(f"/interlinear/{prev[0]}/{prev[1]}/{prev[2]}")}{t_qs}">'
                 f'&larr; Prev verse</a>' if prev
                 else '<span class="dim">&larr; Prev verse</span>')
    next_html = (f'<a id="next-link" href="{u(f"/interlinear/{nxt[0]}/{nxt[1]}/{nxt[2]}")}{t_qs}">'
                 f'Next verse &rarr;</a>' if nxt
                 else '<span class="dim">Next verse &rarr;</span>')
    nav = (f'<div class="nbar" data-root="{request.script_root or ""}">'
           f'<label>Book <select id="nav-book">{bopts}</select></label>'
           f'<label>Chapter <select id="nav-ch">{copts}</select></label>'
           f'<label>Verse <select id="nav-v">{vopts}</select></label>'
           f'<button id="nav-go">Go</button>'
           f'<span class="prevnext">{prev_html} {next_html}</span></div>')
    parts = [nav]
    if not trans:
        parts.append(f'<p><b><a href="{u("/translations")}">Pick or create a translation</a></b> '
                     'to save per-word rendering choices.</p>')
    parts.append('<h2>Interlinear (Hebrew word order, right &rarr; left)</h2>')
    parts.append('<div class="interlinear">')
    for w in words:
        wid = w['word_id']
        heb = var_text.get(wid) or w['pointed'] or w['unpointed']
        vrows = word_variant_rows(wid, w['letters'])
        if len(vrows) <= 1:
            # no real variance (the surviving row is the word itself):
            # indicate none instead of a pointless drop-down (Kit 2026-09-30)
            vctl = '<span class="dim">none</span>'
        else:
            vopts2 = ['<option value="">— default (corpus) —</option>']
            for vr in vrows:
                val = f'{wid}:{vr["variant_seq"]}'
                s = ' selected' if var_sel.get(wid) == vr['variant_seq'] else ''
                disp = (vr['unpointed'] or '') + ' [' + (vr['letters'] or '') + ']'
                vopts2.append(
                    f'<option value="{val}"{s}>{html.escape(disp)} — '
                    f'{html.escape(vr["convention"] or "")} '
                    f'({html.escape(vr["variant_kind"] or "")})</option>')
            vctl = (f'<select class="wv-sel" data-wid="{wid}">'
                    f'{"".join(vopts2)}</select>')
        items = dropdown_items(w, others)
        byte = choice_bytes[wid - 1] if choice_bytes is not None else 0
        cur = effective_item(tid, w, others, byte) if trans else 0
        topts = []
        for i, (label, text) in enumerate(items):
            s = ' selected' if i == cur else ''
            topts.append(f'<option value="{i}"{s}>{html.escape(label)}</option>')
        if trans and trans['owner_id'] is not None:
            tctl = (f'''<form method="post" action="{u("/choice" + t_qs)}" style="display:inline">
<input type="hidden" name="csrf_token" value="{html.escape(csrf_token(), quote=True)}">
<input type="hidden" name="word_id" value="{wid}">
<input type="hidden" name="next" value="/interlinear/{n}/{c}/{v}{t_qs}{wv_qs}">
<select name="item" class="tr-sel">{"".join(topts)}</select>
<button type="submit">save</button>
{"<span class='saved'>✓</span>" if cur else ""}
</form>''')
        else:
            tctl = (f'''<select class="tr-prev" data-wid="{wid}">{"".join(topts)}</select>
<span class="tr-pv" id="pv-{wid}" style="font-size:.85em;color:#444"></span>''')
        parts.append(
            f'''<div class="icol">
<div class="iheb"><span class="heb big">{html.escape(heb)}</span></div>
<div class="imeta"><span class="wpos">#{w["word_pos"]}</span>
 <span class="strongs">{html.escape(w["strongs"] or "")}</span>
 <a href="{u("/word/" + str(wid) + t_qs)}" class="details-link">details</a></div>
<label class="ilabel">Variant<br>{vctl}</label>
<label class="ilabel">Translation<br>{tctl}</label>
</div>''')
    parts.append('</div>')
    parts.append(english_sentence_html(verse_id))
    parts.append(verse_scale_html(verse_id))
    js = '''
var nbar = document.querySelector('.nbar');
var APIR = nbar ? nbar.dataset.root : '';
var bookSel = document.getElementById('nav-book');
var chSel = document.getElementById('nav-ch');
var vSel = document.getElementById('nav-v');
function fillSel(sel, vals, keep) {
  sel.innerHTML = vals.map(function(x){
    return '<option value="' + x + '"' + (x == keep ? ' selected' : '') + '>' + x + '</option>';
  }).join('');
}
async function loadChapters(keepCh, keepV) {
  var r = await fetch(APIR + '/api/chapters/' + bookSel.value);
  var chaps = await r.json();
  fillSel(chSel, chaps, keepCh);
  await loadVerses(keepV);
}
async function loadVerses(keepV) {
  var r = await fetch(APIR + '/api/verses/' + bookSel.value + '/' + chSel.value);
  var vss = await r.json();
  fillSel(vSel, vss, keepV);
}
if (bookSel) bookSel.addEventListener('change', function(){ loadChapters(); });
if (chSel) chSel.addEventListener('change', function(){ loadVerses(); });
var goBtn = document.getElementById('nav-go');
if (goBtn) goBtn.addEventListener('click', function(){
  window.location = APIR + '/interlinear/' + bookSel.value + '/' + chSel.value + '/' + vSel.value + window.location.search;
});
document.querySelectorAll('.wv-sel').forEach(function(sel){
  sel.addEventListener('change', function(){
    var wid = sel.dataset.wid;
    var params = new URLSearchParams(window.location.search);
    var kept = params.getAll('wv').filter(function(x){ return x.indexOf(wid + ':') !== 0; });
    params.delete('wv');
    kept.forEach(function(x){ params.append('wv', x); });
    if (sel.value) params.append('wv', sel.value);
    window.location.search = params.toString();
  });
});
document.querySelectorAll('.tr-prev').forEach(function(sel){
  sel.addEventListener('change', function(){
    var pv = document.getElementById('pv-' + sel.dataset.wid);
    if (pv) pv.textContent = sel.value ? sel.options[sel.selectedIndex].text : '';
  });
});
'''
    parts.append(f'<script>{js}</script>')
    return render_interlinear(f'{book_name(n)} {c}:{v} — interlinear',
                              ''.join(parts), trans)


# ---------------------------------------------------------------- trilinear reader
# Kit 2026-11-25: a reading page cycling English / Hebrew / Greek line
# by line, verse by verse, with an independent version drop-down per
# language and every word hyperlinked to its card. Hebrew words link
# to the word card (/word/<word_id>); Greek words link to the Greek
# card (/gword/<strongs>, or /gword/lemma:<lemma> for SBLGNT words,
# which carry lemmas but no Strong's numbers); English words link to
# the card of the original-language word they render wherever the
# alignment data gives one. Unaligned KJV words are supplied words
# and print in italics, the KJV's own convention.

TRI_CSS = '''
.tri{max-width:680px;margin:0 auto;color:#2a1f0d}
.tri-verse{margin:0 0 18px 0}
.tri-line{line-height:1.8;margin:2px 0}
.tri-en{font-size:1.16em}
.tri-he{font-size:1.32em}
.tri-gr{font-size:1.14em}
.tri .vnum{font-size:.68em;color:#8a6d3b;vertical-align:super;margin-right:6px}
.tri .lang{display:inline-block;min-width:2.4em;font-size:.6em;letter-spacing:.08em;color:#8a6d3b}
.tri a{color:inherit;text-decoration:none;border-bottom:1px dotted #c9b083}
.tri a:hover{border-bottom:1px solid #5a3c0a;background:rgba(184,155,94,.14)}
.tri-pickers{display:flex;gap:14px;flex-wrap:wrap;justify-content:center;margin:14px 0 4px}
.tri-pickers label{font-size:.85em;color:#5a4a2a}
.tri-pickers select{font-size:1em;max-width:230px}
.tri-note{text-align:center;color:#8a6d3b;font-size:.85em;margin:4px 0 14px}
'''

_TRI_GREEK_EDITIONS = {
    'tr': ('gnt', 'Textus Receptus'),
    'byz': ('gntb', 'Byzantine'),
    'sbl': ('gnts', 'SBLGNT'),
}


def _tri_link(text, href):
    if href:
        return (f'<a href="{html.escape(href, quote=True)}">'
                f'{html.escape(text)}</a>')
    return html.escape(text)


def _gword_href(strongs, lemma):
    if strongs:
        return u(f'/gword/{strongs}')
    if lemma:
        from urllib.parse import quote
        return u('/gword/lemma:' + quote(lemma, safe=''))
    return None


def _tri_ot_lines(b, verse_id, en, heb, grk):
    words = b.execute(
        'SELECT word_id, pointed, unpointed FROM words '
        'WHERE verse_id=%s ORDER BY word_pos', (verse_id,)).fetchall()
    he_toks = []
    for w in words:
        surf = (w['pointed'] if heb == 'pointed'
                else (w['unpointed'] or w['pointed'])) or ''
        he_toks.append(_tri_link(surf, u(f"/word/{w['word_id']}")))
    if en == 'ylt':
        rows = b.execute(
            'SELECT r.ylt_word, r.word_id FROM ylt_renderings r '
            'JOIN words w ON w.word_id=r.word_id WHERE w.verse_id=%s '
            'ORDER BY r.ylt_word_pos', (verse_id,)).fetchall()
        en_html = ' '.join(
            _tri_link(r['ylt_word'], u(f"/word/{r['word_id']}"))
            for r in rows)
    else:
        al = {r['kjv_word_id']: r['hebrew_word_id'] for r in b.execute(
            'SELECT kjv_word_id, hebrew_word_id FROM word_alignment '
            'WHERE verse_id=%s AND kjv_word_id IS NOT NULL',
            (verse_id,))}
        toks = []
        for k in b.execute(
                'SELECT kjv_word_id, kjv_word FROM kjv_words '
                'WHERE verse_id=%s ORDER BY kjv_pos', (verse_id,)):
            hw = al.get(k['kjv_word_id'])
            if hw:
                toks.append(_tri_link(k['kjv_word'], u(f'/word/{hw}')))
            else:
                toks.append(f"<i>{html.escape(k['kjv_word'])}</i>")
        en_html = ' '.join(toks)
    gr_html = None
    if grk == 'lxx':
        rows = b.execute(
            'SELECT x.lxx_verse_id, x.osis FROM lxx_crosswalk x '
            'WHERE x.mt_verse_id=%s AND x.relation=%s',
            (verse_id, 'same')).fetchall()
        if rows:
            prim = next((r for r in rows if r['osis'] == 'DanTh'),
                        rows[0])
            gws = b.execute(
                'SELECT surface, strongs, lemma FROM lxx_words '
                'WHERE verse_id=%s ORDER BY position',
                (prim['lxx_verse_id'],)).fetchall()
            gr_html = ' '.join(
                _tri_link(gw['surface'],
                          _gword_href(gw['strongs'], gw['lemma']))
                for gw in gws)
    return en_html, ' '.join(he_toks), gr_html


def _tri_nt_lines(b, verse_id, en, grk):
    tbl = _TRI_GREEK_EDITIONS[grk][0]
    vr = b.execute(
        f'SELECT gnt_verse_id FROM {tbl}_verses '
        'WHERE corpus_verse_id=%s', (verse_id,)).fetchone()
    gws = []
    if vr:
        cols = ('position, surface, NULL AS strongs, lemma_source AS lemma'
                if tbl == 'gnts'
                else 'position, surface, strongs, NULL AS lemma')
        gws = b.execute(
            f'SELECT {cols} FROM {tbl}_words '
            'WHERE gnt_verse_id=%s ORDER BY position',
            (vr['gnt_verse_id'],)).fetchall()
    href_by_pos = {gw['position']: _gword_href(gw['strongs'],
                                               gw['lemma'])
                   for gw in gws}
    gr_html = ' '.join(
        _tri_link(gw['surface'], href_by_pos[gw['position']])
        for gw in gws) or None
    if en == 'ylt':
        toks = []
        if vr:
            for r in b.execute(
                    f'SELECT {tbl}_position AS pos, ylt_word '
                    f'FROM {tbl}_ylt_renderings '
                    f'WHERE {tbl}_verse_id=%s '
                    f'ORDER BY {tbl}_position, ylt_word_pos',
                    (vr['gnt_verse_id'],)):
                toks.append(_tri_link(r['ylt_word'],
                                      href_by_pos.get(r['pos'])))
        en_html = ' '.join(toks)
    else:
        gal = {}
        for r in b.execute(
                f'SELECT kjv_pos, MIN({tbl}_position) AS pos '
                f'FROM {tbl}_alignment WHERE corpus_verse_id=%s '
                'GROUP BY kjv_pos', (verse_id,)):
            gal[r['kjv_pos']] = r['pos']
        toks = []
        for k in b.execute(
                'SELECT kjv_pos, kjv_word FROM kjv_words '
                'WHERE verse_id=%s ORDER BY kjv_pos', (verse_id,)):
            href = href_by_pos.get(gal.get(k['kjv_pos']))
            if href:
                toks.append(_tri_link(k['kjv_word'], href))
            else:
                toks.append(f"<i>{html.escape(k['kjv_word'])}</i>")
        en_html = ' '.join(toks)
    return en_html, gr_html


@app.route('/trilinear')
def trilinear_default():
    return redirect(u('/trilinear/1/1'))


@app.route('/trilinear/<int:n>/<int:c>')
def trilinear(n, c):
    b = bible()
    if not b.execute('SELECT 1 FROM books WHERE book_id=%s',
                     (n,)).fetchone():
        return 'Unknown book', 404
    en = request.args.get('en')
    en = en if en in ('kjv', 'ylt') else 'kjv'
    heb = request.args.get('heb')
    heb = heb if heb in ('pointed', 'unpointed') else 'pointed'
    valid_grk = ('lxx',) if n < 40 else tuple(_TRI_GREEK_EDITIONS)
    grk = request.args.get('grk')
    grk = grk if grk in valid_grk else valid_grk[0]
    vrows = b.execute(
        'SELECT verse_id, verse FROM verses WHERE book_id=%s '
        'AND chapter=%s  ORDER BY verse',
        (n, c)).fetchall()
    if not vrows:
        return 'Unknown chapter', 404
    blocks = []
    for vr in vrows:
        v = vr['verse']
        if n < 40:
            en_html, he_html, gr_html = _tri_ot_lines(
                b, vr['verse_id'], en, heb, grk)
        else:
            en_html, gr_html = _tri_nt_lines(b, vr['verse_id'],
                                             en, grk)
            he_html = None
        lines = [f'<div class="tri-line tri-en">'
                 f'<span class="vnum">{v}</span>'
                 f'<span class="lang">ENG</span>{en_html}</div>']
        if he_html:
            lines.append(
                f'<div class="tri-line tri-he" dir="rtl" lang="he">'
                f'<span class="lang">HEB</span>{he_html}</div>')
        if gr_html:
            lines.append(
                f'<div class="tri-line tri-gr" lang="grc">'
                f'<span class="lang">GRK</span>{gr_html}</div>')
        if KINDRED_ENABLED:
            lines.append(
                f'<div class="tri-line tri-kindred">'
                f'<a href="{u(f"/kindred/{n}/{c}/{v}")}">'
                'kindred verses</a></div>')
        blocks.append(f'<div class="tri-verse" id="v{v}">'
                      + ''.join(lines) + '</div>')
    qs = f'en={en}&heb={heb}&grk={grk}'

    def opts(name, pairs, cur, disabled=()):
        out = []
        for val, label in pairs:
            s = ' selected' if val == cur else ''
            d = ' disabled' if val in disabled else ''
            out.append(f'<option value="{val}"{s}{d}>'
                       f'{html.escape(label)}</option>')
        return (f'<select name="{name}" onchange="this.form.submit()">'
                + ''.join(out) + '</select>')

    en_sel = opts('en', [('kjv', 'English — KJV'),
                         ('ylt', "English — Young's Literal "
                                 '(computed)')], en)
    heb_sel = opts('heb', [('pointed', 'Hebrew — Masoretic (pointed)'),
                           ('unpointed',
                            'Hebrew — Masoretic (unpointed)')], heb,
                   disabled=('pointed', 'unpointed') if n >= 40
                   else ())
    grk_sel = opts('grk',
                   [('lxx', 'Greek — Septuagint (LXX)'),
                    ('tr', 'Greek — Textus Receptus'),
                    ('byz', 'Greek — Byzantine'),
                    ('sbl', 'Greek — SBLGNT')], grk,
                   disabled=('tr', 'byz', 'sbl') if n < 40
                   else ('lxx',))
    pickers = (f'<form class="tri-pickers" method="get" '
               f'action="{u(f"/trilinear/{n}/{c}")}">'
               f'<label>{en_sel}</label><label>{heb_sel}</label>'
               f'<label>{grk_sel}</label></form>')
    note = ''
    if n >= 40:
        note = ('<p class="tri-note">The New Testament books have no '
                'Hebrew text in this corpus; the Greek is the '
                'original.</p>')
    elif en == 'ylt':
        note = ('<p class="tri-note">Young\'s Literal lines are '
                'computed best-effort renderings, not an authoritative '
                'text.</p>')
    chaps = [r['chapter'] for r in b.execute(
        'SELECT DISTINCT chapter FROM verses WHERE book_id=%s '
        ' ORDER BY chapter', (n,)).fetchall()]
    books_all = [r['book_id'] for r in b.execute(
        'SELECT book_id FROM books ORDER BY book_id').fetchall()]
    prev = nxt = None
    if c in chaps and chaps.index(c) > 0:
        prev = (n, chaps[chaps.index(c) - 1])
    elif books_all.index(n) > 0:
        pb = books_all[books_all.index(n) - 1]
        pch = b.execute(
            'SELECT MAX(chapter) AS mc FROM verses WHERE book_id=%s'
            '', (pb,)).fetchone()
        if pch and pch['mc']:
            prev = (pb, pch['mc'])
    if c in chaps and chaps.index(c) < len(chaps) - 1:
        nxt = (n, chaps[chaps.index(c) + 1])
    elif books_all.index(n) < len(books_all) - 1:
        nxt = (books_all[books_all.index(n) + 1], 1)
    nav = '<div class="read-nav">'
    nav += (f'<a href="{u(f"/trilinear/{prev[0]}/{prev[1]}?{qs}")}">'
            f'← {html.escape(book_name(prev[0]))} {prev[1]}</a>'
            if prev else '<span></span>')
    nav += (f'<a href="{u(f"/trilinear/{nxt[0]}/{nxt[1]}?{qs}")}">'
            f'{html.escape(book_name(nxt[0]))} {nxt[1]} →</a>'
            if nxt else '<span></span>')
    nav += '</div>'
    body = (f'<style>{TRI_CSS}{READ_CSS}</style>'
            f'<div class="read-head"><h2>'
            f'{html.escape(book_name(n))} {c}</h2>'
            f'<div class="dim">Trilinear reader</div></div>'
            f'{pickers}{note}'
            f'<div class="tri">{"".join(blocks)}</div>{nav}'
            f'<p style="text-align:center">'
            f'<a href="{u(f"/read/{n}/{c}")}">Reading view</a> | '
            f'<a href="{u(f"/interlinear/{n}/{c}/1")}">'
            f'Study this chapter in the interlinear →</a></p>')
    return render(f'{book_name(n)} {c} — Trilinear', body,
                  current_translation())


@app.route('/gword/<path:key>')
def gword(key):
    """Greek word card: Strong's entry (lemma, gloss, occurrences)
    or a lemma card for SBLGNT words, which carry no Strong's."""
    b = bible()
    key = key.strip()
    occ_links = []

    def occ_html(rows):
        out = []
        for r in rows:
            href = u(f"/trilinear/{r['book_id']}/{r['chapter']}"
                     f"#v{r['verse']}")
            ref = (f"{book_name(r['book_id'])} "
                   f"{r['chapter']}:{r['verse']}")
            out.append(f'<li><a href="{href}">'
                       f'{html.escape(ref)}</a></li>')
        return ''.join(out)

    if key.startswith('lemma:'):
        lemma = key[len('lemma:'):]
        gloss = _gnts_bridge_gloss().get(
            lemma, _greek_lemma_gloss().get(lemma, ''))
        rows = b.execute(
            'SELECT gv.book_id, gv.chapter, gv.verse FROM gnts_words w '
            'JOIN gnts_verses gv ON gv.gnt_verse_id=w.gnt_verse_id '
            'WHERE w.lemma_source=%s ORDER BY gv.book_id, gv.chapter, '
            'gv.verse LIMIT 200', (lemma,)).fetchall()
        body = (f'<h2 lang="grc">{html.escape(lemma)}</h2>'
                f'<p>Greek lemma'
                + (f' — {html.escape(gloss)}' if gloss else '')
                + f'</p><p>{len(rows)} occurrence(s) in the SBLGNT '
                  f'text:</p><ul>{occ_html(rows)}</ul>')
        if CONSTELLATION_ENABLED:
            anchor = _gword_lemma_anchor(lemma)
            if anchor:
                body += _constellation_section_html(
                    'gr', anchor['book_id'], anchor['chapter'],
                    anchor['verse'], anchor['position'])
        return render(f'{lemma} — Greek word card', body,
                      current_translation())
    s = key.upper()
    if not (s.startswith('G') and s[1:].isdigit()):
        return 'Unknown Greek word', 404
    s = 'G' + s[1:]
    entry = _greek_lex().get(s)
    if not entry:
        return 'Unknown Greek word', 404
    surf = b.execute(
        'SELECT surface, COUNT(*) AS n FROM gnt_words '
        'WHERE strongs=%s GROUP BY surface ORDER BY n DESC LIMIT 1',
        (s,)).fetchone()
    if not surf:
        surf = b.execute(
            'SELECT surface, COUNT(*) AS n FROM lxx_words '
            'WHERE strongs=%s GROUP BY surface ORDER BY n DESC '
            'LIMIT 1', (s,)).fetchone()
    gnt_rows = b.execute(
        'SELECT gv.book_id, gv.chapter, gv.verse FROM gnt_words w '
        'JOIN gnt_verses gv ON gv.gnt_verse_id=w.gnt_verse_id '
        'WHERE w.strongs=%s GROUP BY gv.book_id, gv.chapter, gv.verse '
        'ORDER BY gv.book_id, gv.chapter, gv.verse LIMIT 200',
        (s,)).fetchall()
    lxx_rows = b.execute(
        'SELECT vv.book_id, vv.chapter, vv.verse FROM lxx_words w '
        'JOIN lxx_crosswalk x ON x.lxx_verse_id=w.verse_id '
        'AND x.relation=%s JOIN verses vv ON vv.verse_id=x.mt_verse_id '
        'WHERE w.strongs=%s GROUP BY vv.book_id, vv.chapter, vv.verse '
        'ORDER BY vv.book_id, vv.chapter, vv.verse LIMIT 100',
        ('same', s)).fetchall()
    parts = [f'<h2 lang="grc">'
             f'{html.escape(surf["surface"] if surf else "")}</h2>',
             f'<p><b>{html.escape(s)}</b> — '
             f'{html.escape(entry.get("lemma") or "")}'
             + (f' — {html.escape(entry.get("gloss") or "")}'
                if entry.get('gloss') else '') + '</p>',
             '<p class="dim">Greek lexicon derived from LXX word '
             'data (most frequent lemma/gloss per Strong\'s '
             'number).</p>']
    if gnt_rows:
        parts.append(f'<h3>New Testament — {len(gnt_rows)} '
                     f'verse(s)</h3><ul>{occ_html(gnt_rows)}</ul>')
    if lxx_rows:
        parts.append(f'<h3>Septuagint — {len(lxx_rows)} verse(s)</h3>'
                     f'<ul>{occ_html(lxx_rows)}</ul>')
    if CONSTELLATION_ENABLED:
        anchor = _gword_strongs_anchor(s)
        if anchor:
            parts.append(_constellation_section_html(
                'gr', anchor['book_id'], anchor['chapter'],
                anchor['verse'], anchor['position']))
    return render(f'{s} — Greek word card', ''.join(parts),
                  current_translation())



# ---------------------------------------------------------------- verse rhythm
# Reconciliation 2026-12-18: Verse Rhythm ships in the single unified
# app_v2.py but is enabled per-instance by environment, because Kit
# qualified v1 on STAGING only (CR-003 PROPOSED; production deployment
# gated). VERSE_RHYTHM_ENABLED=1 is set in the staging env file only;
# prod/debug leave it unset and the routes answer 404.
RHYTHM_ENABLED = os.environ.get('VERSE_RHYTHM_ENABLED', '') == '1'



# Kit 2026-12-06: a verse at the desired interval (15 minutes to a day),
# with organic Pandora-style feedback — like / dislike leans future
# draws toward or away from a verse's neighborhood, leaning on the
# bibliomancy draw rather than replacing it. In-app feed first;
# push delivery is a later step (Kit's ruling, 2026-12-06).
# Steering: verse embeddings (hebrew/greek verse stores in the corpus
# DB). Taste vector = mean(liked) - 0.5 * mean(disliked); steered
# draws take the nearest verses to that vector; 1 in 5 draws stays a
# blind bibliomancy draw regardless.

RHYTHM_MIN_MINUTES = 15
RHYTHM_MAX_MINUTES = 1440
RHYTHM_BLIND_SHARE = 0.20

# Item 1 (design 2026-12-21): meta re-base cutover. With
# VERSE_RHYTHM_META_ENABLED=1, steering reads ONE named store —
# meta_verse_embeddings in the corpus DB (per-verse L2-normalized
# mean of the per-language bge-m3 verse vectors, keyed by canonical
# ref) — instead of the hebrew/greek store pair, whose contents were
# swapped from nomic-768 to bge-m3 on 2026-12-21 with no code change.
# A rebuild of meta_verse_embeddings under a different model requires
# a Rhythm re-qualification (nearest-neighbour spot checks) before
# this flag is set on an instance. Flag off = the exact v1 behaviour.
RHYTHM_META_ENABLED = os.environ.get('VERSE_RHYTHM_META_ENABLED', '') == '1'
RHYTHM_EMBEDDING_MODEL = 'bge-m3'  # the space meta_verse_embeddings holds

# Canonical-ref identity + draw bookkeeping added to verse_feed_items
# by item 1's migration (the audited backfill lives in
# website/migrations/migrate_rhythm_meta.py; these idempotent ALTERs
# keep fresh/staging instances whole). draw_kind is 'steered',
# 'blind', 'theme' or 'suggested' (the on-demand like-profile draw,
# 2026-12-22); rows predating the migration keep NULL (their
# kind was never recorded). because_* is item 3's frozen explanation.
_RHYTHM_META_COLUMNS = (
    ('book_id', 'INT'),
    ('chapter', 'INT'),
    ('verse', 'INT'),
    ('draw_kind', 'TEXT'),
    ('because_book_id', 'INT'),
    ('because_chapter', 'INT'),
    ('because_verse', 'INT'),
    ('theme_text', 'TEXT'),
)


def _rhythm_ensure_tables():
    db = appdb()
    db.execute('''CREATE TABLE IF NOT EXISTS verse_rhythm_settings (
        user_id BIGINT PRIMARY KEY,
        interval_minutes INTEGER NOT NULL DEFAULT 60,
        next_due TIMESTAMPTZ NOT NULL DEFAULT now(),
        updated_at TIMESTAMPTZ NOT NULL DEFAULT now())''')
    db.execute('''CREATE TABLE IF NOT EXISTS verse_feed_items (
        feed_id BIGSERIAL PRIMARY KEY,
        user_id BIGINT NOT NULL,
        verse_id BIGINT,
        shown_at TIMESTAMPTZ NOT NULL DEFAULT now(),
        feedback SMALLINT,
        feedback_at TIMESTAMPTZ)''')
    db.execute('''CREATE INDEX IF NOT EXISTS verse_feed_user_idx
        ON verse_feed_items(user_id, feed_id DESC)''')
    # Commit creates before the ALTERs. Those ALTERs are expected to
    # fail once the migration has already added the columns, and a
    # bare rollback undoes this whole transaction — including a
    # verse_rhythm_settings that was just created. First /rhythm visit
    # on a migrated database then dies with "relation
    # verse_rhythm_settings does not exist".
    db.commit()
    # Item 1: meta rows for books 93-95 have no PG verses id, so
    # verse_id must be nullable; existing tables keep NOT NULL until
    # this runs (DROP NOT NULL is a no-op once nullable).
    try:
        db.execute('ALTER TABLE verse_feed_items'
                   ' ALTER COLUMN verse_id DROP NOT NULL')
        db.commit()
    except psycopg2.Error:
        db.rollback()  # already nullable / pre-PG fixture
    for col, typ in _RHYTHM_META_COLUMNS:
        try:
            db.execute('ALTER TABLE verse_feed_items'
                       f' ADD COLUMN IF NOT EXISTS {col} {typ}')
            db.commit()
        except psycopg2.Error:
            db.rollback()  # column already present / pre-PG fixture


def _rhythm_parse_vector(text):
    return [float(x) for x in text.strip().lstrip('[').rstrip(']').split(',')]


def _rhythm_embedding(verse_id):
    b = bible()
    row = b.execute(
        'SELECT embedding::text AS emb FROM hebrew_verses_embedding_store'
        ' WHERE verse_id=%s LIMIT 1', (verse_id,)).fetchone()
    if not row:
        row = b.execute(
            'SELECT embedding::text AS emb FROM greek_verses_embedding_store'
            ' WHERE verse_id=%s LIMIT 1', (verse_id,)).fetchone()
    return _rhythm_parse_vector(row['emb']) if row else None


def _rhythm_taste_vector(liked, disliked):
    def mean_vec(ids):
        vecs = [v for v in (_rhythm_embedding(i) for i in ids) if v]
        if not vecs:
            return None
        return [sum(col) / len(vecs) for col in zip(*vecs)]
    lv = mean_vec(liked)
    if lv is None:
        return None
    dv = mean_vec(disliked)
    if dv is None:
        return lv
    return [a - 0.5 * d for a, d in zip(lv, dv)]


# ------------------------------------------------------- item 1: meta path
def _rhythm_meta_vector(book_id, chapter, verse):
    row = bible().execute(
        'SELECT embedding::text AS emb FROM meta_verse_embeddings'
        ' WHERE book_id=%s AND chapter=%s AND verse=%s',
        (book_id, chapter, verse)).fetchone()
    return _rhythm_parse_vector(row['emb']) if row else None


def _rhythm_taste_vector_meta(liked_refs, disliked_refs):
    """Same taste shape as v1 — mean(liked) - 0.5 * mean(disliked) —
    over meta vectors keyed by canonical ref."""
    def mean_vec(refs):
        vecs = [v for v in (_rhythm_meta_vector(*r) for r in refs) if v]
        if not vecs:
            return None
        return [sum(col) / len(vecs) for col in zip(*vecs)]
    lv = mean_vec(liked_refs)
    if lv is None:
        return None
    dv = mean_vec(disliked_refs)
    if dv is None:
        return lv
    return [a - 0.5 * d for a, d in zip(lv, dv)]


def _rhythm_cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    if not na or not nb:
        return 0.0
    return dot / (na * nb)


def _rhythm_because_ref(drawn_ref, liked_refs):
    """Item 3: the liked verse whose meta vector lies nearest the
    drawn verse. Computed once, at draw time, and frozen on the feed
    row — later feedback never rewrites an old draw's explanation.
    Returns a (book_id, chapter, verse) ref or None."""
    dv = _rhythm_meta_vector(*drawn_ref)
    if dv is None:
        return None
    best = best_cos = None
    for ref in liked_refs:
        lv = _rhythm_meta_vector(*ref)
        if lv is None:
            continue
        c = _rhythm_cosine(dv, lv)
        if best_cos is None or c > best_cos:
            best, best_cos = ref, c
    return best


def _rhythm_blind_draw_meta(recent_ids, recent_refs):
    """Blind bibliomancy over the widened pool: (verses with KJV
    words) UNION (meta rows carrying Ge'ez), chosen uniformly —
    Meqabyan is 1,404 of ~32,700 refs, about 4% of blind draws."""
    import random
    b = bible()
    c1 = b.execute(
        'SELECT COUNT(*) AS n FROM verses WHERE hidden=0'
        ' AND EXISTS (SELECT 1 FROM kjv_words k'
        ' WHERE k.verse_id=verses.verse_id)').fetchone()['n']
    c2 = b.execute(
        'SELECT COUNT(*) AS n FROM meta_verse_embeddings'
        ' WHERE has_geez').fetchone()['n']
    if random.random() * (c1 + c2) < c2:
        rows = b.execute(
            'SELECT book_id, chapter, verse FROM meta_verse_embeddings'
            ' WHERE has_geez').fetchall()
        pool = [r for r in rows
                if (r['book_id'], r['chapter'], r['verse'])
                not in recent_refs]
        if pool:
            r = random.choice(pool)
            return {'book_id': r['book_id'], 'chapter': r['chapter'],
                    'verse': r['verse'], 'verse_id': None,
                    'draw_kind': 'blind', 'because': None}
    row = b.execute(
        'SELECT verse_id, book_id, chapter, verse FROM verses'
        ' WHERE hidden=0 AND verse_id <> ALL(%s)'
        ' AND EXISTS (SELECT 1 FROM kjv_words k'
        ' WHERE k.verse_id=verses.verse_id)'
        ' ORDER BY random() LIMIT 1', (recent_ids or [0],)).fetchone()
    if not row:
        return None
    return {'book_id': row['book_id'], 'chapter': row['chapter'],
            'verse': row['verse'], 'verse_id': row['verse_id'],
            'draw_kind': 'blind', 'because': None}


def _rhythm_draw_meta(user_id):
    """Meta-mode draw: returns {book_id, chapter, verse, verse_id,
    draw_kind, because} or None. verse_id is the PG verses id for
    books 1-66 and None for Meqabyan (93-95), which has no PG verses
    row. The 20% blind share and the exclude-last-60 rule are v1's,
    unchanged; the recent-60 exclusion is keyed by canonical ref."""
    import random
    db = appdb()
    rows = db.execute(
        'SELECT book_id, chapter, verse, verse_id, feedback'
        ' FROM verse_feed_items WHERE user_id=%s'
        ' ORDER BY feed_id DESC', (user_id,)).fetchall()
    recent_refs = {(r['book_id'], r['chapter'], r['verse'])
                   for r in rows[:60] if r['book_id'] is not None}
    recent_ids = [r['verse_id'] for r in rows[:60]
                  if r['verse_id'] is not None]
    fb = [r for r in rows
          if r['feedback'] is not None and r['book_id'] is not None]
    liked = [(r['book_id'], r['chapter'], r['verse'])
             for r in fb if r['feedback'] > 0]
    disliked = [(r['book_id'], r['chapter'], r['verse'])
                for r in fb if r['feedback'] < 0]
    if liked and random.random() >= RHYTHM_BLIND_SHARE:
        taste = _rhythm_taste_vector_meta(liked, disliked)
        if taste:
            vec = '[' + ','.join(repr(x) for x in taste) + ']'
            cand = bible().execute(
                'SELECT book_id, chapter, verse'
                ' FROM meta_verse_embeddings'
                ' ORDER BY embedding <=> %s::vector LIMIT 68',
                (vec,)).fetchall()
            cand = [r for r in cand
                    if (r['book_id'], r['chapter'], r['verse'])
                    not in recent_refs][:8]
            if cand:
                pick = random.choice(cand)
                ref = (pick['book_id'], pick['chapter'], pick['verse'])
                vid = None
                if ref[0] not in MEQABYAN_BOOKS:
                    v = bible().execute(
                        'SELECT verse_id FROM verses WHERE book_id=%s'
                        ' AND chapter=%s AND verse=%s', ref).fetchone()
                    vid = v['verse_id'] if v else None
                return {'book_id': ref[0], 'chapter': ref[1],
                        'verse': ref[2], 'verse_id': vid,
                        'draw_kind': 'steered',
                        'because': _rhythm_because_ref(ref, liked)}
    return _rhythm_blind_draw_meta(recent_ids, recent_refs)


# ------------------------------------------- Meqabyan feed rendering (PG +
# the SQLite gloss layer reached through meqdb(), as the reader does)
# The project's established Ge'ez transliteration is the scholarly
# (Dillmann/Leslau) convention embodied in the gloss layer's own name
# glosses — gloss_lang='translit' rows such as ዮፍታሔ -> "Yoftāhe
# Nǝguśe": macrons for the long orders (ā ē ī ō ū), ə for the sixth
# order, ʾ/ʿ for አ/ዐ, ḥ ś ṣ ṭ for the emphatics and sibilants, ʷ for
# labialized forms. No code table existed for it; this one implements
# that convention so an unresolved token can stand in the composed
# English line as its transliteration (Kit's ruling 2026-12-21).
_GEEZ_SERIES = {
    0x1200: 'h', 0x1208: 'l', 0x1210: 'ḥ', 0x1218: 'm', 0x1220: 'ś',
    0x1228: 'r', 0x1230: 's', 0x1238: 'š', 0x1240: 'q', 0x1260: 'b',
    0x1268: 'v', 0x1270: 't', 0x1278: 'č', 0x1280: 'ḥ', 0x1290: 'n',
    0x1298: 'ñ', 0x12A0: 'ʾ', 0x12A8: 'k', 0x12B8: 'ḵ', 0x12C8: 'w',
    0x12D0: 'ʿ', 0x12D8: 'z', 0x12E0: 'ž', 0x12E8: 'y', 0x12F0: 'd',
    0x1300: 'ǧ', 0x1308: 'g', 0x1320: 'ṭ', 0x1328: 'č̣', 0x1330: 'p̣',
    0x1338: 'ṣ', 0x1340: 'ṣ', 0x1348: 'f', 0x1350: 'p',
}
_GEEZ_VOWELS = ('a', 'u', 'i', 'ā', 'e', 'ə', 'o')
_GEEZ_LABIALIZED = {
    0x120F: 'lʷa', 0x121F: 'mʷa', 0x122F: 'rʷa', 0x1237: 'sʷa',
    0x123F: 'šʷa', 0x1267: 'bʷa',
    0x127F: 'čʷa', 0x128B: 'ḥʷa', 0x1297: 'nʷa', 0x12A7: 'ʾa',
    0x12BB: 'ḵʷa', 0x12CF: 'ʿʷa', 0x12DF: 'zʷa', 0x12EF: 'yʷa',
    0x12F7: 'dʷa', 0x1307: 'ǧʷa', 0x1327: 'ṭʷa',
    0x133F: 'ṣʷa', 0x134F: 'fʷa',
}
# Full labialized paradigms (ቀ and ገ carry all seven orders labialized,
# plus an eighth -a form): base -> consonant + ʷ, vowels as _GEEZ_VOWELS.
_GEEZ_LABIAL_SERIES = {0x1248: 'qʷ', 0x1310: 'gʷ'}
_GEEZ_NUMERALS = {
    0x1369: '1', 0x136A: '2', 0x136B: '3', 0x136C: '4', 0x136D: '5',
    0x136E: '6', 0x136F: '7', 0x1370: '8', 0x1371: '9', 0x1372: '10',
    0x1373: '20', 0x1374: '30', 0x1375: '40', 0x1376: '50',
    0x1377: '60', 0x1378: '70', 0x1379: '80', 0x137A: '90',
    0x137B: '100', 0x137C: '10000',
}
_GEEZ_PUNCT = {0x1361: ' ', 0x1362: '.', 0x1363: ',', 0x1364: ';',
               0x1365: ':', 0x1366: ':'}


def _geez_transliterate(text):
    out = []
    for ch in text or '':
        cp = ord(ch)
        if cp in _GEEZ_LABIALIZED:
            out.append(_GEEZ_LABIALIZED[cp])
        elif cp in _GEEZ_NUMERALS:
            out.append(_GEEZ_NUMERALS[cp])
        elif cp in _GEEZ_PUNCT:
            out.append(_GEEZ_PUNCT[cp])
        else:
            done = False
            for base, cons in _GEEZ_LABIAL_SERIES.items():
                if base <= cp <= base + 7:
                    out.append(cons + ('a' if cp == base + 7
                                       else _GEEZ_VOWELS[cp - base]))
                    done = True
                    break
            if done:
                continue
            for base, cons in _GEEZ_SERIES.items():
                if base <= cp <= base + 6:
                    out.append(cons + _GEEZ_VOWELS[cp - base])
                    break
            else:
                out.append(ch)
    return ''.join(out)


def _meqabyan_composed_english(geez_verse_id):
    """Word-by-word English for a Meqabyan verse, composed from the
    gloss layer (Kit's ruling 2026-12-21, superseding design ruling
    4's no-English display): each glossed token contributes its
    gloss; each unresolved token contributes its transliteration —
    never blank, never a dash. A token counts as glossed when the
    layer carries an English or transliteration gloss for it
    (gloss_lang 'en'/'translit'); the remaining 'la' rows are the
    unsettled Latin remainder Kit left carried-but-unfinished, so
    those tokens transliterate rather than put raw Latin in an
    English line. Returns None when the verse has no tokens here."""
    if geez_verse_id is None or not os.path.exists(MEQABYAN_DB):
        return None
    rows = meqdb().execute(
        'SELECT w.surface AS surface, g.gloss AS gloss,'
        ' g.gloss_lang AS gloss_lang FROM meqabyan_words w'
        ' LEFT JOIN meqabyan_gloss g ON g.form = w.surface'
        ' WHERE w.verse_id=? ORDER BY w.position',
        (geez_verse_id,)).fetchall()
    if not rows:
        return None
    parts = []
    for r in rows:
        if r['gloss'] and r['gloss_lang'] in ('en', 'translit'):
            parts.append(r['gloss'])
        else:
            parts.append(_geez_transliterate(r['surface']))
    line = ' '.join(parts)
    return line[:1].upper() + line[1:] if line else None


def _rhythm_ref_label(book_id, chapter, verse):
    if book_id in MEQABYAN_BOOKS:
        m = bible().execute(
            'SELECT book_name FROM meta_verse_embeddings'
            ' WHERE book_id=%s AND chapter=%s AND verse=%s',
            (book_id, chapter, verse)).fetchone()
        name = m['book_name'] if m else f'Book {book_id}'
    else:
        name = book_name(book_id)
    return f'{name} {chapter}:{verse}'


def _rhythm_verse_text_ref(book_id, chapter, verse):
    """Feed rendering by canonical ref (meta mode). Returns
    (text, (ref, link), label, english, gloss_link). Books 1-66
    render KJV from kjv_words exactly as v1; Meqabyan renders the
    Ge'ez text (PG geez_verses) with the composed word-by-word
    English line and the interlinear gloss link, and no KJV label."""
    b = bible()
    if book_id in MEQABYAN_BOOKS:
        m = b.execute(
            'SELECT book_name, geez_verse_id FROM meta_verse_embeddings'
            ' WHERE book_id=%s AND chapter=%s AND verse=%s',
            (book_id, chapter, verse)).fetchone()
        g = b.execute(
            'SELECT text FROM geez_verses WHERE book_id=%s'
            ' AND chapter=%s AND verse=%s',
            (book_id, chapter, verse)).fetchone()
        if not g:
            return None, None, None, None, None
        name = m['book_name'] if m else f'Book {book_id}'
        ref = f'{name} {chapter}:{verse}'
        link = u(f'/meqabyan/{book_id}/{chapter}#v{verse}')
        english = _meqabyan_composed_english(
            m['geez_verse_id'] if m else None)
        return g['text'], (ref, link), None, english, link
    v = b.execute(
        'SELECT verse_id FROM verses WHERE book_id=%s'
        ' AND chapter=%s AND verse=%s',
        (book_id, chapter, verse)).fetchone()
    if not v:
        return None, None, None, None, None
    text, rl = _rhythm_verse_text(v['verse_id'])
    return text, rl, 'KJV', None, None


def _rhythm_feed_display(item):
    """Display dict for one feed row: {text, ref, link, label,
    english, gloss_link, because} or None when unrenderable. Legacy
    rows (canonical ref NULL — everything written before item 1)
    render exactly as v1 did. The because line (item 3) is read from
    the row's frozen columns, never recomputed at render."""
    if item['book_id'] is None:
        text, rl = _rhythm_verse_text(item['verse_id'])
        if not rl:
            return None
        return {'text': text, 'ref': rl[0], 'link': rl[1],
                'label': 'KJV', 'english': None, 'gloss_link': None,
                'because': None}
    text, rl, label, english, gloss_link = _rhythm_verse_text_ref(
        item['book_id'], item['chapter'], item['verse'])
    if not rl:
        return None
    because = None
    if item['because_book_id'] is not None:
        because = (f"Drawn near {_rhythm_ref_label(item['because_book_id'], item['because_chapter'], item['because_verse'])},"
                   ' which you liked.')
    return {'text': text, 'ref': rl[0], 'link': rl[1], 'label': label,
            'english': english, 'gloss_link': gloss_link,
            'because': because}


def _rhythm_draw(user_id):
    import random
    db = appdb()
    recent = [r['verse_id'] for r in db.execute(
        'SELECT verse_id FROM verse_feed_items WHERE user_id=%s'
        ' ORDER BY feed_id DESC LIMIT 60', (user_id,)).fetchall()]
    fb = db.execute(
        'SELECT verse_id, feedback FROM verse_feed_items'
        ' WHERE user_id=%s AND feedback IS NOT NULL', (user_id,)).fetchall()
    liked = [r['verse_id'] for r in fb if r['feedback'] > 0]
    disliked = [r['verse_id'] for r in fb if r['feedback'] < 0]
    if liked and random.random() >= RHYTHM_BLIND_SHARE:
        taste = _rhythm_taste_vector(liked, disliked)
        if taste:
            vec = '[' + ','.join(repr(x) for x in taste) + ']'
            b = bible()
            rows = b.execute(
                'SELECT verse_id FROM ('
                '  SELECT verse_id, embedding FROM hebrew_verses_embedding_store'
                '  UNION ALL'
                '  SELECT verse_id, embedding FROM greek_verses_embedding_store'
                ') s WHERE verse_id <> ALL(%s)'
                ' ORDER BY embedding <=> %s::vector LIMIT 8',
                (recent or [0], vec)).fetchall()
            if rows:
                return random.choice(rows)['verse_id']
    row = bible().execute(
        'SELECT verse_id FROM verses WHERE hidden=0 AND verse_id <> ALL(%s)'
        ' AND EXISTS (SELECT 1 FROM kjv_words k WHERE k.verse_id=verses.verse_id)'
        ' ORDER BY random() LIMIT 1', (recent or [0],)).fetchone()
    return row['verse_id'] if row else None


def _rhythm_verse_text(verse_id):
    b = bible()
    v = b.execute(
        'SELECT book_id, chapter, verse FROM verses WHERE verse_id=%s',
        (verse_id,)).fetchone()
    if not v:
        return None, None
    t = b.execute(
        "SELECT string_agg(kjv_word, ' ' ORDER BY kjv_pos) AS txt"
        ' FROM kjv_words WHERE verse_id=%s', (verse_id,)).fetchone()
    ref = f"{book_name(v['book_id'])} {v['chapter']}:{v['verse']}"
    link = u(f"/verse/{v['book_id']}/{v['chapter']}/{v['verse']}")
    return (t['txt'] if t else ''), (ref, link)


def _rhythm_feedback_form(item, token):
    fid = item['feed_id']
    fb = item['feedback']
    like_on = ' font-weight:bold;' if fb == 1 else ''
    dislike_on = ' font-weight:bold;' if fb == -1 else ''
    return (
        f'<form method="post" action="{u("/rhythm/feedback")}"'
        ' style="display:inline">'
        f'<input type="hidden" name="csrf_token" value="{token}">'
        f'<input type="hidden" name="feed_id" value="{fid}">'
        f'<button type="submit" name="value" value="1"'
        f' style="cursor:pointer;{like_on}">&#128077; Like</button>'
        f'<button type="submit" name="value" value="-1"'
        f' style="cursor:pointer;{dislike_on}">&#128078; Dislike</button>'
        '</form>')


@app.route('/rhythm')
def rhythm():
    if not RHYTHM_ENABLED:
        return 'Not found', 404
    user = current_user()
    if not user:
        return redirect(u('/login'))
    _rhythm_ensure_tables()
    db = appdb()
    uid = user['user_id']
    token = csrf_token()
    st = db.execute(
        'SELECT * FROM verse_rhythm_settings WHERE user_id=%s',
        (uid,)).fetchone()
    presets = [15, 30, 60, 120, 240, 480, 720, 1440]
    options = ''.join(
        f'<option value="{m}"'
        + (' selected' if st and st['interval_minutes'] == m else '')
        + f'>{m // 60}h</option>' if m >= 60 else
        f'<option value="{m}"'
        + (' selected' if st and st['interval_minutes'] == m else '')
        + f'>{m}m</option>' for m in presets)
    picker = (
        f'<form method="post" action="{u("/rhythm/interval")}">'
        f'<input type="hidden" name="csrf_token" value="{token}">'
        '<label>New verse every '
        f'<select name="interval_minutes">{options}</select></label> '
        '<button type="submit" style="cursor:pointer">Set rhythm</button>'
        '</form>')
    if not st:
        body = ('<h2>Your verse rhythm</h2>'
                '<p>A verse at your interval — drawn by bibliomancy,'
                ' leaning toward what you love. Like or dislike each'
                ' verse and the draws will lean with you.</p>' + picker)
        return render('Verse Rhythm', body)
    from datetime import datetime, timezone
    now = datetime.now(timezone.utc)
    latest = db.execute(
        'SELECT * FROM verse_feed_items WHERE user_id=%s'
        ' ORDER BY feed_id DESC LIMIT 1', (uid,)).fetchone()
    current = latest
    if not latest or (st['next_due'] and now >= st['next_due']):
        if RHYTHM_META_ENABLED:
            drawn = _rhythm_draw_meta(uid)
            if drawn:
                because = drawn['because'] or (None, None, None)
                cur = db.execute(
                    'INSERT INTO verse_feed_items(user_id, verse_id,'
                    ' book_id, chapter, verse, draw_kind,'
                    ' because_book_id, because_chapter, because_verse)'
                    ' VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s) RETURNING *',
                    (uid, drawn['verse_id'], drawn['book_id'],
                     drawn['chapter'], drawn['verse'],
                     drawn['draw_kind'], because[0], because[1],
                     because[2]))
                current = cur.fetchone()
                db.execute(
                    "UPDATE verse_rhythm_settings SET next_due = now()"
                    " + (interval_minutes || ' minutes')::interval,"
                    ' updated_at = now() WHERE user_id=%s', (uid,))
                db.commit()
        else:
            vid = _rhythm_draw(uid)
            if vid:
                cur = db.execute(
                    'INSERT INTO verse_feed_items(user_id, verse_id)'
                    ' VALUES(%s,%s) RETURNING *', (uid, vid))
                current = cur.fetchone()
                db.execute(
                    "UPDATE verse_rhythm_settings SET next_due = now()"
                    " + (interval_minutes || ' minutes')::interval,"
                    ' updated_at = now() WHERE user_id=%s', (uid,))
                db.commit()
    parts = ['<h2>Your verse rhythm</h2>']
    if current:
        d = _rhythm_feed_display(current)
        if d:
            parts.append(
                f'<blockquote style="font-size:1.25em;line-height:1.5">'
                f'{d["text"]}</blockquote>')
            if d['english']:
                parts.append(
                    f'<p><i>Word-by-word:</i> {d["english"]}</p>')
            line = f'<p><a href="{d["link"]}">{d["ref"]}</a>'
            if d['label']:
                line += f' ({d["label"]})'
            if d['gloss_link']:
                line += (f' &nbsp; <a href="{d["gloss_link"]}">'
                         'read with glosses</a>')
            line += ' &nbsp; ' + _rhythm_feedback_form(current, token)
            line += '</p>'
            parts.append(line)
            if d['because']:
                parts.append(
                    f'<p style="color:#555">{d["because"]}</p>')
    parts.append(
        f'<form method="post" action="{u("/rhythm/suggest")}">'
        f'<input type="hidden" name="csrf_token" value="{token}">'
        '<button type="submit" style="cursor:pointer">'
        'Suggest a scripture</button>'
        ' <span style="color:#555">Drawn now from your like'
        ' profile — near the verses you have liked.</span></form>')
    parts.append(picker)
    hist = db.execute(
        'SELECT * FROM verse_feed_items WHERE user_id=%s'
        ' ORDER BY feed_id DESC LIMIT 21', (uid,)).fetchall()
    hist = [h for h in hist if not current or h['feed_id'] != current['feed_id']][:20]
    if hist:
        parts.append('<h3>Earlier verses</h3><ul>')
        for h in hist:
            d = _rhythm_feed_display(h)
            if d:
                entry = (f'<li><a href="{d["link"]}">{d["ref"]}</a>'
                         f' — {d["text"]} ')
                if d['english']:
                    entry += (f'<br><i>Word-by-word:</i> '
                              f'{d["english"]} ')
                if d['gloss_link']:
                    entry += (f'<a href="{d["gloss_link"]}">'
                              'read with glosses</a> ')
                entry += _rhythm_feedback_form(h, token)
                if d['because']:
                    entry += (f'<br><span style="color:#555">'
                              f'{d["because"]}</span>')
                entry += '</li>'
                parts.append(entry)
        parts.append('</ul>')
    return render('Verse Rhythm', ''.join(parts))


@app.route('/rhythm/interval', methods=['POST'])
def rhythm_interval():
    if not RHYTHM_ENABLED:
        return 'Not found', 404
    user = current_user()
    if not user:
        return redirect(u('/login'))
    if not _csrf_valid():
        return 'Invalid form token', 400
    _rhythm_ensure_tables()
    try:
        minutes = int(request.form.get('interval_minutes', '60'))
    except ValueError:
        minutes = 60
    minutes = max(RHYTHM_MIN_MINUTES, min(RHYTHM_MAX_MINUTES, minutes))
    db = appdb()
    db.execute(
        'INSERT INTO verse_rhythm_settings(user_id, interval_minutes, next_due)'
        ' VALUES(%s,%s,now())'
        ' ON CONFLICT (user_id) DO UPDATE SET'
        ' interval_minutes=EXCLUDED.interval_minutes, next_due=now(),'
        ' updated_at=now()', (user['user_id'], minutes))
    db.commit()
    return redirect(u('/rhythm'))


@app.route('/rhythm/feedback', methods=['POST'])
def rhythm_feedback():
    if not RHYTHM_ENABLED:
        return 'Not found', 404
    user = current_user()
    if not user:
        return redirect(u('/login'))
    if not _csrf_valid():
        return 'Invalid form token', 400
    _rhythm_ensure_tables()
    try:
        fid = int(request.form.get('feed_id', ''))
        val = int(request.form.get('value', '0'))
    except ValueError:
        return 'Bad feedback', 400
    if val not in (1, -1):
        return 'Bad feedback', 400
    db = appdb()
    db.execute(
        'UPDATE verse_feed_items SET feedback=%s, feedback_at=now()'
        ' WHERE feed_id=%s AND user_id=%s',
        (val, fid, user['user_id']))
    db.commit()
    return redirect(u('/rhythm'))


# Suggest a scripture (Kit, 2026-12-22): an on-demand draw from the
# user's like profile, outside the interval schedule — the same
# steered/blind machinery as a scheduled draw, recorded with
# draw_kind 'suggested' so the feed can tell it apart. The schedule
# is untouched (next_due does not move); the suggestion becomes the
# latest feed item, so it shows as the current verse on the redirect
# back to /rhythm, where it takes like/dislike feedback like any
# other item and so sharpens the profile it was drawn from. A user
# with no likes yet gets the blind draw, same as a first scheduled
# draw.
@app.route('/rhythm/suggest', methods=['POST'])
def rhythm_suggest():
    if not RHYTHM_ENABLED:
        return 'Not found', 404
    user = current_user()
    if not user:
        return redirect(u('/login'))
    if not _csrf_valid():
        return 'Invalid form token', 400
    _rhythm_ensure_tables()
    db = appdb()
    uid = user['user_id']
    if RHYTHM_META_ENABLED:
        drawn = _rhythm_draw_meta(uid)
        if drawn:
            because = drawn['because'] or (None, None, None)
            db.execute(
                'INSERT INTO verse_feed_items(user_id, verse_id,'
                ' book_id, chapter, verse, draw_kind,'
                ' because_book_id, because_chapter, because_verse)'
                ' VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)',
                (uid, drawn['verse_id'], drawn['book_id'],
                 drawn['chapter'], drawn['verse'], 'suggested',
                 because[0], because[1], because[2]))
            db.commit()
    else:
        vid = _rhythm_draw(uid)
        if vid:
            db.execute(
                'INSERT INTO verse_feed_items(user_id, verse_id,'
                ' draw_kind) VALUES(%s,%s,%s)',
                (uid, vid, 'suggested'))
            db.commit()
    return redirect(u('/rhythm'))


# ---------------------------------------------------------------- kindred trail
# Item 5 (design 2026-12-21): every verse page gains a "Kindred
# verses" section — the verses whose combined text lies nearest this
# one in the meta store, across all four languages. Pure read over
# meta_verse_embeddings; no writes, no login (public corpus data,
# like the verse pages themselves). Kit's ruling 2 (2026-12-21):
# the list is RANKED and shows NO similarity numbers — a cosine
# invites a percentage reading the math does not support.
# The trail excludes the verse itself and its immediate textual
# neighbours (same chapter, verse +/- 1): adjacent verses are
# legitimately near, but a trail of next-verses is a reading order,
# not a discovery.
KINDRED_ENABLED = os.environ.get('KINDRED_TRAIL_ENABLED', '') == '1'
KINDRED_INLINE_COUNT = 5
KINDRED_FULL_COUNT = 12


def _kindred_neighbours(book_id, chapter, verse, limit):
    """(source_meta_row, [neighbour_meta_rows]) or None when the
    verse has no meta row."""
    b = bible()
    src = b.execute(
        'SELECT book_id, chapter, verse, book_name, has_hebrew,'
        ' has_greek, has_ylt, has_geez, embedding::text AS emb'
        ' FROM meta_verse_embeddings WHERE book_id=%s'
        ' AND chapter=%s AND verse=%s',
        (book_id, chapter, verse)).fetchone()
    if not src:
        return None
    rows = b.execute(
        'SELECT book_id, chapter, verse, book_name, has_hebrew,'
        ' has_greek, has_ylt, has_geez FROM meta_verse_embeddings'
        ' WHERE NOT (book_id=%s AND chapter=%s AND verse=%s)'
        ' AND NOT (book_id=%s AND chapter=%s AND verse BETWEEN %s AND %s)'
        ' ORDER BY embedding <=> %s::vector LIMIT %s',
        (book_id, chapter, verse, book_id, chapter, verse - 1,
         verse + 1, src['emb'], limit)).fetchall()
    return src, rows


def _kindred_badges(row):
    out = []
    if row['has_hebrew']:
        out.append('H')
    if row['has_greek']:
        out.append('G')
    if row['has_ylt']:
        out.append('Y')
    if row['has_geez']:
        out.append('Gz')
    return ' '.join(out)


def _kindred_verse_link(book_id, chapter, verse):
    if book_id in MEQABYAN_BOOKS:
        return u(f'/meqabyan/{book_id}/{chapter}#v{verse}')
    return u(f'/verse/{book_id}/{chapter}/{verse}')


def _kindred_verse_text(book_id, chapter, verse):
    """Readable text for a trail entry: KJV (from kjv_words) for
    books 1-66, the Ge'ez text for Meqabyan — the design's default
    of KJV for consistency with the feed."""
    b = bible()
    if book_id in MEQABYAN_BOOKS:
        r = b.execute(
            'SELECT text FROM geez_verses WHERE book_id=%s'
            ' AND chapter=%s AND verse=%s',
            (book_id, chapter, verse)).fetchone()
        return r['text'] if r else ''
    v = b.execute(
        'SELECT verse_id FROM verses WHERE book_id=%s'
        ' AND chapter=%s AND verse=%s',
        (book_id, chapter, verse)).fetchone()
    if not v:
        return ''
    t = b.execute(
        "SELECT string_agg(kjv_word, ' ' ORDER BY kjv_pos) AS txt"
        ' FROM kjv_words WHERE verse_id=%s',
        (v['verse_id'],)).fetchone()
    return t['txt'] if t and t['txt'] else ''


def _kindred_entry_html(row, with_trail_link=False):
    ref = f"{row['book_name']} {row['chapter']}:{row['verse']}"
    link = _kindred_verse_link(row['book_id'], row['chapter'],
                               row['verse'])
    badges = _kindred_badges(row)
    text = _kindred_verse_text(row['book_id'], row['chapter'],
                               row['verse'])
    entry = (f'<li><a href="{link}">{ref}</a>'
             f' <span class="dim">[{badges}]</span> — {text}')
    if with_trail_link:
        trail = u(f'/kindred/{row["book_id"]}/{row["chapter"]}'
                  f'/{row["verse"]}')
        entry += f' <a href="{trail}">its kindred verses</a>'
    return entry + '</li>'


def _kindred_section_html(n, c, v):
    """Compact top-5 trail for the verse page; '' when the flag is
    off or the verse has no meta row."""
    if not KINDRED_ENABLED:
        return ''
    got = _kindred_neighbours(n, c, v, KINDRED_INLINE_COUNT)
    if not got:
        return ''
    _src, rows = got
    if not rows:
        return ''
    items = ''.join(_kindred_entry_html(r) for r in rows)
    return (f'<h3>Kindred verses</h3><ul>{items}</ul>'
            f'<p><a href="{u(f"/kindred/{n}/{c}/{v}")}">'
            'All kindred verses</a></p>')


@app.route('/kindred/<int:n>/<int:c>/<int:v>')
def kindred(n, c, v):
    if not KINDRED_ENABLED:
        return 'Not found', 404
    got = _kindred_neighbours(n, c, v, KINDRED_FULL_COUNT)
    if not got:
        return 'Verse not found', 404
    src, rows = got
    ref = f"{src['book_name']} {c}:{v}"
    parts = [f'<h2>Kindred verses — {ref}</h2>']
    if n in MEQABYAN_BOOKS:
        parts.append('<p>Meqabyan verses carry Ge\'ez only, so their'
                     ' kindred are drawn from that single-language'
                     ' space.</p>')
    parts.append('<p>The verses whose combined text lies nearest'
                 ' this one, nearest first.</p><ul>')
    parts.extend(_kindred_entry_html(r, with_trail_link=True)
                 for r in rows)
    parts.append('</ul>')
    parts.append(f'<p><a href="{_kindred_verse_link(n, c, v)}">'
                 f'Back to {ref}</a></p>')
    return render(f'Kindred verses — {ref}', ''.join(parts),
                  current_translation())


# ---------------------------------------------------------------- word constellation
# Item 6 (design 2026-12-21): "Words that mean alike" — word forms
# whose glossed occurrences lie nearest this word's occurrences in
# interlinear_embeddings (bge-m3; one shared space for Hebrew, Greek
# and Ge'ez word units). Appended BELOW the bibliomancy verse list on
# the Hebrew and Greek word cards; the attested verse list stays
# first and primary. The list is ranked and shows NO similarity
# numbers (Kit's ruling for machine-neighbour lists, 2026-12-21),
# and it is labelled as neighbours by usage, not translation
# equivalents. Behind WORD_CONSTELLATION_ENABLED=1 (the env-flag
# pattern of the other items); no new routes, no writes.
# Words with no embedded units (Ge'ez unresolved forms were never
# embedded — nothing was embedded with an invented gloss) get no
# section at all: it omits itself silently rather than show an
# empty promise.
# Anchor: the unit at (lang, book, chapter, verse, position) names
# the word; the anchor vector is the mean of its stem's own
# occurrence units, capped at the first 50 occurrences so very
# common words do not anchor on thousands of units (the design's
# frequency-skew rule). Position semantics were verified against
# the app's own word tables before build (dependency D-3): Hebrew
# position == words.word_pos and Ge'ez position == meqabyan_words
# .position, exact on the checked sample; Greek position ==
# gnts_words.position, exact — but Greek GLOSSES arrived via the
# gnts->gnt position bridge, which drifts where the two Greek
# editions tokenize differently, so Greek neighbours are labelled
# approximate in the section itself.
# Stem grouping (Kit's ruling, 2026-12-22): constellations group
# and anchor by STEM, not by dressed surface — "the word stems are
# closely related despite the vowels being different," and the
# punctuation marks do not belong. Hebrew key = the consonantal
# stem, taken from the app tables' own key (words.unpointed, the
# same key the Hebrew card's bibliomancy already uses); the anchor
# gathers EVERY pointed dress of the stem (303 units under
# אלהיכ "your God", where the surface-grouped version anchored on
# one dress's handful). Greek key = the bridge repair's normalized
# form (NFD accent-strip, case-fold, punctuation/apparatus strip).
# Ge'ez key = the surface minus punctuation. A neighbour group
# displays its stem form and ONE representative gloss — the most
# frequent gloss among the group's candidate units (ties: the
# best-distance unit's gloss). D-3-style gate, run before build:
# naive mark-stripping agrees with words.unpointed on only 59% of
# Hebrew units (the table also maps final letters to regular forms
# and keeps maqaf as '-'), so Hebrew keys are table-derived
# wherever the tables reach; the code strip — with those two table
# rules folded in — agrees on 99.97% and serves only as fallback
# for surfaces the tables do not cover.
CONSTELLATION_ENABLED = os.environ.get(
    'WORD_CONSTELLATION_ENABLED', '') == '1'
CONSTELLATION_ANCHOR_CAP = 50
CONSTELLATION_CANDIDATES = 200
CONSTELLATION_TOP = 10

import unicodedata

_HEB_FINALS = {'ך': 'כ', 'ם': 'מ', 'ן': 'נ', 'ף': 'פ', 'ץ': 'צ'}
_GR_APPARATUS = '⸀⸂⸃⸄⸅⸁'


def _constellation_key(lang, surface):
    """The stem key a surface groups under, in code. Hebrew:
    consonantal skeleton — cantillation/niqqud (U+0591–U+05C7)
    stripped, maqaf kept as '-' (as words.unpointed keeps it),
    final letters folded to regular forms, other punctuation and
    format characters dropped. Greek: the bridge repair's
    norm_surface, verbatim — apparatus marks stripped, NFD
    accent-strip, case-fold, letters and the elision mark kept.
    Ge'ez: punctuation and separators stripped."""
    s = surface or ''
    if lang == 'he':
        out = []
        for c in s:
            if c == '־':  # maqaf: words.unpointed keeps it as '-'
                out.append('-')
                continue
            if 0x0591 <= ord(c) <= 0x05C7:
                continue
            cat = unicodedata.category(c)
            if cat[0] in 'PZ' or cat == 'Cf':
                continue
            out.append(_HEB_FINALS.get(c, c))
        return ''.join(out)
    if lang == 'gr':
        for ch in _GR_APPARATUS:
            s = s.replace(ch, '')
        s = unicodedata.normalize('NFD', s)
        s = ''.join(c for c in s
                    if unicodedata.category(c) != 'Mn')
        s = s.casefold()
        return ''.join(c for c in s if c.isalpha() or c == '’')
    if lang == 'gz':
        return ''.join(
            c for c in s
            if unicodedata.category(c)[0] not in 'PZ'
            and unicodedata.category(c) != 'Cf')
    return s


def _constellation_surface_at(lang, book_id, chapter, verse, position):
    """The surface the app's own tables show at this coordinate, or
    None. Fallback for an anchor occurrence that has no embedded
    unit of its own (e.g. a Hebrew word with no YLT alignment
    rendering): the form may still be embedded at other occurrences.
    The tables read here are the very tables the units were staged
    from, so the surface found is the staged surface."""
    b = bible()
    if lang == 'he':
        r = b.execute(
            'SELECT w.pointed AS surface FROM words w'
            ' JOIN verses v ON v.verse_id=w.verse_id'
            ' WHERE v.book_id=%s AND v.chapter=%s AND v.verse=%s'
            ' AND w.word_pos=%s',
            (book_id, chapter, verse, position)).fetchone()
        return r['surface'] if r else None
    if lang == 'gr':
        r = b.execute(
            'SELECT w.surface AS surface FROM gnts_words w'
            ' JOIN gnts_verses gv ON gv.gnt_verse_id=w.gnt_verse_id'
            ' WHERE gv.book_id=%s AND gv.chapter=%s AND gv.verse=%s'
            ' AND w.position=%s',
            (book_id, chapter, verse, position)).fetchone()
        return r['surface'] if r else None
    if lang == 'gz':
        r = meqdb().execute(
            'SELECT w.surface AS surface FROM meqabyan_words w'
            ' JOIN verses vv ON vv.verse_id=w.verse_id'
            ' WHERE vv.book_id=? AND vv.chapter=? AND vv.verse=?'
            ' AND w.position=?',
            (book_id, chapter, verse, position)).fetchone()
        return r['surface'] if r else None
    return None


def _constellation_unpointed_at(book_id, chapter, verse, position):
    """The words table's own stem key (unpointed) at this Hebrew
    coordinate, or None."""
    r = bible().execute(
        'SELECT w.unpointed AS unpointed FROM words w'
        ' JOIN verses v ON v.verse_id=w.verse_id'
        ' WHERE v.book_id=%s AND v.chapter=%s AND v.verse=%s'
        ' AND w.word_pos=%s',
        (book_id, chapter, verse, position)).fetchone()
    return r['unpointed'] if r else None


def _constellation_stem(lang, surface, book_id, chapter, verse,
                        position):
    """(stem key, [dressed surfaces]) for the anchor form. Hebrew
    keys come from the words table: the unpointed at the anchor
    coordinate names the stem, and every pointed dress of that
    stem in the table is gathered. Other languages (and Hebrew
    coordinates the table does not reach) fall back to the code
    key over the language's distinct unit surfaces."""
    b = bible()
    if lang == 'he':
        unp = _constellation_unpointed_at(book_id, chapter, verse,
                                          position)
        if unp:
            rows = b.execute(
                'SELECT DISTINCT pointed AS surface FROM words'
                ' WHERE unpointed=%s', (unp,)).fetchall()
            dresses = [r['surface'] for r in rows]
            if surface not in dresses:
                dresses.append(surface)
            return unp, dresses
    key = _constellation_key(lang, surface)
    rows = b.execute(
        'SELECT DISTINCT surface FROM interlinear_embeddings'
        ' WHERE lang=%s', (lang,)).fetchall()
    dresses = [r['surface'] for r in rows
               if _constellation_key(lang, r['surface']) == key]
    if surface not in dresses:
        dresses.append(surface)
    return key, dresses


def _constellation_anchor(lang, book_id, chapter, verse, position):
    """(surface, stem_key, mean_vector) for the anchor word at
    this coordinate, or None when its stem has no embedded units.
    The anchor vector is the mean of the stem's own occurrence
    units — every dressed variant of the stem, capped at the
    first CONSTELLATION_ANCHOR_CAP occurrences."""
    b = bible()
    unit = b.execute(
        'SELECT surface FROM interlinear_embeddings WHERE lang=%s'
        ' AND book_id=%s AND chapter=%s AND verse=%s AND position=%s',
        (lang, book_id, chapter, verse, position)).fetchone()
    surface = unit['surface'] if unit else None
    if surface is None:
        surface = _constellation_surface_at(lang, book_id, chapter,
                                            verse, position)
    if surface is None:
        return None
    key, dresses = _constellation_stem(lang, surface, book_id,
                                       chapter, verse, position)
    if not dresses:
        return None
    rows = b.execute(
        'SELECT embedding::text AS emb FROM interlinear_embeddings'
        ' WHERE lang=%s AND surface = ANY(%s)'
        ' ORDER BY book_id, chapter, verse, position LIMIT %s',
        (lang, dresses, CONSTELLATION_ANCHOR_CAP)).fetchall()
    if not rows:
        return None
    vecs = [_rhythm_parse_vector(r['emb']) for r in rows]
    mean = [sum(col) / len(vecs) for col in zip(*vecs)]
    return surface, key, mean


def _constellation_group(rows, anchor_lang, anchor_key):
    """Group nearest-unit rows by (lang, stem key). A group
    displays its stem form ('form') and ONE representative gloss:
    the most frequent gloss among the group's units, ties broken
    by the best-distance unit's gloss. The group's link target is
    its best (nearest) unit, whose surface and coordinates the
    group row carries. Returns the top CONSTELLATION_TOP groups
    by best distance, excluding the anchor stem itself. Rows may
    carry a precomputed 'key' (Hebrew keys resolved from the
    words table by the caller); otherwise the code key is used.
    Pure function of the rows."""
    groups = {}
    for r in rows:
        key = r.get('key') or _constellation_key(r['lang'],
                                                 r['surface'])
        if r['lang'] == anchor_lang and key == anchor_key:
            continue
        gk = (r['lang'], key)
        g = groups.get(gk)
        if g is None:
            g = groups[gk] = {
                'lang': r['lang'], 'form': key,
                'surface': r['surface'], 'gloss': r['gloss'],
                'book_id': r['book_id'], 'chapter': r['chapter'],
                'verse': r['verse'], 'position': r['position'],
                'dist': r['dist'], '_counts': {}, '_gloss_dist': {}}
        g['_counts'][r['gloss']] = g['_counts'].get(r['gloss'],
                                                   0) + 1
        gd = g['_gloss_dist']
        if r['gloss'] not in gd or r['dist'] < gd[r['gloss']]:
            gd[r['gloss']] = r['dist']
        if r['dist'] < g['dist']:
            g.update(surface=r['surface'], gloss=r['gloss'],
                     book_id=r['book_id'], chapter=r['chapter'],
                     verse=r['verse'], position=r['position'],
                     dist=r['dist'])
    out = []
    for g in groups.values():
        counts = g.pop('_counts')
        gd = g.pop('_gloss_dist')
        top = max(counts.values())
        modal = [gl for gl, n in counts.items() if n == top]
        if g['gloss'] not in modal:
            # g['gloss'] still holds the best unit's gloss; when it
            # is itself modal it wins (the tie rule) — here it is
            # not, so take the modal gloss whose own best unit
            # lies nearest.
            g['gloss'] = min(modal, key=lambda gl: gd[gl])
        out.append(g)
    out.sort(key=lambda g: g['dist'])
    return out[:CONSTELLATION_TOP]


def constellation(lang, book_id, chapter, verse, position):
    """Grouped nearest stems to the anchor word at this
    coordinate, or None when the anchor stem has no embedded
    units."""
    got = _constellation_anchor(lang, book_id, chapter, verse,
                                position)
    if not got:
        return None
    surface, key, mean = got
    emb = '[' + ','.join(repr(x) for x in mean) + ']'
    rows = [dict(r) for r in bible().execute(
        'SELECT lang, surface, gloss, book_id, chapter, verse,'
        ' position, embedding <=> %s::vector AS dist'
        ' FROM interlinear_embeddings'
        ' ORDER BY embedding <=> %s::vector LIMIT %s',
        (emb, emb, CONSTELLATION_CANDIDATES)).fetchall()]
    # Hebrew neighbour keys from the words table itself (the
    # ground truth the D-3 gate vouched for), one batched lookup
    # over just the candidate surfaces; the code key covers any
    # surface the table does not.
    he_surfaces = {r['surface'] for r in rows if r['lang'] == 'he'}
    if he_surfaces:
        m = bible().execute(
            'SELECT DISTINCT pointed AS surface, unpointed'
            ' FROM words WHERE pointed = ANY(%s)',
            (list(he_surfaces),)).fetchall()
        keymap = {r['surface']: r['unpointed'] for r in m}
        for r in rows:
            if r['lang'] == 'he' and r['surface'] in keymap:
                r['key'] = keymap[r['surface']]
    return _constellation_group(rows, lang, key)


def _constellation_card_link(row):
    """Link a neighbour group to its own word card, resolved from
    the group's best (nearest) unit coordinate. Greek resolves via
    the same gnts->gnt position bridge that produced the unit's
    gloss (approximate where the editions drift), falling back to
    the SBLGNT lemma card, which is exact for the token itself."""
    lang, surface = row['lang'], row['surface']
    if lang == 'gz':
        return _mq_word_href(surface)
    b = bible()
    ref = (row['book_id'], row['chapter'], row['verse'],
           row['position'])
    if lang == 'he':
        w = b.execute(
            'SELECT w.word_id FROM words w JOIN verses v'
            ' ON v.verse_id=w.verse_id WHERE v.book_id=%s'
            ' AND v.chapter=%s AND v.verse=%s AND w.word_pos=%s',
            ref).fetchone()
        return u(f"/word/{w['word_id']}") if w else None
    if lang == 'gr':
        s = b.execute(
            'SELECT rw.strongs AS strongs FROM gnts_words gw'
            ' JOIN gnts_verses gs ON gs.gnt_verse_id=gw.gnt_verse_id'
            ' JOIN gnt_verses gv ON gv.book_id=gs.book_id'
            ' AND gv.chapter=gs.chapter AND gv.verse=gs.verse'
            ' JOIN gnt_words rw ON rw.gnt_verse_id=gv.gnt_verse_id'
            ' AND rw.position=gw.position'
            ' WHERE gs.book_id=%s AND gs.chapter=%s AND gs.verse=%s'
            ' AND gw.position=%s', ref).fetchone()
        if s and s['strongs']:
            return u(f"/gword/{s['strongs']}")
        lem = b.execute(
            'SELECT gw.lemma_source AS lemma FROM gnts_words gw'
            ' JOIN gnts_verses gs ON gs.gnt_verse_id=gw.gnt_verse_id'
            ' WHERE gs.book_id=%s AND gs.chapter=%s AND gs.verse=%s'
            ' AND gw.position=%s', ref).fetchone()
        if lem and lem['lemma']:
            return u('/gword/lemma:'
                     + _urlquote(lem['lemma'], safe=''))
    return None


def _constellation_section_html(lang, book_id, chapter, verse,
                                position):
    """The 'Words that mean alike' section for a word card; '' when
    the flag is off, the anchor has no units, or nothing neighbours
    it — the section omits itself silently."""
    if not CONSTELLATION_ENABLED:
        return ''
    groups = constellation(lang, book_id, chapter, verse, position)
    if not groups:
        return ''
    items = []
    greek_involved = lang == 'gr'
    for r in groups:
        link = _constellation_card_link(r)
        form = html.escape(r.get('form') or r['surface'] or '')
        if r['lang'] == 'he':
            form = f'<span class="heb">{form}</span>'
        elif r['lang'] == 'gr':
            form = f'<span lang="grc">{form}</span>'
            greek_involved = True
        name = (f'<a href="{link}">{form}</a>' if link else form)
        items.append(f'<li>{name} — '
                     f'{html.escape(r["gloss"] or "")}</li>')
    out = ('<h2>Words that mean alike</h2>'
           '<p>Word stems whose glossed occurrences the machine'
           ' finds nearest this word\'s — neighbours by usage, not'
           ' translation equivalents.</p>'
           f'<ul>{"".join(items)}</ul>')
    if greek_involved:
        out += ('<p class="dim">Greek neighbours are approximate:'
                ' word positions drift between Greek editions, so a'
                ' Greek form may sit near the word it names rather'
                ' than on it.</p>')
    return out


def _gword_lemma_anchor(lemma):
    """First SBLGNT occurrence coordinate of a lemma — the anchor
    for a /gword/lemma: card's constellation."""
    return bible().execute(
        'SELECT gv.book_id AS book_id, gv.chapter AS chapter,'
        ' gv.verse AS verse, w.position AS position'
        ' FROM gnts_words w JOIN gnts_verses gv'
        ' ON gv.gnt_verse_id=w.gnt_verse_id'
        ' WHERE w.lemma_source=%s'
        ' ORDER BY gv.book_id, gv.chapter, gv.verse, w.position'
        ' LIMIT 1', (lemma,)).fetchone()


def _gword_strongs_anchor(strongs):
    """First SBLGNT coordinate whose position-bridged Strong's is
    this card's — the anchor for a /gword/<strongs> card's
    constellation. None when the word has no bridged SBLGNT
    occurrence (e.g. Septuagint-only words): no anchor, no section."""
    return bible().execute(
        'SELECT gs.book_id AS book_id, gs.chapter AS chapter,'
        ' gs.verse AS verse, gw.position AS position'
        ' FROM gnts_words gw JOIN gnts_verses gs'
        ' ON gs.gnt_verse_id=gw.gnt_verse_id'
        ' JOIN gnt_verses gv ON gv.book_id=gs.book_id'
        ' AND gv.chapter=gs.chapter AND gv.verse=gs.verse'
        ' JOIN gnt_words rw ON rw.gnt_verse_id=gv.gnt_verse_id'
        ' AND rw.position=gw.position'
        ' WHERE rw.strongs=%s'
        ' ORDER BY gs.book_id, gs.chapter, gs.verse, gw.position'
        ' LIMIT 1', (strongs,)).fetchone()


# ---------------------------------------------------------------- Meqabyan interlinear
# Kit 2026-12-21: an interlinear reader for the Meqabyan books (93-95) —
# functionality, not a mockup. The Ge'ez text and its gloss layer live
# in the SQLite corpus (bible_v2.db) only, so this reader opens that
# file READ-ONLY (mode=ro) and never writes to it. Every word of every
# verse is shown with its gloss beneath; a form whose gloss is NULL is
# shown as unresolved — never silently dropped, never given an invented
# gloss. Clicking a word opens its gloss-layer card (route, target,
# Dillmann entry, evidence).
import sqlite3
from urllib.parse import quote as _urlquote
from flask import abort

MEQABYAN_DB = (os.environ.get('MEQABYAN_DB')
               or os.path.join(BASE, '..', 'bible_v2.db'))
MEQABYAN_BOOKS = (93, 94, 95)


def meqdb():
    """Read-only SQLite handle on the Meqabyan gloss corpus."""
    if 'meqdb' not in g:
        if not os.path.exists(MEQABYAN_DB):
            abort(503, 'The Meqabyan corpus (bible_v2.db) is not '
                       'available on this instance.')
        con = sqlite3.connect(f'file:{MEQABYAN_DB}?mode=ro', uri=True)
        con.row_factory = sqlite3.Row
        g.meqdb = con
    return g.meqdb


def _mq_book_name(n):
    r = meqdb().execute('SELECT name_en FROM books WHERE book_id=?',
                        (n,)).fetchone()
    return r['name_en'] if r else f'Book {n}'


def _mq_chapters(n):
    return [r['chapter'] for r in meqdb().execute(
        'SELECT DISTINCT chapter FROM verses WHERE book_id=? '
        'ORDER BY chapter', (n,)).fetchall()]


def _mq_word_href(form):
    return u('/meqabyan/word/' + _urlquote(form, safe=''))


MQ_CSS = '''
.mq{max-width:900px;margin:0 auto;color:#2a1f0d}
.mq-verse{margin:0 0 14px 0}
.mq-verse .vnum{font-size:.7em;color:#8a6d3b;vertical-align:super;margin-right:6px}
.mqw{display:inline-flex;flex-direction:column;align-items:center;vertical-align:top;
margin:0 .16em .45em;padding:.22em .3em;border-radius:6px;text-decoration:none;color:inherit}
.mqw:hover{background:rgba(184,155,94,.18)}
.mqs{font-size:1.3em;line-height:1.35}
.mqg{font-size:.72em;color:#5a4a2a;text-align:center;line-height:1.25;max-width:11em}
.mq-unres .mqs{color:#7a2d1d}
.mq-unres-g{color:#a33327;font-style:italic}
.mq-cover{text-align:center;color:#5a4a2a;background:rgba(255,252,240,.92);
border:1px solid #b89b5e;border-radius:8px;padding:8px 12px;margin:12px auto;max-width:640px}
.mq-books{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:14px 0 4px}
.mq-books a{background:rgba(255,252,240,.92);border:1px solid #b89b5e;border-radius:8px;
padding:6px 16px;text-decoration:none;color:#5a3c0a}
.mq-books a.cur{border-color:#5a3c0a;font-weight:bold;background:rgba(184,155,94,.22)}
.mq-chaps{text-align:center;font-size:.92em;line-height:2;margin:6px auto 14px;max-width:760px}
.mq-chaps a{margin:0 .28em;text-decoration:none}
.mq-chaps a.cur{font-weight:bold;text-decoration:underline}
.mq-word{max-width:760px;margin:0 auto}
.mq-ev{white-space:pre-wrap;background:rgba(255,252,240,.88);border:1px solid #b89b5e;
border-radius:8px;padding:10px 14px;font-size:.92em;line-height:1.55}
'''


@app.route('/meqabyan')
def meqabyan_default():
    return redirect(u('/meqabyan/93/1'))


@app.route('/meqabyan/<int:n>/<int:c>')
def meqabyan_chapter(n, c):
    if n not in MEQABYAN_BOOKS:
        return 'Unknown book', 404
    db = meqdb()
    vrows = db.execute(
        'SELECT verse_id, verse FROM verses WHERE book_id=? '
        'AND chapter=? ORDER BY verse', (n, c)).fetchall()
    if not vrows:
        return 'Unknown chapter', 404
    blocks = []
    total = glossed = 0
    for vr in vrows:
        words = db.execute(
            'SELECT w.surface AS surface, g.gloss AS gloss '
            'FROM meqabyan_words w '
            'LEFT JOIN meqabyan_gloss g ON g.form = w.surface '
            'WHERE w.verse_id=? ORDER BY w.position',
            (vr['verse_id'],)).fetchall()
        cells = []
        for w in words:
            total += 1
            href = _mq_word_href(w['surface'])
            surf = html.escape(w['surface'])
            if w['gloss']:
                glossed += 1
                cells.append(
                    f'<a class="mqw" href="{href}">'
                    f'<span class="mqs" lang="gez">{surf}</span>'
                    f'<span class="mqg">'
                    f'{html.escape(w["gloss"])}</span></a>')
            else:
                cells.append(
                    f'<a class="mqw mq-unres" href="{href}">'
                    f'<span class="mqs" lang="gez">{surf}</span>'
                    f'<span class="mqg mq-unres-g">'
                    f'— unresolved</span></a>')
        kindred_link = ''
        if KINDRED_ENABLED:
            kurl = u(f'/kindred/{n}/{c}/{vr["verse"]}')
            kindred_link = (f' <a href="{kurl}">kindred verses</a>')
        blocks.append(f'<div class="mq-verse" id="v{vr["verse"]}">'
                      f'<span class="vnum">{vr["verse"]}</span>'
                      + ''.join(cells) + kindred_link + '</div>')
    unres = total - glossed
    pct = (100.0 * glossed / total) if total else 0.0
    coverage = (f'<p class="mq-cover">{glossed} of {total} words '
                f'glossed ({pct:.1f}%); {unres} unresolved</p>')
    chaps = _mq_chapters(n)
    prev = nxt = None
    if c in chaps:
        i = chaps.index(c)
        if i > 0:
            prev = (n, chaps[i - 1])
        elif n > MEQABYAN_BOOKS[0]:
            prev = (n - 1, _mq_chapters(n - 1)[-1])
        if i < len(chaps) - 1:
            nxt = (n, chaps[i + 1])
        elif n < MEQABYAN_BOOKS[-1]:
            nxt = (n + 1, _mq_chapters(n + 1)[0])
    nav = '<div class="read-nav">'
    nav += (f'<a href="{u(f"/meqabyan/{prev[0]}/{prev[1]}")}">'
            f'← {html.escape(_mq_book_name(prev[0]))} {prev[1]}</a>'
            if prev else '<span></span>')
    nav += (f'<a href="{u(f"/meqabyan/{nxt[0]}/{nxt[1]}")}">'
            f'{html.escape(_mq_book_name(nxt[0]))} {nxt[1]} →</a>'
            if nxt else '<span></span>')
    nav += '</div>'
    books_nav = '<div class="mq-books">'
    for b in MEQABYAN_BOOKS:
        bc = c if c in _mq_chapters(b) else 1
        cur = ' class="cur"' if b == n else ''
        books_nav += (f'<a href="{u(f"/meqabyan/{b}/{bc}")}"{cur}>'
                      f'{html.escape(_mq_book_name(b))}</a>')
    books_nav += '</div>'
    chap_links = '<div class="mq-chaps">' + ''.join(
        f'<a href="{u(f"/meqabyan/{n}/{ch}")}"'
        + (' class="cur"' if ch == c else '') + f'>{ch}</a>'
        for ch in chaps) + '</div>'
    name = _mq_book_name(n)
    body = (f'<style>{MQ_CSS}{READ_CSS}</style>'
            f'<div class="read-head"><h2>{html.escape(name)} {c}</h2>'
            f'<div class="dim">Meqabyan interlinear — Ge\'ez with '
            f'word-by-word gloss</div></div>'
            f'{books_nav}{chap_links}{coverage}'
            f'<div class="mq">{"".join(blocks)}</div>{nav}'
            f'<p style="text-align:center">Words marked '
            f'<i>— unresolved</i> have no gloss yet; the gloss layer '
            f'never guesses. Click any word for its gloss card.</p>')
    return render(f'{name} {c} — Meqabyan interlinear', body,
                  current_translation())


# ---------------------------------------------------------------- Enoch & Jubilees interlinear
# Parallel to the Meqabyan reader above, for 1 Enoch (91),
# Jubilees (92) and 4 Baruch (101), admitted 2026-12-22. Same SQLite corpus, same
# meqabyan_words token table and the same shared gloss layer
# (meqabyan_gloss) — so this section reuses meqdb(), _mq_book_name(),
# _mq_chapters(), _mq_word_href() and MQ_CSS, and word cards stay on
# the shared /meqabyan/word route. The one difference from Meqabyan:
# under each verse's word cells, the verse's Charles English (R. H.
# Charles's public-domain translation, held in kjv_words for these
# books) is rendered as one line when tokens exist for that verse;
# verses with no English tokens render no English line at all.
# 4 Baruch (101) has no English at all (no public-domain translation
# exists), so its pages carry no Charles line and no Charles note.
ETHIOPIC_BOOKS = (91, 92, 101)

ETH_CSS = '''
.mq-eng{font-size:.95em;line-height:1.5;color:#3a2c12;margin:2px 0 0 4px}
.mq-eng-tag{font-size:.72em;font-weight:bold;letter-spacing:.04em;
color:#8a6d3b;text-transform:uppercase;margin-right:6px}
'''


def _eth_text_prefix(book_id):
    return 'ethiopic' if book_id in ETHIOPIC_BOOKS else 'meqabyan'


@app.route('/ethiopic')
def ethiopic_default():
    return redirect(u('/ethiopic/91/1'))


@app.route('/ethiopic/<int:n>/<int:c>')
def ethiopic_chapter(n, c):
    if n not in ETHIOPIC_BOOKS:
        return 'Unknown book', 404
    db = meqdb()
    vrows = db.execute(
        'SELECT verse_id, verse FROM verses WHERE book_id=? '
        'AND chapter=? ORDER BY verse', (n, c)).fetchall()
    if not vrows:
        return 'Unknown chapter', 404
    has_eng = db.execute(
        'SELECT 1 FROM kjv_words k JOIN verses v '
        'ON v.verse_id = k.verse_id WHERE v.book_id=? LIMIT 1',
        (n,)).fetchone() is not None
    blocks = []
    total = glossed = 0
    for vr in vrows:
        words = db.execute(
            'SELECT w.surface AS surface, g.gloss AS gloss '
            'FROM meqabyan_words w '
            'LEFT JOIN meqabyan_gloss g ON g.form = w.surface '
            'WHERE w.verse_id=? ORDER BY w.position',
            (vr['verse_id'],)).fetchall()
        cells = []
        for w in words:
            total += 1
            href = _mq_word_href(w['surface'])
            surf = html.escape(w['surface'])
            if w['gloss']:
                glossed += 1
                cells.append(
                    f'<a class="mqw" href="{href}">'
                    f'<span class="mqs" lang="gez">{surf}</span>'
                    f'<span class="mqg">'
                    f'{html.escape(w["gloss"])}</span></a>')
            else:
                cells.append(
                    f'<a class="mqw mq-unres" href="{href}">'
                    f'<span class="mqs" lang="gez">{surf}</span>'
                    f'<span class="mqg mq-unres-g">'
                    f'— unresolved</span></a>')
        eng_rows = db.execute(
            'SELECT kjv_word FROM kjv_words WHERE verse_id=? '
            'ORDER BY kjv_pos', (vr['verse_id'],)).fetchall()
        eng_line = ''
        if eng_rows:
            eng_text = html.escape(
                ' '.join(r['kjv_word'] for r in eng_rows))
            eng_line = (f'<div class="mq-eng">'
                        f'<span class="mq-eng-tag">Charles</span>'
                        f'{eng_text}</div>')
        kindred_link = ''
        if KINDRED_ENABLED:
            kurl = u(f'/kindred/{n}/{c}/{vr["verse"]}')
            kindred_link = (f' <a href="{kurl}">kindred verses</a>')
        blocks.append(f'<div class="mq-verse" id="v{vr["verse"]}">'
                      f'<span class="vnum">{vr["verse"]}</span>'
                      + ''.join(cells) + eng_line + kindred_link
                      + '</div>')
    unres = total - glossed
    pct = (100.0 * glossed / total) if total else 0.0
    coverage = (f'<p class="mq-cover">{glossed} of {total} words '
                f'glossed ({pct:.1f}%); {unres} unresolved</p>')
    chaps = _mq_chapters(n)
    prev = nxt = None
    if c in chaps:
        i = chaps.index(c)
        if i > 0:
            prev = (n, chaps[i - 1])
        elif n > ETHIOPIC_BOOKS[0]:
            prev = (ETHIOPIC_BOOKS[ETHIOPIC_BOOKS.index(n) - 1],
                    _mq_chapters(ETHIOPIC_BOOKS[
                        ETHIOPIC_BOOKS.index(n) - 1])[-1])
        if i < len(chaps) - 1:
            nxt = (n, chaps[i + 1])
        elif n < ETHIOPIC_BOOKS[-1]:
            nxt = (ETHIOPIC_BOOKS[ETHIOPIC_BOOKS.index(n) + 1],
                   _mq_chapters(ETHIOPIC_BOOKS[
                       ETHIOPIC_BOOKS.index(n) + 1])[0])
    nav = '<div class="read-nav">'
    nav += (f'<a href="{u(f"/ethiopic/{prev[0]}/{prev[1]}")}">'
            f'← {html.escape(_mq_book_name(prev[0]))} {prev[1]}</a>'
            if prev else '<span></span>')
    nav += (f'<a href="{u(f"/ethiopic/{nxt[0]}/{nxt[1]}")}">'
            f'{html.escape(_mq_book_name(nxt[0]))} {nxt[1]} →</a>'
            if nxt else '<span></span>')
    nav += '</div>'
    books_nav = '<div class="mq-books">'
    for b in ETHIOPIC_BOOKS:
        bc = c if c in _mq_chapters(b) else 1
        cur = ' class="cur"' if b == n else ''
        books_nav += (f'<a href="{u(f"/ethiopic/{b}/{bc}")}"{cur}>'
                      f'{html.escape(_mq_book_name(b))}</a>')
    books_nav += '</div>'
    chap_links = '<div class="mq-chaps">' + ''.join(
        f'<a href="{u(f"/ethiopic/{n}/{ch}")}"'
        + (' class="cur"' if ch == c else '') + f'>{ch}</a>'
        for ch in chaps) + '</div>'
    name = _mq_book_name(n)
    eng_note = ', with the Charles English' if has_eng else ''
    foot_eng = (' The English line, where present, is R. H. '
                'Charles\'s translation.' if has_eng else '')
    body = (f'<style>{MQ_CSS}{ETH_CSS}{READ_CSS}</style>'
            f'<div class="read-head"><h2>{html.escape(name)} {c}</h2>'
            f'<div class="dim">Ge\'ez with word-by-word gloss'
            f'{eng_note}</div></div>'
            f'{books_nav}{chap_links}{coverage}'
            f'<div class="mq">{"".join(blocks)}</div>{nav}'
            f'<p style="text-align:center">Words marked '
            f'<i>— unresolved</i> have no gloss yet; the gloss layer '
            f'never guesses. Click any word for its gloss card.'
            f'{foot_eng}</p>')
    return render(f'{name} {c} — Ethiopic interlinear', body,
                  current_translation())


# ---------------------------------------------------------------- Apocrypha & extra books
# The deuterocanon (67-74) and the Queue 2 books (75-79, 85, 86, 97,
# 98) live only in the SQLite corpus — the Postgres corpus stops at
# book 66, so no main-reader section has ever served them. This
# section follows the Ethiopic reader's pattern on the same read-only
# corpus: the English text (kjv_words) is the primary line, and where
# the book has a Greek witness the LXX verse text (via lxx_crosswalk)
# rides beneath it. English sources per book are recorded in
# APOCRYPHA_ENG (the KJVA module text for the Tier-1 books and the
# Queue 2 Greek books; Brenton for 76, 77, 85; Charles 1900 for the
# Ascension of Isaiah; James 1924 for the Apocalypse of Peter).
# Book 79 (4 Ezra) is complete: KJVA frame (chs. 1-2 and 15-16)
# plus the Box 1917 core (chs. 3-14) — see APOCRYPHA_NOTES and
# the chapter-aware tag in _apo_eng_src.
APOCRYPHA_BOOKS = (67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78,
                   79, 85, 86, 97, 98)
APOCRYPHA_ENG = {67: 'KJVA', 68: 'KJVA', 69: 'KJVA', 70: 'KJVA',
                 71: 'KJVA', 72: 'KJVA', 73: 'KJVA', 74: 'KJVA',
                 75: 'KJVA', 76: 'Brenton', 77: 'Brenton',
                 78: 'KJVA', 79: 'KJVA', 85: 'Brenton', 86: 'KJVA',
                 97: 'Charles 1900', 98: 'James 1924'}
APOCRYPHA_NOTES = {
    79: 'Complete: chapters 1–2 and 15–16 from the KJVA; chapters '
        '3–14 from Box (1917), translated from the Syriac. Six '
        'verses absent in that tradition (7:9; 9:11; 11:41; 14:2; '
        '14:11–12) stand empty.',
}


def _apo_eng_src(n, c):
    # Book 79's English is chapter-split: KJVA frame (chs. 1-2 and
    # 15-16), Box 1917 core (chs. 3-14). All other books take the
    # single per-book tag from APOCRYPHA_ENG.
    if n == 79:
        return 'Box (1917)' if 3 <= c <= 14 else 'KJVA'
    return APOCRYPHA_ENG[n]

APO_CSS = '''
.mq-apo p{font-size:1.02em;line-height:1.6;margin:0}
.mq-grk{font-size:.95em;line-height:1.5;color:#4a3a20;margin:2px 0 0 4px}
'''


@app.route('/apocrypha')
def apocrypha_default():
    return redirect(u('/apocrypha/67/1'))


@app.route('/apocrypha/<int:n>/<int:c>')
def apocrypha_chapter(n, c):
    if n not in APOCRYPHA_BOOKS:
        return 'Unknown book', 404
    db = meqdb()
    vrows = db.execute(
        'SELECT verse_id, verse FROM verses WHERE book_id=? '
        'AND chapter=? ORDER BY verse', (n, c)).fetchall()
    if not vrows:
        return 'Unknown chapter', 404
    has_grk = db.execute(
        'SELECT 1 FROM lxx_crosswalk x JOIN verses v '
        'ON v.verse_id = x.mt_verse_id WHERE v.book_id=? LIMIT 1',
        (n,)).fetchone() is not None
    blocks = []
    for vr in vrows:
        eng_rows = db.execute(
            'SELECT kjv_word FROM kjv_words WHERE verse_id=? '
            'ORDER BY kjv_pos', (vr['verse_id'],)).fetchall()
        eng_text = html.escape(
            ' '.join(r['kjv_word'] for r in eng_rows))
        grk_line = ''
        if has_grk:
            grows = db.execute(
                'SELECT lv.text AS text FROM lxx_crosswalk x '
                'JOIN lxx_verses lv ON lv.verse_id = x.lxx_verse_id '
                'WHERE x.mt_verse_id=? ORDER BY x.lxx_verse_id',
                (vr['verse_id'],)).fetchall()
            gtexts = []
            for gr in grows:
                if gr['text'] and (not gtexts
                                   or gtexts[-1] != gr['text']):
                    gtexts.append(gr['text'])
            if gtexts:
                grk_line = (f'<div class="mq-grk" lang="grc">'
                            f'<span class="mq-eng-tag">'
                            f'Greek (LXX)</span>'
                            f'{html.escape(" ".join(gtexts))}</div>')
        blocks.append(f'<div class="mq-verse" id="v{vr["verse"]}">'
                      f'<p><span class="vnum">{vr["verse"]}</span>'
                      f'{eng_text}</p>{grk_line}</div>')
    chaps = _mq_chapters(n)
    prev = nxt = None
    if c in chaps:
        i = chaps.index(c)
        if i > 0:
            prev = (n, chaps[i - 1])
        elif n > APOCRYPHA_BOOKS[0]:
            prev = (APOCRYPHA_BOOKS[APOCRYPHA_BOOKS.index(n) - 1],
                    _mq_chapters(APOCRYPHA_BOOKS[
                        APOCRYPHA_BOOKS.index(n) - 1])[-1])
        if i < len(chaps) - 1:
            nxt = (n, chaps[i + 1])
        elif n < APOCRYPHA_BOOKS[-1]:
            nxt = (APOCRYPHA_BOOKS[APOCRYPHA_BOOKS.index(n) + 1],
                   _mq_chapters(APOCRYPHA_BOOKS[
                       APOCRYPHA_BOOKS.index(n) + 1])[0])
    nav = '<div class="read-nav">'
    nav += (f'<a href="{u(f"/apocrypha/{prev[0]}/{prev[1]}")}">'
            f'← {html.escape(_mq_book_name(prev[0]))} {prev[1]}</a>'
            if prev else '<span></span>')
    nav += (f'<a href="{u(f"/apocrypha/{nxt[0]}/{nxt[1]}")}">'
            f'{html.escape(_mq_book_name(nxt[0]))} {nxt[1]} →</a>'
            if nxt else '<span></span>')
    nav += '</div>'
    books_nav = '<div class="mq-books">'
    for b in APOCRYPHA_BOOKS:
        bchaps = _mq_chapters(b)
        bc = c if c in bchaps else bchaps[0]
        cur = ' class="cur"' if b == n else ''
        books_nav += (f'<a href="{u(f"/apocrypha/{b}/{bc}")}"{cur}>'
                      f'{html.escape(_mq_book_name(b))}</a>')
    books_nav += '</div>'
    chap_links = '<div class="mq-chaps">' + ''.join(
        f'<a href="{u(f"/apocrypha/{n}/{ch}")}"'
        + (' class="cur"' if ch == c else '') + f'>{ch}</a>'
        for ch in chaps) + '</div>'
    name = _mq_book_name(n)
    src = _apo_eng_src(n, c)
    grk_note = ', with the Greek (LXX) line' if has_grk else ''
    note = ''
    if n in APOCRYPHA_NOTES:
        note = (f'<p class="mq-cover">'
                f'{html.escape(APOCRYPHA_NOTES[n])}</p>')
    foot_grk = (' The Greek line is the Septuagint (LXX) text as '
                'held in this corpus.' if has_grk else '')
    body = (f'<style>{MQ_CSS}{ETH_CSS}{APO_CSS}{READ_CSS}</style>'
            f'<div class="read-head"><h2>{html.escape(name)} {c}</h2>'
            f'<div class="dim">English ({html.escape(src)})'
            f'{grk_note}</div></div>'
            f'{books_nav}{chap_links}{note}'
            f'<div class="mq mq-apo">{"".join(blocks)}</div>{nav}'
            f'<p style="text-align:center">The English text is '
            f'{html.escape(src)}.{foot_grk}</p>')
    return render(f'{name} {c} — Apocrypha & extra books', body,
                  current_translation())


@app.route('/meqabyan/word/<path:form>')
def meqabyan_word(form):
    db = meqdb()
    r = db.execute('SELECT * FROM meqabyan_gloss WHERE form=?',
                   (form,)).fetchone()
    if not r:
        return 'Unknown word', 404
    occ = db.execute(
        'SELECT v.book_id AS book_id, v.chapter AS chapter, '
        'v.verse AS verse FROM meqabyan_words w '
        'JOIN verses v ON v.verse_id = w.verse_id WHERE w.surface=? '
        'ORDER BY v.book_id, v.chapter, v.verse', (form,)).fetchall()
    esc = html.escape
    parts = [f'<div class="mq-word">',
             f'<h2 lang="gez" style="text-align:center">'
             f'{esc(form)}</h2>']
    if r['gloss']:
        parts.append(f'<p style="text-align:center;font-size:1.25em">'
                     f'{esc(r["gloss"])}</p>')
    else:
        parts.append('<p style="text-align:center;font-size:1.25em" '
                     'class="mq-unres-g">— unresolved: no gloss has '
                     'been established for this form yet.</p>')
    if r['gloss_brief']:
        parts.append(f'<p><b>Brief gloss:</b> '
                     f'{esc(r["gloss_brief"])}</p>')
    meta = [f'<b>Route:</b> {esc(r["route"])}',
            f'<b>Tokens in corpus:</b> {r["tokens"]}',
            f'<b>Bucket:</b> {esc(r["bucket"])}']
    if r['proper_name']:
        meta.append('<b>Proper name</b>')
    if r['gloss_lang']:
        meta.append(f'<b>Gloss language:</b> {esc(r["gloss_lang"])}')
    parts.append('<p>' + ' · '.join(meta) + '</p>')
    if r['target']:
        t = db.execute('SELECT 1 FROM meqabyan_gloss WHERE form=?',
                       (r['target'],)).fetchone()
        tlink = (f'<a href="{_mq_word_href(r["target"])}">'
                 f'{esc(r["target"])}</a>' if t else esc(r['target']))
        parts.append(f'<p><b>Glossed via target:</b> '
                     f'<span lang="gez">{tlink}</span></p>')
    if r['entry_n']:
        parts.append(f'<p><b>Dillmann entry:</b> '
                     f'{esc(str(r["entry_n"]))} '
                     f'(<i>Lexicon Linguae Aethiopicae</i>)</p>')
    if r['evidence']:
        parts.append(f'<h3>Evidence</h3><div class="mq-ev">'
                     f'{esc(r["evidence"])}</div>')
    if occ:
        items = []
        for o in occ[:300]:
            ref = (f'{_mq_book_name(o["book_id"])} '
                   f'{o["chapter"]}:{o["verse"]}')
            prefix = _eth_text_prefix(o["book_id"])
            href = u(f'/{prefix}/{o["book_id"]}/{o["chapter"]}'
                     f'#v{o["verse"]}')
            items.append(f'<li><a href="{href}">{esc(ref)}</a></li>')
        parts.append(f'<h3>Occurrences ({len(occ)})</h3><ul>'
                     + ''.join(items) + '</ul>')
        first = occ[0]
        first_prefix = _eth_text_prefix(first["book_id"])
        back = u(f'/{first_prefix}/{first["book_id"]}/{first["chapter"]}'
                 f'#v{first["verse"]}')
        parts.append(f'<p><a href="{back}">← Back to the text</a></p>')
    parts.append('</div>')
    body = (f'<style>{MQ_CSS}</style>' + ''.join(parts))
    return render(f'{form} — Meqabyan word card', body,
                  current_translation())


if __name__ == '__main__':
    port = int(os.environ.get('PORT', '5057'))
    app.run(host='127.0.0.1', port=port, debug=False)
