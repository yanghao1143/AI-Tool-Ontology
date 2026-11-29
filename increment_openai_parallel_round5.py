#!/usr/bin/env python3
"""OpenAI parallel round 5: official SDK repository anchors, Tool Calling capability,
Cookbook documentation artifact, and Requests/Billing administrative surface.

Controlled rules:
- TBox classes / relation signatures / boundaries untouched.
- Dedupe by instance id, label, and (source, relation, target) triple.
- Sources limited to OpenAI official domains and official GitHub repositories.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_PY_REPO = "https://github.com/openai/openai-python"
SRC_NODE_REPO = "https://github.com/openai/openai-node"
SRC_PYPI = "https://pypi.org/project/openai/"
SRC_NPM = "https://www.npmjs.com/package/openai"
SRC_FUNCTION_CALLING = "https://platform.openai.com/docs/guides/function-calling"
SRC_EMBEDDINGS = "https://platform.openai.com/docs/guides/embeddings"
SRC_COOKBOOK_REPO = "https://github.com/openai/openai-cookbook"
SRC_COOKBOOK_SITE = "https://cookbook.openai.com/"
SRC_API_PLATFORM = "https://openai.com/api/"
SRC_DOCS_INTRO = "https://platform.openai.com/docs/introduction"

new_instances = [
    {
        "id": "repo_openai_python",
        "class": "RepositoryArtifact",
        "label": "openai/openai-python 官方 Python SDK 仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "仓库 LICENSE、贡献条款与发布版本以官方 GitHub 仓库与 PyPI 包元数据为准；模型服务与 API 凭证不在 SDK 开源许可证覆盖范围内。",
        "summary": "OpenAI 官方 Python API 库源码仓库，对应 PyPI 包 `openai`；提供同步与异步客户端、类型化请求/响应模型，访问 OpenAI REST API（Responses、Chat Completions、Embeddings、Realtime 等接入面）。仓库许可证为 Apache 2.0。",
        "sources": [SRC_PY_REPO, SRC_PYPI],
        "attributes": {"package": "openai", "runtime": "Python", "license": "Apache-2.0", "language": "Python"},
    },
    {
        "id": "repo_openai_node",
        "class": "RepositoryArtifact",
        "label": "openai/openai-node 官方 Node / TypeScript SDK 仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "仓库 LICENSE、贡献条款与发布版本以官方 GitHub 仓库与 npm 包元数据为准；浏览器内启用需显式配置，API 凭证应由后端持有。",
        "summary": "OpenAI 官方 Node.js / TypeScript / JavaScript API 库源码仓库，对应 npm 包 `openai`；支持 Node LTS、Deno、Bun 与 Edge Runtime，覆盖 Responses、Chat Completions、Embeddings、Realtime 等 REST 接入面。仓库许可证为 Apache 2.0。",
        "sources": [SRC_NODE_REPO, SRC_NPM],
        "attributes": {"package": "openai", "runtime": "Node.js / TypeScript", "license": "Apache-2.0", "language": "TypeScript/JavaScript"},
    },
    {
        "id": "cap_openai_function_calling",
        "class": "Capability",
        "label": "OpenAI Function Calling（Tool Calling 工具调用能力）",
        "license_status": "proprietary-cloud-model-capability",
        "permissions": "函数工具 JSON Schema、工具调用格式、可用模型与工具搜索（tool search）支持范围以 OpenAI 官方 API 文档为准；应用侧负责执行工具逻辑并把结果回灌模型。",
        "summary": "Function Calling（亦称 Tool Calling）让模型通过 JSON Schema 定义的函数工具连接应用外部系统与数据；标准流程为：携带工具发起请求 → 接收模型工具调用 → 应用侧执行 → 把工具结果回传模型 → 获取最终响应。大型函数清单可配合工具搜索延迟加载冷门工具。",
        "sources": [SRC_FUNCTION_CALLING],
        "attributes": {"mechanism": "JSON Schema function tools", "flow": "request -> tool_call -> application execution -> tool result -> final response", "alias": "tool calling"},
    },
    {
        "id": "repo_openai_cookbook",
        "class": "RepositoryArtifact",
        "label": "openai/openai-cookbook 官方示例代码与指南仓库",
        "license_status": "open-source-example-guides-repository-verify-license",
        "permissions": "示例代码许可证、依赖与指南适用范围以官方仓库 LICENSE 与 cookbook.openai.com 页面为准；示例不构成对模型可用性、配额或 SLA 的承诺。",
        "summary": "OpenAI 官方 Cookbook 仓库，维护配合 OpenAI API 使用的示例代码与任务指南，覆盖 Responses API、函数/工具调用、Embeddings 检索、Realtime 语音、Agents SDK、Web Search 与 File Search 等主题；在线版本发布于 cookbook.openai.com。",
        "sources": [SRC_COOKBOOK_REPO, SRC_COOKBOOK_SITE],
        "attributes": {"artifact_kind": "examples-and-guides", "topics": ["Responses API", "tool calling", "embeddings", "Realtime", "Agents SDK", "web search", "file search"]},
    },
    {
        "id": "api_openai_billing_usage",
        "class": "APISurface",
        "label": "OpenAI Platform Billing 与用量管理面（组织计费 / 使用量 / 额度）",
        "license_status": "proprietary-cloud-administrative-surface",
        "permissions": "计费项目、用量告警、API 组织成员权限、留存与数据驻留策略以 OpenAI Platform 官方控制台与文档为准；本条目只建模平台管理接入面，不记录密钥、额度常量或账单金额。",
        "summary": "OpenAI Platform 面向开发者组织的计费与用量管理接入面：按项目查看粒度用量与成本、配置计费与用量告警、管理组织访问；与 ChatGPT 消费级工作区的套餐成员身份分开管理。官方平台企业级功能还包含 SSO/MFA、RBAC、数据驻留、IP 白名单与 mTLS 等管控项。",
        "sources": [SRC_API_PLATFORM, SRC_DOCS_INTRO],
        "attributes": {"surface": "billing-usage-admin", "separation": "Platform organization membership is separate from ChatGPT workspace membership", "excludes": ["API keys", "quota constants", "billing amounts"]},
    },
]

new_relations = [
    ("sdk_openai_python", "documented_by", "repo_openai_python", "Python SDK 实例挂接其官方源码仓库"),
    ("repo_openai_python", "implements", "sdk_openai_python", "官方仓库实现 Python `openai` SDK"),
    ("sdk_openai_typescript", "documented_by", "repo_openai_node", "TypeScript/JS SDK 实例挂接其官方源码仓库"),
    ("repo_openai_node", "implements", "sdk_openai_typescript", "官方仓库实现 Node/TypeScript `openai` SDK"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_function_calling", "Agents SDK 对外提供模型工具调用能力"),
    ("proto_openai_responses", "integrates_with", "cap_openai_function_calling", "Responses API 接入面承载函数/工具调用流程"),
    ("api_openai_assistants", "integrates_with", "cap_openai_function_calling", "Assistants API 在运行中调用函数工具"),
    ("product_openai_agents_sdk", "documented_by", "repo_openai_cookbook", "Cookbook 官方指南提供 Agents SDK 示例"),
    ("vendor_openai", "offers", "api_openai_billing_usage", "OpenAI 提供平台计费与用量管理接入面"),
]

added_inst, added_rel = 0, 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    label_dup = any(i.get("label") == inst["label"] for i in ont["instances"])
    if label_dup:
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_inst += 1

for src, rel, tgt, note in new_relations:
    if (src, rel, tgt) in rel_keys:
        continue
    if src not in existing or tgt not in existing:
        raise SystemExit(f"dangling relation endpoint: {src} / {rel} / {tgt}")
    src_inst, tgt_inst = existing[src], existing[tgt]
    ont["relations"].append({
        "source_id": src,
        "source_label": src_inst["label"],
        "relation": rel,
        "relation_label": rel,
        "target_id": tgt,
        "target_label": tgt_inst["label"],
        "channel_or_note": note,
    })
    rel_keys.add((src, rel, tgt))
    added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"baseline instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont['boundaries'])}")
