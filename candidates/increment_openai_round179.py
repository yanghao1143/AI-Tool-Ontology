#!/usr/bin/env python3
"""OpenAI Agents SDK parallel ontology increment — round 179 (phase 32).

Only official public OpenAI Agents SDK documentation references are used.
TBox classes, relation signatures and existing boundaries are unchanged.
This temporary script is excluded from the formal commit.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

AGENTS_URL = "https://openai.github.io/openai-agents-python/agents/"
SESSIONS_URL = "https://openai.github.io/openai-agents-python/sessions/"
REALTIME_GUIDE = "https://openai.github.io/openai-agents-python/realtime/guide/"
RESPONSES_API = "https://platform.openai.com/docs/api-reference/responses"

RELATION_LABELS = {
    "instance_of": "归类为",
    "exposes": "提供能力",
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
}

NEW_INSTANCES = [
    {
        "id": "cap_openai_agent_cloning",
        "class": "Capability",
        "label": "Agents SDK · Agent Clone（代理浅拷贝与属性覆盖）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "clone() 的拷贝语义与共享列表范围以 Agents SDK Python 官方文档为准；账号、密钥与服务条款不记录在本体中。",
        "summary": "Agent.clone() 基于 dataclasses.replace 浅拷贝代理并可覆盖名称、指令、模型等属性；未覆盖的工具、移交、MCP 服务器与护栏列表仍与原代理共享同一列表容器，需传入新列表才能获得独立集合。",
        "sources": [AGENTS_URL],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "copy_semantics": "shallow copy via dataclasses.replace",
        },
    },
    {
        "id": "cap_openai_tool_use_behavior",
        "class": "Capability",
        "label": "Agents SDK · Tool Use Behavior（工具结果回灌与停止策略）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "工具结果处理模式与停止规则以 Agents SDK Python 官方文档为准；权限边界不在此条目中声明。",
        "summary": "tool_use_behavior 控制工具调用结果如何回到代理循环：默认 run_llm_again 由模型再次处理工具结果，stop_on_first_tool 采用首个工具输出作为最终响应，StopAtTools 在指定工具被调用时停止，自定义 ToolsToFinalOutputFunction 可决定结束运行或继续交给模型；框架在工具调用后自动重置 tool_choice 以避免循环。",
        "sources": [AGENTS_URL],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "modes": [
                "run_llm_again",
                "stop_on_first_tool",
                "StopAtTools",
                "ToolsToFinalOutputFunction",
            ],
        },
    },
    {
        "id": "cap_openai_prompt_templates",
        "class": "Capability",
        "label": "Agents SDK · Prompt Templates（平台提示词模板与动态提示）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "模板 ID、版本、变量与动态构造时机以 Agents SDK Python 官方文档为准；模板内容与提示词参数不收录在本体中。",
        "summary": "OpenAI 模型经由 Responses API 接入时，Agent 的 prompt 字段可引用平台提示词模板（模板 id、version 与 variables），也可通过运行时函数依据上下文动态返回模板配置；静态模板对象与动态生成函数两条路径并列。",
        "sources": [AGENTS_URL, RESPONSES_API],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "prompt_configuration": "Responses API prompt object or dynamic prompt function",
        },
    },
    {
        "id": "session_openai_realtime_runtime_session",
        "class": "Session",
        "label": "Realtime Agent · RealtimeSession（实时会话运行对象）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "实时会话事件、历史同步与工具执行范围以 Realtime Agents SDK 官方指南为准；通话凭证与 call_id 不记录在本体中。",
        "summary": "RealtimeSession 是 RealtimeRunner 创建的长期实时会话对象：发送文本或音频输入、迭代会话事件、维护本地历史、在后台执行工具并同步护栏状态与当前代理；RealtimeAgent、RealtimeRunner 与 RealtimeModel 传输抽象围绕该会话生命周期协作。",
        "sources": [REALTIME_GUIDE, AGENTS_URL],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "components": ["RealtimeAgent", "RealtimeRunner", "RealtimeSession", "RealtimeModel"],
        },
    },
    {
        "id": "memctx_openai_responses_compaction_session",
        "class": "MemoryContext",
        "label": "Agents SDK · Responses Compaction Session（历史压缩会话包装器）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "压缩触发条件、历史恢复与压缩模式以 Agents SDK Sessions 官方文档为准；存储凭证与会话访问授权不记录在本体中。",
        "summary": "OpenAIResponsesCompactionSession 包装底层会话后端，使用 Responses API responses.compact 压缩已存历史；可按阈值自动压缩，压缩模式 previous_response_id 依赖响应链保留的响应 ID，input 模式在响应链不可用时由当前会话项重建压缩请求；压缩失败时包装器尝试恢复原历史。",
        "sources": [SESSIONS_URL],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "compaction_modes": ["previous_response_id", "input", "auto"],
        },
    },
    {
        "id": "memctx_openai_agents_alternative_session_backends",
        "class": "MemoryContext",
        "label": "Agents SDK · 内置会话后端集合（SQLite / Redis / MongoDB / Dapr / 加密包装等）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "各后端适用场景、扩展依赖与存储信任边界以 Agents SDK Sessions 官方文档为准；数据库、缓存密钥与访问授权不记录在本体中。",
        "summary": "除 SQLAlchemy 后端外，SDK 内置 SQLite、Async SQLite、Redis、MongoDB、Dapr state store、Advanced SQLite 与 EncryptedSession 等会话实现；EncryptedSession 是叠加在底层后端之上的加密与 TTL 包装器，另有 OpenAI Conversations API 托管历史会话实现。",
        "sources": [SESSIONS_URL],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "backends": [
                "SQLiteSession",
                "AsyncSQLiteSession",
                "RedisSession",
                "MongoDBSession",
                "DaprSession",
                "AdvancedSQLiteSession",
                "EncryptedSession",
                "OpenAIConversationsSession",
            ],
        },
    },
    {
        "id": "cap_openai_sandbox_workspace_manifest",
        "class": "Capability",
        "label": "Sandbox Agent · 工作区清单、权限与隔离能力",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "清单声明、快照规格、工作区条目与沙箱能力范围以 Agents SDK 沙箱代理官方文档为准；宿主机秘密与本地文件访问授权不在本体中记录。",
        "summary": "SandboxAgent 在普通代理之上附带 default_manifest、base_instructions、capabilities 与 run_as；沙箱概念模型包含 Manifest、Permissions、SnapshotSpec、Workspace entries 以及 Filesystem、Shell、Memory、Skills、Compaction 等受限能力，配合 Unix 本地与 Docker 沙箱客户端隔离工作区运行。",
        "sources": [AGENTS_URL],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "sandbox_model": ["Manifest", "Permissions", "SnapshotSpec", "Workspace entries", "Capabilities"],
        },
    },
]

# (source_id, relation, target_id, note)
NEW_RELATIONS = [
    ("product_openai_agents_sdk", "exposes", "cap_openai_agent_cloning", "Agents SDK 暴露代理克隆与浅拷贝能力。"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_tool_use_behavior", "Agents SDK 暴露工具结果回灌与停止策略。"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_prompt_templates", "Agents SDK 暴露平台提示词模板与动态提示配置。"),
    ("product_openai_agents_sdk", "exposes", "session_openai_realtime_runtime_session", "Agents SDK 暴露 RealtimeSession 实时会话运行对象。"),
    ("product_openai_agents_sdk", "exposes", "memctx_openai_responses_compaction_session", "Agents SDK 暴露 Responses 历史压缩会话包装器。"),
    ("product_openai_agents_sdk", "exposes", "memctx_openai_agents_alternative_session_backends", "Agents SDK 暴露其他内置会话后端实现。"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_sandbox_workspace_manifest", "Agents SDK 暴露沙箱工作区清单与隔离能力。"),
    ("cap_openai_agent_cloning", "integrates_with", "cap_openai_handoffs", "克隆代理可继承或覆盖移交目标列表。"),
    ("cap_openai_tool_use_behavior", "integrates_with", "cap_openai_function_tools", "工具结果策略作用于代理注册的函数工具调用。"),
    ("cap_openai_prompt_templates", "integrates_with", "api_openai_responses", "模板提示配置经由 Responses API 提示字段接入。"),
    ("session_openai_realtime_runtime_session", "integrates_with", "cap_openai_realtime_agents", "实时会话对象承载 RealtimeAgent 的运行循环。"),
    ("session_openai_realtime_runtime_session", "integrates_with", "proto_openai_realtime_transport", "实时会话经由 Realtime 传输通道连接服务端。"),
    ("session_openai_realtime_runtime_session", "integrates_with", "cap_openai_realtime_approvals", "会话内工具审批、中断与回放跟踪挂接实时会话。"),
    ("memctx_openai_responses_compaction_session", "integrates_with", "cap_openai_sessions", "压缩会话包装器接入 Sessions 历史记忆层。"),
    ("memctx_openai_responses_compaction_session", "integrates_with", "session_openai_previous_response_id", "previous_response_id 压缩模式使用响应链响应标识。"),
    ("memctx_openai_responses_compaction_session", "integrates_with", "memctx_openai_agents_context", "压缩会话与运行上下文依赖一起管理代理状态。"),
    ("memctx_openai_agents_alternative_session_backends", "integrates_with", "cap_openai_sessions", "其余内置后端接入 Sessions 持久记忆层。"),
    ("memctx_openai_agents_alternative_session_backends", "integrates_with", "memctx_openai_agents_sqlalchemy_session", "其他后端与 SQLAlchemy 会话后端并列作为会话存储实现。"),
    ("cap_openai_sandbox_workspace_manifest", "integrates_with", "product_openai_sandbox_agents", "清单与隔离能力由 Sandbox Agents 产品形态承载。"),
    ("cap_openai_sandbox_workspace_manifest", "constrained_by", "boundary_permission_sandbox", "沙箱工作区能力受权限与沙箱边界约束。"),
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
                "relation_label": RELATION_LABELS["instance_of"],
                "target_id": inst["id"],
                "target_label": inst["label"],
                "channel_or_note": "",
            })
            existing_rels.add(rel_key)

    added_rel = 0
    labels = {i["id"]: i["label"] for i in ontology["instances"]}
    for src, rel, tgt, note in NEW_RELATIONS:
        key = (src, rel, tgt)
        if key in existing_rels:
            continue
        ontology["relations"].append({
            "source_id": src,
            "source_label": labels.get(src, src),
            "relation": rel,
            "relation_label": RELATION_LABELS[rel],
            "target_id": tgt,
            "target_label": labels.get(tgt, tgt),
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
