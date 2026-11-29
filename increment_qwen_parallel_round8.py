#!/usr/bin/env python3
"""Qwen parallel phase round 8: verified DashScope SDK source repositories and
Model Studio Managed Agents API surface.

Sources: official PyPI/npm provenance pages listing the upstream GitHub
repository, and Alibaba Cloud Model Studio official help documentation.
No TBox class, relation signature, or boundary changes.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

new_instances = [
    {
        "id": "repo_dashscope_sdk_python_github",
        "class": "RepositoryArtifact",
        "label": "dashscope/dashscope-sdk-python Official GitHub Repository",
        "license_status": "open-source-sdk-apache-2.0-verify-repository",
        "permissions": "SDK 源码许可证以官方仓库 LICENSE 为准（PyPI 元数据标注 Apache 2.0）；仓库制品不等同于 DashScope / Model Studio 商业 API 服务条款，API Key、计费与服务条款以阿里云官方文档为准。",
        "summary": "DashScope Python 官方客户端库 dashscope 的上游 GitHub 仓库，承载文本生成、多模态对话、Embedding、语音与应用调用等 SDK 源码与发布材料；2.0 起提供资源式 dashscope.Client。",
        "sources": [
            "https://github.com/dashscope/dashscope-sdk-python",
            "https://pypi.org/project/dashscope/",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "dashscope",
            "repository": "dashscope-sdk-python",
            "region": "international",
            "language": "Python",
        },
    },
    {
        "id": "repo_dashscope_sdk_nodejs_github",
        "class": "RepositoryArtifact",
        "label": "dashscope/dashscope-sdk-nodejs Official GitHub Repository",
        "license_status": "official-client-sdk-verify-repository-license",
        "permissions": "SDK 源码许可证以官方仓库 LICENSE 为准；仓库制品不等同于 DashScope / Model Studio 商业 API 服务条款。",
        "summary": "DashScope Node.js 官方客户端（npm 包 dashscope-sdk-official）的上游 GitHub 仓库，覆盖单/多轮文本、流式对话、OpenAI 兼容 Chat Completions、图像视频异步任务、多模态对话、Embedding、语音与 Omni Realtime 等接口。",
        "sources": [
            "https://github.com/dashscope/dashscope-sdk-nodejs",
            "https://www.npmjs.com/package/dashscope-sdk-official",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "dashscope",
            "repository": "dashscope-sdk-nodejs",
            "region": "international",
            "language": "JavaScript/TypeScript",
        },
    },
    {
        "id": "repo_agentscope_github",
        "class": "RepositoryArtifact",
        "label": "agentscope-ai/agentscope Official GitHub Repository",
        "license_status": "open-source-agent-framework-verify-repository",
        "permissions": "AgentScope 框架源码许可证以官方仓库 LICENSE 为准；框架模型无关，可对接 DashScope、OpenAI、Anthropic、Gemini、Ollama 等多家模型；仓库制品不等同于 Model Studio 托管服务条款。",
        "summary": "AgentScope 多代理框架与 Runtime 的官方 GitHub 仓库，承载 ReAct 代理、工具管理、上下文压缩与记忆、事件总线、权限与人在回路、中间件、代理服务（多租户多会话）、团队编排与持久化等源码。",
        "sources": [
            "https://github.com/agentscope-ai/agentscope",
            "https://pypi.org/project/agentscope/2.0.8/",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "agentscope-ai",
            "repository": "agentscope",
            "region": "international",
            "language": "Python",
        },
    },
    {
        "id": "api_model_studio_managed_agents",
        "class": "APISurface",
        "label": "Alibaba Cloud Model Studio Managed Agents API (agentstudio Client)",
        "license_status": "platform-api-documentation-service-terms-separate",
        "permissions": "Managed Agents API 属 Model Studio 托管平台接入面；调用需平台 API Key、工作空间与地域配置，计费与服务条款以阿里云官方文档为准；API 接入面不等同于开源框架许可证。",
        "summary": "Model Studio 托管代理 API：通过 DashScope SDK 的 agentstudio Client 创建 Agent、Environment、Session，打开事件流订阅并提交任务；支持会话级 Agent 配置覆盖与会话级 MCP 请求头，Python 与 Java SDK 均提供示例。",
        "sources": [
            "https://help.aliyun.com/en/model-studio/managed-agents-quickstart",
        ],
        "attributes": {
            "platform": "Alibaba Cloud Model Studio",
            "module": "agentstudio",
            "region": "international",
        },
    },
]

new_relations = [
    ("vendor_alibaba", "offers", "repo_dashscope_sdk_python_github"),
    ("client_sdk_dashscope_python", "bundles", "repo_dashscope_sdk_python_github"),
    ("vendor_alibaba", "offers", "repo_dashscope_sdk_nodejs_github"),
    ("client_sdk_dashscope_nodejs", "bundles", "repo_dashscope_sdk_nodejs_github"),
    ("vendor_alibaba", "offers", "repo_agentscope_github"),
    ("agent_sdk_agentscope", "bundles", "repo_agentscope_github"),
    ("vendor_alibaba", "offers", "api_model_studio_managed_agents"),
    ("api_model_studio_managed_agents", "integrates_with", "client_sdk_dashscope_python"),
]

added_i = 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing.add(inst["id"])
    added_i += 1

label_by_id = {i["id"]: i["label"] for i in ont["instances"]}
added_r = 0
for src, rel, tgt in new_relations:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if src not in existing or tgt not in existing:
        raise SystemExit(f"missing endpoint: {src} / {tgt}")
    ont["relations"].append({
        "source_id": src,
        "source_label": label_by_id[src],
        "relation": rel,
        "relation_label": rel.replace("_", " "),
        "target_id": tgt,
        "target_label": label_by_id[tgt],
        "channel_or_note": "",
    })
    existing_triples.add(triple)
    added_r += 1

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_i} relations={added_r}")
print(f"total instances={len(ont['instances'])} relations={len(ont['relations'])}")
