#!/usr/bin/env python3
"""Phase 10 round 30: merge verified official MCP environment, roots, mode and limit concepts."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

SRC_MCP = "https://code.claude.com/docs/en/mcp.md"
SRC_ENV = "https://code.claude.com/docs/en/env-vars.md"
SRC_SUBAGENTS = "https://code.claude.com/docs/en/sub-agents.md"
SRC_SCHEDULED = "https://code.claude.com/docs/en/scheduled-tasks.md"
SRC_ARTIFACTS = "https://code.claude.com/docs/en/artifacts.md"
SRC_ADVISOR = "https://code.claude.com/docs/en/advisor.md"
SRC_AGENT_VIEW = "https://code.claude.com/docs/en/agent-view.md"
SRC_HEADLESS = "https://code.claude.com/docs/en/headless.md"

instances = [
    {
        "id": "env_mcp_allowlist_environment",
        "class": "Capability",
        "label": "CLAUDE_CODE_MCP_ALLOWLIST_ENV: restrict stdio MCP server startup environment",
        "license_status": "official-doc-derived",
        "summary": "Official env-vars documentation: set this to 1 so a stdio MCP server starts with only a safe baseline environment plus the server's configured env, instead of inheriting the caller's full shell environment. This records the environment isolation boundary; it does not describe credential values or internal server process layout.",
        "sources": [SRC_ENV],
        "attributes": {"variable": "CLAUDE_CODE_MCP_ALLOWLIST_ENV", "area": "mcp-server-environment-isolation"},
    },
    {
        "id": "env_mcp_auto_background_ms",
        "class": "Capability",
        "label": "CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS: threshold before a slow MCP tool call backgrounds",
        "license_status": "official-doc-derived",
        "summary": "Official env-vars and MCP documentation: this millisecond threshold (default 120000, two minutes) decides when a still-running MCP tool call moves to a background task. Zero disables automatic backgrounding; in an interactive terminal it also makes Claude wait for MCP tasks. Requires Claude Code v2.1.212 or later.",
        "sources": [SRC_ENV, SRC_MCP],
        "attributes": {"variable": "CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS", "default_ms": 120000, "minimum_version": "2.1.212"},
    },
    {
        "id": "env_mcp_disable_task_background",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND: keep an interactive session waiting for an MCP task",
        "license_status": "official-doc-derived",
        "summary": "Official env-vars and MCP documentation: set this to 1 so an interactive terminal session waits for an MCP task result. When automatic backgrounding remains on, the call still moves to the background after the two-minute default; the backgrounded call is a plain background call and does not survive exiting the session. Requires Claude Code v2.1.304 or later.",
        "sources": [SRC_ENV, SRC_MCP],
        "attributes": {"variable": "CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND", "minimum_version": "2.1.304"},
    },
    {
        "id": "env_mcp_tool_idle_timeout",
        "class": "Capability",
        "label": "CLAUDE_CODE_MCP_TOOL_IDLE_TIMEOUT: idle-no-progress abort window for MCP tool calls",
        "license_status": "official-doc-derived",
        "summary": "Official env-vars documentation: an MCP tool call aborts after this idle timeout if the server sends no response and no progress notification. It overrides per-transport idle defaults; zero disables the check, values below 1000 are raised to one second, and the effective overall MCP_TOOL_TIMEOUT caps it. It does not apply to IDE servers or SDK in-process servers. Requires Claude Code v2.1.187 or later.",
        "sources": [SRC_ENV],
        "attributes": {"variable": "CLAUDE_CODE_MCP_TOOL_IDLE_TIMEOUT", "area": "mcp-tool-call-idle-timeout", "exclusions": ["IDE servers", "SDK in-process servers"]},
    },
    {
        "id": "doc_mcp_project_dir_server_environment",
        "class": "Protocol",
        "label": "CLAUDE_PROJECT_DIR: stable project root passed in the spawned MCP server environment",
        "license_status": "official-doc-derived",
        "summary": "Official MCP documentation: Claude Code sets CLAUDE_PROJECT_DIR in the spawned server's environment to the project root. The directory stays stable when working directories are added or removed mid-session; the variable belongs to the server process environment, not to Claude Code's own environment.",
        "sources": [SRC_MCP],
        "attributes": {"concept": "MCP server project-root environment variable", "boundary": "project root does not follow mid-session working-directory changes"},
    },
    {
        "id": "doc_mcp_roots_list_changed_notification",
        "class": "Protocol",
        "label": "notifications/roots/list_changed: MCP roots working-directory change notification",
        "license_status": "official-doc-derived",
        "summary": "Official MCP documentation: Claude Code serves roots/list with the launch directory and every additional granted working directory, then sends notifications/roots/list_changed when that set changes. This root list is served outside the cloud; cloud sessions and supported claude.ai chats must not depend on it.",
        "sources": [SRC_MCP],
        "attributes": {"method": "notifications/roots/list_changed", "boundary": "roots/list is unavailable in cloud sessions and claude.ai chats"},
    },
    {
        "id": "env_subagent_max_spawn_depth",
        "class": "Capability",
        "label": "CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH: nested subagent layer limit below the main conversation",
        "license_status": "official-doc-derived",
        "summary": "Official env-vars and subagent documentation: this count limits subagent layers allowed below the main conversation; the default is 3, so a third-layer subagent cannot spawn further. Set 1 to turn nesting off. Only a positive whole number is accepted; other input is ignored and the limit can be adjusted but not removed. Requires Claude Code v2.1.217 or later.",
        "sources": [SRC_ENV, SRC_SUBAGENTS],
        "attributes": {"variable": "CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH", "default_depth": 3, "minimum_version": "2.1.217"},
    },
    {
        "id": "env_max_agentic_turns",
        "class": "Capability",
        "label": "CLAUDE_CODE_MAX_TURNS: cap agentic turns when no explicit turn limit is passed",
        "license_status": "official-doc-derived",
        "summary": "Official env-vars documentation: this variable caps the number of agentic turns when no explicit limit is supplied. It matches the --max-turns CLI flag; the flag takes precedence when both are set. A non-positive or non-integer value fails startup with an error instead of being treated as no cap.",
        "sources": [SRC_ENV],
        "attributes": {"variable": "CLAUDE_CODE_MAX_TURNS", "equivalent_cli_flag": "--max-turns", "precedence": "CLI flag over environment variable"},
    },
    {
        "id": "env_task_list_shared_session_id",
        "class": "Capability",
        "label": "CLAUDE_CODE_TASK_LIST_ID: shared task-list identifier across separate Claude Code instances",
        "license_status": "official-doc-derived",
        "summary": "Official env-vars documentation: set the same ID in multiple Claude Code instances to coordinate one shared task list. Coordination applies only in sessions that have the Task tools; the variable does not create a task tool in sessions where those tools are unavailable.",
        "sources": [SRC_ENV],
        "attributes": {"variable": "CLAUDE_CODE_TASK_LIST_ID", "required_tools": ["Task tools"]},
    },
    {
        "id": "env_disable_session_scoped_cron",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_CRON: disable session-scoped scheduled tasks and firing CronCreate tasks",
        "license_status": "official-doc-derived",
        "summary": "Official scheduled-task documentation through env-vars: set this to 1 to disable session-scoped scheduled tasks. The /loop skill and CronCreate become unavailable, and already-scheduled tasks stop firing, including a task already running mid-session.",
        "sources": [SRC_ENV, SRC_SCHEDULED],
        "attributes": {"variable": "CLAUDE_CODE_DISABLE_CRON", "disabled_surface": "session-scoped scheduled tasks"},
    },
    {
        "id": "env_disable_artifact_tool",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_ARTIFACT: environment-level switch that turns off the Artifact tool",
        "license_status": "official-doc-derived",
        "summary": "Official artifact and env-vars documentation: set this to 1 to turn off the Artifact tool, which publishes session output as a private web page on claude.ai. Once this environment switch is set, no settings file turns the tool back on; a settings-file alternative is enableArtifact=false, with the deprecated disableArtifact key also able to turn it off.",
        "sources": [SRC_ENV, SRC_ARTIFACTS],
        "attributes": {"variable": "CLAUDE_CODE_DISABLE_ARTIFACT", "settings_alternative": "enableArtifact=false"},
    },
    {
        "id": "env_disable_advisor_tool",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_ADVISOR_TOOL: environment switch disabling the advisor tool",
        "license_status": "official-doc-derived",
        "summary": "Official advisor and env-vars documentation: set this to 1 to disable the advisor tool. The /advisor command becomes unavailable, any configured advisorModel is ignored, and the --advisor flag is still accepted but has no effect, so existing scripts passing it continue without errors.",
        "sources": [SRC_ENV, SRC_ADVISOR],
        "attributes": {"variable": "CLAUDE_CODE_DISABLE_ADVISOR_TOOL", "ignored_configuration": ["advisorModel", "--advisor flag"]},
    },
    {
        "id": "env_disable_agent_view_sessions",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_AGENT_VIEW: environment switch for background agents and agent view",
        "license_status": "official-doc-derived",
        "summary": "Official agent-view and env-vars documentation: set this to 1 to turn off background agents and the agent view, including claude agents, --bg, /background, and the on-demand supervisor. It matches the disableAgentView setting; this records availability scope, not supervisor internals.",
        "sources": [SRC_ENV, SRC_AGENT_VIEW],
        "attributes": {"variable": "CLAUDE_CODE_DISABLE_AGENT_VIEW", "equivalent_setting": "disableAgentView"},
    },
    {
        "id": "env_safe_mode_troubleshooting_scope",
        "class": "SecurityBoundary",
        "label": "CLAUDE_CODE_SAFE_MODE: troubleshooting mode that skips non-managed customization surfaces",
        "license_status": "official-doc-derived",
        "summary": "Official env-vars documentation: safe mode starts without loading CLAUDE.md, skills, plugins, hooks, MCP servers, custom commands and agents, output styles, workflows, custom themes, keybindings, status line, file-suggestion commands, LSP servers, and auto memory, to troubleshoot a broken configuration. Managed policy still applies, including policy-configured hooks, status line, file suggestions, managed plugins, managed skills, managed CLAUDE.md, and policy-configured MCP servers. It matches --safe-mode, and directly spawned child processes inherit the variable.",
        "sources": [SRC_ENV],
        "attributes": {"variable": "CLAUDE_CODE_SAFE_MODE", "equivalent_cli_flag": "--safe-mode", "boundary": "managed policy configuration remains loaded in safe mode"},
    },
    {
        "id": "env_simple_minimal_tools_and_prompt",
        "class": "SecurityBoundary",
        "label": "CLAUDE_CODE_SIMPLE: minimal system prompt with Bash, file read, and file edit tools",
        "license_status": "official-doc-derived",
        "summary": "Official env-vars and headless documentation: set this to 1 to run with a minimal system prompt and only Bash, file read, and file edit tools. MCP tools supplied by --mcp-config remain available. OAuth tokens and keychain credentials are not read; for the Anthropic API, set ANTHROPIC_API_KEY or an apiKeyHelper in --settings. It matches the --bare headless mode.",
        "sources": [SRC_ENV, SRC_HEADLESS],
        "attributes": {"variable": "CLAUDE_CODE_SIMPLE", "equivalent_cli_flag": "--bare", "retained_tools": ["Bash", "file read", "file edit"], "excluded_credential_sources": ["OAuth tokens", "keychain credentials"]},
    },
]

relations = [
    ("mcp_protocol", "integrates_with", "env_mcp_allowlist_environment"),
    ("mcp_protocol", "integrates_with", "env_mcp_auto_background_ms"),
    ("mcp_protocol", "integrates_with", "env_mcp_disable_task_background"),
    ("mcp_protocol", "integrates_with", "env_mcp_tool_idle_timeout"),
    ("mcp_server_scope", "integrates_with", "doc_mcp_project_dir_server_environment"),
    ("mcp_roots_list", "integrates_with", "doc_mcp_roots_list_changed_notification"),
    ("cap_subagents", "integrates_with", "env_subagent_max_spawn_depth"),
    ("cap_subagents", "integrates_with", "env_max_agentic_turns"),
    ("team_task_list", "integrates_with", "env_task_list_shared_session_id"),
    ("sched_cloud", "integrates_with", "env_disable_session_scoped_cron"),
    ("setting_artifact_tool", "integrates_with", "env_disable_artifact_tool"),
    ("setting_advisor_model", "integrates_with", "env_disable_advisor_tool"),
    ("doc_setting_disable_agent_view", "integrates_with", "env_disable_agent_view_sessions"),
    ("doc_headless_bare_mode", "constrained_by", "env_safe_mode_troubleshooting_scope"),
    ("doc_headless_bare_mode", "constrained_by", "env_simple_minimal_tools_and_prompt"),
]

notes = {
    "env_mcp_allowlist_environment": "MCP anchor: stdio server startup environment isolation.",
    "env_mcp_auto_background_ms": "MCP anchor: slow-call automatic backgrounding threshold.",
    "env_mcp_disable_task_background": "MCP task anchor: keep interactive wait behavior under this switch.",
    "env_mcp_tool_idle_timeout": "MCP anchor: idle no-progress abort window and excluded server classes.",
    "doc_mcp_project_dir_server_environment": "MCP server scope anchor: stable project-root environment variable.",
    "doc_mcp_roots_list_changed_notification": "MCP roots anchor: root-list change notification and cloud availability boundary.",
    "env_subagent_max_spawn_depth": "Subagent anchor: nesting depth limit below the main conversation.",
    "env_max_agentic_turns": "Subagent/session anchor: agentic turn cap and CLI flag precedence.",
    "env_task_list_shared_session_id": "Task-list anchor: shared ID across separate instances with Task tools.",
    "env_disable_session_scoped_cron": "Scheduled-task anchor: session-scoped cron and task firing disable boundary.",
    "env_disable_artifact_tool": "Artifact anchor: environment-level tool disable switch versus settings alternative.",
    "env_disable_advisor_tool": "Advisor anchor: advisor tool disable and ignored configuration boundary.",
    "env_disable_agent_view_sessions": "Agent-view anchor: background-agent and supervisor availability switch.",
    "env_safe_mode_troubleshooting_scope": "Headless/security boundary: non-managed customization skipped; managed policy retained.",
    "env_simple_minimal_tools_and_prompt": "Headless/security boundary: minimal prompt and retained tool set, excluded credential sources.",
}


def main() -> None:
    disk = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    prev_inst = {item["id"]: item for item in disk.get("instances", [])}
    prev_rel = {
        (r["source_id"], r["relation"], r["target_id"]): r
        for r in disk.get("relations", []) if isinstance(r, dict)
    }

    added_instances = []
    for inst in instances:
        if inst["id"] in prev_inst:
            continue
        prev_inst[inst["id"]] = inst
        added_instances.append(inst)

    added_relations = []
    for source, relation, target in relations:
        key = (source, relation, target)
        if key in prev_rel:
            continue
        source_label = source.removeprefix("class:") if source.startswith("class:") else prev_inst[source]["label"]
        target_label = prev_inst[target]["label"]
        rel = {
            "source_id": source,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation,
            "target_id": target,
            "target_label": target_label,
            "channel_or_note": notes[target],
        }
        prev_rel[key] = rel
        added_relations.append(rel)

    disk["instances"] = list(prev_inst.values())
    disk["relations"] = list(prev_rel.values())
    ONTOLOGY.write_text(json.dumps(disk, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"added_instances={len(added_instances)} added_relations={len(added_relations)} "
        f"total_instances={len(disk['instances'])} total_relations={len(disk['relations'])}"
    )


if __name__ == "__main__":
    main()
