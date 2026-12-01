#!/usr/bin/env python3
"""Phase 35 round 211: add verified gateway device-grant brute-force boundary."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data.get("instances", [])}
relations = {
    (r["source_id"], r["relation"], r["target_id"]): r
    for r in data.get("relations", [])
}

new_instance = {
    "id": "security_gateway_device_user_code_brute_force_resistance",
    "class": "SecurityBoundary",
    "label": "Gateway device-grant user-code brute-force resistance: code entropy, expiry and per-IP sign-in rate limit",
    "license_status": "official-public-docs-derived",
    "permissions": (
        "Public documentation boundary. Record only the published device-grant entropy, expiry and "
        "per-IP rate-limit scope; do not model IdP internals, credential issuance, secret storage, or bypass procedures."
    ),
    "summary": (
        "Official Claude apps gateway deployment documentation: the RFC 8628 device-grant user code is an "
        "8-character code from a 20-character alphabet (20^8 combinations) and expires after 10 minutes. "
        "The gateway applies per-IP rate limits to device-grant endpoints; the limits cover the sign-in flow "
        "only, not inference. This entry records the public brute-force resistance boundary alongside the "
        "existing gateway service and PostgreSQL device-grant/rate-limit store."
    ),
    "sources": [
        "https://code.claude.com/docs/en/claude-apps-gateway-deploy"
    ],
    "attributes": {
        "origin": "official-public-docs",
        "concept": "gateway-device-user-code-brute-force-resistance",
        "protocol": "RFC 8628 device grant",
        "user_code_length": 8,
        "user_code_alphabet_size": 20,
        "user_code_combinations": "20^8",
        "user_code_ttl_minutes": 10,
        "rate_limit_scope": "per-IP device-grant endpoints; sign-in flow only, not inference",
        "page": "claude-apps-gateway-deploy",
    },
}

anchor_relations = [
    {
        "source_id": new_instance["id"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "cli_cmd_gateway",
        "target_label": instances["cli_cmd_gateway"]["label"],
        "source_label": new_instance["label"],
        "channel_or_note": "Anchored to the self-hosted Claude apps gateway service; the boundary applies to its device-grant sign-in flow.",
    },
    {
        "source_id": new_instance["id"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_gateway_required_postgres_store",
        "target_label": instances["doc_gateway_required_postgres_store"]["label"],
        "source_label": new_instance["label"],
        "channel_or_note": "Device grants and sign-in rate-limit counters persist in the required gateway PostgreSQL store.",
    },
    {
        "source_id": new_instance["id"],
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "boundary_permission_sandbox",
        "target_label": instances["boundary_permission_sandbox"]["label"],
        "source_label": new_instance["label"],
        "channel_or_note": "The authentication flow remains inside the existing permission/sandbox boundary; this entry does not relax gateway trust.",
    },
]

added_instances = 0
added_relations = 0

if new_instance["id"] not in instances and not any(
    i.get("label") == new_instance["label"] for i in instances.values()
):
    instances[new_instance["id"]] = new_instance
    added_instances += 1

for rel in anchor_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key not in relations:
        relations[key] = rel
        added_relations += 1

class_key = (f"class:{new_instance['class']}", "instance_of", new_instance["id"])
if class_key not in relations:
    relations[class_key] = {
        "source_id": f"class:{new_instance['class']}",
        "relation": "instance_of",
        "relation_label": "归类为",
        "target_id": new_instance["id"],
        "target_label": new_instance["label"],
        "source_label": new_instance["class"],
        "channel_or_note": "",
    }
    added_relations += 1

data["instances"] = list(instances.values())
data["relations"] = list(relations.values())
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data.get('boundaries', []))}")
