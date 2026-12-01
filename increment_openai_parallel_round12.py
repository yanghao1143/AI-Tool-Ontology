#!/usr/bin/env python3
"""OpenAI Agents SDK parallel ontology increment — round 12.

Only official public OpenAI sources are referenced. TBox classes, relation
signatures and existing boundaries are not changed.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

RUNNING_URL = "https://openai.github.io/openai-agents-python/running_agents/"
AGENTS_HOME = "https://openai.github.io/openai-agents-python/"

NEW_INSTANCES = [
    {
        "id": "cap_openai_agents_model_input_filter",
        "class": "Capability",
        "label": "Agents SDK · Model Input Filter（模型调用前输入过滤回调）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "回调签名、输入项形态与会话历史合并顺序以 Agents SDK Python 官方文档为准；本节点不记录具体业务提示词或敏感输入内容。",
        "summary": "RunConfig.call_model_input_filter 在模型调用前编辑准备好的模型输入；回调接收当前代理、上下文与合并后的输入项（存在会话历史时已并入本轮），返回必填 input 为输入项列表的 ModelInputData；Runner 传入输入列表副本，回调可裁剪、替换或重排而不就地改动原始列表。使用会话时回调在历史加载并合并之后运行；使用服务端对话状态时，回调作用于下一次 Responses API 调用的准备载荷；典型用途为脱敏、裁剪过长历史或追加系统指引。",
        "sources": [RUNNING_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "run_config_field": "call_model_input_filter",
            "return_type": "ModelInputData",
        },
    },
    {
        "id": "cap_openai_agents_error_handlers",
        "class": "Capability",
        "label": "Agents SDK · Run Error Handlers（运行错误处理器）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "受支持错误类别与处理器返回形态以 Agents SDK Python 官方文档为准；处理器只返回受控最终输出，不改变底层错误类型定义。",
        "summary": "Runner 各入口接受 error_handlers 字典，按错误类别注册处理器；受支持键为 max_turns、model_refusal 与 invalid_final_output；对应错误触发时可返回受控最终输出，而不是让运行以该错误直接结束。",
        "sources": [RUNNING_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "handler_keys": ["max_turns", "model_refusal", "invalid_final_output"],
        },
    },
    {
        "id": "boundary_openai_trace_sensitive_data",
        "class": "SecurityBoundary",
        "label": "Agents SDK · 追踪敏感数据包含边界（trace_include_sensitive_data）",
        "license_status": "official-doc-derived",
        "permissions": "该边界只记录 RunConfig 配置口径：追踪是否纳入模型与工具调用的输入输出；不记录任何追踪内容、密钥、提示词或会话快照。",
        "summary": "RunConfig.trace_include_sensitive_data 配置追踪中是否纳入潜在敏感数据，例如 LLM 与工具调用的输入和输出；是否包含由该运行配置开关决定，与追踪导出目标、workflow 名称和 trace id 等其他追踪配置项分开。",
        "sources": [RUNNING_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "run_config_field": "trace_include_sensitive_data",
            "scope": ["LLM inputs/outputs", "tool call inputs/outputs"],
        },
    },
]

NEW_RELATIONS = [
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_model_input_filter"),
    ("cap_openai_agents_model_input_filter", "integrates_with", "cap_openai_agents_run_execution"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_error_handlers"),
    ("cap_openai_agents_error_handlers", "integrates_with", "cap_openai_agents_run_execution"),
    ("product_openai_agents_sdk", "constrained_by", "boundary_openai_trace_sensitive_data"),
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
