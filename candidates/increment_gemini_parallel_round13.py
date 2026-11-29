#!/usr/bin/env python3
"""Gemini/ADK parallel phase round 13: add verified ADK workflow concepts.

Only public Google ADK documentation is used. No TBox class, relation
signature, or boundary definition is changed.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ADK_DOCS = "https://adk.dev/"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {item["id"] for item in ont["instances"]}
existing_labels = {item["label"] for item in ont["instances"]}
existing_triples = {
    (rel["source_id"], rel["relation"], rel["target_id"]) for rel in ont["relations"]
}

required_anchors = ["agent_google_adk"]
anchors = {item["id"]: item for item in ont["instances"]}
for anchor_id in required_anchors:
    if anchor_id not in anchors:
        raise SystemExit(f"missing anchor {anchor_id}")

new_instances = [
    {
        "id": "cap_adk_human_input",
        "class": "Capability",
        "label": "ADK human-in-the-loop input node",
        "license_status": "official-documentation-capability",
        "summary": "ADK 图工作流可加入人类输入（HITL）节点：用于数据录入、决策核验或操作授权；节点暂停执行直到收到用户回复，回复再作为输入传递给下一节点。Python 使用 RequestInput 与提示词，TypeScript 中对应 RequestInput 产出。",
        "sources": [ADK_DOCS + "graphs/human-input/"],
        "attributes": {"framework": "ADK", "pattern": "human-in-the-loop", "runtime_object": "RequestInput"},
    },
    {
        "id": "cap_adk_retry_timeout",
        "class": "Capability",
        "label": "ADK node retry policy and timeout",
        "license_status": "official-documentation-capability",
        "summary": "ADK 可为图工作流节点附加重试策略与超时设置：节点失败时按重试策略再次执行，直至成功或达到最大尝试次数，之后失败才向上游传播；未配置重试策略的节点不自动重试。TypeScript、Java、Kotlin 依赖的工作流 API 属实验性，生产使用前需核对官方状态。",
        "sources": [ADK_DOCS + "graphs/retry/"],
        "attributes": {"framework": "ADK", "reliability": ["retry-policy", "timeout"], "experimental_languages": ["TypeScript", "Java", "Kotlin"]},
    },
    {
        "id": "cap_adk_dynamic_workflow",
        "class": "Capability",
        "label": "ADK dynamic programmatic workflow",
        "license_status": "official-documentation-capability",
        "summary": "ADK 动态工作流以编程方式定义流程，作为静态图路径结构的灵活替代：开发语言可直接构建步骤与节点编排，配合节点注解生成运行时包装；适合需要按运行条件动态组织步骤的代理工作流。",
        "sources": [ADK_DOCS + "graphs/dynamic/"],
        "attributes": {"framework": "ADK", "pattern": "dynamic-workflow", "alternative_to": "static-graph-workflow"},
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
                "exposes": "提供能力",
            }[relation],
            "target_id": target_id,
            "target_label": target.get("label", target_id),
            "channel_or_note": note,
        }
    )


added = []
for item in new_instances:
    if item["id"] in existing_ids or item["label"] in existing_labels:
        continue
    ont["instances"].append(item)
    existing_ids.add(item["id"])
    existing_labels.add(item["label"])
    added.append(item)

anchors = {item["id"]: item for item in ont["instances"]}

for item in added:
    add_rel(
        f"class:{item['class']}",
        "instance_of",
        item["id"],
        "TBox class membership; official public ADK documentation.",
    )
    add_rel(
        "agent_google_adk",
        "exposes",
        item["id"],
        "ADK framework exposes this documented workflow capability.",
    )

for rel in relations:
    ont["relations"].append(rel)

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"added instances={len(added)} relations={len(relations)}")
print("instance ids:", [item["id"] for item in added])
print(f"counts: {len(ont['instances'])} instances, {len(ont['relations'])} relations")
