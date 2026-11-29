#!/usr/bin/env python3
"""45-phase round 62: merge verified Mods reference event and middleware-field entries."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

REF = "https://code.claude.com/docs/en/plugins/mods/reference.md"
EVENTS = "https://code.claude.com/docs/en/plugins/mods/events.md"

instances = [
    {
        "id": "doc_mod_tool_judge_event",
        "class": "HookEvent",
        "label": "Mod tool.judge event: Auto Mode classifier decision hook before a call is judged",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; the judge hook observes or returns a decision but does not relax the session permission mode, workspace trust or tool approval policy.",
        "summary": "Official Mods reference: tool.judge fires when Auto Mode is about to ask its classifier about a tool call (requires Claude Code v2.1.326 or later). The hook returns next(e) to pass the event on unchanged or { decision } to supply a decision. The entry records the documented event trigger, version gate and return contract; it does not model classifier internals or model selection.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_tool_run_event",
        "class": "HookEvent",
        "label": "Mod tool.run event: hook after an allowed call passes approval and before it executes",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; tool.run still inherits the approved call's filesystem, command and network permissions and the sandbox policy.",
        "summary": "Official Mods reference: tool.run fires when an allowed call is about to run (requires Claude Code v2.1.326 or later). The hook returns next(e), { deny: reason }, or { result }. The entry records the documented pre-execution event and return shapes; it sits after tool.call and tool.check approval decisions and does not alter those decisions.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_tool_describe_event",
        "class": "HookEvent",
        "label": "Mod tool.describe event: tool-description hook, deferred tool-search loading and prompt-cache break flag",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; description edits do not grant tool access, and deferred loading keeps the tool behind tool search until explicitly loaded.",
        "summary": "Official Mods reference: tool.describe runs once for each tool when its description is first sent to Claude, and a second time for an MCP tool when Claude loads it through tool search, with e.description holding the loaded tool's text. The hook returns { description }, optionally with isDeferred true to place the tool behind tool search or false to load it upfront; breakPromptCache: true sends the changed description on the next turn. The entry records this documented description and deferred-loading boundary only.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_tool_offer_event",
        "class": "HookEvent",
        "label": "Mod tool.offer event: withhold a tool from the offered list; invalidate refresh boundary",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; withholding a tool from the offered list does not remove the tool's underlying permission rules or session access.",
        "summary": "Official Mods reference: tool.offer fires while Claude Code builds Claude's tool list and again when a tool is called (requires Claude Code v2.1.328 or later). The hook returns next(e) or { isOffered: false } to withhold the tool. Calling $.ui.invalidate('tool.offer') reruns the hook; returning { isOffered, breakPromptCache: true } refreshes the list and starts the prompt cache over (invalidate refresh requires Claude Code v2.1.331 or later). The entry records the documented offer-list hook and refresh boundary.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_next_signal_abort",
        "class": "Capability",
        "label": "Mod next.signal: AbortSignal that aborts when the hook event is abandoned",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod middleware field; the signal cancels abandoned-event work but does not expose process, network or credential access beyond the Mod API.",
        "summary": "Official Mods reference: inside a Mod hook, next.signal is an AbortSignal that aborts when the event is abandoned. Hooks observe it to cancel in-flight background work rather than waiting for a completed abandoned event. The entry records this documented abort-signal contract; signal implementation and event teardown internals are not modeled.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-middleware-field", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_next_origin_plugin_tier",
        "class": "Capability",
        "label": "Mod next.origin: { plugin, tier } event-source marker; engine/core marks Claude Code's own action",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod middleware field; origin identifies who fired an event so a hook can distinguish Claude Code's own requests from Mod-originated calls without relaxing any permission rule.",
        "summary": "Official Mods reference: next.origin carries { plugin, tier } of whoever fired the event. Claude Code itself is { plugin: 'engine', tier: 'core' }; a Mod's tier is its priority group in the order Mods run: prepend, user, append, or builtin. Hooks should check next.origin.plugin before refusing an event that also fires for Claude Code's own actions. The entry records this documented source-marker boundary only.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-middleware-field", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_next_to_tier_skip",
        "class": "Capability",
        "label": "Mod next.to(e, tier): skip to a later Mod tier; restricted to prependPlugins/appendPlugins Mods",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod middleware boundary; tier skipping changes hook ordering only and cannot bypass permission checks, tool approvals or the event's own deny/result contract.",
        "summary": "Official Mods reference: next.to(e, tier) skips to a later tier, which may be append, builtin, or core; next.to(e, 'append') skips the Mods a user installed. Only a Mod listed in prependPlugins or appendPlugins may call it. The entry records the documented tier-skip operation, allowed targets and caller restriction; it does not model the internal priority scheduler.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-middleware-field", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_tool_check_agent_id_field",
        "class": "PermissionBoundary",
        "label": "Mod tool.check e.agentId: subagent or in-process teammate call marker; absent on main conversation",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod permission-observation boundary; the field identifies the caller so approval rules can distinguish subagent/teammate calls; it does not change the inherited tool, filesystem or session permissions.",
        "summary": "Official Mods reference: on a tool.check hook, e.agentId is set when a subagent or an in-process teammate makes the call, and is absent when the main conversation does. The field requires Claude Code v2.1.290 or later. The entry records this documented caller-identification boundary; matching subagent permission rules remain separate existing permission entries.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-tool-check-field", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_tool_check_ceiling_field",
        "class": "PermissionBoundary",
        "label": "Mod tool.check e.ceiling: organization-set ask ceiling for a connector tool in reaching sessions",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod permission-observation boundary; e.ceiling reports the organization connector approval ceiling for the session; it does not grant connector access or override the configured permission mode.",
        "summary": "Official Mods reference: on a tool.check hook, e.ceiling is ask for a connector tool that the organization set to ask, in sessions where that setting reaches Claude Code. The field requires Claude Code v2.1.290 or later. The entry records this documented organization approval-ceiling boundary alongside the e.agentId caller marker; connector tool approval configuration itself remains an existing MCP permission entry.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-tool-check-field", "page": "plugins/mods/reference"},
    },
]

relations = [
    ("doc_mod_tool_judge_event", "integrates_with", "feat_mods", "tool.judge belongs to the documented Mods hook event surface mounted on the Mods capability entry."),
    ("doc_mod_tool_run_event", "integrates_with", "feat_mods", "tool.run belongs to the documented Mods hook event surface mounted on the Mods capability entry."),
    ("doc_mod_tool_describe_event", "integrates_with", "feat_mods", "tool.describe belongs to the documented Mods hook event surface mounted on the Mods capability entry."),
    ("doc_mod_tool_offer_event", "integrates_with", "feat_mods", "tool.offer belongs to the documented Mods hook event surface mounted on the Mods capability entry."),
    ("doc_mod_next_signal_abort", "integrates_with", "mod_event_middleware_observe_rewrite_answer", "next.signal is a middleware field carried on the existing Mod event handler chain anchor."),
    ("doc_mod_next_origin_plugin_tier", "integrates_with", "mod_event_middleware_observe_rewrite_answer", "next.origin is a middleware field carried on the existing Mod event handler chain anchor."),
    ("doc_mod_next_to_tier_skip", "integrates_with", "mod_event_middleware_observe_rewrite_answer", "next.to tier skip operates within the existing Mod event middleware chain anchor."),
    ("doc_mod_tool_check_agent_id_field", "integrates_with", "doc_mod_tool_check_readonly_flag", "e.agentId sits alongside the documented tool.check read-only field on the tool.check hook family anchor."),
    ("doc_mod_tool_check_ceiling_field", "integrates_with", "doc_mod_tool_check_readonly_flag", "e.ceiling sits alongside the documented tool.check read-only field on the tool.check hook family anchor."),
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_inst = {item["id"]: item for item in ontology.get("instances", [])}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]): r for r in ontology.get("relations", [])}

    added_inst = 0
    added_rel = 0
    for item in instances:
        if item["id"] not in existing_inst:
            existing_inst[item["id"]] = item
            added_inst += 1
    for source_id, relation, target_id, note in relations:
        key = (source_id, relation, target_id)
        if key not in existing_rel:
            source = existing_inst[source_id]
            target = existing_inst[target_id]
            existing_rel[key] = {
                "source_id": source_id,
                "source_label": source["label"],
                "relation": relation,
                "relation_label": relation.replace("_", " "),
                "target_id": target_id,
                "target_label": target["label"],
                "channel_or_note": note,
            }
            added_rel += 1

    ontology["instances"] = list(existing_inst.values())
    ontology["relations"] = list(existing_rel.values())
    ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={added_inst} added_relations={added_rel}")


if __name__ == "__main__":
    main()
