#!/usr/bin/env python3
"""Round 10 OpenAI parallel increment: remaining official REST API surfaces
(Images, Audio, Moderations, Batch, Models) and Structured Outputs capability.

Official public sources only: platform.openai.com docs and the official
openai/openai-openapi GitHub repository. TBox classes, relation signatures and
boundaries are untouched. Evidence-insufficient concepts stay in candidates/.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_IMAGES = "https://platform.openai.com/docs/api-reference/images"
SRC_AUDIO = "https://platform.openai.com/docs/api-reference/audio"
SRC_MODERATIONS = "https://platform.openai.com/docs/api-reference/moderations"
SRC_BATCH = "https://platform.openai.com/docs/api-reference/batch"
SRC_MODELS = "https://platform.openai.com/docs/api-reference/models"
SRC_STRUCTURED = "https://platform.openai.com/docs/guides/structured-outputs"
SRC_OPENAPI = "https://github.com/openai/openai-openapi"
SRC_PLATFORM = "https://platform.openai.com/docs/introduction"

new_instances = [
    {
        "id": "api_openai_images",
        "class": "APISurface",
        "label": "OpenAI Images API（图像生成 / 编辑 / 变体接入面）",
        "license_status": "proprietary-cloud-api-surface",
        "summary": "Images API 通过 REST 端点暴露图像生成、图像编辑与变体操作：按提示词生成新图像，或基于输入图像与提示词产出编辑结果。图像由平台托管的图像生成模型服务完成；API 服务条款与开源模型权重授权分开标注，本接入面不开放模型权重下载。",
        "sources": [SRC_IMAGES, SRC_OPENAPI, SRC_PLATFORM],
        "attributes": {"endpoints": ["/v1/images/generations", "/v1/images/edits", "/v1/images/variations"]},
    },
    {
        "id": "api_openai_audio",
        "class": "APISurface",
        "label": "OpenAI Audio API（语音转写 / 翻译 / 文本转语音接入面）",
        "license_status": "proprietary-cloud-api-surface",
        "summary": "Audio API 聚合语音音频接入面：音频转写（transcriptions）输出文本，语音翻译（translations）将音频转为目标语言文本，文本转语音（speech）由 TTS 模型合成语音。音频模型服务与实时语音 Realtime API 分开标注；本接入面承载批处理式音频端点，不等于实时流式 WebSocket 通道。",
        "sources": [SRC_AUDIO, SRC_OPENAPI, SRC_PLATFORM],
        "attributes": {"endpoints": ["/v1/audio/transcriptions", "/v1/audio/translations", "/v1/audio/speech"]},
    },
    {
        "id": "api_openai_moderations",
        "class": "APISurface",
        "label": "OpenAI Moderations API（内容安全分类接入面）",
        "license_status": "proprietary-cloud-api-surface",
        "summary": "Moderations API 接收输入文本（及对应输入结构），返回模型对潜在违规内容的分类与类别标记，供应用在调用生成模型前做内容筛查。分类结果是平台内容策略下的信号，不替代应用自身的访问控制、人工复核或业务合规审查。",
        "sources": [SRC_MODERATIONS, SRC_OPENAPI, SRC_PLATFORM],
        "attributes": {"endpoint": "/v1/moderations"},
    },
    {
        "id": "api_openai_batch",
        "class": "APISurface",
        "label": "OpenAI Batch API（异步批量请求处理接入面）",
        "license_status": "proprietary-cloud-api-surface",
        "summary": "Batch API 将大批量请求打包为异步任务提交：请求在后台排队完成，输出经结果文件回收，计费与运行节奏区别于同步流式调用。批量任务复用 Chat Completions 与 Responses 请求格式；不承担实时语音、长连接流式或交互代理会话职责。",
        "sources": [SRC_BATCH, SRC_OPENAPI, SRC_PLATFORM],
        "attributes": {"endpoint": "/v1/batches"},
    },
    {
        "id": "api_openai_models",
        "class": "APISurface",
        "label": "OpenAI Models API（模型列表与元数据检索接入面）",
        "license_status": "proprietary-cloud-api-surface",
        "summary": "Models API 列出当前可用模型，并按模型标识检索实例元数据（如归属方、可用权限）。该接入面只暴露目录与权限元数据，不提供模型权重、训练细节或离线下载；模型可用性以平台账户与组织权限为准。",
        "sources": [SRC_MODELS, SRC_OPENAPI, SRC_PLATFORM],
        "attributes": {"endpoints": ["/v1/models", "/v1/models/{model}"]},
    },
    {
        "id": "cap_openai_structured_outputs",
        "class": "Capability",
        "label": "OpenAI Structured Outputs（严格 JSON Schema 约束输出能力）",
        "license_status": "official-hosted-api-tool",
        "summary": "Structured Outputs 通过 response_format 的 json_schema（strict 模式）约束解码过程，使模型返回的 JSON 符合所提供的 JSON Schema；Chat Completions 与 Responses API 均可使用。该能力保证输出语法与 Schema 结构一致，不保证内容事实正确，也不免除安全拒绝或业务校验。",
        "sources": [SRC_STRUCTURED, SRC_OPENAPI, SRC_PLATFORM],
        "attributes": {"mode": "json_schema strict", "applies_to": ["Chat Completions API", "Responses API"]},
    },
]

new_relations = [
    ("vendor_openai", "offers", "api_openai_images", "OpenAI 提供 Images API 接入面"),
    ("vendor_openai", "offers", "api_openai_audio", "OpenAI 提供 Audio API 接入面"),
    ("vendor_openai", "offers", "api_openai_moderations", "OpenAI 提供 Moderations API 接入面"),
    ("vendor_openai", "offers", "api_openai_batch", "OpenAI 提供 Batch API 接入面"),
    ("vendor_openai", "offers", "api_openai_models", "OpenAI 提供 Models API 接入面"),
    ("api_openai_images", "integrates_with", "model_openai_image_generation", "Images API 由托管图像生成模型服务完成出图"),
    ("api_openai_audio", "integrates_with", "model_openai_audio_transcription", "Audio API 转写端点调用语音识别模型服务"),
    ("api_openai_audio", "integrates_with", "model_openai_audio_tts", "Audio API 语音合成端点调用文本转语音模型服务"),
    ("api_openai_batch", "integrates_with", "proto_openai_chat_completions", "批量任务复用 Chat Completions 请求格式"),
    ("api_openai_batch", "integrates_with", "proto_openai_responses", "批量任务复用 Responses API 请求格式"),
    ("proto_openai_chat_completions", "integrates_with", "cap_openai_structured_outputs", "Chat Completions 支持 Strict JSON Schema 结构化输出"),
    ("proto_openai_responses", "integrates_with", "cap_openai_structured_outputs", "Responses API 支持 Strict JSON Schema 结构化输出"),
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
