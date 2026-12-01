# phase20 round329 retained candidates

Source: official changelog https://code.claude.com/docs/en/changelog (latest 2.1.333, 2026-11-30; no 2.1.334), Mods reference/create/api docs.

## Baseline (disk, HEAD before this phase)
- Instances 5581, relations 11388, boundaries 9, derived 586.
- TBox unchanged: 32 classes, 14 relation signatures, 14 standard terms, 6 alignments, 11 validation rules.
- Validator errors 0 / duplicates 0 / warnings 698; Reasoner errors 0 / duplicates 0 / derived 586 / warnings 10836 (historical domain/range and source-annotation warnings, non-blocking).

## Dedupe result
Changelog 2.1.333 bullets and docs subpage identifiers were matched by instance ID, label, summary, source URL and triple against the 41 existing 333 entries and existing Mods namespace nodes. All concrete concepts are already mounted:
- Events: session.end, session.state, session.load, ui.key; CommandRow render site; Ask render site (tool_use_id); Placeholder render site.
- API methods: $.ui.render, $.http.stream, $.session.append (name/data, messages({ name })), $.session.messages({ id }) saved-session node; $.session.messages() transcript; $.model.stream; $.session.waitUntil; register dispose(); $.fs / $.store compare-and-set.
- Existing env/VSCode entries: CLAUDE_CODE_DISABLE_POWERSHELL_PARSER_OVERLAP, claudeCode.newLook, spend_limit_reached 429, claude_code.plugin_event OTel record, REVIEW.md /code-review support, team-onboarding sharing, held-message expiry, compact door append compatibility.

## Held: sub-methods/options of existing parent namespace (no parallel leaf)
Public Mods reference still documents these as methods/options of an existing parent node; the reference page does not close an independent standalone leaf, so per governance no ABox instance was created:
- $.clock.sleep, $.clock.now; $.fs.read; $.session.redact; $.ui.place; $.store.get.
- Option/field refinements under $.prompt.submit, $.state.set, $.process, $.http.fetch, $.tool.register/run, $.model.complete, $.session.usage(), $.session.append, origin next.fields, streaming generator convention.

## Bug fixes / UI prose (not ontology concepts)
Performance, memory, high-CPU, file-watcher, VSCode modal, remote-control, plugin skill-name and tool-description refresh fixes, spinner/verb built-in mod adoption, CLI list-value parsing change, macOS/Windows desktop fixes; CSS theme tokens and key constants excluded per B08 red line.

## Docs landing pages
agent-sdk/overview, platforms, quickstart, terminal-guide, claude-ship, desktop-* carry concepts in existing aggregate nodes; no standalone leaf.

## Artifacts
Build build_claude_code_ontology.py; formal generate_formal_ontology.py; wiki boundaries refresh_wiki_boundaries.py; query snapshot export_query_ontology.py; wiki mkdocs build -d ../wiki-site.
