#!/usr/bin/env python3
"""10-minute phase round 27: add verified settings-reference and 2.1.332 changelog fixes."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_SETTINGS = "https://code.claude.com/docs/en/settings-reference"
DOC_CHANGELOG = "https://code.claude.com/docs/en/changelog"

NEW = [
    {
        "id": "setting_permissions_disable_bypass_permissions_mode",
        "class": "PermissionMode",
        "label": "permissions.disableBypassPermissionsMode: prevent entering bypassPermissions",
        "summary": "Official settings reference: this key prevents anyone from entering bypassPermissions mode. Claude Code rejects the --dangerously-skip-permissions flag and ignores an agent definition's permissionMode: bypassPermissions, so a subagent keeps the parent session's permission mode. It is typically delivered through managed settings for organizational policy.",
        "sources": [DOC_SETTINGS],
        "anchor": "perm_bypass",
        "relation": "constrained_by",
        "note": "Bypass-mode lock hangs on the existing bypass permission-mode anchor; source is the official settings reference.",
        "attributes": {"setting_key": "permissions.disableBypassPermissionsMode", "scope": "Any file", "typical_scope": "Managed settings"},
    },
    {
        "id": "setting_auto_continue_at_usage_limit",
        "class": "Capability",
        "label": "autoContinueAtUsageLimit: continue the open session after a usage-limit reset",
        "summary": "Official settings reference: after a claude.ai usage limit stops the session, this setting waits in the open session and continues the task automatically after the reset. It is read from user settings, --settings, and managed settings; a project or local settings file that sets it turns the feature off when none of those sources set the key. Requires Claude Code v2.1.234 or later.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_goal_retry_pause_error_boundary",
        "relation": "integrates_with",
        "note": "Usage-limit auto-continue hangs on the existing retry-versus-pause session boundary anchor.",
        "attributes": {"setting_key": "autoContinueAtUsageLimit", "minimum_version": "2.1.234"},
    },
    {
        "id": "setting_strict_plugin_only_customization_skills",
        "class": "SecurityBoundary",
        "label": "strictPluginOnlyCustomization.skills: lock the skills customization surface",
        "summary": "Official settings reference: locking the skills surface stops loading skills from ~/.claude/skills/ and .claude/skills/, custom commands from the matching user and project commands directories, skills and commands under --add-dir directories, and skills synced from the claude.ai account. Bundled skills, managed-policy skills, and non-skills-directory plugin skills remain allowed.",
        "sources": [DOC_SETTINGS],
        "anchor": "setting_strict_plugin_only_customization",
        "relation": "constrained_by",
        "note": "Skills-surface lock hangs on the existing strictPluginOnlyCustomization anchor.",
        "attributes": {"setting_key": "strictPluginOnlyCustomization.skills", "scope": "Managed"},
    },
    {
        "id": "setting_strict_plugin_only_customization_agents",
        "class": "SecurityBoundary",
        "label": "strictPluginOnlyCustomization.agents: lock the agents customization surface",
        "summary": "Official settings reference: locking the agents surface stops loading agents from ~/.claude/agents/, .claude/agents/, and --add-dir directories. Built-in agents, agents in the managed policy directory, and agents from plugins other than skills-directory plugins remain allowed.",
        "sources": [DOC_SETTINGS],
        "anchor": "setting_strict_plugin_only_customization",
        "relation": "constrained_by",
        "note": "Agents-surface lock hangs on the existing strictPluginOnlyCustomization anchor.",
        "attributes": {"setting_key": "strictPluginOnlyCustomization.agents", "scope": "Managed"},
    },
    {
        "id": "setting_strict_plugin_only_customization_hooks",
        "class": "SecurityBoundary",
        "label": "strictPluginOnlyCustomization.hooks: lock the hooks customization surface",
        "summary": "Official settings reference: locking the hooks surface stops hooks from user, project, and local settings.json files and frontmatter hooks in skills, custom commands, and agents that the matching skills or agents lock would block. Managed-setting hooks and hooks from non-skills-directory plugins remain allowed.",
        "sources": [DOC_SETTINGS],
        "anchor": "setting_strict_plugin_only_customization",
        "relation": "constrained_by",
        "note": "Hooks-surface lock hangs on the existing strictPluginOnlyCustomization anchor.",
        "attributes": {"setting_key": "strictPluginOnlyCustomization.hooks", "scope": "Managed"},
    },
    {
        "id": "setting_strict_plugin_only_customization_mcp",
        "class": "SecurityBoundary",
        "label": "strictPluginOnlyCustomization.mcp: lock the MCP customization surface",
        "summary": "Official settings reference: locking the MCP surface stops loading MCP servers from ~/.claude.json and .mcp.json. Managed-mcp.json servers, servers listed in managedMcpServers, and MCP servers from non-skills-directory plugins remain allowed.",
        "sources": [DOC_SETTINGS],
        "anchor": "setting_strict_plugin_only_customization",
        "relation": "constrained_by",
        "note": "MCP-surface lock hangs on the existing strictPluginOnlyCustomization anchor.",
        "attributes": {"setting_key": "strictPluginOnlyCustomization.mcp", "scope": "Managed"},
    },
    {
        "id": "setting_enforce_anthropic_sign_in",
        "class": "PermissionBoundary",
        "label": "enforceAnthropicSignIn: require claude.ai or Enterprise Admin Console sign-in",
        "summary": "Official settings reference: this key requires a claude.ai login on Anthropic's API or an Enterprise Admin Console sign-in. An Admin Console sign-in counts only when forceLoginOrgUUID names the organization and no policyHelper is configured. The key also stops Claude Desktop sessions running on a cloud provider or gateway; the managed-settings documentation describes the enforcement boundary. Requires Claude Code v2.1.329 or later.",
        "sources": [DOC_SETTINGS],
        "anchor": "setting_force_login_method",
        "relation": "constrained_by",
        "note": "Sign-in enforcement hangs on the existing login-method permission boundary anchor.",
        "attributes": {"setting_key": "enforceAnthropicSignIn", "minimum_version": "2.1.329"},
    },
    {
        "id": "setting_policy_helper_path",
        "class": "PermissionBoundary",
        "label": "policyHelper.path: normalized absolute path of the helper executable",
        "summary": "Official settings reference: policyHelper.path names the helper executable Claude Code runs. It is a normalized absolute path without . or .. segments; on Windows it must be a drive-letter or UNC path ending in .exe. The scope is managed, read from the macOS plist, Windows HKLM registry, or managed settings file where policyHelper is read.",
        "sources": [DOC_SETTINGS],
        "anchor": "setting_policy_helper_executable",
        "relation": "constrained_by",
        "note": "Helper executable path hangs on the existing policyHelper anchor.",
        "attributes": {"setting_key": "policyHelper.path", "scope": "Managed", "windows_extension": ".exe"},
    },
    {
        "id": "entry_2_1_332_compaction_summary_output_limit_three_cutoff",
        "class": "Session",
        "label": "2.1.332 compaction summary: after three cut-off replies, the retry asks for a shorter summary",
        "summary": "Official changelog 2.1.332: compaction no longer fails when a summary keeps running past the output limit. After three cut-off replies, the final attempt asks for a shorter summary. This records the transcript/compaction recovery boundary, not internal prompt construction.",
        "sources": [DOC_CHANGELOG],
        "anchor": "entry_2_1_332_compaction_summary_attribution_fix",
        "relation": "integrates_with",
        "note": "Compaction summary limit fix hangs on the existing compaction changelog anchor; source is the official changelog.",
        "attributes": {"release": "2.1.332", "kind": "bug-fix"},
    },
    {
        "id": "entry_2_1_332_language_server_stderr_debug_stats_lag",
        "class": "Session",
        "label": "2.1.332 /stats input lag: language server stderr flood under debug logging no longer delays keys",
        "summary": "Official changelog 2.1.332: keys no longer lag for seconds while /stats reads large session transcripts, including after the dialog closes, and with debug logging on while a language server floods stderr. This records the transcript-reading lag boundary; it does not expose language-server internals.",
        "sources": [DOC_CHANGELOG],
        "anchor": "entry_2_1_332_stats_large_damaged_transcript_input_lag_freeze",
        "relation": "constrained_by",
        "note": "Stats-transcript stderr lag fix hangs on the existing large-transcript lag changelog anchor.",
        "attributes": {"release": "2.1.332", "kind": "bug-fix"},
    },
    {
        "id": "entry_2_1_332_unread_subagent_report_background_ctrl_c",
        "class": "HookEvent",
        "label": "2.1.332 Ctrl+C exit: stopped background agent with an unread subagent report",
        "summary": "Official changelog 2.1.332: Ctrl+C at the prompt no longer starts a new turn, and a double Ctrl+C exits as expected, when a background agent it stopped had an unread subagent report. This records the prompt-stop event boundary around the stopped background agent.",
        "sources": [DOC_CHANGELOG],
        "anchor": "entry_2_1_332_hook_output_infinite_memory_freeze_fix",
        "relation": "constrained_by",
        "note": "Subagent-report Ctrl+C behavior hangs on the existing hook-event changelog anchor.",
        "attributes": {"release": "2.1.332", "kind": "bug-fix"},
    },
    {
        "id": "entry_2_1_332_remote_restart_local_mcp_session_id",
        "class": "Session",
        "label": "2.1.332 local MCP servers keep the session ID after a Remote Control process restart",
        "summary": "Official changelog 2.1.332: local MCP servers no longer see a new session ID after a Remote Control session's process restarts. This records the session-identity continuity boundary between the restarted session and its local MCP connections.",
        "sources": [DOC_CHANGELOG],
        "anchor": "doc_sdk_session_store_fork_id_remap",
        "relation": "integrates_with",
        "note": "Remote-restart MCP session-ID continuity hangs on the existing SessionStore identity anchor.",
        "attributes": {"release": "2.1.332", "kind": "bug-fix"},
    },
    {
        "id": "entry_2_1_332_idle_compaction_skipped_weekly_subscriber",
        "class": "Session",
        "label": "2.1.332 idle compaction no longer skipped for subscribers still under the weekly limit",
        "summary": "Official changelog 2.1.332: idle compaction is no longer skipped for subscribers who are still well under their weekly limit. This records the idle-compaction eligibility boundary against subscription usage limits.",
        "sources": [DOC_CHANGELOG],
        "anchor": "setting_idle_compaction",
        "relation": "integrates_with",
        "note": "Idle compaction subscription eligibility fix hangs on the existing idle-compaction anchor.",
        "attributes": {"release": "2.1.332", "kind": "bug-fix"},
    },
    {
        "id": "entry_2_1_332_plugin_not_cached_reload_plugins_target",
        "class": "Capability",
        "label": "2.1.332 plugin not-cached error points to /reload-plugins instead of /plugin",
        "summary": "Official changelog 2.1.332: the plugin not-cached error now points to /reload-plugins, the command that reloads plugins, instead of /plugin. This records the command-target correction for the plugin reload diagnostic.",
        "sources": [DOC_CHANGELOG],
        "anchor": "feat_plugin_live_reload",
        "relation": "integrates_with",
        "note": "Plugin reload diagnostic target hangs on the existing plugin live-reload capability anchor.",
        "attributes": {"release": "2.1.332", "kind": "bug-fix", "reload_command": "/reload-plugins"},
    },
    {
        "id": "entry_2_1_332_crash_kill_resumed_missing_last_messages",
        "class": "Session",
        "label": "2.1.332 resumed conversation keeps its last messages after crash or kill on third-party providers",
        "summary": "Official changelog 2.1.332: a resumed conversation no longer sometimes misses its last messages after a crash or kill on Bedrock, Google Cloud's Agent Platform, Foundry, and other third-party providers. This records the resume transcript completeness boundary across those provider runtimes.",
        "sources": [DOC_CHANGELOG],
        "anchor": "fix_code_mode_resume_last_reply_after_script_stop",
        "relation": "integrates_with",
        "note": "Crash/kill resume message completeness hangs on the existing resume-last-reply changelog anchor.",
        "attributes": {"release": "2.1.332", "kind": "bug-fix"},
    },
    {
        "id": "entry_2_1_332_runner_configure_git_hung_git_version_path",
        "class": "CIIntegration",
        "label": "2.1.332 runner --configure-git no longer reports a hung git --version as missing from PATH",
        "summary": "Official changelog 2.1.332: the self-hosted runner's --configure-git option no longer sometimes reports a hung git --version as a git executable that is not on PATH. This records the runner Git startup check boundary; it does not reproduce runner internal implementation details.",
        "sources": [DOC_CHANGELOG],
        "anchor": "fix_runner_resume_preserves_task_list",
        "relation": "integrates_with",
        "note": "Runner configure-git Git-version check hangs on the existing runner CIIntegration anchor.",
        "attributes": {"release": "2.1.332", "kind": "bug-fix", "runner_flag": "--configure-git"},
    },
    {
        "id": "entry_2_1_332_code_mode_stopped_command_wait_minutes",
        "class": "Tool",
        "label": "2.1.332 Code Mode no longer waits minutes on a command that had already stopped",
        "summary": "Official changelog 2.1.332: Code Mode no longer sometimes waits for minutes on a command that had already been stopped. This records the stopped-command wait boundary in the Code Mode tool flow.",
        "sources": [DOC_CHANGELOG],
        "anchor": "entry_2_1_332_install_github_app_esc_back_workflow_tick",
        "relation": "integrates_with",
        "note": "Stopped Code Mode command wait hangs on the existing Code Mode changelog tool anchor.",
        "attributes": {"release": "2.1.332", "kind": "bug-fix"},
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
        if entry["relation"] not in relation_labels:
            raise SystemExit(f"unknown relation: {entry['relation']}")

        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "official-doc-derived",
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
