#!/usr/bin/env python3
"""Round 270 OpenAI increment: add closed Sora video model and API surface.

Evidence is limited to OpenAI platform/help documentation and the official
OpenAPI repository. Entries are explicitly marked discontinued historical
records; they do not represent an active callable service.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = ontology["instances"]
relations = ontology["relations"]

instance_ids = {item["id"] for item in instances}
relation_keys = {
    (item["source_id"], item["relation"], item["target_id"]) for item in relations
}

new_instances = [
    {
        "id": "model_openai_sora_video",
        "class": "ModelService",
        "label": "OpenAI Sora 2 Video Generation Model Service（sora-2 / sora-2-pro，已停用）",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "模型权重不开放；托管 Sora API 已于 2026-09-24 停用，历史可用性、配额与内容政策以官方文档为准。",
        "summary": "Sora 2 视频生成模型族覆盖提示词生视频、参考图引导、视频续接与定向编辑；公开模型变体为 sora-2 与 sora-2-pro。官方帮助中心记录 Sora Web/App 体验于 2026-04-26 停用，Sora API 于 2026-09-24 停用；该条目作为已停用历史生态记录，不代表当前可调用服务。",
        "sources": [
            "https://platform.openai.com/docs/guides/video-generation",
            "https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation",
        ],
        "attributes": {
            "family": "Sora 2",
            "variants": ["sora-2", "sora-2-pro"],
            "exposed_capabilities": [
                "text-to-video",
                "image-to-video",
                "video extension",
                "targeted video edit",
            ],
            "discontinued_product_date": "2026-04-26",
            "discontinued_api_date": "2026-09-24",
        },
    },
    {
        "id": "api_openai_videos",
        "class": "APISurface",
        "label": "OpenAI Videos API（Sora 视频生成 / 编辑异步任务接入面，已停用）",
        "license_status": "proprietary-cloud-api-surface",
        "permissions": "异步视频任务、任务状态、内容导出与停用边界以官方帮助中心和平台文档为准；该接口当前不可作为活跃服务建模。",
        "summary": "Videos API 通过异步任务创建、查询与下载 Sora 视频：POST /v1/videos 启动渲染，GET /v1/videos/{video_id} 查询状态，GET /v1/videos/{video_id}/content 获取 MP4，/v1/videos/edits 承载定向编辑；任务可轮询或通过 webhook 通知。官方记录该 API 已于 2026-09-24 停用，条目仅作历史接口面记录。",
        "sources": [
            "https://platform.openai.com/docs/guides/video-generation",
            "https://platform.openai.com/docs/api-reference/videos",
            "https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation",
            "https://github.com/openai/openai-openapi",
        ],
        "attributes": {
            "endpoints": [
                "POST /v1/videos",
                "GET /v1/videos/{video_id}",
                "GET /v1/videos/{video_id}/content",
                "POST /v1/videos/edits",
            ],
            "discontinued_product_date": "2026-04-26",
            "discontinued_api_date": "2026-09-24",
        },
    },
]

new_relations = [
    {
        "source_id": "class:ModelService",
        "source_label": "class:ModelService",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "model_openai_sora_video",
        "target_label": new_instances[0]["label"],
        "channel_or_note": "",
    },
    {
        "source_id": "vendor_openai",
        "source_label": "OpenAI",
        "relation": "offers",
        "relation_label": "提供",
        "target_id": "model_openai_sora_video",
        "target_label": new_instances[0]["label"],
        "channel_or_note": "OpenAI 历史上提供 Sora 2 托管视频生成模型族；服务已按官方日期停用。",
    },
    {
        "source_id": "class:APISurface",
        "source_label": "class:APISurface",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "api_openai_videos",
        "target_label": new_instances[1]["label"],
        "channel_or_note": "",
    },
    {
        "source_id": "vendor_openai",
        "source_label": "OpenAI",
        "relation": "offers",
        "relation_label": "提供",
        "target_id": "api_openai_videos",
        "target_label": new_instances[1]["label"],
        "channel_or_note": "OpenAI 历史上提供 Videos API 接入面；接口已于 2026-09-24 停用。",
    },
    {
        "source_id": "api_openai_videos",
        "source_label": new_instances[1]["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "model_openai_sora_video",
        "target_label": new_instances[0]["label"],
        "channel_or_note": "Videos API 由 Sora 2 托管视频模型族完成渲染；接口面与模型权重授权分开标注。",
    },
]

for item in new_instances:
    if item["id"] in instance_ids:
        raise SystemExit(f"duplicate instance id: {item['id']}")
    instances.append(item)

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in relation_keys:
        raise SystemExit(f"duplicate relation: {key}")
    relations.append(rel)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added_instances={len(new_instances)} added_relations={len(new_relations)}")
