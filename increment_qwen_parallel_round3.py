#!/usr/bin/env python3
"""Qwen parallel round 3: add Function Calling capability, Qwen-Agent repo,
Qwen Code CLI and OpenAI-compatible Chat Completions endpoint entry.

Controlled rules: TBox classes/relations only; dedupe by id/label/triple;
sources are official Alibaba/Qwen documentation and official GitHub.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_FC_ZH = "https://help.aliyun.com/zh/model-studio/qwen-function-calling"
SRC_FC_EN = "https://docs.bailian.console.aliyun.com/en/model-studio/qwen-function-calling"
SRC_COMPAT = "https://help.aliyun.com/zh/model-studio/compatibility-of-openai-with-dashscope"
SRC_QWENAGENT_DOC = "https://qwen.readthedocs.io/en/latest/framework/qwen_agent.html"
SRC_QWENAGENT_GH = "https://github.com/QwenLM/Qwen-Agent"
SRC_QWENCODE_DOC = "https://qwenlm.github.io/qwen-code-docs/en/blog/quickstart/thinks-like-a-programmer/"
SRC_QWENCODE_GH = "https://github.com/QwenLM/qwen-code"
SRC_INSTALL_SDK = "https://help.aliyun.com/en/model-studio/install-sdk"

new_instances = [
    {
        "id": "capability_qwen_function_calling",
        "class": "Capability",
        "label": "Qwen Function Calling Tool-Calling Capability",
        "license_status": "official-model-service-feature-documented",
        "permissions": "可用模型、tool_choice 约束与工具结果格式以百炼官方 Function Calling 文档为准；工具函数与参数由应用端定义并执行。",
        "summary": "Function Calling 允许 Qwen 模型在首轮调用返回外部工具的函数名与 JSON 入参；应用端执行工具后把结果回传，模型再综合生成回复。流程覆盖 Chat Completions 与 Responses API 两类接入面；Qwen 系列不支持把 tool_choice 强制设为 required。",
        "sources": [SRC_FC_ZH, SRC_FC_EN],
        "attributes": {
            "region": "international",
            "mechanism": "multi-step tool-call loop: tool definition, model function/arguments, application-side execution, tool result return, final response",
            "supported_surfaces": ["Chat Completions", "Responses API"],
        },
    },
    {
        "id": "repo_qwen_agent_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen-Agent 官方仓库",
        "license_status": "open-source-agent-framework-repository-verify-license",
        "permissions": "仓库源码许可证、依赖与 README 声明以官方 GitHub 仓库为准；所调用的 DashScope 模型服务条款另计。",
        "summary": "QwenLM/Qwen-Agent 是 Qwen-Agent 框架的官方开源仓库；框架提供 LLM、Prompt、Assistant、工具等原子与高层组件，封装工具调用模板与解析，内置 RAG、代码解释器、GUI 与 MCP 可选依赖，并可连接 DashScope 或自管 OpenAI 兼容模型服务。",
        "sources": [SRC_QWENAGENT_DOC, SRC_QWENAGENT_GH],
        "attributes": {"region": "international", "package": "qwen-agent", "optional_extras": ["gui", "rag", "code_interpreter", "mcp"]},
    },
    {
        "id": "product_qwen_code_cli",
        "class": "CodingAgent",
        "label": "Qwen Code CLI（开源编程代理终端）",
        "license_status": "open-source-cli-agent-project-verify-repository",
        "permissions": "Qwen OAuth 每日免费额度、API Key 接入、IDE/CI 形态与许可证以 Qwen Code 官方文档和 GitHub 仓库为准；兼容 Anthropic、Gemini、OpenAI 协议不等于同许可证或官方认证。",
        "summary": "Qwen Code 是阿里云通义实验室开发的开源终端编程代理，由 Qwen3-Coder 模型驱动；提供 Skills、SubAgents、Plan Mode，覆盖终端、VS Code/Qoder/Zed/JetBrains IDE、GitHub Actions 无头模式以及 Node.js/Java SDK 集成。",
        "sources": [SRC_QWENCODE_DOC, SRC_QWENCODE_GH],
        "attributes": {
            "region": "international",
            "product_forms": ["Terminal CLI", "IDE extension", "Headless CI mode", "Qwen Code SDK"],
            "compatible_protocols": ["Anthropic Messages", "Google Gemini", "OpenAI Chat Completions"],
            "runtime": "Node.js 20+",
        },
    },
    {
        "id": "surface_qwen_openai_compat_endpoint",
        "class": "APISurface",
        "label": "DashScope OpenAI-Compatible Chat Completions Endpoint",
        "license_status": "official-cloud-api-compatible-interface",
        "permissions": "业务空间 Base URL、地域、API Key 与模型可用性以百炼官方文档为准；兼容 OpenAI 格式仅指接口形状，不等同 OpenAI 服务条款或认证。",
        "summary": "百炼提供 OpenAI 兼容的 Chat Completions 接入面，应用可使用 OpenAI 多语言 SDK 指向 DashScope 业务空间地址调用 Qwen 商业模型与开源托管模型；工具调用、流式输出、思考内容与用量字段在该接口形状下返回。",
        "sources": [SRC_COMPAT, SRC_INSTALL_SDK],
        "attributes": {"region": "international", "interface": "OpenAI-compatible Chat Completions over DashScope workspace endpoint"},
    },
]

new_relations = [
    ("model_qwen_series", "exposes", "capability_qwen_function_calling", "Qwen Model Service 暴露 Function Calling 工具调用能力"),
    ("agent_sdk_qwen_agent", "integrates_with", "capability_qwen_function_calling", "Qwen-Agent 框架封装工具调用模板与解析"),
    ("repo_qwen_agent_github", "documented_by", "agent_sdk_qwen_agent", "Qwen-Agent 官方仓库对应框架条目"),
    ("vendor_alibaba", "offers", "product_qwen_code_cli", "Alibaba 提供 Qwen Code 开源 CLI 编程代理"),
    ("model_qwen_series", "serves_backend_for", "product_qwen_code_cli", "Qwen 模型服务作为 Qwen Code CLI 的后端模型"),
    ("product_qwen_code_cli", "connects_via", "mcp_protocol", "Qwen Code 支持 MCP 工具接入（兼容协议边界另计）"),
    ("model_qwen_series", "exposes_surface", "surface_qwen_openai_compat_endpoint", "Qwen 服务经 DashScope OpenAI 兼容 Chat Completions 面接入"),
    ("surface_qwen_openai_compat_endpoint", "integrates_with", "proto_openai_chat_completions", "兼容 OpenAI Chat Completions 协议格式"),
]

added_i, added_r = 0, 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_i += 1

labels = {i["id"]: i["label"] for i in ont["instances"]}
rel_meta = {r["id"]: r["label"] for r in ont["ontology"]["relation_types"]}
for src, rel, tgt, note in new_relations:
    key = (src, rel, tgt)
    if key in rel_keys:
        continue
    if src not in labels or tgt not in labels:
        raise SystemExit(f"dangling relation endpoint: {key}")
    ont["relations"].append({
        "source_id": src,
        "source_label": labels[src],
        "relation": rel,
        "relation_label": rel_meta.get(rel, rel.replace("_", " ")),
        "target_id": tgt,
        "target_label": labels[tgt],
        "channel_or_note": note,
    })
    rel_keys.add(key)
    added_r += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_i} relations={added_r}")
print(f"total instances={len(ont['instances'])} relations={len(ont['relations'])}")
