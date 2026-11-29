#!/usr/bin/env python3
"""Gemini parallel phase round 12: add verified ADK official concepts.

Only public Google/ADK documentation and official GitHub repositories are used.
No TBox class, relation signature, or boundary definition is changed.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ADK_DOCS = "https://adk.dev/"
ADK_KOTLIN_REPO = "https://github.com/google/adk-kotlin"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {item["id"] for item in ont["instances"]}
existing_triples = {
    (rel["source_id"], rel["relation"], rel["target_id"]) for rel in ont["relations"]
}
anchors = {item["id"]: item for item in ont["instances"]}

required_anchors = [
    "agent_google_adk",
    "agent_adk_session_service",
    "sdk_impl_adk_kotlin",
]
for anchor_id in required_anchors:
    if anchor_id not in anchors:
        raise SystemExit(f"missing anchor {anchor_id}")

new_instances = [
    {
        "id": "repo_adk_kotlin",
        "class": "RepositoryArtifact",
        "label": "ADK Kotlin source repository",
        "license_status": "official-open-source-repository-verify-apache-2-0",
        "summary": "google/adk-kotlin 是 ADK Kotlin 实现的官方源码仓库，承载 LlmAgent、工具、会话编排等 Kotlin/JVM 代理开发抽象；许可证与构件版本以仓库和官方发布为准。",
        "sources": [ADK_KOTLIN_REPO, ADK_DOCS + "get-started/installation/"],
        "attributes": {"framework": "ADK", "language": "Kotlin", "repository": ADK_KOTLIN_REPO},
    },
    {
        "id": "tool_adk_function_tool",
        "class": "Tool",
        "label": "ADK custom function tool",
        "license_status": "official-documentation-capability",
        "summary": "ADK 自定义函数工具把 Python（或对应语言）函数包装为 FunctionTool；框架读取函数名、docstring、参数、类型提示与默认值生成工具 schema，供 LLM 理解并调用，用于接入专有数据库或定制业务逻辑。",
        "sources": [ADK_DOCS + "tools-custom/function-tools/"],
        "attributes": {"tool_kind": "function_tool", "framework": "ADK"},
    },
    {
        "id": "context_adk_memory",
        "class": "MemoryContext",
        "label": "ADK MemoryService long-term knowledge context",
        "license_status": "official-documentation-capability",
        "summary": "ADK MemoryService 区分单次会话的短期 Session/State 与可检索的长期知识存档；支持把完成会话、事件增量或显式 MemoryEntry 写入长期知识库，并由代理通过搜索工具召回相关片段。部分写入方法并非所有服务实现都提供，使用前需核对所选实现。",
        "sources": [ADK_DOCS + "sessions/memory/"],
        "attributes": {"framework": "ADK", "memory_scope": "long-term-knowledge"},
    },
    {
        "id": "hook_adk_callback",
        "class": "HookEvent",
        "label": "ADK agent lifecycle callbacks",
        "license_status": "official-documentation-capability",
        "summary": "ADK 回调在代理执行的不同阶段触发；BaseAgent 上有代理前后回调，LlmAgent 另提供模型与工具相关回调。回调可校验会话状态、记录运行开始，或在核心逻辑执行前返回跳过内容；不同 SDK 语言的方法名与返回类型以官方 API 文档为准。",
        "sources": [ADK_DOCS + "callbacks/types-of-callbacks/"],
        "attributes": {"framework": "ADK", "lifecycle": ["before-agent", "after-agent", "model", "tool"]},
    },
    {
        "id": "skill_adk_agent_skill",
        "class": "Skill",
        "label": "ADK Agent Skill packaged instructions, resources and tools",
        "license_status": "official-documentation-capability",
        "summary": "ADK Agent Skill 是代理可按需加载的自包含功能单元，封装任务所需指令、资源与工具；SkillToolset 可向代理开放一个或多个 Skill，技能可在代码中定义或从文件系统加载。TypeScript 与 Kotlin 中的 Skills 特性为实验性。",
        "sources": [ADK_DOCS + "skills/"],
        "attributes": {"framework": "ADK", "experimental_languages": ["TypeScript", "Kotlin"]},
    },
    {
        "id": "cap_adk_observability",
        "class": "Capability",
        "label": "ADK OpenTelemetry metrics, logs and traces observability",
        "license_status": "official-documentation-capability",
        "summary": "ADK 提供厂商中立的指标采集，实现 OpenTelemetry GenAI 语义约定并以 OTLP 格式导出；指标覆盖代理生命周期、工作流步骤与工具执行，可接入兼容 OTel 的监控后端。日志、追踪与指标在 ADK 文档中分别建模。",
        "sources": [ADK_DOCS + "observability/metrics/", ADK_DOCS + "observability/logging/"],
        "attributes": {"framework": "ADK", "observability_signals": ["metrics", "logs", "traces"], "protocol": "OTLP"},
    },
    {
        "id": "boundary_adk_guardrails",
        "class": "SecurityBoundary",
        "label": "ADK agent safety and guardrail boundary",
        "license_status": "official-doc-derived",
        "summary": "ADK/Google Cloud Agent Platform 安全边界覆盖身份与授权、输入输出护栏、工具内防御性上下文约束、回调与插件校验、沙箱化代码执行，以及评估和追踪；本条目只记录官方文档列出的边界类别，不收录内部策略常量、未公开审核规则或密钥。",
        "sources": [ADK_DOCS + "safety/"],
        "attributes": {"framework": "ADK", "boundary_classes": ["identity-authz", "input-output-guardrails", "tool-context", "callbacks-plugins", "sandboxed-code-execution", "evaluation-tracing"]},
    },
    {
        "id": "product_adk_cli",
        "class": "Product",
        "label": "ADK Agents CLI",
        "license_status": "official-documentation-capability",
        "summary": "ADK Agents CLI 配合 Antigravity、Claude Code、Codex 等编码代理构建、评估和部署 ADK 代理；安装命令同时安装 agents-cli、ADK Python 包与可用编码代理中的 ADK 技能。云端部署还需 Google Cloud CLI 与 Terraform 等官方前置工具。",
        "sources": [ADK_DOCS + "get-started/agents-cli/"],
        "attributes": {"framework": "ADK", "companion_agents": ["Antigravity", "Claude Code", "Codex"]},
    },
    {
        "id": "api_adk_rest_server",
        "class": "APISurface",
        "label": "ADK REST API Server surface",
        "license_status": "official-documentation-capability",
        "summary": "ADK API Server 在代理部署前通过 REST API 暴露代理，供程序化测试与集成；Web 启动模式同时提供 HTTP 服务，API 路由默认注册在 /api 路径前缀下。Go 等语言可在二进制启动器中内嵌 REST API、Web UI 与其他运行模式。",
        "sources": [ADK_DOCS + "runtime/api-server/"],
        "attributes": {"framework": "ADK", "transport": "HTTP REST", "api_prefix": "/api"},
    },
]

relations: list[dict[str, str]] = []


def add_rel(source_id: str, relation: str, target_id: str, note: str = "") -> None:
    key = (source_id, relation, target_id)
    if key in existing_triples:
        return
    source = anchors.get(source_id) or next(
        (item for item in ont["instances"] if item["id"] == target_id), {}
    )
    target = anchors.get(target_id) or {}
    relations.append(
        {
            "source_id": source_id,
            "source_label": source.get("label", source_id),
            "relation": relation,
            "relation_label": {
                "instance_of": "instance_of",
                "implements": "实现",
                "documented_by": "documented by",
                "integrates_with": "集成",
                "depends_on": "依赖",
                "exposes": "提供能力",
                "constrained_by": "受边界约束",
                "exposes_surface": "暴露接入面",
            }[relation],
            "target_id": target_id,
            "target_label": target.get("label", target_id),
            "channel_or_note": note,
        }
    )


added = [item for item in new_instances if item["id"] not in existing_ids]
for item in added:
    ont["instances"].append(item)
anchors = {item["id"]: item for item in ont["instances"]}

# Class membership edges.
for item in added:
    add_rel(f"class:{item['class']}", "instance_of", item["id"], "TBox class membership; official public ADK documentation.")

# RepositoryArtifact edges mirror existing ADK repository records.
add_rel("repo_adk_kotlin", "implements", "sdk_impl_adk_kotlin", "Kotlin repository implements the ADK Kotlin SDK implementation.")
add_rel("repo_adk_kotlin", "documented_by", "agent_google_adk", "ADK framework documentation anchors the Kotlin repository.")

# Framework integration and dependency edges.
add_rel("tool_adk_function_tool", "integrates_with", "agent_google_adk", "Function tools run inside the ADK agent framework.")
add_rel("context_adk_memory", "depends_on", "agent_adk_session_service", "Long-term memory complements the ADK session service that tracks per-conversation state.")
add_rel("context_adk_memory", "integrates_with", "agent_google_adk", "MemoryService is an ADK framework capability.")
add_rel("hook_adk_callback", "integrates_with", "agent_google_adk", "Callbacks are attached to ADK agents.")
add_rel("skill_adk_agent_skill", "integrates_with", "agent_google_adk", "Agent Skills are loaded by ADK agents through SkillToolset.")
add_rel("agent_google_adk", "exposes", "cap_adk_observability", "ADK exposes built-in OTel-compatible observability signals.")
add_rel("agent_google_adk", "constrained_by", "boundary_adk_guardrails", "ADK agents operate under the documented safety and guardrail boundary.")
add_rel("product_adk_cli", "integrates_with", "agent_google_adk", "Agents CLI drives ADK agent development and deployment.")
add_rel("agent_google_adk", "exposes_surface", "api_adk_rest_server", "ADK framework exposes the REST API server runtime surface.")

for rel in relations:
    ont["relations"].append(rel)

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"added instances={len(added)} relations={len(relations)}")
print("instance ids:", [item["id"] for item in added])
print(f"counts: {len(ont['instances'])} instances, {len(ont['relations'])} relations")
