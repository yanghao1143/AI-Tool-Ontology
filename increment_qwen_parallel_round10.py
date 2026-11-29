#!/usr/bin/env python3
"""Qwen parallel phase round 10: add DashScope native HTTP API surface and
Anthropic Messages-compatible Model Studio endpoint.

Sources: Alibaba Cloud Model Studio official help docs (DashScope API reference,
first API call, Model Studio overview, OpenAI-compatible Chat Completions).
No TBox class, relation signature, or boundary changes. Open-source weight
licenses and commercial API service terms are kept separate.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

new_instances = [
    {
        "id": "api_dashscope_native_http",
        "class": "APISurface",
        "label": "DashScope Native HTTP Generation Endpoints (text-generation / multimodal-generation)",
        "license_status": "platform-api-documentation-service-terms-separate",
        "permissions": "DashScope 原生 HTTP 接入面；API Key、计费、模型权限与服务条款以阿里云百炼官方文档为准，不等同于 Qwen 开放权重许可证。",
        "summary": "Model Studio / DashScope 原生 HTTP 接口：纯文本模型走 /api/v1/services/aigc/text-generation/generation，Qwen-VL、Qwen-Audio 等多模态模型走 /api/v1/services/aigc/multimodal-generation/generation；按地域与业务空间（WorkspaceId）组装端点，与 OpenAI 兼容 Chat Completions 接入面分开建模。",
        "sources": [
            "https://help.aliyun.com/en/model-studio/qwen-api-via-dashscope",
            "https://help.aliyun.com/zh/model-studio/qwen-api-via-dashscope",
            "https://help.aliyun.com/zh/model-studio/first-api-call-to-qwen",
        ],
        "attributes": {
            "endpoint_family": "DashScope native HTTP",
            "text_generation_path": "/api/v1/services/aigc/text-generation/generation",
            "multimodal_generation_path": "/api/v1/services/aigc/multimodal-generation/generation",
            "transport": "HTTPS REST",
            "auth": "DASHSCOPE_API_KEY Bearer token (credential value not stored)",
        },
    },
    {
        "id": "api_model_studio_anthropic_compat",
        "class": "APISurface",
        "label": "Model Studio Anthropic Messages-Compatible Endpoint (/apps/anthropic)",
        "license_status": "public-protocol-compatibility-interface",
        "permissions": "Anthropic Messages 兼容接入面仅表示可经 Anthropic SDK 调用；兼容映射不等于同许可证、同服务条款或官方认证，模型与计费边界仍以阿里云百炼文档为准。",
        "summary": "百炼 Model Studio 提供的 Anthropic Messages 兼容端点（/apps/anthropic），可使用 Anthropic 官方 SDK（TypeScript、Python、Java、Go、.NET、Ruby 等）调用托管 Qwen 模型；与 OpenAI 兼容端点、DashScope 原生 HTTP 端点并列，协议兼容关系单独记录。",
        "sources": [
            "https://help.aliyun.com/zh/model-studio/what-is-model-studio",
            "https://help.aliyun.com/en/model-studio/what-is-model-studio",
        ],
        "attributes": {
            "endpoint_path": "/apps/anthropic",
            "compatible_format": "Anthropic Messages",
            "client_sdks": ["Anthropic TypeScript SDK", "Anthropic Python SDK", "Anthropic Java SDK", "Anthropic Go SDK", "Anthropic .NET SDK"],
            "ecosystem_note": "兼容接口不改变 Qwen 模型服务的许可证、计费与服务条款边界。",
        },
    },
]

new_relations = [
    ("vendor_alibaba", "offers", "api_dashscope_native_http"),
    ("model_qwen_series", "exposes_surface", "api_dashscope_native_http"),
    ("api_dashscope_native_http", "integrates_with", "model_qwen_vl_family"),
    ("api_dashscope_native_http", "integrates_with", "model_qwen_audio_family"),
    ("vendor_alibaba", "offers", "api_model_studio_anthropic_compat"),
    ("model_qwen_series", "exposes_surface", "api_model_studio_anthropic_compat"),
    ("api_model_studio_anthropic_compat", "connects_via", "proto_anthropic_messages"),
]

added_inst = 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing.add(inst["id"])
    added_inst += 1

inst_by_id = {i["id"]: i for i in ont["instances"]}
rel_labels = {r["id"]: r["label"] for r in ont.get("relation_types", [])}
if not rel_labels:
    tbox = json.loads((ROOT / "tbox_definition.json").read_text(encoding="utf-8"))
    rel_labels = {r["id"]: r["label"] for r in tbox["relation_types"]}

added_rel = 0
for src, rel, tgt in new_relations:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    ont["relations"].append({
        "source_id": src,
        "source_label": inst_by_id[src]["label"],
        "relation": rel,
        "relation_label": rel_labels.get(rel, rel),
        "target_id": tgt,
        "target_label": inst_by_id[tgt]["label"],
        "channel_or_note": "",
    })
    existing_triples.add(triple)
    added_rel += 1

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
