#!/usr/bin/env python3
"""Qwen parallel phase round 12: add verified official QwenLM repository nodes
for the base Qwen3 open-weight series, the Apache-2.0 Qwen-Image open-weight
repository, and the Qwen3.5 / Qwen3.6 / Qwen3.8 open-weight series anchor.

Only official public sources are used: QwenLM GitHub, Hugging Face and
ModelScope organization/model-card references. No TBox class, relation
signature, or boundary is changed. Open-weight licenses are kept separate
from DashScope / Model Studio commercial API service terms.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

REPO_BASE = "https://github.com/QwenLM/"
HF_ORG = "https://huggingface.co/Qwen"
MODELSCOPE_ORG = "https://modelscope.cn/organization/qwen"

new_instances = [
    {
        "id": "repo_qwen3_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3 Official GitHub Repository",
        "license_status": "open-weight-apache-2.0",
        "permissions": "Qwen3 README 说明开放权重模型采用 Apache 2.0，许可证文件以对应 Hugging Face 模型卡为准；仓库源码、示例与权重制品不等同于 DashScope / Model Studio 商业 API 服务条款。",
        "summary": "QwenLM/Qwen3 是 Qwen3 开源权重语言模型系列的官方 GitHub 仓库，承载 dense 与 MoE 模型的发布材料、示例、文档与讨论；与本体中 Qwen3 开放权重模型锚点关联，云端托管调用走 Model Studio / DashScope，分开建模。",
        "sources": [
            REPO_BASE + "Qwen3",
            "https://qwenlm.github.io/blog/qwen3/",
            HF_ORG,
            MODELSCOPE_ORG,
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3",
            "license_spdx_metadata": "Apache-2.0",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen_image_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen-Image Official GitHub Repository",
        "license_status": "open-source-repository-apache-2.0-verify-weight-model-card",
        "permissions": "仓库根目录 LICENSE 为 Apache-2.0；文生图与图像编辑各权重变体的许可证仍以 Hugging Face / ModelScope 模型卡为准。开放权重仓库不等同于 Model Studio 托管图像生成 API 的商业服务条款、计费或使用政策。",
        "summary": "QwenLM/Qwen-Image 是 Qwen 开放权重图像模型的官方 GitHub 仓库，覆盖 Qwen-Image 文生图与 Qwen-Image-Edit 图像编辑变体；20B MMDiT 图像基础模型强调复杂文字渲染与精确编辑。仓库与本体中百炼托管 Qwen 图像模型家族条目关联，本地开放权重与云端托管 API 分开记录。",
        "sources": [
            REPO_BASE + "Qwen-Image",
            "https://huggingface.co/Qwen/Qwen-Image",
            "https://huggingface.co/Qwen/Qwen-Image-Edit-2511",
            "https://modelscope.cn/models/Qwen/Qwen-Image",
            "https://qwenlm.github.io/blog/qwen-image/",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen-Image",
            "modality": "image generation and editing",
            "license_spdx_metadata": "Apache-2.0",
            "region": "international",
        },
    },
    {
        "id": "model_qwen38_open_weights",
        "class": "ModelService",
        "label": "Qwen3.5 / Qwen3.6 / Qwen3.8 Open-Weight Model Series (QwenLM)",
        "license_status": "open-weight-apache-2.0",
        "permissions": "开放权重模型按官方 README 与对应 Hugging Face / ModelScope 模型卡的 Apache 2.0 条款记录；本地自托管部署框架与推理工具选择不改变模型许可证。该条目不代表 DashScope / Model Studio 商业托管模型服务条款，也不收录未公开训练细节或内部算法。",
        "summary": "QwenLM/Qwen3.8 仓库聚合 Qwen3.5、Qwen3.6 与最新 Qwen3.8 开放模型系列；Qwen3.8 是首个面向开放发布的 Qwen-Max 级别模型，覆盖编程、专业工作、研究与长程智能体任务。支持通过 reasoning_effort 调节推理深度，并通过 preserve_thinking 保留历史消息中的推理上下文；权重经 Hugging Face 与 ModelScope 分发。",
        "sources": [
            REPO_BASE + "Qwen3.8",
            HF_ORG,
            MODELSCOPE_ORG,
        ],
        "attributes": {
            "region": "international",
            "series": ["Qwen3.5", "Qwen3.6", "Qwen3.8"],
            "distribution": ["open-weight on Hugging Face", "open-weight on ModelScope"],
            "boundary": "开源权重模型与 DashScope / Model Studio 商业托管 API 分开建模",
        },
    },
    {
        "id": "repo_qwen38_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3.8 Official GitHub Repository",
        "license_status": "open-source-repository-apache-2.0-verify-weight-model-card",
        "permissions": "仓库源码与示例许可证以官方仓库 LICENSE 为准；各开放权重变体许可证以 Hugging Face / ModelScope 模型卡为准；仓库制品不等同于百炼商业托管模型服务条款。",
        "summary": "QwenLM/Qwen3.8 是 Qwen3.5、Qwen3.6、Qwen3.8 开放模型系列的官方 GitHub 仓库，发布系列说明、Issues 与 Discussions 协作入口；仓库与本体中对应开放权重模型锚点关联。",
        "sources": [
            REPO_BASE + "Qwen3.8",
            HF_ORG,
            MODELSCOPE_ORG,
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3.8",
            "license_spdx_metadata": "Apache-2.0",
            "region": "international",
        },
    },
]

new_relations = [
    ("vendor_alibaba", "offers", "repo_qwen3_github"),
    ("repo_qwen3_github", "integrates_with", "model_qwen3_open_weights"),
    ("vendor_alibaba", "offers", "repo_qwen_image_github"),
    ("repo_qwen_image_github", "integrates_with", "model_qwen_image_family"),
    ("vendor_alibaba", "offers", "model_qwen38_open_weights"),
    ("vendor_alibaba", "offers", "repo_qwen38_github"),
    ("repo_qwen38_github", "integrates_with", "model_qwen38_open_weights"),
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

# Targeted ABox metadata correction: the hosted image-family note previously
# treated the open-weight Qwen-Image repository as license-unverified. The
# repository LICENSE has now been checked; weights remain per model card.
image = inst_by_id.get("model_qwen_image_family")
if image:
    image["permissions"] = (
        "百炼托管图像生成/编辑模型属于商业 API 服务；其服务条款、计费与许可边界与本地或开放权重图像模型分开记录。"
        "开放权重 Qwen-Image 仓库 LICENSE 已核实为 Apache-2.0；各权重变体许可证仍以 Hugging Face / ModelScope 模型卡为准。"
    )

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
