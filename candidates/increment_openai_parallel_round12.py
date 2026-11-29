#!/usr/bin/env python3
"""OpenAI Agents SDK parallel ontology increment — round 12.

Only official public OpenAI / Agents SDK documentation is referenced. TBox
classes, relation signatures and existing boundaries are not changed.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

AGENTS_HOME = "https://openai.github.io/openai-agents-python/"
TOOLS_URL = "https://openai.github.io/openai-agents-python/tools/"
MODELS_URL = "https://openai.github.io/openai-agents-python/models/"
IMAGES_API = "https://platform.openai.com/docs/api-reference/images"

NEW_INSTANCES = [
    {
        "id": "cap_openai_agents_as_tools",
        "class": "Capability",
        "label": "Agents SDK · Agents as Tools（代理作为可调用工具）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "代理暴露为工具的调用边界、参数与返回语义以 Agents SDK Python 官方文档为准；该模式不移交完整对话与历史，区别于完整 Handoff。",
        "summary": "除完整 Handoff 外，SDK 可把另一个代理暴露为普通可调用工具，在不接管整段对话与历史的情况下被主代理调用；该模式与 Function Tool 工具目录及多代理编排衔接。",
        "sources": [TOOLS_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "pattern": "agents-as-tools",
        },
    },
    {
        "id": "cap_openai_agents_model_provider",
        "class": "Capability",
        "label": "Agents SDK · 模型提供方与模型形态选择（Responses / Chat Completions / 非 OpenAI 提供方）",
        "license_status": "open-source-sdk-documented-capability",
        "permissions": "模型形态、传输方式与提供方扩展点以 Agents SDK Python 官方文档为准；不同提供方对工具、多模态输入与结构化输出的支持存在差异，凭证与配额不记录在本体中。",
        "summary": "SDK 内置 OpenAI 模型路径：OpenAIResponsesModel 走 Responses API（默认 HTTP，可切换 WebSocket 传输），OpenAIChatCompletionsModel 走 Chat Completions；模型可按 Agent、RunConfig 或默认提供方选择，并提供接入非 OpenAI 提供方的扩展点。",
        "sources": [MODELS_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "model_shapes": ["OpenAIResponsesModel", "OpenAIChatCompletionsModel"],
        },
    },
    {
        "id": "tool_openai_image_generation",
        "class": "Tool",
        "label": "Agents SDK · Image Generation Tool（托管图像生成工具）",
        "license_status": "official-hosted-api-tool",
        "permissions": "图像生成工具的调用条件、返回形式与模型/平台支持以 Responses API、Images API 与 Agents SDK 官方文档为准。",
        "summary": "OpenAI 托管工具之一，模型在代理运行中按提示词调用生成图像；由 OpenAI 服务器侧执行，与 Web Search、File Search、Code Interpreter 等同属 SDK 托管工具目录，底层对接 OpenAI Images API 模型服务。",
        "sources": [TOOLS_URL, IMAGES_API],
        "attributes": {
            "hosted_by": "OpenAI Responses API",
            "tool_type": "image generation",
        },
    },
]

NEW_RELATIONS = [
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_as_tools"),
    ("cap_openai_agents_as_tools", "integrates_with", "cap_openai_handoffs"),
    ("cap_openai_agents_as_tools", "integrates_with", "cap_openai_function_tools"),
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_model_provider"),
    ("cap_openai_agents_model_provider", "integrates_with", "api_openai_responses"),
    ("cap_openai_agents_model_provider", "integrates_with", "proto_openai_chat_completions"),
    ("tool_openai_image_generation", "exposes", "product_openai_agents_sdk"),
    ("tool_openai_image_generation", "integrates_with", "proto_openai_responses"),
    ("tool_openai_image_generation", "integrates_with", "api_openai_images"),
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
