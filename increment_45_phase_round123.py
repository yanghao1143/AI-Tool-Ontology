#!/usr/bin/env python3
"""Round123 (45 phase): add uncovered pinned-tier model picker env-var fields
(NAME / DESCRIPTION / SUPPORTED_CAPABILITIES) from official env-vars doc.
Deduped by instance id, label and relation triple against disk latest JSON."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

DOC_ENV = "https://code.claude.com/docs/en/env-vars"

# id, class, label, summary, license, anchors[(relation, target)], source, note
entries = [
    (
        "env_tier_picker_model_name",
        "Capability",
        "ANTHROPIC_DEFAULT_{HAIKU,OPUS,SONNET,FABLE}_MODEL_NAME：内置档位模型在 /model 选择器固定行的显示名称",
        "官方 env-vars 文档 Model configuration 小节：为 Haiku / Opus / Sonnet / Fable 四个内置档位的固定模型行设置选择器显示名称；未设置时，若 Claude Code 识别到固定模型 ID 则显示模型名，否则显示固定 ID。",
        "official-public-documentation-entry",
        [("integrates_with", "set_model_picker"), ("integrates_with", "model_service_claude")],
        DOC_ENV,
        "pinned tier model picker row display name",
    ),
    (
        "env_tier_picker_model_description",
        "Capability",
        "ANTHROPIC_DEFAULT_{HAIKU,OPUS,SONNET,FABLE}_MODEL_DESCRIPTION：内置档位模型在 /model 选择器固定行的显示描述",
        "官方 env-vars 文档 Model configuration 小节：设置四个内置档位固定模型行在选择器中的显示描述；未设置时回退为以 Custom Haiku model 等开头的默认描述。",
        "official-public-documentation-entry",
        [("integrates_with", "set_model_picker"), ("integrates_with", "model_service_claude")],
        DOC_ENV,
        "pinned tier model picker row display description",
    ),
    (
        "env_tier_picker_model_capabilities",
        "Capability",
        "ANTHROPIC_DEFAULT_{HAIKU,OPUS,SONNET,FABLE}_MODEL_SUPPORTED_CAPABILITIES：内置档位固定模型逗号分隔的能力清单",
        "官方 env-vars 文档 Model configuration 小节：以逗号分隔列出固定模型支持的能力（例如 effort、thinking）；该清单描述模型档位能力，与 availableModels 白名单、自定义模型选项的描述字段分开标注。",
        "official-public-documentation-entry",
        [("integrates_with", "set_model_picker"), ("integrates_with", "model_service_claude")],
        DOC_ENV,
        "pinned tier model supported capabilities list",
    ),
]

added_inst = 0
added_rel = 0
for (iid, cls, label, summary, license_status, anchors, source, note) in entries:
    if iid in existing or label in labels:
        continue
    inst = {
        "id": iid,
        "class": cls,
        "label": label,
        "license_status": license_status,
        "summary": summary,
        "sources": [source],
        "attributes": {"concept": label},
    }
    ont["instances"].append(inst)
    existing[iid] = inst
    added_inst += 1
    for rel, target in anchors:
        triple = (iid, rel, target)
        if triple in triples:
            continue
        ont["relations"].append({
            "source_id": iid,
            "source_label": label,
            "relation": rel,
            "relation_label": rel,
            "target_id": target,
            "target_label": target,
            "channel_or_note": note,
        })
        triples.add(triple)
        added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"totals instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont.get('boundaries', []))}")
