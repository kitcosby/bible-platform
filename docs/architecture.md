# Bible Platform — Architecture

_Living document — maintained by the weekly diagram-maintenance run (context diagram, level-1 DFD, and ER diagram for this repository). Last full review: 2026-12-08, at HEAD `ab095eed` (PR #35 merge)._

## System overview

`bible-platform` is the consolidation monorepo for all of Kit's Bible work (root `README.md`, OBSERVED). It holds four subtrees, each carrying its full history from its original repository:

| Subtree | Role | Status |
| --- | --- | --- |
| `bible-project/` | Hebrew Bible database, word alignment, lexicon, and the translation-builder website; also hosts the MCP gateway (`bible-project/mcp-gateway/`) | Live — the main work |
| `BibleApp/` | TypeScript "Build Your Translation" study-app monorepo (pnpm workspaces: Express API, React front end, shared libs) | Live — API deployed on Lampy; front end still scaffold-stage |
| `BibleApp-pwa/` | Installable offline progressive web app (single-page client + service worker) | Live — hosted on Vercel, pointed at the Lampy services |
| `Bible/` | Earlier partial database copy | Historical — its own README banner says current work continues in `bible-project` (OBSERVED) |

This document models the platform at platform level: how the subtrees, the Lampy deployment, and the MCP gateway fit together. Subtree-internal detail lives in each subtree's own architecture doc, all present in this tree: `bible-project/docs/architecture.md`, `BibleApp/docs/architecture.md`, `BibleApp-pwa/docs/architecture.md`, `Bible/docs/architecture.md`. Where this platform picture and a subtree doc differ, the difference is called out in the grounding notes.

The runtime home is the **Lampy** node (the laptop's WSL distro): PostgreSQL holds the live corpus and application data, Supervisor runs the website, the BibleApp API, and the gateway, and Apache fronts the HTTP services. The gateway is the platform's agent-facing surface: an MCP server with its own OAuth 2.1 authorization server, through which approved external AI clients (ChatGPT apps, Muse) read — and, at the higher privilege tiers, write and administer — the Lampy estate.

## Context diagram

```mermaid
flowchart LR
    KIT["Kit Cosby — owner / operator"]
    READER["Bible reader / translator"]
    GPT["ChatGPT apps — external MCP clients"]
    CLAUDE["Muse — agent collaborator"]
    SRC["Public-domain source corpora — OSHB, KJV, YLT, LXX and witness texts"]
    GH["GitHub — kitcosby/bible-platform"]
    VERCEL["Vercel — PWA hosting"]

    subgraph PLATFORM["Bible Platform — monorepo + Lampy deployment"]
        BP["Bible corpus pipeline and translation-builder website — bible-project/"]
        GW["MCP gateway + OAuth authorization server — bible-project/mcp-gateway/"]
        API["BibleApp core API — BibleApp/artifacts/api-server"]
        PWA["Offline PWA client — BibleApp-pwa/"]
        HIST["Historical database copy — Bible/"]
    end

    KIT -->|"build and curation decisions, corpus rulings"| BP
    KIT -->|"token minting and OAuth approval decisions — gw_admin.py"| GW
    SRC -->|"source texts and morphology data"| BP
    READER -->|"verse, word and rendering requests"| BP
    BP -->|"reading pages, word options and exports"| READER
    READER -->|"reading and authoring requests"| PWA
    PWA -->|"app shell and cached corpus responses"| READER
    PWA -->|"corpus, auth and search API calls — /bible"| BP
    PWA -->|"authoring API calls — /api"| API
    GPT -->|"MCP tool calls with OAuth bearer token"| GW
    GW -->|"tool results — files, query rows, catalog records"| GPT
    CLAUDE -->|"MCP tool calls and queue messages"| GW
    GW -->|"tool results and inbox messages"| CLAUDE
    BP -->|"commits — corpus code, data and docs"| GH
    GH -->|"clones and deploy sources"| BP
    PWA -->|"static deployment"| VERCEL
```

## Level-1 DFD

```mermaid
flowchart LR
    KIT["Kit Cosby — owner / operator"]
    READER["Bible reader / translator"]
    CLIENT["External MCP clients — ChatGPT apps, Muse"]
    SRC["Public-domain source corpora"]

    P1["1.0 Build corpus database"]
    P2["2.0 Sync corpus to PostgreSQL"]
    P3["3.0 Serve translation-builder website"]
    P4["4.0 Serve BibleApp core API"]
    P5["5.0 Serve offline PWA client"]
    P6["6.0 Operate MCP gateway"]
    P7["7.0 Administer and monitor gateway"]

    D1[("D1 SQLite build corpus — bible_v2.db")]
    D2[("D2 PG bible — live corpus")]
    D3[("D3 PG bible_app — website users and translations")]
    D4[("D4 PG allowlisted estate — 32 databases")]
    D5[("D5 Gateway secret stores — /home/mcpgw/secrets")]
    D6[("D6 Artifact catalog — SQLite catalog.db")]
    D7[("D7 PG artifact_catalog — embedding store")]
    D8[("D8 GPT queue — inbox, outbox and acks files")]
    D9[("D9 PWA service-worker caches — byot-v20, byot-api-v3")]
    D10[("D10 Gateway audit log and dump files")]
    D11[("D11 Lampy deployment tree — clones, /opt services")]

    SRC -->|"source texts"| P1
    KIT -->|"curation and repair inputs"| P1
    P1 -->|"assembled and migrated corpus"| D1
    P1 -->|"build scripts and schema changes"| D11
    D1 -->|"sync CSV extracts"| P2
    P2 -->|"corpus loads and updates"| D2
    P2 -->|"split pg_dump parts — database/"| D11
    READER -->|"reading and translation requests"| P3
    D2 -->|"corpus verses, words and renderings"| P3
    D3 -->|"accounts and saved translations"| P3
    P3 -->|"saved word choices and translations"| D3
    P3 -->|"reading pages and exports"| READER
    READER -->|"authoring requests via PWA"| P4
    D3 -->|"baseline and saved translations"| P4
    P4 -->|"authoring writes"| D3
    P4 -->|"variant and lexicon responses"| READER
    READER -->|"install and reading requests"| P5
    D11 -->|"static app files"| P5
    P5 -->|"cached shell and corpus responses"| D9
    D9 -->|"offline reading content"| READER
    P5 -->|"live corpus and authoring calls"| P3
    P5 -->|"live authoring calls"| P4
    CLIENT -->|"MCP calls with bearer token"| P6
    D5 -->|"token and client verification records"| P6
    P6 -->|"scope-checked queries"| D4
    D4 -->|"query rows"| P6
    P6 -->|"catalog searches"| D6
    P6 -->|"nearest-neighbour embedding queries"| D7
    D7 -->|"ranked artifact references"| P6
    P6 -->|"queue messages and acks"| D8
    D8 -->|"inbox messages"| P6
    P6 -->|"file reads and writes within allowlisted roots"| D11
    P6 -->|"tool results"| CLIENT
    P6 -->|"audit events and dump files"| D10
    KIT -->|"mint, approve, revoke decisions"| P7
    P7 -->|"token and grant records"| D5
    P7 -->|"health probes and restart control"| P6
    P6 -->|"probe results and drift signals"| P7
```

### Process notes

- **1.0 Build corpus database** — `bible-project/assemble_bible.py` builds the v1 SQLite corpus from canonical/worker outputs; `migrate_v2.py` produces the normalized `bible_v2.db`; the many `build_*.py` / `apply_*.py` / `repair_*.py` scripts extend it (LXX, GNT traditions, variants, alignment, lexicon). The `.db` files themselves are gitignored — the repo carries the builders, the schema (`schema_v2.sql`, 47 tables), and reports, not the built database (OBSERVED: `.gitignore`, script headers).
- **2.0 Sync corpus to PostgreSQL** — `export_sync.py` and companions write PG COPY-format CSVs from `bible_v2.db` for loading into the PG `bible` database; `bible-project/database/` carries a split pg_dump of the PG `bible` database (4 parts, ~85 MB gzipped, dumped 2026-09-30) as the repo-side backup (OBSERVED).
- **3.0 Serve translation-builder website** — Flask `bible-project/website/app_v2.py` (34 routes), running under Supervisor on Lampy behind Apache at `/bible`. Since 2026-10-09 it reads PostgreSQL, not SQLite: corpus from PG `bible`, accounts/translations from PG `bible_app` (OBSERVED: `app_v2.py` header). `app.py` is the v1 predecessor, kept in tree.
- **4.0 Serve BibleApp core API** — Express 5 server (`BibleApp/artifacts/api-server`), deployed on Lampy at `/opt/bible-app-api`, Supervisor program `bible-app-api`, Apache `/api/` proxy to port 8799, sandbox-token authorization (OBSERVED: deployment log, 2026-11-05). Contract (`lib/api-spec/openapi.yaml`): health check plus the Hebrew vowel-variant lexicon endpoints. Its Drizzle schema package (`lib/db`) is still an empty stub — the API works against the existing PG databases through its routes, not through a repo-defined schema (OBSERVED).
- **5.0 Serve offline PWA client** — static `index.html` + `sw.js`; service worker caches the shell (`byot-v20`) and public corpus responses (`byot-api-v3`), bypassing cache for auth and authoring calls. `config.js` points the corpus/auth base at the Flask website (`/bible`) and the authoring base at the core API (`/api`) (OBSERVED).
- **6.0 Operate MCP gateway** — `gateway.py` (FastMCP, Streamable HTTP, 127.0.0.1:8765, public via Tailscale Funnel at `https://lampy.taila7a335.ts.net/mcp`), version **2.0.0**, **31 tools**: 21 read-only (fs_list/read/search, git_status/log/branches/diff, pg_databases/schema/query, svc_probe, log_tail, pg_dump_status, catalog_find/show/neighbors, inbox status/read/diagnostics + legacy pair) and 10 write/admin (pg_write, pg_dump, pg_dump_delete, pg_restore_verify, svc_control, fs_write, fs_edit, exec_run, inbox_ack, inbox_send) (OBSERVED: tool registrations in `gateway.py`). PostgreSQL access runs as role `mcp_ro` (read) or `mcp_rw` (write, host-side toggle) over an explicit 32-database allowlist. `exec_run` reaches root only through a setuid launcher + root helper (`root_helper_launcher.c`, `root_helper.py`). The artifact catalog is split: metadata in SQLite `catalog.db`, embeddings in PG `artifact_catalog` (pgvector, nomic-embed-text via local Ollama) (OBSERVED).
- **7.0 Administer and monitor gateway** — owner-side `gw_admin.py` mints/lists/revokes static tokens and approves OAuth requests at a privilege tier chosen at approval: **full** (read + write + host admin), **data** (read + data writes/dumps, no host admin), **read** (read-only) (OBSERVED: `gw_admin.py`, `oauth_as.py` scopes `read/write/data/offline_access`). `lampy_watchdog.py` probes the gateway with real MCP calls and can restart it under Supervisor — production restart authority is disabled by default in the shipped config (OBSERVED: watchdog header).

## ER diagram — platform level

Subtree detail is deliberately not re-derived here: the Bible corpus's full schema (47 tables in `bible-project/schema_v2.sql`, plus later Greek/variant extensions) is documented in `bible-project/docs/architecture.md`; this ERD models the platform-level entities and the stores the gateway adds.

```mermaid
erDiagram
    BOOK ||--o{ VERSE : contains
    VERSE ||--o{ WORD : contains
    WORD }o--o{ STRONGS : "tagged with"
    STRONGS ||--o{ LEXICON_ENTRY : heads
    VERSE ||--o{ WORD_ALIGNMENT : aligns
    WORD ||--o{ WORD_VARIANT : "has variants"
    APP_USER ||--o{ TRANSLATION : owns
    TRANSLATION ||--o{ OTHER_OPTION : offers
    APP_USER ||--o{ CUSTOM_TRANSLATION : authors
    TOKEN }o--|| PRIVILEGE_TIER : "granted at"
    OAUTH_CLIENT ||--o{ AUTH_CODE : requests
    OAUTH_CLIENT ||--o{ REFRESH_TOKEN : holds
    ARTIFACT ||--o{ ARTIFACT_VERSION : "has revisions"
    ARTIFACT ||--o{ COVERAGE : covers
    ARTIFACT ||--o{ ARTIFACT_EMBEDDING : "embedded as"
    QUEUE_MESSAGE ||--o| QUEUE_ACK : "acknowledged by"

    BOOK {
        int book_id PK
        string name_en
        string name_he
    }
    VERSE {
        int verse_id PK
        int book_id FK
        int chapter
        int verse
    }
    WORD {
        int word_id PK
        int verse_id FK
        string word_pointed
        string morph
    }
    STRONGS {
        string strongs PK
        string lemma
    }
    LEXICON_ENTRY {
        string strongs PK_FK
        string gloss
    }
    WORD_ALIGNMENT {
        int word_id FK
        int verse_id FK
        string target_ref
    }
    WORD_VARIANT {
        int word_id FK
        int variant_seq
        string variant_kind
        string witness
    }
    APP_USER {
        int user_id PK
        string username
        string password_hash
    }
    TRANSLATION {
        int translation_id PK
        int user_id FK
        string name
    }
    OTHER_OPTION {
        int option_id PK
        int translation_id FK
        string rendering
    }
    CUSTOM_TRANSLATION {
        int translation_id PK
        int user_id FK
    }
    PRIVILEGE_TIER {
        string tier PK
        string scopes
    }
    TOKEN {
        string id PK
        string label
        string sha256
        string scopes
        int created
        int expires
        bool revoked
    }
    OAUTH_CLIENT {
        string client_id PK
        string client_name
        string redirect_uris
    }
    AUTH_CODE {
        string code PK
        string client_id FK
        string redirect_uri
        string pkce_challenge
        int expires
    }
    REFRESH_TOKEN {
        string id PK
        string client_id FK
        string scope
        bool rotated
    }
    ARTIFACT {
        int artifact_pk PK
        string public_id
        string source_system
        string source_key
        string kind
        string title
    }
    ARTIFACT_VERSION {
        int artifact_fk FK
        int revision PK
        string sha256
        string hash_basis
        bool manifest_absent
    }
    COVERAGE {
        int artifact_fk FK
        string subject_type
        string subject_key
    }
    ARTIFACT_EMBEDDING {
        string artifact_id FK
        int chunk_seq
        string embedding_vector_768
    }
    QUEUE_MESSAGE {
        string message_id PK
        string type
        string task_ref
    }
    QUEUE_ACK {
        string message_id FK
        string state
    }
```

ERD notes:

- **Corpus core** (`books → verses → words`, Strong's, lexicon, alignment, variants) is the v2 normalized model from `schema_v2.sql`; the same table families repeat per textual tradition (LXX, GNT, GNTB, GNTS) and are enumerated in the subtree doc, not redrawn here. In SQLite (`bible_v2.db`) this is the build form; in PG `bible` it is the live serving form (OBSERVED).
- **Website application data** (`app_user`/`user_accounts`, `translation`, `other_option`, `custom_translations`, `lemma_default`) comes from `website/schema.sql` + `schema_custom.sql` and lives in PG `bible_app` (OBSERVED table names; column detail beyond the keys shown is UNVERIFIED — the PG-side schema was not dumped for this review).
- **Gateway stores** are file/JSON stores under `/home/mcpgw/secrets/` (tokens, OAuth clients/codes/refresh tokens — SHA-256-hashed secrets, 0600 files, never committed) plus the audit JSONL and dumps directory (OBSERVED: `gateway.py`, `oauth_as.py`, `gw_admin.py`). Token attributes are OBSERVED from `gw_admin.py`; OAuth client/code/refresh record fields beyond the keys shown are UNVERIFIED (stores are deployment-side and were not read).
- **Artifact catalog**: `artifacts` / `artifact_versions` / `coverage` live in SQLite `catalog.db` (read by `catalog_find`/`catalog_show`); `artifact_embedding_store` (artifact_id, chunk_seq, pgvector embedding) lives in PG `artifact_catalog` and backs `catalog_neighbors` (OBSERVED from the SQL in `gateway.py`).
- **Queue messages** are files in the gpt-queue inbox/outbox with ack files; message types are `note | question | decision | handoff | blocker | urgent` and ack states are forward-only `read → acted` (OBSERVED: `gateway.py` constants). Full message JSON fields are UNVERIFIED here.

## Grounding notes

- OBSERVED (root `README.md`): the four-subtree layout and each subtree's stated role; `Bible/` marked historical, confirmed by the banner in `Bible/README.md` itself.
- OBSERVED (`bible-project/mcp-gateway/gateway.py`): gateway version 2.0.0; 31 tools extracted from the `@mcp.tool` registrations (21 read-only, 10 write); 32-database `PG_DATABASES` allowlist; `mcp_ro`/`mcp_rw` roles; setuid root-helper path for `exec_run`; catalog split between SQLite `catalog.db` and PG `artifact_catalog`; inbox tool family over the gpt-queue directories.
- OBSERVED (`gw_admin.py`, `oauth_as.py`): approval-time privilege tiers full / data / read mapped onto scopes `read`, `write`, `data`, `offline_access`; tokens stored SHA-256-hashed with label/scopes/created/expires/revoked.
- OBSERVED (`website/app_v2.py` header and code): Flask, 34 routes, PG-backed since 2026-10-09 (`bible` + `bible_app`), mount-prefix aware under Apache `/bible`.
- OBSERVED (`BibleApp/docs/bibleapp-lampy-deployment-log.md`): API deployed 2026-11-05 to `/opt/bible-app-api` under Supervisor, Apache `/api/` → port 8799, sandbox-token auth (not production user auth).
- OBSERVED (`BibleApp/lib/api-spec/openapi.yaml`): the API contract is the health check plus three Hebrew vowel-variant lexicon endpoints — larger than the single-endpoint contract the standalone BibleApp doc recorded on 2026-11-07, smaller than a general Bible API.
- OBSERVED (`BibleApp-pwa/config.js`, `sw.js`): the PWA's corpus/auth base is the Flask website (`/bible` on the Lampy tailnet address), its authoring base is the core API (`/api`); caches `byot-v20` / `byot-api-v3`.
- INFERRED: the BibleApp core API reads/writes the same PG `bible_app` database as the website (the website names `bible_app` as its application DB and the deployment log shows the API returning baseline translations; the API's own DB wiring was not read line-by-line).
- CONTRADICTION FLAGGED: `bible-project/mcp-gateway/README.md` still describes the 2026-11-12 phase — "read-only MCP server", 11 tools, "access tokens always issued with scope read only". The code at HEAD is v2.0.0 with write/admin tools and three privilege tiers. The code governs; the gateway README is stale.
- UNVERIFIED: live deployment state on Lampy (Supervisor programs, Funnel status, watchdog production profile) — this review read the repository only. PG-side schemas for `bible` / `bible_app` beyond what the code and `database/README.md` state. BibleApp front-end internals beyond the presence of `src/data/corpus.ts` and the scaffold App shell.
