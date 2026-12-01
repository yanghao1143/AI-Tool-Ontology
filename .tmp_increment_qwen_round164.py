#!/usr/bin/env python3
"""Qwen parallel phase round 164: add verified official QwenLM guardrail model,
CLI examples repository, and open-weight image 2.1 repository.

Only official public QwenLM GitHub metadata is used. No TBox class, relation
signature, or boundary is changed. Open-weight licenses remain separate from
DashScope / Model Studio commercial API service terms.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in ont["instances"]}
existing_labels = {i["label"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

REPO_BASE = "https://github.com/QwenLM/"

new_instances = [
    {
        "id": "model_qwen3guard",
        "class": "ModelService",
        "label": "Qwen3Guard Multilingual Guardrail Model Series (QwenLM / Alibaba Cloud)",
        "license_status": "open-weight-guardrail-model-verify-license-per-model-card",
        "permissions": "模型权重与许可证以官方 GitHub 仓库及对应 Hugging Face / ModelScope 模型卡为准；本地开放权重部署不等同于 DashScope / Model Studio 商业托管 API 的服务条款、计费或使用政策。",
        "summary": "Qwen3Guard 是阿里云 Qwen 团队发布的多语言安全护栏（guardrail）模型系列；本体仅记录官方公开模型系列定位与仓库关联，不收录未公开训练细节、内部判定规则或密钥常量。",
        "sources": [REPO_BASE + "Qwen3Guard"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3Guard",
            "modality": "multilingual safety guardrail model",
            "region": "international",
            "boundary": "开放权重模型与 DashScope / Model Studio 商业托管 API 分开建模",
        },
    },
    {
        "id": "repo_qwen3guard_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3Guard Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库源码、示例与依赖许可证以官方仓库 LICENSE 与模型卡为准；护栏模型权重的商业使用边界按对应模型卡记录，不与百炼托管服务条款合并。",
        "summary": "QwenLM/Qwen3Guard 是 Qwen3Guard 多语言护栏模型系列的官方 GitHub 仓库，承载系列发布材料、说明与协作入口；仓库制品与本体中 Qwen3Guard 模型系列锚点关联。",
        "sources": [REPO_BASE + "Qwen3Guard"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3Guard",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen_code_examples_github",
        "class": "IntegrationArtifact",
        "label": "QwenLM/qwen-code-examples Official GitHub Examples Repository",
        "license_status": "open-source-examples-repository-verify-license-per-file",
        "permissions": "示例代码与脚本许可证以仓库各文件声明为准；示例调用所使用的 DashScope / Model Studio 模型 API 服务条款另计。",
        "summary": "QwenLM/qwen-code-examples 是 Qwen Code 官方实践示例与最佳实践集合，提供面向 CLI 使用场景的可追溯示例制品；与本体中 Qwen Code CLI 代理节点关联，不把示例代码声明为 SDK 或独立模型服务。",
        "sources": [REPO_BASE + "qwen-code-examples"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "qwen-code-examples",
            "artifact_kind": "official examples collection",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen_image_21_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen-Image-2.1 Official GitHub Repository",
        "license_status": "open-source-repository-verify-license-per-model-card",
        "permissions": "GitHub 检测到仓库许可证为 NOASSERTION；权重与代码许可证以官方仓库及 Hugging Face / ModelScope 模型卡为准。开放权重图像模型不等同于 Model Studio 托管图像生成 API 的商业服务条款。",
        "summary": "QwenLM/Qwen-Image-2.1 是 Qwen 开放权重图像生成模型 2.1 版本的官方 GitHub 仓库；仓库与本体中 Qwen 图像模型家族条目关联，本地开放权重与云端托管 API 分开记录。",
        "sources": [REPO_BASE + "Qwen-Image-2.1"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen-Image-2.1",
            "modality": "open-weight image generation",
            "region": "international",
        },
    },
]

new_relations = [
    ("vendor_alibaba", "offers", "model_qwen3guard"),
    ("vendor_alibaba", "offers", "repo_qwen3guard_github"),
    ("repo_qwen3guard_github", "integrates_with", "model_qwen3guard"),
    ("vendor_alibaba", "offers", "repo_qwen_code_examples_github"),
    ("repo_qwen_code_examples_github", "integrates_with", "product_qwen_code_cli"),
    ("vendor_alibaba", "offers", "repo_qwen_image_21_github"),
    ("repo_qwen_image_21_github", "integrates_with", "model_qwen_image_family"),
]

added_inst = 0
for inst in new_instances:
    if inst["id"] in existing or inst["label"] in existing_labels:
        continue
    ont["instances"].append(inst)
    existing.add(inst["id"])
    existing_labels.add(inst["label"])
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
