#!/usr/bin/env python3
"""Phase 30 round 255: add verified transcript viewer surface to the ABox."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ontology_path = BASE / "claude_code_ontology.json"
data = json.loads(ontology_path.read_text(encoding="utf-8"))

instance_id = "doc_interactive_transcript_viewer"
source_url = "https://code.claude.com/docs/en/interactive-mode"

existing_ids = {x["id"] for x in data["instances"]}
existing_rels = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

if instance_id in existing_ids:
    raise SystemExit(f"{instance_id} already exists")

instance = {
    "id": instance_id,
    "class": "Surface",
    "label": "Transcript viewer（交互式会话转录查看器）",
    "license_status": "official-public-docs-derived",
    "summary": "交互式终端内查看当前会话转录记录的界面；它是历史对话的展示层，不替代本地 transcript 存储，也不等同于会话导出或恢复机制。",
    "sources": [source_url],
    "attributes": {
        "area": "interactive-mode",
        "surface": "terminal",
    },
}

relations = [
    {
        "source_id": "class:Surface",
        "source_label": "class:Surface",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "TBox Surface 标准类挂载",
    },
    {
        "source_id": "surface_terminal",
        "source_label": "终端 CLI 形态",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "终端 CLI 暴露转录查看界面",
    },
    {
        "source_id": instance_id,
        "source_label": instance["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "session_transcript",
        "target_label": "本地 transcript 会话记录",
        "channel_or_note": "查看界面读取会话转录记录；查看器与记录存储分离",
    },
]

for rel in relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_rels:
        raise SystemExit(f"relation already exists: {key}")
    data["relations"].append(rel)

data["instances"].append(instance)
ontology_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instance={instance_id} relations={len(relations)}")
print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
