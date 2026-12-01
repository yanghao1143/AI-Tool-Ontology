# Phase35 round325 retained candidates (not admitted to ABox)

Changelog latest: 2.1.333 (November 30, 2026); no 2.1.334. llms.txt returned 0 bytes this round, not used.

## Admitted this round
- Relation: mem_review_md integrates_with bp_code_review_subagent (2.1.333 block 0: local review follows root REVIEW.md on repository default branch; REVIEW.md guidance mounted to the /code-review review subagent). No new instance, no new class, no TBox change.

## Not admitted and reasons
1. Mod API method/option/field refinements under existing doc_mod_* / api_gateway_* / feat_otel_* anchors: method-level leaves do not form independent ontology concepts; mounted to existing anchors (session.end/unload reason, session.state, session.load veto, ui.key, CommandRow, session.append, messages(id), $.ui.render, $.store CAS ifVersion, $.model.stream, $.session.waitUntil, plugin_event OTel record, spend_limit_reached 429, assistant_response OTel event).
2. UI wording/accessibility bug fixes, performance/memory improvements, agent extraction fixes, CSS theme tokens: not independently modelable concepts.
3. Remaining quickstart/platforms/terminal-guide landing slugs: discrete concepts already carried by existing aggregate anchors.
4. Undisclosed source structure, internal constants, unreleased codenames excluded under B08 red line.

## Red-line note
Community reverse/leaked sources retained as topic + credibility only; no internal source layout, undisclosed algorithms, key constants, bypass steps, or unreleased model codenames entered the ABox.
