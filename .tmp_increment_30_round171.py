#!/usr/bin/env python3
"""Round 171 phase-30 ABox increment: dedupe against fresh disk JSON, then add
only official TypeScript Agent SDK documentation-derived concepts with closed relations."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
TS_DOC = "https://code.claude.com/docs/en/agent-sdk/typescript"

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

new_instances = [
    {
        "id": "doc_sdk_ts_session_writes_lost_message",
        "class": "AgentSDK",
        "label": "SDKSessionWritesLostMessage: system message reporting transcript or global-config writes lost on ENOSPC/EDQUOT",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: SDKSessionWritesLostMessage is a system message with subtype session_writes_lost when Claude Code could not save changes to ~/.claude.json or part of a session transcript because the disk or disk quota was full. The documented fields are error_code (ENOSPC or EDQUOT), lost (transcript and/or global_config), optional transcript_session_ids, uuid and session_id; global_config identifies ~/.claude.json. Boundary: this is a diagnostic reporting channel; it does not reconstruct missing transcript lines, restore configuration, or grant filesystem write access. Recovery requires freeing space before the next run.",
        "permissions": "公开文档描述的 SDK 落盘失败诊断消息；消息只说明缺失范围，不绕过文件系统权限、配额或沙箱写入限制。",
        "sources": [TS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "SDKSessionWritesLostMessage session_writes_lost ENOSPC/EDQUOT transcript and global_config loss record",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_sdk_ts_context_usage_category",
        "class": "AgentSDK",
        "label": "SDKContextUsageCategory: one /context usage-by-category row classified by kind rather than display name",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: SDKContextUsageCategory carries one row of the /context usage-by-category breakdown. Fields are name (display row name such as Messages), tokens (row token count; zero-token rows are allowed) and kind (used, free, buffer or deferred). Rows must be classified by kind, not by the localized display name: used occupies the context window, free is the remaining window, buffer is the compaction reserve, and deferred lists tool schemas held outside the window and excluded from the usage calculation. Boundary: this records public context-usage attribution diagnostics; it does not expose an internal model algorithm or weight.",
        "permissions": "公开文档描述的上下文用量分类行；分类诊断用于展示与容量判断，不代表模型内部推理结构或训练算法。",
        "sources": [TS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "SDKContextUsageCategory name tokens kind used free buffer deferred context usage row",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_sdk_ts_message_origin",
        "class": "AgentSDK",
        "label": "SDKMessageOrigin: provenance kind assigned to a user-role message and copied onto its result message",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: SDKMessageOrigin appears as origin on SDKUserMessage; the SDKResultMessage for a turn carries the origin Claude Code assigned to the triggering user message. Documented kinds are human, channel, peer, task-notification, coordinator, auto-continuation and unclassified. A host application may set human and the scheduled-trigger task-notification form; other reserved kinds are left to Claude Code and Anthropic servers. Peer fields identify another in-process teammate or cross-session session; channel identifies an incoming MCP server message. Boundary: origin metadata records provenance for routing and debugging; it does not establish sender approval, identity verification, transcript integrity, or content trust, and session permissions and team/peer message boundaries still apply.",
        "permissions": "公开文档描述的消息来源元数据；来源标注不能替代人工/权限审批，也不证明对端身份已验证或消息内容可信赖。",
        "sources": [TS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "SDKMessageOrigin human channel peer task-notification coordinator auto-continuation unclassified provenance kinds",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_sdk_ts_user_message_replay",
        "class": "AgentSDK",
        "label": "SDKUserMessageReplay: replayed injected user turn with required UUID and isReplay flag",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: SDKUserMessageReplay represents a replayed user message with a required UUID. Its documented fields are session_id, message, parent_tool_use_id, optional isSynthetic, client_composed, tool_use_result and origin, plus the constant isReplay: true. A user turn injected from outside the session whose origin kind is peer or channel reaches the stream as a replay, whether it was delivered during an active turn or started a new turn while the session was idle. Boundary: replay preserves transcript and provenance presentation; it does not imply a fresh direct user approval or override the originating peer/channel permission review.",
        "permissions": "公开文档描述的注入消息重放流类型；重放记录不代表用户重新确认，也不放宽跨会话、代理或 MCP 通道的权限边界。",
        "sources": [TS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "SDKUserMessageReplay required UUID session_id parent_tool_use_id origin peer channel replay stream message",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_sdk_ts_mcp_claude_ai_proxy_config",
        "class": "AgentSDK",
        "label": "McpClaudeAIProxyServerConfig: Claude.ai-proxied MCP server record with proxy type, URL and id",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: McpClaudeAIProxyServerConfig is the MCP server record for a server proxied through Claude.ai. The documented shape has type claudeai-proxy, url and id. Boundary: this is a proxied server reporting/configuration record; it does not authorize local tool calls, bypass the MCP client-to-server trust model, or remove server-side data permissions.",
        "permissions": "公开文档描述的 Claude.ai 代理 MCP 服务器记录；代理通道不改变工具审批、沙箱隔离与远端服务器授权边界。",
        "sources": [TS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "McpClaudeAIProxyServerConfig claudeai-proxy url id proxied MCP server record",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_sdk_ts_agent_mcp_server_spec",
        "class": "AgentSDK",
        "label": "AgentMcpServerSpec: subagent-available MCP server reference name or inline process-transport server configuration",
        "license_status": "official-public-docs-derived",
        "summary": "Official TypeScript Agent SDK reference: AgentMcpServerSpec specifies MCP servers available to a subagent. It may be a string naming a server from the parent mcpServers configuration, or an inline record mapping server names to process-transport configurations: stdio, SSE, HTTP or SDK in-process server config. Boundary: the spec delegates which servers appear to the subagent; tool approval, sandbox isolation, workspace trust and server-side authorization remain separate official boundaries.",
        "permissions": "公开文档描述的子代理 MCP 服务器清单规格；可用服务器声明不等于工具已获批，子代理仍受权限模式、沙箱与信任范围约束。",
        "sources": [TS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "AgentMcpServerSpec string parent mcpServers name or inline stdio SSE HTTP SDK subagent MCP configuration",
            "provenance_source": "official-doc",
        },
    },
]

new_relations = [
    ("class:AgentSDK", "instance_of", "doc_sdk_ts_session_writes_lost_message", "TBox classification edge"),
    ("doc_sdk_ts_session_writes_lost_message", "integrates_with", "doc_session_plaintext_jsonl_transcript_disk_record", "Lost transcript writes are reported against the on-disk JSONL transcript record"),
    ("doc_sdk_ts_session_writes_lost_message", "integrates_with", "doc_troubleshooting_disk_full_error_class", "The message belongs to the official disk-full and quota-exhausted troubleshooting category"),
    ("doc_sdk_ts_session_writes_lost_message", "constrained_by", "boundary_permission_sandbox", "Diagnostic write-loss reporting does not relax filesystem permission or sandbox write boundaries"),

    ("class:AgentSDK", "instance_of", "doc_sdk_ts_context_usage_category", "TBox classification edge"),
    ("doc_sdk_ts_context_usage_category", "integrates_with", "doc_sdk_ts_usage_report", "Category rows feed the TypeScript SDK assistant-message usage report"),
    ("doc_sdk_ts_context_usage_category", "integrates_with", "doc_sdk_python_context_usage_response", "Context-usage category attribution parallels the Python SDK context-usage response record"),

    ("class:AgentSDK", "instance_of", "doc_sdk_ts_message_origin", "TBox classification edge"),
    ("doc_sdk_ts_message_origin", "integrates_with", "doc_sdk_user_message_object", "Origin is carried on the SDK user-role message object"),
    ("doc_sdk_ts_message_origin", "integrates_with", "doc_sdk_task_notification_message_stream_type", "task-notification origin distinguishes injected scheduled or background-task follow-up turns"),
    ("doc_sdk_ts_message_origin", "constrained_by", "doc_agent_team_permissions_agent_messages", "Peer and coordinator provenance remains subordinate to agent-team message approval boundaries"),

    ("class:AgentSDK", "instance_of", "doc_sdk_ts_user_message_replay", "TBox classification edge"),
    ("doc_sdk_ts_user_message_replay", "integrates_with", "doc_sdk_user_message_object", "Replay message is a user-role SDK message stream variant"),
    ("doc_sdk_ts_user_message_replay", "integrates_with", "doc_sdk_ts_message_origin", "Replayed peer/channel turn preserves the originating message origin"),
    ("doc_sdk_ts_user_message_replay", "integrates_with", "sdk_cap_sessions", "Replay presentation supports injected-turn continuity within an SDK session"),

    ("class:AgentSDK", "instance_of", "doc_sdk_ts_mcp_claude_ai_proxy_config", "TBox classification edge"),
    ("doc_sdk_ts_mcp_claude_ai_proxy_config", "integrates_with", "doc_sdk_python_mcp_server_config_union", "Proxy record sits alongside the documented MCP server configuration union"),
    ("doc_sdk_ts_mcp_claude_ai_proxy_config", "connects_via", "mcp_protocol", "Proxied server record participates through the Model Context Protocol connection boundary"),
    ("doc_sdk_ts_mcp_claude_ai_proxy_config", "constrained_by", "doc_subagent_mcp_trust_boundary", "Proxy channel does not remove MCP workspace trust and server authorization constraints"),

    ("class:AgentSDK", "instance_of", "doc_sdk_ts_agent_mcp_server_spec", "TBox classification edge"),
    ("doc_sdk_ts_agent_mcp_server_spec", "integrates_with", "doc_sdk_programmatic_agent_definition_agents_param", "MCP server spec is part of the programmatic subagent/agent definition contract"),
    ("doc_sdk_ts_agent_mcp_server_spec", "integrates_with", "doc_sdk_subagent_context_isolation", "Declared servers attach to the isolated subagent runtime context"),
    ("doc_sdk_ts_agent_mcp_server_spec", "connects_via", "mcp_protocol", "Subagent-available servers communicate through MCP"),
    ("doc_sdk_ts_agent_mcp_server_spec", "constrained_by", "doc_subagent_mcp_trust_boundary", "Inline or named MCP server specification remains subject to subagent trust boundaries"),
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
        missing = [f for f in ("id", "class", "label", "license_status", "summary", "sources") if not inst.get(f)]
        if missing:
            raise SystemExit(f"reject {inst['id']}: missing {missing}")
        instances[inst["id"]] = inst
        added_instances.append(inst)

    anchors = set(instances)
    for source, relation, target, note in new_relations:
        key = (source, relation, target)
        if key in relation_keys:
            continue
        if relation != "instance_of":
            if source not in anchors or target not in anchors:
                raise SystemExit(f"reject dangling relation {key}")
        elif target not in anchors:
            raise SystemExit(f"reject missing instance_of target {target}")
        source_label = instances.get(source, {}).get("label", source)
        target_label = instances[target]["label"]
        added_relations.append(
            {
                "source_id": source,
                "source_label": source_label,
                "relation": relation,
                "relation_label": relation.replace("_", " "),
                "target_id": target,
                "target_label": target_label,
                "channel_or_note": note,
            }
        )
        relation_keys.add(key)

    ontology["instances"] = list(instances.values())
    ontology["relations"] = ontology.get("relations", []) + added_relations

    ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
    print(f"disk_instances={len(ontology['instances'])} disk_relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
