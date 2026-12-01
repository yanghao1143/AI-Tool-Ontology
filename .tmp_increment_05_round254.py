#!/usr/bin/env python3
"""Phase 05 round 254: add verified gateway spend-limit documentation gaps."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/claude-apps-gateway-spend-limits"

with ONTOLOGY.open(encoding="utf-8") as f:
    data = json.load(f)

instances = {x["id"]: x for x in data["instances"]}
relations = {
    (r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]
}

new_instances = [
    {
        "id": "doc_gateway_spend_limit_client_usage_warnings",
        "class": "Capability",
        "label": "Gateway spend-limit client warnings: 75%/95% notice, /usage bar and status-line cap input",
        "license_status": "official-documentation-entry",
        "summary": "The gateway reports approaching caps to Claude Code after utilization passes 75% and again past 95% of the most-consumed cap. The /usage bar and status-line input expose the cap, period, reset time and estimated spend; the gateway strips upstream provider shared-quota headers and forwards only the developer's own cap headers. Displayed spend is the gateway estimate used for enforcement, not a provider invoice; dollar amounts are fetched through a separate gateway request even when nonessential traffic is disabled.",
        "sources": [SOURCE],
        "attributes": {
            "topic": "claude-apps-gateway",
            "section": "Usage warnings in Claude Code",
            "boundary_note": "Client warnings describe gateway-enforced estimates and per-developer caps; they do not represent upstream shared quota or provider billing records.",
        },
    },
    {
        "id": "doc_gateway_spend_limit_count_tokens_free_boundary",
        "class": "PermissionBoundary",
        "label": "Gateway spend-limit exemption: /v1/messages/count_tokens is free and never blocked",
        "license_status": "official-documentation-entry",
        "summary": "Spend-limit enforcement applies to /v1/messages inference requests. The gateway never blocks /v1/messages/count_tokens because token counting is free. This exemption covers token-count requests only; it does not authorize uncapped inference, metering bypass, or reuse of a count-token response as a billed inference result.",
        "sources": [SOURCE],
        "attributes": {
            "topic": "claude-apps-gateway",
            "section": "How enforcement works",
            "boundary_note": "Count-token exemption is an endpoint-specific billing boundary, not a permission to skip inference caps.",
        },
    },
    {
        "id": "doc_gateway_spend_limit_effective_audit_admin_endpoints",
        "class": "Capability",
        "label": "Gateway spend-limit /effective and /audit admin endpoints with principal, trail and pagination views",
        "license_status": "official-documentation-entry",
        "summary": "GET /v1/organizations/spend_limits/effective returns the resolved cap, period-to-date spend and actor for each principal and period; its groups array is a gateway extension showing last-seen IdP groups. GET /v1/organizations/spend_limits/audit returns the newest-first mutation trail with before/after snapshots. List and effective views use limit, after_id/before_id or opaque next_page cursors; /audit pages by after_id. These endpoints expose administrative cap state and change history, not inference authorization.",
        "sources": [SOURCE],
        "attributes": {
            "topic": "claude-apps-gateway",
            "section": "Admin API reference, /effective, /audit, Pagination",
            "boundary_note": "Admin read endpoints expose resolved caps, spend and audit trail; access remains governed by gateway Admin API authentication and group membership.",
        },
    },
    {
        "id": "doc_gateway_spend_limit_identity_retention_pii_boundary",
        "class": "SecurityBoundary",
        "label": "Gateway spend-limit retention: counters, caps, audit trail and principal PII lifecycle",
        "license_status": "official-documentation-entry",
        "summary": "The gateway retains per-principal period counters in spend, configured caps in spend_limits, before/after mutations in admin_audit, and last-seen email, display name and IdP groups in principal_emails. Retention follows admin.spend_retention_months (default 13), admin.audit_retention_days (default 365) and admin.identity_retention_days since last activity (default 90). principal_emails is the PII table and can be deleted directly for offboarding or a data-subject request; spend and audit rows reference only the pseudonymous OIDC sub and age out on their own windows. This gateway-side lifecycle does not replace provider billing records or external deletion obligations.",
        "sources": [SOURCE],
        "attributes": {
            "topic": "claude-apps-gateway",
            "section": "Data lifecycle",
            "boundary_note": "PII retention and deletion are gateway-local controls; provider billing records and enterprise data-governance obligations remain separate.",
        },
    },
]

gateway_label = "claude gateway 自托管 Claude apps 网关服务"
admin_api_id = "doc_gateway_spend_limit_admin_api"
admin_api_label = instances[admin_api_id]["label"]

new_relations = []
for inst in new_instances:
    new_relations.append(
        {
            "source_id": f"class:{inst['class']}",
            "source_label": f"class:{inst['class']}",
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": inst["id"],
            "target_label": inst["label"],
            "channel_or_note": "",
        }
    )
    new_relations.append(
        {
            "source_id": "cli_cmd_gateway",
            "source_label": gateway_label,
            "relation": "integrates_with",
            "relation_label": "集成",
            "target_id": inst["id"],
            "target_label": inst["label"],
            "channel_or_note": "Gateway spend-limit documentation concept mounted on the self-hosted Claude apps gateway.",
        }
    )

# Mount administrative read and retention concepts to the existing spend Admin API node.
new_relations.extend(
    [
        {
            "source_id": admin_api_id,
            "source_label": admin_api_label,
            "relation": "integrates_with",
            "relation_label": "集成",
            "target_id": "doc_gateway_spend_limit_client_usage_warnings",
            "target_label": new_instances[0]["label"],
            "channel_or_note": "Client cap warnings and status-line display are served beside the spend-limit Admin API enforcement surface.",
        },
        {
            "source_id": admin_api_id,
            "source_label": admin_api_label,
            "relation": "integrates_with",
            "relation_label": "集成",
            "target_id": "doc_gateway_spend_limit_effective_audit_admin_endpoints",
            "target_label": new_instances[2]["label"],
            "channel_or_note": "Effective-cap and audit read endpoints extend the spend-limit Admin API surface.",
        },
        {
            "source_id": "doc_gateway_spend_limit_identity_retention_pii_boundary",
            "source_label": new_instances[3]["label"],
            "relation": "constrained_by",
            "relation_label": "受边界约束",
            "target_id": admin_api_id,
            "target_label": admin_api_label,
            "channel_or_note": "Spend and identity retention lifecycle bounds the data retained through the gateway spend-limit Admin API.",
        },
    ]
)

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
