#!/usr/bin/env python3
"""05-minute phase round40: add official terminal, SDK-loop and plugin-eval facts.

Re-reads the latest JSON, deduplicates IDs, labels and triples, then merges only
non-conflicting official-document instances and attachment relations.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

TERMINAL = "https://code.claude.com/docs/en/terminal-config.md"
AGENT_LOOP = "https://code.claude.com/docs/en/agent-loop.md"
PLUGIN_EVAL = "https://code.claude.com/docs/en/plugin-evals.md"

NEW_INSTANCES = [
    {
        "id": "doc_terminal_setup_shiftenter_editor_settings",
        "class": "IntegrationArtifact",
        "label": "/terminal-setup writes Shift+Enter terminal binding and adjusts VS Code/Cursor/Devin editor settings",
        "license_status": "official-public-document",
        "summary": "On terminals that do not emit Shift+Enter natively, /terminal-setup writes the newline binding into the host terminal configuration. For VS Code, Cursor and Devin Desktop it also disables integrated-terminal GPU acceleration to avoid garbled text and adjusts mouse-wheel scroll sensitivity for fullscreen mode. Existing bindings are preserved; a repeated run reports that the binding is already configured and makes no change. The command must run in the host terminal, not inside tmux or screen.",
        "sources": [TERMINAL],
        "attributes": {"origin": "official-public-docs", "topic": "terminal-setup-keybinding"},
    },
    {
        "id": "doc_terminal_os7501_session_status_protocol",
        "class": "Protocol",
        "label": "OSC 7501 Program Status Protocol reports an interactive session as working, waiting or done",
        "license_status": "official-public-document",
        "summary": "A terminal implementing OSC 7501 can display whether each interactive Claude Code session is working, waiting for the user, or finished. No Claude Code setting enables the protocol. Status reporting requires v2.1.295 or later; inside tmux Claude Code checks tmux support rather than the outer terminal, background sessions do not report terminal status, and CLAUDE_CODE_DISABLE_TERMINAL_TITLE=1 disables support detection and status reporting.",
        "sources": [TERMINAL],
        "attributes": {"origin": "official-public-docs", "protocol": "OSC 7501", "min_version": "2.1.295"},
    },
    {
        "id": "doc_terminal_tmux_passthrough_focus_events",
        "class": "SecurityBoundary",
        "label": "tmux allow-passthrough, focus-events and extended-keys configuration preserves newline and outer-terminal notifications",
        "license_status": "official-public-document",
        "summary": "Inside tmux, Shift+Enter submits by default and desktop notifications do not reach the outer terminal until ~/.tmux.conf enables allow-passthrough and focus-events, adds extended keys to terminal features, and the user detaches, reattaches and restarts Claude Code. The allow-passthrough line also lets a visible pane notify Ghostty, Kitty or iTerm2; an inactive pane sends none. Older tmux or pre-v2.1.326 fallback uses the documented notification-channel terminal selectors.",
        "sources": [TERMINAL],
        "attributes": {"origin": "official-public-docs", "topic": "tmux-terminal-passthrough"},
    },
    {
        "id": "doc_sdk_loop_turn_lifecycle_max_turns_budget",
        "class": "AgentSDK",
        "label": "Agent SDK loop turn: tool-call turns plus one final text-only turn; maxTurns and maxBudgetUsd bound the run",
        "license_status": "official-public-document",
        "summary": "One agent turn is a pass through the loop: Claude emits output, requested tools run, and their results feed back without returning control to the host code. The loop continues until a response contains no tool calls. The turn count includes every tool-call turn plus the final text-only response; max_turns or maxTurns stops before that final turn and yields an error_max_turns result, while max_budget_usd or maxBudgetUsd caps spend. Without a limit, an open-ended prompt can run long.",
        "sources": [AGENT_LOOP],
        "attributes": {"origin": "official-public-docs", "topic": "agent-loop-turn-budget"},
    },
    {
        "id": "doc_sdk_loop_message_handler_selection",
        "class": "AgentSDK",
        "label": "Agent SDK handler selection: ResultMessage for final result, AssistantMessage for progress, StreamEvent for live partial messages",
        "license_status": "official-public-document",
        "summary": "Final success, cost and limit state are read from ResultMessage. AssistantMessage reports each response content block and the tool calls already requested, while partial API deltas and tool-input chunks arrive only when StreamEvent output is enabled through include_partial_messages or includePartialMessages. Host code should iterate the stream to completion because a small number of system events such as prompt_suggestion can arrive after ResultMessage.",
        "sources": [AGENT_LOOP],
        "attributes": {"origin": "official-public-docs", "topic": "agent-loop-message-handlers"},
    },
    {
        "id": "doc_plugin_eval_case_directory_prompt_grader_layout",
        "class": "Plugin",
        "label": "Plugin eval case directory: prompt.md or case.yaml plus at least one grader under graders/",
        "license_status": "official-public-document",
        "summary": "Each eval case is a subdirectory of the plugin's evals directory. It contains a prompt.md, a case.yaml, or both, and at least one grader as graders/<name>.md or a graders entry in case.yaml; a graderless case fails to load. prompt.md frontmatter sets max_turns, timeout_seconds, model, tags and allowed_tools; the prompt body receives the exact user message and @path mentions are not expanded into attachments.",
        "sources": [PLUGIN_EVAL],
        "attributes": {"origin": "official-public-docs", "topic": "plugin-eval-case-layout"},
    },
    {
        "id": "doc_plugin_eval_grader_types_cost_and_weights",
        "class": "Plugin",
        "label": "Eval graders: regex, tool_used, tool_order and file_exists are local; llm and baseline call a judge model; weight and arm control scoring",
        "license_status": "official-public-document",
        "summary": "Grader frontmatter selects a type, optional weight and optional arm. regex, tool_used, tool_order and file_exists are computed from transcript and files with no model call; llm and baseline call a judge model and add usage cost. No custom-code grader exists. A grader marked with arm both scores in both with and without arms, while with-only graders are excluded from baseline scoring to keep the two arms comparable.",
        "sources": [PLUGIN_EVAL],
        "attributes": {"origin": "official-public-docs", "topic": "plugin-eval-grader-types"},
    },
    {
        "id": "doc_plugin_eval_results_report_html_location",
        "class": "IntegrationArtifact",
        "label": "Plugin eval run summary and HTML report are written under evals/results; WITH, W/OUT and Δ summarize plugin contribution",
        "license_status": "official-public-document",
        "summary": "After a suite finishes, the summary table lists each case WITH score, W/OUT score, Δ, run count and estimated cost, followed by a report path under evals/results and an optional published URL. Δ is the with-arm score minus the without-arm score; a case with the same score on both arms means the plugin did not establish the pass. The results directory is meant to be ignored by Git, and --no-publish keeps the report local when the account can publish reports.",
        "sources": [PLUGIN_EVAL],
        "attributes": {"origin": "official-public-docs", "topic": "plugin-eval-report"},
    },
]

ANCHOR_TERMINAL_SETUP = "fix_terminal_setup_keybindings_block_comment_corruption"
ANCHOR_NOTIF = "setting_preferred_notif_channel"
ANCHOR_SDK_PY = "agent_sdk_python"
ANCHOR_SDK_TS = "agent_sdk_typescript"
ANCHOR_EVAL_SUITE = "doc_plugin_eval_suite_isolated_noneductive_session"
ANCHOR_PLUGIN_MANIFEST = "plugin_manifest"

NEW_RELATIONS = [
    {
        "source_id": ANCHOR_TERMINAL_SETUP,
        "source_label": "/terminal-setup 不再破坏 VS Code settings 或 keybindings",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_terminal_setup_shiftenter_editor_settings",
        "target_label": NEW_INSTANCES[0]["label"],
        "channel_or_note": "Official terminal-setup flow writes the newline binding and documented editor settings while preserving existing bindings",
    },
    {
        "source_id": "claude_code_cli",
        "source_label": "Claude Code CLI",
        "relation": "exposes",
        "relation_label": "暴露",
        "target_id": "doc_terminal_os7501_session_status_protocol",
        "target_label": NEW_INSTANCES[1]["label"],
        "channel_or_note": "CLI interactive sessions expose OSC 7501 working/waiting/done status to supporting terminals",
    },
    {
        "source_id": ANCHOR_NOTIF,
        "source_label": "preferredNotifChannel: terminal bell, desktop app or disabled notification channel selection",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_terminal_tmux_passthrough_focus_events",
        "target_label": NEW_INSTANCES[2]["label"],
        "channel_or_note": "tmux passthrough and focus-events are required for newline and outer-terminal notification behavior",
    },
    {
        "source_id": ANCHOR_SDK_PY,
        "source_label": "Claude Agent SDK (Python wrapper)",
        "relation": "exposes",
        "relation_label": "暴露",
        "target_id": "doc_sdk_loop_turn_lifecycle_max_turns_budget",
        "target_label": NEW_INSTANCES[3]["label"],
        "channel_or_note": "Python SDK agent loop documents turn lifecycle, final-turn counting and turn/spend limits",
    },
    {
        "source_id": ANCHOR_SDK_TS,
        "source_label": "Claude Agent SDK (TypeScript)",
        "relation": "exposes",
        "relation_label": "暴露",
        "target_id": "doc_sdk_loop_message_handler_selection",
        "target_label": NEW_INSTANCES[4]["label"],
        "channel_or_note": "TypeScript SDK message handler selection follows the same result, progress and partial-stream distinction",
    },
    {
        "source_id": ANCHOR_EVAL_SUITE,
        "source_label": "Plugin eval suite: fresh isolated non-interactive session, case prompt and graders",
        "relation": "bundles",
        "relation_label": "附带",
        "target_id": "doc_plugin_eval_case_directory_prompt_grader_layout",
        "target_label": NEW_INSTANCES[5]["label"],
        "channel_or_note": "An eval suite organizes each prompt, run limits and required grader into a per-case directory",
    },
    {
        "source_id": ANCHOR_EVAL_SUITE,
        "source_label": "Plugin eval suite: fresh isolated non-interactive session, case prompt and graders",
        "relation": "exposes",
        "relation_label": "暴露",
        "target_id": "doc_plugin_eval_grader_types_cost_and_weights",
        "target_label": NEW_INSTANCES[6]["label"],
        "channel_or_note": "Grader type determines whether scoring is local transcript/file analysis or a paid judge-model call",
    },
    {
        "source_id": ANCHOR_PLUGIN_MANIFEST,
        "source_label": "插件清单 .claude-plugin/plugin.json",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_plugin_eval_results_report_html_location",
        "target_label": NEW_INSTANCES[7]["label"],
        "channel_or_note": "Plugin manifest can point to an alternate eval directory; run outputs and HTML report remain under the suite results location",
    },
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    existing_ids = {item["id"] for item in instances}
    existing_labels = {item["label"] for item in instances}
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

    added_instances = []
    for item in NEW_INSTANCES:
        if item["id"] in existing_ids or item["label"] in existing_labels:
            continue
        if any(a["id"] == item["id"] or a["label"] == item["label"] for a in added_instances):
            continue
        instances.append(item)
        added_instances.append(item)

    added_relations = []
    instance_ids = {i["id"] for i in instances}
    for rel in NEW_RELATIONS:
        triple = (rel["source_id"], rel["relation"], rel["target_id"])
        if triple in existing_triples:
            continue
        if rel["source_id"] not in instance_ids or rel["target_id"] not in instance_ids:
            raise RuntimeError(f"Missing relation endpoint for {triple}")
        relations.append(rel)
        added_relations.append(rel)

    instance_of = [r for r in relations if r["relation"] == "instance_of"]
    class_ids = {r["target_id"] for r in instance_of}
    for item in added_instances:
        if item["id"] not in class_ids:
            relations.append({
                "source_id": f"class:{item['class']}",
                "source_label": item["class"],
                "relation": "instance_of",
                "relation_label": "归类为",
                "target_id": item["id"],
                "target_label": item["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={len(added_instances)} added_business_relations={len(added_relations)} total_instances={len(instances)} total_relations={len(relations)}")
    for item in added_instances:
        print("INSTANCE", item["id"], item["class"])
    for rel in added_relations:
        print("RELATION", rel["source_id"], rel["relation"], rel["target_id"])


if __name__ == "__main__":
    main()
