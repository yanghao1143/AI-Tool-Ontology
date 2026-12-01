#!/usr/bin/env python3
"""Gemini parallel phase round 178: add verified official Google/ADK tools.

Only public Google/ADK documentation and official linked sources are used.
No TBox class, relation signature, or boundary definition is changed.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

GEMINI_DOCS = "https://ai.google.dev/gemini-api/docs/grounding"
ADK_DOCS = "https://google.github.io/adk-docs/"
ADK_GROUNDING = ADK_DOCS + "grounding/google_search_grounding/"
ADK_SEARCH_INTEGRATION = ADK_DOCS + "integrations/google-search/"
ADK_CODE_EXECUTION = ADK_DOCS + "integrations/code-execution/"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {item["id"] for item in ont["instances"]}
existing_triples = {
    (rel["source_id"], rel["relation"], rel["target_id"]) for rel in ont["relations"]
}
anchors = {item["id"]: item for item in ont["instances"]}

required = [
    "agent_google_adk",
    "api_gemini_interactions",
    "sdk_impl_adk_kotlin",
]
for anchor_id in required:
    if anchor_id not in anchors:
        raise SystemExit(f"missing anchor {anchor_id}")

new_instances = [
    {
        "id": "tool_gemini_search_grounding",
        "class": "Tool",
        "label": "Gemini API Grounding with Google Search tool",
        "license_status": "official-public-docs-derived",
        "summary": "Gemini API 的 Google Search 接地工具在请求中接入 Google Search 检索；响应返回 groundingMetadata、支撑链接片段与搜索建议，用于提升事实性、时效性并为答案保留可核验来源。模型版本、检索模式与展示要求以官方 Gemini API 文档为准。",
        "sources": [GEMINI_DOCS],
        "attributes": {
            "framework": "Gemini API",
            "tool_kind": "search-grounding",
            "source_metadata": ["groundingChunks", "groundingSupports", "searchEntryPoint"],
        },
    },
    {
        "id": "tool_adk_google_search",
        "class": "Tool",
        "label": "ADK Google Search grounding tool",
        "license_status": "official-public-docs-derived",
        "summary": "ADK 的 Google Search 接地工具把代理连接到实时网页信息；在代理定义中加入 google_search / GOOGLE_SEARCH 工具后，模型可在需要时触发检索，将网页结果注入上下文，并在最终响应中附带来源链接与接地元数据。Python、TypeScript、Java 的可用版本以官方 ADK 文档为准。",
        "sources": [ADK_GROUNDING, ADK_SEARCH_INTEGRATION],
        "attributes": {
            "framework": "ADK",
            "tool_kind": "google-search-grounding",
            "languages": ["Python", "TypeScript", "Java"],
        },
    },
    {
        "id": "tool_adk_code_execution",
        "class": "Tool",
        "label": "ADK built-in Code Execution tool",
        "license_status": "official-public-docs-derived",
        "summary": "ADK 内置代码执行工具供代理在 Gemini 2 及更高版本模型下运行计算、数据整理或小型脚本；官方文档说明该工具在单个代理实例内存在单工具限制，具体执行器、语言实现与限制以 ADK 官方集成文档为准。",
        "sources": [ADK_CODE_EXECUTION],
        "attributes": {
            "framework": "ADK",
            "tool_kind": "built-in-code-execution",
            "supported_models": "Gemini 2 and later",
        },
    },
]

relations: list[dict[str, str]] = []
relation_labels = {
    "instance_of": "instance_of",
    "implements": "实现",
    "documented_by": "documented by",
    "integrates_with": "集成",
    "depends_on": "依赖",
    "exposes": "提供能力",
    "constrained_by": "受边界约束",
    "exposes_surface": "暴露接入面",
}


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
            "relation_label": relation_labels[relation],
            "target_id": target_id,
            "target_label": target.get("label", target_id),
            "channel_or_note": note,
        }
    )


added = [item for item in new_instances if item["id"] not in existing_ids]
for item in added:
    ont["instances"].append(item)
anchors = {item["id"]: item for item in ont["instances"]}

for item in added:
    add_rel(
        f"class:{item['class']}",
        "instance_of",
        item["id"],
        "TBox class membership; official public Google/ADK documentation.",
    )

add_rel(
    "api_gemini_interactions",
    "exposes",
    "tool_gemini_search_grounding",
    "Gemini API surface exposes the Google Search grounding tool.",
)
add_rel(
    "agent_google_adk",
    "integrates_with",
    "tool_adk_google_search",
    "ADK agents integrate the Google Search grounding tool.",
)
add_rel(
    "agent_google_adk",
    "integrates_with",
    "tool_adk_code_execution",
    "ADK agents integrate the built-in code execution tool.",
)
# Closure cleanup: Kotlin ADK SDK implementation class-membership edge was absent.
add_rel(
    "class:SDKImplementation",
    "instance_of",
    "sdk_impl_adk_kotlin",
    "TBox class membership; official public ADK documentation.",
)

for rel in relations:
    ont["relations"].append(rel)

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={len(added)} relations={len(relations)}")
print("instance ids:", [item["id"] for item in added])
print(f"counts: {len(ont['instances'])} instances, {len(ont['relations'])} relations")
