#!/usr/bin/env python3
"""Gemini round286: add GA Gemini 4 Carbon / Hydrogen / Neon model services.

Only official public blog.google and deepmind.google / antigravity.google sources
are used. TBox classes, relation signatures and boundaries are not modified.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

data = json.loads(ONTO.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]
existing_ids = {i["id"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

NEW = [
    {
        "id": "model_gemini_4_carbon",
        "class": "ModelService",
        "label": "Gemini 4 Carbon frontier long-horizon reasoning model",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管前沿推理模型服务；经 Gemini API / Google AI Studio 与 Antigravity 调用，API Key 鉴权，计费与服务条款以 Google 官方文档为准；模型服务不等同于开源权重许可证。",
        "summary": "Gemini 4 Carbon 面向长程软件工程、网络安全与科学推理的前沿模型，2026-11-10 公开发布；与 Argon 并列于 Gemini 4 代家族，承担复杂多步编码、调试与开放式科研任务。",
        "sources": [
            "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/",
            "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-4-carbon-developers/",
        ],
        "attributes": {
            "media": "reasoning",
            "provider": "Google",
            "generation": "Gemini 4",
            "tier": "Carbon",
            "status": "stable",
        },
    },
    {
        "id": "model_gemini_4_hydrogen",
        "class": "ModelService",
        "label": "Gemini 4 Hydrogen fast everyday coding and agentic workflow model",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管高效模型服务；经 Gemini API / Google AI Studio、Gemini App、Google Search 与 Antigravity 等表面调用，API Key 鉴权，条款以 Google 官方文档为准；不等同于开源权重许可证。",
        "summary": "Gemini 4 Hydrogen 面向日常编码与各类代理工作流的快速执行模型，2026-11-12 全球上线；在 AI Studio 各档位、Gemini API、Gemini App、Google Search 与 Antigravity 可用，与 Carbon、Argon 形成快慢分层。",
        "sources": [
            "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
            "https://deepmind.google/models/model-cards/gemini-4-hydrogen/",
        ],
        "attributes": {
            "media": "reasoning",
            "provider": "Google",
            "generation": "Gemini 4",
            "tier": "Hydrogen",
            "status": "stable",
        },
    },
    {
        "id": "model_gemini_4_neon",
        "class": "ModelService",
        "label": "Gemini 4 Neon balanced depth-and-efficiency agentic model",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管平衡型代理模型服务；经 Gemini API 与 Antigravity 桌面 App / CLI / IDE 扩展调用，订阅档位与服务条款以 Google 官方文档为准；不等同于开源权重许可证。",
        "summary": "Gemini 4 Neon 在 Carbon（深度长程）与 Hydrogen（快速日常）之间取得深度与效率平衡，2026-11-18 GA；为 Antigravity Pro/Ultra 默认模型，Orchestrator 将 Neon 规划器与 Hydrogen 执行器配对；模型源自 Carbon 架构演进。",
        "sources": [
            "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/",
            "https://antigravity.google/blog/gemini-4-neon-in-google-antigravity",
        ],
        "attributes": {
            "media": "reasoning",
            "provider": "Google",
            "generation": "Gemini 4",
            "tier": "Neon",
            "status": "stable",
        },
    },
]

added_inst, added_rel = 0, 0
for inst in NEW:
    if inst["id"] in existing_ids:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    instances.append(inst)
    added_inst += 1
    label = inst["label"]
    triples = [
        ("class:ModelService", "class:ModelService", "instance_of", "归类为",
         inst["id"], label, ""),
        ("vendor_google", "Google AI / Gemini", "offers", "提供",
         inst["id"], label, "Google 提供该 Gemini 4 模型服务。"),
        (inst["id"], label, "depends_on", "依赖",
         "model_gemini_series", "Google Gemini Model Service",
         "归属 Gemini 模型服务家族。"),
    ]
    for source_id, source_label, rel, rel_label, target_id, target_label, note in triples:
        triple = (source_id, rel, target_id)
        if triple in existing_triples:
            continue
        relations.append({
            "source_id": source_id,
            "source_label": source_label,
            "relation": rel,
            "relation_label": rel_label,
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": note,
        })
        existing_triples.add(triple)
        added_rel += 1

ONTO.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"total instances={len(instances)} relations={len(relations)}")
