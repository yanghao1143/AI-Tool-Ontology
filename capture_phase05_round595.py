#!/usr/bin/env python3
"""05-minute phase round595: increment 4 changelog 2.1.335 anchors into ABox (dedup-safe)."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTO = BASE / "claude_code_ontology.json"
CHANGELOG_URL = "https://code.claude.com/docs/en/changelog"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

data = json.loads(ONTO.read_text(encoding="utf-8"))
inst = data["instances"]
rels = data["relations"]
existing_ids = {i["id"] for i in inst}
existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in rels}

new_instances = [
    {
        "id": "fix_335_code_display_template_literal_inline_code_formatting",
        "class": "Surface",
        "label": "代码显示：CSS 模板字面量 `${` 前断行、反引号前 `~` 致行内代码格式丢失或变链接已修复",
        "license_status": "official-public-changelog-entry",
        "summary": "2.1.335 Fixed：修复代码显示两处渲染问题：部分 CSS 模板字面量中 `${` 前语法高亮把行断开；反引号前紧邻 `~` 时行内代码丢失格式或变成链接。属既有终端回复代码渲染的界面修正细化。",
        "sources": [CHANGELOG_URL],
        "attributes": {"origin": "changelog-2.1.335", "concept": "changed-or-fixed-bullet", "ingestion_phase": "05-minute cron round595"},
        "fetched_at": NOW,
    },
    {
        "id": "fix_335_macos_sandbox_nice5_zsh_background_job_permission",
        "class": "SecurityBoundary",
        "label": "macOS 沙箱中 zsh 后台任务不再逐个打印 nice(5) operation not permitted",
        "license_status": "official-public-changelog-entry",
        "summary": "2.1.335 Fixed：macOS 沙箱内一条 zsh 命令的每个后台作业不再打印 “nice(5) failed: operation not permitted”。属既有沙箱资源限制与后台进程错误提示的边界修正细化。",
        "sources": [CHANGELOG_URL],
        "attributes": {"origin": "changelog-2.1.335", "concept": "changed-or-fixed-bullet", "ingestion_phase": "05-minute cron round595"},
        "fetched_at": NOW,
    },
    {
        "id": "fix_335_remote_control_waiting_input_mcp_form_link_after_stop",
        "class": "Session",
        "label": "Remote Control：Stop 后 MCP 表单未关闭或 MCP 链接已接受时不再误报等待输入",
        "license_status": "official-public-changelog-entry",
        "summary": "2.1.335 Fixed：Remote Control 会话在 Stop 留下未关闭的 MCP 表单、或已接受 MCP 链接后，不再显示等待输入状态。属既有 Remote Control 会话状态与 MCP 交互的修正细化。",
        "sources": [CHANGELOG_URL],
        "attributes": {"origin": "changelog-2.1.335", "concept": "changed-or-fixed-bullet", "ingestion_phase": "05-minute cron round595"},
        "fetched_at": NOW,
    },
    {
        "id": "fix_335_managed_settings_approval_dialog_plugin_only_enable",
        "class": "Plugin",
        "label": "组织仅启用插件时托管设置审批对话框不再弹出",
        "license_status": "official-public-changelog-entry",
        "summary": "2.1.335 Changed：当组织仅启用一个插件时，托管设置审批对话框停止显示。属既有插件托管开关与审批提示行为的修正细化。",
        "sources": [CHANGELOG_URL],
        "attributes": {"origin": "changelog-2.1.335", "concept": "changed-or-fixed-bullet", "ingestion_phase": "05-minute cron round595"},
        "fetched_at": NOW,
    },
]

# parent edges: (instance_id, relation, target_id, note)
parent_edges = [
    ("fix_335_code_display_template_literal_inline_code_formatting", "exposes_surface", "surface_terminal_cli", "2.1.335 changelog; terminal reply code rendering"),
    ("fix_335_macos_sandbox_nice5_zsh_background_job_permission", "constrained_by", "perm_workspace_trust", "2.1.335 changelog; macOS sandbox background job resource limit"),
    ("fix_335_remote_control_waiting_input_mcp_form_link_after_stop", "connects_via", "chan_remote_control", "2.1.335 changelog; Remote Control session MCP form/link state"),
    ("fix_335_managed_settings_approval_dialog_plugin_only_enable", "integrates_with", "plugin_marketplace", "2.1.335 changelog; managed plugin approval dialog"),
]

rel_label = {r["relation"]: r["relation_label"] for r in rels}
added_inst, added_rel = 0, 0

for inst_obj in new_instances:
    if inst_obj["id"] in existing_ids:
        continue
    inst.append(inst_obj)
    existing_ids.add(inst_obj["id"])
    added_inst += 1
    # instance_of edge
    key = ("class:" + inst_obj["class"], "instance_of", inst_obj["id"])
    if key not in existing_rel:
        rels.append({
            "source_id": "class:" + inst_obj["class"],
            "source_label": "class:" + inst_obj["class"],
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": inst_obj["id"],
            "target_label": inst_obj["label"],
            "channel_or_note": "",
        })
        existing_rel.add(key)
        added_rel += 1

for src, rel, tgt, note in parent_edges:
    key = (src, rel, tgt)
    if key in existing_rel:
        continue
    src_label = next(i["label"] for i in inst if i["id"] == src)
    tgt_label = next(i["label"] for i in inst if i["id"] == tgt)
    rels.append({
        "source_id": src,
        "source_label": src_label,
        "relation": rel,
        "relation_label": rel_label.get(rel, rel),
        "target_id": tgt,
        "target_label": tgt_label,
        "channel_or_note": note,
    })
    existing_rel.add(key)
    added_rel += 1

ONTO.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel} total_instances={len(inst)} total_relations={len(rels)}")
