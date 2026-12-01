# Phase45 round330 retained candidates (not promoted to ABox)

Changelog latest: 2.1.333 (2026-11-30); no 2.1.334 observed. Docs index llms.txt 232 URLs diffed against existing source anchors; missing slugs are navigation/landing pages whose discrete concepts are carried by existing aggregate nodes.

## Promoted this round
- `entry_2_1_333_mod_session_messages_running_rows_since_compaction` (Capability): Mods API `$.session.messages()` reading the running session's rows since its last compaction, each with a handle. `instance_of` Capability; `integrates_with` `doc_mod_api_session_messages_by_id`.

## Retained as refinements (no parallel ABox leaf)
These are sub-methods, options or field details of an existing Mods namespace parent, or bug/perf/UI fixes; the public Mods reference does not close them as standalone leaves. Per governance they stay out of the instance layer.
- `$.clock.sleep` / `$.clock.now`, `$.fs.read` / `$.fs.readpath`, `$.session.redact`, `$.ui.place` / `$.ui.toast` detail, `$.store.get`, `$.state.set` persistence detail, `$.process` terminal/sandbox options, `$.http.fetch` body/timeout/redirect options.
- CLI `--allowedTools` / `--tools` multi-value launch packaging change (existing allowlist nodes carry the concept).
- Code Mode available under OpenTelemetry tracing; per tool-call spans (existing `cap_code_mode` / OTel nodes carry the condition).
- Desktop Code tab Grep/Glob skipping `~/Library/Containers` and `~/Library/Group Containers` (platform search exclusion boundary; revisit if a dedicated reference section closes it).
- `prompt.attachment` hook resume reusing a prior rewrite/leave-out unless a new mod hooks it or `$.ui.invalidate` fires.
- All VSCode screen-reader, perf, freeze, crash and bug-fix bullets; CSS theme tokens; example placeholders; secret/constant identifiers excluded by B08 redline.

## Redline
No internal handle/session-state implementation, unpublished model codenames, community reverse-engineering, key constants or bypass steps recorded.
