#!/usr/bin/env python3
"""OpenAI parallel ontology increment — round 13.

Only official public OpenAI Help Center / Platform documentation and the
official OpenAPI repository are referenced. TBox classes, relation signatures
and existing boundaries are not changed. Temporary increment script itself is
excluded from the formal commit.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

CHAT_COMPLETIONS_DOC = "https://platform.openai.com/docs/api-reference/chat/create"
OPENAPI_REPO = "https://github.com/openai/openai-openapi"
POLICY_CONSUMER = "https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance"
POLICY_SHARING = "https://help.openai.com/en/articles/10306912-sharing-feedback-evaluation-and-fine-tuning-data-and-api-inputs-and-outputs-with-openai"

NEW_INSTANCES = [
    {
        "id": "api_openai_chat_completions",
        "class": "APISurface",
        "label": "OpenAI Chat Completions API（对话补全 REST 接入面）",
        "license_status": "proprietary-cloud-api-surface",
        "permissions": "端点、认证、消息格式、工具字段、模型参数与配额以 OpenAI Platform 官方文档与控制台为准；本体不记录密钥或组织配置。",
        "summary": "Chat Completions 是 `/v1/chat/completions` 的传统对话接入面，以 messages 角色数组组织请求，支持工具调用、流式响应与结构化输出；与 Responses API 分开建模。跨厂商复用该兼容格式不等于服务条款、许可证或官方认证等同。",
        "sources": [CHAT_COMPLETIONS_DOC, OPENAPI_REPO],
        "attributes": {
            "endpoint": "/v1/chat/completions",
            "surface_type": "REST conversation completion",
            "relation_to_responses": "Responses API 为单独接入面；两者请求格式与资源语义不混同。",
        },
    },
    {
        "id": "boundary_openai_api_data_policy",
        "class": "SecurityBoundary",
        "label": "OpenAI API 与商业工作区默认不用于基础模型训练边界",
        "license_status": "official-doc-derived",
        "permissions": "数据保留、共享开关、反馈收集、安全分类器训练与安全评估的适用范围以 OpenAI 官方帮助中心与企业隐私页面为准；本边界只记录公开政策口径，不记录组织配额、密钥或具体数据。",
        "summary": "默认情况下，API 以及 ChatGPT Business、Enterprise、Edu 工作区的输入与输出不用于改进基础模型；组织所有者可在项目或组织级数据控制中开启自愿共享反馈、评估、微调与 API 输入输出数据。另一小部分未开启定制保留且非销售托管的 API 客户，其 API 内容可用于安全分类器训练与安全评估，该用途独立于基础模型训练且无需模型训练同意。Free、Plus、Pro 等个体套餐口径不同，可在数据控制设置中退出；商业协议与个体条款不互相推导。",
        "sources": [POLICY_CONSUMER, POLICY_SHARING],
        "attributes": {
            "default_training_scope": [
                "API inputs/outputs",
                "ChatGPT Business workspace",
                "ChatGPT Enterprise workspace",
                "ChatGPT Edu workspace",
            ],
            "separate_use": "Safety classifier training and safety evaluations are distinct from foundation model training.",
        },
    },
]

NEW_RELATIONS = [
    ("vendor_openai", "offers", "api_openai_chat_completions"),
    ("api_openai_chat_completions", "integrates_with", "proto_openai_chat_completions"),
    ("api_openai_chat_completions", "integrates_with", "cap_openai_function_calling"),
    ("api_openai_chat_completions", "integrates_with", "cap_openai_structured_outputs"),
    ("cap_openai_agents_model_provider", "integrates_with", "api_openai_chat_completions"),
    ("api_openai_chat_completions", "constrained_by", "boundary_openai_api_data_policy"),
    ("api_openai_responses", "constrained_by", "boundary_openai_api_data_policy"),
    ("product_chatgpt_enterprise", "constrained_by", "boundary_openai_api_data_policy"),
    ("product_chatgpt_business", "constrained_by", "boundary_openai_api_data_policy"),
]

RELATION_LABELS = {
    "instance_of": "instance_of",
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
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

    added_instances = 0
    for instance in NEW_INSTANCES:
        if instance["id"] in by_id:
            raise SystemExit(f"Duplicate instance id: {instance['id']}")
        if any(item["label"] == instance["label"] for item in instances):
            raise SystemExit(f"Duplicate instance label: {instance['label']}")
        instances.append(instance)
        by_id[instance["id"]] = instance
        relations.append(
            {
                "source_id": f"class:{instance['class']}",
                "source_label": f"class:{instance['class']}",
                "relation": "instance_of",
                "relation_label": RELATION_LABELS["instance_of"],
                "target_id": instance["id"],
                "target_label": instance["label"],
                "channel_or_note": "",
            }
        )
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
