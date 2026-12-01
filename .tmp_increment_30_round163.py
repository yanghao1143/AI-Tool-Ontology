#!/usr/bin/env python3
"""Phase-30 round 163: append verified Python Agent SDK reference types only."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
PY_URL = "https://code.claude.com/docs/en/agent-sdk/python.md"

with ONTOLOGY.open(encoding="utf-8") as f:
    onto = json.load(f)

existing_ids = {i["id"] for i in onto["instances"]}
existing_labels = {i["label"].lower() for i in onto["instances"]}
existing_rel = {
    (r["source_id"], r["relation"], r["target_id"]) for r in onto["relations"]
}

new_specs = [
    {
        "id": "doc_sdk_python_cli_not_found_error",
        "label": "CLINotFoundError：Python Agent SDK 未找到 Claude Code CLI 异常",
        "summary": "官方 Python Agent SDK 参考：CLINotFoundError 在 Claude Code CLI 未安装或无法找到时抛出；只记录公开异常类型、触发条件与继承关系，不推断内部进程实现。",
        "attributes": {
            "language": "Python",
            "sdk": "Claude Agent SDK",
            "api_kind": "sdk-error",
            "extends": "CLIConnectionError",
        },
    },
    {
        "id": "doc_sdk_python_cli_connection_error",
        "label": "CLIConnectionError：Python Agent SDK 连接 Claude Code 失败异常",
        "summary": "官方 Python Agent SDK 参考：CLIConnectionError 在 SDK 与 Claude Code 的连接失败时抛出；记录公共异常入口与 ClaudeSDKError 继承关系，边界仅限公开 API 类型说明。",
        "attributes": {
            "language": "Python",
            "sdk": "Claude Agent SDK",
            "api_kind": "sdk-error",
            "extends": "ClaudeSDKError",
        },
    },
    {
        "id": "doc_sdk_python_cli_json_decode_error",
        "label": "CLIJSONDecodeError：Python Agent SDK JSON 解析或超缓冲消息异常",
        "summary": "官方 Python Agent SDK 参考：CLIJSONDecodeError 在 CLI 输出 JSON 解析失败，或单条 CLI 消息长度超过 max_buffer_size 时抛出；两类触发条件均来自公开参考文档。",
        "attributes": {
            "language": "Python",
            "sdk": "Claude Agent SDK",
            "api_kind": "sdk-error",
            "extends": "ClaudeSDKError",
        },
    },
    {
        "id": "doc_sdk_python_sdk_plugin_config",
        "label": "SdkPluginConfig：Python Agent SDK 插件加载配置",
        "summary": "官方 Python Agent SDK 参考：SdkPluginConfig 是用于 SDK 内加载插件的 TypedDict；公开字段为本地类型标记与路径，记录配置契约，不收录插件内部目录结构。",
        "attributes": {
            "language": "Python",
            "sdk": "Claude Agent SDK",
            "api_kind": "sdk-configuration",
            "fields": ["type: Literal[\"local\"]", "path: str"],
        },
    },
    {
        "id": "doc_sdk_python_hook_context",
        "label": "HookContext：Python Agent SDK 钩子回调上下文",
        "summary": "官方 Python Agent SDK 参考：HookContext 是传给钩子回调的上下文信息；公开参考列出可选 signal 字段，作为未来中止信号支持，当前不把未公开能力写成已实现事实。",
        "attributes": {
            "language": "Python",
            "sdk": "Claude Agent SDK",
            "api_kind": "hook-context",
            "fields": ["signal: Any | None"],
        },
    },
]

new_instances = []
new_relations = []

for spec in new_specs:
    if spec["id"] in existing_ids:
        continue
    if spec["label"].lower() in existing_labels:
        continue
    instance = {
        "id": spec["id"],
        "class": "AgentSDK",
        "label": spec["label"],
        "license_status": "official-doc-derived",
        "summary": spec["summary"],
        "sources": [PY_URL],
        "attributes": spec["attributes"],
    }
    new_instances.append(instance)
    target_label = spec["label"]

    instof_key = ("class:AgentSDK", "instance_of", spec["id"])
    if instof_key not in existing_rel:
        new_relations.append({
            "source_id": "class:AgentSDK",
            "source_label": "class:AgentSDK",
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": spec["id"],
            "target_label": target_label,
            "channel_or_note": "TBox AgentSDK 归类",
        })

    expose_key = ("agent_sdk_python", "exposes", spec["id"])
    if expose_key not in existing_rel:
        new_relations.append({
            "source_id": "agent_sdk_python",
            "source_label": "Claude Agent SDK (Python wrapper)",
            "relation": "exposes",
            "relation_label": "暴露能力",
            "target_id": spec["id"],
            "target_label": target_label,
            "channel_or_note": "官方 Python Agent SDK 参考文档记录的公开类型",
        })

onto["instances"].extend(new_instances)
onto["relations"].extend(new_relations)

with ONTOLOGY.open("w", encoding="utf-8") as f:
    json.dump(onto, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"added_instances={len(new_instances)} added_relations={len(new_relations)}")
print(f"total_instances={len(onto['instances'])} total_relations={len(onto['relations'])}")
