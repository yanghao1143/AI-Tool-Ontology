#!/usr/bin/env python3
"""Phase 15 round 143: add official acceptable-use policy boundary."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

with ONTOLOGY.open(encoding="utf-8") as f:
    ontology = json.load(f)

instance_id = "doc_legal_acceptable_use_policy_boundary"
existing_ids = {item["id"] for item in ontology["instances"]}
existing_triples = {
    (rel["source_id"], rel["relation"], rel["target_id"]) for rel in ontology["relations"]
}

if instance_id in existing_ids:
    raise SystemExit(f"{instance_id} already exists")

anchors = {item["id"]: item for item in ontology["instances"]}
for anchor_id in ("claude_code_cli", "agent_sdk_python", "agent_sdk_typescript"):
    if anchor_id not in anchors:
        raise SystemExit(f"missing anchor {anchor_id}")

instance = {
    "id": instance_id,
    "class": "SecurityBoundary",
    "label": "Acceptable use（Anthropic Usage Policy）使用政策边界",
    "license_status": "official-doc-derived",
    "summary": (
        "官方 legal-and-compliance 文档说明 Claude Code 使用受 Anthropic Usage Policy "
        "（Acceptable use）约束；Pro、Max、Ultra 套餐对外标注的用量限额，以普通、个人使用 "
        "Claude Code 与 Agent SDK 为前提。本条目只记录政策适用范围与限额前提，不收录政策条文、"
        "内部执行机制或未公开审核规则。"
    ),
    "sources": [
        "https://code.claude.com/docs/en/legal-and-compliance",
        "https://www.anthropic.com/legal/aup",
    ],
    "attributes": {
        "area": "usage_policy",
        "policy_name": "Anthropic Usage Policy",
        "covered_surfaces": ["Claude Code", "Agent SDK"],
        "advertised_limit_plans": ["Pro", "Max", "Ultra"],
        "boundary_note": "Records applicability and ordinary-individual-usage premise only; not policy text or enforcement details.",
    },
}

relations = [
    {
        "source_id": "class:SecurityBoundary",
        "source_label": "SecurityBoundary",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "TBox class membership; official public documentation.",

    }
]

for anchor_id in ("claude_code_cli", "agent_sdk_python", "agent_sdk_typescript"):
    anchor = anchors[anchor_id]
    triple = (anchor_id, "constrained_by", instance_id)
    if triple in existing_triples:
        continue
    relations.append(
        {
            "source_id": anchor_id,
            "source_label": anchor["label"],
            "relation": "constrained_by",
            "relation_label": "受边界约束",
            "target_id": instance_id,
            "target_label": instance["label"],
            "channel_or_note": "Official legal-and-compliance documentation: usage policy applies; advertised plan limits assume ordinary individual usage.",
        }
    )

ontology["instances"].append(instance)
ontology["relations"].extend(relations)

with ONTOLOGY.open("w", encoding="utf-8") as f:
    json.dump(ontology, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"added {instance_id}: {len(relations)} relation(s)")
print(f"counts: {len(ontology['instances'])} instances, {len(ontology['relations'])} relations")
