#!/usr/bin/env python3
"""Gemini parallel phase round 11: add verified official Gemini API model
families and built-in API tools absent from the ABox.

Sources (official public only):
- https://ai.google.dev/gemini-api/docs/models (models reference, updated 2026-10-28 UTC)
- https://ai.google.dev/gemini-api/docs/gemini-3 (Gemini 3 developer guide)
- https://ai.google.dev/gemini-api/docs/code-execution (Code Execution tool)

No TBox class, relation signature, or boundary changes. Per-version SKU
variants stay inside family summaries; only distinct stable model families and
distinct built-in tools become separate ABox entries. Shut-down and preview
legacy models are not added as new engineering entries.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

MODELS_DOC = "https://ai.google.dev/gemini-api/docs/models"
GEMINI3_DOC = "https://ai.google.dev/gemini-api/docs/gemini-3"
CODE_EXEC_DOC = "https://ai.google.dev/gemini-api/docs/code-execution"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

new_instances = [
    {
        "id": "model_gemini_38_flash",
        "class": "ModelService",
        "label": "Gemini 3.8 Flash model family",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管推理模型服务；经 Gemini API / Interactions API 端点调用，API Key 鉴权，计费与服务条款以 Google 官方文档为准；模型服务不等同于开源权重许可证。",
        "summary": "Gemini 3.8 Flash 稳定档模型：Google 最智能的 Flash 模型，面向长程软件工程、自主代理与复杂企业工作流设计；归属 Gemini 模型服务家族，经 Gemini API / Interactions API 调用。",
        "sources": [MODELS_DOC],
        "attributes": {"tier": "Flash", "status": "stable", "provider": "Google"},
    },
    {
        "id": "model_gemini_36_flash",
        "class": "ModelService",
        "label": "Gemini 3.6 Flash model family",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "托管推理模型服务；经 Gemini API / Interactions API 端点调用，API Key 鉴权，计费与服务条款以 Google 官方文档为准；模型服务不等同于开源权重许可证。",
        "summary": "Gemini 3.6 Flash 上一代稳定 Flash 模型，在速度与多模态能力之间取得平衡，覆盖通用代理与日常任务；归属 Gemini 模型服务家族，经 Gemini API / Interactions API 调用。",
        "sources": [MODELS_DOC],
        "attributes": {"tier": "Flash", "status": "stable", "provider": "Google"},
    },
    {
        "id": "tool_gemini_code_execution",
        "class": "Tool",
        "label": "Gemini API Code Execution built-in tool",
        "license_status": "capability-derived",
        "summary": "Gemini API 服务端 Python 代码执行内置工具：代码环境最长运行 30 秒；出错时模型最多可重新生成代码输出 5 次；图表仅支持 Matplotlib 渲染；预置库清单锁定，不允许自行安装第三方库；CSV/文本输入可经 Files API 上传，输出文件以内嵌图片返回；可与 Google Search grounding 组合使用。",
        "sources": [CODE_EXEC_DOC, GEMINI3_DOC],
        "attributes": {"builtin": "code_execution", "surface": "Interactions API"},
    },
    {
        "id": "tool_gemini_file_search",
        "class": "Tool",
        "label": "Gemini API File Search grounding tool",
        "license_status": "capability-derived",
        "summary": "File Search 内置接地工具，在已上传文件上做语义检索并为回复提供依据；属 Gemini 3 支持的内置工具之一，与 Google Search、Maps grounding、Code Execution、URL Context 并列，可与自定义函数调用组合。",
        "sources": [GEMINI3_DOC],
        "attributes": {"builtin": "file_search", "surface": "Interactions API"},
    },
    {
        "id": "tool_gemini_maps_grounding",
        "class": "Tool",
        "label": "Gemini API Grounding with Google Maps tool",
        "license_status": "capability-derived",
        "summary": "Maps grounding 内置工具，为回复提供地图与位置上下文；Gemini 3 模型支持，与 Google Search、File Search、Code Execution、URL Context 并列作为内置接地工具。",
        "sources": [GEMINI3_DOC],
        "attributes": {"builtin": "maps_grounding", "surface": "Interactions API"},
    },
    {
        "id": "tool_gemini_url_context",
        "class": "Tool",
        "label": "Gemini API URL Context tool",
        "license_status": "capability-derived",
        "summary": "URL Context 内置工具，抓取指定 URL 的页面内容并据此为回复接地；可与 Google Search、Code Execution 及函数调用在 Structured Outputs 下组合使用。",
        "sources": [GEMINI3_DOC],
        "attributes": {"builtin": "url_context", "surface": "Interactions API"},
    },
]

new_relations = []

def add_rel(source, rel, target, note=""):
    key = (source, rel, target)
    if key not in existing_triples:
        new_relations.append({
            "source_id": source,
            "relation": rel,
            "target_id": target,
            "channel_or_note": note,
        })

# ModelService edges mirror existing Flash family entries.
for model_id, note in [
    ("model_gemini_38_flash", "3.8 Flash 归属 Gemini 模型服务家族。"),
    ("model_gemini_36_flash", "3.6 Flash 归属 Gemini 模型服务家族。"),
]:
    add_rel("vendor_google", "offers", model_id, "Google 提供该 Gemini Flash 模型服务。")
    add_rel(model_id, "depends_on", "model_gemini_series", note)
    add_rel(f"class:ModelService", "instance_of", model_id)

# Tool edges: class instance-of, exposed by the Interactions API surface.
for tool_id in [
    "tool_gemini_code_execution",
    "tool_gemini_file_search",
    "tool_gemini_maps_grounding",
    "tool_gemini_url_context",
]:
    add_rel("class:Tool", "instance_of", tool_id)
    add_rel("api_gemini_interactions", "exposes", tool_id, "Interactions API 暴露该内置工具。")

added_instances = [i for i in new_instances if i["id"] not in existing_ids]
for inst in added_instances:
    ont["instances"].append(inst)

for rel in new_relations:
    ont["relations"].append(rel)

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={len(added_instances)} relations={len(new_relations)}")
print("instance ids:", [i["id"] for i in added_instances])
