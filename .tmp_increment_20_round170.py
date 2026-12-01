#!/usr/bin/env python3
"""Round 170 phase-20 ABox increment: dedupe against fresh disk JSON, then add
only official Agent SDK documentation-derived concepts with closed relations."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
PYTHON_DOC = "https://code.claude.com/docs/en/agent-sdk/python"
TYPESCRIPT_DOC = "https://code.claude.com/docs/en/agent-sdk/typescript"

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

new_instances = [
    {
        "id": "doc_sdk_python_list_sessions",
        "class": "AgentSDK",
        "label": "Python Agent SDK list_sessions(): enumerate stored sessions with directory, pagination and worktree filters",
        "license_status": "official-public-docs-derived",
        "summary": "Official Python Agent SDK reference: list_sessions() returns past sessions with metadata. The optional directory limits results to one project; limit and offset provide pagination; include_worktrees controls whether sessions from other worktree paths in a git repository are included. The call is synchronous and returns immediately; results are ordered by last_modified descending. Boundary: this read-only metadata method does not grant transcript access beyond the caller's SDK permissions.",
        "permissions": "公开文档描述的 Python SDK 会话元数据列举方法；会话内容读取、MCP 工具与命令执行仍受 SDK 权限流程和托管策略约束。",
        "sources": [PYTHON_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "Python list_sessions session enumeration: directory, limit, offset and include_worktrees filters",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_sdk_ts_warmquery_handle",
        "class": "AgentSDK",
        "label": "WarmQuery: prewarmed TypeScript SDK CLI-subprocess handle that accepts a later prompt",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: startup() spawns the CLI subprocess and completes the initialize handshake before a prompt is available. It returns a WarmQuery handle; the handle accepts a prompt later and writes it to the already-ready process, so the first query() avoids paying subprocess spawn and initialization cost inline. Boundary: prewarm only changes startup timing; it does not bypass permission approval, sandbox limits, MCP server setup, SessionStart hooks or session context loading. Messages held before the handshake complete are delivered when query() results are iterated.",
        "permissions": "公开文档描述的 SDK 进程预热句柄；预热不改变审批、沙箱、工具授权与会话初始化边界。",
        "sources": [TYPESCRIPT_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "TypeScript WarmQuery startup() prewarmed CLI subprocess and later prompt submission",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_sdk_ts_spare_process",
        "class": "AgentSDK",
        "label": "SpareProcess: prewarm spare TypeScript SDK CLI process claimed after its initialize handshake",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: prewarm() returns a SpareProcess ready to claim after initialization. A spare waits in a private temporary directory under the Claude Code config directory, or in options.cwd when supplied. Before claim(), it does not move to the future working directory, run SessionStart hooks, start stdio MCP servers, or load CLAUDE.md and git context. Claim cannot change prewarm values such as mcpServers, hooks, canUseTool, settingSources or plugins; a separate spare is kept for each differing option set. resume, continue and forkSession are rejected because a spare has no session yet. Boundary: this records the public spare-process lifecycle and pre-claim boundaries, not internal process scheduling.",
        "permissions": "公开文档描述的备用进程生命周期；不同配置须保留独立备用进程，工具与会话访问仍受权限边界约束。",
        "sources": [TYPESCRIPT_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "TypeScript SpareProcess prewarm spare: waiting directory, deferred hooks/MCP/context loading and fixed claim options",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_sdk_ts_mcp_toggle_server",
        "class": "AgentSDK",
        "label": "toggleMcpServer(): TypeScript SDK enables or disables an MCP server by name",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: toggleMcpServer(serverName, enabled) enables or disables an MCP server by name, using the same name resolution as reconnectMcpServer(). Disabling a server disconnects it and removes its tools. Boundary: the method changes connected MCP server availability; tool approval, sandbox isolation, resource access and server-side data permissions remain separate official boundaries.",
        "permissions": "公开文档描述的 SDK MCP 服务器开关方法；禁用服务器不等于撤销其历史工具访问授权，后续权限以重新连接和审批状态为准。",
        "sources": [TYPESCRIPT_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "TypeScript toggleMcpServer named enable/disable, disconnect and tool removal",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_sdk_ts_mcp_permission_mode_override",
        "class": "AgentSDK",
        "label": "setMcpPermissionModeOverride(): stricter per-MCP-server tool permission mode, or null to clear the override",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: setMcpPermissionModeOverride(serverName, mode) overrides the permission mode for one MCP server's tools with a stricter mode than the session, or clears the override with null. It is available only in streaming input mode. The documented use case is a session that skips per-action prompts while one server's tools should still be reviewed; the method requires TypeScript Agent SDK v0.3.187 or later. Boundary: this per-server stricter review layer does not replace session permissions, sandbox rules or MCP server-side authorization.",
        "permissions": "公开文档描述的单 MCP 服务器权限模式覆盖；仅可施加比会话更严格的模式，null 清除覆盖，不授予额外工具或数据访问。",
        "sources": [TYPESCRIPT_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "TypeScript setMcpPermissionModeOverride streaming-input strict per-MCP-server permission mode and null clear",
            "provenance_source": "official-doc",
            "required_sdk_version": "TypeScript Agent SDK v0.3.187 or later",
        },
    },
    {
        "id": "doc_sdk_assistant_message_user_message_uuid_reason",
        "class": "AgentSDK",
        "label": "Assistant-message user_message_uuid, user_message_uuids and resume_reason restart-continuation correlation fields",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: Claude Code sets user_message_uuid and user_message_uuids on the turn's first assistant message under the documented conditions. When a turn continues one interrupted by a restart, the assistant messages carrying those fields also carry resume_reason. Boundary: these are SDK message-contract correlation fields for message matching and resume continuity; they do not establish approval, model identity, transcript authenticity or content integrity beyond the documented message schema.",
        "permissions": "公开文档描述的消息元数据字段；关联字段用于排序、恢复和调试，不代表工具已获批或会话历史未被修改。",
        "sources": [TYPESCRIPT_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "Assistant message user_message_uuid/user_message_uuids correlation and resume_reason on restart-continued turns",
            "provenance_source": "official-doc",
        },
    },
]

new_relations = [
    {
        "source_id": "class:AgentSDK",
        "relation": "instance_of",
        "target_id": "doc_sdk_python_list_sessions",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_sdk_python_list_sessions",
        "relation": "integrates_with",
        "target_id": "doc_sdk_ts_list_sessions",
        "channel_or_note": "Parallel Python and TypeScript SDK stored-session enumeration APIs",
    },
    {
        "source_id": "doc_sdk_python_list_sessions",
        "relation": "integrates_with",
        "target_id": "doc_sdk_sessions_page",
        "channel_or_note": "Official SDK session lifecycle documentation anchor",
    },
    {
        "source_id": "class:AgentSDK",
        "relation": "instance_of",
        "target_id": "doc_sdk_ts_warmquery_handle",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_sdk_ts_warmquery_handle",
        "relation": "integrates_with",
        "target_id": "doc_sdk_hosting_subprocess_one_session_one_cli_process",
        "channel_or_note": "WarmQuery operates on the supervised CLI subprocess hosting model",
    },
    {
        "source_id": "doc_sdk_ts_warmquery_handle",
        "relation": "integrates_with",
        "target_id": "doc_sdk_single_shot_query_call_mode",
        "channel_or_note": "Prewarmed handle feeds the first single-shot query prompt",
    },
    {
        "source_id": "class:AgentSDK",
        "relation": "instance_of",
        "target_id": "doc_sdk_ts_spare_process",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_sdk_ts_spare_process",
        "relation": "integrates_with",
        "target_id": "doc_sdk_ts_warmquery_handle",
        "channel_or_note": "Related startup prewarm mechanisms: claimed spare process versus prompt-ready WarmQuery handle",
    },
    {
        "source_id": "doc_sdk_ts_spare_process",
        "relation": "integrates_with",
        "target_id": "doc_sdk_hosting_subprocess_one_session_one_cli_process",
        "channel_or_note": "SpareProcess lifecycle sits on the supervised CLI subprocess hosting model",
    },
    {
        "source_id": "class:AgentSDK",
        "relation": "instance_of",
        "target_id": "doc_sdk_ts_mcp_toggle_server",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_sdk_ts_mcp_toggle_server",
        "relation": "integrates_with",
        "target_id": "doc_sdk_ts_mcp_set_servers_result",
        "channel_or_note": "SDK MCP server control methods anchored to existing setServers result node",
    },
    {
        "source_id": "doc_sdk_ts_mcp_toggle_server",
        "relation": "integrates_with",
        "target_id": "tool_mcp_resources",
        "channel_or_note": "MCP server toggle affects the tool and resource pool exposed to the session",
    },
    {
        "source_id": "doc_sdk_ts_mcp_toggle_server",
        "relation": "connects_via",
        "target_id": "mcp_protocol",
        "channel_or_note": "MCP server control operates through the Model Context Protocol connection boundary",
    },
    {
        "source_id": "doc_sdk_ts_mcp_toggle_server",
        "relation": "constrained_by",
        "target_id": "boundary_permission_sandbox",
        "channel_or_note": "Server availability change does not relax permission or sandbox boundaries",
    },
    {
        "source_id": "class:AgentSDK",
        "relation": "instance_of",
        "target_id": "doc_sdk_ts_mcp_permission_mode_override",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_sdk_ts_mcp_permission_mode_override",
        "relation": "integrates_with",
        "target_id": "doc_sdk_ts_mcp_toggle_server",
        "channel_or_note": "Per-server permission override belongs with SDK MCP server lifecycle control",
    },
    {
        "source_id": "doc_sdk_ts_mcp_permission_mode_override",
        "relation": "integrates_with",
        "target_id": "tool_mcp_resources",
        "channel_or_note": "Override applies to tools supplied by the controlled MCP server",
    },
    {
        "source_id": "doc_sdk_ts_mcp_permission_mode_override",
        "relation": "constrained_by",
        "target_id": "boundary_permission_sandbox",
        "channel_or_note": "Strict per-server review layer remains subordinate to session permission and sandbox boundaries",
    },
    {
        "source_id": "class:AgentSDK",
        "relation": "instance_of",
        "target_id": "doc_sdk_assistant_message_user_message_uuid_reason",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_sdk_assistant_message_user_message_uuid_reason",
        "relation": "integrates_with",
        "target_id": "doc_sdk_agent_loop_message_types",
        "channel_or_note": "Correlation fields are part of the SDK assistant message contract",
    },
    {
        "source_id": "doc_sdk_assistant_message_user_message_uuid_reason",
        "relation": "integrates_with",
        "target_id": "sdk_cap_sessions",
        "channel_or_note": "Resume-reason fields support restart-continued session continuity",
    },
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in ontology.get("instances", [])}
    relation_keys = {
        (r["source_id"], r["relation"], r["target_id"])
        for r in ontology.get("relations", [])
    }

    added_instances: list[dict] = []
    added_relations: list[dict] = []

    for inst in new_instances:
        if inst["id"] in instances:
            continue
        missing = [
            f
            for f in ("id", "class", "label", "license_status", "summary", "sources")
            if not inst.get(f)
        ]
        if missing:
            raise SystemExit(f"reject {inst['id']}: missing {missing}")
        instances[inst["id"]] = inst
        added_instances.append(inst)

    anchors = set(instances)
    for rel in new_relations:
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        if key in relation_keys:
            continue
        if rel["relation"] != "instance_of":
            if rel["source_id"] not in anchors or rel["target_id"] not in anchors:
                raise SystemExit(f"reject dangling relation {key}")
        elif rel["target_id"] not in anchors:
            raise SystemExit(f"reject missing instance_of target {rel['target_id']}")
        source_label = instances.get(rel["source_id"], {}).get("label", rel["source_id"])
        target_label = instances[rel["target_id"]]["label"]
        added_relations.append(
            {
                "source_id": rel["source_id"],
                "source_label": source_label,
                "relation": rel["relation"],
                "relation_label": rel["relation"].replace("_", " "),
                "target_id": rel["target_id"],
                "target_label": target_label,
                "channel_or_note": rel["channel_or_note"],
            }
        )
        relation_keys.add(key)

    ontology["instances"] = list(instances.values())
    ontology["relations"] = ontology.get("relations", []) + added_relations

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
    print(f"disk_instances={len(ontology['instances'])} disk_relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
