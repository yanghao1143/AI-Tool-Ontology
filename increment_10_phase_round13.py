#!/usr/bin/env python3
"""10-minute phase: add verified official changelog concepts absent from the ontology."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

NEW = [
    {
        "id": "entry_2_1_332_managed_platform_auto_mode_disable_setting",
        "class": "PermissionMode",
        "label": "disableAutoMode: stop Bedrock Mantle, Agent Platform and Foundry sessions starting in auto mode",
        "summary": "Official changelog boundary: terminal and VS Code sessions moved to Sonnet 5 or 5.5 on Bedrock Mantle, Agent Platform and Foundry start in auto mode when no mode is set; set disableAutoMode to \"disable\" to stop that default. This records the managed-platform mode configuration and does not change local permission-rule semantics.",
        "sources": [CHANGELOG],
        "anchor": "entry_2_1_332_auto_mode_missing_mode_managed_platforms",
        "relation": "constrained_by",
        "note": "Hangs on the existing managed-platform auto-mode session entry; the setting disables only that platform-start default.",
        "attributes": {"area": "permission-mode", "platforms": ["Bedrock Mantle", "Agent Platform", "Foundry"], "setting": "disableAutoMode"},
    },
    {
        "id": "entry_2_1_332_hook_wildcard_pattern_long_command_freeze",
        "class": "HookEvent",
        "label": "Permission rule or hook condition with several wildcards checked against a long command: freeze fixed",
        "summary": "Official changelog fix: a freeze occurred when a permission rule or hook condition containing several wildcards was matched against a long command. The entry records the public matching-condition boundary and observed regression fix; it does not expose internal matcher implementation.",
        "sources": [CHANGELOG],
        "anchor": "hook_lifecycle",
        "relation": "integrates_with",
        "note": "Mounted on the existing Hooks lifecycle anchor as a hook-condition matching boundary.",
        "attributes": {"area": "hook-permission-matching", "trigger": "long command with wildcard-heavy rule or condition"},
    },
    {
        "id": "entry_2_1_332_hook_block_failure_turn_large_log_truncation",
        "class": "HookEvent",
        "label": "Hook block or failure with large log: turn/after-compaction log text shortened around 50,000 characters",
        "summary": "Official changelog fix: a hook blocking or failing during a turn, or after /compact, could freeze and overflow context with a very large log; text over about 50,000 characters is now shortened. The boundary concerns retained hook failure diagnostic size, not hook command internals.",
        "sources": [CHANGELOG],
        "anchor": "hook_cadence_toolcall",
        "relation": "constrained_by",
        "note": "Mounted on tool-call hook cadence; records public log-size truncation after hook block or failure.",
        "attributes": {"area": "hook-log-boundary", "truncation_threshold_chars": 50000, "trigger_points": ["turn", "after /compact"]},
    },
    {
        "id": "entry_2_1_332_local_mcp_server_stdout_flood_terminal_freeze",
        "class": "Capability",
        "label": "Local MCP server flooded standard output: terminal freeze and ignored Ctrl+C fixed",
        "summary": "Official changelog fix: a local MCP server flooding its standard output could freeze the terminal and ignore Ctrl+C. This records the public local MCP transport failure boundary; server process internals and protocol packet layout are not inferred.",
        "sources": [CHANGELOG],
        "anchor": "mcp_transport_http_sse_ws",
        "relation": "integrates_with",
        "note": "Mounted on existing MCP transport anchor alongside recorded remote SSE behavior; local stdout flood remains a separate transport condition.",
        "attributes": {"area": "mcp-stdio-stdout", "failure": "unbounded local server standard-output flood"},
    },
    {
        "id": "entry_2_1_332_piped_at_long_unbroken_string_freeze",
        "class": "Session",
        "label": "Prompt or piped input with an @ followed by a very long unbroken string: long-freeze condition fixed",
        "summary": "Official changelog fix: a prompt or piped input holding an @ followed by a very long unbroken string, such as minified CSS with an embedded font, caused a long freeze. The entry records the public mention/input shape that exceeded parsing behavior; no internal parser structure is modeled.",
        "sources": [CHANGELOG],
        "anchor": "session_transcript",
        "relation": "depends_on",
        "note": "Mounted on the local session transcript anchor as an input-loading regression boundary.",
        "attributes": {"area": "mention-input-parsing", "example_shape": "@ + very long unbroken string"},
    },
    {
        "id": "entry_2_1_332_remote_control_dialog_mcp_question_running_status",
        "class": "Session",
        "label": "Remote Control session waiting on a dialog or MCP question no longer shown as running in Desktop, VS Code or Agent SDK",
        "summary": "Official changelog fix: Remote Control could show a session as running in the desktop app, VS Code or Agent SDK while it waited on a dialog or an MCP server question. The entry records the cross-client status boundary between active processing and awaiting user/tool input.",
        "sources": [CHANGELOG],
        "anchor": "chan_remote_control",
        "relation": "integrates_with",
        "note": "Mounted on Remote Control channel anchor; applies to Desktop, VS Code and Agent SDK presentation.",
        "attributes": {"area": "remote-control-status", "waiting_states": ["permission or confirmation dialog", "MCP server question"]},
    },
    {
        "id": "entry_2_1_332_usage_limit_already_reset_remote_ide_sdk_report",
        "class": "Session",
        "label": "Usage limit reset no longer reported as reached to Remote Control, IDE and SDK clients",
        "summary": "Official changelog fix: after a usage limit had already reset, Remote Control, IDE and SDK clients could still report it as reached. This records the public limit-state synchronization boundary across clients; account billing internals are not modeled.",
        "sources": [CHANGELOG],
        "anchor": "chan_remote_control",
        "relation": "constrained_by",
        "note": "Mounted on Remote Control anchor; clients covered are Remote Control, IDE and SDK.",
        "attributes": {"area": "usage-limit-state", "clients": ["Remote Control", "IDE", "Agent SDK"]},
    },
    {
        "id": "entry_2_1_332_worktree_resume_rules_files_not_resent",
        "class": "MemoryFile",
        "label": "CLAUDE.md and rules files sent only once after EnterWorktree or resume under .claude/worktrees",
        "summary": "Official changelog fix: CLAUDE.md and rules files were sent to the model a second time in most cases after a session moved into a worktree under .claude/worktrees with EnterWorktree, or resumed there. The entry records memory/rules-file injection dedup boundary across worktree transitions.",
        "sources": [CHANGELOG],
        "anchor": "tool_enter_worktree",
        "relation": "integrates_with",
        "note": "Mounted on EnterWorktree tool anchor; applies to moving into and resuming a .claude/worktrees worktree.",
        "attributes": {"area": "worktree-memory-injection", "worktree_directory": ".claude/worktrees"},
    },
    {
        "id": "entry_2_1_332_declined_permission_tool_call_not_done_summary",
        "class": "Session",
        "label": "Tool calls that never ran after a declined permission prompt are not counted as done in claude.ai summary",
        "summary": "Official changelog fix: after declining a permission prompt in a session that had restarted, tool calls that never ran were counted as done in a claude.ai chat summary line. This records the permission-decline versus executed-tool accounting boundary.",
        "sources": [CHANGELOG],
        "anchor": "session_transcript",
        "relation": "constrained_by",
        "note": "Mounted on transcript anchor; distinguishes declined and unexecuted calls from completed tool results.",
        "attributes": {"area": "permission-result-accounting", "surface": "claude.ai chat summary line"},
    },
    {
        "id": "entry_2_1_332_bash_symlink_unchanged_diff_editing",
        "class": "Tool",
        "label": "Bash edit diff no longer shows an unchanged symlink as edited after reading through it",
        "summary": "Official changelog Linux fix: after Claude read a file through an unchanged symlink, the Bash edit diff showed the symlink as edited. The entry records public filesystem-link diff boundary; Git index internals are not modeled.",
        "sources": [CHANGELOG],
        "anchor": "tool_glob",
        "relation": "integrates_with",
        "note": "Mounted on file-search/tool filesystem anchor as a Bash diff regression boundary.",
        "attributes": {"area": "filesystem-symlink-diff", "platform": "Linux"},
    },
    {
        "id": "entry_2_1_332_stats_large_damaged_transcript_input_lag_freeze",
        "class": "Session",
        "label": "/stats lag and transcript-keyboard freeze fixed for transcripts holding many damaged lines",
        "summary": "Official changelog fix: resuming a session and /stats could freeze for seconds when a transcript held many damaged lines; keys also lagged while /stats read large transcripts, and debug logging with a language server flooding stderr worsened the lag. The entry records transcript corruption and diagnostic-volume performance boundary.",
        "sources": [CHANGELOG],
        "anchor": "session_transcript",
        "relation": "constrained_by",
        "note": "Mounted on transcript anchor; covers resume, /stats reading and large diagnostic output as public performance conditions.",
        "attributes": {"area": "transcript-performance", "slow_operations": ["session resume", "/stats read", "key handling under large transcript"]},
    },
    {
        "id": "entry_2_1_332_fallback_model_family_name_dropped_available_list",
        "class": "ModelService",
        "label": "Family name in --fallback-model retained when availableModels allows only an older version",
        "summary": "Official changelog fix: a family name such as sonnet in --fallback-model was dropped when availableModels allowed only an older version of that family. This records fallback model alias and allow-list resolution boundary; hosted deployment topology remains outside the entry.",
        "sources": [CHANGELOG],
        "anchor": "entry_2_1_332_unavailable_model_fallback_selection_rule",
        "relation": "integrates_with",
        "note": "Mounted on existing unavailable-model fallback rule anchor.",
        "attributes": {"area": "fallback-model-resolution", "cli_flag": "--fallback-model", "policy_input": "availableModels allow-list"},
    },
    {
        "id": "entry_2_1_332_cloud_default_model_refused_non_enforced_list",
        "class": "Session",
        "label": "Cloud session failing when gateway refused default model and non-enforced availableModels named neither it nor an older model",
        "summary": "Official changelog fix: a session could fail when the cloud refused its default model and an availableModels list that was not enforced named neither that model nor an older model. This records cloud model-selection failure boundary between enforced and non-enforced lists.",
        "sources": [CHANGELOG],
        "anchor": "feat_third_party_provider",
        "relation": "depends_on",
        "note": "Mounted on third-party provider capability anchor as a cloud model refusal regression.",
        "attributes": {"area": "cloud-model-selection", "list_mode": "non-enforced availableModels"},
    },
    {
        "id": "entry_2_1_332_enforced_older_model_list_platform_step_down",
        "class": "ModelService",
        "label": "Enforced older-model list on Agent Platform and Foundry steps down to next listed family model when first is refused",
        "summary": "Official changelog fix: an enforced list of older models failed on Google Cloud Agent Platform and Foundry when the first model was refused; it now steps down to the next model in that family when listed newest first. This records provider-side allow-list step-down order boundary.",
        "sources": [CHANGELOG],
        "anchor": "doc_deployment_gcp_agent_platform",
        "relation": "integrates_with",
        "note": "Mounted on GCP Agent Platform deployment anchor; behavior also applies to Foundry per changelog wording.",
        "attributes": {"area": "provider-model-step-down", "platforms": ["Google Cloud Agent Platform", "Microsoft Foundry"], "order": "newest first"},
    },
    {
        "id": "entry_2_1_332_upgrade_offer_omitted_model_admin_available_list",
        "class": "ModelService",
        "label": "Bedrock and Vertex startup model upgrade offer no longer names a model omitted by the availableModels list",
        "summary": "Official changelog fix: the start-up model upgrade offer on Bedrock and Google Cloud Agent Platform named a model left out by the account's availableModels list. This records advertised-model availability boundary against the administrator list.",
        "sources": [CHANGELOG],
        "anchor": "provider_mantle",
        "relation": "constrained_by",
        "note": "Mounted on provider/Mantle anchor; Bedrock and Vertex offer availability is governed by availableModels.",
        "attributes": {"area": "model-upgrade-offer", "providers": ["Amazon Bedrock", "Google Cloud Agent Platform"]},
    },
    {
        "id": "entry_2_1_332_bedrock_subagent_model_profile_parent_region",
        "class": "ModelService",
        "label": "Bedrock sub-agents use the model's own profile outside the parent region when account lists no parent-region profile",
        "summary": "Official changelog fix: Bedrock sub-agents failed when the account listed no profile for their model in the parent's region; they now use the model's own profile, which can be outside that region. The entry records sub-agent credential/region profile fallback boundary, not AWS IAM internals.",
        "sources": [CHANGELOG],
        "anchor": "provider_mantle",
        "relation": "depends_on",
        "note": "Mounted on Bedrock provider anchor; applies to sub-agent model profile region selection.",
        "attributes": {"area": "bedrock-subagent-profile", "fallback": "model's own profile may be outside parent session region"},
    },
    {
        "id": "entry_2_1_332_foundry_blocked_alias_version_newest_allowed",
        "class": "ModelService",
        "label": "Foundry session uses newest allowed version under built-in or mapped name when admin list blocks the version sonnet, opus or haiku points to",
        "summary": "Official changelog fix: Foundry sessions could leave a model family when an administrator's list blocked the version to which the sonnet, opus or haiku alias points; they now use its newest allowed version under a built-in or mapped name. This records alias-to-allowed-version resolution boundary.",
        "sources": [CHANGELOG],
        "anchor": "doc_deployment_microsoft_foundry_azure",
        "relation": "constrained_by",
        "note": "Mounted on Microsoft Foundry deployment anchor; aliases covered are sonnet, opus and haiku.",
        "attributes": {"area": "foundry-alias-resolution", "blocked_target": "version pointed to by sonnet/opus/haiku alias"},
    },
    {
        "id": "entry_2_1_332_bedrock_mantle_sonnet_alias_not_haiku",
        "class": "ModelService",
        "label": "Bedrock Mantle sonnet alias resolves to Sonnet 5, not Haiku 4.5; account without Sonnet 5 gets an explicit enablement error",
        "summary": "Official changelog fix: the sonnet alias on Bedrock Mantle resolved to Haiku 4.5; it now means Sonnet 5 rather than Sonnet 5.5, and an account without Sonnet 5 receives an error so the model can be enabled first. This records provider alias mapping and missing-model error boundary.",
        "sources": [CHANGELOG],
        "anchor": "provider_mantle",
        "relation": "integrates_with",
        "note": "Mounted on Mantle provider anchor; alias mapping and error condition are official changelog facts.",
        "attributes": {"area": "bedrock-mantle-alias", "alias": "sonnet", "resolved_model": "Sonnet 5"},
    },
    {
        "id": "entry_2_1_332_windows_company_pc_short_no_output_start_exit",
        "class": "Session",
        "label": "Windows company PC startup exiting with no output stability fix",
        "summary": "Official changelog Windows improvement: Claude Code could exit with no output shortly after start on some company PCs; stability was improved. The entry records this public startup regression class; machine policy internals are not inferred.",
        "sources": [CHANGELOG],
        "anchor": "claude_code_cli",
        "relation": "integrates_with",
        "note": "Mounted on CLI product anchor as a Windows startup stability boundary.",
        "attributes": {"area": "windows-startup-stability", "platform": "Windows", "observed_symptom": "shortly after start, exit with no output"},
    },
    {
        "id": "entry_2_1_332_install_github_app_esc_back_workflow_tick",
        "class": "Tool",
        "label": "/install-github-app no longer ticks a workflow again after going back with Esc",
        "summary": "Official changelog fix: /install-github-app ticked a workflow again after the user went back with Esc. This records the GitHub App installation wizard navigation-state boundary; repository permissions and Actions internals remain outside the entry.",
        "sources": [CHANGELOG],
        "anchor": "tool_plugin_skill",
        "relation": "integrates_with",
        "note": "Mounted on existing command/tool capability anchor for the install-github-app wizard.",
        "attributes": {"area": "github-app-install-wizard", "command": "/install-github-app", "navigation_key": "Esc"},
    },
    {
        "id": "entry_2_1_332_nonstreaming_retry_broken_response_api_error",
        "class": "Capability",
        "label": "Broken or interrupted non-streaming retry no longer surfaces raw JSON Parse error or aborted-operation API text",
        "summary": "Official changelog fix: a broken response or interruption during the non-streaming retry produced raw \"JSON Parse error\" and \"The operation was aborted.\" API errors. The entry records API retry failure-presentation boundary; retry policy internals are not modeled.",
        "sources": [CHANGELOG],
        "anchor": "feat_third_party_provider",
        "relation": "constrained_by",
        "note": "Mounted on provider capability anchor as a non-streaming retry error boundary.",
        "attributes": {"area": "api-retry-error-presentation", "retry_mode": "non-streaming"},
    },
    {
        "id": "entry_2_1_332_escape_stops_macOS_computer_use_popup",
        "class": "PermissionBoundary",
        "label": "Esc means computer-use stop instead of reaching an allowed app popup when Claude Code or allowed app window is front on macOS",
        "summary": "Official changelog macOS fix: Esc did not stop computer use between actions when the Claude Code window or an app the user allowed was in front; an Esc intended for that app's popup now stops computer use first. This records the keyboard stop boundary for computer-use actions.",
        "sources": [CHANGELOG],
        "anchor": "entry_2_1_332_computer_use_screen_recording_permission_resume",
        "relation": "constrained_by",
        "note": "Mounted on existing macOS computer-use permission boundary anchor.",
        "attributes": {"area": "macos-computer-use-keyboard", "stop_key": "Esc"},
    },
    {
        "id": "entry_2_1_332_helper_command_timeout_hang",
        "class": "SecurityBoundary",
        "label": "Helper command such as an API key helper running past its time limit no longer causes a rare hang",
        "summary": "Official changelog fix: a rare hang occurred when a helper command, such as an API key helper, ran past its time limit. The entry records helper subprocess timeout boundary; credential values, helper script source and key material are excluded.",
        "sources": [CHANGELOG],
        "anchor": "cli_cmd_auth_login",
        "relation": "constrained_by",
        "note": "Mounted on auth login CLI anchor; helper examples are public changelog wording only.",
        "attributes": {"area": "helper-command-timeout", "examples": ["API key helper"]},
    },
    {
        "id": "entry_2_1_332_fullscreen_footer_selected_text_hint_label",
        "class": "HookEvent",
        "label": "PromptHint hook hint omits selected-text hint when fullscreen footer has a right-hand label",
        "summary": "Official changelog change: the hint received by a mod's PromptHint hook leaves out the hint for selected text when the fullscreen footer has a label on its right. This records hook input-content visibility boundary; mod rendering internals are not modeled.",
        "sources": [CHANGELOG],
        "anchor": "hook_lifecycle",
        "relation": "integrates_with",
        "note": "Mounted on Hooks lifecycle anchor as a PromptHint input-shape boundary.",
        "attributes": {"area": "prompthint-hook-input", "condition": "fullscreen footer right-hand label present"},
    },
    {
        "id": "entry_2_1_332_pretooluse_ask_reason_terminal_file_tools",
        "class": "HookEvent",
        "label": "PreToolUse hook ask reason now shown on terminal Read, Grep, Glob, Edit and Write permission prompts",
        "summary": "Official changelog fix: a PreToolUse hook's reason for asking was not shown on terminal Read, Grep, Glob, Edit and Write prompts. The entry records hook decision-reason visibility on those file-tool permission prompts.",
        "sources": [CHANGELOG],
        "anchor": "hook_cadence_toolcall",
        "relation": "exposes",
        "note": "Mounted on tool-call hook cadence; exposed reason appears in terminal file-tool permission prompts.",
        "attributes": {"area": "pretooluse-reason-visibility", "terminal_tools": ["Read", "Grep", "Glob", "Edit", "Write"]},
    },
    {
        "id": "entry_2_1_332_plugin_cache_temp_folders_copied_into_place",
        "class": "Plugin",
        "label": "temp_* folders no longer pile up in ~/.claude/plugins/cache after a downloaded plugin cannot be copied into place",
        "summary": "Official changelog fix: temporary folders prefixed temp_* accumulated in ~/.claude/plugins/cache when a downloaded plugin could not be copied into place. The entry records plugin installation cache cleanup boundary; filesystem copy internals are not modeled.",
        "sources": [CHANGELOG],
        "anchor": "entry_2_1_332_plugin_marketplace_windows_file_lock_retry",
        "relation": "depends_on",
        "note": "Mounted on existing plugin marketplace Windows file-lock improvement anchor.",
        "attributes": {"area": "plugin-install-cache", "cache_directory": "~/.claude/plugins/cache", "temporary_prefix": "temp_*"},
    },
    {
        "id": "entry_2_1_332_effort_flag_environment_same_level_ignored",
        "class": "Capability",
        "label": "--effort ignored at interactive session start with --environment when CLAUDE_CODE_EFFORT_LEVEL already sets the same level",
        "summary": "Official changelog fix: --effort was ignored when starting an interactive session with --environment while CLAUDE_CODE_EFFORT_LEVEL was set to the same level. This records CLI flag versus environment-variable effort resolution boundary.",
        "sources": [CHANGELOG],
        "anchor": "entry_2_1_332_model_switch_preserves_saved_effort",
        "relation": "depends_on",
        "note": "Mounted on existing effort-preservation entry; covers interactive --environment startup only.",
        "attributes": {"area": "effort-resolution", "cli_flag": "--effort", "environment_variable": "CLAUDE_CODE_EFFORT_LEVEL", "condition": "same level"},
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}
    added_i = added_r = 0

    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor: {entry['anchor']}")
        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "official-public-docs-derived",
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": entry.get("attributes", {}),
        }
        instances[entry["id"]] = inst
        added_i += 1

        type_key = (f"class:{entry['class']}", "instance_of", entry["id"])
        if type_key not in relations:
            data["relations"].append({
                "source_id": f"class:{entry['class']}",
                "source_label": entry["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": entry["id"],
                "target_label": inst["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })
            relations.add(type_key)
            added_r += 1

        rel_key = (entry["id"], entry["relation"], entry["anchor"])
        if rel_key not in relations:
            data["relations"].append({
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": relation_labels[entry["relation"]],
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            })
            relations.add(rel_key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
