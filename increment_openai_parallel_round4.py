#!/usr/bin/env python3
"""OpenAI parallel round 4: Agents SDK TS repo, Assistants thread/run primitives, Codex cloud surface.

Controlled rules: TBox classes/relations only; dedupe by id/label/triple; sources official.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_JS_DOC = "https://openai.github.io/openai-agents-js/"
SRC_JS_REPO = "https://github.com/openai/openai-agents-js"
SRC_ASSISTANTS_FAQ = "https://help.openai.com/zh-hans-cn/articles/8550641-assistants-api-v2-faq"
SRC_CODEX_LAUNCH = "https://openai.com/index/introducing-upgrades-to-codex/"
SRC_CODEX_NPM = "https://www.npmjs.com/package/@openai/codex"

new_instances = [
    {
        "id": "repo_openai_agents_js",
        "class": "RepositoryArtifact",
        "label": "openai/openai-agents-js 官方代码仓库",
        "license_status": "open-source-sdk-repository",
        "permissions": "仓库许可证、贡献条款与包版本以官方 GitHub 仓库与 npm 发布页为准。",
        "summary": "OpenAI Agents SDK TypeScript/JavaScript 官方仓库，对应 npm 包 @openai/agents；提供 Agent、Runner、Handoffs、Guardrails、Sessions、Tracing、沙箱代理与实时代理等组件，与 Python Agents SDK 并列。",
        "sources": [SRC_JS_REPO, SRC_JS_DOC],
        "attributes": {"language": "TypeScript/JavaScript", "package": "@openai/agents", "framework": "OpenAI Agents SDK"},
    },
    {
        "id": "session_openai_assistants_thread",
        "class": "Session",
        "label": "Assistants API · Thread（助手与用户的对话线程）",
        "license_status": "proprietary-cloud-api-session-primitive",
        "permissions": "线程消息历史、上下文截断策略、向量库挂载与留存期限以 OpenAI Assistants API 官方文档为准。",
        "summary": "Thread 是 Assistants API 中助手与用户之间的对话会话，独立于 Assistant 对象存在；线程保存消息历史，当对话超出模型上下文长度时截断最旧消息。Assistants API v2 已弃用，新项目应迁移到 Responses API。",
        "sources": [SRC_ASSISTANTS_FAQ],
        "attributes": {"api": "Assistants API v2", "lifecycle": "deprecated; migrate to Responses API", "stores": "message history with context truncation"},
    },
    {
        "id": "session_openai_assistants_run",
        "class": "Session",
        "label": "Assistants API · Run（线程上的助手执行任务）",
        "license_status": "proprietary-cloud-api-session-primitive",
        "permissions": "Run 状态轮询、流式输出、工具调用与审批流程以 OpenAI Assistants API 官方文档为准。",
        "summary": "Run 在给定 Thread 上把 Assistant 与模型、指令和工具绑定并执行一次任务；应用通过轮询 Run 状态或订阅流式事件获取完成结果、工具调用与最终消息。Assistants API v2 已弃用，新项目使用 Responses API。",
        "sources": [SRC_ASSISTANTS_FAQ],
        "attributes": {"api": "Assistants API v2", "lifecycle": "deprecated; migrate to Responses API", "binds": "Assistant + Thread + model + tools"},
    },
    {
        "id": "product_openai_codex_cloud",
        "class": "Product",
        "label": "OpenAI Codex Cloud（云端隔离沙箱代理任务）",
        "license_status": "proprietary-cloud-agent-surface",
        "permissions": "云端沙箱隔离、仓库与环境挂载、任务状态、合并/拉取代码与配额以 OpenAI Codex 官方文档及 ChatGPT 套餐为准。",
        "summary": "Codex Cloud 在后台隔离沙箱中运行代理任务，挂载仓库与环境后生成可供审阅、合并或拉回本地的代码；与本地 Codex CLI、IDE 扩展、GitHub 评审和移动端任务通过同一 ChatGPT 账号保持上下文衔接。",
        "sources": [SRC_CODEX_LAUNCH, SRC_CODEX_NPM],
        "attributes": {"surface": "cloud sandbox agent", "linked_surfaces": ["Codex CLI", "IDE extension", "GitHub review", "ChatGPT mobile"]},
    },
]

new_relations = [
    ("product_openai_agents_sdk", "documented_by", "repo_openai_agents_js", "TypeScript/JavaScript Agents SDK 官方仓库"),
    ("repo_openai_agents_js", "implements", "product_openai_agents_sdk", "TS/JS 实现 Agents SDK 组件"),
    ("api_openai_assistants", "integrates_with", "session_openai_assistants_thread", "Assistants API 会话线程原语"),
    ("api_openai_assistants", "integrates_with", "session_openai_assistants_run", "Assistants API 线程执行原语"),
    ("session_openai_assistants_run", "integrates_with", "session_openai_assistants_thread", "Run 在 Thread 上执行"),
    ("product_openai_codex", "bundles", "product_openai_codex_cloud", "Codex 产品族包含云端沙箱任务面"),
    ("product_openai_codex_cloud", "exposes_surface", "proto_openai_responses", "云端 Codex 任务经 Responses API 模型服务"),
]

added_inst, added_rel = 0, 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_inst += 1

for src, rel, tgt, note in new_relations:
    key = (src, rel, tgt)
    if key in rel_keys:
        continue
    if src not in existing or tgt not in existing:
        raise SystemExit(f"missing endpoint: {src} -> {rel} -> {tgt}")
    ont["relations"].append({
        "source_id": src,
        "source_label": existing[src]["label"],
        "relation": rel,
        "relation_label": rel.replace("_", " "),
        "target_id": tgt,
        "target_label": existing[tgt]["label"],
        "channel_or_note": note,
    })
    rel_keys.add(key)
    added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel}")
print(f"total_instances={len(ont['instances'])} total_relations={len(ont['relations'])} boundaries={len(ont['boundaries'])}")
