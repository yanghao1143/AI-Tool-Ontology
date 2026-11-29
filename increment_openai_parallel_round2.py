#!/usr/bin/env python3
"""OpenAI parallel round 2: add uncovered o-series, gpt-oss, Codex repo/report entries.

Controlled rules: TBox classes/relations only; dedupe by id/label/triple; sources official.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_O3 = "https://help.openai.com/zh-hans-cn/articles/9624314-model-release-notes"
SRC_O3_INTRO = "https://openai.com/index/introducing-o3-and-o4-mini/"
SRC_OSS = "https://openai.com/index/introducing-gpt-oss/"
SRC_OSS_HELP = "https://help.openai.com/en/articles/10208805-openai-open-weight-models-gpt-oss"
SRC_CODEX_GH = "https://github.com/openai/codex"
SRC_CODEX_HELP = "https://help.openai.com/en/articles/11132017-openai-codex-cli-getting-started"

new_instances = [
    {
        "id": "model_openai_o3_series",
        "class": "ModelService",
        "label": "OpenAI o3 Reasoning Model Series",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "o 系列推理模型的工具调用、思考时长、配额与 API/ChatGPT 可用性以 OpenAI 官方文档为准；模型退役仅影响 ChatGPT，API 另计。",
        "summary": "o3 系列是 OpenAI o 系列长思考推理模型，面向编码、数学、科学与视觉感知的复杂任务；o3-pro 在 o3 基础上延长思考以提升可靠性，可使用网页搜索、文件分析、视觉推理、Python 与记忆等工具。",
        "sources": [SRC_O3, SRC_O3_INTRO],
        "attributes": {"region": "international", "family": "o3", "exposed_capabilities": ["long chain-of-thought", "tool use", "visual reasoning", "web search", "Python code execution"]},
    },
    {
        "id": "model_openai_o4_mini",
        "class": "ModelService",
        "label": "OpenAI o4-mini Reasoning Model",
        "license_status": "proprietary-cloud-model-service",
        "permissions": "快速低成本推理档位的速率上限、工具调用与可用性以 OpenAI 官方文档为准。",
        "summary": "o4-mini 是 o 系列中面向高吞吐、低成本的小型推理模型，在数学、编码与视觉任务上优化效率，支持更高使用额度与工具调用。",
        "sources": [SRC_O3, SRC_O3_INTRO],
        "attributes": {"region": "international", "family": "o4-mini", "exposed_capabilities": ["efficient reasoning", "high throughput", "tool use"]},
    },
    {
        "id": "model_openai_gpt_oss",
        "class": "ModelService",
        "label": "OpenAI gpt-oss Open-Weight Reasoning Models",
        "license_status": "apache-2.0-open-weight-model-with-usage-policy",
        "permissions": "权重以 Apache 2.0 与 gpt-oss 使用政策开放；模型不经 OpenAI API 提供、不可用于 ChatGPT，部署所需算力与托管费用由使用者承担。",
        "summary": "gpt-oss-120b 与 gpt-oss-20b 是开放权重 MoE 推理模型，兼容 Responses API，支持指令跟随、函数调用、网页搜索/Python 工具、可调节推理强度、完整 CoT 与结构化输出；可在 vLLM、Ollama、llama.cpp 等开放推理栈或自管 GPU 环境运行。",
        "sources": [SRC_OSS, SRC_OSS_HELP],
        "attributes": {"region": "international", "family": "gpt-oss", "open_weights": True, "exposed_capabilities": ["open-weight MoE", "Responses API compatibility", "tool use", "adjustable reasoning effort", "full CoT", "structured outputs"]},
    },
    {
        "id": "repo_openai_codex",
        "class": "RepositoryArtifact",
        "label": "openai/codex 官方代码仓库",
        "license_status": "apache-2.0-open-source-cli-repository-verify-license",
        "permissions": "仓库源码许可证、依赖与 README 声明以 GitHub 官方仓库为准；所调用的托管模型服务条款另计。",
        "summary": "openai/codex 是 Codex CLI 及其 IDE 扩展、桌面形态的官方开源仓库；CLI 在本地终端读取仓库、规划改动、编辑文件并在沙箱内运行命令，提供会话恢复、图像输入、子代理、网页搜索、云端交接、MCP、代码评审、技能/插件与非交互 exec 模式。",
        "sources": [SRC_CODEX_GH, SRC_CODEX_HELP],
        "attributes": {"region": "international", "components": ["Codex CLI", "IDE extension", "desktop app"], "distribution": ["npm @openai/codex", "GitHub source build"]},
    },
    {
        "id": "boundary_codex_local_execution_data_policy",
        "class": "SecurityBoundary",
        "label": "Codex CLI 本地执行与外发数据边界",
        "license_status": "official-documentation-policy-boundary",
        "permissions": "外发内容范围、审批模式与沙箱网络隔离以 Codex CLI 官方文档为准。",
        "summary": "Codex CLI 的文件读取、写入与命令执行在本地环境完成；仅提示词、高层上下文与可选 diff 摘要发送给模型。Full Auto 在目录范围内、禁用网络的沙箱中自主执行；Suggest 与 Auto Edit 模式下改动或命令仍需相应审批。",
        "sources": [SRC_CODEX_HELP],
        "attributes": {"approval_modes": ["Suggest", "Auto Edit", "Full Auto"], "sandbox": "directory-scoped, network-disabled"},
    },
]

new_relations = [
    ("vendor_openai", "offers", "model_openai_o3_series", "OpenAI 提供 o3 系列托管推理模型服务。"),
    ("vendor_openai", "offers", "model_openai_o4_mini", "OpenAI 提供 o4-mini 托管推理模型服务。"),
    ("vendor_openai", "offers", "model_openai_gpt_oss", "OpenAI 发布 gpt-oss 开放权重推理模型；不经官方 API 托管。"),
    ("model_openai_o3_series", "exposes_surface", "proto_openai_responses", "o3 系列经 Responses 接口调用模型与工具。"),
    ("model_openai_o4_mini", "exposes_surface", "proto_openai_responses", "o4-mini 经 Responses 接口调用模型与工具。"),
    ("model_openai_gpt_oss", "exposes_surface", "proto_openai_responses", "gpt-oss 兼容 Responses API 格式。"),
    ("product_openai_codex", "documented_by", "repo_openai_codex", "Codex CLI 及配套形态由官方 openai/codex 仓库承载。"),
    ("product_openai_codex", "constrained_by", "boundary_codex_local_execution_data_policy", "Codex 本地执行、外发内容与沙箱审批受该安全边界约束。"),
]

added_inst, added_rel = 0, 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_inst += 1

labels = {i["id"]: i["label"] for i in ont["instances"]}
rel_label_map = {r["id"]: r["label"] for r in ont["ontology"]["relation_types"]}
for src, rel, tgt, note in new_relations:
    key = (src, rel, tgt)
    if key in rel_keys:
        continue
    if src not in labels or tgt not in labels:
        raise SystemExit(f"dangling relation endpoint: {src} -> {rel} -> {tgt}")
    ont["relations"].append({
        "source_id": src,
        "source_label": labels[src],
        "relation": rel,
        "relation_label": rel_label_map.get(rel, rel.replace("_", " ")),
        "target_id": tgt,
        "target_label": labels[tgt],
        "channel_or_note": note,
    })
    rel_keys.add(key)
    added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel}")
print(f"total_instances={len(ont['instances'])} total_relations={len(ont['relations'])}")
