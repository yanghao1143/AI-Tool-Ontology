#!/usr/bin/env python3
"""Round 137, phase 05: small official-doc ABox increment.

Reloads the disk JSON immediately before merge, skips duplicate IDs/labels/triples,
and adds only anchored, source-traced instances. No TBox changes.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
ONTOLOGY = BASE / "claude_code_ontology.json"

with ONTOLOGY.open(encoding="utf-8") as f:
    data = json.load(f)

existing_ids = {i["id"] for i in data["instances"]}
existing_labels = {i.get("label", "").strip() for i in data["instances"]}
existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

new_instances = [
    {
        "id": "doc_marketplace_deprecated_claude_code_plugins",
        "class": "Plugin",
        "label": "已弃用 `claude-code-plugins` 市场：迁移至 `claude-plugins-official`",
        "license_status": "official-public-docs-derived",
        "summary": "官方文档记录 `anthropics/claude-code` 内的 `claude-code-plugins` 市场已弃用；插件安装应使用 `<plugin>@claude-plugins-official`，不再执行旧的 `/plugin marketplace add anthropics/claude-code` 步骤。既有已安装插件从官方仓库更新；本条目只记录弃用边界与迁移目标，不把旧市场列为当前支持目录。",
        "sources": [
            "https://code.claude.com/docs/en/plugins/anthropic-marketplaces"
        ],
        "attributes": {
            "origin": "official-public-docs",
            "deprecated": True,
            "migration_target_marketplace": "claude-plugins-official",
        },
    },
    {
        "id": "doc_managed_settings_delivery_mechanism_scope",
        "class": "Capability",
        "label": "托管设置投递机制与会话适用范围",
        "license_status": "official-public-docs-derived",
        "summary": "官方托管设置文档列出四种投递机制：claude.ai 控制台或自托管网关下发的服务端托管设置、MDM/操作系统级策略、文件形式的 managed-settings.json、以及 Windows HKCU 注册表项。终端、IDE 扩展、桌面 Code 标签页与 Agent SDK 读取设备侧策略；托管云会话依赖服务端策略；Claude Tag 不接收服务端托管设置；Cowork 在本机读取设备上的 MDM/文件策略。",
        "sources": [
            "https://code.claude.com/docs/en/managed-settings"
        ],
        "attributes": {
            "origin": "official-public-docs",
            "delivery_mechanisms": [
                "server-managed settings",
                "MDM or OS-level policy",
                "file-based managed-settings.json",
                "Windows HKCU registry",
            ],
        },
    },
    {
        "id": "doc_aws_platform_model_alias_pin_deployment",
        "class": "Capability",
        "label": "Claude Platform on AWS 团队部署显式钉选模型 ID",
        "license_status": "official-public-docs-derived",
        "summary": "Claude Platform on AWS 的默认 fable、opus、sonnet、haiku 别名解析到内置默认版本，可能滞后最新发布；团队部署应设置 ANTHROPIC_DEFAULT_FABLE_MODEL、ANTHROPIC_DEFAULT_OPUS_MODEL、ANTHROPIC_DEFAULT_SONNET_MODEL 与 ANTHROPIC_DEFAULT_HAIKU_MODEL 为显式模型 ID，避免新版本一次性切换全体成员所用模型。",
        "sources": [
            "https://code.claude.com/docs/en/claude-platform-on-aws"
        ],
        "attributes": {
            "origin": "official-public-docs",
            "environment_variables": [
                "ANTHROPIC_DEFAULT_FABLE_MODEL",
                "ANTHROPIC_DEFAULT_OPUS_MODEL",
                "ANTHROPIC_DEFAULT_SONNET_MODEL",
                "ANTHROPIC_DEFAULT_HAIKU_MODEL",
            ],
        },
    },
]

new_relations = [
    ("class:Plugin", "instance_of", "doc_marketplace_deprecated_claude_code_plugins", "弃用市场属插件目录制品"),
    ("doc_marketplace_deprecated_claude_code_plugins", "integrates_with", "plugin_marketplace", "弃用目录归入官方市场目录体系"),
    ("class:Capability", "instance_of", "doc_managed_settings_delivery_mechanism_scope", "托管设置投递是部署能力"),
    ("doc_managed_settings_delivery_mechanism_scope", "integrates_with", "doc_mdm_policy_managed_settings_source", "MDM 策略是投递机制之一"),
    ("doc_managed_settings_delivery_mechanism_scope", "integrates_with", "setting_managed_sources_behavior", "多来源组合规则决定各机制策略如何合并"),
    ("doc_managed_settings_delivery_mechanism_scope", "constrained_by", "doc_managed_settings_owner_access_control", "服务端托管设置受所有者角色访问控制约束"),
    ("class:Capability", "instance_of", "doc_aws_platform_model_alias_pin_deployment", "模型版本钉选是部署能力"),
    ("doc_aws_platform_model_alias_pin_deployment", "integrates_with", "doc_deployment_aws_bedrock_platform", "钉选规则作用于 Claude Platform on AWS 部署"),
    ("doc_aws_platform_model_alias_pin_deployment", "depends_on", "env_model_alias_picker_option", "依赖模型别名与选择器环境变量配置"),
]

REL_LABELS = {
    "instance_of": "instance_of",
    "integrates_with": "集成",
    "depends_on": "依赖",
    "constrained_by": "受边界约束",
}

label_by_id = {i["id"]: i["label"] for i in data["instances"]}
added_instances = 0
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        continue
    data["instances"].append(inst)
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"])
    label_by_id[inst["id"]] = inst["label"]
    added_instances += 1

added_relations = 0
for source, relation, target, note in new_relations:
    triple = (source, relation, target)
    if triple in existing_rel:
        continue
    if source not in existing_ids and not source.startswith("class:"):
        raise SystemExit(f"Missing relation source: {source}")
    if target not in existing_ids:
        raise SystemExit(f"Missing relation target: {target}")
    data["relations"].append(
        {
            "source_id": source,
            "source_label": label_by_id.get(source, source),
            "relation": relation,
            "relation_label": REL_LABELS[relation],
            "target_id": target,
            "target_label": label_by_id[target],
            "channel_or_note": note,
        }
    )
    existing_rel.add(triple)
    added_relations += 1

with ONTOLOGY.open("w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data.get('boundaries', []))}")
