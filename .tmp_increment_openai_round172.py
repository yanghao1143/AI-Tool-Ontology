#!/usr/bin/env python3
"""OpenAI Agents SDK parallel ontology increment — round 172 (phase 32).

Only official public OpenAI sources are referenced. TBox classes, relation
signatures and existing boundaries are not changed. This temporary script is
not committed to the formal ontology repository.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

AGENTS_HOME = "https://openai.github.io/openai-agents-python/"
RUNNING_URL = "https://openai.github.io/openai-agents-python/running_agents/"
LIFECYCLE_URL = "https://openai.github.io/openai-agents-python/ref/lifecycle/"
VISUALIZATION_URL = "https://openai.github.io/openai-agents-python/visualization/"
FILTERS_URL = "https://openai.github.io/openai-agents-python/ref/extensions/handoff_filters/"
SESSIONS_URL = "https://openai.github.io/openai-agents-python/sessions/"
REALTIME_GUIDE = "https://openai.github.io/openai-agents-python/realtime/guide/"

NEW_INSTANCES = [
    {
        "id": "cap_openai_agents_lifecycle_hooks",
        "class": "Capability",
        "label": "Agents SDK · Lifecycle Hooks（代理运行生命周期回调）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "回调钩子名、触发时机与覆盖方法以 Agents SDK Python 官方文档为准；账号、配额、密钥与服务条款不在本体中记录。",
        "summary": "RunHooks / AgentHooks / RunHooksBase 在代理运行各阶段接收回调：on_llm_start、on_llm_end、on_agent_start、on_agent_end、on_handoff、on_tool_start、on_tool_end；开发者子类按需覆盖方法以观测代理循环或接入自定义处理。",
        "sources": [LIFECYCLE_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "hooks": [
                "on_llm_start", "on_llm_end",
                "on_agent_start", "on_agent_end",
                "on_handoff", "on_tool_start", "on_tool_end",
            ],
        },
    },
    {
        "id": "cap_openai_agents_run_execution",
        "class": "Capability",
        "label": "Agents SDK · Runner 执行编排（同步 / 异步 / 批量、取消与错误处理）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "执行模式、取消行为与错误恢复路径以 Agents SDK Python 官方文档为准。",
        "summary": "Runner 支持同步、异步与批量方式执行代理运行；运行可被取消，并配套错误处理与恢复路径；执行输出与回放项由 Results 对象承载。",
        "sources": [RUNNING_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "execution_modes": ["synchronous", "asynchronous", "batched"],
        },
    },
    {
        "id": "cap_openai_agents_visualization",
        "class": "Capability",
        "label": "Agents SDK · Agent Visualization（运行图生成与展示）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "可视化图形、嵌入位置与保存方式以 Agents SDK Python 官方文档为准。",
        "summary": "基于追踪数据生成代理运行图，支持在 Notebook 与 Web 应用中展示、自定义图形并保存可视化结果；REPL 提供配套展示实用工具。",
        "sources": [VISUALIZATION_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
        },
    },
    {
        "id": "cap_openai_agents_handoff_filters",
        "class": "Capability",
        "label": "Agents SDK · Handoff Filters（移交输入上下文过滤器）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "内置过滤器名称与裁剪范围以 Agents SDK Python 扩展参考文档为准。",
        "summary": "扩展层内置通用移交输入过滤器：default_handoff_history_mapper 将会话历史映射为移交输入，nest_handoff_history 嵌套保留移交历史，remove_all_tools 在移交时移除全部工具；供 Handoffs 委派前后裁剪代理上下文。",
        "sources": [FILTERS_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "filters": [
                "default_handoff_history_mapper",
                "nest_handoff_history",
                "remove_all_tools",
            ],
        },
    },
    {
        "id": "memctx_openai_agents_sqlalchemy_session",
        "class": "MemoryContext",
        "label": "Agents SDK · SQLAlchemy Session（关系数据库持久会话后端）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "会话后端、历史合并与存储范围以 Agents SDK Sessions 官方文档为准；数据库凭证不记录在本体中。",
        "summary": "SQLAlchemy 持久会话后端（SQLAlchemySession）为 Agents SDK Sessions 提供基于关系数据库的历史与记忆存储，与会话恢复、历史检索与合并控制配合使用。",
        "sources": [SESSIONS_URL, FILTERS_URL],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "backend": "SQLAlchemy",
        },
    },
    {
        "id": "cap_openai_realtime_approvals",
        "class": "Capability",
        "label": "Realtime Agent · 工具审批、中断与回放跟踪",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "审批状态、中断事件与回放跟踪字段以 Realtime Agents SDK 官方指南为准。",
        "summary": "Realtime 代理运行内的工具审批流程，并记录中断事件与回放跟踪；与实时会话生命周期、移交和护栏并列管理。",
        "sources": [REALTIME_GUIDE, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
        },
    },
]

# (source_id, relation, target_id, note)
NEW_RELATIONS = [
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_lifecycle_hooks", "Agents SDK 暴露生命周期回调钩子。"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_run_execution", "Agents SDK 暴露 Runner 执行编排能力。"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_visualization", "Agents SDK 暴露运行可视化能力。"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_handoff_filters", "Agents SDK 暴露移交上下文过滤器扩展。"),
    ("product_openai_agents_sdk", "exposes", "memctx_openai_agents_sqlalchemy_session", "Agents SDK 暴露 SQLAlchemy 持久会话后端。"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_realtime_approvals", "Agents SDK 暴露实时代理工具审批与中断跟踪。"),
    ("cap_openai_agents_handoff_filters", "integrates_with", "cap_openai_handoffs", "移交过滤器配合 Handoffs 委派裁剪上下文。"),
    ("memctx_openai_agents_sqlalchemy_session", "integrates_with", "cap_openai_sessions", "SQLAlchemy 后端接入 Sessions 持久记忆层。"),
    ("cap_openai_realtime_approvals", "integrates_with", "cap_openai_realtime_agents", "审批与中断跟踪挂接 Realtime Agents 运行。"),
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_ids = {i["id"] for i in ontology["instances"]}
    existing_rels = {
        (r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]
    }

    added_inst = 0
    for inst in NEW_INSTANCES:
        if inst["id"] in existing_ids:
            continue
        ontology["instances"].append(inst)
        existing_ids.add(inst["id"])
        added_inst += 1
        cls = inst["class"]
        rel_key = (f"class:{cls}", "instance_of", inst["id"])
        if rel_key not in existing_rels:
            ontology["relations"].append({
                "source_id": f"class:{cls}",
                "source_label": f"class:{cls}",
                "relation": "instance_of",
                "relation_label": "instance_of",
                "target_id": inst["id"],
                "target_label": inst["label"],
                "channel_or_note": "",
            })
            existing_rels.add(rel_key)

    added_rel = 0
    for src, rel, tgt, note in NEW_RELATIONS:
        key = (src, rel, tgt)
        if key in existing_rels:
            continue
        src_label = next((i["label"] for i in ontology["instances"] if i["id"] == src), src)
        tgt_label = next((i["label"] for i in ontology["instances"] if i["id"] == tgt), tgt)
        ontology["relations"].append({
            "source_id": src,
            "source_label": src_label,
            "relation": rel,
            "relation_label": rel,
            "target_id": tgt,
            "target_label": tgt_label,
            "channel_or_note": note,
        })
        existing_rels.add(key)
        added_rel += 1

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"added instances={added_inst} relations={added_rel}")
    print(f"total instances={len(ontology['instances'])} relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
