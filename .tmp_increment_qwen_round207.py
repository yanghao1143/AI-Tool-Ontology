#!/usr/bin/env python3
"""Qwen parallel round 207: official open-weight releases and agent plugin.

Only public QwenLM GitHub repositories and linked official model hubs are cited.
Open-weight licenses are kept separate from DashScope / Model Studio commercial
API terms. No TBox class, relation signature, standard term, or boundary changes.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in ont["instances"]}
existing_labels = {i["label"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}
inst_by_id = {i["id"]: i for i in ont["instances"]}
tbox = json.loads((ROOT / "tbox_definition.json").read_text(encoding="utf-8"))
rel_labels = {r["id"]: r["label"] for r in tbox["relation_types"]}

instances = [
    {
        "id": "model_qwen38_flash_next_open_weights",
        "class": "ModelService",
        "label": "Qwen3.8-Flash-Next Open-Weight Multimodal MoE Model",
        "license_status": "open-weight-model-verify-license-per-model-card",
        "permissions": "权重许可证以 Hugging Face Hub 或 ModelScope 随模型发布的 LICENSE / 模型卡为准；仓库发布材料不等同于 DashScope / Model Studio 商业 API 服务条款、计费或使用政策。",
        "summary": "Qwen3.8-Flash-Next 是 QwenLM 开放权重的多模态 MoE 模型，作为 Qwen4 架构的早期预览；官方材料记录其 125B 主模型、51B N-gram 嵌入与每 token 6B 激活参数，采用 GDN + QSA 混合注意力、门控残差、N-gram 嵌入与 Muon 优化器相关设计。本体只记录公开模型定位、参数结构与分发边界，不收录未公开训练数据或内部实现细节。",
        "sources": [
            "https://github.com/QwenLM/Qwen3.8-Flash-Next",
            "https://qwen.ai/blog?id=qwen3.8-flash-next",
            "https://huggingface.co/Qwen",
            "https://modelscope.cn/organization/qwen",
        ],
        "attributes": {
            "vendor": "Alibaba Cloud Model Studio / Qwen",
            "organization": "QwenLM",
            "repository": "Qwen3.8-Flash-Next",
            "modality": "open-weight multimodal MoE model",
            "distribution": ["open-weight on Hugging Face", "open-weight on ModelScope"],
            "boundary": "开放权重模型与 DashScope / Model Studio 托管 API 分开建模；模型卡许可证不代表商业云服务条款。",
        },
    },
    {
        "id": "repo_qwen38_flash_next_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen3.8-Flash-Next Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库承载模型发布说明、示例与协作入口；源码、依赖、模型权重和模型卡许可证分别核对。仓库制品不等同于阿里云托管模型服务许可。",
        "summary": "QwenLM/Qwen3.8-Flash-Next 是 Qwen3.8-Flash-Next 开放权重模型的官方 GitHub 仓库，链接 Hugging Face 与 ModelScope 权重分发渠道；仓库与百炼 / DashScope 商业 API 服务分开记录。",
        "sources": [
            "https://github.com/QwenLM/Qwen3.8-Flash-Next",
            "https://huggingface.co/Qwen",
            "https://modelscope.cn/organization/qwen",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen3.8-Flash-Next",
            "region": "international",
        },
    },
    {
        "id": "model_qwen_agentworld_open_weights",
        "class": "ModelService",
        "label": "Qwen-AgentWorld-35B-A3B Open-Weight Agent World Model",
        "license_status": "open-weight-apache-2.0",
        "permissions": "官方 README 说明开放权重模型与 AgentWorldBench 均采用 Apache-2.0；数据集、模型卡、依赖与商业云服务条款仍需分别核对。Benchmark 数据集不属于当前 TBox 类，未在正式 ABox 建模。",
        "summary": "Qwen-AgentWorld-35B-A3B 是 QwenLM 开放权重的 MoE 语言世界模型，官方记录为 35B 总参数、3B 激活、256K 上下文；同一发布包含 AgentWorldBench 评测基准。本体仅记录模型权重条目与官方仓库，不把评测数据集或榜单排名建模为业务关系。",
        "sources": [
            "https://github.com/QwenLM/Qwen-AgentWorld",
            "https://qwen.ai/blog?id=qwen-agentworld",
            "https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B",
            "https://huggingface.co/collections/Qwen/qwen-agentworld",
            "https://modelscope.cn/collections/Qwen/Qwen-AgentWorld",
        ],
        "attributes": {
            "vendor": "Alibaba Cloud Model Studio / Qwen",
            "organization": "QwenLM",
            "repository": "Qwen-AgentWorld",
            "modality": "open-weight MoE agent world language model",
            "distribution": ["open-weight on Hugging Face", "open-weight on ModelScope"],
            "excluded_candidate": "AgentWorldBench evaluation benchmark dataset; no Benchmark class in current TBox",
            "boundary": "开放权重模型许可证与 Model Studio / DashScope 商业托管 API 服务条款分开建模。",
        },
    },
    {
        "id": "repo_qwen_agentworld_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen-AgentWorld Official GitHub Repository",
        "license_status": "open-source-model-repository-verify-license-per-model-card",
        "permissions": "仓库包含模型发布材料、评测基准链接与示例；模型权重许可证以模型卡为准，仓库源码许可证与数据集条款分别核对。",
        "summary": "QwenLM/Qwen-AgentWorld 是 Qwen-AgentWorld-35B-A3B 模型与 AgentWorldBench 发布材料的官方 GitHub 仓库；正式 ABox 只挂载模型与仓库制品，评测数据集留在候选层。",
        "sources": [
            "https://github.com/QwenLM/Qwen-AgentWorld",
            "https://huggingface.co/collections/Qwen/qwen-agentworld",
            "https://modelscope.cn/collections/Qwen/Qwen-AgentWorld",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen-AgentWorld",
            "region": "international",
        },
    },
    {
        "id": "plugin_qwen_live_delivery",
        "class": "PluginSkill",
        "label": "Qwen-Live-Delivery Long-Horizon Agent Delivery Plugin Bundle",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "仓库 LICENSE 为 Apache-2.0；插件 Skill、MCP 工具、生命周期 Hooks 与本地浏览器工作台分开记录。插件调用外部模型或代理 harness 时，模型授权、API key、沙箱与审批遵循对应官方条款；仓库不自动启用全文件系统访问。",
        "summary": "Qwen-Live-Delivery-Plugin 是面向长任务代理的官方插件包：Live Delivery Skill 选择最小可用首版并迭代交付；Live Delivery MCP 通过 ld_begin、ld_publish、ld_status、ld_done 管理交付计划、版本快照、预算与任务结束；生命周期 Hooks 把用户反馈注入恢复后的上下文或工具调用轮次。启动阶段面向 Codex CLI，支持 Linux 与 macOS、Node.js 22+。",
        "sources": [
            "https://github.com/QwenLM/Qwen-Live-Delivery-Plugin",
        ],
        "attributes": {
            "vendor": "Alibaba Cloud Model Studio / Qwen",
            "organization": "QwenLM",
            "repository": "Qwen-Live-Delivery-Plugin",
            "components": ["Live Delivery Skill", "Live Delivery MCP", "Lifecycle Hooks", "Local browser workbench"],
            "supported_platforms": ["Linux", "macOS"],
            "runtime": "Node.js 22+",
            "boundary": "插件 Skill、MCP 服务器、Hooks 与外部代理 harness 的权限边界分开建模；Apache-2.0 仓库许可证不等同于模型 API 商业服务条款。",
        },
    },
    {
        "id": "repo_qwen_live_delivery_plugin_github",
        "class": "RepositoryArtifact",
        "label": "QwenLM/Qwen-Live-Delivery-Plugin Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "仓库 LICENSE 为 Apache-2.0；安装脚本、插件组件、依赖与模型调用授权以仓库源码、模型卡和对应官方服务条款为准。",
        "summary": "QwenLM/Qwen-Live-Delivery-Plugin 承载长任务代理交付插件的官方源码、Skill、MCP 工具、Hooks 配置与文档；仓库制品与阿里云托管模型服务分开记录。",
        "sources": [
            "https://github.com/QwenLM/Qwen-Live-Delivery-Plugin",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "QwenLM",
            "repository": "Qwen-Live-Delivery-Plugin",
            "license_spdx_metadata": "Apache-2.0",
            "region": "international",
        },
    },
]

relations = [
    ("vendor_alibaba", "offers", "model_qwen38_flash_next_open_weights"),
    ("vendor_alibaba", "offers", "repo_qwen38_flash_next_github"),
    ("repo_qwen38_flash_next_github", "integrates_with", "model_qwen38_flash_next_open_weights"),
    ("model_qwen38_flash_next_open_weights", "integrates_with", "model_qwen38_open_weights"),
    ("vendor_alibaba", "offers", "model_qwen_agentworld_open_weights"),
    ("vendor_alibaba", "offers", "repo_qwen_agentworld_github"),
    ("repo_qwen_agentworld_github", "integrates_with", "model_qwen_agentworld_open_weights"),
    ("vendor_alibaba", "offers", "repo_qwen_live_delivery_plugin_github"),
    ("plugin_qwen_live_delivery", "documented_by", "repo_qwen_live_delivery_plugin_github"),
    ("plugin_qwen_live_delivery", "connects_via", "mcp_protocol"),
]

added_inst = 0
for item in instances:
    if item["id"] in existing_ids or item["label"] in existing_labels:
        continue
    ont["instances"].append(item)
    existing_ids.add(item["id"])
    existing_labels.add(item["label"])
    inst_by_id[item["id"]] = item
    added_inst += 1

added_rel = 0
for source, relation, target in relations:
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    if source not in inst_by_id or target not in inst_by_id:
        raise SystemExit(f"missing endpoint: {source} / {relation} / {target}")
    ont["relations"].append(
        {
            "source_id": source,
            "source_label": inst_by_id[source]["label"],
            "relation": relation,
            "relation_label": rel_labels.get(relation, relation),
            "target_id": target,
            "target_label": inst_by_id[target]["label"],
            "channel_or_note": "",
        }
    )
    existing_triples.add(triple)
    added_rel += 1

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
