#!/usr/bin/env python3
"""Gemini parallel round 3: add uncovered official ADK language SDKs, multi-file
read tool, ADK built-in evaluation capability, and Gemini 3.x model families.

Controlled rules: TBox classes/relations only; dedupe by id/label/triple; sources official.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_ADK_HOME = "https://google.github.io/adk-docs/"
SRC_ADK_MODELS = "https://google.github.io/adk-docs/agents/models/google-gemini/"
SRC_GEMINI_MODELS = "https://ai.google.dev/gemini-api/docs/models?hl=en"
SRC_GEMINI_CLI_TOOLS = "https://google-gemini.github.io/gemini-cli/docs/tools/"

new_instances = [
    {
        "id": "sdk_impl_adk_python",
        "class": "SDKImplementation",
        "label": "ADK Python SDK (`google-adk`)",
        "license_status": "official-open-source-agent-framework-verify-repository",
        "permissions": "ADK Python 包版本、依赖与许可证以官方仓库和 PyPI 发布为准；底层 Gemini 模型服务条款另计。",
        "summary": "ADK Python 实现通过 `pip install google-adk` 安装，提供 LlmAgent、工具、Runner、会话服务与评估等代理开发抽象；ADK 虽针对 Gemini 与 Google 生态优化，但设计为模型与部署无关。",
        "sources": [SRC_ADK_HOME],
        "attributes": {"region": "international", "language": "Python", "package": "google-adk", "framework": "ADK"},
    },
    {
        "id": "sdk_impl_adk_typescript",
        "class": "SDKImplementation",
        "label": "ADK TypeScript SDK (`@google/adk`)",
        "license_status": "official-open-source-agent-framework-verify-repository",
        "permissions": "ADK TypeScript 包版本、依赖与许可证以官方仓库和 npm 发布为准。",
        "summary": "ADK TypeScript 实现通过 `npm install @google/adk` 安装，提供 LlmAgent 与工具、会话编排等代理开发能力，与 Python/Go/Java 实现共享同一套 ADK 抽象。",
        "sources": [SRC_ADK_HOME],
        "attributes": {"region": "international", "language": "TypeScript", "package": "@google/adk", "framework": "ADK"},
    },
    {
        "id": "sdk_impl_adk_go",
        "class": "SDKImplementation",
        "label": "ADK Go SDK (`google.golang.org/adk`)",
        "license_status": "official-open-source-agent-framework-verify-repository",
        "permissions": "ADK Go 模块版本、依赖与许可证以官方仓库和 Go 模块发布为准。",
        "summary": "ADK Go 实现通过 `go get google.golang.org/adk` 引入，提供 llmagent、模型与工具绑定等代理开发抽象；官方文档列出 Go 为受支持语言之一。",
        "sources": [SRC_ADK_HOME],
        "attributes": {"region": "international", "language": "Go", "package": "google.golang.org/adk", "framework": "ADK"},
    },
    {
        "id": "sdk_impl_adk_java",
        "class": "SDKImplementation",
        "label": "ADK Java SDK (`com.google.adk:google-adk`)",
        "license_status": "official-open-source-agent-framework-verify-repository",
        "permissions": "ADK Java 构件版本、依赖与许可证以官方仓库和 Maven 发布为准。",
        "summary": "ADK Java 实现以 Maven/Gradle 构件 `com.google.adk:google-adk` 引入，提供 LlmAgent Builder、工具与会话编排等代理开发抽象；官方文档列出 Java 为受支持语言之一。",
        "sources": [SRC_ADK_HOME],
        "attributes": {"region": "international", "language": "Java", "package": "com.google.adk:google-adk", "framework": "ADK"},
    },
    {
        "id": "tool_gemini_read_many_files",
        "class": "Tool",
        "label": "Gemini CLI read_many_files multi-file read tool",
        "license_status": "official-documentation-builtin-tool",
        "permissions": "多文件读取受 Trusted Folders、沙箱与确认策略约束；可访问范围以官方 CLI 文档为准。",
        "summary": "read_many_files 是 Gemini CLI 的专用多文件读取工具，一次性读取多个文件或目录内容；由 packages/core 管理工具定义、schema 与执行结果返回。",
        "sources": [SRC_GEMINI_CLI_TOOLS],
        "attributes": {"region": "international", "cli_component": "packages/core"},
    },
    {
        "id": "cap_adk_builtin_evaluation",
        "class": "Capability",
        "label": "ADK built-in agent evaluation",
        "license_status": "official-documentation-capability",
        "permissions": "评估用例、指标与轨迹对比口径以 ADK 官方文档为准。",
        "summary": "ADK 内置评估能力，可针对预定义测试用例同时评估代理最终响应质量与逐步执行轨迹；用于在部署前系统化衡量代理表现。",
        "sources": [SRC_ADK_HOME],
        "attributes": {"region": "international", "evaluates": ["final response quality", "step-by-step execution trajectory"]},
    },
    {
        "id": "model_gemini_3_flash",
        "class": "ModelService",
        "label": "Gemini 3 Flash model family",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "Gemini 3 Flash 的端点、上下文长度、配额与预览/稳定状态以 Gemini API 官方模型页为准。",
        "summary": "Gemini 3 Flash 是 3 系列 Flash 档位模型，定位以接近 Flash 的成本提供对标更大模型的性能；当前状态与可用性以官方模型页为准。",
        "sources": [SRC_GEMINI_MODELS],
        "attributes": {"region": "international", "family": "Gemini 3 Flash"},
    },
    {
        "id": "model_gemini_31_pro",
        "class": "ModelService",
        "label": "Gemini 3.1 Pro model family",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "3.1 Pro 端点、上下文、配额与模型状态以官方模型页为准。",
        "summary": "Gemini 3.1 Pro 面向复杂任务、广泛世界知识与跨模态高级推理；属于 Gemini 3 系列 Pro 档位。",
        "sources": [SRC_GEMINI_MODELS],
        "attributes": {"region": "international", "family": "Gemini 3.1 Pro"},
    },
]

new_relations = [
    ("agent_google_adk", "implements", "sdk_impl_adk_python", "ADK 框架由 Python SDK 实现。"),
    ("agent_google_adk", "implements", "sdk_impl_adk_typescript", "ADK 框架由 TypeScript SDK 实现。"),
    ("agent_google_adk", "implements", "sdk_impl_adk_go", "ADK 框架由 Go SDK 实现。"),
    ("agent_google_adk", "implements", "sdk_impl_adk_java", "ADK 框架由 Java SDK 实现。"),
    ("product_gemini_cli", "bundles", "tool_gemini_read_many_files", "CLI 内置 read_many_files 多文件读取工具。"),
    ("tool_gemini_read_many_files", "integrates_with", "comp_gemini_cli_core", "工具由本地核心服务 packages/core 管理与执行。"),
    ("agent_google_adk", "exposes", "cap_adk_builtin_evaluation", "ADK 提供内置代理评估能力。"),
    ("model_gemini_3_flash", "depends_on", "model_gemini_series", "3 Flash 归属于 Gemini 模型服务家族。"),
    ("vendor_google", "offers", "model_gemini_3_flash", "Google 提供 Gemini 3 Flash 模型服务。"),
    ("model_gemini_31_pro", "depends_on", "model_gemini_series", "3.1 Pro 归属于 Gemini 模型服务家族。"),
    ("vendor_google", "offers", "model_gemini_31_pro", "Google 提供 Gemini 3.1 Pro 模型服务。"),
]

# --- dedupe and merge ---
added_inst = 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_inst += 1

added_rel = 0
labels = {i["id"]: i["label"] for i in ont["instances"]}
rel_label_map = {r["id"]: r["label"] for r in ont["ontology"]["relation_types"]}
for source, relation, target, note in new_relations:
    key = (source, relation, target)
    if key in rel_keys:
        continue
    if source not in labels or target not in labels:
        raise SystemExit(f"missing endpoint for {key}")
    ont["relations"].append({
        "source_id": source,
        "source_label": labels[source],
        "relation": relation,
        "relation_label": rel_label_map.get(relation, relation.replace("_", " ")),
        "target_id": target,
        "target_label": labels[target],
        "channel_or_note": note,
    })
    rel_keys.add(key)
    added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel}")
print(f"total_instances={len(ont['instances'])} total_relations={len(ont['relations'])}")
