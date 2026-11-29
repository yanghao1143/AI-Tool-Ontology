#!/usr/bin/env python3
"""Phase 30 round 61: add verified official-doc ABox entries after disk dedup."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

DOC_BASE = "https://code.claude.com/docs/en"
SOURCES = {
    "python_sdk": [f"{DOC_BASE}/agent-sdk/python"],
    "ts_sdk": [f"{DOC_BASE}/agent-sdk/typescript"],
    "sessions": [f"{DOC_BASE}/agent-sdk", f"{DOC_BASE}/agent-sdk/overview"],
    "permissions": [f"{DOC_BASE}/permissions"],
    "mcp": [f"{DOC_BASE}/mcp", f"{DOC_BASE}/mcp-quickstart"],
    "agent_view": [f"{DOC_BASE}/agent-view"],
    "projects": [f"{DOC_BASE}/claude-projects"],
    "channels": [f"{DOC_BASE}/channels"],
}

instances = [
    # Python SDK session/status function surface
    {
        "id": "doc_sdk_python_get_session_messages",
        "class": "AgentSDK",
        "label": "Python Agent SDK get_session_messages(): read messages for a stored session",
        "license_status": "official-public-docs-derived",
        "summary": "Python SDK reference function retrieves the message list associated with an existing stored session; callers use it to inspect or replay session history after resume/fork.",
        "sources": SOURCES["python_sdk"],
        "attributes": {"surface": "Agent SDK Python reference function"},
    },
    {
        "id": "doc_sdk_python_get_session_info",
        "class": "AgentSDK",
        "label": "Python Agent SDK get_session_info(): read metadata for a stored session",
        "license_status": "official-public-docs-derived",
        "summary": "Python SDK reference function returns stored session metadata rather than conversation messages; it anchors session identity, status and continuation bookkeeping.",
        "sources": SOURCES["python_sdk"],
        "attributes": {"surface": "Agent SDK Python reference function"},
    },
    {
        "id": "doc_sdk_python_rename_session",
        "class": "AgentSDK",
        "label": "Python Agent SDK rename_session(): change a stored session's display name",
        "license_status": "official-public-docs-derived",
        "summary": "Python SDK reference function updates the human-readable label of a stored session; session identity remains separate from its display name.",
        "sources": SOURCES["python_sdk"],
        "attributes": {"surface": "Agent SDK Python reference function"},
    },
    {
        "id": "doc_sdk_python_tag_session",
        "class": "AgentSDK",
        "label": "Python Agent SDK tag_session(): attach tags to a stored session",
        "license_status": "official-public-docs-derived",
        "summary": "Python SDK reference function records organizer-defined tags on a session; tags are metadata for grouping and retrieval, not permission grants.",
        "sources": SOURCES["python_sdk"],
        "attributes": {"surface": "Agent SDK Python reference function"},
    },
    {
        "id": "doc_sdk_python_fork_session",
        "class": "AgentSDK",
        "label": "Python Agent SDK fork_session(): create an independent copy from a stored session",
        "license_status": "official-public-docs-derived",
        "summary": "Python SDK reference function forks a stored session so the copy continues independently; original and fork remain separate after branching.",
        "sources": SOURCES["python_sdk"],
        "attributes": {"surface": "Agent SDK Python reference function"},
    },
    # TypeScript SDK session function surface
    {
        "id": "doc_sdk_ts_list_sessions",
        "class": "AgentSDK",
        "label": "TypeScript Agent SDK listSessions(): enumerate stored SDK sessions",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference function lists stored sessions available to the SDK host; it supports session selection before message, metadata or fork operations.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference function"},
    },
    {
        "id": "doc_sdk_ts_get_session_messages",
        "class": "AgentSDK",
        "label": "TypeScript Agent SDK getSessionMessages(): read messages for a stored session",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference function retrieves conversation messages for an existing stored session; message history belongs to the selected session ID.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference function"},
    },
    {
        "id": "doc_sdk_ts_get_session_info",
        "class": "AgentSDK",
        "label": "TypeScript Agent SDK getSessionInfo(): read metadata for a stored session",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference function returns session metadata separate from message content; callers use it to identify and describe a stored session.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference function"},
    },
    {
        "id": "doc_sdk_ts_rename_session",
        "class": "AgentSDK",
        "label": "TypeScript Agent SDK renameSession(): change a stored session's display name",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference function updates the display label of a stored session; renaming does not change the underlying session identifier.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference function"},
    },
    {
        "id": "doc_sdk_ts_tag_session",
        "class": "AgentSDK",
        "label": "TypeScript Agent SDK tagSession(): attach tags to a stored session",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference function stores organizer tags on a session; tags support retrieval and grouping but are not authorization rules.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference function"},
    },
    {
        "id": "doc_sdk_ts_fork_session",
        "class": "AgentSDK",
        "label": "TypeScript Agent SDK forkSession(): create an independent copy from a stored session",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference function branches a stored session into an independent copy; subsequent work in the fork does not alter the original session.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference function"},
    },
    # TypeScript SDK settings/model helpers
    {
        "id": "doc_sdk_ts_resolve_settings",
        "class": "AgentSDK",
        "label": "TypeScript Agent SDK resolveSettings(): resolve SDK settings from configured sources",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference helper resolves applicable settings through the SDK configuration source chain; it is a settings-resolution surface, not a permission mode itself.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference helper"},
    },
    {
        "id": "doc_sdk_ts_match_denied_models",
        "class": "AgentSDK",
        "label": "TypeScript Agent SDK matchDeniedModels(): match requested models against denied-model configuration",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference helper checks a requested model against configured denied models; model denial remains a configuration/policy boundary enforced by the SDK host.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference helper"},
    },
    # TypeScript SDK control-channel response types
    {
        "id": "doc_sdk_ts_control_initialize_response",
        "class": "AgentSDK",
        "label": "TypeScript SDK SDKControlInitializeResponse: control-channel initialization result",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference response type reports the result of a control-channel initialization request; it pairs an SDK control request with its host-readable outcome.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference response type"},
    },
    {
        "id": "doc_sdk_ts_control_interrupt_response",
        "class": "AgentSDK",
        "label": "TypeScript SDK SDKControlInterruptResponse: control-channel interrupt result",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference response type reports the outcome of interrupting an active SDK response; pending and queued message handling remains governed by session/SDK message rules.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference response type"},
    },
    {
        "id": "doc_sdk_ts_control_context_usage_response",
        "class": "AgentSDK",
        "label": "TypeScript SDK SDKControlGetContextUsageResponse: context-usage control response",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference response type returns current context usage requested over the control channel; it exposes usage state for UI or monitoring, not a model or permission grant.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference response type"},
    },
    {
        "id": "doc_sdk_ts_control_read_file_response",
        "class": "AgentSDK",
        "label": "TypeScript SDK SDKControlReadFileResponse: control-channel file read result",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference response type carries a file-read result for a control-channel request; file access remains subject to host permissions and sandbox boundaries.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference response type"},
    },
    {
        "id": "doc_sdk_ts_control_reload_plugins_response",
        "class": "AgentSDK",
        "label": "TypeScript SDK SDKControlReloadPluginsResponse: plugin reload control result",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference response type reports the outcome of reloading plugins through the control channel; reload applies to the running SDK session and follows plugin loading rules.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference response type"},
    },
    {
        "id": "doc_sdk_ts_control_reload_skills_response",
        "class": "AgentSDK",
        "label": "TypeScript SDK SDKControlReloadSkillsResponse: skill reload control result",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference response type reports the outcome of reloading skills through the control channel; skill discovery and allowlist rules still apply to reloaded entries.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference response type"},
    },
    {
        "id": "doc_sdk_ts_control_reload_output_styles_response",
        "class": "AgentSDK",
        "label": "TypeScript SDK SDKControlReloadOutputStylesResponse: output-style reload control result",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference response type reports the outcome of reloading output styles through the control channel; output styles affect presentation rather than agent permissions.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference response type"},
    },
    {
        "id": "doc_sdk_ts_control_mcp_read_resource_response",
        "class": "AgentSDK",
        "label": "TypeScript SDK SDKControlMcpReadResourceResponse: MCP resource read control result",
        "license_status": "official-public-docs-derived",
        "summary": "TypeScript SDK reference response type returns an MCP resource read result for a control-channel request; resource access follows the connected MCP server and its permission policy.",
        "sources": SOURCES["ts_sdk"],
        "attributes": {"surface": "Agent SDK TypeScript reference response type"},
    },
    # MCP quickstart configuration surfaces
    {
        "id": "doc_mcp_server_scope_all_projects",
        "class": "Protocol",
        "label": "MCP server configured for all projects: cross-project reusable server scope",
        "license_status": "official-public-docs-derived",
        "summary": "MCP quickstart documents the all-projects server scope where a configured server remains available across the user's projects; scope precedence follows the official settings/MCP hierarchy.",
        "sources": SOURCES["mcp"],
        "attributes": {"scope": "all projects"},
    },
    {
        "id": "doc_mcp_server_team_shared",
        "class": "PermissionBoundary",
        "label": "Shared team MCP server configuration: project .mcp.json and approval boundary",
        "license_status": "official-public-docs-derived",
        "summary": "Team-shared MCP servers are recorded in project-level configuration; teammates receive approval/trust handling rather than silently inheriting a local user-specific server.",
        "sources": SOURCES["mcp"],
    },
    {
        "id": "doc_mcp_local_server_entry",
        "class": "Protocol",
        "label": "MCP local stdio server entry: local command-spawned tool server configuration",
        "license_status": "official-public-docs-derived",
        "summary": "MCP quickstart covers adding a local server launched as a stdio command process; local process lifecycle, command path and arguments belong to the server configuration.",
        "sources": SOURCES["mcp"],
        "attributes": {"transport": "stdio local process"},
    },
    {
        "id": "doc_mcp_signin_server_entry",
        "class": "PermissionBoundary",
        "label": "MCP server requiring sign-in: authentication-connected external server boundary",
        "license_status": "official-public-docs-derived",
        "summary": "Some MCP servers require sign-in or OAuth-style authentication before tools/resources are available; the server connection and credentials remain separate from Claude Code permission approvals.",
        "sources": SOURCES["mcp"],
    },
    {
        "id": "doc_mcp_mcp_json_direct_edit",
        "class": "RepositoryArtifact",
        "label": ".mcp.json direct edit: project MCP server configuration file format",
        "license_status": "official-public-docs-derived",
        "summary": "The official quickstart allows editing .mcp.json directly to record project MCP servers; file location, schema and team sharing are subject to documented project configuration rules.",
        "sources": SOURCES["mcp"],
    },
    {
        "id": "doc_mcp_other_surfaces_connection",
        "class": "Channel",
        "label": "MCP server connection from other Claude Code surfaces",
        "license_status": "official-public-docs-derived",
        "summary": "MCP quickstart notes the same configured server can connect from other Claude Code surfaces; availability across surfaces depends on configuration scope and the host surface's supported MCP runtime.",
        "sources": SOURCES["mcp"],
    },
    # Agent view organization surface
    {
        "id": "doc_agent_view_keyboard_shortcuts",
        "class": "Surface",
        "label": "Agent view keyboard shortcuts for grouping, selection and session actions",
        "license_status": "official-public-docs-derived",
        "summary": "Agent view documentation lists keyboard shortcuts used to organize session rows, select entries and trigger available actions; shortcuts are an interaction surface, not background execution policy.",
        "sources": SOURCES["agent_view"],
    },
    # Projects workflow anchors
    {
        "id": "doc_project_when_to_use",
        "class": "Product",
        "label": "Projects: when a standing project coordinator fits ongoing multi-thread work",
        "license_status": "official-public-docs-derived",
        "summary": "Projects documentation defines the use case for a persistent project that coordinates ongoing work across threads; standalone sessions, workflows and other tools remain separate when they fit better.",
        "sources": SOURCES["projects"],
    },
    {
        "id": "doc_project_organization",
        "class": "Session",
        "label": "Project organization: standing instructions, thread-level tasks and reviewable work",
        "license_status": "official-public-docs-derived",
        "summary": "A project organizes ongoing work into threads against shared standing instructions; each thread carries its own task or report and produces reviewable changes rather than an unbounded background session.",
        "sources": SOURCES["projects"],
    },
    {
        "id": "doc_project_create",
        "class": "Product",
        "label": "Project creation: start a new project or continue from an existing session",
        "license_status": "official-public-docs-derived",
        "summary": "Projects can be created from scratch or started from an existing session; creation follows prerequisites, repository access and the official project setup flow.",
        "sources": SOURCES["projects"],
    },
    {
        "id": "doc_project_github_access",
        "class": "PermissionBoundary",
        "label": "Project GitHub access: repository authentication and connected-repo boundary",
        "license_status": "official-public-docs-derived",
        "summary": "Project setup requires GitHub/repository access so project threads can read code and open pull requests; connected credentials and repository permissions define the boundary of project work.",
        "sources": SOURCES["projects"],
    },
    {
        "id": "doc_project_batch_workflow",
        "class": "Capability",
        "label": "Project batch workflow: send work to threads and read returned results",
        "license_status": "official-public-docs-derived",
        "summary": "Projects support batching work into threads and collecting thread results; the batch workflow separates task dispatch, thread execution, result review and follow-up control.",
        "sources": SOURCES["projects"],
    },
    {
        "id": "doc_project_thread_pr_review",
        "class": "CIIntegration",
        "label": "Project thread pull-request review: review a thread's proposed change",
        "license_status": "official-public-docs-derived",
        "summary": "Each project thread can produce a pull request that the user reviews in its own review flow; thread context, changes and PR feedback remain associated with that thread.",
        "sources": SOURCES["projects"],
    },
    {
        "id": "doc_project_model_context_management",
        "class": "ModelService",
        "label": "Project model and context management: model choice delegated with context budget handling",
        "license_status": "official-public-docs-derived",
        "summary": "Project documentation covers model selection and letting Claude manage context; model choice and context budget do not grant repository, network or filesystem permissions beyond the host policy.",
        "sources": SOURCES["projects"],
    },
    # Channels enterprise surfaces
    {
        "id": "doc_channel_supported_channels",
        "class": "Channel",
        "label": "Supported inbound channels: external hosts that push events into a running session",
        "license_status": "official-public-docs-derived",
        "summary": "Channels documentation lists the supported inbound channel surface for delivering external events or messages to a running Claude Code session; each channel runs through its own connector and permission handling.",
        "sources": SOURCES["channels"],
    },
    {
        "id": "doc_channel_security_boundary",
        "class": "SecurityBoundary",
        "label": "Channel security: sender identity gating, connector permissions and message boundary",
        "license_status": "official-public-docs-derived",
        "summary": "Inbound channel security checks sender identity and runs channel/plugin permissions; a chat or room identifier alone does not authorize a message, and channel input remains constrained by the session boundary.",
        "sources": SOURCES["channels"],
    },
    {
        "id": "doc_channel_enterprise_enable",
        "class": "PermissionBoundary",
        "label": "Organization-level enablement of channel integrations",
        "license_status": "official-public-docs-derived",
        "summary": "Enterprise controls document enabling channels for an organization; admin-level enablement sits above individual session or channel-plugin configuration.",
        "sources": SOURCES["channels"],
    },
    {
        "id": "doc_channel_restrict_plugins",
        "class": "PermissionBoundary",
        "label": "Restrict channel plugins to the approved channel-plugin allowlist",
        "license_status": "official-public-docs-derived",
        "summary": "Channel enterprise controls can restrict which channel plugins may run; unapproved channel plugins remain outside the allowlist and cannot substitute for the approved connector configuration.",
        "sources": SOURCES["channels"],
    },
]

relations = [
    ("doc_sdk_python_get_session_messages", "integrates_with", "doc_sdk_sessions_page", "Python message retrieval mounts on the existing Agent SDK sessions documentation anchor."),
    ("doc_sdk_python_get_session_info", "integrates_with", "doc_sdk_sessions_page", "Python session metadata retrieval mounts on the existing sessions anchor."),
    ("doc_sdk_python_rename_session", "integrates_with", "doc_sdk_sessions_page", "Python session rename mounts on the existing sessions anchor."),
    ("doc_sdk_python_tag_session", "integrates_with", "doc_sdk_sessions_page", "Python session tagging mounts on the existing sessions anchor."),
    ("doc_sdk_python_fork_session", "delegates_to", "session_branch", "Python fork operation attaches to the existing session branch/fork concept."),
    ("doc_sdk_ts_list_sessions", "integrates_with", "doc_sdk_sessions_page", "TypeScript session enumeration mounts on the existing sessions anchor."),
    ("doc_sdk_ts_get_session_messages", "integrates_with", "doc_sdk_sessions_page", "TypeScript message retrieval mounts on the existing sessions anchor."),
    ("doc_sdk_ts_get_session_info", "integrates_with", "doc_sdk_sessions_page", "TypeScript session metadata retrieval mounts on the existing sessions anchor."),
    ("doc_sdk_ts_rename_session", "integrates_with", "doc_sdk_sessions_page", "TypeScript session rename mounts on the existing sessions anchor."),
    ("doc_sdk_ts_tag_session", "integrates_with", "doc_sdk_sessions_page", "TypeScript session tagging mounts on the existing sessions anchor."),
    ("doc_sdk_ts_fork_session", "delegates_to", "session_branch", "TypeScript fork operation attaches to the existing session branch/fork concept."),
    ("doc_sdk_ts_resolve_settings", "exposes", "doc_sdk_permissions_page", "Settings-resolution helper mounts on the existing SDK permissions/configuration anchor."),
    ("doc_sdk_ts_match_denied_models", "constrained_by", "doc_sdk_permissions_page", "Denied-model matching is constrained by the existing SDK permission/policy anchor."),
    ("doc_sdk_ts_control_initialize_response", "integrates_with", "doc_sdk_sessions_page", "Control initialization response attaches to the existing SDK session/control anchor."),
    ("doc_sdk_ts_control_interrupt_response", "integrates_with", "doc_sdk_sessions_page", "Control interrupt response attaches to the existing SDK session/control anchor."),
    ("doc_sdk_ts_control_context_usage_response", "exposes", "doc_sdk_sessions_page", "Context-usage response exposes session usage state through the existing SDK anchor."),
    ("doc_sdk_ts_control_read_file_response", "constrained_by", "doc_sdk_permissions_page", "File-read response stays within the existing SDK host permission boundary."),
    ("doc_sdk_ts_control_reload_plugins_response", "integrates_with", "doc_sdk_plugins_page", "Plugin reload response mounts on the existing SDK plugins anchor."),
    ("doc_sdk_ts_control_reload_skills_response", "integrates_with", "doc_sdk_skills_page", "Skill reload response mounts on the existing SDK skills anchor."),
    ("doc_sdk_ts_control_reload_output_styles_response", "integrates_with", "doc_sdk_skills_page", "Output-style reload response attaches to the existing SDK skills/plugin presentation anchor."),
    ("doc_sdk_ts_control_mcp_read_resource_response", "connects_via", "doc_sdk_external_mcp_page", "MCP resource read response connects through the existing SDK external MCP anchor."),
    ("doc_mcp_server_scope_all_projects", "integrates_with", "doc_mcp_server_scope_hierarchy_precedence", "All-projects scope attaches to the existing MCP scope-precedence capability."),
    ("doc_mcp_server_team_shared", "constrained_by", "doc_mcp_project_server_trust_approvals", "Shared team MCP server boundary attaches to existing project trust/approval rules."),
    ("doc_mcp_local_server_entry", "connects_via", "mcp_protocol", "Local stdio server entry connects through the MCP protocol anchor."),
    ("doc_mcp_signin_server_entry", "constrained_by", "doc_mcp_project_server_trust_approvals", "Sign-in server boundary remains under existing MCP approval/trust constraints."),
    ("doc_mcp_mcp_json_direct_edit", "depends_on", "doc_mcp_project_server_trust_approvals", "Direct .mcp.json edit depends on the existing project MCP approval artifact."),
    ("doc_mcp_other_surfaces_connection", "connects_via", "mcp_protocol", "Cross-surface MCP connection attaches to the MCP protocol anchor."),
    ("doc_agent_view_keyboard_shortcuts", "exposes", "doc_agent_view_row_summary", "Keyboard shortcuts are exposed on the existing agent-view row/session interaction group."),
    ("doc_project_when_to_use", "integrates_with", "claude_code_cli", "Project use-case anchor mounts under the existing Claude Code product anchor."),
    ("doc_project_organization", "integrates_with", "doc_project_thread_instruction_context_overview_status", "Project thread organization attaches to the existing project thread context entry."),
    ("doc_project_create", "depends_on", "doc_project_github_access", "Project creation depends on the verified repository-access boundary."),
    ("doc_project_github_access", "constrained_by", "doc_project_thread_instruction_context_overview_status", "Project GitHub access boundary attaches to the existing project thread session entry."),
    ("doc_project_batch_workflow", "delegates_to", "doc_project_thread_instruction_context_overview_status", "Batch dispatch and result collection delegate to existing project thread entries."),
    ("doc_project_thread_pr_review", "integrates_with", "doc_gitlab_mr_issue_project_aware_behavior", "Project PR review attaches to the existing project-aware review/integration group."),
    ("doc_project_model_context_management", "exposes", "doc_project_thread_instruction_context_overview_status", "Model/context management attaches to the existing project thread session anchor."),
    ("doc_channel_supported_channels", "integrates_with", "doc_channel_mcp_sdk_runtime_requirement", "Supported channel surface mounts on the existing channel connector protocol anchor."),
    ("doc_channel_security_boundary", "constrained_by", "doc_channel_inbound_sender_identity_gate", "Channel security attaches to the existing sender-identity gate boundary."),
    ("doc_channel_enterprise_enable", "constrained_by", "set_key_allowed_channel_plugins", "Organization enablement attaches to the existing channel plugin allowlist configuration."),
    ("doc_channel_restrict_plugins", "constrained_by", "doc_channel_plugin_marketplace_allowlist_boundary", "Channel plugin restriction attaches to the existing marketplace/allowlist security boundary."),
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_ids = {item["id"] for item in data["instances"]}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    instance_by_id = {item["id"]: item for item in data["instances"]}

    add_instances = [item for item in instances if item["id"] not in existing_ids]
    skipped_instances = len(instances) - len(add_instances)

    add_relations = []
    skipped_relations = 0
    source_by_new = {item["id"]: item for item in add_instances}
    lookup = dict(instance_by_id)
    lookup.update(source_by_new)
    for source, relation, target, note in relations:
        triple = (source, relation, target)
        if triple in existing_rel or source not in lookup or target not in lookup:
            skipped_relations += 1
            continue
        add_relations.append({
            "source_id": source,
            "source_label": lookup[source]["label"],
            "relation": relation,
            "relation_label": relation,
            "target_id": target,
            "target_label": lookup[target]["label"],
            "channel_or_note": note,
        })

    data["instances"].extend(add_instances)
    data["relations"].extend(add_relations)
    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(add_instances)} skipped_instances={skipped_instances}; added relations={len(add_relations)} skipped_relations={skipped_relations}")


if __name__ == "__main__":
    main()
