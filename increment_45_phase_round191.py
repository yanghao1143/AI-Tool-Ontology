#!/usr/bin/env python3
"""Phase 45 round 191: add terminal-title env switch and host-owned config exclusion boundary."""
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
    "https://code.claude.com/docs/en/env-vars",
]

anchors = [
    "surface_terminal",
    "session_title_gen",
    "doc_terminal_os7501_session_status_protocol",
    "settings_precedence",
    "doc_cross_session_inbox_socket",
    "doc_cross_session_inbox_token_boundary",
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
        "id": "env_disable_terminal_title",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_TERMINAL_TITLE 关闭对话上下文驱动的终端标题自动更新",
        "license_status": "official-doc-derived",
        "summary": "官方 settings-reference 与 env-vars：置 1 后停止基于会话上下文自动更新终端标题；同时跳过后台小/快模型生成会话标题的请求，并关闭发往终端的会话状态报告。该变量作用于终端标题与状态报告行为，不改变会话重命名后的终端标签标题开关。条目只记录公开行为边界，不收录标题生成内部模型调度细节。",
        "sources": SOURCES,
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "settings-reference interface and terminal; env-vars terminal title",
            "variable": "CLAUDE_CODE_DISABLE_TERMINAL_TITLE",
            "disabled_effects": [
                "automatic conversation-context terminal title update",
                "background small/fast-model session title request",
                "terminal session status report",
            ],
        },
    },
    {
        "id": "boundary_host_identity_vars_ignored_in_config_files",
        "class": "SecurityBoundary",
        "label": "宿主拥有或由 Claude Code 导出的身份变量在各类配置文件中被忽略",
        "license_status": "official-doc-derived",
        "summary": "官方 settings-reference：宿主环境拥有的 CLAUDE_CODE_REMOTE、CLAUDE_CODE_ACCOUNT_UUID，以及 Claude Code 自行导出的 CLAUDE_CODE_MESSAGING_SOCKET、CLAUDE_CODE_MESSAGING_TOKEN，不能由配置文件覆盖；这些身份变量在每一类设置文件中都被忽略。忽略 socket 变量要求 v2.1.224 或更高版本，忽略 token 变量要求 v2.1.228 或更高版本。条目只记录配置来源排除边界与版本下限，不收录变量内部取值或连接鉴权算法。",
        "sources": SOURCES,
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "settings-reference variables Claude Code ignores in env",
            "ignored_variables": [
                "CLAUDE_CODE_REMOTE",
                "CLAUDE_CODE_ACCOUNT_UUID",
                "CLAUDE_CODE_MESSAGING_SOCKET",
                "CLAUDE_CODE_MESSAGING_TOKEN",
            ],
            "version_floor": {
                "socket_ignore": "2.1.224",
                "token_ignore": "2.1.228",
            },
        },
    },
]

planned = [
    ("class:Capability", "instance_of", "env_disable_terminal_title"),
    ("env_disable_terminal_title", "integrates_with", "surface_terminal"),
    ("env_disable_terminal_title", "integrates_with", "session_title_gen"),
    ("env_disable_terminal_title", "integrates_with", "doc_terminal_os7501_session_status_protocol"),
    ("class:SecurityBoundary", "instance_of", "boundary_host_identity_vars_ignored_in_config_files"),
    ("boundary_host_identity_vars_ignored_in_config_files", "integrates_with", "settings_precedence"),
    ("boundary_host_identity_vars_ignored_in_config_files", "integrates_with", "doc_cross_session_inbox_socket"),
    ("boundary_host_identity_vars_ignored_in_config_files", "constrained_by", "doc_cross_session_inbox_token_boundary"),
]

by_id = {i["id"]: i for i in instances}
added_inst = 0
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        continue
    instances.append(inst)
    by_id[inst["id"]] = inst
    added_inst += 1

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
        "channel_or_note": "official Claude Code settings-reference and env-vars documentation",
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
