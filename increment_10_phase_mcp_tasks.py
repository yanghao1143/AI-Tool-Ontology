#!/usr/bin/env python3
"""10-minute phase: add verified MCP installation, runtime and Tasks concepts.

Re-reads the on-disk ABox, rejects duplicate IDs and triples, attaches every
new instance to an existing anchor, and writes only the formal JSON.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

MCP_DOC = "https://code.claude.com/docs/en/mcp"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

# id, class, label, summary, sources, anchor, relation, note, attributes
NEW: list[tuple[str, str, str, str, list[str], str, str, str, dict]] = [
    (
        "doc_mcp_add_server_from_remote_url",
        "Capability",
        "MCP server added from a remote URL endpoint",
        "A remote https endpoint is registered with --transport http; a wss endpoint uses the WebSocket option. The URL is the server's remote launch target; credentials headers are passed separately.",
        [MCP_DOC],
        "mcp_cli_add",
        "integrates_with",
        "Installation input, not a runtime transport implementation; do not store token values.",
        {"topic": "mcp-server-installation-url"},
    ),
    (
        "doc_mcp_add_server_from_local_launch_command",
        "Capability",
        "MCP server added from an npx, uvx, or binary launch command",
        "A launch command starts a local stdio process; the whole command follows -- so flags such as -y reach the server command instead of being parsed as CLI options.",
        [MCP_DOC],
        "mcp_transport_stdio",
        "integrates_with",
        "Documents the -- separator and env placement; process internals and package registry availability are not ontology facts.",
        {"topic": "mcp-server-installation-stdio-command"},
    ),
    (
        "doc_mcp_add_server_from_mcpservers_json",
        "Capability",
        "MCP server imported from an mcpServers JSON block",
        "claude mcp add-json receives the object inside another client's mcpServers block. A url entry without type must be repaired to http, sse, or ws; server keys may use only letters, numbers, hyphens, and underscores.",
        [MCP_DOC],
        "mcp_cli_add",
        "integrates_with",
        "Import mapping and validation boundary; shell escaping and project scope remain documented separately.",
        {"topic": "mcp-server-installation-json"},
    ),
    (
        "doc_mcp_list_configured_servers_command",
        "Tool",
        "claude mcp list: list configured MCP servers",
        "The list command enumerates configured MCP servers; output also surfaces configuration warnings and connection status rather than tool semantics alone.",
        [MCP_DOC],
        "mcp_connection_status",
        "integrates_with",
        "CLI inspection command; list contents are runtime state and are not persisted as ontology facts.",
        {"topic": "mcp-server-management-list"},
    ),
    (
        "doc_mcp_get_server_details_command",
        "Tool",
        "claude mcp get: details for one configured MCP server",
        "The get command returns details for a named server. Detail output redacts credential-like text and omits the expanded server URL when it can carry secrets.",
        [MCP_DOC],
        "mcp_connection_status",
        "integrates_with",
        "Read-only inspection boundary; credential values, expanded URLs, and exception payloads are excluded.",
        {"topic": "mcp-server-management-details"},
    ),
    (
        "doc_mcp_remove_server_local_oauth_boundary",
        "SecurityBoundary",
        "MCP remove deletes local OAuth tokens and client registration; server-side revocation is separate",
        "Removing a remote server deletes locally stored OAuth tokens and client registration, but does not revoke tokens at the issuing authorization server. Server-side revocation requires logout before remove when supported.",
        [MCP_DOC],
        "doc_mcp_project_server_trust_approvals",
        "constrained_by",
        "Local storage versus authorization-server boundary; do not model token material.",
        {"topic": "mcp-oauth-local-storage-boundary"},
    ),
    (
        "doc_mcp_config_hidden_whitespace_warning",
        "Capability",
        "MCP configuration warning: hidden leading or trailing whitespace",
        "Claude Code warns when command, url, args, env, or header values carry hidden leading or trailing whitespace. It names affected fields without echoing values and does not trim the configuration.",
        [MCP_DOC],
        "mcp_connection_status",
        "integrates_with",
        "Configuration diagnostic; exact whitespace, tokens, and header values are not recorded.",
        {"topic": "mcp-configuration-warning-whitespace"},
    ),
    (
        "doc_mcp_config_scope_name_conflict_warning",
        "Capability",
        "MCP configuration warning: same server name in more than one scope",
        "When one server name has different endpoints across scopes, Claude Code warns about the conflict. OAuth sign-in is stored per endpoint, so a definition loaded in another project still requires separate sign-in.",
        [MCP_DOC],
        "doc_mcp_project_server_trust_approvals",
        "integrates_with",
        "Scope and authentication boundary; endpoints are retained as configured, with unresolved variables not expanded.",
        {"topic": "mcp-configuration-warning-scope-conflict"},
    ),
    (
        "doc_mcp_reserved_builtin_server_name_warning",
        "Capability",
        "MCP reserved built-in server names and rename warning",
        "Built-in server names such as workspace, claude-in-chrome, computer-use, Claude Preview, and Claude Browser are reserved. A configured reserved name is skipped at load with a rename warning; add rejects the reserved name.",
        [MCP_DOC],
        "mcp_connection_status",
        "integrates_with",
        "Naming boundary for built-in and user-configured servers; no internal server implementation is recorded.",
        {"topic": "mcp-reserved-server-names"},
    ),
    (
        "doc_mcp_missing_env_var_warning",
        "Capability",
        "MCP configuration warning: missing referenced environment variable",
        "A ${VAR} reference without a set variable and no :-default produces a warning naming the variable; the server still loads with the unexpanded text. Some remote url and header credential variables read as empty instead.",
        [MCP_DOC],
        "doc_mcp_project_server_trust_approvals",
        "integrates_with",
        "Variable substitution diagnostic; secret values and expanded URLs are out of scope.",
        {"topic": "mcp-configuration-warning-missing-env"},
    ),
    (
        "doc_mcp_client_runtime_v1_v2_selection",
        "Protocol",
        "MCP client runtime v1 and v2 selection by SDK generation and protocol revision",
        "Claude Code connects through one of two client runtimes: v1 on MCP TypeScript SDK 1.x, v2 on SDK 2.0 with protocol revision 2026-07-28. Runtime is selected at startup and retained until exit; flag-fetching and platform rules determine v2 availability.",
        [MCP_DOC],
        "mcp_protocol",
        "implements",
        "Runtime/protocol boundary; session feature flags and managed-host overrides remain external configuration.",
        {"topic": "mcp-client-runtime", "protocol_revision": "2026-07-28"},
    ),
    (
        "doc_mcp_task_server_side_long_job",
        "IntegrationArtifact",
        "MCP Tasks: long job accepted and run by the MCP server",
        "An MCP task is a long job such as a report export or build run by the server through the MCP Tasks extension. The main tool call returns once the server accepts the job; the transcript later reports completion and the result is requested from Claude.",
        [MCP_DOC],
        "doc_mcp_server_task_extension",
        "exposes",
        "Server-side task lifecycle; transcript text and transient footer counts are not stored as facts.",
        {"topic": "mcp-tasks-long-job"},
    ),
    (
        "doc_mcp_task_stop_follow_cancel_boundary",
        "Session",
        "Stop following an MCP task and request server cancellation",
        "A running task can be selected in /tasks and stopped; Claude Code stops following it and asks the server to cancel, although the server may still finish it. A disconnected server must reconnect before the cancel request can be sent; a stopped task cannot be followed again.",
        [MCP_DOC],
        "doc_mcp_server_task_extension",
        "constrained_by",
        "Client follow state versus server cancellation boundary; Esc does not stop a background task.",
        {"topic": "mcp-tasks-cancellation"},
    ),
    (
        "doc_mcp_task_elicitation_question_dialog",
        "HookEvent",
        "MCP task elicitation question dialog and deferred answer",
        "A running task can open an elicitation dialog for input. With /tasks open the dialog stays hidden; declining answers the server, which decides whether the task continues. Outside interactive terminal sessions, some session types cancel the task instead of running elicitation hooks or SDK callbacks.",
        [MCP_DOC],
        "doc_mcp_server_task_extension",
        "integrates_with",
        "Question/answer boundary; hook and SDK callback names remain their own documented components.",
        {"topic": "mcp-tasks-elicitation"},
    ),
    (
        "doc_mcp_task_exit_clear_resume_lifetime",
        "Session",
        "MCP task lifetime across exit, clear, branch, resume, fork, and one-shot runs",
        "A remote server task continues after exit; a stdio server process stops when Claude Code exits. The lifetime table distinguishes /clear, /branch, /resume, interactive resume, one-shot claude -p, new sessions, and --fork-session follow behavior.",
        [MCP_DOC],
        "doc_mcp_server_task_extension",
        "constrained_by",
        "Transport and session lifecycle boundary; remote task outlives the client, stdio task does not unless server documentation says otherwise.",
        {"topic": "mcp-tasks-session-lifetime"},
    ),
    (
        "doc_mcp_task_call_requirements",
        "Capability",
        "Requirements for a plain tool call to become an MCP task",
        "A call becomes an MCP task only when the server supports tasks, connects on protocol revision 2026-07-28 over an allowed transport, the session type has tasks enabled, feature-flag and session-format conditions hold, and the call originates from an allowed main conversation or non-fork subagent context.",
        [MCP_DOC],
        "doc_mcp_server_task_extension",
        "constrained_by",
        "Eligibility conditions, not a guarantee for every call; unsupported calls remain plain tool calls.",
        {"topic": "mcp-tasks-eligibility"},
    ),
    (
        "doc_mcp_task_cloud_session_availability",
        "Session",
        "MCP Tasks in cloud sessions and supported claude.ai chats",
        "MCP tasks work in Anthropic-hosted cloud sessions and supported unified Claude chats with claude.ai connectors that support the tasks extension on protocol revision 2026-07-28.",
        [MCP_DOC],
        "doc_mcp_server_task_extension",
        "integrates_with",
        "Cloud availability boundary; connector support and plan eligibility remain outside this local ontology record.",
        {"topic": "mcp-tasks-cloud-availability"},
    ),
    (
        "doc_mcp_task_author_capability_negotiation",
        "Protocol",
        "MCP server author task capability negotiation in _meta clientCapabilities",
        "On a 2026-07-28 connection, each tools/call request carries Claude Code client capabilities at params._meta io.modelcontextprotocol/clientCapabilities, with io.modelcontextprotocol/tasks under extensions. A call that cannot become a task omits that extension.",
        [MCP_DOC],
        "mcp_protocol",
        "implements",
        "Server-author protocol negotiation; extension names are public protocol fields, not internal source structure.",
        {"topic": "mcp-tasks-author-negotiation", "protocol_revision": "2026-07-28"},
    ),
    (
        "doc_mcp_task_result_object_status_handle_schema",
        "IntegrationArtifact",
        "MCP task result object: taskId, status, timestamps, TTL, poll interval, and statusMessage",
        "A task reply is the JSON-RPC result of tools/call, without a content array. taskId and status are required; status is working, input_required, completed, failed, or cancelled. createdAt, lastUpdatedAt, and ttlMs follow the extension; pollIntervalMs and statusMessage are optional and are reflected in /tasks.",
        [MCP_DOC],
        "mcp_task_poll_ttl_status_fields",
        "integrates_with",
        "Public result schema and status vocabulary; task handles remain opaque to the model and are not modeled as model identifiers.",
        {"topic": "mcp-tasks-result-schema"},
    ),
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    existing_ids = {item["id"] for item in data["instances"]}
    existing_triples = {
        (rel["source_id"], rel["relation"], rel["target_id"]) for rel in data["relations"]
    }
    anchors = {item["id"]: item for item in data["instances"]}

    added_instances: list[dict] = []
    added_relations: list[dict] = []

    for (instance_id, cls, label, summary, sources, anchor_id, relation, note, attrs) in NEW:
        if instance_id in existing_ids:
            continue
        anchor = anchors.get(anchor_id)
        if anchor is None:
            raise SystemExit(f"missing anchor {anchor_id} for {instance_id}")
        if relation not in {
            "instance_of", "implements", "depends_on", "integrates_with", "exposes",
            "delegates_to", "connects_via", "constrained_by", "bundles", "communicates_with",
            "offers", "serves_backend_for", "exposes_surface", "documented_by",
        }:
            raise SystemExit(f"unknown relation {relation} for {instance_id}")

        instance = {
            "id": instance_id,
            "class": cls,
            "label": label,
            "license_status": "official-public-documentation-entry",
            "permissions": "公开文档描述的命令、界面行为、边界与配置；账号、模型可用性和权限以官方控制台及文档为准。",
            "summary": summary,
            "sources": sources,
            "attributes": attrs,
        }
        triple = (instance_id, relation, anchor_id)
        if triple in existing_triples:
            continue
        relation_label = {
            "integrates_with": "集成",
            "constrained_by": "受边界约束",
            "implements": "实现",
            "exposes": "暴露能力",
            "connects_via": "经由协议连通",
        }.get(relation, relation)
        rel = {
            "source_id": instance_id,
            "source_label": label,
            "relation": relation,
            "relation_label": relation_label,
            "target_id": anchor_id,
            "target_label": anchor["label"],
            "channel_or_note": note,
        }
        data["instances"].append(instance)
        data["relations"].append(rel)
        added_instances.append(instance)
        added_relations.append(rel)
        existing_ids.add(instance_id)
        existing_triples.add(triple)

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
    for item in added_instances:
        print(f"+ {item['id']} [{item['class']}] {item['label']}")


if __name__ == "__main__":
    main()
