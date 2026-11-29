#!/usr/bin/env python3
"""35-phase round 61: merge verified official documentation-surface increment."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

instances = [
    {
        "id": "doc_team_enabled_delegation_teammate_boundary",
        "class": "Session",
        "label": "Agent Teams enablement: experimental flag, ordinary delegation and teammate-launch boundary",
        "license_status": "official-public-docs-derived",
        "permissions": "Public enablement boundary; enabling agent teams does not bypass session, workspace, teammate or tool permissions.",
        "summary": "Official agent-teams documentation: teams are disabled by default and enabled through CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 in the shell or settings.json. While enabled, a subagent named by Claude launches as a teammate; team formation can occur without an explicit team request. Teammate spawning still requires an interactive session, so non-interactive headless runs do not create teammates under this documented boundary.",
        "sources": ["https://code.claude.com/docs/en/agent-teams"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-boundary", "page": "agent-teams"},
    },
    {
        "id": "doc_team_teammate_direct_message_surface",
        "class": "Surface",
        "label": "Agent Teams direct teammate messaging: independent session, panel selection and pane interaction",
        "license_status": "official-public-docs-derived",
        "permissions": "Public teammate interaction surface; direct messages to a teammate remain bounded by that teammate's session permissions and inherited project context.",
        "summary": "Official agent-teams documentation: each teammate is a full independent Claude Code session. In-process mode uses the agent panel's up/down selection, Enter to view the session and typed input to message it; x stops the selected teammate and Ctrl+T toggles the task list. Split-pane mode opens the teammate's own pane for direct interaction. While viewing an in-process teammate, plain text and skills route to that teammate, while built-in commands route to the lead session.",
        "sources": ["https://code.claude.com/docs/en/agent-teams"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "agent-teams"},
    },
    {
        "id": "doc_settings_mid_session_reload_boundary",
        "class": "PermissionBoundary",
        "label": "Settings reload: direct file edits apply to the running session; managed settings arrive outside ConfigChange hook",
        "license_status": "official-public-docs-derived",
        "permissions": "Public settings-loading boundary; reload does not expand file, command, network or credential permissions beyond the configured rule and session policy.",
        "summary": "Official settings documentation: Claude Code watches settings files and reloads most edits without a restart, including permissions, hooks and credential helpers such as apiKeyHelper. A settings file created mid-session loads when its folder existed at startup; for the project .claude/ folder, the file can load even when the folder is created in the same session. The reload covers user, project, local and managed settings. The ConfigChange hook runs for direct settings-file edits, not for managed settings delivered through MDM or the claude.ai console.",
        "sources": ["https://code.claude.com/docs/en/settings"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-boundary", "page": "settings"},
    },
    {
        "id": "doc_session_transcript_on_disk_path_layout",
        "class": "Session",
        "label": "Session transcript storage: JSONL project path, long-name truncation hash and version-internal entry format",
        "license_status": "official-public-docs-derived",
        "permissions": "Public transcript location boundary; local transcript access remains governed by filesystem permissions and the session's own record policy.",
        "summary": "Official sessions documentation stores transcripts as JSONL at ~/.claude/projects/<project>/<session-id>.jsonl; non-alphanumeric working-directory characters become hyphens. A converted project name over 200 characters is truncated to 200 characters plus a hash of the full path to stay within filesystem limits. Each line holds a message, tool use or result, a model request record, or metadata. The entry format is internal to Claude Code and can change between releases; scripts should use the documented session/script interface rather than parsing these files directly.",
        "sources": ["https://code.claude.com/docs/en/sessions"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-boundary", "page": "sessions"},
    },
    {
        "id": "doc_cli_command_surface_reference",
        "class": "Product",
        "label": "Claude Code CLI command surface: interactive prompt, headless query, pipe, continue, resume and update commands",
        "license_status": "official-public-docs-derived",
        "permissions": "Public CLI command reference; each invocation still applies the configured permission mode, workspace trust, directory access and authentication policy.",
        "summary": "Official CLI reference documents the command surface: claude starts an interactive session; claude \"query\" starts with an initial prompt; claude -p runs a query through the SDK and exits; piped content can feed claude -p; claude -c continues the most recent conversation in the current directory; claude -r resumes by session ID or name; claude update updates the installed CLI. This entry records the documented command surface only, not internal CLI process wiring.",
        "sources": ["https://code.claude.com/docs/en/cli-reference"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "cli-reference"},
    },
    {
        "id": "doc_cli_system_prompt_customization_flags",
        "class": "Capability",
        "label": "CLI system-prompt flags: replace, file replace, append, append-file and prompt snapshot control",
        "license_status": "official-public-docs-derived",
        "permissions": "Public prompt-customization boundary; system-prompt flags do not override permission rules, settings files or the configured model/provider policy.",
        "summary": "Official CLI reference provides five system-prompt flags for interactive and non-interactive modes: --system-prompt replaces the entire default prompt; --system-prompt-file replaces it with file contents; --append-system-prompt appends to the default prompt; --append-system-prompt-file appends file contents; --system-prompt-snapshot controls whether a conversation keeps the text it started with. The entry records these public flags and their prompt-scope boundary, not prompt composition internals.",
        "sources": ["https://code.claude.com/docs/en/cli-reference"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-boundary", "page": "cli-reference"},
    },
    {
        "id": "doc_tool_bash_separate_process_boundary",
        "class": "Tool",
        "label": "Bash tool: each command runs in a separate process; persistence follows documented cwd and environment rules",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Bash execution boundary; command process isolation does not relax shell, filesystem, network or sandbox permissions.",
        "summary": "Official tools-reference documentation states the Bash tool runs each command in a separate process. Working-directory and environment persistence are handled by the documented Bash persistence rules; this entry records the separate-process execution boundary and leaves command timeout, output limits, background commands and memory limits to their existing tool entries.",
        "sources": ["https://code.claude.com/docs/en/tools-reference"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-boundary", "page": "tools-reference"},
    },
    {
        "id": "doc_tool_monitor_watch_deadline_boundary",
        "class": "Tool",
        "label": "Monitor tool watch deadline: five-minute default, thirty-minute maximum and per-watch stop boundary",
        "license_status": "official-public-docs-derived",
        "permissions": "Public monitoring boundary; a Monitor watch observes configured sources but does not grant command, file or network access beyond the session policy.",
        "summary": "Official tools-reference documentation: Monitor watches a background source and reacts when it changes without pausing the conversation. Each watch has a deadline: five minutes by default and at most thirty minutes. The tool can tail logs, poll PR or CI status, watch directories, track long-running script output, or connect to a WebSocket feed; WebSocket message rules and binary-frame boundaries are recorded by existing Monitor WebSocket entries.",
        "sources": ["https://code.claude.com/docs/en/tools-reference"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-boundary", "page": "tools-reference"},
    },
    {
        "id": "doc_tool_lsp_inactive_without_code_intelligence_plugin",
        "class": "Tool",
        "label": "LSP tool activation: language-server code intelligence; inactive until a code-intelligence plugin and inactive in cloud sessions",
        "license_status": "official-public-docs-derived",
        "permissions": "Public LSP availability boundary; language-server navigation and diagnostics do not expand file or repository permissions beyond the session policy.",
        "summary": "Official tools-reference documentation: the LSP tool provides code intelligence from a running language server and reports type errors and warnings after file edits; it can navigate to definitions, references, type information, file symbols, workspace symbols, implementations and call hierarchies. Claude Code keeps the tool inactive until a code-intelligence plugin for the language is installed. In cloud sessions, plugin language servers are not started, so the LSP tool stays inactive there.",
        "sources": ["https://code.claude.com/docs/en/tools-reference"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-boundary", "page": "tools-reference"},
    },
    {
        "id": "doc_permission_agent_subagent_rule_scope",
        "class": "PermissionMode",
        "label": "Agent(AgentName) permission rule: named Explore, Plan or custom subagent control via deny rules or disallowedTools",
        "license_status": "official-public-docs-derived",
        "permissions": "Public subagent permission-rule boundary; Agent rules restrict which subagents may be used and do not alter the subagent's inherited tool, filesystem or session permissions.",
        "summary": "Official permissions documentation: Agent(Explore) matches the Explore subagent, Agent(Plan) matches Plan, and Agent(my-custom-agent) matches a custom subagent by name. Such rules are added to the permissions deny array or supplied through the --disallowedTools CLI flag to disable a specific agent. This entry records the documented agent-name rule scope; MCP tool rules and input-parameter matching remain separate permission entries.",
        "sources": ["https://code.claude.com/docs/en/permissions"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-boundary", "page": "permissions"},
    },
    {
        "id": "doc_workflow_scheduled_task_option_selection",
        "class": "Channel",
        "label": "Scheduled Claude workflows: cloud routine, desktop local task and GitHub Actions CI option boundary",
        "license_status": "official-public-docs-derived",
        "permissions": "Public scheduling boundary; scheduled execution retains the chosen surface's authentication, repository, local-file and secret-handling rules.",
        "summary": "Official common-workflows documentation selects a scheduler by where the task should run: cloud scheduled tasks are Anthropic-managed and can run even when the computer is off, triggered by schedule, API call or GitHub event and configured at claude.ai/code/routines; desktop scheduled tasks run on the user's machine through the desktop app for local files, tools or uncommitted changes; GitHub Actions run in the repository CI pipeline for repo-event-driven work. This entry records option placement and boundary only.",
        "sources": ["https://code.claude.com/docs/en/common-workflows"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "common-workflows"},
    },
    {
        "id": "doc_workflow_pipe_claude_noninteractive_scripting",
        "class": "Channel",
        "label": "Pipe Claude into scripts: non-interactive CLI input for CI, pre-commit hooks and batch processing",
        "license_status": "official-public-docs-derived",
        "permissions": "Public scripting boundary; piped non-interactive invocation still applies headless permission flags, approval policy and output-format rules.",
        "summary": "Official common-workflows documentation runs Claude non-interactively for CI, pre-commit hooks or batch processing, exemplified by piping recent git history to claude -p with a summarization prompt. The entry links this public pipe-and-script workflow to the documented non-interactive mode, output formats, permission flags and fan-out patterns; it does not model internal process spawn or headless transcript internals.",
        "sources": ["https://code.claude.com/docs/en/common-workflows"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "common-workflows"},
    },
]

relations = [
    ("doc_team_enabled_delegation_teammate_boundary", "integrates_with", "doc_team_teammate_direct_message_surface", "Team enablement boundary mounts the documented direct teammate session and panel/pane interaction surface."),
    ("doc_team_enabled_delegation_teammate_boundary", "constrained_by", "doc_team_hooks_quality_gates", "Enabled teammates still complete within the documented idle, task-created and task-completed quality-gate hook boundary."),
    ("doc_team_teammate_direct_message_surface", "exposes", "doc_team_task_assign_claim_dependency", "Direct teammate messaging surface references the shared task list, assignment and claim workflow."),
    ("doc_settings_mid_session_reload_boundary", "integrates_with", "doc_settings_broken_file_error_warning_modes", "Settings reload behavior links to the existing Error/Warning invalid-entry handling boundary."),
    ("doc_session_transcript_on_disk_path_layout", "depends_on", "session_transcript", "Transcript path and format boundary attaches to the existing local JSONL session transcript record."),
    ("doc_session_transcript_on_disk_path_layout", "integrates_with", "session_branch", "Stored transcript supports the existing branch/resume continuity path recorded for session branching."),
    ("doc_cli_command_surface_reference", "integrates_with", "claude_code_cli", "CLI command reference surface mounts to the existing Claude Code CLI product entry."),
    ("doc_cli_system_prompt_customization_flags", "integrates_with", "doc_cli_command_surface_reference", "System-prompt flags belong to the documented CLI command and flag surface."),
    ("doc_tool_bash_separate_process_boundary", "integrates_with", "tool_bash", "Bash separate-process execution boundary attaches to the existing Bash tool entry."),
    ("doc_tool_monitor_watch_deadline_boundary", "integrates_with", "tool_monitor", "Monitor watch deadline boundary attaches to the existing background monitoring tool."),
    ("doc_tool_lsp_inactive_without_code_intelligence_plugin", "integrates_with", "tool_lsp", "LSP activation and cloud-session inactivity boundary attaches to the existing LSP tool entry."),
    ("doc_permission_agent_subagent_rule_scope", "integrates_with", "doc_perm_agent_subagent_rule", "Agent-name rule scope links to the existing subagent permission-rule entry; no separate rule syntax is claimed."),
    ("doc_permission_agent_subagent_rule_scope", "constrained_by", "perm_param_match", "Agent rules sit alongside the documented top-level input-parameter matching boundary."),
    ("doc_workflow_scheduled_task_option_selection", "integrates_with", "doc_workflow_pipe_claude_noninteractive_scripting", "Scheduled and scripted CLI workflows share the non-interactive execution and session policy boundary."),
    ("doc_workflow_pipe_claude_noninteractive_scripting", "integrates_with", "claude_code_cli", "Piped non-interactive workflow attaches to the existing CLI command product entry."),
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
