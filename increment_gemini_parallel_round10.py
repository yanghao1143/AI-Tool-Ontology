#!/usr/bin/env python3
"""Gemini parallel phase round 10: add verified official model families absent
from the ABox: Transcribe (STT), Live Translate (speech-to-speech), Omni Flash
(video with native audio), Deep Research Max, and Gemini 4 Argon.

Source: official Google AI for Developers models reference
https://ai.google.dev/gemini-api/docs/models (last updated 2026-10-28 UTC).
No TBox class, relation signature, or boundary changes. Per-version SKU variants
are kept inside the family summaries; only distinct capability families become
separate ModelService instances.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

MODELS_DOC = "https://ai.google.dev/gemini-api/docs/models"

new_instances = [
    {
        "id": "model_gemini_transcribe",
        "class": "ModelService",
        "label": "Gemini Transcribe speech-to-text model family",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管语音转文本模型服务；调用经 Gemini API 端点与 API Key 鉴权，计费与服务条款以 Google 官方文档为准；模型服务不等同于开源权重许可证。",
        "summary": "Gemini 3.5 Transcribe 低延迟语音转文本模型，支持按语句的语言检测、说话人分离、词级时间戳与自定义词汇偏置；归属 Gemini API Audio 模型族。",
        "sources": [MODELS_DOC],
        "attributes": {"media": "speech-to-text", "provider": "Google"},
    },
    {
        "id": "model_gemini_live_translate",
        "class": "ModelService",
        "label": "Gemini Live Translate real-time speech-to-speech translation model",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管实时语音翻译模型服务；经 Gemini Live/语音 API 接入，服务条款与可用性以 Google 官方文档为准。",
        "summary": "Gemini 3.5 Live Translate 低延迟实时语音到语音翻译模型，支持 70 余种语言；属 Live API 语音模型方向，与文本 TTS、语音转文本条目分开建模。",
        "sources": [MODELS_DOC],
        "attributes": {"media": "speech-translation", "provider": "Google"},
    },
    {
        "id": "model_gemini_omni_flash",
        "class": "ModelService",
        "label": "Gemini Omni Flash video generation and editing model",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管生成式媒体模型服务；视频生成与原生音频输出经 Gemini API 媒体端点接入，服务条款以 Google 官方文档为准。",
        "summary": "Gemini Omni Flash 快速视频生成与编辑模型，支持关键帧插值、画面延展并附带原生音频；归属 Gemini API Generative media 模型族，与 Nano Banana 图像模型分开建模。",
        "sources": [MODELS_DOC],
        "attributes": {"media": "video-generation", "provider": "Google"},
    },
    {
        "id": "model_gemini_deep_research_max",
        "class": "ModelService",
        "label": "Gemini Deep Research Max research synthesis model",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管代理研究模型服务；与基础 Deep Research 同属 Gemini API 工具与代理模型方向，调用条款以 Google 官方文档为准。",
        "summary": "Gemini Deep Research Max 在自动上下文收集与综合上追求最大覆盖度，跨数百个来源汇总研究材料；是基础 Deep Research 的更高覆盖度档位，与 agent_gemini_deep_research 同属研究代理模型族。",
        "sources": [MODELS_DOC],
        "attributes": {"media": "agentic-research", "provider": "Google"},
    },
    {
        "id": "model_gemini_4_argon",
        "class": "ModelService",
        "label": "Gemini 4 Argon flagship reasoning model",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管旗舰推理模型服务；模型规格、上下文窗口与可用性以 Gemini API 官方模型文档为准；不等同于开源模型许可证。",
        "summary": "Gemini 4 Argon 旗舰推理模型，统一 1M 上下文窗口，支持最长至 1M token 的长解码；属 Gemini 4 代旗舰推理家族，与既有 2.5 / 3.x 系列条目并列。",
        "sources": [MODELS_DOC],
        "attributes": {"media": "reasoning", "provider": "Google", "generation": "Gemini 4"},
    },
]

new_relations = []
for inst in new_instances:
    new_relations.append(("vendor_google", "offers", inst["id"]))
    new_relations.append((inst["id"], "depends_on", "model_gemini_series"))

added_i = 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing.add(inst["id"])
    added_i += 1

label_by_id = {i["id"]: i["label"] for i in ont["instances"]}
added_r = 0
for src, rel, tgt in new_relations:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if src not in existing or tgt not in existing:
        raise SystemExit(f"missing endpoint: {src} / {tgt}")
    ont["relations"].append({
        "source_id": src,
        "source_label": label_by_id[src],
        "relation": rel,
        "relation_label": rel.replace("_", " "),
        "target_id": tgt,
        "target_label": label_by_id[tgt],
        "channel_or_note": "",
    })
    existing_triples.add(triple)
    added_r += 1

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_i} relations={added_r}")
print(f"total instances={len(ont['instances'])} relations={len(ont['relations'])}")
