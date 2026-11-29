#!/usr/bin/env python3
"""Phase 20 round 144: add verified plugin validate audit surface from changelog 2.1.323."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

with ONTOLOGY.open(encoding="utf-8") as f:
    ontology = json.load(f)

instances = {item["id"]: item for item in ontology["instances"]}
relations = {
    (r["source_id"], r["relation"], r["target_id"]): r
    for r in ontology["relations"]
}

new_id = "feat_plugin_validate_ts_hook_check_and_engine_create_nouns"
if new_id in instances:
    raise SystemExit(f"instance already exists: {new_id}")

target_ids = [
    "doc_cli_plugin_validate",
    "plugin_mod_hooks_module",
    "doc_mod_engine_create_namespace_event",
]
missing = [target for target in target_ids if target not in instances]
if missing:
    raise SystemExit(f"relation targets missing: {missing}")

new_instance = {
    "id": new_id,
    "class": "Capability",
    "label": "`claude plugin validate` 2.1.323：TypeScript hooks 模块类型检查与 engine.create `$` 名词审计",
    "license_status": "official-public-changelog-entry",
    "permissions": "公开 changelog 记录的离线校验命令审计表面；插件源码、类型检查实现与内部结构不在本条建模范围。",
    "summary": "官方 2.1.323 changelog：`claude plugin validate` 对插件 TypeScript hooks 模块执行类型检查；每条发现为警告，`--strict` 模式下使校验失败。同一版本的校验输出纳入 Mod `engine.create` hook 添加、扣留或替换的 `$` 名词。本条只记录公开审计表面，不收录插件内部源码结构、类型检查算法或未公开实现。",
    "sources": [
        "https://code.claude.com/docs/en/changelog",
        "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md",
    ],
    "attributes": {
        "command": "claude plugin validate",
        "changelog_version": "2.1.323",
        "strict_flag": "--strict",
        "inspected_surfaces": [
            "TypeScript hooks module",
            "engine.create hook $ nouns added, withheld or replaced",
        ],
    },
}

ontology["instances"].append(new_instance)

planned_relations = [
    (
        new_id,
        "integrates_with",
        "doc_cli_plugin_validate",
        "校验命令作为插件离线审计宿主表面",
    ),
    (
        new_id,
        "depends_on",
        "plugin_mod_hooks_module",
        "审计检查插件 hooks 模块；不推断其内部实现",
    ),
    (
        new_id,
        "integrates_with",
        "doc_mod_engine_create_namespace_event",
        "校验输出纳入该 hook 添加、扣留或替换的 `$` 名词",
    ),
]

for source_id, relation, target_id, note in planned_relations:
    key = (source_id, relation, target_id)
    if key in relations:
        continue
    source_label = instances[source_id]["label"] if source_id in instances else source_id
    target_label = instances[target_id]["label"]
    ontology["relations"].append(
        {
            "source_id": source_id,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": note,
        }
    )

with ONTOLOGY.open("w", encoding="utf-8") as f:
    json.dump(ontology, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(
    "added",
    new_id,
    "instances",
    len(ontology["instances"]),
    "relations",
    len(ontology["relations"]),
)
