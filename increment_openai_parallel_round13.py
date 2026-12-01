#!/usr/bin/env python3
"""OpenAI Agents SDK parallel ontology increment — round 13.

Only official public OpenAI sources are referenced. TBox classes, relation
signatures and existing boundaries are not changed.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

AGENTS_URL = "https://openai.github.io/openai-agents-python/agents/"
RUN_CONFIG_URL = "https://openai.github.io/openai-agents-python/ref/run_config/"
TOOL_CONTEXT_URL = "https://openai.github.io/openai-agents-python/ref/tool_context/"
MODEL_SETTINGS_URL = "https://openai.github.io/openai-agents-python/ref/model_settings/"
RUNNING_URL = "https://openai.github.io/openai-agents-python/running_agents/"
MODELS_URL = "https://openai.github.io/openai-agents-python/models/"
HOME = "https://openai.github.io/openai-agents-python/"

NEW_INSTANCES = [
    {
        "id": "cap_openai_agents_agent_definition",
        "class": "Capability",
        "label": "Agents SDK · Agent 定义配置（指令、工具、模型与运行属性）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "字段名、类型与默认行为以 Agents SDK 官方 Python/TypeScript 文档为准；本节点不记录业务提示词、密钥或模型私有代号。",
        "summary": "Agent 是携带指令、工具与可选运行行为的 LLM 配置单元；基础属性包括 name、instructions/prompt、handoff_description、handoffs、model、model_settings、temperature/top_p、tool_choice、tools、mcp_servers/mcp_config、input/output guardrails、output_type、hooks 与 tool_use_behavior；设置 output_type 时模型按结构化输出返回。SandboxAgent 在同一套概念之上增加 default_manifest、base_instructions、capabilities 与 run_as，用于工作区范围内的运行。",
        "sources": [AGENTS_URL, HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "surface": "agent-definition",
        },
    },
    {
        "id": "cap_openai_agents_run_config",
        "class": "Capability",
        "label": "Agents SDK · RunConfig 单次运行配置",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "配置项名称与类型以官方 RunConfig 参考文档为准；参数是否可用受具体模型与提供方约束，本节点不记录运行时提示词或会话快照。",
        "summary": "RunConfig 承载单次代理运行的配置：model、model_provider、model_settings、移交输入过滤器与历史映射、输入/输出护栏、追踪开关与追踪元数据、会话输入回调、模型输入过滤器、工具错误格式化器、会话设置、沙箱与工具执行配置，以及工具未找到与工具重名策略；RunOptions 另携带 context、max_turns、hooks 与 run_config。",
        "sources": [RUN_CONFIG_URL, RUNNING_URL, HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "object": "RunConfig",
            "companion_object": "RunOptions",
        },
    },
    {
        "id": "cap_openai_agents_tool_context",
        "class": "Capability",
        "label": "Agents SDK · ToolContext 工具调用上下文",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "上下文字段与审批辅助方法以官方 ToolContext 参考文档为准；上下文只在代码侧传给工具、回调与钩子，不进入 LLM 提示。",
        "summary": "函数工具调用接收 ToolContext，承载 run_config、tool_name、tool_arguments、tool_call_id、tool_call、tool_namespace、agent、qualified_tool_name、context、usage 与 tool_input；对象提供工具审批、拒绝辅助方法以及审批状态查询。该上下文用于向工具函数、回调与钩子传递依赖和运行信息，不作为模型可见输入。",
        "sources": [TOOL_CONTEXT_URL, AGENTS_URL, HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "object": "ToolContext",
        },
    },
    {
        "id": "cap_openai_agents_model_settings",
        "class": "Capability",
        "label": "Agents SDK · ModelSettings 模型调用参数",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "参数清单与支持度以官方 ModelSettings 参考文档和对应模型 API 文档为准；本节点不记录模型私有推理常量或未发布参数。",
        "summary": "ModelSettings 保存调用 LLM 时的可选模型参数，例如 temperature、top_p、惩罚项与截断设置；并非所有模型或提供方都支持全部参数，使用前需对照具体模型 API 文档。模型选择与提供方路径可由 Agent、RunConfig 或默认模型提供方决定。",
        "sources": [MODEL_SETTINGS_URL, MODELS_URL, HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "object": "ModelSettings",
        },
    },
]

NEW_RELATIONS = [
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_agent_definition"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_run_config"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_tool_context"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_model_settings"),
    ("cap_openai_agents_run_config", "integrates_with", "cap_openai_agents_model_settings"),
    ("cap_openai_agents_agent_definition", "integrates_with", "cap_openai_agents_model_settings"),
    ("cap_openai_agents_tool_context", "integrates_with", "cap_openai_function_tools"),
]

RELATION_LABELS = {
    "instance_of": "归类为",
    "implements": "实现",
    "depends_on": "依赖",
    "integrates_with": "集成",
    "exposes": "提供能力",
    "delegates_to": "委派",
    "connects_via": "经由协议连通",
    "constrained_by": "受边界约束",
    "bundles": "捆绑",
    "communicates_with": "通信",
    "offers": "提供",
    "serves_backend_for": "作为后端服务于",
    "exposes_surface": "暴露接入面",
    "documented_by": "由公开文档说明",
}


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    by_id = {item["id"]: item for item in instances}
    existing_triples = {
        (r["source_id"], r["relation"], r["target_id"]) for r in relations
    }

    added_instances = 0
    for instance in NEW_INSTANCES:
        if instance["id"] in by_id:
            raise SystemExit(f"Duplicate instance id: {instance['id']}")
        if any(item["label"] == instance["label"] for item in instances):
            raise SystemExit(f"Duplicate instance label: {instance['label']}")
        instances.append(instance)
        by_id[instance["id"]] = instance
        added_instances += 1

    added_relations = 0
    for source, relation, target in NEW_RELATIONS:
        if source not in by_id or target not in by_id:
            raise SystemExit(f"Missing endpoint: {source} -> {target}")
        triple = (source, relation, target)
        if triple in existing_triples:
            continue
        if relation not in RELATION_LABELS:
            raise SystemExit(f"Relation outside TBox whitelist: {relation}")
        relations.append(
            {
                "source_id": source,
                "source_label": by_id[source]["label"],
                "relation": relation,
                "relation_label": RELATION_LABELS[relation],
                "target_id": target,
                "target_label": by_id[target]["label"],
                "channel_or_note": "",
            }
        )
        existing_triples.add(triple)
        added_relations += 1

    ONTOLOGY.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(instances)} total_relations={len(relations)}")


if __name__ == "__main__":
    main()
