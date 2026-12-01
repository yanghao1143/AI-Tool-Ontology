# phase00 round316 — rejected / held candidates (not admitted to ABox)

Source: changelog 2.1.333 remainder + official docs re-check. Held per B08 / quality rules.

## Held: insufficient evidence or already carried by family node
- Mods API `$.prompt.submit` consent + `wait:false` — consent/behavior detail; existing prompt submit node scope not re-opened this round.
- `$.state.set` `lasts:"transcript"` — state persistence option detail; held pending reference page wording closure.
- `$.process` terminal/sandbox options — existing `doc_mod_api_process_namespace` covers run/spawn; option-level detail held.
- `$.http.fetch` timeoutMs / redirect manual / base64 — existing fetch namespace covers; option detail held.
- `$.fs.remove / rename / copy` and byte write — existing fs namespace covers; method-level detail held.
- `claude plugin validate` Runs list + `--json` registration name — existing `doc_cli_plugin_validate` covers CLI; output format detail held.
- `/plugin` Built-in tab — UI navigation grouping; no standalone TBox class; held.
- Workflow single-agent stop — existing workflow concurrency/limit nodes carry; behavior refinement held.
- Runner resume: subagent unpushed file-change notice — runner warning UX detail; held.
- Cross-session suspended message expired-unanswered notice — session UX detail; held.
- `CommandRow` Mod UI type — internal render type name; held pending public reference closure.
- CSS theme tokens, navigation titles, prose, placeholders, secret/token constants, unreleased codenames, community reverse-engineering: excluded by red line.
