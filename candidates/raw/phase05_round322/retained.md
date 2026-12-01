# phase05 round322 — held candidates (not admitted to ABox)

Source: official changelog 2.1.333 (latest; no 2.1.334) + public docs index snapshot.

## Baseline (pre-write, disk latest)
- Instances 5553, relations 11325, boundaries 9; Reasoner derived 583.
- TBox unchanged: 32 classes, 14 relation signatures, 14 standard terms, 6 alignments, 11 validation rules.
- Validator errors 0 / duplicates 0 / warnings 698; Reasoner errors 0 / duplicates 0 / derived 583 / warnings 10783 (historical domain/range and source-annotation warnings, non-blocking).

## Changelog 2.1.333 dedupe result
- All Mod API namespace/event/render-site bullets already carried by existing , ,  nodes (prompt.submit consent/wait, state.set transcript, toast options, ui.open wait, tool traits, tool.run answer, generator convention, origin fields, model.stream/complete, session.usage promptCache, process/http options, fs mutations, button hotkey, plugin validate names, OTel  record, session.authorize saved sign-in refresh, ui.offer decline of issue-closed notice).
- Workflow stop-one-agent covered by ; REVIEW.md support by ; spend-limit 429 code by ; PowerShell parser overlap env by ; runner unpushed-change notice by ; Bedrock region-prefix error by ; Artifact 32 MiB upload by ; Code Mode OTel spans and fast-mode/remote-control/checkpointing/computer-use/security-guidance concepts covered by existing grouped nodes.
- Remaining bullets are method/option/field refinements under existing namespace nodes, UI wording, CSS theme tokens, performance improvements, or bug fixes; public Mods reference does not close them as standalone leaves. Held rather than split into parallel ABox leaves.

## Docs index coverage
- Every indexed official docs slug maps to an existing grouped concept node or direct-source instance; navigation/deployment/troubleshooting landing pages are not given parallel page-level leaves per established governance.

## Red line
CSS tokens, prose placeholders, secret/token constants, unreleased codenames and community reverse-engineering material excluded under B08.

## Artifacts
Build: build_claude_code_ontology.py; export: export_query_ontology.py; wiki: mkdocs build -d ../wiki-site.
No ABox/TBox change this round; validator and reasoner rerun on unchanged baseline.
