#!/usr/bin/env python3
"""Temporary round206 Gemini ABox increment; excluded from formal commit."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = ontology["instances"]
relations = ontology["relations"]

existing_ids = {item["id"] for item in instances}
existing_labels = {item["label"].lower() for item in instances}
existing_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_instances = [
    {
        "id": "cap_gemini_thinking",
        "class": "Capability",
        "label": "Gemini model thinking process and thought-step reasoning capability",
        "license_status": "official-documentation-capability",
        "summary": "Gemini 模型在回答前先进行内部推理；Interactions API 将推理表示为 steps 数组中的专用 thought 步骤，包含加密签名与可选 summary。thinking_level 控制推理强度；无状态模式必须原样保留历史 thought 块与签名，以维持跨轮推理连续性。",
        "sources": [
            "https://ai.google.dev/gemini-api/docs/thinking"
        ],
        "attributes": {
            "framework": "Gemini Interactions API",
            "reasoning_step": "thought",
            "controls": ["thinking_level", "thinking_summaries"]
        }
    },
    {
        "id": "model_gemini_lyria",
        "class": "ModelService",
        "label": "Lyria music generation model family",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管音乐生成模型服务；模型 ID、音频格式、时长与服务条款以 Google 官方文档为准。",
        "summary": "Google Lyria 音乐生成模型家族，经 Gemini API / Interactions API 调用。Lyria 3 Clip（lyria-3-clip-preview）面向 30 秒短片、循环与预览；Lyria 3.5（lyria-3.5）生成含主歌、副歌、桥段的完整歌曲；支持文本与图片输入，输出 44.1 kHz 高保真立体声，默认 MP3，可请求 WAV 音频响应。",
        "sources": [
            "https://ai.google.dev/gemini-api/docs/music-generation"
        ],
        "attributes": {
            "media": "music-generation",
            "provider": "Google",
            "model_ids": ["lyria-3-clip-preview", "lyria-3.5"],
            "audio_format": ["MP3", "WAV"]
        }
    }
]

by_id = {item["id"]: item for item in instances}
new_relations = [
    {
        "source_id": "class:Capability",
        "source_label": "class:Capability",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "cap_gemini_thinking",
        "target_label": new_instances[0]["label"],
        "channel_or_note": ""
    },
    {
        "source_id": "api_gemini_interactions",
        "source_label": by_id["api_gemini_interactions"]["label"],
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "cap_gemini_thinking",
        "target_label": new_instances[0]["label"],
        "channel_or_note": "Interactions API 暴露模型思考步骤与推理摘要能力。"
    },
    {
        "source_id": "class:ModelService",
        "source_label": "class:ModelService",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "model_gemini_lyria",
        "target_label": new_instances[1]["label"],
        "channel_or_note": ""
    },
    {
        "source_id": "vendor_google",
        "source_label": by_id["vendor_google"]["label"],
        "relation": "offers",
        "relation_label": "offers",
        "target_id": "model_gemini_lyria",
        "target_label": new_instances[1]["label"],
        "channel_or_note": ""
    },
    {
        "source_id": "model_gemini_lyria",
        "source_label": new_instances[1]["label"],
        "relation": "depends_on",
        "relation_label": "depends on",
        "target_id": "model_gemini_series",
        "target_label": by_id["model_gemini_series"]["label"],
        "channel_or_note": "Lyria 音乐生成模型归属 Gemini API 模型服务体系。"
    }
]

for item in new_instances:
    if item["id"] in existing_ids:
        raise SystemExit(f"Duplicate instance id: {item['id']}")
    if item["label"].lower() in existing_labels:
        raise SystemExit(f"Duplicate instance label: {item['label']}")
    instances.append(item)

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_keys:
        raise SystemExit(f"Duplicate relation: {key}")
    if rel["target_id"] not in existing_ids and rel["target_id"] not in {x["id"] for x in new_instances}:
        raise SystemExit(f"Missing target: {rel['target_id']}")
    relations.append(rel)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added instances={len(new_instances)} relations={len(new_relations)} total_instances={len(instances)} total_relations={len(relations)}")
