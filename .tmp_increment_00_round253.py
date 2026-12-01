#!/usr/bin/env python3
"""Round 253 phase 00: merge verified VS Code session-group menu ordering entry."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {item["id"]: item for item in data["instances"]}
relations = data["relations"]
relation_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

instance_id = "entry_2_1_330_vscode_session_group_move_up_down_menu"
target_group = "doc_vscode_session_group_rightclick_one_group"
target_surface = "surface_vscode"

if instance_id in instances:
    raise SystemExit(f"duplicate instance: {instance_id}")
if target_group not in instances or target_surface not in instances:
    raise SystemExit("mount target instance missing")

instance = {
    "id": instance_id,
    "class": "Surface",
    "label": "VS Code 会话分组菜单 Move Up / Move Down 排序命令",
    "license_status": "official-public-docs-derived",
    "summary": "2.1.330 在 VS Code 会话分组菜单新增 Move up 与 Move down，用于调整分组排列顺序；命令只改变分组显示顺序，不改变会话成员归属、权限或后台进程。",
    "sources": [
        "https://code.claude.com/docs/en/changelog#2-1-330",
    ],
    "attributes": {
        "release_version": "2.1.330",
        "upstream_issue": "anthropics/claude-code#98654",
        "surface": "VS Code",
        "action_scope": "session-group menu ordering",
    },
}

new_relations = [
    {
        "source_id": "class:Surface",
        "source_label": "Surface",
        "relation": "instance_of",
        "relation_label": "归类为",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "归类到受控 TBox 的 Surface 交互形态类",
    },
    {
        "source_id": instance_id,
        "source_label": instance["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": target_surface,
        "target_label": instances[target_surface]["label"],
        "channel_or_note": "VS Code 扩展会话列表中的分组菜单命令",
    },
    {
        "source_id": instance_id,
        "source_label": instance["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": target_group,
        "target_label": instances[target_group]["label"],
        "channel_or_note": "挂接到既有会话分组交互；排序不改变会话分组成员归属",
    },
]

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in relation_keys:
        raise SystemExit(f"duplicate relation: {key}")
    relations.append(rel)
    relation_keys.add(key)

data["instances"].append(instance)
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added {instance_id}; relations={len(relations)} instances={len(data['instances'])}")
