#!/usr/bin/env python3
"""Qwen parallel phase round 11: add official QwenLM GitHub model repositories
for Qwen3-VL, Qwen3-Omni, Qwen3-Embedding, Qwen3-ASR and Qwen2.5-Omni,
attached to existing family anchors.

Sources: QwenLM GitHub organization repositories (public metadata: description,
license SPDX). No TBox class, relation signature, or boundary changes. Open
weight licenses per model card are kept separate from DashScope commercial API
service terms.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

REPO_BASE = "https://github.com/QwenLM/"

new_instances = [
    {
        "id": "repo_qwen3_vl_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3-VL Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库源码、示例与视觉多模态模型权重许可证以官方仓库 LICENSE 及各模型卡为准（仓库元数据标注 Apache-2.0）；仓库制品不等同于 DashScope / Model Studio 商业 API 服务条款。",
        "summary": "QwenLM/Qwen3-VL 是 Qwen3-VL 视觉多模态大模型系列的官方 GitHub 仓库，承载图文/视频理解模型发布材料、评测与示例；与本体中 Qwen-VL 开放权重家族条目关联，托管多模态调用走 Model Studio。",
        "sources": [REPO_BASE + "Qwen3-VL"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3-VL",
            "license_spdx_metadata": "Apache-2.0",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen3_omni_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3-Omni Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库源码、示例与全模态模型权重许可证以官方仓库 LICENSE 及各模型卡为准（仓库元数据标注 Apache-2.0）；仓库制品不等同于 DashScope / Model Studio 商业 API 服务条款。",
        "summary": "QwenLM/Qwen3-Omni 是 Qwen3-Omni 原生端到端全模态大模型的官方 GitHub 仓库，覆盖文本、图像、音频、视频理解与音频生成；与本体中 Qwen Omni 开放权重家族条目关联。",
        "sources": [REPO_BASE + "Qwen3-Omni"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3-Omni",
            "license_spdx_metadata": "Apache-2.0",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen3_embedding_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3-Embedding Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "嵌入/重排模型仓库源码与权重许可证以官方仓库 LICENSE 及各模型卡为准；仓库元数据未给出统一 SPDX，需逐模型卡核实；仓库制品不等同于 DashScope 商业嵌入服务条款。",
        "summary": "QwenLM/Qwen3-Embedding 是 Qwen3 嵌入向量（Embedding）与文本重排（Rerank）模型系列的官方 GitHub 仓库；与本体中 Qwen Embedding & Rerank 家族条目关联，托管嵌入服务走 Model Studio / DashScope。",
        "sources": [REPO_BASE + "Qwen3-Embedding"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3-Embedding",
            "license_spdx_metadata": "none-reported-verify-model-card",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen3_asr_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3-ASR Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库源码、示例与语音识别模型权重许可证以官方仓库 LICENSE 及各模型卡为准（仓库元数据标注 Apache-2.0）；仓库制品不等同于 DashScope / Model Studio 语音 API 商业服务条款。",
        "summary": "QwenLM/Qwen3-ASR 是 Qwen3 开源自动语音识别（ASR）模型系列的官方 GitHub 仓库；与本体中 Qwen-Audio 语音模型家族条目关联。",
        "sources": [REPO_BASE + "Qwen3-ASR"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3-ASR",
            "license_spdx_metadata": "Apache-2.0",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen25_omni_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen2.5-Omni Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库源码、示例与全模态模型权重许可证以官方仓库 LICENSE 及各模型卡为准（仓库元数据标注 Apache-2.0）；仓库制品不等同于 DashScope / Model Studio 商业 API 服务条款。",
        "summary": "QwenLM/Qwen2.5-Omni 是 Qwen2.5-Omni 端到端多模态模型的官方 GitHub 仓库，支持文本、音频、图像理解与语音输出；与本体中 Qwen Omni 家族条目关联。",
        "sources": [REPO_BASE + "Qwen2.5-Omni"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen2.5-Omni",
            "license_spdx_metadata": "Apache-2.0",
            "region": "international",
        },
    },
]

new_relations = [
    ("vendor_alibaba", "offers", "repo_qwen3_vl_github"),
    ("repo_qwen3_vl_github", "integrates_with", "model_qwen_vl_family"),
    ("vendor_alibaba", "offers", "repo_qwen3_omni_github"),
    ("repo_qwen3_omni_github", "integrates_with", "model_qwen_omni_family"),
    ("vendor_alibaba", "offers", "repo_qwen3_embedding_github"),
    ("repo_qwen3_embedding_github", "integrates_with", "model_qwen_embedding_family"),
    ("vendor_alibaba", "offers", "repo_qwen3_asr_github"),
    ("repo_qwen3_asr_github", "integrates_with", "model_qwen_audio_family"),
    ("vendor_alibaba", "offers", "repo_qwen25_omni_github"),
    ("repo_qwen25_omni_github", "integrates_with", "model_qwen_omni_family"),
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
