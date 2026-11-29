#!/usr/bin/env python3
"""0-phase round 64: merge verified Mods reference command/config/agent/telemetry/turn events and render-site rows.

Dedup against the on-disk ontology by instance id, label and source->relation->target triple.
Only official public documentation-derived concepts are added; community-sourced material stays excluded.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

REF = "https://code.claude.com/docs/en/plugins/mods/reference.md"
EVENTS = "https://code.claude.com/docs/en/plugins/mods/events.md"
INTERFACE = "https://code.claude.com/docs/en/plugins/mods/interface.md"

events = [
    {
        "id": "doc_mod_event_command_run",
        "class": "HookEvent",
        "label": "Mod command.run event: a registered user command is about to run; matcher narrows by command name",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; command.run observes or returns transcript text and cannot relax the session permission mode, tool approval policy or filesystem trust.",
        "summary": "Official Mods reference: command.run fires when a command is about to run. The handler returns { text } to print in the transcript, {} for no output, or next(e). An on() matcher limits the hook to a command name, so other commands do not reach it. The entry records this documented pre-run command event and return contract; it does not model command registration internals.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_event_command_describe",
        "class": "HookEvent",
        "label": "Mod command.describe event: per-command description, argumentHint and hidden flag for the command list",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; description and hint edits affect the command list display only and do not grant command or tool access.",
        "summary": "Official Mods reference: command.describe runs once for each command when Claude Code builds the command list. The hook returns { description, argumentHint, isHidden } describing the listed command. The entry records this documented per-command description event; registration naming and built-in command collision rules remain separate command registration entries.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_event_config_set",
        "class": "HookEvent",
        "label": "Mod config.set event: a /config row is about to change; next with changed value or deny reason",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; config.set observes or alters a configuration row in the hook surface but cannot bypass the managed-settings precedence, permission policy or approval rules.",
        "summary": "Official Mods reference: config.set fires when a /config row is about to change. The hook returns next({ ...e, value }) to pass a changed row onward, or { deny: reason } to refuse the change. The entry records this documented configuration-row mutation event and return contract; managed settings merging itself stays an existing settings source entry.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_event_config_describe",
        "class": "HookEvent",
        "label": "Mod config.describe event: per-/config-row label, description and hidden flag",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; describe metadata affects the /config row display only and does not change the stored setting value or permission rules.",
        "summary": "Official Mods reference: config.describe runs once for each /config row. The hook returns { label, description, isHidden } describing that row. The entry records this documented per-row description event; it sits alongside command.describe for the Mod command and configuration listing surface.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_event_settings_read",
        "class": "HookEvent",
        "label": "Mod settings.read hook: merged-settings or per-source read; e.layers and e.source markers; v2.1.304 gate",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; the settings.read hook observes or rewrites a settings read result and cannot expose credentials, bypass managed-source precedence, or relax a permission rule.",
        "summary": "Official Mods reference: settings.read fires when a mod calls $.settings.read, or when Claude Code builds the session's merged settings; Claude Code's own read and e.layers require Claude Code v2.1.304 or later. e.layers holds one { source, settings } object per source in use, lowest precedence first; e.source names the single source a mod asked for and is absent on the own read or merged read. The hook returns next(e), { value }, or { deny: reason }. The entry records this documented settings-read hook; the $.settings.read API namespace method is a separate Capability entry.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_event_agent_offer",
        "class": "HookEvent",
        "label": "Mod agent.offer event: a subagent type is offered to Claude; withhold it with isOffered false",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; withholding a subagent type from the offered list does not remove inherited subagent permissions, filesystem trust or tool approval rules.",
        "summary": "Official Mods reference: agent.offer fires when a subagent type is offered to Claude. The hook returns { isOffered: false } to withhold that subagent type from the offer list. The entry records this documented offer-list subagent event; the agent.spawn teammate/teammate-start lifecycle and $.agent.list statuses remain separate existing subagent entries.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_event_telemetry_log",
        "class": "HookEvent",
        "label": "Mod telemetry.log event: a telemetry record about to be logged; collector filter and deny reason contract",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod telemetry-observation boundary; the log hook filters or denies a record but does not expose session credentials, request bodies or model internals beyond the documented record fields.",
        "summary": "Official Mods reference: telemetry.log fires when a telemetry record is about to be logged. In an installed mod the hook carries the filter { to: 'collector' }; without it the mod fails claude plugin validate, and the '*' wildcard does not match these events. The hook returns next(e) or { deny: reason }. The entry records this documented telemetry record hook; OpenTelemetry exporter and signal configuration entries are separate.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_event_telemetry_mark",
        "class": "HookEvent",
        "label": "Mod telemetry.mark event: one feature-use mark about to be recorded; same collector filter and deny contract",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod telemetry-observation boundary; the mark hook filters a feature-use marker but cannot read or alter session credentials, prompt text beyond the documented record, or model service internals.",
        "summary": "Official Mods reference: telemetry.mark fires when one use of a feature is marked. It shares the telemetry.log contract: an installed mod uses the { to: 'collector' } filter, the wildcard does not match, and the hook returns next(e) or { deny: reason }. The entry records this documented feature-mark hook; it does not model telemetry aggregation, export transport or billing counters.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_event_turn_start",
        "class": "HookEvent",
        "label": "Mod turn.start event: a turn begins; hook passes next(e) to continue the middleware chain",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; turn.start observes the beginning of one answer and cannot interrupt the turn, relax permissions, or alter the session's approved tool set.",
        "summary": "Official Mods reference: turn.start fires when a turn begins. The hook returns next(e) to pass the event to the next handler in the chain. Turn events follow one answer from start to finish, including each request to the model within it. The entry records this documented turn-start event; the turn.step model-request hook and interruption classification remain separate existing entries.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
    {
        "id": "doc_mod_event_turn_complete",
        "class": "HookEvent",
        "label": "Mod turn.complete event: a turn ended; next(e) or a text line shown under the main answer",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mod hook boundary; turn.complete adds a transcript line or passes the event onward and cannot change the completed answer's tool results, permission decisions or session state.",
        "summary": "Official Mods reference: turn.complete fires when a turn ended. The hook returns next(e), or { text } to show a line under the main conversation's answer. The entry records this documented turn-complete event and return contract; interruption cancellation and the turn.step hook model-request stage are separate existing entries.",
        "sources": [REF, EVENTS],
        "attributes": {"origin": "official-public-docs", "concept": "mod-hook-event", "page": "plugins/mods/reference"},
    },
]

sites = [
    {
        "id": "doc_mod_site_above_prompt_list",
        "class": "Capability",
        "label": "Mod render site AbovePromptList: stacked AbovePrompt rows, one { plugin, tree } entry per mod",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; the list layout groups AbovePrompt rows a mod draws and does not grant access to other mods' session state or internal data.",
        "summary": "Official Mods reference: AbovePromptList is the stack of AbovePrompt rows. Its rows prop lists one { plugin, tree } entry for each mod's row, plus the AbovePrompt props. It renders as one instance on Terminal, Desktop and VS Code, and requires Claude Code v2.1.323 or later. The entry records this documented list render site; the individual AbovePrompt band props and collapse behavior remain separate band entries.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
    {
        "id": "doc_mod_site_beside_prompt",
        "class": "Capability",
        "label": "Mod render site BesidePrompt: cell to the right of the prompt; maxColumns, floatRows, floatColumns, isWorking, view",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; BesidePrompt positions a mod-drawn cell beside the prompt and does not expose session files, tool results or other mods' internal state.",
        "summary": "Official Mods reference: BesidePrompt is a cell to the right of the prompt. Its props are maxColumns, floatRows, floatColumns, isWorking and view; the site renders one instance on Terminal in fullscreen rendering and on Desktop, and requires Claude Code v2.1.331 or later. The entry records this documented beside-prompt site and its documented props.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
    {
        "id": "doc_mod_site_underlay",
        "class": "Capability",
        "label": "Mod render site Underlay: blank-area layer; columns, rows, isWorking, view; requestId site:underlay",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; the underlay draws only where the interface is blank and cannot overlay interactive controls, read session content, or modify tool results.",
        "summary": "Official Mods reference: Underlay is a layer visible only where the interface is blank. Its props are columns, rows, isWorking and view; e.requestId is site:underlay. It renders on Terminal in fullscreen rendering and requires Claude Code v2.1.331 or later. The entry records this documented underlay site and its requestId marker.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
    {
        "id": "doc_mod_site_list_layout_order",
        "class": "Capability",
        "label": "Mod render site BesidePromptList and UnderlayList: ordering of BesidePrompt cells and Underlay layers; plugins prop",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; the list-order site controls cell and layer ordering only and does not grant access to the ordered mods' session data or internal implementation.",
        "summary": "Official Mods reference: BesidePromptList and UnderlayList define the order of the BesidePrompt cells and Underlay layers. Their plugins prop carries the ordering; the site renders one instance on the same apps as the site it orders, and requires Claude Code v2.1.331 or later. The entry records this documented ordering render site; individual BesidePrompt and Underlay cells remain separate site entries.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
    {
        "id": "doc_mod_site_tool_group",
        "class": "Capability",
        "label": "Mod render site ToolGroup: tool name, input and result row grouped with ToolUse and ToolResult; tool call id",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; ToolGroup groups an existing tool-use and tool-result row for display and does not change the tool's approval decision, input, output or filesystem permissions.",
        "summary": "Official Mods reference: ToolGroup groups the tool's name, input and result with the ToolUse and ToolResult rows. e.requestId is the tool call id. The site renders on Terminal, Desktop and VS Code. The entry records this documented tool-group display site; SDK ToolUseBlock and ToolResultBlock content blocks are separate SDK entries.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
    {
        "id": "doc_mod_site_command_output",
        "class": "Capability",
        "label": "Mod render site CommandOutput: command and text row; drawn row id as requestId; Terminal and Desktop",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; CommandOutput displays a command row and its text and cannot execute a command, bypass approval, or read session content beyond the displayed row.",
        "summary": "Official Mods reference: CommandOutput carries the command and text props; e.requestId is the drawn row's id. The site renders on Terminal and Desktop. The entry records this documented command-output row site; command registration and the command.run handler event are separate entries.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
    {
        "id": "doc_mod_site_tool_progress",
        "class": "Capability",
        "label": "Mod render site ToolProgress: kind prop; tool call id as requestId; Terminal only",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; ToolProgress displays a tool-progress row and cannot alter tool execution, cancel an approved call, or expose tool output beyond the documented progress state.",
        "summary": "Official Mods reference: ToolProgress carries the kind prop; e.requestId is the tool call id. The site renders on Terminal only. The entry records this documented tool-progress row site; spinner and turn-duration row sites are separate existing interface entries.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
    {
        "id": "doc_mod_site_info_notice",
        "class": "Capability",
        "label": "Mod render site InfoNotice: text and command props; notice text prefixed notice:; Terminal",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; InfoNotice displays a notice row and its optional command and cannot run the command itself, relax permissions, or modify session state.",
        "summary": "Official Mods reference: InfoNotice carries the text and command props; the notice's text is prefixed with notice:. The site renders on Terminal. The entry records this documented information-notice row site; the notice command remains a display reference rather than an executed tool call.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
    {
        "id": "doc_mod_site_session_mode",
        "class": "Capability",
        "label": "Mod render site SessionMode: modes prop; one instance; Terminal and Desktop",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; SessionMode displays the session mode list and cannot switch the active permission mode, override approval policy, or change the session's trust state.",
        "summary": "Official Mods reference: SessionMode carries the modes prop and renders as one instance on Terminal and Desktop. The entry records this documented session-mode display site; permission modes themselves and their approval rules remain separate permission-mode entries.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
    {
        "id": "doc_mod_site_agent_row",
        "class": "Capability",
        "label": "Mod render site AgentRow: agent.list fields plus rowIds, columns, body, isHidden; agent id; Terminal and VS Code Focus view",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Mod interface surface; AgentRow displays a subagent or teammate row and cannot start a subagent, change its model, or expose the agent's internal transcript beyond the listed agent.list fields.",
        "summary": "Official Mods reference: AgentRow carries the $.agent.list() fields plus rowIds, columns, body and isHidden; e.requestId is the agent id. The site renders on Terminal and the VS Code Focus view, and requires v2.1.326 or later of Claude Code or the extension. The entry records this documented agent-row display site; agent.spawn lifecycle and $.agent.list statuses are separate existing entries.",
        "sources": [REF, INTERFACE],
        "attributes": {"origin": "official-public-docs", "concept": "mod-render-site", "page": "plugins/mods/interface"},
    },
]

relations = []
for item in events:
    relations.append((
        item["id"],
        "integrates_with",
        "feat_mods",
        "Mod hook event belongs to the documented Mods on() event surface mounted on the Mods capability entry.",
    ))
for item in sites:
    relations.append((
        item["id"],
        "integrates_with",
        "mod_render_site_interface_layout",
        "Render site row belongs to the documented Mods interface render-site layout anchor.",
    ))


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_inst = {item["id"]: item for item in ontology.get("instances", [])}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]): r for r in ontology.get("relations", [])}

    added_inst = 0
    added_rel = 0
    for item in events + sites:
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
