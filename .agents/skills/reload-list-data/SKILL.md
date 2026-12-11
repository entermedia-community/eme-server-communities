---
name: reload-list-data
description: Use after editing or adding any XML/CSV file under plugins/catalog/html/data/lists/<table>/ (aiskill, automationstep, endpoint, agenttype, etc.) so the change reaches a running server, and whenever the user asks to "reset data" or "reset the data" for a table or related tables (e.g. "reset the data for automationscenario and related tables"). Explains restoredata (add/update only) vs deleteall + restoredata (needed when a row was removed or a full reset is asked for), which tables support it, and how to validate with a table search (the live index is the source of truth — XML files are never written back to). Also the "Reset all chat channels and related tables" subfunction: deleteall + reset fields for the channel, chatterbox and agentcontext tables, then clear the server cache — and nothing else.
---

# Skill: reload-list-data

List tables are seeded from files in `plugins/catalog/html/data/lists/<searchtype>/*.xml` (or CSV).
A running server does **not** re-read them on its own. After editing/checking in a list file, load it
into the server by calling the datamanager URLs below. Do this **every time a list file changes**.

Auth and cookie handling are the same as in `update-app-css` (`X-Tokentype`/`X-Token` headers on the first call, then the
cookie jar). `<type>` = the folder name under `lists/` (e.g. `aiskill`).

## Trigger phrase: "reset the data for <table> and related tables"

When the user says **"reset the data"** (or "reset data", "reset <table> and related tables"), they mean a
**full reset**: wipe the table and re-seed it from the list files, then clear the cache and validate with a
table search. Do `deleteall` + `restoredata` (section 2 below), then clear caches, then validate — see
**Validation** below. Related tables for `automationscenario` are `automationstep`, `automationposition`,
`automationlabel` (reset all four unless told otherwise). Warn the user that `deleteall` also removes rows
that exist only in the database before wiping a table that may hold user data.

## 1. Added or changed rows: restoredata

```
GET http://localhost:8080/site/find/views/settings/lists/datamanager/list/restoredata.html?searchtype=<type>
```

Adds/updates rows from the list files. It **never removes** anything.

## 2. Removed rows (or renamed ids): deleteall, then restoredata

```
GET http://localhost:8080/site/find/views/settings/lists/datamanager/list/deleteall.html?&searchtype=<type>&origURL=
GET http://localhost:8080/site/find/views/settings/lists/datamanager/list/restoredata.html?searchtype=<type>
```

`deleteall` empties the whole table, so any row that exists only in the database (created in the admin
UI, not in the files) is lost. Say so to the user before doing it on a table that may hold user data.
Always follow it with `restoredata`.

## 3. Replacing a row (id changed or row swapped): delete just the old row, then restoredata

`restoredata` matches rows by `id`, so if an id was renamed in the XML (e.g. one skill row replaced
by several new ones), the old row is **not** touched: it is not updated and not removed. A full
`deleteall` would work but also wipes DB-only rows (see above). The middle path — delete only the
specific stale row through the mediadb API, then restoredata:

```bash
TT='X-Tokentype: signature'; A="X-Token: $(bin/refreshtoken.sh --signature)"
curl -s -H "$TT" -H "$A" -X DELETE http://localhost:8080/site/mediadb/services/lists/data/<type>/<oldid>
curl -s -b jar.txt -o /dev/null "$B/restoredata.html?searchtype=<type>"
```

Verified 2026-10-16 on `aiskill`: deleted the stale `searchingChatSkill` row, ran restoredata, and
the table held exactly the 4 replacement rows with no leftover. (Note: to *find* the stale row first,
use `id exact <oldid>` in a search — wildcard matches on `id` are unreliable, see the `mediadb-api`
skill.)

## Which tables support it

`restoredata` re-seeds any table that has a list folder under `plugins/catalog/html/data/lists/<type>/`
(plus the site-level `webapp/site/catalog/data/lists/<type>/`), regardless of searcher type. Verified
2026-12-11: `folderSearcher` (`automationscenario`), `elasticFastFolderSearcher` (`automationstep`) and even
`dataSearcher` tables (`automationposition`, `automationlabel`) all re-seed from their folders. What matters
is whether a lists folder exists — tables without one (`channel`, `chatterbox`, `agentcontext`: runtime data
tables) have nothing for `restoredata` to seed; see the chat-channels subfunction below for those. Check:

```bash
ls plugins/catalog/html/data/lists/<type>/ 2>/dev/null
grep -n "beanname" plugins/catalog/html/data/fields/<type>.xml
```

## Recipe (curl)

```bash
TT='X-Tokentype: signature'; A="X-Token: $(bin/refreshtoken.sh --signature)"   # run from the repo root
B=http://localhost:8080/site/find/views/settings/lists/datamanager/list
curl -s -c jar.txt -o /dev/null -H "$TT" -H "$A" http://localhost:8080/site/find/   # login once

# row count for any list table
count(){ curl -s -b jar.txt -X POST -H "Content-Type: application/json" \
  -d '{"page":"1","hitsperpage":"1","query":{"terms":[{"field":"id","operator":"matches","value":"*"}]}}' \
  http://localhost:8080/site/mediadb/services/lists/search/$1 | grep -o '"totalhits" : [0-9]*'; }

count aiskill
curl -s -b jar.txt -o /dev/null "$B/restoredata.html?searchtype=aiskill"          # add/update
# full reset (a row was removed, or the user asked to "reset the data"):
curl -s -b jar.txt -o /dev/null "$B/deleteall.html?&searchtype=aiskill&origURL="
curl -s -b jar.txt -o /dev/null "$B/restoredata.html?searchtype=aiskill"
curl -s -b jar.txt -o /dev/null http://localhost:8080/site/find/views/settings/status/tools/clearcaches.html
count aiskill
```

