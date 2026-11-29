#!/usr/bin/env python3
"""10-phase round 59: merge verified Agent SDK public-type ontology increment."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_PY = "https://code.claude.com/docs/en/agent-sdk/python.md"
DOC_TS = "https://code.claude.com/docs/en/agent-sdk/typescript.md"
DOC_STREAM = "https://code.claude.com/docs/en/agent-sdk/streaming-output"
DOC_TODO = "https://code.claude.com/docs/en/agent-sdk/todo-tracking"

instances = [
    {
        "id": "doc_sdk_python_thinking_config_adaptive",
        "class": "AgentSDK",
        "label": "ThinkingConfigAdaptive: Python SDK adaptive-thinking configuration TypedDict",
        "license_status": "official-public-docs-derived",
        "permissions": "Public SDK type contract; model and provider availability of adaptive thinking remain governed by the provider/model configuration.",
        "summary": "Official Python Agent SDK reference: ThinkingConfigAdaptive is the adaptive variant of the ThinkingConfig union. Its public fields are type=\"adaptive\" and an optional display value; Claude adaptively decides when to think. This entry records the public type boundary only, not internal reasoning budget behavior.",
        "sources": [DOC_PY],
        "attributes": {"origin": "official-public-docs", "language": "Python", "concept": "thinking-config", "variant": "adaptive"},
    },
    {
        "id": "doc_sdk_python_thinking_config_enabled",
        "class": "AgentSDK",
        "label": "ThinkingConfigEnabled: Python SDK enabled-thinking token-budget configuration TypedDict",
        "license_status": "official-public-docs-derived",
        "permissions": "Public SDK type contract; thinking availability, budget enforcement and provider limits remain outside this local type definition.",
        "summary": "Official Python Agent SDK reference: ThinkingConfigEnabled enables thinking with a specific token budget. Public fields are type=\"enabled\", budget_tokens, and an optional display value. The entry records the documented configuration shape; it does not expose the internal thinking algorithm.",
        "sources": [DOC_PY],
        "attributes": {"origin": "official-public-docs", "language": "Python", "concept": "thinking-config", "variant": "enabled"},
    },
    {
        "id": "doc_sdk_python_thinking_config_disabled",
        "class": "AgentSDK",
        "label": "ThinkingConfigDisabled: Python SDK disabled-thinking configuration TypedDict",
        "license_status": "official-public-docs-derived",
        "permissions": "Public SDK type contract; disabling thinking may still be unavailable where the model or provider does not permit it.",
        "summary": "Official Python Agent SDK reference: ThinkingConfigDisabled turns thinking off where allowed. Its public field is type=\"disabled\". This entry preserves the provider/model boundary noted in the documentation and does not claim every backend supports disabled thinking.",
        "sources": [DOC_PY],
        "attributes": {"origin": "official-public-docs", "language": "Python", "concept": "thinking-config", "variant": "disabled"},
    },
    {
        "id": "doc_sdk_python_conversation_session",
        "class": "AgentSDK",
        "label": "ConversationSession: Python SDK single-conversation session wrapper over ClaudeSDKClient",
        "license_status": "official-public-docs-derived",
        "permissions": "Public sample/session wrapper; repository, file and command access inside the wrapped client still follow the session permission policy.",
        "summary": "Official Python Agent SDK reference: ConversationSession maintains one conversation session with Claude. It owns a ClaudeSDKClient and tracks turn_count; start connects the client and preserves conversation context across the wrapper's conversational commands. The entry records the public session-wrapper role, not internal transcript storage.",
        "sources": [DOC_PY],
        "attributes": {"origin": "official-public-docs", "language": "Python", "concept": "conversation-session"},
    },
    {
        "id": "doc_sdk_python_context_usage_response",
        "class": "AgentSDK",
        "label": "ContextUsageResponse: Python SDK response carrying session context-window usage",
        "license_status": "official-public-docs-derived",
        "permissions": "Public SDK response type; usage exposure follows the calling application's SDK session and telemetry configuration.",
        "summary": "Official Python Agent SDK reference: get_context_usage returns a ContextUsageResponse describing the session's context-window usage. This entry records the public response boundary for context-usage reads; internal compaction bookkeeping and cache implementation are not modeled.",
        "sources": [DOC_PY],
        "attributes": {"origin": "official-public-docs", "language": "Python", "concept": "context-usage"},
    },
    {
        "id": "doc_sdk_python_mcp_status_response",
        "class": "AgentSDK",
        "label": "McpStatusResponse: Python SDK response returned by get_mcp_status",
        "license_status": "official-public-docs-derived",
        "permissions": "Public SDK status response; MCP server configuration, tool access and enabled/disabled state remain governed by MCP and session permission rules.",
        "summary": "Official Python Agent SDK reference: McpStatusResponse is the response type returned by get_mcp_status for connected MCP servers. The entry records this public status-response boundary; it does not model server process internals or tool discovery beyond the documented configuration.",
        "sources": [DOC_PY],
        "attributes": {"origin": "official-public-docs", "language": "Python", "concept": "mcp-status"},
    },
    {
        "id": "doc_sdk_python_mcp_server_status_config",
        "class": "AgentSDK",
        "label": "McpServerStatusConfig: reported MCP server configuration union across transports and proxy variant",
        "license_status": "official-public-docs-derived",
        "permissions": "Public reported configuration type; credentials, headers and enabled server access remain protected by the documented permission and configuration boundaries.",
        "summary": "Official Python Agent SDK reference: McpServerStatusConfig reports an MCP server's configuration. It unions stdio, SSE, HTTP and in-process SDK transport variants plus an output-only claude.ai proxy variant. The entry records the public configuration union; secret values are not described or stored.",
        "sources": [DOC_PY],
        "attributes": {"origin": "official-public-docs", "language": "Python", "concept": "mcp-server-status-config"},
    },
    {
        "id": "doc_sdk_python_task_started_message",
        "class": "AgentSDK",
        "label": "TaskStartedMessage: Python SDK background-task start stream message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public stream-message type; background task execution and tool access remain bounded by the host session's permissions.",
        "summary": "Official Python Agent SDK reference: TaskStartedMessage is emitted when a background task starts. A background task covers anything tracked outside the main turn, such as a backgrounded Bash command, a Monitor watch, a subagent spawned by the Agent tool, or a remote agent. Public fields include task_id, description, uuid, session_id and optional tool_use_id; the entry does not model the task scheduler internals.",
        "sources": [DOC_PY, DOC_TODO],
        "attributes": {"origin": "official-public-docs", "language": "Python", "concept": "task-message", "message_type": "TaskStartedMessage"},
    },
    {
        "id": "doc_sdk_python_task_progress_message",
        "class": "AgentSDK",
        "label": "TaskProgressMessage: Python SDK periodic background-task progress stream message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public stream-message type; progress reporting does not grant additional background-task or repository permissions.",
        "summary": "Official Python Agent SDK reference: TaskProgressMessage is emitted periodically with progress updates for a running background task. Public fields include task_id, description, TaskUsage, uuid and session_id. The entry records the documented progress message boundary, not internal progress polling or task lifecycle queues.",
        "sources": [DOC_PY, DOC_TODO],
        "attributes": {"origin": "official-public-docs", "language": "Python", "concept": "task-message", "message_type": "TaskProgressMessage"},
    },
    {
        "id": "doc_sdk_ts_task_updated_message",
        "class": "AgentSDK",
        "label": "SDKTaskUpdatedMessage: TypeScript SDK background-task update stream message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public TypeScript stream-message contract; background task control still follows the SDK session permission model.",
        "summary": "Official TypeScript Agent SDK streaming reference: SDKTaskUpdatedMessage is part of the task-message stream for an updated background task. It complements SDKTaskStartedMessage and SDKTaskProgressMessage. This entry records the public message-type boundary only.",
        "sources": [DOC_TS, DOC_STREAM],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "task-message", "message_type": "SDKTaskUpdatedMessage"},
    },
    {
        "id": "doc_sdk_ts_background_tasks_changed_message",
        "class": "AgentSDK",
        "label": "SDKBackgroundTasksChangedMessage: TypeScript SDK background-task collection change message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public stream-message contract; starting, stopping or inspecting background tasks remains controlled by the host session and SDK permission policy.",
        "summary": "Official TypeScript Agent SDK streaming reference: SDKBackgroundTasksChangedMessage reports when the background-task collection changes alongside the individual task messages. The entry records the public change-notification boundary, not internal task registry storage.",
        "sources": [DOC_TS, DOC_STREAM],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "background-task-message", "message_type": "SDKBackgroundTasksChangedMessage"},
    },
    {
        "id": "doc_sdk_ts_plugin_install_message",
        "class": "AgentSDK",
        "label": "SDKPluginInstallMessage: TypeScript SDK plugin-install lifecycle stream message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public plugin lifecycle message; plugin installation, marketplace access and enabled plugins remain subject to documented plugin and permission boundaries.",
        "summary": "Official TypeScript Agent SDK reference: SDKPluginInstallMessage appears in the SDK message stream for the plugin-install lifecycle. The entry records this public message boundary; plugin package contents, marketplace provenance and installation internals are not modeled beyond the documentation.",
        "sources": [DOC_TS, DOC_STREAM],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "plugin-message", "message_type": "SDKPluginInstallMessage"},
    },
    {
        "id": "doc_sdk_ts_commands_changed_message",
        "class": "AgentSDK",
        "label": "SDKCommandsChangedMessage: TypeScript SDK mid-session command-list change message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public stream-message contract; command availability still reflects the session configuration, enabled plugins and permission boundaries.",
        "summary": "Official TypeScript Agent SDK reference: supportedCommands returns available commands; from Agent SDK v0.3.216 the list reflects mid-session command changes and SDKCommandsChangedMessage carries that stream notification. The entry records the public command-change boundary, not internal command registration.",
        "sources": [DOC_TS, DOC_STREAM],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "command-message", "message_type": "SDKCommandsChangedMessage", "min_sdk_version": "0.3.216"},
    },
    {
        "id": "doc_sdk_ts_session_state_changed_message",
        "class": "AgentSDK",
        "label": "SDKSessionStateChangedMessage: TypeScript SDK session-state transition message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public session-state message; state-event emission and session lifecycle access follow the documented SDK and session configuration.",
        "summary": "Official TypeScript Agent SDK reference: SDKSessionStateChangedMessage lists the states carried when session state changes. Python arrives at equivalent session_state_changed information through a SystemMessage subtype; enabling session state events uses the documented environment switch. The entry records the public state-transition boundary.",
        "sources": [DOC_TS, DOC_PY],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "session-state-message", "message_type": "SDKSessionStateChangedMessage"},
    },
    {
        "id": "doc_sdk_ts_rate_limit_event",
        "class": "AgentSDK",
        "label": "SDKRateLimitEvent: TypeScript SDK rate-limit status change stream event",
        "license_status": "official-public-docs-derived",
        "permissions": "Public stream event; rate-limit policy, retry handling and account limits remain governed by the provider and SDK client configuration.",
        "summary": "Official TypeScript Agent SDK streaming reference: SDKRateLimitEvent appears in the message stream when rate-limit status changes, matching the public Python RateLimitEvent concept for the corresponding language. The entry records the event boundary; internal backoff and quota storage are not modeled.",
        "sources": [DOC_TS, DOC_STREAM],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "rate-limit-event", "message_type": "SDKRateLimitEvent"},
    },
    {
        "id": "doc_sdk_ts_usage_report",
        "class": "AgentSDK",
        "label": "SDKUsageReport: TypeScript SDK usage report attached to an assistant message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public usage-report field; reported usage estimates do not constitute authoritative billing, and exposure follows application telemetry configuration.",
        "summary": "Official TypeScript Agent SDK reference: an SDKAssistantMessage can carry usage_report as an SDKUsageReport, alongside context_usage and message-level usage. The entry records this public usage-report attachment boundary; billing authority remains outside the SDK result type.",
        "sources": [DOC_TS],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "usage-report", "type_name": "SDKUsageReport"},
    },
    {
        "id": "doc_sdk_ts_permission_denial",
        "class": "PermissionBoundary",
        "label": "SDKPermissionDenial: TypeScript SDK permission-denial record attached to a result",
        "license_status": "official-public-docs-derived",
        "permissions": "Public permission-denial record; denial does not change repository, file, command or network permissions beyond the host policy.",
        "summary": "Official TypeScript Agent SDK reference: SDKResultMessage results expose permission_denials as SDKPermissionDenial records. The entry models the public denial record attached to a result; it preserves the boundary that permission decisions remain controlled by the configured tool, directory and session policy.",
        "sources": [DOC_TS],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "permission-denial", "type_name": "SDKPermissionDenial"},
    },
    {
        "id": "doc_sdk_ts_mcp_server_provenance",
        "class": "Protocol",
        "label": "McpServerProvenance: MCP serving server name and configuration-source provenance for an mcp__ tool",
        "license_status": "official-public-docs-derived",
        "permissions": "Public provenance metadata; it identifies where an MCP server definition came from and does not grant access to server internals, credentials or host files.",
        "summary": "Official TypeScript Agent SDK reference: for an mcp__* tool, the permission request's mcpServer field names the serving MCP server and its definition source using McpServerProvenance; the field is absent for non-MCP tools. Requires Agent SDK v0.3.274 or later. This entry records provenance only, not a compatibility or endorsement claim.",
        "sources": [DOC_TS],
        "attributes": {"origin": "official-public-docs", "concept": "mcp-server-provenance", "type_name": "McpServerProvenance", "min_sdk_version": "0.3.274"},
    },
    {
        "id": "doc_sdk_ts_mcp_server_tool_policy",
        "class": "Protocol",
        "label": "McpServerToolPolicy: approval-or-deny policy entry for one in-process SDK MCP server tool",
        "license_status": "official-public-docs-derived",
        "permissions": "Public tool-policy entry; requiring approval or denying a tool still enforces the host session's permission boundary and MCP server configuration.",
        "summary": "Official TypeScript Agent SDK reference: McpSdkServerConfigWithInstance accepts an optional tools list of McpServerToolPolicy entries. A policy entry names a server tool so its calls can require approval or be denied. The entry records the public policy shape; internal MCP tool execution is not modeled.",
        "sources": [DOC_TS],
        "attributes": {"origin": "official-public-docs", "concept": "mcp-server-tool-policy", "type_name": "McpServerToolPolicy"},
    },
    {
        "id": "doc_sdk_ts_mcp_set_servers_result",
        "class": "AgentSDK",
        "label": "McpSetServersResult: TypeScript SDK result returned by setMcpServers",
        "license_status": "official-public-docs-derived",
        "permissions": "Public SDK method result; replacing MCP servers remains bounded by session permissions, server configuration policy and documented tool access.",
        "summary": "Official TypeScript Agent SDK reference: setMcpServers replaces the configured MCP servers and returns McpSetServersResult. The entry records this public result-type boundary; configuration replacement, server startup and tool connection internals are not described here.",
        "sources": [DOC_TS],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "mcp-server-configuration", "type_name": "McpSetServersResult"},
    },
    {
        "id": "doc_sdk_ts_permission_update_destination",
        "class": "PermissionBoundary",
        "label": "PermissionUpdateDestination: TypeScript SDK destination where a permission update is written",
        "license_status": "official-public-docs-derived",
        "permissions": "Public update destination boundary; local, user and project settings destinations and write access still follow the configured settings permission model.",
        "summary": "Official TypeScript Agent SDK reference: PermissionUpdate carries a destination: PermissionUpdateDestination alongside rule, mode or directory update operations. The entry records the public destination type for permission updates; it does not expose settings-file encryption or internal rule storage.",
        "sources": [DOC_TS],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "permission-update-destination", "type_name": "PermissionUpdateDestination"},
    },
    {
        "id": "doc_sdk_ts_config_scope",
        "class": "PermissionBoundary",
        "label": "ConfigScope: local, user or project configuration scope string union",
        "license_status": "official-public-docs-derived",
        "permissions": "Public configuration-scope union; scope selection does not itself authorize reading secrets or editing settings beyond the host permission policy.",
        "summary": "Official TypeScript Agent SDK reference: ConfigScope is the public type \"local\" | \"user\" | \"project\" identifying a configuration scope. The entry records this scope boundary; which files each scope resolves to remains governed by the documented settings system.",
        "sources": [DOC_TS],
        "attributes": {"origin": "official-public-docs", "language": "TypeScript", "concept": "config-scope", "type_name": "ConfigScope"},
    },
]

relations = [
    ("agent_sdk_python", "exposes", "doc_sdk_python_thinking_config_adaptive", "Python Agent SDK exposes the adaptive thinking configuration TypedDict."),
    ("agent_sdk_python", "exposes", "doc_sdk_python_thinking_config_enabled", "Python Agent SDK exposes the enabled thinking budget configuration TypedDict."),
    ("agent_sdk_python", "exposes", "doc_sdk_python_thinking_config_disabled", "Python Agent SDK exposes the disabled thinking configuration TypedDict."),
    ("agent_sdk_python", "exposes", "doc_sdk_python_conversation_session", "Python Agent SDK exposes the single-conversation ConversationSession wrapper."),
    ("agent_sdk_python", "exposes", "doc_sdk_python_context_usage_response", "Python Agent SDK exposes the context-usage response returned by get_context_usage."),
    ("agent_sdk_python", "exposes", "doc_sdk_python_mcp_status_response", "Python Agent SDK exposes the MCP status response returned by get_mcp_status."),
    ("agent_sdk_python", "exposes", "doc_sdk_python_mcp_server_status_config", "Python Agent SDK exposes the reported MCP server status configuration union."),
    ("doc_sdk_task_notification_message_stream_type", "integrates_with", "doc_sdk_python_task_started_message", "The documented Python task-notification stream family includes the background-task start message."),
    ("doc_sdk_python_task_usage", "integrates_with", "doc_sdk_python_task_progress_message", "TaskUsage is referenced by the periodic Python TaskProgressMessage carrying running background-task progress."),
    ("agent_sdk_typescript", "exposes", "doc_sdk_ts_task_updated_message", "TypeScript Agent SDK exposes the SDKTaskUpdatedMessage background-task update stream message."),
    ("agent_sdk_typescript", "exposes", "doc_sdk_ts_background_tasks_changed_message", "TypeScript Agent SDK exposes the SDKBackgroundTasksChangedMessage collection-change stream message."),
    ("agent_sdk_typescript", "exposes", "doc_sdk_ts_plugin_install_message", "TypeScript Agent SDK exposes the plugin-install lifecycle SDKPluginInstallMessage."),
    ("agent_sdk_typescript", "exposes", "doc_sdk_ts_commands_changed_message", "TypeScript Agent SDK exposes the SDKCommandsChangedMessage for mid-session command-list changes."),
    ("agent_sdk_typescript", "exposes", "doc_sdk_ts_session_state_changed_message", "TypeScript Agent SDK exposes the SDKSessionStateChangedMessage session-state transition message."),
    ("doc_sdk_python_rate_limit_event", "integrates_with", "doc_sdk_ts_rate_limit_event", "The Python rate-limit event concept corresponds to the TypeScript SDKRateLimitEvent stream event."),
    ("agent_sdk_typescript", "exposes", "doc_sdk_ts_usage_report", "TypeScript Agent SDK exposes the SDKUsageReport attached to an assistant message."),
    ("doc_sdk_python_permission_update", "integrates_with", "doc_sdk_ts_permission_denial", "Permission result and update documentation situate the TypeScript SDKPermissionDenial record attached to SDK results."),
    ("doc_sdk_python_mcp_sdk_server_config", "connects_via", "doc_sdk_ts_mcp_server_provenance", "In-process MCP server configuration relates to tool-provenance metadata identifying the serving server and definition source."),
    ("doc_sdk_python_mcp_sdk_server_config", "integrates_with", "doc_sdk_ts_mcp_server_tool_policy", "The in-process SDK MCP server configuration accepts the documented per-tool approval-or-deny policy entries."),
    ("agent_sdk_typescript", "exposes", "doc_sdk_ts_mcp_set_servers_result", "TypeScript Agent SDK exposes the McpSetServersResult returned when replacing configured MCP servers."),
    ("doc_sdk_python_permission_update", "integrates_with", "doc_sdk_ts_permission_update_destination", "The permission update operation references the TypeScript destination where the update is written."),
    ("doc_sdk_python_permission_update", "integrates_with", "doc_sdk_ts_config_scope", "Permission and settings documentation shares the local, user and project configuration-scope boundary."),
]

disk = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
prev_inst = {item["id"]: item for item in disk.get("instances", [])}
prev_rel = {(r["source_id"], r["relation"], r["target_id"]): r for r in disk.get("relations", [])}

added_instances = 0
for inst in instances:
    if inst["id"] not in prev_inst:
        prev_inst[inst["id"]] = inst
        added_instances += 1

added_relations = 0
for source, relation, target, note in relations:
    key = (source, relation, target)
    if key not in prev_rel:
        if source not in prev_inst or target not in prev_inst:
            raise SystemExit(f"dangling relation anchor: {source} -> {target}")
        source_label = prev_inst[source]["label"]
        target_label = prev_inst[target]["label"]
        prev_rel[key] = {
            "source_id": source,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target,
            "target_label": target_label,
            "channel_or_note": note,
        }
        added_relations += 1

disk["instances"] = list(prev_inst.values())
disk["relations"] = list(prev_rel.values())
ONTOLOGY.write_text(json.dumps(disk, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"total_instances={len(disk['instances'])} total_relations={len(disk['relations'])}")
