#!/usr/bin/env python3
"""15-minute phase round69: append verified official 2.1.332 changelog entries.

Rules:
- Re-read latest JSON before writing; dedupe by ID, label and relation triple.
- Only official public changelog source; entries tagged changelog-derived.
- Every new instance attaches to an existing anchor; no orphaned ABox record.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
CHANGELOG = "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"

NEW = [
    {
        "id": "entry_2_1_332_mismatched_model_footer_persists",
        "class": "Capability",
        "label": "Footer line persists while a flagged message keeps the session on a different model until /model picks one",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: a footer line stays visible while a flagged message leaves the session on a different model; it remains until the user chooses a model with /model.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Added"},
        "anchor": "entry_2_1_332_model_footer_held_flagged_message",
        "relation": "integrates_with",
        "note": "Model-mismatch footer persistence anchored to the existing flagged-message footer entry.",
    },
    {
        "id": "entry_2_1_332_otel_assistant_response_event",
        "class": "IntegrationArtifact",
        "label": "OpenTelemetry `assistant_response` event for text sent via SendUserMessage or Cowork message tool",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: when response logging is on, an OpenTelemetry assistant_response event records text Claude sends through SendUserMessage or the Cowork message tool.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Added", "otel_event": "assistant_response"},
        "anchor": "entry_2_1_332_otel_tool_input_text_length_boundary",
        "relation": "integrates_with",
        "note": "OTel assistant_response event anchored to the existing OTel tool-input telemetry entry.",
    },
    {
        "id": "entry_2_1_332_vscode_diff_close_unapplied_notification",
        "class": "Capability",
        "label": "[VSCode] More cases notify when closing a proposed diff leaves the edit unapplied; split-copy answered diffs stop diff notifications",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: VS Code now notifies in more cases when closing a proposed diff leaves the edit unapplied; diff notifications on a split copy of an answered diff were stopped.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Added", "surface": "VSCode"},
        "anchor": "claude_code_ide_extensions",
        "relation": "integrates_with",
        "note": "VS Code diff close notification anchored to IDE extensions.",
    },
    {
        "id": "entry_2_1_332_vscode_rewind_stops_self_paced_loop_warning",
        "class": "PermissionBoundary",
        "label": "[VSCode] Warning when restoring a conversation with /rewind in the sidebar stops a self-paced /loop",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: VS Code warns when restoring a conversation through /rewind in the sidebar stops a self-paced /loop.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Added", "surface": "VSCode"},
        "anchor": "session_resume",
        "relation": "integrates_with",
        "note": "Rewind/loop interruption warning anchored to session resume.",
    },
    {
        "id": "entry_2_1_332_plugin_manage_installed_version_row",
        "class": "Capability",
        "label": "[VSCode] Installed plugin version shown in Manage plugins rows",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: the Manage plugins rows now show the installed plugin version.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Added", "surface": "VSCode"},
        "anchor": "tool_plugin_skill",
        "relation": "integrates_with",
        "note": "Plugin version row anchored to plugin/skill tool.",
    },
    {
        "id": "entry_2_1_332_foundry_sonnet_opus_alias_mapping_change",
        "class": "ModelService",
        "label": "Changed `sonnet` alias on Google Cloud Agent Platform and Foundry to Sonnet 5.5; Foundry `opus` alias to Opus 5.5; Bedrock `sonnet` stays Sonnet 4.5",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: the sonnet model alias on Google Cloud's Agent Platform and Microsoft Foundry changed to Sonnet 5.5, and the Foundry opus alias to Opus 5.5; sonnet on Amazon Bedrock stays at Sonnet 4.5.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed"},
        "anchor": "entry_2_1_332_foundry_sonnet_opus_alias_mapping_bedrock_sonnet_stays",
        "relation": "integrates_with",
        "note": "Platform alias mapping change anchored to the existing alias mapping entry.",
    },
    {
        "id": "entry_2_1_332_foundry_default_sonnet_5_5_model",
        "class": "ModelService",
        "label": "Microsoft Foundry default model changed to Sonnet 5.5: deploy claude-sonnet-5-5 or set ANTHROPIC_DEFAULT_SONNET_MODEL",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: the default model on Microsoft Foundry changed to Sonnet 5.5; deploy claude-sonnet-5-5, or set ANTHROPIC_DEFAULT_SONNET_MODEL to a deployed model.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed", "env": "ANTHROPIC_DEFAULT_SONNET_MODEL"},
        "anchor": "entry_2_1_332_foundry_default_sonnet_5_5_deploy_or_env_override",
        "relation": "integrates_with",
        "note": "Foundry default Sonnet 5.5 anchored to existing Foundry model override entry.",
    },
    {
        "id": "entry_2_1_332_unavailable_default_model_stepdown_rule",
        "class": "Capability",
        "label": "`--model default` and Default pick move to an older model when unavailable; in auto mode only to a model auto mode accepts",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: --model default and a Default pick now move to an older model when that model is unavailable, instead of stopping with an error; in auto mode the step-down goes only to a model auto mode accepts.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed"},
        "anchor": "model_service_claude",
        "relation": "integrates_with",
        "note": "Default-model step-down rule anchored to Claude model service.",
    },
    {
        "id": "entry_2_1_332_gateway_builtin_model_list_sonnet_55_second",
        "class": "ModelService",
        "label": "Gateway built-in model list: Sonnet 5.5 replaces Sonnet 4.5 as second model; Desktop starts on it where policy allows no Opus 4.6",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: the Claude apps gateway built-in model list updates Sonnet 5.5 to replace Sonnet 4.5 as its second model, and Claude Desktop starts on it where a policy allows no Opus 4.6.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed"},
        "anchor": "entry_2_1_332_gateway_model_list_desktop_default_policy",
        "relation": "integrates_with",
        "note": "Gateway model list change anchored to existing gateway Desktop default policy entry.",
    },
    {
        "id": "entry_2_1_332_computer_use_reserved_skill_name_mac_boundary",
        "class": "PermissionBoundary",
        "label": "`computer-use` reserved skill name on Macs with computer use on: own skill/command of that name stops loading; startup notice says to rename it",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: on Macs with computer use enabled, computer-use is a reserved skill name; a user's own skill or command with that name stops loading, and a startup notice says to rename it.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed", "reserved_name": "computer-use"},
        "anchor": "entry_2_1_332_computer_use_reserved_skill_name_mac",
        "relation": "constrained_by",
        "note": "Reserved skill-name boundary anchored to existing computer-use reserved-name entry.",
    },
    {
        "id": "entry_2_1_332_otel_desktop_service_name_default",
        "class": "IntegrationArtifact",
        "label": "Default OpenTelemetry service.name for desktop Code tab sessions changed to claude-code-desktop; update filters or set OTEL_SERVICE_NAME",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: the default OpenTelemetry service.name of desktop Code tab sessions changed to claude-code-desktop; filters keyed on claude-code should be updated, or OTEL_SERVICE_NAME set to keep the old name.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed", "env": "OTEL_SERVICE_NAME"},
        "anchor": "otel_desktop_service_name",
        "relation": "integrates_with",
        "note": "Desktop OTel service.name default anchored to existing OTel desktop service artifact.",
    },
    {
        "id": "entry_2_1_332_destructive_question_pgup_home_no_selection",
        "class": "PermissionBoundary",
        "label": "PgUp and Home go to No on destructive questions such as /clear from an agent's view",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: PgUp and Home now select No on destructive questions, such as /clear from an agent's view.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed"},
        "anchor": "entry_2_1_332_destructive_question_pgup_home_no_selection",
        "relation": "constrained_by",
        "note": "Destructive-question default No anchored to existing permission boundary entry.",
    },
    {
        "id": "entry_2_1_332_feedback_draft_not_now_separate_rows_layout",
        "class": "Tool",
        "label": "Terminal /feedback drafts open on Not now; separate rows send report alone or with transcript",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: /feedback drafts in the terminal open on Not now, above separate rows to send the report alone or with the transcript.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed"},
        "anchor": "entry_2_1_332_feedback_draft_not_now_separate_rows",
        "relation": "integrates_with",
        "note": "Feedback draft layout anchored to existing feedback tool entry.",
    },
    {
        "id": "entry_2_1_332_cloud_scheduled_task_rename_terms",
        "class": "Capability",
        "label": "/schedule, permission prompts and /loop cloud offer say \"cloud scheduled task\" instead of routine or cloud schedule; /routines still works",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: /schedule, permission prompts and the /loop cloud offer now say cloud scheduled task instead of routine or cloud schedule; /routines still works.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed"},
        "anchor": "feat_cloud_scheduled_task_rename",
        "relation": "integrates_with",
        "note": "Scheduled-task terminology rename anchored to existing rename capability.",
    },
    {
        "id": "entry_2_1_332_model_switch_keeps_saved_effort",
        "class": "Capability",
        "label": "Model switches from mobile app or claude.ai keep the effort level saved for the previous model when none is saved for the new one",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: model switches from the Claude mobile app or claude.ai keep the effort level saved for the previous model when no effort level is saved for the new model.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed"},
        "anchor": "entry_2_1_332_model_switch_preserves_saved_effort",
        "relation": "integrates_with",
        "note": "Effort preservation on model switch anchored to existing model-switch effort entry.",
    },
    {
        "id": "entry_2_1_332_aws_credential_export_ten_minute_timeout",
        "class": "Capability",
        "label": "awsCredentialExport times out after 10 minutes instead of waiting forever",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: awsCredentialExport now times out after 10 minutes instead of waiting forever.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Changed", "timeout_minutes": 10},
        "anchor": "entry_2_1_332_aws_credential_export_ten_minute_timeout",
        "relation": "depends_on",
        "note": "AWS credential export timeout anchored to existing credential export entry.",
    },
    {
        "id": "entry_2_1_332_windows_company_pc_no_output_start_stability",
        "class": "Session",
        "label": "Windows: stability fix for some company PCs where Claude Code could exit with no output shortly after start",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: improved stability on some Windows company PCs, where Claude Code could exit with no output shortly after start.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved", "platform": "Windows"},
        "anchor": "entry_2_1_332_windows_company_pc_short_no_output_start_exit",
        "relation": "integrates_with",
        "note": "Windows startup stability fix anchored to existing Windows startup exit entry.",
    },
    {
        "id": "entry_2_1_332_computer_use_screen_recording_permission_resume",
        "class": "PermissionBoundary",
        "label": "Computer use setup: Screen Recording permission prompt can now restart Claude Code and resume the chat",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: computer use setup improved so the Screen Recording permission prompt can restart Claude Code and resume the chat.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved"},
        "anchor": "entry_2_1_332_computer_use_screen_recording_permission_resume",
        "relation": "constrained_by",
        "note": "Screen Recording prompt resume anchored to existing computer-use permission boundary.",
    },
    {
        "id": "entry_2_1_332_computer_use_less_context_until_used",
        "class": "Capability",
        "label": "Computer use takes less context until Claude uses it",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: computer use was improved to take less context until Claude uses it.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved"},
        "anchor": "cap_code_mode",
        "relation": "integrates_with",
        "note": "Computer-use context footprint anchored to Code Mode capability.",
    },
    {
        "id": "entry_2_1_332_proxy_compressed_response_plain_error",
        "class": "Capability",
        "label": "Proxy/gateway cutting or damaging a compressed response ends a turn in plain words instead of raw ZlibError fetching text",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: the error when a proxy or gateway cuts or damages a compressed response now ends a turn in plain words instead of raw ZlibError fetching text.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved"},
        "anchor": "entry_2_1_332_proxy_compressed_response_plain_error",
        "relation": "depends_on",
        "note": "Compressed-response plain error anchored to existing proxy error entry.",
    },
    {
        "id": "entry_2_1_332_permissions_refuse_skipped_rule_with_reason",
        "class": "PermissionBoundary",
        "label": "/permissions refuses a rule that would be skipped at next start, such as rm -rf with no tool name, and shows the reason",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: /permissions refuses a rule that would be skipped at the next start, such as rm -rf with no tool name, and shows the reason.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved"},
        "anchor": "improvement_permissions_refuse_unskippable_rule",
        "relation": "constrained_by",
        "note": "Skipped permission rule refusal anchored to existing permissions improvement entry.",
    },
    {
        "id": "entry_2_1_332_linux_clipboard_package_hint",
        "class": "Capability",
        "label": "Linux: Ctrl+V message names the package to install (wl-clipboard or xclip) when images can't be read from the clipboard",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: on Linux the Ctrl+V message names the package to install (wl-clipboard or xclip) when images cannot be read from the clipboard.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved", "platform": "Linux"},
        "anchor": "claude_code_cli",
        "relation": "integrates_with",
        "note": "Linux clipboard package hint anchored to CLI product.",
    },
    {
        "id": "entry_2_1_332_proxy_413_long_conversation_recovery",
        "class": "Capability",
        "label": "Recovery for long conversations behind a proxy/gateway request size limit where every message and /compact failed with 413",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: improved recovery for long conversations behind a proxy or gateway with a request size limit, where every message and /compact failed with a 413.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved", "http_status": 413},
        "anchor": "session_compact",
        "relation": "integrates_with",
        "note": "413 long-conversation recovery anchored to compaction session entry.",
    },
    {
        "id": "entry_2_1_332_windows_glob_parallel_folder_walk",
        "class": "Tool",
        "label": "Glob speed in large Windows folders with 6+ CPUs: folders walked in parallel; a search stopped at its time limit lists what it found",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: Glob speed improved in large local folders on Windows machines with 6 or more CPUs: folders are walked in parallel, and a search stopped at its time limit now lists what it found.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved", "platform": "Windows"},
        "anchor": "tool_glob",
        "relation": "depends_on",
        "note": "Glob parallel folder walk anchored to Glob tool.",
    },
    {
        "id": "entry_2_1_332_startup_mcp_many_tools_memory",
        "class": "Capability",
        "label": "Improved memory use at startup with MCP servers that list many tools",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: improved memory use at startup when MCP servers list many tools.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved"},
        "anchor": "feat_mcp_startup_wait_ms",
        "relation": "integrates_with",
        "note": "MCP many-tools startup memory anchored to existing MCP startup entry.",
    },
    {
        "id": "entry_2_1_332_vscode_panel_long_session_diagnostics_perf",
        "class": "Capability",
        "label": "[VSCode] Faster panel open and long sessions, long-reply streaming, and diagnostics reading in very large workspaces",
        "license_status": "official-public-docs-derived",
        "summary": "2.1.332 changelog: VS Code improved the time to open the Claude panel and long sessions, performance while long replies stream, and the speed of reading diagnostics in very large workspaces.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "track": "Improved", "surface": "VSCode"},
        "anchor": "claude_code_ide_extensions",
        "relation": "integrates_with",
        "note": "VS Code long-session performance anchored to IDE extensions.",
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    existing_instances = {i["id"]: i for i in data["instances"]}
    existing_labels = {i["label"].lower() for i in data["instances"]}
    existing_relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    anchor_ids = {i["id"] for i in data["instances"]}

    added_instances, added_relations = [], []
    for item in NEW:
        if item["id"] in existing_instances:
            continue
        if item["label"].lower() in existing_labels:
            continue
        anchor = item["anchor"]
        if anchor not in anchor_ids:
            raise SystemExit(f"Missing anchor: {anchor}")

        instance = {
            "id": item["id"],
            "class": item["class"],
            "label": item["label"],
            "license_status": item["license_status"],
            "summary": item["summary"],
            "sources": item["sources"],
            "attributes": item["attributes"],
        }
        data["instances"].append(instance)
        existing_instances[item["id"]] = instance
        added_instances.append(instance)

        triple = (item["id"], item["relation"], anchor)
        if triple not in existing_relations:
            anchor_rec = next(i for i in data["instances"] if i["id"] == anchor)
            relation = {
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": item["relation"],
                "relation_label": item["relation"],
                "target_id": anchor,
                "target_label": anchor_rec["label"],
                "channel_or_note": item["note"],
            }
            data["relations"].append(relation)
            existing_relations.add(triple)
            added_relations.append(relation)

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(added_instances)} relations={len(added_relations)}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
