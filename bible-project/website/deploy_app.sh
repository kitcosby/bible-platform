#!/bin/bash
# deploy_app.sh — deploy the unified Bible website app_v2.py to one instance.
#
# Usage: deploy_app.sh <source_file> <staging|prod|debug>
#
# One code file serves all three instances; per-instance differences
# (PORT, SCRIPT_NAME, APP_DB, feature env flags) come from supervisor
# env / env files, never from file edits. The debug instance runs the
# SAME file as prod (/opt/bible/website/app_v2.py) with its own env —
# deploying target "debug" swaps that shared file and restarts only
# bible-debug; deploying "prod" swaps it and restarts only bible.
#
# Steps: byte-compile check -> timestamped backup -> swap (mode
# preserved) -> restart that instance only -> health check
# (GET / == 200 on the instance port, up to ~30s) -> auto-rollback
# (restore backup + restart) on any failure. Prints old/new sha256.
set -u
SRC="${1:-}"
TARGET="${2:-}"
SUPER="supervisorctl -c /etc/supervisor/conf.d/lampy.conf"

case "$TARGET" in
  staging) DEST=/opt/stage/flask/app_v2.py;    PROG=bible-staging; PORT=5058 ;;
  prod)    DEST=/opt/bible/website/app_v2.py;  PROG=bible;         PORT=5057 ;;
  debug)   DEST=/opt/bible/website/app_v2.py;  PROG=bible-debug;   PORT=5059 ;;
  *) echo "usage: $0 <source_file> <staging|prod|debug>" >&2; exit 2 ;;
esac
[ -f "$SRC" ] || { echo "FAIL: source $SRC not found" >&2; exit 2; }
[ -f "$DEST" ] || { echo "FAIL: dest $DEST not found" >&2; exit 2; }

TS=$(date +%Y%m%dT%H%M%S)
BAK="${DEST}.bak-pre-deploy-${TS}"
OLD_SHA=$(sha256sum "$DEST" | cut -d' ' -f1)
NEW_SHA=$(sha256sum "$SRC" | cut -d' ' -f1)
MODE=$(stat -c '%a' "$DEST")

echo "deploy target=$TARGET prog=$PROG port=$PORT"
echo "  dest     $DEST"
echo "  old sha  $OLD_SHA"
echo "  new sha  $NEW_SHA"

python3 -m py_compile "$SRC" || { echo "FAIL: source does not byte-compile; nothing changed" >&2; exit 1; }

cp -a "$DEST" "$BAK" || { echo "FAIL: backup failed; nothing changed" >&2; exit 1; }
echo "  backup   $BAK"

rollback() {
  echo "ROLLBACK: restoring $BAK"
  cp -a "$BAK" "$DEST"
  $SUPER restart "$PROG" >/dev/null 2>&1
  echo "  restored sha $(sha256sum "$DEST" | cut -d' ' -f1)"
}

cp "$SRC" "$DEST" && chmod "$MODE" "$DEST"
if [ "$(sha256sum "$DEST" | cut -d' ' -f1)" != "$NEW_SHA" ]; then
  echo "FAIL: post-swap sha mismatch" >&2; rollback; exit 1
fi

$SUPER restart "$PROG" >/dev/null 2>&1
ok=""
for i in $(seq 1 15); do
  sleep 2
  code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 5 "http://127.0.0.1:${PORT}/" 2>/dev/null)
  if [ "$code" = "200" ]; then ok=1; break; fi
done
if [ -z "$ok" ]; then
  echo "FAIL: $PROG did not answer 200 on port $PORT after restart" >&2
  $SUPER status "$PROG" || true
  rollback; exit 1
fi

echo "  health   GET / on :$PORT -> 200"
$SUPER status "$PROG"
echo "DEPLOY OK target=$TARGET old=$OLD_SHA new=$NEW_SHA backup=$BAK"
