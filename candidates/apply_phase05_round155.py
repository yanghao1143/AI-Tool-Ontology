#!/usr/bin/env python3
"""Phase 05 round 155: incremental ABox additions after disk dedupe."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data["instances"]}
relations = data["relations"]
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_instances = [
    {
        "id": "fix_virtual_drive_inode_zero_custom_agent_command_style_load",
        "class": "SecurityBoundary",
        "label": "虚拟盘 inode 0 上首个之后的自定义代理、斜杠命令与输出风格加载修复",
        "license_status": "official-changelog-derived",
        "summary": "官方 2.1.332 changelog 修复：在报告 inode 为 0 的虚拟盘（例如挂载为 Windows 驱动器的加密保险库）上，首个之后的自定义代理、斜杠命令与输出风格原先无法加载；修复后可正常加载。边界：仅记录公开文件系统兼容性与加载修复；不收录挂载驱动、虚拟盘枚举、内部存储或插件打包实现。",
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "official-changelog",
            "version": "2.1.332",
            "concept": "virtual-drive-inode-zero-custom-agent-command-output-style-load",
        },
    },
    {
        "id": "fix_fork_receipt_rapid_repeat_click_background_session",
        "class": "Session",
        "label": "/fork 回执快速重复点击不再延迟会话后台化",
        "license_status": "official-changelog-derived",
        "summary": "官方 2.1.332 changelog 修复：当前工具尚未完成期间，一秒内重复点击 /fork 回执原先不会让会话立即后台化；修复后重复点击不再阻塞后台化。边界：属于 CLI 回执交互与后台调度；不改变 fork 的状态继承、权限模式、工作树隔离或会话恢复规则。",
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "official-changelog",
            "version": "2.1.332",
            "concept": "fork-receipt-rapid-repeat-click-background-session",
        },
    },
]

anchor_relations = [
    (
        "fix_virtual_drive_inode_zero_custom_agent_command_style_load",
        "integrates_with",
        "sa_agent_definition",
        "changelog 2.1.332: custom agents loaded from virtual drive",
    ),
    (
        "fix_virtual_drive_inode_zero_custom_agent_command_style_load",
        "integrates_with",
        "skill_command_legacy",
        "changelog 2.1.332: slash commands loaded from virtual drive",
    ),
    (
        "fix_virtual_drive_inode_zero_custom_agent_command_style_load",
        "integrates_with",
        "feat_output_style",
        "changelog 2.1.332: output styles loaded from virtual drive",
    ),
    (
        "fix_fork_receipt_rapid_repeat_click_background_session",
        "integrates_with",
        "session_branch",
        "changelog 2.1.332: fork receipt interaction and background scheduling",
    ),
]

added_instances = 0
added_relations = 0

for inst in new_instances:
    if inst["id"] in instances:
        continue
    if inst["target_id"] if "target_id" in inst else False:
        continue
    instances[inst["id"]] = inst
    data["instances"].append(inst)
    added_instances += 1
    class_source = f"class:{inst['class']}"
    triple = (class_source, "instance_of", inst["id"])
    if triple not in existing_triples:
        relations.append(
            {
                "source_id": class_source,
                "source_label": class_source,
                "relation": "instance_of",
                "relation_label": "归类为",
                "target_id": inst["id"],
                "target_label": inst["label"],
                "channel_or_note": "",
            }
        )
        existing_triples.add(triple)
        added_relations += 1

for source_id, rel, target_id, note in anchor_relations:
    if source_id not in instances or target_id not in instances:
        raise SystemExit(f"missing anchor: {source_id} -> {target_id}")
    triple = (source_id, rel, target_id)
    if triple in existing_triples:
        continue
    relations.append(
        {
            "source_id": source_id,
            "source_label": instances[source_id]["label"],
            "relation": rel,
            "relation_label": "集成",
            "target_id": target_id,
            "target_label": instances[target_id]["label"],
            "channel_or_note": note,
        }
    )
    existing_triples.add(triple)
    added_relations += 1

ONTOLOGY.write_text(
    json.dumps(data, ensure_ascii=False, indent=2),
    encoding="utf-8",
)

print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"instances={len(data['instances'])} relations={len(relations)}")
