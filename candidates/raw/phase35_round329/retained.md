# phase35 round329 retained candidates (not admitted to ABox)

## Admitted (ABox)
- doc_mod_event_prompt_edit (HookEvent, prompt.edit) — Mods reference limit table (50 ms hook budget)
- doc_mod_event_ui_pointer (HookEvent, ui.pointer) — Mods reference throttle table (2 clicks/sec, excess dropped)
- doc_mod_event_ui_resolve (HookEvent, ui.resolve) — Mods reference nesting-depth exemption set (28,000 levels)

## Rejected / retained as candidates
- GCE_METADATA_HOST: single changelog bullet, no dedicated env-vars documentation section; deferred to family-level GCP/Vertex review; not split into a standalone leaf.
- 2.1.333 sub-fields (next.origin.isByPerson, wait:false, lasts:"transcript", {base64}, redirect:"manual", schema/thinking, engine read-only state, ui.open wait, ui.offer, ifVersion CAS, session.state/info, FileChanged, daemon.log, aws/gcpAuthRefresh, --plugin-dir, failIfUnavailable, RESUME_INTERRUPTED_TURN): refinements of existing parent Mod/Setting/Hook/CliFlag nodes; no standalone closed evidence.
- ButtonProps / Shader: type-declaration lookup examples and limit-table UI element concepts; render-site/element detail already covered by existing Mods surface nodes; not admitted as parallel instances.
- 164 env-var names absent from attributes.variable field: blob check shows 0 uncovered; covered by family selector nodes or dedicated parent instances; no parallel leaves created.
- changelog latest remains 2.1.333 (2026-11-30); no 2.1.334.
