#!/usr/bin/env python3
"""Phase 05 round 95: add confirmed-missing VS Code changelog entries.

Re-reads the on-disk ontology before merging; skips IDs and triples already present.
Temporary script: excluded from the formal ontology commit.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in data["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

new_instances = [
    {
        "id": "entry_2_1_331_vscode_diff_tabs_order_later_edit_cancels_earlier",
        "class": "Surface",
        "label": "VS Code diff tabs: approval-waiting subagent tabs keep order; later edit no longer cancels an earlier one",
        "license_status": "official-public-documentation-entry",
        "permissions": "公开 changelog 条目；仅记录界面行为与边界，不代表开放源码或服务条款授权。",
        "summary": "2.1.331 changelog 修复：多个子代理等待审批时，diff 标签页不再乱序；同一文件的后续编辑不再取消更早的待处理编辑。边界：仅 VS Code 扩展界面标签页与编辑队列行为，不改变审批权限规则或子代理通信协议。",
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "changelog",
            "changelog_version": "2.1.331",
            "channel": "official changelog",
        },
    },
    {
        "id": "entry_2_1_331_vscode_helper_process_per_tab_no_browser",
        "class": "Surface",
        "label": "VS Code: @-mention helper process no longer lingers per tab when no browser is connected",
        "license_status": "official-public-documentation-entry",
        "permissions": "公开 changelog 条目；仅记录界面进程生命周期行为，不代表开放源码或服务条款授权。",
        "summary": "2.1.331 changelog 修复：无浏览器连接时，每个标签页不再残留一个 @-mention 辅助进程；Claude in Chrome 服务不可达的例外情形除外。边界：属于编辑器辅助进程生命周期修复，不涉及权限审批、模型调用或会话状态。",
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "changelog",
            "changelog_version": "2.1.331",
            "channel": "official changelog",
        },
    },
]

anchor = "surface_vscode"
new_relations = []
for inst in new_instances:
    triple = (inst["id"], "exposes", anchor)
    if inst["id"] in existing_ids:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    if triple in existing_triples:
        raise SystemExit(f"duplicate triple: {triple}")
    new_relations.append(
        {
            "source_id": inst["id"],
            "source_label": inst["label"],
            "relation": "exposes",
            "relation_label": "暴露于界面",
            "target_id": anchor,
            "target_label": "VS Code / Cursor 扩展",
            "channel_or_note": "official changelog 2.1.331; VS Code extension surface",
        }
    )

data["instances"].extend(new_instances)
data["relations"].extend(new_relations)
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added {len(new_instances)} instances, {len(new_relations)} relations")
print(f"on-disk totals: {len(data['instances'])} instances, {len(data['relations'])} relations, {len(data['boundaries'])} boundaries")
