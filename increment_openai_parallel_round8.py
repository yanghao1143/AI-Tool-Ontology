#!/usr/bin/env python3
"""Round 8 OpenAI parallel increment: o1 reasoning series, audio ASR/TTS models,
custom GPTs retirement boundary. Official public sources only; TBox untouched."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_O1_BLOG = "https://openai.com/index/introducing-o1/"
SRC_O1_PRO = "https://platform.openai.com/docs/models/o1-pro"
SRC_O1_API = "https://openai.com/index/introducing-o1-in-the-api/"
SRC_AUDIO_BLOG = "https://openai.com/index/introducing-next-generation-audio-models/"
SRC_AUDIO_FAQ = "https://help.openai.com/articles/7031512-audio-api-faq"
SRC_GPTS_HELP = "https://help.openai.com/articles/8554407-gpts-in-chatgpt"
SRC_PLATFORM = "https://platform.openai.com/docs/introduction"

new_instances = [
    {
        "id": "model_openai_o1_series",
        "class": "ModelService",
        "label": "OpenAI o1 Reasoning Model Series（o1 / o1-pro 推理模型）",
        "license_status": "proprietary-cloud-model-service",
        "summary": "o1 系列是 OpenAI 训练为回答前先思考（reinforcement learning 推理）的模型，面向科学、编码与数学等复杂多步任务；API 侧提供 o1、o1-pro 等档位，支持 function calling、结构化输出、视觉输入与 reasoning_effort 参数；o1-pro 仅在 Responses API 提供。早期 o1-preview / o1-mini 已从 API 退役。模型权重未公开，属托管 API 模型服务。",
        "sources": [SRC_O1_BLOG, SRC_O1_PRO, SRC_O1_API],
        "attributes": {
            "family": "o1 reasoning",
            "retired_variants": ["o1-preview", "o1-mini"],
            "endpoints": ["Responses API", "Chat Completions"],
        },
    },
    {
        "id": "model_openai_audio_transcription",
        "class": "ModelService",
        "label": "OpenAI Speech-to-Text Transcription Models（gpt-4o-transcribe / gpt-4o-mini-transcribe / whisper-1）",
        "license_status": "proprietary-cloud-model-service",
        "summary": "语音转文本模型族：新一代 gpt-4o-transcribe 与 gpt-4o-mini-transcribe 在词错率、语言识别与口音/噪声鲁棒性上优于原 Whisper；legacy whisper-1 经 transcriptions 与 translations 端点调用，不支持流式转写；持续输入音频流转写由 Realtime 转写模型承担。模型服务与开放分发的 Whisper 开源代码仓库分开标注。",
        "sources": [SRC_AUDIO_BLOG, SRC_AUDIO_FAQ],
        "attributes": {
            "endpoints": ["/v1/audio/transcriptions", "/v1/audio/translations"],
            "legacy_model": "whisper-1",
        },
    },
    {
        "id": "model_openai_audio_tts",
        "class": "ModelService",
        "label": "OpenAI Text-to-Speech Model（gpt-4o-mini-tts）",
        "license_status": "proprietary-cloud-model-service",
        "summary": "文本转语音模型 gpt-4o-mini-tts，经 speech（/v1/audio/speech）端点合成语音；开发者可通过指令控制说话方式（语气、风格），输出仅限人工预设音色并受平台监控。属托管音频模型服务，与 Realtime API 实时语音模型族区分。",
        "sources": [SRC_AUDIO_BLOG, SRC_PLATFORM],
        "attributes": {"endpoint": "/v1/audio/speech", "model": "gpt-4o-mini-tts"},
    },
    {
        "id": "product_openai_custom_gpts",
        "class": "Product",
        "label": "ChatGPT Custom GPTs（自定义 GPT，计划停用并迁移至插件）",
        "license_status": "mixed-product-verify-official-terms",
        "summary": "自定义 GPT 是为特定目的配置的 ChatGPT 版本，组合指令、知识文件、可选工具能力与外部应用/动作；GPT 不使用已保存记忆、自定义指令或历史对话，每轮对话从零开始。官方 Help Center 记录其停用计划：受影响 Enterprise 工作区新建 GPT 已于 2026-10-26 停止（FedRAMP 除外），标准退役日 2026-12-11，FedRAMP 及获批延期工作区为 2027-02-28；工作流计划迁移到 Plugins。",
        "sources": [SRC_GPTS_HELP],
        "attributes": {
            "retirement_date_standard": "2026-12-11",
            "retirement_date_fedramp_extended": "2027-02-28",
            "migration_target": "Plugins",
            "memory_boundary": "GPTs do not use saved memory, custom instructions or prior conversations",
        },
    },
]

new_relations = [
    ("vendor_openai", "offers", "model_openai_o1_series", "OpenAI 提供 o1 推理模型服务"),
    ("model_openai_o1_series", "exposes_surface", "proto_openai_responses", "o1 系列经 Responses API 暴露（o1-pro 仅 Responses）"),
    ("vendor_openai", "offers", "model_openai_audio_transcription", "OpenAI 提供语音转文本模型服务"),
    ("vendor_openai", "offers", "model_openai_audio_tts", "OpenAI 提供文本转语音模型服务"),
    ("model_openai_audio_transcription", "integrates_with", "api_openai_realtime", "持续音频流转写与 Realtime API 实时语音能力衔接"),
    ("vendor_openai", "offers", "product_openai_custom_gpts", "OpenAI 在 ChatGPT 内提供自定义 GPT 产品形态"),
    ("product_openai_custom_gpts", "integrates_with", "product_chatgpt_app", "自定义 GPT 运行于 ChatGPT 消费级应用通道"),
]

added_inst, added_rel = 0, 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    if any(i.get("label") == inst["label"] for i in ont["instances"]):
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_inst += 1

for src, rel, tgt, note in new_relations:
    if (src, rel, tgt) in rel_keys:
        continue
    if src not in existing or tgt not in existing:
        raise SystemExit(f"dangling relation endpoint: {src} / {rel} / {tgt}")
    ont["relations"].append({
        "source_id": src,
        "source_label": existing[src]["label"],
        "relation": rel,
        "relation_label": rel,
        "target_id": tgt,
        "target_label": existing[tgt]["label"],
        "channel_or_note": note,
    })
    rel_keys.add((src, rel, tgt))
    added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"baseline instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont['boundaries'])}")
