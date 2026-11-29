#!/usr/bin/env python3
"""Phase 45 round 173: add missing TypeScript Agent SDK reference records."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
existing_targets = existing_ids

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SOURCE = "https://code.claude.com/docs/en/agent-sdk/typescript"

anchors = [
    "agent_sdk_typescript",
    "doc_sdk_ts_permission_update_destination",
    "doc_setting_api_key_helper_command",
    "doc_sdk_system_message_subtypes_init_compact_worker_info",
]
missing_anchors = [a for a in anchors if a not in existing_targets]
if missing_anchors:
    raise SystemExit(f"missing relation anchors: {missing_anchors}")

new_instances = [
    {
        "id": "doc_sdk_ts_permission_behavior",
        "class": "AgentSDK",
        "label": "PermissionBehavior：TypeScript SDK 权限更新行为类型",
        "license_status": "official-doc-derived",
        "summary": "官方 TypeScript SDK 参考：PermissionBehavior 是权限更新记录携带的行为分类，与 PermissionUpdate、PermissionUpdateDestination 同属 SDK 权限更新类型族。条目只记录公开类型契约与所属更新通道，不收录内部规则求值算法或未公开实现。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "agent-sdk/typescript",
            "topic": "TypeScript SDK PermissionBehavior permission-update behavior type",
        },
    },
    {
        "id": "doc_sdk_ts_api_key_source",
        "class": "AgentSDK",
        "label": "ApiKeySource：会话请求 API 密钥来源枚举（SDKSystemMessage init 的 apiKeySource）",
        "license_status": "official-doc-derived",
        "summary": "官方 TypeScript SDK 参考：ApiKeySource 记录当前会话请求所用 API 密钥的来源，作为 init 阶段 SDKSystemMessage 的 apiKeySource 字段上报；公开枚举覆盖环境变量、apiKeyHelper、/login 托管密钥、none 与 user 等来源。条目只标注认证来源类别与边界，不收录密钥值、令牌或轮换实现。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "agent-sdk/typescript",
            "topic": "TypeScript SDK ApiKeySource authentication provenance enum",
        },
    },
    {
        "id": "doc_sdk_ts_agent_info",
        "class": "AgentSDK",
        "label": "AgentInfo：supportedAgents() 返回的子代理描述记录",
        "license_status": "official-doc-derived",
        "summary": "官方 TypeScript SDK 参考：AgentInfo 是 supportedAgents() 返回的可用子代理描述记录，出现在初始化响应的 agents 数组中，用于向宿主暴露代理标识与可用代理信息。条目只记录公开返回记录的用途与挂载位置，不收录子代理内部调度或模型权重。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "agent-sdk/typescript",
            "topic": "TypeScript SDK AgentInfo subagent descriptor returned by supportedAgents",
        },
    },
    {
        "id": "doc_sdk_ts_model_info",
        "class": "AgentSDK",
        "label": "ModelInfo：supportedModels() 返回的模型展示描述记录",
        "license_status": "official-doc-derived",
        "summary": "官方 TypeScript SDK 参考：ModelInfo 是 supportedModels() 返回的模型展示描述记录，出现在初始化响应的 models 数组中，用于宿主展示可用模型及其公开标识信息。条目只记录公开描述记录的用途与位置，不收录模型内部算法、训练数据或未发布代号。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "agent-sdk/typescript",
            "topic": "TypeScript SDK ModelInfo model descriptor returned by supportedModels",
        },
    },
    {
        "id": "doc_sdk_ts_account_info",
        "class": "AgentSDK",
        "label": "AccountInfo：accountInfo() 返回的账号描述记录",
        "license_status": "official-doc-derived",
        "summary": "官方 TypeScript SDK 参考：AccountInfo 由 accountInfo() 查询返回，并出现在初始化响应的 account 字段中，承载宿主会话可见的公开账号描述信息。条目只记录公开类型记录与挂载位置，不收录订阅权益内部结构、凭证值或会话私有令牌。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "agent-sdk/typescript",
            "topic": "TypeScript SDK AccountInfo account descriptor returned by accountInfo",
        },
    },
    {
        "id": "doc_sdk_ts_slash_command",
        "class": "AgentSDK",
        "label": "SlashCommand：supportedCommands() 返回的斜杠命令描述记录",
        "license_status": "official-doc-derived",
        "summary": "官方 TypeScript SDK 参考：SlashCommand 是 supportedCommands() 返回的斜杠命令描述记录，出现在初始化响应的 commands 数组中，用于宿主展示会话可用命令。条目只记录公开命令描述记录的用途与位置，不收录命令脚本内部实现。",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "agent-sdk/typescript",
            "topic": "TypeScript SDK SlashCommand command descriptor returned by supportedCommands",
        },
    },
]

new_relations = [
    {
        "source_id": "doc_sdk_ts_permission_behavior",
        "relation": "integrates_with",
        "target_id": "agent_sdk_typescript",
        "channel_or_note": "权限更新行为类型挂接 TypeScript Agent SDK 参考层",
    },
    {
        "source_id": "doc_sdk_ts_permission_behavior",
        "relation": "integrates_with",
        "target_id": "doc_sdk_ts_permission_update_destination",
        "channel_or_note": "PermissionBehavior 与权限更新目的地记录同属 SDK 权限更新类型族",
    },
    {
        "source_id": "doc_sdk_ts_api_key_source",
        "relation": "integrates_with",
        "target_id": "agent_sdk_typescript",
        "channel_or_note": "密钥来源枚举挂接 TypeScript Agent SDK 参考层",
    },
    {
        "source_id": "doc_sdk_ts_api_key_source",
        "relation": "constrained_by",
        "target_id": "doc_setting_api_key_helper_command",
        "channel_or_note": "来源类别边界受 apiKeyHelper 命令凭证配置规则约束；条目不记录密钥值",
    },
    {
        "source_id": "doc_sdk_ts_agent_info",
        "relation": "integrates_with",
        "target_id": "agent_sdk_typescript",
        "channel_or_note": "子代理描述记录挂接 TypeScript Agent SDK 参考层",
    },
    {
        "source_id": "doc_sdk_ts_agent_info",
        "relation": "integrates_with",
        "target_id": "doc_sdk_system_message_subtypes_init_compact_worker_info",
        "channel_or_note": "AgentInfo 数组随 init 阶段系统消息初始化响应暴露",
    },
    {
        "source_id": "doc_sdk_ts_model_info",
        "relation": "integrates_with",
        "target_id": "agent_sdk_typescript",
        "channel_or_note": "模型描述记录挂接 TypeScript Agent SDK 参考层",
    },
    {
        "source_id": "doc_sdk_ts_model_info",
        "relation": "integrates_with",
        "target_id": "doc_sdk_system_message_subtypes_init_compact_worker_info",
        "channel_or_note": "ModelInfo 数组随 init 阶段系统消息初始化响应暴露",
    },
    {
        "source_id": "doc_sdk_ts_account_info",
        "relation": "integrates_with",
        "target_id": "agent_sdk_typescript",
        "channel_or_note": "账号描述记录挂接 TypeScript Agent SDK 参考层",
    },
    {
        "source_id": "doc_sdk_ts_account_info",
        "relation": "integrates_with",
        "target_id": "doc_sdk_system_message_subtypes_init_compact_worker_info",
        "channel_or_note": "AccountInfo 字段随 init 阶段系统消息初始化响应暴露",
    },
    {
        "source_id": "doc_sdk_ts_slash_command",
        "relation": "integrates_with",
        "target_id": "agent_sdk_typescript",
        "channel_or_note": "命令描述记录挂接 TypeScript Agent SDK 参考层",
    },
    {
        "source_id": "doc_sdk_ts_slash_command",
        "relation": "integrates_with",
        "target_id": "doc_sdk_system_message_subtypes_init_compact_worker_info",
        "channel_or_note": "SlashCommand 数组随 init 阶段系统消息初始化响应暴露",
    },
]

for inst in new_instances:
    if inst["id"] in existing_ids:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    if inst["label"] in existing_labels:
        raise SystemExit(f"duplicate instance label: {inst['label']}")
    instances.append(inst)

anchor_label = {i["id"]: i["label"] for i in instances}
for rel in new_relations:
    triple = (rel["source_id"], rel["relation"], rel["target_id"])
    if triple in existing_triples:
        continue
    if rel["target_id"] not in existing_targets:
        raise SystemExit(f"dangling relation target: {rel['target_id']}")
    relations.append(
        {
            "source_id": rel["source_id"],
            "source_label": anchor_label[rel["source_id"]],
            "relation": rel["relation"],
            "relation_label": rel["relation"],
            "target_id": rel["target_id"],
            "target_label": anchor_label[rel["target_id"]],
            "channel_or_note": rel["channel_or_note"],
        }
    )

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added {len(new_instances)} instances, {len(new_relations)} relations; total {len(instances)} instances, {len(relations)} relations")
