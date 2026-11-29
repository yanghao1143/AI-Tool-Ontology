#!/usr/bin/env python3
"""Qwen parallel phase round 12: add the Model Studio product anchor and the
Qwen-Agent planning/memory framework capability.

Sources are restricted to Alibaba Cloud Model Studio public help pages and the
official Qwen-Agent documentation/repository. No TBox class, relation
signature, or boundary changes. Open-weight licenses remain separate from
DashScope / Model Studio commercial API service terms.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

new_instances = [
    {
        "id": "product_model_studio",
        "class": "Product",
        "label": "Alibaba Cloud Model Studio (Bailian) Managed Platform",
        "license_status": "proprietary-cloud-product-service",
        "permissions": "Model Studio 商业云平台、API Key、计费、模型权限与服务条款以阿里云官方文档为准；该平台条目不等同于 Qwen 开放权重模型许可证。",
        "summary": "阿里云百炼 Model Studio 托管平台：提供模型选型、Prompt 调试、应用构建与部署、托管代理以及模型训练/评估等能力；控制台交互由现有 surface_model_studio_console 建模，原生 HTTP、OpenAI 兼容、Anthropic 兼容与托管代理接入面分别作为独立 APISurface 建模。",
        "sources": [
            "https://help.aliyun.com/en/model-studio/what-is-model-studio",
            "https://help.aliyun.com/en/model-studio/models",
            "https://help.aliyun.com/en/model-studio/install-sdk",
        ],
        "attributes": {
            "vendor": "Alibaba Cloud",
            "platform": "Model Studio / Bailian",
            "commercial_boundary": "Cloud service terms, billing and API permissions are documented separately from open-weight model licenses.",
        },
    },
    {
        "id": "capability_qwen_agent_planning_memory",
        "class": "Capability",
        "label": "Qwen-Agent Planning and Memory Framework Capability",
        "license_status": "open-source-agent-framework-verify-repository",
        "permissions": "规划与记忆是 Qwen-Agent 框架级能力标注；框架源码许可证以官方仓库 LICENSE 为准，不把开放权重或框架许可证等同于 DashScope / Model Studio 商业 API 服务条款。",
        "summary": "Qwen-Agent 基于 Qwen 的指令跟随、工具使用、规划与记忆能力开发 LLM 应用；本节点只记录框架级规划/记忆能力，与 Function Calling 工具调用能力节点并列，不推断持久记忆存储实现或未公开会话机制。",
        "sources": [
            "https://qwen.readthedocs.io/en/latest/framework/qwen_agent.html",
            "https://github.com/QwenLM/Qwen-Agent",
        ],
        "attributes": {
            "framework": "Qwen-Agent",
            "capability_focus": ["planning", "memory", "instruction-following", "tool-use"],
            "evidence_boundary": "Official documentation states planning and memory capabilities; no persistent memory implementation is asserted here.",
        },
    },
]

new_relations = [
    ("vendor_alibaba", "offers", "product_model_studio"),
    ("product_model_studio", "exposes_surface", "api_dashscope_native_http"),
    ("product_model_studio", "exposes_surface", "surface_qwen_openai_compat_endpoint"),
    ("product_model_studio", "exposes_surface", "api_model_studio_anthropic_compat"),
    ("product_model_studio", "exposes_surface", "api_model_studio_managed_agents"),
    ("product_model_studio", "integrates_with", "client_sdk_dashscope_python"),
    ("product_model_studio", "integrates_with", "client_sdk_dashscope_java"),
    ("product_model_studio", "integrates_with", "sdk_openai_python"),
    ("product_model_studio", "integrates_with", "sdk_openai_typescript"),
    ("product_model_studio", "integrates_with", "sdk_openai_java"),
    ("product_model_studio", "integrates_with", "sdk_openai_go"),
    ("agent_sdk_qwen_agent", "integrates_with", "capability_qwen_agent_planning_memory"),
]

added_inst = 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing.add(inst["id"])
    added_inst += 1

inst_by_id = {i["id"]: i for i in ont["instances"]}
tbox = json.loads((ROOT / "tbox_definition.json").read_text(encoding="utf-8"))
rel_labels = {r["id"]: r["label"] for r in tbox["relation_types"]}

added_rel = 0
for src, rel, tgt in new_relations:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if src not in inst_by_id or tgt not in inst_by_id:
        raise SystemExit(f"missing endpoint: {src} / {rel} / {tgt}")
    ont["relations"].append(
        {
            "source_id": src,
            "source_label": inst_by_id[src]["label"],
            "relation": rel,
            "relation_label": rel_labels.get(rel, rel),
            "target_id": tgt,
            "target_label": inst_by_id[tgt]["label"],
            "channel_or_note": "",
        }
    )
    existing_triples.add(triple)
    added_rel += 1

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
