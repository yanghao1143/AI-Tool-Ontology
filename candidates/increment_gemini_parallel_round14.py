#!/usr/bin/env python3
"""Gemini parallel phase round 14: add verified official ADK and Gemini CLI concepts.

Only public Google/ADK documentation and official Gemini CLI documentation are used.
No TBox class, relation signature, or boundary definition is changed.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ADK_HOME = "https://google.github.io/adk-docs/"
CLI_HOME = "https://google-gemini.github.io/gemini-cli/docs/"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {item["id"] for item in ont["instances"]}
existing_labels = {item.get("label", "") for item in ont["instances"]}
existing_triples = {
    (rel["source_id"], rel["relation"], rel["target_id"]) for rel in ont["relations"]
}
anchors = {item["id"]: item for item in ont["instances"]}

required_anchors = ["agent_google_adk", "product_gemini_cli"]
for anchor_id in required_anchors:
    if anchor_id not in anchors:
        raise SystemExit(f"missing anchor {anchor_id}")

new_instances = [
    {
        "id": "cap_adk_agent_routing",
        "class": "Capability",
        "label": "ADK RoutedAgent runtime agent routing",
        "license_status": "official-documentation-capability",
        "summary": "ADK RoutedAgent 提供运行时代理路由：路由函数接收可用代理映射与当前上下文，返回本次调用应执行的代理键；支持错误回退等路由策略。它区别于 Sequential/Parallel 等固定流水线工作流代理，也区别于 LLM 自主选择子代理的委派。",
        "sources": [ADK_HOME + "agents/routing/"],
        "attributes": {"framework": "ADK", "capability_kind": "agent-routing", "implementation": "RoutedAgent"},
    },
    {
        "id": "cap_adk_model_routing",
        "class": "Capability",
        "label": "ADK RoutedLlm runtime model routing",
        "license_status": "official-documentation-capability",
        "summary": "ADK RoutedLlm 为 LlmAgent 提供运行时模型选择：路由函数接收可用模型映射与当前 LlmRequest，返回本次调用使用的模型键；仅模型随路由变化时使用 RoutedLlm，若还需切换指令、工具或子代理则使用 RoutedAgent。所选模型在产出首个响应前失败时，路由函数按错误上下文再次参与回退选择。",
        "sources": [ADK_HOME + "agents/models/routing/"],
        "attributes": {"framework": "ADK", "capability_kind": "model-routing", "implementation": "RoutedLlm"},
    },
    {
        "id": "cap_adk_service_registration",
        "class": "Capability",
        "label": "ADK custom service registration for sessions, artifacts, memory and A2A stores",
        "license_status": "official-documentation-capability",
        "summary": "ADK 服务注册机制允许接入自定义会话、制品、记忆与 Agent2Agent 任务存储后端；简单构造器服务可通过 services.yaml 声明，需要初始化或复杂逻辑的服务可通过 services.py 注册。本条目只记录公开文档描述的注册类别与配置方式，不收录内部存储密钥或实现常量。",
        "sources": [ADK_HOME + "agents/service-registration/"],
        "attributes": {
            "framework": "ADK",
            "capability_kind": "service-registration",
            "registered_services": ["session", "artifact", "memory", "A2A task store"],
            "configuration_files": ["services.yaml", "services.py"],
        },
    },
    {
        "id": "cap_adk_a2a_reliability_extension",
        "class": "Capability",
        "label": "ADK A2A extension for message and remote-agent reliability",
        "license_status": "official-documentation-capability",
        "summary": "ADK 的 A2A 可靠性扩展更新 A2aAgentExecutor 执行实现，用于避免用户消息在任务历史中重复、防止远程代理输出被误分类为思考事件，并保留嵌套子代理树中的远程 ADK 输出；扩展说明代理间 A2A 通道与 MCP 工具连接通道分属不同建模边界。",
        "sources": [ADK_HOME + "a2a/a2a-extension/"],
        "attributes": {"framework": "ADK", "protocol": "A2A", "reliability_points": ["message duplication", "output misclassification", "remote sub-agent data loss"]},
    },
    {
        "id": "tool_gemini_cli_tools_api",
        "class": "Tool",
        "label": "Gemini CLI Core Tools API definition, registry and execution contract",
        "license_status": "official-documentation-capability",
        "summary": "Gemini CLI Core（packages/core）的 Tools API 定义、注册并执行扩展模型本地环境交互能力的工具。BaseTool 契约包含唯一名称、展示名称、描述、参数 schema、参数校验、执行前描述、确认执行判断与 execute 返回 ToolResult；ToolRegistry 持有内置工具并可通过配置命令动态发现工具，MCP 发现路径与既有 MCP 协议边界分开建模。",
        "sources": [CLI_HOME + "core/tools-api.html"],
        "attributes": {"product": "Gemini CLI", "component": "packages/core", "registry": "ToolRegistry", "result_type": "ToolResult"},
    },
    {
        "id": "cap_gemini_cli_authentication_methods",
        "class": "Capability",
        "label": "Gemini CLI Google authentication entry methods",
        "license_status": "official-documentation-capability",
        "summary": "Gemini CLI 通过 Google 服务完成认证；公开文档列出交互式 Google 登录、Gemini API 密钥、Vertex AI、无头（非交互）模式与 Google Cloud Shell 等认证入口。账号、凭证格式、区域可用性与配额仍以 Google 官方文档和对应云服务条款为准；本条目不记录密钥、令牌或凭证解析内部常量。",
        "sources": [CLI_HOME + "get-started/authentication.html"],
        "attributes": {"product": "Gemini CLI", "auth_methods": ["Google interactive login", "Gemini API key", "Vertex AI", "headless non-interactive mode", "Google Cloud Shell"]},
    },
]

relations: list[dict[str, str]] = []


def add_rel(source_id: str, relation: str, target_id: str, note: str = "") -> None:
    key = (source_id, relation, target_id)
    if key in existing_triples:
        return
    source = anchors.get(source_id) or {}
    target = anchors.get(target_id) or {}
    metadata = {item["id"]: item["label"] for item in ont["ontology"]["relation_types"]}
    fallback_labels = {
        "instance_of": "归类为",
        "offers": "提供",
        "serves_backend_for": "作为后端服务于",
        "exposes_surface": "暴露接入面",
        "documented_by": "由公开文档说明",
    }
    relation_label = metadata.get(relation, fallback_labels.get(relation, relation))
    relations.append(
        {
            "source_id": source_id,
            "source_label": source.get("label", source_id),
            "relation": relation,
            "relation_label": relation_label,
            "target_id": target_id,
            "target_label": target.get("label", target_id),
            "channel_or_note": note,
        }
    )


added = []
for item in new_instances:
    if item["id"] in existing_ids:
        raise SystemExit(f"duplicate instance id {item['id']}")
    if item["label"] in existing_labels:
        raise SystemExit(f"duplicate instance label {item['label']}")
    ont["instances"].append(item)
    added.append(item)

anchors = {item["id"]: item for item in ont["instances"]}

for item in added:
    add_rel(f"class:{item['class']}", "instance_of", item["id"], "TBox class membership; official public Google documentation.")

adk_caps = [
    "cap_adk_agent_routing",
    "cap_adk_model_routing",
    "cap_adk_service_registration",
    "cap_adk_a2a_reliability_extension",
]
for cap_id in adk_caps:
    add_rel("agent_google_adk", "exposes", cap_id, "ADK exposes the documented runtime or framework capability.")

add_rel("product_gemini_cli", "exposes", "tool_gemini_cli_tools_api", "Gemini CLI Core exposes the Tools API contract for registered tools.")
add_rel("product_gemini_cli", "exposes", "cap_gemini_cli_authentication_methods", "Gemini CLI exposes the documented Google authentication entry methods.")

for rel in relations:
    ont["relations"].append(rel)

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"added instances={len(added)} relations={len(relations)}")
print("instance ids:", [item["id"] for item in added])
print(f"counts: {len(ont['instances'])} instances, {len(ont['relations'])} relations")
