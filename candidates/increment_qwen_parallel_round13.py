#!/usr/bin/env python3
"""Qwen parallel phase round 13: add verified official QwenLM repository and
runtime-helper nodes that are not yet modeled.

Only official public sources are used: QwenLM GitHub organization repositories.
No TBox class, relation signature, or boundary is changed. Open-weight licenses
are kept separate from DashScope / Model Studio commercial API service terms.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

REPO_BASE = "https://github.com/QwenLM/"

new_instances = [
    {
        "id": "repo_qwen_audio_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen-Audio Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库元数据许可证标注为 NOASSERTION；仓库源码、示例与各音频模型权重许可证以官方仓库 LICENSE 及 Hugging Face / ModelScope 模型卡为准。仓库制品不等同于 DashScope / Model Studio 语音 API 商业服务条款。",
        "summary": "QwenLM/Qwen-Audio 是 Qwen-Audio 音频语言模型（语音理解与音频对话）的官方 GitHub 仓库，属于 Qwen-Audio 语音模型家族的早期开源权重发布材料；与本体中 Qwen-Audio 语音模型家族条目关联，云端托管调用走 Model Studio / DashScope，分开建模。",
        "sources": [REPO_BASE + "Qwen-Audio"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen-Audio",
            "modality": "audio language model",
            "license_spdx_metadata": "NOASSERTION",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen3_asr_toolkit_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3-ASR-Toolkit Official GitHub Repository",
        "license_status": "open-source-sdk-mit-verify-repository",
        "permissions": "工具包仓库元数据许可证标注为 MIT；源码与分发条款以官方仓库 LICENSE 为准。该 Python 工具包面向 Qwen3-ASR API 的并行高吞吐调用与长音频转写，属于客户端辅助工具，不等同于 DashScope / Model Studio 托管 ASR 模型服务条款。",
        "summary": "QwenLM/Qwen3-ASR-Toolkit 是官方 Python 工具包仓库，提供 Qwen3-ASR API 的并行高吞吐调用、健壮长音频转写与多采样率支持；与本体中 Qwen-Audio 语音模型家族及 Qwen3-ASR 开源仓库条目关联。",
        "sources": [REPO_BASE + "Qwen3-ASR-Toolkit"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3-ASR-Toolkit",
            "language": "Python",
            "purpose": "ASR API client toolkit: parallel calls, long audio, multi sample rate",
            "license_spdx_metadata": "MIT",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen_cookbook_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen-Cookbook Official GitHub Repository",
        "license_status": "open-source-examples-repository-verify-license-per-file",
        "permissions": "仓库元数据未标注 SPDX 许可证；示例、片段与指南各文件的版权与使用条款以仓库内对应文件为准。Cookbook 仅为示例与教程集合，不构成模型权重许可证或百炼商业 API 服务条款。",
        "summary": "QwenLM/Qwen-Cookbook 是 Qwen 官方开源示例与指南仓库，汇集代码片段、进阶用法与构建 Qwen 应用的操作 walkthrough；与本体中 Qwen-Agent 框架及 Qwen 模型系列条目关联，作为开发者示例制品记录。",
        "sources": [REPO_BASE + "Qwen-Cookbook"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen-Cookbook",
            "artifact_type": "official examples and guides",
            "license_spdx_metadata": "None",
            "region": "international",
        },
    },
    {
        "id": "repo_qwen_live_harness_github",
        "class": "IntegrationArtifact",
        "label": "QwenLM/Qwen-Live-Harness Official GitHub Repository",
        "license_status": "open-source-agent-harness-repository-apache-2.0-verify-license",
        "permissions": "仓库元数据许可证标注为 Apache-2.0；harness 源码与示例条款以官方仓库 LICENSE 为准。harness 对接的 Qwen Omni Realtime API 属于 DashScope / Model Studio 商业服务，其服务条款与开源 harness 仓库许可证分开记录。",
        "summary": "QwenLM/Qwen-Live-Harness 是基于 Qwen Omni Realtime API 的开源代理 harness 仓库；作为代理运行时辅助制品，与本体中 Qwen-Agent 框架及 Qwen-Audio Realtime WebSocket API 接入面关联，本地 harness 代码与云端托管 API 分开建模。",
        "sources": [REPO_BASE + "Qwen-Live-Harness"],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen-Live-Harness",
            "artifact_type": "open-source agent harness",
            "license_spdx_metadata": "Apache-2.0",
            "region": "international",
        },
    },
]

new_relations = [
    ("vendor_alibaba", "offers", "repo_qwen_audio_github"),
    ("repo_qwen_audio_github", "integrates_with", "model_qwen_audio_family"),
    ("vendor_alibaba", "offers", "repo_qwen3_asr_toolkit_github"),
    ("repo_qwen3_asr_toolkit_github", "integrates_with", "model_qwen_audio_family"),
    ("vendor_alibaba", "offers", "repo_qwen_cookbook_github"),
    ("repo_qwen_cookbook_github", "integrates_with", "agent_sdk_qwen_agent"),
    ("vendor_alibaba", "offers", "repo_qwen_live_harness_github"),
    ("repo_qwen_live_harness_github", "integrates_with", "agent_sdk_qwen_agent"),
    ("repo_qwen_live_harness_github", "connects_via", "api_qwen_audio_realtime_websocket"),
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
