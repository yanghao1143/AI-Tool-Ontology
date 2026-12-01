#!/usr/bin/env python3
"""Phase 05 round 200: add verified Agent SDK hook matcher and compact-boundary metadata records."""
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

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SOURCES = [
    "https://code.claude.com/docs/en/agent-sdk/user-input",
    "https://code.claude.com/docs/en/agent-sdk/skills",
    "https://code.claude.com/docs/en/agent-sdk/streaming-output",
]

anchors = [
    "agent_sdk_python",
    "agent_sdk_typescript",
    "doc_sdk_python_hook_context",
    "doc_sdk_python_permission_result_allow",
    "doc_sdk_python_permission_result_deny",
    "doc_sdk_compact_boundary_message_type",
]
by_id = {i["id"]: i for i in instances}
missing = [a for a in anchors if a not in by_id]
if missing:
    raise SystemExit(f"missing relation anchors: {missing}")

REL_LABELS = {
    "instance_of": "是实例",
    "integrates_with": "集成",
    "exposes": "暴露能力",
}

new_instances = [
    {
        "id": "doc_sdk_hook_matcher",
        "class": "AgentSDK",
        "label": "HookMatcher: Agent SDK hook matcher binding a matching rule to registered hook callbacks",
        "license_status": "official-doc-derived",
        "summary": "官方 Agent SDK user-input 与 skills 文档：HookMatcher 把 matcher 匹配规则与一组已注册 hook 回调绑定，供 Python 与 TypeScript SDK 的公开钩子类型契约使用。条目只记录公开类型结构与用途边界，不收录内部 hook 调度实现、匹配算法或未公开事件载荷。",
        "sources": SOURCES,
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "agent-sdk/user-input and agent-sdk/skills hook configuration",
            "python_type": "HookMatcher",
            "typescript_type": "HookMatcher",
            "fields": ["matcher", "hooks"],
        },
    },
    {
        "id": "doc_sdk_compact_boundary_metadata",
        "class": "AgentSDK",
        "label": "compact_metadata: compaction metadata attached to a compact_boundary system message (pre_tokens, trigger)",
        "license_status": "official-doc-derived",
        "summary": "官方 Agent SDK streaming-output / skills 文档：compact_boundary 系统消息携带 compact_metadata 记录历史压缩元数据，公开字段为压缩前 token 数 pre_tokens 与压缩触发来源 trigger。条目记录消息附属元数据字段，不建模内部压缩算法、上下文裁剪策略或持久化存储实现。",
        "sources": SOURCES,
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "agent-sdk compact_boundary system message metadata",
            "message_subtype": "compact_boundary",
            "fields": ["pre_tokens", "trigger"],
        },
    },
]

planned = [
    ("class:AgentSDK", "instance_of", "doc_sdk_hook_matcher"),
    ("agent_sdk_python", "exposes", "doc_sdk_hook_matcher"),
    ("agent_sdk_typescript", "integrates_with", "doc_sdk_hook_matcher"),
    ("doc_sdk_hook_matcher", "integrates_with", "doc_sdk_python_hook_context"),
    ("doc_sdk_hook_matcher", "integrates_with", "doc_sdk_python_permission_result_allow"),
    ("doc_sdk_hook_matcher", "integrates_with", "doc_sdk_python_permission_result_deny"),
    ("class:AgentSDK", "instance_of", "doc_sdk_compact_boundary_metadata"),
    ("agent_sdk_python", "exposes", "doc_sdk_compact_boundary_metadata"),
    ("agent_sdk_typescript", "integrates_with", "doc_sdk_compact_boundary_metadata"),
    ("doc_sdk_compact_boundary_metadata", "integrates_with", "doc_sdk_compact_boundary_message_type"),
]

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
    if tgt not in by_id:
        raise SystemExit(f"dangling target endpoint in {triple}")
    relations.append(
        {
            "source_id": src,
            "source_label": src if src.startswith("class:") else by_id[src]["label"],
            "relation": rel,
            "relation_label": REL_LABELS[rel],
            "target_id": tgt,
            "target_label": by_id[tgt]["label"],
            "channel_or_note": "official Claude Code Agent SDK public documentation",
        }
    )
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
