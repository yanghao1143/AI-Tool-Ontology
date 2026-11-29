#!/usr/bin/env python3
"""10-phase round 63: merge verified Mods reference and SDK cost-tracking ontology increment."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_MOD_REF = "https://code.claude.com/docs/en/plugins/mods/reference.md"
DOC_MOD_EVENTS = "https://code.claude.com/docs/en/plugins/mods/events.md"
DOC_COST = "https://code.claude.com/docs/en/agent-sdk/cost-tracking.md"

instances = [
    {
        "id": "doc_mod_settings_hook_classic_event",
        "class": "HookEvent",
        "label": "Mod settings hook event: classic.<Event> such as classic.Stop",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook event boundary; a settings hook observes or rewrites the documented event but does not relax session permission mode, workspace trust or tool approval policy.",
        "summary": "Official Mods reference: each settings hook event is named classic.<Event>, for example classic.Stop. The fields on event object e are documented on the Mods events page. The entry records the documented event naming and linkage; it does not model the internal settings subsystem or session state storage.",
        "sources": [DOC_MOD_REF, DOC_MOD_EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "event_family": "settings", "event_name": "classic.<Event>"},
    },
    {
        "id": "doc_mod_api_method_event",
        "class": "HookEvent",
        "label": "Mods API method event: namespace.method hook such as fs.read, model.complete, ui.open",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; intercepting a Mods API method does not grant access to mod-internal state, secrets or host files beyond the documented event contract.",
        "summary": "Official Mods reference: every Mods API method is also an event, named for its namespace and method, such as fs.read, model.complete or ui.open. A hook on one can return next(e), { deny: reason }, or { value }. Because some of these events also fire for Claude Code's own actions, a hook checks whether next.origin.plugin is engine before refusing one. The entry records the documented event naming, return contract and origin-check boundary.",
        "sources": [DOC_MOD_REF],
        "attributes": {"origin": "official-public-docs", "concept": "mod-api-method-event", "examples": ["fs.read", "model.complete", "ui.open"]},
    },
    {
        "id": "doc_mod_other_mods_plugin_register_event",
        "class": "HookEvent",
        "label": "Mod plugin.register event: intervene before another mod's hooks module loads",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod load-interception boundary; refusing or filtering another mod's hooks module does not bypass the host plugin permission, marketplace provenance or install policy.",
        "summary": "Official Mods reference: plugin.register fires when a hooks module is about to load, or, on v2.1.326 or later, a plugin without one. e.uses lists the module's events, Mods API calls, environment variables and state, as claude plugin validate prints them; each call is written without the $. prefix, such as fs.read. A hook can return { refuse: reason }; on v2.1.326 or later a refusal keeps out the whole plugin, and next({ ...e, provides: { ...e.provides, modules: [] } }) keeps out only its hooks module. Earlier versions ignore provides and load the module.",
        "sources": [DOC_MOD_REF],
        "attributes": {"origin": "official-public-docs", "concept": "mod-load-interception-event", "event_name": "plugin.register", "min_sdk_version": "2.1.326"},
    },
    {
        "id": "doc_mod_engine_create_namespace_event",
        "class": "HookEvent",
        "label": "Mod engine.create event: Mods API construction hook that can add a namespace",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod API-construction boundary; adding or withholding a namespace changes the documented Mods API surface available to other mods, not host or session permissions.",
        "summary": "Official Mods reference: engine.create fires while the Mods API is being built for this mod. A hook can return a changed Mods API to add a namespace; a mod in the prepend or append tier can also withhold one. When another mod's hook calls a method on a namespace added in engine.create, that method's $ calls run in the calling hook's context until every hook on the event returns. The entry records the documented construction hook and context boundary.",
        "sources": [DOC_MOD_REF],
        "attributes": {"origin": "official-public-docs", "concept": "mod-api-construction-event", "event_name": "engine.create"},
    },
    {
        "id": "doc_mod_box_border_style",
        "class": "Capability",
        "label": "Mod Box borderStyle: named terminal border styles for a Box element",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod UI rendering property; border style affects terminal drawing only and does not expose host file, process or network access.",
        "summary": "Official Mods reference: to draw a border around a Box, set its borderStyle to one of the documented names, as in borderStyle: 'round'. Each name maps to what the terminal draws and its top edge; the documented set includes single, double, round, bold, singleDouble, doubleSingle, classic, arrow, dashed and quote. The entry records the public style-name boundary; internal box-drawing layout is not modeled.",
        "sources": [DOC_MOD_REF],
        "attributes": {"origin": "official-public-docs", "concept": "mod-ui-property", "element": "Box", "property": "borderStyle"},
    },
    {
        "id": "doc_mod_box_spacing_step",
        "class": "Capability",
        "label": "Mod Box spacing props and step names measured in terminal cells",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod UI spacing property; spacing affects pane layout only and does not grant host resource or file access.",
        "summary": "Official Mods reference: Box spacing props are gap, columnGap, rowGap, padding, margin, and the one-side and one-axis forms such as paddingX and marginTop. Each takes a number of terminal cells such as gap: 1, or a step name such as gap: 'md'. The documented steps xs, sm, md, lg and xl map to cell widths and heights in the terminal and VS Code extension; a step applied to gap, padding or margin applies across and down. The entry records the public spacing property and step boundary.",
        "sources": [DOC_MOD_REF],
        "attributes": {"origin": "official-public-docs", "concept": "mod-ui-property", "element": "Box", "property": "spacing", "steps": ["xs", "sm", "md", "lg", "xl"]},
    },
    {
        "id": "doc_mod_text_typography_prop",
        "class": "Capability",
        "label": "Mod Text typography props: size, weight, mono and tabular with renderer support check",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod UI typography property; prop support differs between terminal and VS Code extension, and an ignored prop still leaves the tree drawing with text as if the prop were omitted.",
        "summary": "Official Mods reference: set size, weight, mono or tabular on a Text to ask the app drawing the tree for a text size, a weight, a monospaced typeface, or equal-width digits. Before relying on a prop, check what the terminal and the VS Code extension do with it; if an app ignores a prop, the tree still draws there with the text as if the prop had been left out. The entry records the public typography property set and renderer-support boundary.",
        "sources": [DOC_MOD_REF],
        "attributes": {"origin": "official-public-docs", "concept": "mod-ui-property", "element": "Text", "property": "typography", "props": ["size", "weight", "mono", "tabular"]},
    },
    {
        "id": "doc_sdk_cost_accumulate_calls_session_totals",
        "class": "AgentSDK",
        "label": "SDK cost accumulation: independent calls add totals; resumed session restores transcript spend",
        "license_status": "official-public-docs-derived",
        "permissions": "Public SDK usage-accounting boundary; reported totals remain client-side estimates and do not constitute authoritative billing data.",
        "summary": "Official Agent SDK cost-tracking: how totals combine depends on whether calls share a session. Independent calls with no resume or continue option each cover only their own call, so the caller adds the totals. Calls that resume the same session have the session's totals saved to the transcript on normal process exit and restored when a later call resumes or forks; each result already includes earlier session spend, so read the latest result for the session total and summing results double-counts restored spend. The entry records the documented accumulation rule and scope boundary.",
        "sources": [DOC_COST],
        "attributes": {"origin": "official-public-docs", "concept": "sdk-cost-accounting", "topic": "accumulate-across-calls"},
    },
    {
        "id": "doc_sdk_cost_output_tokens_result_placeholder",
        "class": "AgentSDK",
        "label": "SDK output tokens: assistant-message placeholder count; real output count read from result message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public SDK usage-field boundary; token counts are client-side estimates and do not change billing authority or session permission policy.",
        "summary": "Official Agent SDK cost-tracking: Claude Code builds each assistant message from the usage the API reported when the response began, so the message's output_tokens is only the count reported at message_start, before the response was generated; one API response can produce several assistant messages, each carrying that same placeholder. The API reports the real output count at the end of the response, and Claude Code adds it to the result message; read output tokens from the result's usage, or from modelUsage for a per-model breakdown. The entry records the documented placeholder and result-message boundary.",
        "sources": [DOC_COST],
        "attributes": {"origin": "official-public-docs", "concept": "sdk-cost-accounting", "topic": "output-tokens-placeholder"},
    },
    {
        "id": "doc_sdk_cost_failed_conversation_usage",
        "class": "AgentSDK",
        "label": "SDK failed-conversation usage: success and error results both carry usage and cost; optional None check",
        "license_status": "official-public-docs-derived",
        "permissions": "Public SDK usage-field boundary; reading failed-conversation cost data does not grant access to transcript internals, secrets or host files.",
        "summary": "Official Agent SDK cost-tracking: both success and error result messages include usage and total_cost_usd; in Python both fields are typed as optional, so check that they are not None before reading. If a conversation fails midway, tokens were still consumed up to the point of failure; read cost data from every result message whether its subtype is success or one of the error subtypes. On some error results usage reports less than the call spent, for example error_during_execution after a session crash may zero every cost field, and error_max_budget_usd leaves out the response that crossed the budget. The entry records the documented failure-mode usage boundary.",
        "sources": [DOC_COST],
        "attributes": {"origin": "official-public-docs", "concept": "sdk-cost-accounting", "topic": "failed-conversation-usage"},
    },
]

relations = [
    ("doc_mod_settings_hook_classic_event", "integrates_with", "doc_mod_reference_files_hook_function_events_elements", "Settings hook event names mount on the documented Mods reference events grouping."),
    ("doc_mod_api_method_event", "integrates_with", "doc_mod_reference_files_hook_function_events_elements", "Mods API method events mount on the documented Mods reference events grouping."),
    ("doc_mod_other_mods_plugin_register_event", "integrates_with", "doc_mod_reference_files_hook_function_events_elements", "plugin.register load-interception event mounts on the documented Mods reference grouping."),
    ("doc_mod_engine_create_namespace_event", "integrates_with", "doc_mod_reference_files_hook_function_events_elements", "engine.create construction event mounts on the documented Mods reference grouping."),
    ("doc_mod_api_method_event", "depends_on", "doc_mod_next_origin_plugin_tier", "API method event checks next.origin.plugin engine before refusing an action that also fires for Claude Code's own calls."),
    ("doc_mod_box_border_style", "integrates_with", "doc_mod_ui_layout_text_markdown_code_box_input", "Box border style property mounts on the documented Mod UI Text/Markdown/Code/Box/input element grouping."),
    ("doc_mod_box_spacing_step", "integrates_with", "doc_mod_ui_layout_text_markdown_code_box_input", "Box spacing props and steps mount on the documented Mod UI element grouping."),
    ("doc_mod_text_typography_prop", "integrates_with", "doc_mod_ui_layout_text_markdown_code_box_input", "Text typography props mount on the documented Mod UI element grouping."),
    ("doc_sdk_cost_accumulate_calls_session_totals", "integrates_with", "sdk_cost_usage_track", "Cross-call session total accumulation mounts on the SDK cost and usage tracking capability."),
    ("doc_sdk_cost_output_tokens_result_placeholder", "integrates_with", "sdk_cost_usage_track", "Output-token placeholder and result-message reading mounts on the SDK cost and usage tracking capability."),
    ("doc_sdk_cost_failed_conversation_usage", "integrates_with", "sdk_cost_usage_track", "Failed-conversation usage reading mounts on the SDK cost and usage tracking capability."),
    ("doc_sdk_cost_output_tokens_result_placeholder", "integrates_with", "doc_sdk_result_message_cumulative_estimate", "Real output count is added to the result message that carries the cumulative query-call and restored-session estimate."),
    ("doc_sdk_cost_accumulate_calls_session_totals", "integrates_with", "doc_sdk_query_step_session_usage_scope", "Accumulation rule follows the documented query-call, step and resumed-session usage scope separation."),
]

disk = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
prev_inst = {item["id"]: item for item in disk.get("instances", [])}
prev_rel = {(r["source_id"], r["relation"], r["target_id"]): r for r in disk.get("relations", [])}

added_instances = 0
for inst in instances:
    if inst["id"] not in prev_inst:
        prev_inst[inst["id"]] = inst
        added_instances += 1

added_relations = 0
for source, relation, target, note in relations:
    key = (source, relation, target)
    if key not in prev_rel:
        if source not in prev_inst or target not in prev_inst:
            raise SystemExit(f"dangling relation anchor: {source} -> {target}")
        source_label = prev_inst[source]["label"]
        target_label = prev_inst[target]["label"]
        prev_rel[key] = {
            "source_id": source,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target,
            "target_label": target_label,
            "channel_or_note": note,
        }
        added_relations += 1

disk["instances"] = list(prev_inst.values())
disk["relations"] = list(prev_rel.values())
ONTOLOGY.write_text(json.dumps(disk, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"total_instances={len(disk['instances'])} total_relations={len(disk['relations'])}")
