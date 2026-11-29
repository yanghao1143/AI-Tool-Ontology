#!/usr/bin/env python3
"""20-phase round81: add remaining uncovered 2.1.332 changelog entries with wiring."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SOURCE = "https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"

# (new_id, anchor_id, summary)
new_entries = [
    (
        "entry_2_1_332_resumed_session_earlier_messages_loaded_notice",
        "session_resume_restorable_scheduled_tasks",
        "2.1.332: VS Code and Desktop Code tab show a notice when a resumed session's earlier messages were not loaded, matching the terminal notice.",
    ),
    (
        "entry_2_1_332_macos_computer_use_newer_safety_rules",
        "improvement_computer_use_setup_screen_recording_resume",
        "2.1.332: computer use on macOS follows newer safety rules; some actions are refused and typing can be slower.",
    ),
    (
        "entry_2_1_332_plan_mode_approval_when_safety_check_unavailable",
        "entry_2_1_332_plan_mode_unjudgeable_command_approval",
        "2.1.332: plan mode on desktop Code tab and VS Code asks for approval instead of refusing when no auto-mode safety check can judge a command, for plans entered from Manual or Accept edits.",
    ),
    (
        "entry_2_1_332_voice_dictation_idle_timeout_extended_vscode",
        "cap_voice_dictation",
        "2.1.332: VS Code voice dictation stops by itself after 60 seconds without recognized speech or 10 minutes, up from 15 seconds and 2 minutes, so the microphone can stay on longer.",
    ),
    (
        "entry_2_1_332_voice_dictation_stop_when_panel_hidden_mic_lost",
        "cap_voice_dictation",
        "2.1.332: VS Code voice dictation stops, and reports why, when the microphone stops sending audio or the panel stays hidden.",
    ),
    (
        "entry_2_1_332_schedule_permission_loop_cloud_task_rename",
        "sched_cloud",
        "2.1.332: /schedule, permission prompts and /loop cloud offer say cloud scheduled task instead of routine or cloud schedule; /routines still works.",
    ),
    (
        "entry_2_1_332_model_switch_keeps_effort_level",
        "set_model_settings",
        "2.1.332: model switches from the Claude mobile app or claude.ai keep the effort level saved for the previous model when none is saved for the new model.",
    ),
    (
        "entry_2_1_332_aws_credential_export_timeout_10m",
        "doc_deployment_aws_bedrock_platform",
        "2.1.332: awsCredentialExport times out after 10 minutes instead of waiting forever.",
    ),
    (
        "entry_2_1_332_windows_startup_stability_fix",
        "entry_2_1_332_computer_use_screen_recording_permission_resume",
        "2.1.332: Windows stability fix on some company PCs where Claude Code could exit with no output shortly after start.",
    ),
    (
        "entry_2_1_332_compaction_summary_output_limit_retry",
        "feat_max_effort_level",
        "2.1.332: compaction failing when a summary ran past the output limit; after three cut-off replies the last try asks for a shorter summary.",
    ),
    (
        "entry_2_1_332_permission_rule_skipped_at_start_refused_with_reason",
        "doc_perm_p_mode_read_plan_approval",
        "2.1.332: /permissions refuses a rule that would be skipped at the next start, such as rm -rf with no tool name, and shows the reason.",
    ),
    (
        "entry_2_1_332_code_mode_tool_search_long_mcp_description_whole",
        "cap_code_mode",
        "2.1.332: Code Mode tool search shows long MCP tool descriptions whole where they fit; a cut description could otherwise lead to wrong calls.",
    ),
    (
        "entry_2_1_332_linux_clipboard_package_name_message",
        "tool_search_files",
        "2.1.332: Linux Ctrl+V message names the package to install (wl-clipboard or xclip) when images cannot be read from the clipboard.",
    ),
    (
        "entry_2_1_332_windows_glob_parallel_walk_time_limit",
        "tool_search_files",
        "2.1.332: Glob speed on large local Windows folders with 6 or more CPUs: folders are walked in parallel, and a search stopped at its time limit lists what it found.",
    ),
    (
        "entry_2_1_332_remote_control_session_waits_not_running_dialog_mcp",
        "chan_remote_control",
        "2.1.332: Remote Control no longer shows a desktop app, VS Code or Agent SDK session as running while it waits on a dialog or an MCP server's question.",
    ),
    (
        "entry_2_1_332_remote_control_quota_reset_no_false_limit_to_clients",
        "chan_remote_control",
        "2.1.332: a usage limit is no longer reported as reached to Remote Control, IDE and SDK clients after it had already reset.",
    ),
    (
        "entry_2_1_332_idle_compaction_skipped_well_under_weekly_limit",
        "feat_max_effort_level",
        "2.1.332: fixed idle compaction being skipped for subscribers still well under their weekly limit.",
    ),
    (
        "entry_2_1_332_empty_session_background_transcript_load_fix",
        "session_resume_restorable_scheduled_tasks",
        "2.1.332: moving an empty session to the background no longer fails with Couldn't load transcript from file.",
    ),
    (
        "entry_2_1_332_vscode_queued_messages_files_reverse_order_fix",
        "chan_remote_control",
        "2.1.332: VS Code fixed queued messages and attached files showing in reverse order after a conversation was reopened.",
    ),
]

added = 0
for new_id, anchor, summary in new_entries:
    if new_id in existing:
        continue
    anchor_inst = existing.get(anchor)
    klass = anchor_inst["class"] if anchor_inst else "Capability"
    inst = {
        "id": new_id,
        "class": klass,
        "label": summary.split(":", 1)[-1].strip().rstrip("."),
        "license_status": "official-documentation-entry",
        "permissions": "Bound by Claude Code official changelog; no undocumented internal behavior.",
        "summary": summary,
        "sources": [SOURCE],
        "attributes": {"version": "2.1.332", "kind": "changelog-fix"},
    }
    ont["instances"].append(inst)
    existing[new_id] = inst
    added += 1
    # wiring relation to anchor
    rel = ("integrates_with", anchor)
    key = (new_id, rel[0], rel[1])
    if key not in rel_keys:
        ont["relations"].append({
            "source_id": new_id,
            "source_label": inst["label"],
            "relation": rel[0],
            "relation_label": "integrates_with",
            "target_id": rel[1],
            "target_label": anchor_inst["label"] if anchor_inst else rel[1],
            "channel_or_note": "2.1.332 changelog entry mounted to existing anchor",
        })
        rel_keys.add(key)

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added}")
print(f"instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont['boundaries'])}")
