#!/usr/bin/env python3
"""Phase 35 round 259: add verified /insights usage-pattern report entry."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
TBOX = ROOT / "tbox_definition.json"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
tbox = json.loads(TBOX.read_text(encoding="utf-8"))

instance_id = "cmd_insights_usage_pattern_report"
target_parent = "doc_costs_usage_command_organization_management"

existing_ids = {item["id"] for item in ontology["instances"]}
existing_rel = {
    (rel["source_id"], rel["relation"], rel["target_id"])
    for rel in ontology["relations"]
}

if instance_id in existing_ids:
    raise SystemExit(f"duplicate instance: {instance_id}")
if target_parent not in existing_ids:
    raise SystemExit(f"missing relation anchor: {target_parent}")

class_ids = {item["id"] for item in tbox["classes"]}
relation_ids = {item["id"] for item in tbox["relation_types"]}
if "Capability" not in class_ids:
    raise SystemExit("missing TBox class Capability")
if "integrates_with" not in relation_ids:
    raise SystemExit("missing TBox relation integrates_with")

instance = {
    "id": instance_id,
    "class": "Capability",
    "label": "/insights usage-pattern HTML report",
    "license_status": "official-document-derived-entry",
    "permissions": "报告只覆盖本机近期会话历史；不是账单凭证。云端会话不可用；其他设备与 claude.ai 会话不纳入本次本机分析。",
    "summary": "/insights analyzes up to 200 previously unseen local sessions and writes an HTML report covering projects, friction points and effective Claude Code usage suggestions. The latest report is saved to ~/.claude/usage-data/report.html with timestamped copies; retention follows cleanupPeriodDays, default 30 days. Analysis uses the same provider and account as regular sessions and counts against plan or API usage.",
    "sources": [
        "https://code.claude.com/docs/en/costs",
        "https://code.claude.com/docs/en/commands",
    ],
    "attributes": {
        "provenance_timestamp": "2026-11-30T13:35:00+08:00",
        "command": "/insights",
        "report_path": "~/.claude/usage-data/report.html",
        "report_scope": "recent sessions on this machine; other-device and claude.ai sessions excluded",
        "retention": "cleanupPeriodDays schedule; 30 days by default",
        "availability": "not available in cloud sessions",
    },
}

relations = [
    {
        "source_id": "class:Capability",
        "source_label": "class:Capability",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "",
    },
    {
        "source_id": instance_id,
        "source_label": instance["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": target_parent,
        "target_label": next(
            item["label"] for item in ontology["instances"] if item["id"] == target_parent
        ),
        "channel_or_note": "/insights report is part of the official usage and cost-management documentation workflow.",
    },
]

for rel in relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_rel:
        raise SystemExit(f"duplicate relation: {key}")

ontology["instances"].append(instance)
ontology["relations"].extend(relations)

ONTOLOGY.write_text(
    json.dumps(ontology, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
print(f"added instance={instance_id} relations={len(relations)}")
print(f"totals instances={len(ontology['instances'])} relations={len(ontology['relations'])} boundaries={len(ontology['boundaries'])}")
