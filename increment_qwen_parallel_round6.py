#!/usr/bin/env python3
"""Qwen parallel phase round 6: add verified Qwen2.5 official GitHub repositories.

Candidate sources: backlog qwen_round4_backlog.json; official QwenLM GitHub org,
Qwen technical report / blog (Apache-2.0 note, license per model card).
No TBox class, relation signature, or boundary changes.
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
        "id": "repo_qwen25_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen2.5 Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库源码、示例与模型权重许可证以官方仓库 LICENSE 及各模型卡为准；Qwen2.5-3B 为 Qwen Research、Qwen2.5-72B 为 Qwen 许可，其余多数为 Apache 2.0；仓库制品不等同于 DashScope/Model Studio 商业 API 服务条款。",
        "summary": "QwenLM/Qwen2.5 承载 Qwen2.5 稠密开放权重语言模型系列（0.5B–72B）的官方 GitHub 仓库，含模型发布材料、示例与工具链；云端 Qwen2.5-Turbo / Qwen2.5-Plus 托管模型走 Model Studio，与开放权重分开建模。",
        "sources": [
            "https://github.com/QwenLM/Qwen2.5",
            "https://qwenlm.github.io/blog/qwen2.5/",
            "https://arxiv.org/pdf/2412.15115v2",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen2.5",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen25_coder_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen2.5-Coder Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库源码、示例与模型权重许可证以官方仓库 LICENSE 及各模型卡为准；除少数变体使用 Qwen Research 许可外，多数代码模型变体为 Apache 2.0；调用托管代码模型时适用百炼服务条款。",
        "summary": "QwenLM/Qwen2.5-Coder 是 Qwen2.5-Coder 代码专用开放权重模型系列的官方 GitHub 仓库，覆盖代码生成、代码推理与修复相关发布材料与示例；仓库制品与托管模型服务分开建模。",
        "sources": [
            "https://github.com/QwenLM/Qwen2.5-Coder",
            "https://qwenlm.github.io/blog/qwen2.5/",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen2.5-Coder",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen25_vl_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen2.5-VL Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库源码、示例与多模态模型权重许可证以官方仓库 LICENSE 及各模型卡为准；除 72B 等变体许可另计外，多数变体为 Apache 2.0；仓库制品不等同于 DashScope 商业 API 服务。",
        "summary": "QwenLM/Qwen2.5-VL 是 Qwen2.5-VL 视觉多模态开放权重模型系列的官方 GitHub 仓库，承载图文/视频理解模型发布材料与示例；与本体中 Qwen-VL 开放权重家族条目关联，托管多模态模型走 Model Studio。",
        "sources": [
            "https://github.com/QwenLM/Qwen2.5-VL",
            "https://qwenlm.github.io/blog/qwen2.5/",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen2.5-VL",
            "region": "international",
        },
    },
]

new_relations = [
    # vendor offers repo artifact
    ("vendor_alibaba", "offers", "repo_qwen25_github"),
    ("vendor_alibaba", "offers", "repo_qwen25_coder_github"),
    ("vendor_alibaba", "offers", "repo_qwen25_vl_github"),
    # predecessor open-weight LLM family -> Qwen3 open weights
    ("repo_qwen25_github", "integrates_with", "model_qwen3_open_weights"),
    # code / VL repos integrate with predecessor family repositories
    ("repo_qwen25_coder_github", "integrates_with", "repo_qwen25_github"),
    ("repo_qwen25_vl_github", "integrates_with", "repo_qwen25_github"),
]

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
