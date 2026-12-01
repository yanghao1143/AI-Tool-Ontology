#!/usr/bin/env python3
"""Phase 10 round 205: add verified Slack routing-mode and Foundry RBAC boundary."""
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

new_instances = [
    {
        "id": "doc_slack_routing_mode_code_only_code_chat",
        "class": "Capability",
        "label": "Slack Routing Mode: Code only and Code + Chat mention routing",
        "license_status": "official-public-docs-derived",
        "permissions": "Slack mention routing configuration only; it does not grant repository access or replace approval policy.",
        "summary": (
            "Official Slack page Routing Mode: Code only routes every @mention to a Claude Code session; "
            "Code + Chat analyzes each message and routes coding tasks to Claude Code while other requests go to Claude Chat. "
            "If Chat answered but a coding session was intended, the Switch to code repo… action selects a repository and "
            "starts a Claude Code session with the original message. The entry records documented routing behavior, not "
            "Slack app internals, repository permissions, or approval policy."
        ),
        "sources": ["https://code.claude.com/docs/en/slack"],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "slack-routing-mode",
            "page": "slack",
            "modes": ["Code only", "Code + Chat"],
        },
    },
    {
        "id": "doc_foundry_rbac_entra_roles_boundary",
        "class": "PermissionBoundary",
        "label": "Microsoft Foundry RBAC Entra roles: Foundry User / Cognitive Services User (formerly Azure AI User)",
        "license_status": "official-public-docs-derived",
        "permissions": "Azure RBAC role assignment boundary for Entra ID or Entra-issued bearer-token identities; group mappings and token internals are not modeled.",
        "summary": (
            "Official Microsoft Foundry page: an identity authenticated with Microsoft Entra ID or an Entra-issued bearer "
            "token must have the Foundry User or Cognitive Services User role on the Foundry resource. The role may still "
            "appear under its previous name, Azure AI User; custom roles are available when the built-in roles do not meet "
            "requirements. The entry records this documented Azure RBAC requirement only, not role permission internals, "
            "group membership, or token issuance details."
        ),
        "sources": ["https://code.claude.com/docs/en/azure-ai-foundry"],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "foundry-rbac-entra-roles",
            "page": "azure-ai-foundry",
            "roles": ["Foundry User", "Cognitive Services User", "Azure AI User (previous name)"],
        },
    },
]

new_relations = [
    {
        "source_id": "doc_slack_routing_mode_code_only_code_chat",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "chan_claude_slack",
        "target_label": "Claude in Slack：频道/线程 @Claude 触发云会话",
        "source_label": "Slack Routing Mode: Code only and Code + Chat mention routing",
        "channel_or_note": "Official Slack routing-mode setting anchored to existing Slack channel.",
    },
    {
        "source_id": "doc_foundry_rbac_entra_roles_boundary",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_deployment_microsoft_foundry_azure",
        "target_label": "Microsoft Foundry: Azure-native deployment with Microsoft Entra ID, Azure Cost Management, RBAC and Azure Monitor",
        "source_label": "Microsoft Foundry RBAC Entra roles: Foundry User / Cognitive Services User (formerly Azure AI User)",
        "channel_or_note": "Documented Foundry Azure RBAC role requirement anchored to existing Foundry deployment instance.",
    },
]

added_instances = 0
added_relations = 0
for inst in new_instances:
    if inst["id"] in instances:
        continue
    # Name-level dedupe guard: skip if an existing label already matches this concept.
    if any(i.get("label") == inst["label"] for i in instances.values()):
        continue
    instances[inst["id"]] = inst
    added_instances += 1

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in relations:
        continue
    relations[key] = rel
    added_relations += 1

# Class membership edges.
for inst in new_instances:
    key = (f"class:{inst['class']}", "instance_of", inst["id"])
    if key not in relations:
        relations[key] = {
            "source_id": f"class:{inst['class']}",
            "relation": "instance_of",
            "relation_label": "归类为",
            "target_id": inst["id"],
            "target_label": inst["label"],
            "source_label": inst["class"],
            "channel_or_note": "",
        }
        added_relations += 1

data["instances"] = list(instances.values())
data["relations"] = list(relations.values())
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data.get('boundaries', []))}")
