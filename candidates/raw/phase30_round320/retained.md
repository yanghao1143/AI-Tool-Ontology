# phase30 round320 retained candidates (not admitted to ABox)

Source: official changelog 2.1.333 (latest; no 2.1.334), Mods reference
`/docs/en/plugins/mods/reference`, docs overview index.

## Baseline (disk, HEAD 7f43ec4 before commit)
- Instances 5518, relations 11255, boundaries 9, derived 583.
- TBox unchanged: 32 classes, 14 relation signatures, 14 standard terms, 6 alignments, 11 validation rules.
- Validator errors 0 / duplicates 0 / warnings 698; Reasoner errors 0 / duplicates 0 / derived 583 / warnings 10723 (historical domain/range and source-annotation warnings, non-blocking).

## Held: submethod refinements of existing Mod namespace parent nodes
Public Mods reference documents these as methods/fields of an existing parent namespace or
render-surface node; no standalone leaf was closed, so no parallel instance was created:

- `$.clock.sleep`: subcall of existing `$.clock` timer namespace (`doc_mod_background_timer_jobs`).
- `$.fs.read`: read method of existing `$.fs` namespace (`doc_mod_api_fs_namespace`); write/CAS already admitted.
- `$.session.redact`: redact method of existing session namespace (`doc_mod_api_session_messages_usage`).
- `$.ui.place`: placement method of existing UI surface group (`doc_mod_ui_status_toast_log_notify_surfaces`).
- Other held subcalls from round319 retained note: `$.prompt.submit` consent/wait, `$.state.set` persistence,
  `$.process` terminal/sandbox options, `$.http.fetch` options, `$.tool.register` traits, `$.tool.run` answer fields,
  `$.model.complete` schema/thinking, `$.session.usage()` fields, `$.store.get`, `$.ui.toast` options.

## Changelog 2.1.333
- Latest version remains 2.1.333 (2026-11-30); no 2.1.334. Closed 333 Mod events/API methods, render sites and
  product capabilities were admitted in phases 00/15/45 rounds 315/316/318. Remaining bullets are UI prose,
  option/field refinements, CSS theme tokens, or secret/token constants excluded by red line.

## Red line
No internal source structure, unreleased codenames, secret constants, bypass steps, or community
reverse-engineering material admitted.

## Artifacts
Build `build_claude_code_ontology.py`; formal `generate_formal_ontology.py`; wiki boundaries
`refresh_wiki_boundaries.py`; query snapshot `export_query_ontology.py`; wiki `mkdocs build -d ../wiki-site`.
Commit 9a9051a refreshes reasoner/query snapshots only; no ABox or TBox semantic change.
