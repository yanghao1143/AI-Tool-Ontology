#!/usr/bin/env python3
"""Gemini parallel round: add ADK Kotlin implementation and Antigravity
CLI / IDE / SDK / App surface entries from official public docs.

Controlled rules: TBox classes/relations only; dedupe by id/label/triple;
official sources only; do not touch TBox signatures or boundaries.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_ADK = "https://adk.dev/"
SRC_ADK_INSTALL = "https://adk.dev/get-started/installation/"
SRC_ANTI_HOME = "https://antigravity.google/docs/home/"
SRC_ANTI_START = "https://antigravity.google/docs/getting-started"
SRC_ANTI_SDK = "https://antigravity.google/docs/sdk/overview/"
SRC_ANTI_CLI_REF = "https://antigravity.google/docs/cli/reference/"

new_instances = [
    {
        "id": "sdk_impl_adk_kotlin",
        "class": "SDKImplementation",
        "label": "ADK Kotlin SDK (`com.google.adk:google-adk-kotlin-core`)",
        "license_status": "official-open-source-agent-framework-verify-repository",
        "permissions": "ADK Kotlin 构件版本、依赖与许可证以官方仓库和 Maven/Gradle 发布为准；底层 Gemini 模型服务条款另计。",
        "summary": "ADK Kotlin 实现面向 JVM（Android 另用 google-adk-kotlin-core-android 构件），通过 KSP 注解处理器生成代码，提供 LlmAgent、工具与会话编排等代理开发抽象；官方文档将 Kotlin 列为受支持语言之一。",
        "sources": [SRC_ADK, SRC_ADK_INSTALL],
        "attributes": {"region": "international", "language": "Kotlin", "package": "com.google.adk:google-adk-kotlin-core", "framework": "ADK"},
    },
    {
        "id": "surface_antigravity_app",
        "class": "Surface",
        "label": "Antigravity App (desktop command center)",
        "license_status": "official-product-surface-entry",
        "permissions": "桌面应用的账号、工作区信任、工具审批与本地沙箱边界以 Antigravity 官方文档为准。",
        "summary": "Antigravity App 是独立桌面指挥中心，在项目内启动代理、跨多个工作区与 worktree 协作，并编排并行本地子代理；提供异步任务管理、定时任务（cron sidecars）与语音转写。",
        "sources": [SRC_ANTI_HOME, SRC_ANTI_START],
        "attributes": {"region": "international", "surface": "desktop-app"},
    },
    {
        "id": "surface_antigravity_cli",
        "class": "Surface",
        "label": "Antigravity CLI (`agy` TUI terminal client)",
        "license_status": "official-product-surface-entry",
        "permissions": "CLI 终端沙箱、权限审批、远程控制与远程代理开关以官方 CLI 参考文档为准。",
        "summary": "Antigravity CLI 是键盘优先的终端用户界面（TUI）表面，命令为 `agy`；在本地 shell、远程云环境与 SSH 会话中运行同一套代理工作流，支持并行子代理管理、提示词快捷键与自定义键位；提供交互模式与非交互 print/headless 模式。",
        "sources": [SRC_ANTI_HOME, SRC_ANTI_START, SRC_ANTI_CLI_REF],
        "attributes": {"region": "international", "surface": "cli-tui", "binary": "agy"},
    },
    {
        "id": "surface_antigravity_ide",
        "class": "Surface",
        "label": "Antigravity IDE (standalone AI-powered developer environment)",
        "license_status": "official-product-surface-entry",
        "permissions": "IDE 内代理、上下文、MCP 与技能访问边界以 Antigravity 官方文档为准；编辑器扩展另见各 IDE 指南。",
        "summary": "Antigravity IDE 是全功能 AI 驱动开发环境，内置紧密集成的编码代理、深度上下文感知，并接入 MCP 与技能；除独立 IDE 外，Antigravity 还提供 VS Code、JetBrains、Android Studio、Visual Studio、Zed、Xcode、Eclipse 等编辑器扩展表面。",
        "sources": [SRC_ANTI_HOME, SRC_ANTI_START],
        "attributes": {"region": "international", "surface": "ide"},
    },
    {
        "id": "sdk_impl_antigravity",
        "class": "SDKImplementation",
        "label": "Antigravity Python SDK (`google-antigravity`)",
        "license_status": "official-package-preview-verify-repository-license",
        "permissions": "SDK 包版本、预览状态与许可证以官方 PyPI 发布和仓库为准；Gemini API 密钥与 Vertex AI 凭证条款另计。",
        "summary": "Antigravity SDK 是程序化 Python 框架（`pip install google-antigravity`），在 Antigravity 运行时之上构建自定义代理：提供工具执行、上下文管理、声明式安全策略、生命周期钩子与程序化子代理派生；Agent 以异步上下文管理器管理完整生命周期，可切换 Vertex AI / Gemini Enterprise 连接。",
        "sources": [SRC_ANTI_SDK, SRC_ANTI_HOME],
        "attributes": {"region": "international", "language": "Python", "package": "google-antigravity", "framework": "Antigravity"},
    },
]

new_relations = [
    ("agent_google_adk", "implements", "sdk_impl_adk_kotlin", "ADK 框架由 Kotlin SDK 实现。"),
    ("product_antigravity", "exposes_surface", "surface_antigravity_app", "Antigravity 产品提供桌面 App 表面。"),
    ("product_antigravity", "exposes_surface", "surface_antigravity_cli", "Antigravity 产品提供 CLI TUI 表面。"),
    ("product_antigravity", "exposes_surface", "surface_antigravity_ide", "Antigravity 产品提供独立 IDE 表面。"),
    ("product_antigravity", "implements", "sdk_impl_antigravity", "Antigravity 产品由 Python SDK 实现其程序化运行时。"),
    ("surface_antigravity_cli", "integrates_with", "surface_antigravity_app", "CLI 与桌面 App 共享同一代理底座与运行时。"),
    ("surface_antigravity_ide", "integrates_with", "surface_antigravity_app", "IDE 与桌面 App 共享同一代理底座与运行时。"),
    ("sdk_impl_antigravity", "integrates_with", "channel_vertex_agent_platform", "SDK 可通过 Vertex AI / Gemini Enterprise 配置接入企业平台。"),
]

added_inst = 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    label_dup = any(x["label"] == inst["label"] for x in existing.values())
    if label_dup:
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_inst += 1

added_rel = 0
for src, rel, tgt, note in new_relations:
    if src not in existing or tgt not in existing:
        continue
    key = (src, rel, tgt)
    if key in rel_keys:
        continue
    ont["relations"].append({"source_id": src, "relation": rel, "target_id": tgt, "note": note})
    rel_keys.add(key)
    added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print("added instances", added_inst, "added relations", added_rel)
print("total instances", len(ont["instances"]), "total relations", len(ont["relations"]))
