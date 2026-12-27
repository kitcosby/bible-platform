# Bible Platform — Architecture

_Living document — maintained by the weekly diagram-maintenance run (context diagram, level-1 DFD, and ER diagram for this repository). Last full review: 2026-12-08, at HEAD `ab095eed` (PR #35 merge). Revised 2026-12-12, at HEAD `ae0413b5` (PR #48 merge): gateway v2.1.0 James mail tools and the CR-009 GNTS lemma→Strong's bridge with its gloss fallback chain (passes 1–8). Revised 2026-12-18 (diagram audit rebuild, ERD → DFD → context): gateway v2.1.0 at **35 tools**, the GNTS gloss bridge **CLOSED 2026-12-14** (5,461/5,461 lemmas, 137,554/137,554 tokens), the two-database boundary, the Lampy deploy topology with `deploy_gate.py`, the Meqabyan gloss layer, and Verse Rhythm live on production. Revised 2026-12-21 (diagram update, ERD → DFD → context): the PG `bible` embedding infrastructure — four bge-m3 verse stores (pgai vectorizers 4–7; nomic stores archived as `*_nomic768`), `meta_verse_embeddings` (32,710 canonical verses) and `interlinear_embeddings` (population in progress) — the Verse Rhythm steering re-base and the kindred trail (merged to main at `fea07c1`, flags off, not yet deployed), `verse_feed_items` canonical-ref columns, the Meqabyan interlinear reader LIVE on production, and the gloss layer at 8,818 forms / 21,806 tokens. Revised 2026-12-26 (diagram maintenance, ERD → DFD → context; reviewed 81 commits at HEAD `d6ba0d0e`): the **word constellation** feature (merged 2026-12-22, `WORD_CONSTELLATION_ENABLED` flag; stem-normalized grouping by `words.unpointed`, anchor from `interlinear_embeddings`, on `/word/<wid>` and `/gword/<key>` — no similarity numbers shown), the **Ethiopic reader expansion** (`/ethiopic` for Enoch 91 / Jubilees 92 from 2026-12-23, plus 4 Baruch 101), the new **`/apocrypha` reader section** for the SQLite-only books (67–79, 85, 86, 97, 98 — the PG corpus stops at 66), **Queue 2 admissions** bringing the corpus to **89 books / 41,368 verses** (v2026.12.22.4, 2026-12-23), the **`POST /rhythm/suggest`** on-demand scripture draw (draw_kind `suggested`, `next_due` untouched), the `/api/search` query-embedding fix to bge-m3 (2026-12-22, matching the rebuilt 1024-dim stores), and the research-records releases through **v.Xmas.0** (2026-12-24: Charles MEDIUMs ruling + apply, residue round 2, 4 Baruch embeddings)._

## System overview

`bible-platform` is the consolidation monorepo for all of Kit's Bible work (root `README.md`, OBSERVED). It holds four subtrees, each carrying its full history from its original repository:

| Subtree | Role | Status |
| --- | --- | --- |
| `bible-project/` | Hebrew Bible database, word alignment, lexicon, and the translation-builder website; also hosts the MCP gateway (`bible-project/mcp-gateway/`) | Live — the main work |
| `BibleApp/` | TypeScript "Build Your Translation" study-app monorepo (pnpm workspaces: Express API, React front end, shared libs) | Live — API deployed on Lampy; front end still scaffold-stage |
| `BibleApp-pwa/` | Installable offline progressive web app (single-page client + service worker) | Live — hosted on Vercel, pointed at the Lampy services |
| `Bible/` | Earlier partial database copy | Historical — its own README banner says current work continues in `bible-project` (OBSERVED) |

This document models the platform at platform level: how the subtrees, the Lampy deployment, and the MCP gateway fit together. Subtree-internal detail lives in each subtree's own architecture doc, all present in this tree: `bible-project/docs/architecture.md`, `BibleApp/docs/architecture.md`, `BibleApp-pwa/docs/architecture.md`, `Bible/docs/architecture.md`. Where this platform picture and a subtree doc differ, the difference is called out in the grounding notes.

The runtime home is the **Lampy** node (the laptop's WSL distro): PostgreSQL holds the live corpus and application data, Supervisor runs the website, the BibleApp API, and the gateway, and Apache fronts the HTTP services. The gateway is the platform's agent-facing surface: an MCP server with its own OAuth 2.1 authorization server, through which approved external AI lanes (GPT, Gemini, Grok, Gwen/Dee) and Muse read — and, at the higher privilege tiers (Full / Data / Read-only), write and administer — the Lampy estate. Muse also acts as **operator** (builds/verifies corpus passes, prepares ruling batches, ships records), distinct from its gateway-client role, and scheduled lanes (the daily Bible workflow; the Meqabyan pace job every 30 min) perform bounded, pre-authorized work.

## Context diagram

```mermaid
flowchart LR
    KIT["Kit Cosby — owner / operator"]
    READER["Bible reader / translator"]
    CLAUDE_OP["Muse — operator: builds/verifies corpus passes, prepares ruling batches, ships records"]
    AILANES["External AI lanes — GPT, Gemini, Grok, Gwen/Dee (gateway privilege tiers Full / Data / Read-only)"]
    CLAUDE["Muse — MCP gateway client"]
    SCHED["Scheduled lanes — daily Bible workflow; Meqabyan pace job every 30 min"]
    SRC["Public-domain source corpora — OSHB, KJV, YLT, LXX, SBLGNT and witness texts; Beta maṣāḥǝft TEI (Meqabyan)"]
    GH["GitHub — kitcosby/bible-platform"]
    VERCEL["Vercel — PWA hosting"]
    JAMES["Apache James mail server — Lampy, tailnet-only"]

    subgraph PLATFORM["Bible Platform — monorepo + Lampy deployment"]
        BP["Bible corpus pipeline and translation-builder website — bible-project/"]
        SQLITE[("SQLite bible_v2.db — build / curation store (gitignored, never committed)")]
        MEQ["Meqabyan gloss layer — SQLite-only, books 93–95 not in PG; book 93 held whole; interlinear reader LIVE on prod 2026-12-21"]
        GW["MCP gateway + OAuth authorization server — bible-project/mcp-gateway/ (v2.1.0, 35 tools)"]
        API["BibleApp core API — BibleApp/artifacts/api-server"]
        PWA["Offline PWA client — BibleApp-pwa/"]
        HIST["Historical database copy — Bible/"]
        subgraph LAMPY["Lampy host — Apache + Supervisor"]
            APP["app_v2.py instances — prod :5057 / staging :5058 / debug :5059"]
            PG[("PostgreSQL — LIVE serving store, AHEAD of SQLite; incl. the bge-m3 embedding stores (meta_verse_embeddings, interlinear_embeddings)")]
            DG["deploy_gate.py — production deploy path for app_v2.py / gateway.py"]
        end
    end

    KIT -->|"build and curation decisions, corpus rulings"| BP
    KIT -->|"token minting and OAuth approval decisions — gw_admin.py"| GW
    KIT -->|"production go / no-go"| DG
    CLAUDE_OP -->|"builds/verifies corpus passes, prepares ruling batches"| BP
    CLAUDE_OP -->|"prepares Meqabyan ruling batches, applies ruled changes"| MEQ
    CLAUDE_OP -->|"production changes via the deploy gate"| DG
    SCHED -->|"daily Bible workflow — bounded pre-authorized work"| BP
    SCHED -->|"Meqabyan pace job every 30 min — back-of-list gloss batches"| MEQ
    SRC -->|"source texts and morphology data"| BP
    BP -->|"curation and corpus passes"| SQLITE
    SQLITE -->|"insert-only per-subsystem ships (SBLGNT verified row-identical in PG; LXX-REALIGN +585 rows, 24,273 → 24,858)"| PG
    MEQ -->|"gloss layer over the build corpus — 8,818 forms / 21,806 tokens glossed at 2026-12-21"| SQLITE
    PG -->|"live corpus and application reads, incl. embedding stores"| APP
    APP -->|"reading pages, word options, exports, the Meqabyan interlinear reader and Verse Rhythm (LIVE on prod, auth-gated)"| READER
    APP -->|"Ethiopic interlinear reader — /ethiopic (books 91, 92, 101) and /apocrypha reader section (SQLite-only books 67-79, 85, 86, 97, 98)"| READER
    APP -->|"word constellation — words that mean alike, stem-grouped, no similarity numbers (flag-gated)"| READER
    READER -->|"on-demand scripture suggestion — POST /rhythm/suggest"| APP
    BP -->|"served by the Lampy app_v2.py instances"| APP
    DG -->|"gated deploy — verify, deploy, verify"| APP
    READER -->|"verse, word and rendering requests"| BP
    READER -->|"reading and authoring requests"| PWA
    VERCEL -->|"serves the PWA app shell"| READER
    PWA -->|"corpus, auth and search API calls — /bible"| BP
    PWA -->|"authoring API calls — /api"| API
    AILANES -->|"MCP tool calls with OAuth bearer token, at their privilege tier"| GW
    GW -->|"tool results — files, query rows, catalog records"| AILANES
    CLAUDE -->|"MCP tool calls and queue messages"| GW
    GW -->|"tool results and inbox messages"| CLAUDE
    BP -->|"records — scripts, TSVs, dossiers, ledger entries — via branch → PR → merge commit; the database file is NEVER committed"| GH
    GH -->|"clones and deploy sources — December pushes via the Lampy clone; local clone under execution-risk hold"| BP
    PWA -->|"static deployment"| VERCEL
    GW -->|"mailbox reads — IMAP, caller-fenced identity"| JAMES
    JAMES -->|"mailbox messages"| GW
    GW -->|"mail sends as the caller's own identity — SMTP submission"| JAMES
```

## Level-1 DFD

```mermaid
flowchart LR
    KIT["Kit Cosby — owner / operator"]
    READER["Bible reader / translator"]
    CLIENT["External MCP clients — GPT, Gemini, Grok, Gwen/Dee, Muse (privilege tiers Full / Data / Read-only)"]
    CLAUDE_OP["Muse — operator"]
    SCHED["Scheduled lanes — daily Bible workflow; Meqabyan pace job every 30 min"]
    SRC["Public-domain source corpora"]

    P1["1.0 Build corpus database"]
    P2["2.0 Sync corpus to PostgreSQL"]
    P3["3.0 Serve translation-builder website"]
    P4["4.0 Serve BibleApp core API"]
    P5["5.0 Serve offline PWA client"]
    P6["6.0 Operate MCP gateway"]
    P7["7.0 Administer and monitor gateway"]
    P8["8.0 Gloss Meqabyan corpus — SQLite-only"]
    P9["9.0 Deploy website via deploy gate"]
    P10["10.0 Build verse and word embeddings — pgai vectorizers, meta and interlinear build"]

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
    D12[("D12 GNTS bridge and gloss stores — CLOSED 2026-12-14, gnts_lemma_strongs, gloss fallbacks, name meanings")]
    D13[("D13 Meqabyan gloss layer — SQLite-only, books 93–95 not in PG")]
    D14[("D14 PG bible — embedding stores: four bge-m3 verse stores, meta_verse_embeddings, interlinear_embeddings")]
    JAMES["Apache James mail server — Lampy, tailnet-only"]

    SRC -->|"source texts"| P1
    KIT -->|"curation and repair inputs"| P1
    P1 -->|"assembled and migrated corpus"| D1
    P1 -->|"build scripts and schema changes"| D11
    P1 -->|"GNTS bridge assignments and gloss fallback tables"| D12
    D1 -->|"sync CSV extracts"| P2
    P2 -->|"corpus loads and updates"| D2
    P2 -->|"split pg_dump parts — database/"| D11
    READER -->|"reading and translation requests"| P3
    D2 -->|"corpus verses, words and renderings"| P3
    D12 -->|"bridge assignments and fallback glosses for SBL words"| P3
    D3 -->|"accounts and saved translations"| P3
    P3 -->|"saved word choices and translations"| D3
    P3 -->|"reading pages and exports"| READER
    P3 -->|"Ethiopic reader pages — /ethiopic (91, 92, 101) and /apocrypha section (SQLite-only books)"| READER
    D1 -->|"SQLite-only books 67-79, 85, 86, 97, 98 (kjv_words primary line)"| P3
    D14 -->|"interlinear embedding units for the word constellation anchor"| P3
    P3 -->|"word constellation — stem-grouped neighbours, ranked, no similarity numbers"| READER
    READER -->|"suggested-scripture request — POST /rhythm/suggest"| P3
    P3 -->|"suggested verse with draw_kind suggested and frozen because-ref"| READER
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
    P6 -->|"mailbox reads — IMAP, caller-fenced identity"| JAMES
    JAMES -->|"mailbox messages"| P6
    P6 -->|"mail sends as the caller's own identity — SMTP submission"| JAMES
    P6 -->|"audit events and dump files"| D10
    CLAUDE_OP -->|"builds/verifies corpus passes, prepares ruling batches"| P1
    CLAUDE_OP -->|"prepares Meqabyan ruling batches, applies ruled changes"| P8
    SCHED -->|"bounded pre-authorized corpus work"| P1
    SCHED -->|"pace job — back-of-list gloss batches every 30 min"| P8
    KIT -->|"Meqabyan gloss rulings"| P8
    SRC -->|"Ge'ez Meqabyan texts (Beta maṣāḥǝft TEI)"| P8
    P8 -->|"glossed forms — 8,818 forms / 21,806 tokens at 2026-12-21"| D13
    D13 -->|"SQLite-only layer over the build corpus"| D1
    D2 -->|"verse texts (hebrew_verses, greek_verses, bible_ylt_verses, geez_verses) and word_alignment"| P10
    D12 -->|"Greek gloss units for interlinear embedding"| P10
    D13 -->|"Ge'ez glossed units for interlinear embedding"| P10
    P10 -->|"bge-m3 verse stores, meta vectors (32,710 verses), interlinear units — population in progress"| D14
    D14 -->|"meta vectors — Verse Rhythm steering (VERSE_RHYTHM_META_ENABLED) and kindred neighbours (KINDRED_TRAIL_ENABLED)"| P3
    D13 -->|"composed English line for Meqabyan feed items and reader word cards — gloss, else transliteration"| P3
    READER -->|"Verse Rhythm feed — like / dislike feedback (LIVE on prod)"| P3
    P3 -->|"Verse Rhythm settings and feedback"| D3
    CLAUDE_OP -->|"production app_v2.py changes via deploy_gate.py"| P9
    KIT -->|"production go / no-go"| P9
    P9 -->|"gated deploy — verify, deploy, verify, evidence log"| D11
    P9 -->|"restart and health check — prod :5057 / staging :5058 / debug :5059"| P3
    KIT -->|"mint, approve, revoke decisions"| P7
    P7 -->|"token and grant records"| D5
    P7 -->|"health probes and restart control"| P6
    P6 -->|"probe results and drift signals"| P7
```

### Process notes

- **1.0 Build corpus database** — `bible-project/assemble_bible.py` builds the v1 SQLite corpus from canonical/worker outputs; `migrate_v2.py` produces the normalized `bible_v2.db`; the many `build_*.py` / `apply_*.py` / `repair_*.py` scripts extend it (LXX, GNT traditions, variants, alignment, lexicon). The `.db` files themselves are gitignored — the repo carries the builders, the schema (`schema_v2.sql`, 47 tables), and reports, not the built database (OBSERVED: `.gitignore`, script headers). The CR-009 builders (2026-12-09…11) derive the GNTS lemma→Strong's bridge and its gloss fallback tables into store D12: `build_gnts_strongs_bridge.py` (routes B/C/D/E across passes 1–8), `build_strongs_gloss_fallback.py` (Dodson), `build_strongs_gloss_fallback_tbesg.py` (TBESG), `build_strongs_name_meaning.py`, and `build_gnts_strongs_ruling_dodson.py` (owner-ruled assignments) (OBSERVED: builder headers).
- **2.0 Sync corpus to PostgreSQL** — `export_sync.py` and companions write PG COPY-format CSVs from `bible_v2.db` for loading into the PG `bible` database; `bible-project/database/` carries a split pg_dump of the PG `bible` database (4 parts, ~85 MB gzipped, dumped 2026-09-30) as the repo-side backup (OBSERVED).
- **3.0 Serve translation-builder website** — Flask `bible-project/website/app_v2.py` (44 routes at merged main `fea07c1`; the 34-route figure of the 2026-12-18 review is superseded), **one file, three instances on the Lampy host under Supervisor behind Apache**: **prod :5057** (Apache `/bible`), **staging :5058**, **debug :5059** (debug shares the prod file; instance differences are environment-only). Since 2026-10-09 it reads PostgreSQL, not SQLite: corpus from PG `bible`, accounts/translations from PG `bible_app` (OBSERVED: `app_v2.py` header; RECORD: SAD-BIBLE-001 §3.2). **Verse Rhythm is LIVE on production (2026-12-18)**: prod/staging `/rhythm` are auth-gated (302→login); debug returns 404 by design. **The Meqabyan interlinear reader is LIVE on production (2026-12-21, v2026.12.21)**: `/meqabyan`, `/meqabyan/<book>/<chapter>` and `/meqabyan/word/<form>` render the Ge'ez text word-over-gloss from the SQLite gloss layer (D13, reached through the app's read-only SQLite handle) — unresolved words show as unresolved there. **Merged to main 2026-12-21 (`fea07c1`) but NOT yet deployed, flags default off**: the Verse Rhythm meta re-base (`VERSE_RHYTHM_META_ENABLED` — steering reads D14's `meta_verse_embeddings`; Meqabyan feed items render their Ge'ez text from PG `geez_verses` with an English line composed word-by-word from D13, glossed tokens by their gloss and unresolved tokens by transliteration) and the kindred trail (`KINDRED_TRAIL_ENABLED` — `GET /kindred/<book>/<chapter>/<verse>` plus a verse-page section, a ranked neighbour list with no similarity numbers, read from the same meta store). `app.py` is the v1 predecessor, kept in tree. **Added 2026-12-22/23 (OBSERVED, commits at HEAD):** the **word constellation** (`a0cdec5b`, stem-normalized `15dfe3b8` — Hebrew keyed by `words.unpointed`, anchor = mean of the anchor form's own `interlinear_embeddings` units, nearest units grouped by (lang, surface, gloss), top 10, no similarity numbers; behind `WORD_CONSTELLATION_ENABLED=1`, on `/word/<wid>` and `/gword/<key>`); the **Ethiopic reader** (`2d9856ff` — `/ethiopic` chapter view + word-card links for Enoch 91 / Jubilees 92; `787fe3c8` — 4 Baruch 101 joins `/ethiopic`, Ge'ez only, and the new **`/apocrypha` section** serves the SQLite-only books 67–79, 85, 86, 97, 98 with `kjv_words` English as the primary line, the PG corpus stopping at 66); **`POST /rhythm/suggest`** (`94f7a170` — on-demand draw from the Verse Rhythm like profile, draw_kind `suggested`, frozen because-ref, `next_due` untouched; no likes = blind draw); the **`/api/search` bge-m3 fix** (`199d27a6` — query embedding switched from nomic-embed-text 768-dim to bge-m3 1024-dim, matching the rebuilt stores, fail-closed); and the **4 Ezra source-tag fix** (`3b730b9c` — `_apo_eng_src` returns Box (1917) for book 79 chs. 3–14, KJVA for the frame). **Corpus state:** Queue 2 admissions (`677958ad`, 2026-12-23) brought the corpus to **89 books / 41,368 verses** (v2026.12.22.4); research-records releases continued through **v.Xmas.0** (2026-12-24). Route count is not restated here — the in-tree counts have moved repeatedly this week and the platform doc does not enumerate routes (detail-level; see the run log).
- **4.0 Serve BibleApp core API** — Express 5 server (`BibleApp/artifacts/api-server`), deployed on Lampy at `/opt/bible-app-api`, Supervisor program `bible-app-api`, Apache `/api/` proxy to port 8799, sandbox-token authorization (OBSERVED: deployment log, 2026-11-05). Contract (`lib/api-spec/openapi.yaml`): health check plus the Hebrew vowel-variant lexicon endpoints. Its Drizzle schema package (`lib/db`) is still an empty stub — the API works against the existing PG databases through its routes, not through a repo-defined schema (OBSERVED).
- **5.0 Serve offline PWA client** — static `index.html` + `sw.js`; service worker caches the shell (`byot-v20`) and public corpus responses (`byot-api-v3`), bypassing cache for auth and authoring calls. `config.js` points the corpus/auth base at the Flask website (`/bible`) and the authoring base at the core API (`/api`) (OBSERVED).
- **6.0 Operate MCP gateway** — `gateway.py` (FastMCP, Streamable HTTP, 127.0.0.1:8765, public via Tailscale Funnel at `https://lampy.taila7a335.ts.net/mcp`), version **2.1.0**, **35 tools**: 24 read-only (fs_list/read/search, git_status/log/branches/diff, pg_databases/schema/query, svc_probe, log_tail, pg_dump_status, catalog_find/show/neighbors, inbox status/read/diagnostics/send-status + legacy pair, mail_list, mail_get) and 11 write/admin (pg_write, pg_dump, pg_dump_delete, pg_restore_verify, svc_control, fs_write, fs_edit, exec_run, inbox_ack, inbox_send, mail_send) (OBSERVED: tool registrations in `gateway.py`). The mail tools (added 2026-12-09, PR #39) reach the Apache James mail server on the Lampy tailnet address (IMAPS port 1993, SMTP submission port 2587): each caller is fenced to its own mailbox by a server-side identity resolved from its token (never a tool argument), the `kit` and `Muse` identities are hard-refused, passwords are read at call time from `secrets/mail_passwords.json`, and `mail_send` delivers only within the `lampy.taila7a335.ts.net` domain (OBSERVED: mail section of `gateway.py`). PostgreSQL access runs as role `mcp_ro` (read) or `mcp_rw` (write, host-side toggle) over an explicit 32-database allowlist. `exec_run` reaches root only through a setuid launcher + root helper (`root_helper_launcher.c`, `root_helper.py`). The artifact catalog is split: metadata in SQLite `catalog.db`, embeddings in PG `artifact_catalog` (pgvector, nomic-embed-text via local Ollama) (OBSERVED).
- **8.0 Gloss Meqabyan corpus** — the Ge'ez Meqabyan gloss layer (store D13) is **SQLite-only**: books 93–95 are not in PG, a deliberate divergence. Muse (operator) prepares ruling batches of five for Kit's front lane; the scheduled pace job works the back of the residue list every 30 min. State at 2026-12-18: **4,884 forms / 13,796 tokens glossed**, 4,392 forms / 8,498 tokens residue, nothing guessed; **book 93 held whole** (RECORD: SAD-BIBLE-001 §4.6, §8.2). **State at 2026-12-21: 8,818 forms / 21,806 tokens glossed, 458 forms / 488 tokens residue** (OBSERVED: live `bible_v2.db` counts); the residue is a witness problem, not a method problem, and rests on named witnesses.
- **9.0 Deploy website via deploy gate** — production changes to `app_v2.py` (and `gateway.py`) go through **`deploy_gate.py`** (rad-pipeline `tools/`, Kit-ordered 2026-12-18): verify → deploy → verify with a hash-chained evidence log; the gate writes in place and restores service-account ownership (RECORD: SAD-BIBLE-001 §4.4, §8.4).
- **10.0 Build verse and word embeddings** — the PG `bible` embedding pipeline (all new 2026-12-21, store D14). **pgai vectorizers 4–7** embed the four verse source tables into their bge-m3 stores (vector(1024), one shared space) under the `pgai-worker-bible` program; the earlier nomic-embed-text stores are archived as `*_nomic768` (the Ge'ez nomic store saturated at 46 distinct vectors and was dropped, not archived — see the ERD notes). The **meta build** (one-off Python build on Lampy, 2026-12-21) combined the four stores into `meta_verse_embeddings` (32,710 canonical verses; L2-normalized mean of the available language vectors; Ge'ez verses join by canonical ref only). The **interlinear build** embeds one unit per aligned word — Hebrew from PG `word_alignment` with its YLT rendering, Greek from the D12 gloss bridge, Ge'ez from D13 — as the composed text "surface — gloss" via bge-m3 on the local Ollama; **population was still in progress at the 2026-12-21 check** (32,456 of 328,968 staged units embedded; the Hebrew tranche had not started) (OBSERVED: live PG, 2026-12-21; RECORD: `META_EMBEDDING_2026-12-21.md`).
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
    GNTS_WORD }o--o| GNTS_LEMMA_STRONGS : "lemma assigned via bridge"
    VERSE ||--o{ LXX_CROSSWALK : "paired via crosswalk"
    MEQABYAN_WORD }o--|| MEQABYAN_GLOSS : "form glossed by"
    APP_USER ||--o{ VERSE_FEED_ITEM : "receives Verse Rhythm feed"
    VERSE ||--o{ VERSE_EMBEDDING_STORE : "embedded per language (bge-m3)"
    VERSE_EMBEDDING_STORE }o--o{ META_VERSE_EMBEDDING : "combined into meta vector"
    VERSE ||--o{ META_VERSE_EMBEDDING : "meta vector keyed by canonical ref"
    VERSE ||--o{ INTERLINEAR_EMBEDDING : "aligned word units embedded"
    VERSE_FEED_ITEM }o--o| META_VERSE_EMBEDDING : "steered by / explained via"
    GNTS_LEMMA_STRONGS }o--|| STRONGS : "assigns"
    STRONGS ||--o| STRONGS_GLOSS_FALLBACK : "Dodson fallback gloss"
    STRONGS ||--o| STRONGS_GLOSS_FALLBACK_TBESG : "TBESG fallback gloss"
    STRONGS ||--o| STRONGS_NAME_MEANING : "literal name meaning"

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
    GNTS_WORD {
        int gnts_verse_id FK
        int position
        string surface
        string lemma_source
        string morph
    }
    GNTS_LEMMA_STRONGS {
        string lemma PK
        string strongs FK
        string route
        string status
        int votes_b
        int votes_c
        int votes_d
    }
    STRONGS_GLOSS_FALLBACK {
        string strongs PK_FK
        string gloss_brief
        string gloss_long
        string source
    }
    STRONGS_GLOSS_FALLBACK_TBESG {
        string strongs PK_FK
        string gloss
        string gloss_verbatim
        int corrected
        string source
    }
    STRONGS_NAME_MEANING {
        string strongs PK_FK
        string meaning
        string source
    }
    LXX_CROSSWALK {
        int mt_verse_id FK
        int lxx_verse_id FK
        string relation
        string basis
    }
    MEQABYAN_WORD {
        int verse_id FK
        int position PK
        string form
    }
    MEQABYAN_GLOSS {
        string form PK
        int tokens
        string gloss
        string route
        string evidence
    }
    VERSE_FEED_ITEM {
        int feed_id PK
        int user_id FK
        int verse_id FK
        int book_id
        int chapter
        int verse
        string draw_kind
        int because_book_id
        int because_chapter
        int because_verse
        string theme_text
        int feedback
    }
    VERSE_EMBEDDING_STORE {
        string store_table PK
        int verse_id FK
        int chunk_seq
        string chunk
        string embedding_vector_1024
    }
    META_VERSE_EMBEDDING {
        int book_id PK
        int chapter PK
        int verse PK
        string book_name
        int n_languages
        bool has_hebrew
        bool has_greek
        bool has_ylt
        bool has_geez
        int hebrew_verse_id
        int greek_verse_id
        int ylt_verse_id
        int geez_verse_id
        string embedding_vector_1024
    }
    INTERLINEAR_EMBEDDING {
        string lang PK
        int book_id PK
        int chapter PK
        int verse PK
        int position PK
        string surface
        string gloss
        string unit_text
        string embedding_vector_1024
    }
```

ERD notes:

- **Corpus core** (`books → verses → words`, Strong's, lexicon, alignment, variants) is the v2 normalized model from `schema_v2.sql`; the same table families repeat per textual tradition (LXX, GNT, GNTB, GNTS) and are enumerated in the subtree doc, not redrawn here. In SQLite (`bible_v2.db`) this is the build form; in PG `bible` it is the live serving form (OBSERVED).
- **Website application data** (`app_user`/`user_accounts`, `translation`, `other_option`, `custom_translations`, `lemma_default`) comes from `website/schema.sql` + `schema_custom.sql` and lives in PG `bible_app` (OBSERVED table names; column detail beyond the keys shown is UNVERIFIED — the PG-side schema was not dumped for this review).
- **Gateway stores** are file/JSON stores under `/home/mcpgw/secrets/` (tokens, OAuth clients/codes/refresh tokens — SHA-256-hashed secrets, 0600 files, never committed) plus the audit JSONL and dumps directory (OBSERVED: `gateway.py`, `oauth_as.py`, `gw_admin.py`). Token attributes are OBSERVED from `gw_admin.py`; OAuth client/code/refresh record fields beyond the keys shown are UNVERIFIED (stores are deployment-side and were not read).
- **Artifact catalog**: `artifacts` / `artifact_versions` / `coverage` live in SQLite `catalog.db` (read by `catalog_find`/`catalog_show`); `artifact_embedding_store` (artifact_id, chunk_seq, pgvector embedding) lives in PG `artifact_catalog` and backs `catalog_neighbors` (OBSERVED from the SQL in `gateway.py`).
- **Queue messages** are files in the gpt-queue inbox/outbox with ack files; message types are `note | question | decision | handoff | blocker | urgent` and ack states are forward-only `read → acted` (OBSERVED: `gateway.py` constants). Full message JSON fields are UNVERIFIED here.
- **GNTS bridge and gloss stores (CR-009, added 2026-12-09…11)**: SBLGNT words (`gnts_words`) carry a lemma (`lemma_source`, added by the QA-0010 fix — the true MorphGNT lemma) but no Strong's number. `gnts_lemma_strongs` assigns one Strong's per lemma by three voting routes — B (same-verse TR surface match), C (transliteration match against LXX lemmas), D (KJV alignment, adjudication only, with joint-tag splitting and the article G3588 excluded) — plus Route E lexicon-headword matching and owner-ruled assignments (`ruling_dodson`); disputed lemmas keep `strongs` NULL rather than a guess. Gloss resolution in the website is a fallback chain: the LXX-derived gloss always wins, then the Dodson fallback (`strongs_gloss_fallback`, all 5,408 Dodson entries), then the TBESG fallback (`strongs_gloss_fallback_tbesg`, **82 rows**); `strongs_name_meaning` appends a lexicon-stated literal meaning in parentheses for proper-name lemmas. **The bridge CLOSED 2026-12-14: the chain displays a gloss for 5,461 of 5,461 lemmas (137,554 of 137,554 tokens); the review CSV is empty** (OBSERVED: builder headers `build_gnts_strongs_bridge.py`, `build_strongs_gloss_fallback.py`, `build_strongs_gloss_fallback_tbesg.py`, `build_strongs_name_meaning.py`, `build_gnts_strongs_ruling_dodson.py`; `_gnts_bridge_gloss` in `website/app_v2.py`; pass counts from the PR #40–#48 commit records). The stores live in the same SQLite build corpus and PG `bible` serving form as the rest of the corpus (OBSERVED: builders take a `bible_v2.db` path and a `--pg` mode). **PG is the serving schema and is AHEAD of SQLite**; the SBLGNT bridge ship was verified 2026-12-18 as already present and row-identical in PG, and the LXX-REALIGN ship inserted **585 rows insert-only** into PG `lxx_crosswalk` (24,273 → 24,858) (RECORD: SAD-BIBLE-001 §4.2, §7.2).
- **Meqabyan gloss layer (SQLite-only)**: `meqabyan_words` (22,294 Ge'ez tokens, books 93–95) keyed by (verse_id, position) and `meqabyan_gloss` (9,276 forms) live **only in SQLite `bible_v2.db` — books 93–95 are NOT in PG**, a deliberate divergence. At SAD time (2026-12-18) **4,884 forms / 13,796 tokens are glossed** (4,392 forms / 8,498 tokens residue, nothing guessed); **book 93 is held whole** pending a complete English source (RECORD: SAD-BIBLE-001 §3.3, §4.6). **Superseded 2026-12-21: 8,818 forms / 21,806 tokens glossed, 458 forms / 488 tokens residue** (OBSERVED: live `bible_v2.db` counts, 2026-12-21); book 93 remains held whole. The layer's structure is unchanged — the day's passes changed gloss text and counts, not the schema.
- **Verse Rhythm (application data, PG `bible_app`)**: per-user settings and like/dislike feedback (`verse_rhythm_settings`, feedback rows) steer the verse feed; the feature is **LIVE on production since 2026-12-18** (prod/staging auth-gated 302→login, debug 404 by design) (RECORD: SAD-BIBLE-001 §4.7, §7.1). **Re-based 2026-12-21 (merged to main at `fea07c1`, NOT yet deployed; flags default off)**: with `VERSE_RHYTHM_META_ENABLED=1` the steering reads `meta_verse_embeddings` by canonical ref instead of the old per-language stores, and `verse_feed_items` (drawn above as VERSE_FEED_ITEM, previously VERSE_RHYTHM_FEEDBACK) carries canonical-ref identity — `book_id`/`chapter`/`verse`, `draw_kind`, the `because_*` ref of the nearest liked verse frozen at draw time, and `theme_text` — with `verse_id` nullable (Meqabyan draws have no PG `verses` id). `website/migrations/migrate_rhythm_meta.py` backfills the ref columns from `verses` via `verse_id`, cross-checked against the meta store's per-language verse-id bridges (OBSERVED: `app_v2.py` `_rhythm_ensure_tables` / `_RHYTHM_META_COLUMNS` and the migration script at the merged branch tip).
- **Verse and word embeddings (PG `bible`, added 2026-12-21)**: four per-language verse stores — `hebrew_verses_embedding_store` (23,213 rows), `greek_verses_embedding_store` (29,084), `ylt_verses_embedding_store` (31,102), `geez_verses_embedding_store` (1,404) — drawn above as the single VERSE_EMBEDDING_STORE entity; each row is (`verse_id`, `chunk_seq`, `chunk`, `embedding` vector(1024), model **bge-m3**), written by **pgai vectorizers 4–7** (`bible_geez_verses`, `bible_ylt_verses`, `bible_hebrew_verses`, `bible_greek_verses`) from the verse source tables (`hebrew_verses`, `greek_verses`, `bible_ylt_verses`, `geez_verses`) and kept current by the `pgai-worker-bible` program. The superseded nomic-embed-text stores are preserved alongside as `*_nomic768` (Hebrew/Greek/YLT; the saturated Ge'ez nomic store was dropped, not preserved) (OBSERVED: live PG `\d` and `ai.vectorizer`, 2026-12-21; RECORD: `GEEZ_EMBEDDING_BUILD_2026-12-21.md`, `OTHER_LANGUAGES_EMBEDDING_2026-12-21.md`).
- **Meta and interlinear embeddings (PG `bible`, built 2026-12-21)**: `meta_verse_embeddings` holds one row per canonical verse — **32,710 rows, complete and verified** (20,960 verses with 3 languages, 10,173 with 2, 1,577 with 1) — keyed by (book_id, chapter, verse) with per-language presence flags and the four source verse-id bridges; `embedding` is the L2-normalized mean of the available per-language verse vectors, so one nearest-neighbour query crosses languages. It is keyed by canonical ref rather than the PG `verses` id precisely so the 1,404 Ge'ez verses (books 93–95, whose verse ids live in the SQLite space) join it — they are the single-language rows. `interlinear_embeddings` holds one row per aligned word unit — (lang, book, chapter, verse, position) with `surface`, `gloss`, the composed `unit_text` ("surface — gloss") and its bge-m3 vector — sourced from PG `word_alignment` (Hebrew, 170,615 units), the SQLite Greek gloss bridge (136,610 units) and the SQLite Meqabyan gloss layer (21,743 units; the 51 unsettled Latin-dump fork forms excluded). **Population in progress at 2026-12-21**: all 328,968 units are staged in `interlinear_unit_stage`; 32,456 rows were embedded at the check (Ge'ez 968, Greek 31,488, Hebrew not yet started — the Hebrew tranche is the remaining work) (OBSERVED: live PG counts, 2026-12-21; RECORD: `META_EMBEDDING_2026-12-21.md`).

## Grounding notes

- OBSERVED (root `README.md`): the four-subtree layout and each subtree's stated role; `Bible/` marked historical, confirmed by the banner in `Bible/README.md` itself.
- OBSERVED (`bible-project/mcp-gateway/gateway.py`): gateway version 2.0.0 at that review; 31 tools extracted from the `@mcp.tool` registrations (21 read-only, 10 write) — **superseded: v2.1.0, 35 tools as of 2026-12-18 (see the HEAD note below)**; 32-database `PG_DATABASES` allowlist; `mcp_ro`/`mcp_rw` roles; setuid root-helper path for `exec_run`; catalog split between SQLite `catalog.db` and PG `artifact_catalog`; inbox tool family over the gpt-queue directories.
- OBSERVED (`gw_admin.py`, `oauth_as.py`): approval-time privilege tiers full / data / read mapped onto scopes `read`, `write`, `data`, `offline_access`; tokens stored SHA-256-hashed with label/scopes/created/expires/revoked.
- OBSERVED (`website/app_v2.py` header and code): Flask, 34 routes, PG-backed since 2026-10-09 (`bible` + `bible_app`), mount-prefix aware under Apache `/bible`.
- OBSERVED (`BibleApp/docs/bibleapp-lampy-deployment-log.md`): API deployed 2026-11-05 to `/opt/bible-app-api` under Supervisor, Apache `/api/` → port 8799, sandbox-token auth (not production user auth).
- OBSERVED (`BibleApp/lib/api-spec/openapi.yaml`): the API contract is the health check plus three Hebrew vowel-variant lexicon endpoints — larger than the single-endpoint contract the standalone BibleApp doc recorded on 2026-11-07, smaller than a general Bible API.
- OBSERVED (`BibleApp-pwa/config.js`, `sw.js`): the PWA's corpus/auth base is the Flask website (`/bible` on the Lampy tailnet address), its authoring base is the core API (`/api`); caches `byot-v20` / `byot-api-v3`.
- INFERRED: the BibleApp core API reads/writes the same PG `bible_app` database as the website (the website names `bible_app` as its application DB and the deployment log shows the API returning baseline translations; the API's own DB wiring was not read line-by-line).
- CONTRADICTION FLAGGED: `bible-project/mcp-gateway/README.md` still describes the 2026-11-12 phase — "read-only MCP server", 11 tools, "access tokens always issued with scope read only". The code at HEAD is v2.0.0 with write/admin tools and three privilege tiers. The code governs; the gateway README is stale.
- OBSERVED (`bible-project/mcp-gateway/gateway.py` at HEAD `ae0413b5`): gateway version 2.1.0; the v2.1.0 header comment and the mail section record the James mail tools (34 tools at that revision) — server-side identity fencing from the authenticated token, `kit`/`Muse` hard-refused, credentials only in `secrets/mail_passwords.json` / `secrets/mail_identities.json`, IMAPS 1993 and SMTP submission 2587 on `lampy.taila7a335.ts.net`, sends restricted to that domain; `mail_list`/`mail_get` carry read-only annotations, `mail_send` a write annotation and a data-write scope check. **Current count (2026-12-18, MEMORY D2): 35 tools, v2.1.0** — the 35th is the inbox send-status tool; the 31- and 34-tool figures above are earlier revisions, not competing current counts.
- OBSERVED (CR-009 builder headers and `website/app_v2.py` `_gnts_bridge_gloss` at HEAD): the bridge routes and adjudication rules, the Dodson and TBESG fallback tables with their schemas, the name-meaning table, and the app's gloss fallback order (LXX → Dodson → TBESG, name meaning appended for proper names). Displayable-lemma counts at that revision (5,338 of 5,461) were from the PR #48 commit record. **Superseded by closure 2026-12-14: 5,461/5,461 lemmas, 137,554/137,554 tokens displayable, review CSV empty; TBESG fallback 82 rows (SAD-BIBLE-001 §4.5, §6.4, verified-live).**
- RECORD (SAD-BIBLE-001 §3.2, §4.4, 2026-12-18): Lampy deploy topology — Apache + Supervisor on the Lampy host, `app_v2.py` prod :5057 / staging :5058 / debug :5059 (one file, environment-only differences), production changes via `deploy_gate.py`; Verse Rhythm live on prod (302→login; debug 404 by design); PG ships resolved 2026-12-18 (SBLGNT row-identical in PG; LXX-REALIGN +585 insert-only rows into `lxx_crosswalk`, 24,273 → 24,858); Meqabyan gloss layer SQLite-only (books 93–95 not in PG; 4,884 forms / 13,796 tokens glossed; book 93 held whole).
- UNVERIFIED: live deployment state on Lampy (Supervisor programs, Funnel status, watchdog production profile) — this review read the repository only. PG-side schemas for `bible` / `bible_app` beyond what the code and `database/README.md` state. BibleApp front-end internals beyond the presence of `src/data/corpus.ts` and the scaffold App shell.
- OBSERVED (Lampy PG `bible`, read live 2026-12-21 — this item supersedes the PG-schema UNVERIFIED above for the embedding stores only): the four `*_verses_embedding_store` tables (columns `embedding_uuid`, `verse_id`, `chunk_seq`, `chunk`, `embedding` vector(1024)) with row counts 23,213 / 29,084 / 31,102 / 1,404 (Hebrew / Greek / YLT / Ge'ez); the three `*_nomic768` archive tables; `ai.vectorizer` ids 4–7 (`bible_geez_verses`, `bible_ylt_verses`, `bible_hebrew_verses`, `bible_greek_verses`); `meta_verse_embeddings` (PK book_id/chapter/verse; presence flags; four verse-id bridges; 32,710 rows); `interlinear_embeddings` (PK lang/book_id/chapter/verse/position; `surface`, `gloss`, `unit_text`, vector(1024)) at 32,456 rows (gz 968, gr 31,488) with `interlinear_unit_stage` holding all 328,968 units — population in progress, Hebrew tranche not yet embedded.
- OBSERVED (`website/app_v2.py` at the merged branch tip `4dd5330`, merge `fea07c1` on GitHub main): `VERSE_RHYTHM_META_ENABLED` / `RHYTHM_EMBEDDING_MODEL = 'bge-m3'` (steering reads `meta_verse_embeddings` by canonical ref); `KINDRED_TRAIL_ENABLED` and the `/kindred/<int:n>/<int:c>/<int:v>` route; `_RHYTHM_META_COLUMNS` on `verse_feed_items` (book_id, chapter, verse, draw_kind, because_book_id, because_chapter, because_verse, theme_text) with `verse_id` made nullable; `_meqabyan_composed_english` composing the Meqabyan feed line from `meqabyan_words` ⋈ `meqabyan_gloss` with `_geez_transliterate` for unresolved tokens; 44 `@app.route` registrations (43 on pre-merge main, including the three `/meqabyan` reader routes — the "34 routes" figure in the §3.0 process note's earlier form and in the grounding above is superseded). `website/migrations/migrate_rhythm_meta.py`: idempotent backfill + audit (8/8 seeded rows exact; 31,306 verse_ids cross-checked, 0 disagreements).
- OBSERVED (live `bible_v2.db`, 2026-12-21): Meqabyan gloss layer at 8,818 glossed forms / 21,806 glossed tokens of 9,276 forms / 22,294 tokens — supersedes the 4,884 / 13,796 figures dated 2026-12-18 wherever they appear above.
- RECORD (ship record, 2026-12-21): the Meqabyan interlinear reader was promoted to production (reconcile commit `30dfdc1`; prod DB replaced with the canonical corpus, backup kept; HTTP QA 13/13; repo file byte-identical to deployed) and released as **v2026.12.21**; the bge-m3 embedding rebuild followed as **v2026.12.21.1** (VERSION_NOTES.md). The Rhythm/Bibliomancy merge (`fea07c1`) has NOT been deployed — no production flags were changed.
