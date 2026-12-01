#!/usr/bin/env python3
"""Round 254 phase-10 incremental addition: Chrome HIPAA/ZDR availability boundary."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

# Re-read the latest disk JSON before merging.
data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data.setdefault("instances", [])
relations = data.setdefault("relations", [])

instance_id = "doc_chrome_hipaa_zdr_availability_boundary"
instance = {
    "id": instance_id,
    "class": "SecurityBoundary",
    "label": "Claude in Chrome 在 HIPAA 与 ZDR 组织中的可用性边界",
    "license_status": "official-public-docs-derived",
    "summary": "官方 Chrome 文档：Enterprise 组织启用 HIPAA 时，Claude in Chrome 默认关闭，Owner 可在 Organization settings > Claude in Chrome 开启；Anthropic BAA 不覆盖经 Claude in Chrome 发送到第三方站点的数据。组织启用 ZDR 后，Claude in Chrome 在 Claude Code 内不可用；即使 Owner 已在组织设置开启或传入 --chrome，它仍保持关闭，/chrome 会报告 Claude in Chrome 被组织策略禁用；组织允许时，浏览器扩展仍可在 Claude Code 之外使用。",
    "sources": [
        "https://code.claude.com/docs/en/chrome",
    ],
    "attributes": {
        "area": "chrome",
        "doc_key": "hipaa-zdr-availability",
    },
}

existing_ids = {x["id"] for x in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

if instance_id in existing_ids:
    raise SystemExit("Instance already present; no write performed.")

relations_to_add = [
    {
        "source_id": "class:SecurityBoundary",
        "source_label": "class:SecurityBoundary",
        "relation": "instance_of",
        "relation_label": "归类为",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "TBox class registration edge",
    },
    {
        "source_id": "claude_code_cli",
        "source_label": "Claude Code CLI",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "Official Chrome documentation: HIPAA default-off/BAA exclusion and ZDR forced-policy boundary",
    },
    {
        "source_id": "chrome_integration",
        "source_label": "Claude in Chrome 浏览器集成",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "Browser extension availability inside Claude Code is constrained by HIPAA/ZDR organization policy",
    },
]

instances.append(instance)
for rel in relations_to_add:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_triples:
        continue
    relations.append(rel)

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Added {instance_id}; instances={len(instances)}, relations={len(relations)}")
