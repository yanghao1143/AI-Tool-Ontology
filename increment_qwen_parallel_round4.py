#!/usr/bin/env python3
"""Qwen parallel round 4: add Qwen Code repository, Qwen3-Coder open-weight
model series, and its official repository artifact.

Controlled rules: TBox classes/relations only; dedupe by id/label/triple;
sources are official Alibaba/Qwen documentation and official GitHub repositories.
Evidence-insufficient older generations stay under candidates/ rather than ABox.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTO.read_text(encoding="utf-8"))

existing = {i["id"]: i for i in ont["instances"]}
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

SRC_QWENCODE_DOC = "https://qwenlm.github.io/qwen-code-docs/en/blog/quickstart/thinks-like-a-programmer/"
SRC_QWENCODE_GH = "https://github.com/QwenLM/qwen-code"
SRC_QWEN3CODER_GH = "https://github.com/QwenLM/Qwen3-Coder"
SRC_QWEN3CODER_BLOG = "https://qwen.ai/blog?id=qwen3-coder-next"
SRC_QWEN3_BLOG = "https://qwenlm.github.io/blog/qwen3/"
SRC_MODELS = "https://help.aliyun.com/zh/model-studio/models"

new_instances = [
    {
        "id": "repo_qwen_code_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/qwen-code Official GitHub Repository",
        "license_status": "open-source-cli-agent-project-repository-verify-license",
        "permissions": "仓库源码许可证、依赖、README 声明与 Qwen Code OAuth/API Key 接入方式以官方 GitHub 仓库和文档为准；底层模型的 DashScope/Model Studio 商业服务条款另计。",
        "summary": "QwenLM/qwen-code 是 Qwen Code 开源终端编程代理的官方 GitHub 仓库；CLI 由 Qwen3-Coder 系列模型驱动，覆盖终端、IDE、无头 CI 与 SDK 形态。仓库制品与托管模型服务分开建模。",
        "sources": [SRC_QWENCODE_DOC, SRC_QWENCODE_GH],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "qwen-code",
            "region": "international",
        },
    },
    {
        "id": "model_qwen3_coder_open_weights",
        "class": "ModelService",
        "label": "Qwen3-Coder Open-Weight Code Model Series (QwenLM)",
        "license_status": "open-weight-code-model-series-verify-license-per-model-card",
        "permissions": "各模型权重、量化变体、推理框架与许可证以官方模型卡、Hugging Face/ModelScope 页面和仓库 LICENSE 为准；开源权重许可不等同 DashScope/Model Studio 商业 API 服务条款。",
        "summary": "Qwen3-Coder 是 QwenLM 面向编程代理与本地开发发布的代码专用开源权重模型系列；Qwen Code CLI 针对该系列优化解析器与工具支持。模型权重发布、本地推理与云端托管调用边界分开记录，不收录未公开训练细节或内部算法。",
        "sources": [SRC_QWEN3CODER_BLOG, SRC_QWEN3CODER_GH, SRC_QWEN3_BLOG, SRC_MODELS],
        "attributes": {
            "region": "international",
            "family": "Qwen3-Coder",
            "distribution": ["open-weight model cards", "official GitHub repository"],
            "boundary": "开源权重模型与 DashScope/Model Studio 商业托管服务分开；许可证按各模型卡核实。",
        },
    },
    {
        "id": "repo_qwen3_coder_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3-Coder Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库源码、模型权重发布、示例与工具链许可证以官方仓库和各模型卡为准；调用云端托管模型时适用百炼服务条款。",
        "summary": "QwenLM/Qwen3-Coder 承载 Qwen3-Coder 代码模型系列的官方开源仓库，包含模型发布材料、示例与相关工具链；仓库制品不等同于 DashScope 商业 API 服务。",
        "sources": [SRC_QWEN3CODER_GH, SRC_QWEN3CODER_BLOG],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3-Coder",
            "region": "international",
        },
    },
]

new_relations = [
    ("product_qwen_code_cli", "documented_by", "repo_qwen_code_github", "Qwen Code CLI 由官方 QwenLM/qwen-code 仓库承载。"),
    ("model_qwen3_coder_open_weights", "depends_on", "model_qwen3_open_weights", "Qwen3-Coder 代码模型系列归属于 Qwen3 开源权重家族。"),
    ("vendor_alibaba", "offers", "model_qwen3_coder_open_weights", "Alibaba/Qwen Team 发布 Qwen3-Coder 开源权重代码模型系列。"),
    ("repo_qwen3_coder_github", "integrates_with", "model_qwen3_coder_open_weights", "Qwen3-Coder 官方仓库对应开源权重代码模型系列。"),
    ("repo_qwen_code_github", "documented_by", "product_qwen_code_cli", "qwen-code 仓库条目反向对应 Qwen Code CLI 产品形态。"),
]

added_i, added_r = 0, 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing[inst["id"]] = inst
    added_i += 1

labels = {i["id"]: i["label"] for i in ont["instances"]}
rel_meta = {r["id"]: r["label"] for r in ont["ontology"]["relation_types"]}
for src, rel, tgt, note in new_relations:
    key = (src, rel, tgt)
    if key in rel_keys:
        continue
    if src not in labels or tgt not in labels:
        raise SystemExit(f"dangling relation endpoint: {key}")
    ont["relations"].append({
        "source_id": src,
        "source_label": labels[src],
        "relation": rel,
        "relation_label": rel_meta.get(rel, rel.replace("_", " ")),
        "target_id": tgt,
        "target_label": labels[tgt],
        "channel_or_note": note,
    })
    rel_keys.add(key)
    added_r += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_i} relations={added_r}")
print(f"total instances={len(ont['instances'])} relations={len(ont['relations'])}")
