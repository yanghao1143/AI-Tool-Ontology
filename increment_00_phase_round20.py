#!/usr/bin/env python3
"""Cron 17623624891394 round 20: append verified official agent-view, SDK and changelog concepts.

Rules:
- Re-read the latest JSON before writing; deduplicate by ID, label and relation triple.
- Every new instance attaches to an existing anchor; no orphaned ABox record.
- Official public documentation and changelog are the only sources for this round.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

AGENT_VIEW = "https://code.claude.com/docs/en/agent-view"
CUSTOM_TOOLS = "https://code.claude.com/docs/en/agent-sdk/custom-tools.md"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

NEW = [
    {
        "id": "doc_agent_view_supervisor_process_hosts",
        "class": "Capability",
        "label": "Supervisor process hosts each background session as its own Claude Code process",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: a supervisor background service starts the first time a session is backgrounded or agent view opens; every listed background session runs as its own Claude Code process under it. Working, paused-on-dialog or attached processes keep running; an unattached session that has finished its turn is stopped after about an hour to free resources, while the saved conversation remains on disk. The entry records this public process lifecycle boundary, not supervisor internals.",
        "sources": [AGENT_VIEW],
        "attributes": {
            "process_model": "one Claude Code process per background session",
            "idle_release": "unattached finished session stopped after about one hour",
            "persistence": "saved conversation remains on disk for later attach or reply",
        },
        "anchor": "doc_agent_view_shell_dispatch",
        "relation": "integrates_with",
        "note": "Supervisor process model anchored to existing shell dispatch entry.",
    },
    {
        "id": "doc_agent_view_state_storage_files",
        "class": "SecurityBoundary",
        "label": "Supervisor roster, daemon log, session state.json, scratch tmp directory and CLAUDE_JOB_DIR storage boundary",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: session state lives under the Claude Code config directory. daemon.log records the supervisor log; daemon/roster.json lists running background sessions for reconnect after restart; jobs/<id>/state.json holds the per-session state shown in agent view; jobs/<id>/tmp is the per-session scratch directory and is removed when the session is deleted. Each session exports CLAUDE_JOB_DIR to its jobs/<id> directory. These files are not a stable external interface; programmatic readers should use claude agents --json.",
        "sources": [AGENT_VIEW],
        "attributes": {
            "log": "~/.claude/daemon.log",
            "roster": "~/.claude/daemon/roster.json",
            "state": "~/.claude/jobs/<id>/state.json",
            "scratch": "~/.claude/jobs/<id>/tmp/",
            "job_dir_env": "CLAUDE_JOB_DIR",
            "stable_interface": "read session state through claude agents --json rather than parsing state files",
        },
        "anchor": "cli_cmd_daemon_status",
        "relation": "integrates_with",
        "note": "State storage layout anchored to existing daemon status diagnostic entry.",
    },
    {
        "id": "doc_agent_view_dispatch_prefixes",
        "class": "Capability",
        "label": "Dispatch prompt prefixes select subagent, repository, command, shell job or existing PR row",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: prompt prefixes control how a dispatch starts. A leading <agent-name> or @<agent-name> selects a custom subagent as the main agent; @<repo> targets a repository; /<command> suggests skills and commands; ! <command> starts a shell background job instead of a Claude session; #<number> or a pull/merge-request URL selects the existing session already working on that PR or MR. When the same @name matches a subagent and a sibling repository, the subagent wins.",
        "sources": [AGENT_VIEW],
        "attributes": {
            "subagent_prefixes": ["<agent-name> <prompt>", "@<agent-name>"],
            "repository_prefix": "@<repo>",
            "command_prefix": "/<command>",
            "shell_job_prefix": "! <command>",
            "existing_pr_match": "#<number> or pull/merge-request URL",
            "tie_break": "subagent wins over sibling repository on matching @name",
        },
        "anchor": "doc_agent_view_shell_dispatch",
        "relation": "integrates_with",
        "note": "Dispatch prefix grammar anchored to existing shell dispatch entry.",
    },
    {
        "id": "doc_agent_view_target_directory",
        "class": "Session",
        "label": "Repository, registered worktree, existing-session and grouped-row target directory selection",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: a new session runs in the directory agent view was opened from. Other targets are a child repository one level below the launch directory, registered git worktrees inside that repository's tree, any directory that already has a session in the list, a shell cd followed by claude --bg, or the selected row's directory when sessions are grouped by directory. Worktrees added outside the repository with git worktree add are not listed; a directory whose name contains a space is not listed.",
        "sources": [AGENT_VIEW],
        "attributes": {
            "default": "launch directory",
            "child_repository": "git repositories one level below the launch directory",
            "registered_worktrees": "registered live worktrees inside the repository tree, labeled by checked-out branch",
            "existing_session": "directory with a session already listed",
            "shell_background": "cd into directory, then run claude --bg",
            "grouped_rows": "group-by-directory dispatch sends the prompt to the selected row's directory",
            "exclusions": "worktrees added outside the repository and names containing spaces are not listed",
        },
        "anchor": "doc_agent_view_shell_dispatch",
        "relation": "integrates_with",
        "note": "Target directory selection anchored to existing shell dispatch entry.",
    },
    {
        "id": "doc_agent_view_background_work_carryover",
        "class": "Session",
        "label": "Background work carryover, relaunch-only dynamic workflow and stopping monitor boundary",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: when a session moves to the background, running background shell commands, backgrounded subagents and /loop scheduled tasks carry over with the session; a subagent carries over only when all work it started can move too. A running dynamic workflow continues only when Claude relaunches it in the background session; running monitors and shell commands started by a subagent stop with the process. A monitor already running stops when the session backgrounds; the Background this session dialog confirms before that stopping work.",
        "sources": [AGENT_VIEW],
        "attributes": {
            "carries_over": ["background shell commands", "backgrounded subagents", "/loop scheduled tasks"],
            "relaunch_only": "dynamic workflow continues only after Claude relaunches it",
            "stops_with_process": ["running monitors", "shell commands started by a subagent"],
            "confirmation": "Background this session? dialog lists stopped work and carryover tasks",
        },
        "anchor": "doc_agent_view_attach_session",
        "relation": "integrates_with",
        "note": "Background work carryover boundary anchored to existing attach-session entry.",
    },
    {
        "id": "doc_agent_view_launch_flags_carryover",
        "class": "SecurityBoundary",
        "label": "MCP, settings, setting sources, add-dir, plugin dir, fallback model and session-added directories carried into background",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: original launch configuration flags carry through to the backgrounded session, so its MCP servers, settings and fallback model remain in effect. Carried flags include --mcp-config, --strict-mcp-config, --settings, --setting-sources, --add-dir, --plugin-dir, --fallback-model and --allow-dangerously-skip-permissions; directories added during the session with /add-dir also carry through. Keeping --allow-dangerously-skip-permissions only preserves bypassPermissions reachability; it does not grant a new permission mode, and bypass disclaimer acceptance still has to be on record.",
        "sources": [AGENT_VIEW],
        "attributes": {
            "carried_flags": [
                "--mcp-config", "--strict-mcp-config", "--settings", "--setting-sources",
                "--add-dir", "--plugin-dir", "--fallback-model", "--allow-dangerously-skip-permissions",
            ],
            "session_added_dirs": "/add-dir directories added during the session",
            "boundary": "allow-dangerously-skip-permissions preserves reachability only; no new bypassPermissions grant",
        },
        "anchor": "doc_agent_view_shell_dispatch",
        "relation": "constrained_by",
        "note": "Carried launch-flag boundary anchored to existing shell dispatch entry.",
    },
    {
        "id": "doc_agent_view_dispatch_default_flags",
        "class": "PermissionMode",
        "label": "Agent-view dispatch defaults for permission mode, model, effort, agent, restricted and skip-permissions flags",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: opening claude agents with --permission-mode, --model, --effort or --agent sets defaults for every dispatched session; --effort accepts the top-level flag values including ultracode. --agent selects the subagent used when the dispatch prompt does not name one; it defaults to the agent setting or the built-in catch-all claude agent, and a subagent named in the prompt overrides both. --dangerously-skip-permissions is shorthand for bypassPermissions; --allow-dangerously-skip-permissions keeps bypassPermissions available in each Shift+Tab cycle without starting in that mode; --restricted starts every dispatched session in restricted mode.",
        "sources": [AGENT_VIEW],
        "attributes": {
            "default_flags": ["--permission-mode", "--model", "--effort", "--agent"],
            "agent_default": "agent setting, otherwise built-in catch-all claude agent",
            "skip_permissions": "--dangerously-skip-permissions equals --permission-mode bypassPermissions",
            "cycle_only": "--allow-dangerously-skip-permissions makes bypassPermissions reachable in Shift+Tab without starting there",
            "restricted": "--restricted starts dispatched sessions in restricted mode",
        },
        "anchor": "cli_cmd_agents_view",
        "relation": "integrates_with",
        "note": "Dispatch default flag boundary anchored to existing agents-view CLI entry.",
    },
    {
        "id": "doc_agent_view_json_session_state_array",
        "class": "Capability",
        "label": "claude agents --json session array: state, busy/waiting/idle status, waitingFor, pid and sessionId fields",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: claude agents --json prints active sessions as a JSON array and exits; --all also includes completed background sessions, and --cwd limits the list to sessions started under a directory. Every entry has cwd, kind and startedAt; background sessions add id, state and sessionId/name where set; while a process is alive it has pid and one of busy, waiting or idle status; waitingFor names the permission prompt, input needed, sandbox request, worker request or open dialog when status is waiting. State values are working, blocked, done, failed or stopped; state.json files are not a stable interface.",
        "sources": [AGENT_VIEW],
        "attributes": {
            "array_options": ["--all", "--cwd"],
            "common_fields": ["cwd", "kind", "startedAt"],
            "background_fields": ["id", "state", "sessionId", "name"],
            "process_fields": ["pid", "status"],
            "waiting_fields": ["waitingFor"],
            "state_values": ["working", "blocked", "done", "failed", "stopped"],
            "status_values": ["busy", "waiting", "idle"],
            "waiting_for": ["permission prompt", "input needed", "sandbox request", "worker request", "dialog open"],
        },
        "anchor": "cli_cmd_agents_view",
        "relation": "integrates_with",
        "note": "JSON session-state array anchored to existing agents-view CLI entry.",
    },
    {
        "id": "doc_agent_view_supervisor_reconnect_restart",
        "class": "Capability",
        "label": "Supervisor reconnect within about one minute after stop, restart after auto-update, and restart stalled or exited session processes",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: session state persists on disk through auto-updates and supervisor restarts, and sessions also survive machine sleep; processes resume on wake and the supervisor reconnects instead of treating the gap as idle. If the supervisor itself stops, macOS and Linux sessions stop unless a new supervisor connects within about a minute; running sessions that exited unexpectedly can be restarted by the supervisor. After an auto-update, the supervisor restarts onto the new version and moves idle sessions over in the background; working, waiting-on-you or attached sessions are not interrupted.",
        "sources": [AGENT_VIEW],
        "attributes": {
            "reconnect_window": "new supervisor must connect within about one minute after supervisor stop",
            "sleep_resume": "processes resume on wake; supervisor reconnects after the sleep gap",
            "auto_update": "supervisor restarts onto new version and moves idle sessions in the background",
            "uninterrupted_states": ["working", "waiting on user", "attached"],
        },
        "anchor": "cli_cmd_daemon_status",
        "relation": "integrates_with",
        "note": "Supervisor reconnect and restart boundary anchored to existing daemon status entry.",
    },
    {
        "id": "doc_sdk_custom_tool_structuredcontent_optional",
        "class": "Tool",
        "label": "Custom tool structuredContent optional JSON object separate from content array; Python @tool forwards only content and is_error",
        "license_status": "official-document-derived-entry",
        "summary": "Agent SDK custom-tools documentation: structuredContent is an optional JSON object on the tool result, separate from the content array; it returns raw values Claude can read as exact fields instead of parsing text or image content. In a TypeScript tool() handler, structuredContent JSON arrives together with image and resource blocks from content; text blocks in content do not reach Claude. The Python @tool decorator forwards only content and is_error from the handler return dict; to return structuredContent from Python, use a standalone MCP server rather than the in-process SDK server.",
        "sources": [CUSTOM_TOOLS],
        "attributes": {
            "field": "structuredContent",
            "location": "optional JSON object separate from the content array",
            "typescript_behavior": "structuredContent JSON plus image/resource content blocks; text content blocks do not reach Claude",
            "python_boundary": "@tool decorator forwards content and is_error only; structuredContent requires a standalone MCP server",
        },
        "anchor": "doc_sdk_custom_tool_definition_four_parts",
        "relation": "integrates_with",
        "note": "structuredContent result field anchored to existing custom-tool definition entry.",
    },
    {
        "id": "entry_2_1_300_prompt_change_mod_hook",
        "class": "Capability",
        "label": "prompt.change Mod hook fires when prompt text changes without a typed edit",
        "license_status": "changelog-derived",
        "summary": "Official changelog 2.1.300: the prompt.change Mod hook is raised when the prompt box text changes without a typed edit, including a recalled history entry, a clear, an undo, or a plugin fill. This records the public Mod hook trigger boundary; it does not expose internal Mod dispatch internals or claim an undocumented official plugin runtime contract.",
        "sources": [CHANGELOG],
        "attributes": {
            "version": "2.1.300",
            "hook": "prompt.change",
            "triggers": ["recalled history entry", "clear", "undo", "plugin fill"],
        },
        "anchor": "doc_mod_event_matcher_filter",
        "relation": "integrates_with",
        "note": "prompt.change Mod hook anchored to existing Mod matcher-filter entry.",
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    existing_instances = {item["id"]: item for item in data["instances"]}
    existing_labels = {item["label"].lower() for item in data["instances"]}
    existing_relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    anchor_ids = set(existing_instances)

    added_instances = []
    added_relations = []

    for item in NEW:
        if item["id"] in existing_instances:
            continue
        if item["label"].lower() in existing_labels:
            continue
        if item["anchor"] not in anchor_ids:
            raise SystemExit(f"Missing anchor: {item['anchor']}")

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

        triple = (item["id"], item["relation"], item["anchor"])
        if triple not in existing_relations:
            anchor = next(x for x in data["instances"] if x["id"] == item["anchor"])
            relation = {
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": item["relation"],
                "relation_label": item["relation"],
                "target_id": item["anchor"],
                "target_label": anchor["label"],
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
