#!/usr/bin/env python3
"""Phase 05 round 251: add verified gateway configuration sections absent from ABox."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/claude-apps-gateway-config.md"

with ONTOLOGY.open(encoding="utf-8") as f:
    data = json.load(f)

instances = {x["id"]: x for x in data["instances"]}
relations = {
    (r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]
}

new_instances = [
    {
        "id": "doc_gateway_optional_login_notice_config",
        "class": "Capability",
        "label": "Gateway optional login_notice sign-in notice configuration section",
        "license_status": "official-public-docs-derived",
        "summary": "The optional login_notice string appears to developers when they sign in to the self-hosted Claude apps gateway. Anyone who can reach the gateway can read it; it is a sign-in notice or presentation setting, not an authentication or authorization rule.",
        "sources": [SOURCE],
        "attributes": {
            "topic": "claude-apps-gateway",
            "section": "login_notice",
            "boundary_note": "The notice is readable by reachers of the gateway; it does not grant identity, permissions, or spend-limit exemptions.",
        },
    },
    {
        "id": "doc_gateway_optional_enforcement_fail_open_closed",
        "class": "PermissionBoundary",
        "label": "Gateway optional enforcement section configures spend-limit fail-open or fail-closed behavior",
        "license_status": "official-public-docs-derived",
        "summary": "The optional enforcement section governs spend-limit enforcement failure behavior: fail-open or fail-closed. It bounds how gateway spend limits behave on enforcement-related errors; it does not by itself define model routing, pricing, or session policy.",
        "sources": [SOURCE],
        "attributes": {
            "topic": "claude-apps-gateway",
            "section": "enforcement",
            "boundary_note": "Failure-mode configuration belongs to gateway spend-limit enforcement; model selection and upstream routing remain separate gateway sections.",
        },
    },
]

new_relations = [
    {
        "source_id": "cli_cmd_gateway",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_gateway_optional_login_notice_config",
        "target_label": new_instances[0]["label"],
        "source_label": "claude gateway 自托管 Claude apps 网关服务",
        "channel_or_note": "Optional sign-in notice section mounted on the self-hosted Claude apps gateway.",
    },
    {
        "source_id": "cli_cmd_gateway",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_gateway_optional_enforcement_fail_open_closed",
        "target_label": new_instances[1]["label"],
        "source_label": "claude gateway 自托管 Claude apps 网关服务",
        "channel_or_note": "Optional spend-limit enforcement failure-behavior section mounted on the self-hosted Claude apps gateway.",
    },
]

added_instances = 0
added_relations = 0
for inst in new_instances:
    if inst["id"] in instances:
        continue
    if any(x["label"] == inst["label"] for x in instances.values()):
        continue
    instances[inst["id"]] = inst
    added_instances += 1

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in relations:
        continue
    relations[key] = rel
    added_relations += 1

data["instances"] = list(instances.values())
data["relations"] = list(relations.values())

with ONTOLOGY.open("w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"added_instances={added_instances}")
print(f"added_relations={added_relations}")
print(f"instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
