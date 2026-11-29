#!/usr/bin/env python3
"""30-minute phase: add verified official enterprise deployment concepts absent from the ontology."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DEPLOY = "https://code.claude.com/docs/en/third-party-integrations"

NEW = [
    {
        "id": "doc_deployment_claude_for_teams",
        "class": "Product",
        "label": "Claude for Teams: self-service team deployment with collaboration, SSO, billing and server-managed settings",
        "summary": "Official deployment option: Claude for Teams is self-service and targets smaller teams that start quickly. Members share one subscription for Claude Code and Claude on the web, centralized billing and no infrastructure setup; the option includes collaboration features, admin tools, SSO, billing management and server-managed settings for organization-wide Claude Code configuration. This records the public product deployment boundary; it does not expose internal account provisioning, billing internals or SSO implementation.",
        "sources": [DEPLOY],
        "anchor": "settings_managed_non_editable_source",
        "relation": "integrates_with",
        "note": "Teams deployment hangs on the existing managed-settings deployment-source boundary anchor; server-managed settings are recorded as an organization-wide configuration surface.",
        "attributes": {
            "area": "enterprise-deployment",
            "best_for": "smaller teams needing quick self-service onboarding",
            "included": ["collaboration features", "admin tools", "SSO", "billing management", "server-managed settings"],
        },
    },
    {
        "id": "doc_deployment_claude_for_enterprise",
        "class": "Product",
        "label": "Claude for Enterprise: domain capture, role-based permissions and compliance API access",
        "summary": "Official deployment option: Claude for Enterprise targets larger organizations and extends the Teams-style organization offering with domain capture, role-based permissions and compliance API access. The entry records these public administrative and compliance boundaries; permission enforcement, directory sync and API internals are not modeled beyond what the public deployment comparison states.",
        "sources": [DEPLOY],
        "anchor": "settings_managed_non_editable_source",
        "relation": "integrates_with",
        "note": "Enterprise deployment hangs on the existing managed-settings anchor; role-based permissions and compliance API access are recorded as organization-level deployment attributes.",
        "attributes": {
            "area": "enterprise-deployment",
            "best_for": "larger organizations",
            "adds": ["domain capture", "role-based permissions", "compliance API access"],
        },
    },
    {
        "id": "doc_deployment_anthropic_console",
        "class": "Product",
        "label": "Anthropic Console deployment: individual-developer PAYG option with Console sign-in or API key",
        "summary": "Official deployment comparison row: Anthropic Console is the individual-developer pay-as-you-go option. Authentication can use an API key or a Console sign-in without an API key; cost tracking uses the usage dashboard. This entry separates Console access from Teams/Enterprise organization administration and cloud-provider deployment rows; it does not infer SSO or enterprise policy management for this option.",
        "sources": [DEPLOY],
        "anchor": "model_service_claude",
        "relation": "depends_on",
        "note": "Console deployment depends on the existing managed Claude model service channel anchor; it records the individual-developer access and billing comparison row.",
        "attributes": {
            "area": "enterprise-deployment",
            "best_for": "individual developers",
            "billing": "pay-as-you-go",
            "authentication": ["API key", "Console sign-in without an API key"],
            "cost_tracking": "usage dashboard",
        },
    },
    {
        "id": "doc_deployment_aws_bedrock_platform",
        "class": "ModelService",
        "label": "Claude Platform on AWS / Amazon Bedrock: AWS-native deployment with AWS credentials, Cost Explorer and IAM/CloudTrail controls",
        "summary": "Official deployment comparison row: the AWS-native deployment runs on Amazon Bedrock / Claude Platform on AWS and can be billed through AWS. Public authentication uses an API key or AWS credentials; cost tracking uses AWS Cost Explorer. The recorded enterprise controls are IAM policies, CloudTrail, IAM policies and CloudTrail IAM roles. This entry keeps AWS provider management separate from the model-service channel and does not claim AWS-native audit details beyond the documented comparison row.",
        "sources": [DEPLOY],
        "anchor": "vendor_aws_bedrock",
        "relation": "integrates_with",
        "note": "AWS Bedrock deployment row hangs on the existing AWS Bedrock vendor anchor; credentials, billing dashboard and documented IAM/CloudTrail controls are public deployment attributes.",
        "attributes": {
            "area": "enterprise-deployment",
            "deployment_target": "Amazon Bedrock / Claude Platform on AWS",
            "authentication": ["API key", "AWS credentials"],
            "cost_tracking": "AWS Cost Explorer",
            "enterprise_controls": ["IAM policies", "CloudTrail", "IAM roles"],
        },
    },
    {
        "id": "doc_deployment_gcp_agent_platform",
        "class": "ModelService",
        "label": "Google Cloud Agent Platform (formerly Vertex AI): GCP-native deployment with GCP credentials, GCP Billing and Cloud Audit Logs",
        "summary": "Official deployment comparison row: Google Cloud's Agent Platform, formerly Vertex AI, is the GCP-native deployment option. Public authentication uses GCP credentials; cost tracking uses GCP Billing. The recorded enterprise control for this row is Cloud Audit Logs alongside IAM policies. This entry distinguishes the GCP Agent Platform deployment channel from Anthropic-managed Google Cloud model offerings already tracked elsewhere; it does not add unverified audit-log retention or policy details.",
        "sources": [DEPLOY],
        "anchor": "feat_third_party_provider",
        "relation": "integrates_with",
        "note": "GCP Agent Platform deployment row hangs on the existing third-party provider capability anchor; credentials, billing and documented audit-log control come from the public comparison table.",
        "attributes": {
            "area": "enterprise-deployment",
            "deployment_target": "Google Cloud Agent Platform, formerly Vertex AI",
            "authentication": ["GCP credentials"],
            "cost_tracking": "GCP Billing",
            "enterprise_controls": ["IAM policies", "Cloud Audit Logs"],
        },
    },
    {
        "id": "doc_deployment_microsoft_foundry_azure",
        "class": "ModelService",
        "label": "Microsoft Foundry: Azure-native deployment with Microsoft Entra ID, Azure Cost Management, RBAC and Azure Monitor",
        "summary": "Official deployment comparison row: Microsoft Foundry is the Azure-native deployment option. Public authentication uses an API key or Microsoft Entra ID; cost tracking uses Azure Cost Management. Documented enterprise controls are RBAC policies and Azure Monitor. The entry records this Azure deployment boundary against the existing Foundry provider anchor; it does not model Entra group mappings, RBAC role internals or Monitor retention settings that the public comparison does not disclose.",
        "sources": [DEPLOY],
        "anchor": "feat_third_party_provider",
        "relation": "integrates_with",
        "note": "Microsoft Foundry Azure deployment row hangs on the existing third-party provider anchor; Entra authentication, billing dashboard and documented RBAC/monitor controls are public comparison attributes.",
        "attributes": {
            "area": "enterprise-deployment",
            "deployment_target": "Microsoft Foundry on Azure",
            "authentication": ["API key", "Microsoft Entra ID"],
            "cost_tracking": "Azure Cost Management",
            "enterprise_controls": ["RBAC policies", "Azure Monitor"],
        },
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}
    added_i = added_r = 0

    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor: {entry['anchor']}")
        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "official-public-docs-derived",
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": entry.get("attributes", {}),
        }
        instances[entry["id"]] = inst
        added_i += 1

        type_key = (f"class:{entry['class']}", "instance_of", entry["id"])
        if type_key not in relations:
            data["relations"].append({
                "source_id": f"class:{entry['class']}",
                "source_label": entry["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": entry["id"],
                "target_label": inst["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })
            relations.add(type_key)
            added_r += 1

        rel_key = (entry["id"], entry["relation"], entry["anchor"])
        if rel_key not in relations:
            data["relations"].append({
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": relation_labels[entry["relation"]],
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            })
            relations.add(rel_key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