Each call returns HTTP 200 (an HTML page); judge success by the table search (see **Validation**), not the body.

Verified 2026-09-25 on `aiskill` (17 files): count 167 -> restoredata (no delete) 167 (idempotent) ->
deleteall 0 -> restoredata 167.

## Validation: search the table, never count the XML files

The **live index is the source of truth**. These searchers run with `saveToXml=false`: rows created or edited
in the admin UI (e.g. the automation editor) are saved to the Elasticsearch index only and are **never written
back to the XML files**. So the XML files are just the seed, they can be stale, and counting `<data>` elements
in them proves nothing. Always validate by searching the table:

```bash
# row count
count(){ curl -s -b jar.txt -X POST -H "Content-Type: application/json" \
  -d '{"page":"1","hitsperpage":"1","query":{"terms":[{"field":"id","operator":"matches","value":"*"}]}}' \
  http://localhost:8080/site/mediadb/services/lists/search/$1 | grep -o '"totalhits" : [0-9]*'; }

# all rows (raise hitsperpage above totalhits), then inspect ids/fields in the results[]
search(){ curl -s -b jar.txt -X POST -H "Content-Type: application/json" \
  -d "{\"page\":\"1\",\"hitsperpage\":\"500\",\"query\":{\"terms\":[{\"field\":\"id\",\"operator\":\"matches\",\"value\":\"*\"}]}}" \
  http://localhost:8080/site/mediadb/services/lists/search/$1; }

# one specific row (exact match; wildcard on id is unreliable)
curl -s -b jar.txt -X POST -H "Content-Type: application/json" \
  -d '{"page":"1","hitsperpage":"5","query":{"terms":[{"field":"id","operator":"exact","value":"<id>"}]}}' \
  http://localhost:8080/site/mediadb/services/lists/search/<type>
```

Checks after a reset (verified 2026-12-11 on `automationscenario` + `automationstep` + `automationposition` +
`automationlabel`):

- `count` per table returns the expected number of rows (compare before vs after to know what the wipe removed).
- `search` the table and inspect `results[]` for the rows/fields you care about — that is the authoritative
  content, not the files.
- Cross-table consistency where the schema defines one, e.g. for the automation diagram:
  `automationposition` rows = `automationlabel` + `automationscenario` rows, every label/scenario id has a
  position row, and no stale position rows remain (see the `automation-diagram-layout` skill).
- HTTP 200 from deleteall/restoredata/clearcaches is not proof; the search is.

## Subfunction: "Reset all chat channels and related tables"

Trigger phrase: *"Reset all chat channels and related tables"* (or close wording). It wipes the three
chat tables and re-applies their field definitions, then clears the server cache. **Do exactly these
steps and nothing else** — no restart, no reindex, no other tables, no extra testing unless the user
asks for it.

The tables are `channel`, `chatterbox`, `agentcontext` — plain `dataSearcher` (BaseElasticSearcher)
tables, not list tables:

- `deleteall.html?searchtype=X` works on them (`BaseElasticSearcher.deleteAll(User)` removes every row).
- `restore.html?searchtype=X` is the "Reset Fields" action (the same button in the datamanager UI):
  `DataEditModule.restoreDefaults` → `resetMappings()` — clears the table's custom field settings and
  re-applies the Elasticsearch mapping from the current field-definition XML.
- **Do not use `restoredata.html` here** — these tables have no `lists/` folder, so there is nothing for
  `restoredata` to seed and it would silently do nothing.

```bash
TT='X-Tokentype: signature'; A="X-Token: $(bin/refreshtoken.sh --signature)"   # run from the repo root
B=http://localhost:8080/site/find/views/settings/lists/datamanager/list

for t in channel chatterbox agentcontext; do
  curl -s -H "$TT" -H "$A" -o /dev/null "$B/deleteall.html?&searchtype=$t&origURL="   # delete all records
  curl -s -H "$TT" -H "$A" -o /dev/null "$B/restore.html?searchtype=$t&oemaxlevel=1"  # reset fields
done

# finally clear the server cache
curl -s -H "$TT" -H "$A" http://localhost:8080/site/find/views/settings/status/tools/clearcaches.html
```

Order matters per table: deleteall first, then restore. The cache clear goes last. Confirm each
table is empty with the `count` helper above (expect 0) — that check is part of the reset; after it,
stop.

## Notes

- No server restart is needed for list data. (A field-definition change in `data/fields` is different:
  clear the page cache/restart and reindex per `plugins/catalog/AGENTS.md`.)
- Editing the list file and **not** calling restoredata is the usual reason "my change isn't showing".
