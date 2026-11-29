#!/usr/bin/env python3
"""Round 9 OpenAI parallel increment: Files API, Fine-tuning API, Vector Stores
knowledge surface, ChatGPT Pro subscription boundary. Official public sources
only; TBox classes, relation signatures and boundaries untouched."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_FILES_REF = "https://platform.openai.com/docs/api-reference/files"
SRC_FT_REF = "https://platform.openai.com/docs/api-reference/fine-tuning/create"
SRC_AGENTS_GUIDE = "https://platform.openai.com/docs/guides/agents"
SRC_VS_FILES = "https://platform.openai.com/docs/api-reference/vector-stores-files"
SRC_PRO_HELP = "https://help.openai.com/en/articles/2001374-chatgpt-pro"
SRC_PLATFORM = "https://platform.openai.com/docs/introduction"

new_instances = [
    {
        "id": "api_openai_files",
        "class": "APISurface",
        "label": "OpenAI Files API（文件上传 / 列表 / 检索 / 删除接入面）",
        "license_status": "proprietary-cloud-api-surface",
        "summary": "Files API 提供跨端点复用的托管文件存储：POST /v1/files 上传（单文件上限 512 MB，单项目存储上限 2.5 TB，无组织级总存储上限），GET /v1/files 按 purpose 分页列出，GET /v1/files/{file_id} 检索元数据，DELETE 删除并从所有向量库移除。文件 purpose 区分 Assistants、Fine-tune 等用途；文件存储与 ChatGPT 消费级工作区附件、向量库内容分开标注。",
        "sources": [SRC_FILES_REF, SRC_PLATFORM],
        "attributes": {
            "endpoints": ["/v1/files", "/v1/files/{file_id}"],
            "max_file_mb": 512,
            "project_storage_tb": 2.5,
        },
    },
    {
        "id": "api_openai_fine_tuning",
        "class": "APISurface",
        "label": "OpenAI Fine-tuning API（微调任务创建 / 列表 / 检索 / 取消接入面）",
        "license_status": "proprietary-cloud-api-surface",
        "summary": "Fine-tuning API 经 POST /v1/fine_tuning/jobs 创建微调任务，关联训练文件、基础模型与超参数，并提供任务列表、检索与取消等管理操作；微调产出的模型属托管模型服务，训练数据与微调结果的使用条款以平台官方服务条款为准，与开源权重模型分开标注。",
        "sources": [SRC_FT_REF, SRC_PLATFORM],
        "attributes": {"endpoint": "/v1/fine_tuning/jobs"},
    },
    {
        "id": "cap_openai_vector_stores",
        "class": "Capability",
        "label": "OpenAI Vector Stores（托管向量知识库与文件分块检索能力）",
        "license_status": "official-hosted-api-tool",
        "summary": "Vector Stores 是平台托管的向量知识库：上传文件经分块与向量化后存入向量库，File Search 工具在运行时检索相关片段返回上下文；向量库文件管理经 vector-stores-files 等 API 操作。向量库依赖 Embedding 模型服务完成向量化，属平台托管知识层，不等于自建向量数据库。",
        "sources": [SRC_VS_FILES, SRC_AGENTS_GUIDE],
        "attributes": {"depends_on_model_service": "model_openai_embedding"},
    },
    {
        "id": "product_chatgpt_pro",
        "class": "Product",
        "label": "ChatGPT Pro（付费订阅计划，独立于 API 计费）",
        "license_status": "proprietary-subscription-product",
        "summary": "ChatGPT Pro 是面向个人的高级付费订阅计划，在 Plus 权益之上提供优先响应、高级语音、图像生成、深度研究、ChatGPT 代理与早期功能访问等；订阅额度受滥用护栏约束。API 使用单独计费、与 ChatGPT 订阅成员身份分开管理；Pro 计划权益与平台 API 服务条款分别标注。",
        "sources": [SRC_PRO_HELP, SRC_PLATFORM],
        "attributes": {"billing_boundary": "API usage billed separately from ChatGPT subscription"},
    },
]

new_relations = [
    ("vendor_openai", "offers", "api_openai_files", "OpenAI 提供 Files API 接入面"),
    ("vendor_openai", "offers", "api_openai_fine_tuning", "OpenAI 提供 Fine-tuning API 接入面"),
    ("vendor_openai", "offers", "product_chatgpt_pro", "OpenAI 在 ChatGPT 内提供 Pro 订阅计划"),
    ("api_openai_files", "integrates_with", "api_openai_assistants", "Files 存储为 Assistants API 文件用途提供托管文件"),
    ("api_openai_files", "integrates_with", "api_openai_fine_tuning", "训练文件经 Files API 上传后供微调任务引用"),
    ("tool_openai_file_search", "integrates_with", "cap_openai_vector_stores", "File Search 工具在托管向量知识库上检索文档片段"),
    ("cap_openai_vector_stores", "depends_on", "model_openai_embedding", "向量库向量化依赖 Embedding 模型服务"),
    ("product_chatgpt_pro", "integrates_with", "product_chatgpt_app", "Pro 订阅权益运行于 ChatGPT 消费级应用通道"),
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
