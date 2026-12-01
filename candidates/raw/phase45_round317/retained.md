# phase45 round317 retained candidates (not entered into formal ABox)

Baseline: 5551 instances, 11321 relations, 9 boundaries; TBox 32 classes / 14 relation signatures / 14 standard terms / 6 alignments / 11 rules.
Changelog latest: 2.1.333 (2026-11-30); no 2.1.334 observed this round.

## Why no formal increment
- 2.1.333 Mod API / event / render-site bullets were checked against existing instance IDs, labels, summaries, sources and triples; the already-mounted leaves cover the closed concepts (session.end/state/load, ui.key, $.session.load, $.ui.render, $.session.append, messages({id}), $.http.stream, fs/store CAS, dispose(), Ask render, $.model.stream, $.session.waitUntil, CommandRow, Placeholder, prompt.submit consent/wait:false, state.set transcript, toast options, ui.open wait, tool traits, engine state permissions/plugins, model.complete schema/thinking, session.usage promptCache, process options, http.fetch options, fs mutation methods, tool.run answer fields, noun streaming generator, origin agentId/tool_use_id, Used by row, origin pluginId/isOfficial, validate Runs list, Built-in tab, VSCode held-message buttons).
- Remaining items are sub-fields, option refinements, reporting/UI details or changelog behavior fixes that are not closed as independent leaves on the public Mods API reference; per governance they stay here rather than being split into parallel ABox nodes.

## Retained items
1. `$.session.authorize()` — saved claude.ai sign-in handle keeps working after refresh (2.1.333 improvement). Method not listed on public Mods API reference; behavior fix on an existing method; no independent leaf mounted.
2. `next.origin.isByPerson` — consent-origin field; belongs to existing prompt.submit consent / origin namespace nodes; sub-field, not a standalone concept.
3. `claude plugin validate --json` registered Mod names, with a mark on calls that may register other names — validate output reporting detail; existing validate audit nodes cover the audit boundary.
4. `$.ui.offer` decline of the closed-issue notice — UI offer detail; no standard TBox surface class closure.
5. Held-message expiry unanswered notice — notification UI on the existing cross-session inbound expiry boundary; mechanics already held by inbound controls / socket-expiry nodes.
6. REVIEW.md local-review follow of root REVIEW.md on the default branch — boundary already held by review_instructions_base_default_branch_boundary; no new node.
7. `--interactive` / `-i` — secondary subcommand confirmation option; per convention not modeled as a standalone CLI flag leaf.
8. VSCode 333 bullets (fallback-model note, diff-tab/permission-prompt note, MCP input notice, gateway session sign-in link, typing/rendering performance fixes) — UI and telemetry details; no independent standard class.
9. Page-level identifiers on GitLab CI, Remote Control, Chrome and install-troubleshooting pages (e.g. MCP server name tokens, workload-identity provider naming) — covered by existing GitLab integration, workload-identity federation, Chrome integration and reserved-MCP-name nodes; unmatched tokens are prose placeholders, paths, error strings or CSS theme tokens.

## Red-line exclusions
- No internal source structure, unpublished algorithm, key/secret constant, bypass step or unreleased model codename recorded.
- Community/reverse-engineering material, if any, would be tagged unverified-community-source; none promoted this round.
