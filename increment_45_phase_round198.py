#!/usr/bin/env python3
"""Phase 45 round 198: add documented settings fields with closed relation mounts."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
existing_targets = existing_ids

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SOURCES = [
    "https://code.claude.com/docs/en/settings-reference",
    "https://code.claude.com/docs/en/desktop",
]

anchors = [
    "settings_precedence",
    "setting_spinner_verbs",
    "cap_voice_dictation",
    "setting_voice_enabled",
    "plugin_marketplace",
    "doc_setting_strict_known_marketplaces",
    "setting_ssh_host_commands",
    "setting_desktop_ssh_configs",
]
missing = [a for a in anchors if a not in existing_targets]
if missing:
    raise SystemExit(f"missing relation anchors: {missing}")

REL_LABELS = {
    "instance_of": "是实例",
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
}

new_instances = [
    {
        "id": "setting_spinner_tips_override",
        "class": "Capability",
        "label": "spinnerTipsOverride 自定义旋转提示与内置提示轮换设置对象",
        "license_status": "official-doc-derived",
        "summary": "官方 settings-reference：spinnerTipsOverride 接受可选 tips、tipsFile、label、excludeDefault；提示条目含 id、text、cooldownSessions、priority；tips 与 tipsFile 合计最多读取 200 条，tipsFile 为本地 JSON、上限 256 KB 且每个进程只读一次；项目与本地设置只能提供纯字符串提示，对象字段与该作用域规则要求 v2.1.247 或更高版本。条目只记录设置字段、读取上限与作用域边界，不收录提示文案或凭证。",
        "sources": SOURCES,
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "settings-reference spinnerTipsOverride",
            "setting_key": "spinnerTipsOverride",
            "fields": ["tips", "tipsFile", "label", "excludeDefault"],
            "version_floor": "2.1.247",
        },
    },
    {
        "id": "setting_voice_auto_submit",
        "class": "Capability",
        "label": "voice.autoSubmit hold 模式松开按键即提交提示词开关",
        "license_status": "official-doc-derived",
        "summary": "官方 settings-reference：voice 设置对象的 autoSubmit 为布尔值，仅在 hold 模式下生效；松开口述按键时提交提示词。tap 模式由单独的按键启停流程处理；语音口述需要 claude.ai 账户。条目只记录模式适用范围与提交行为，不收录语音识别内部模型或音频处理细节。",
        "sources": SOURCES,
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "settings-reference voice object",
            "setting_key": "voice.autoSubmit",
            "applies_to_mode": "hold",
        },
    },
    {
        "id": "setting_marketplace_path_pattern_allowlist",
        "class": "Capability",
        "label": "pathPattern 文件系统市场来源正则白名单条目",
        "license_status": "official-doc-derived",
        "summary": "官方 settings-reference：插件市场白名单中的 pathPattern 来源类型要求必填 pathPattern 正则；该正则在 file 与 directory 来源的 path 中任意位置匹配，以 ^ 开头可锁定路径前缀。它与面向网络来源的 hostPattern 互补，用于放行本地文件系统市场目录。条目记录来源匹配规则，不收录仓库私有路径或安装凭证。",
        "sources": SOURCES,
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "settings-reference allowed marketplace source types",
            "source_type": "pathPattern",
            "matched_sources": ["file", "directory"],
        },
    },
    {
        "id": "setting_ssh_host_command_start_directory",
        "class": "IntegrationArtifact",
        "label": "sshHostCommands 连接条目可选 startDirectory 启动目录字段",
        "license_status": "official-doc-derived",
        "summary": "官方 settings-reference：sshHostCommands 数组条目必填 id、name、command，可选 sshIdentityFile 与 startDirectory；Desktop 不把 command 当作 shell 语法解析，管道与变量不生效。startDirectory 用于指定该命令来源 SSH 连接的启动目录。条目只记录字段职责与可选性边界，不收录主机地址、身份文件内容或连接凭证。",
        "sources": SOURCES,
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "settings-reference sshHostCommands",
            "setting_key": "sshHostCommands[].startDirectory",
            "required_fields": ["id", "name", "command"],
            "optional_fields": ["sshIdentityFile", "startDirectory"],
        },
    },
]

planned = [
    ("class:Capability", "instance_of", "setting_spinner_tips_override"),
    ("setting_spinner_tips_override", "integrates_with", "settings_precedence"),
    ("setting_spinner_tips_override", "integrates_with", "setting_spinner_verbs"),
    ("class:Capability", "instance_of", "setting_voice_auto_submit"),
    ("setting_voice_auto_submit", "integrates_with", "cap_voice_dictation"),
    ("setting_voice_auto_submit", "integrates_with", "setting_voice_enabled"),
    ("class:Capability", "instance_of", "setting_marketplace_path_pattern_allowlist"),
    ("setting_marketplace_path_pattern_allowlist", "integrates_with", "plugin_marketplace"),
    ("setting_marketplace_path_pattern_allowlist", "constrained_by", "doc_setting_strict_known_marketplaces"),
    ("class:IntegrationArtifact", "instance_of", "setting_ssh_host_command_start_directory"),
    ("setting_ssh_host_command_start_directory", "integrates_with", "setting_ssh_host_commands"),
    ("setting_ssh_host_command_start_directory", "integrates_with", "setting_desktop_ssh_configs"),
]

by_id = {i["id"]: i for i in instances}
added_inst = 0
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        continue
    instances.append(inst)
    by_id[inst["id"]] = inst
    added_inst += 1
existing_targets.update(by_id.keys())

added_rel = 0
for src, rel, tgt in planned:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if not src.startswith("class:") and src not in by_id:
        raise SystemExit(f"dangling source endpoint in {triple}")
    if tgt not in existing_targets:
        raise SystemExit(f"dangling target endpoint in {triple}")
    relations.append({
        "source_id": src,
        "source_label": src if src.startswith("class:") else by_id[src]["label"],
        "relation": rel,
        "relation_label": REL_LABELS[rel],
        "target_id": tgt,
        "target_label": by_id[tgt]["label"] if tgt in by_id else tgt,
        "channel_or_note": "official Claude Code settings-reference and desktop documentation",
    })
    added_rel += 1

ONTOLOGY.write_text(
    json.dumps(
        {
            "ontology": data["ontology"],
            "instances": instances,
            "relations": relations,
            "boundaries": data["boundaries"],
        },
        ensure_ascii=False,
        indent=2,
    ),
    encoding="utf-8",
)
print(f"added instances={added_inst} relations={added_rel} total instances={len(instances)} relations={len(relations)}")
