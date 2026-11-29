#!/usr/bin/env python3
"""Round 137: add verified Approvals billing/scope, HIPAA local-data and marketplace lifecycle entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = ontology["instances"]
relations = ontology["relations"]

existing_ids = {i["id"] for i in instances}
existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_instances = [
    {
        "id": "doc_approvals_policy_spend_limit_boundary",
        "class": "PermissionBoundary",
        "label": "Approvals policy spend limits: organization usage credits, Code Review reviews and classifier runs",
        "license_status": "official-public-docs-derived",
        "summary": "Official Approvals setup documentation: a policy's model runs bill organization usage credits, and observe mode is billed. Owner-controlled spend caps are set in Organization settings > Usage: the organization-wide usage-credit limit covers Approvals; the Code Review row limits policy reviews together with other Code Review reviews; the Approvals row limits classifier runs. This entry records billing and spend-control scope only; it does not authorize policy runs, rank models, or infer server-side quota implementation.",
        "sources": ["https://code.claude.com/docs/en/approvals-setup"],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "approvals-policy-spend-limit",
            "page": "approvals-setup",
        },
    },
    {
        "id": "doc_approvals_disable_scope_boundary",
        "class": "PermissionBoundary",
        "label": "Approvals disable scopes: repository policy-file removal, GitHub org/repo Owner setting, whole-organization global block",
        "license_status": "official-public-docs-derived",
        "summary": "Official Approvals setup documentation: turn-off scopes are a repository without an Owner, where every policy file must be removed from the default branch; a GitHub organization or repository whose Edit dialog shows Claude Approvals, where an Owner turns off Claude Approvals in Organization settings > Claude Ship; and the whole Claude organization, where an Owner uses Block globally on the Approve row and can reverse it with Allow policy files. The documented order handles stale GitHub approvals and stops requiring the Claude Approvals check before suspending or uninstalling the GitHub App or unlinking the organization; otherwise a required check can block merges.",
        "sources": ["https://code.claude.com/docs/en/approvals-setup"],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "approvals-disable-scope",
            "page": "approvals-setup",
        },
    },
    {
        "id": "doc_hipaa_local_session_data_offboarding_boundary",
        "class": "SecurityBoundary",
        "label": "HIPAA local-mode session data: Code/Cowork local storage, purge lifecycle and developer offboarding responsibility",
        "license_status": "official-public-docs-derived",
        "summary": "Official HIPAA setup documentation: local-mode Claude Code and Cowork store session data on each developer's computer; securing and deleting that data is the organization's responsibility. Local data spans Claude Code project transcripts and auto memory, Desktop Code tab transcript and data-folder storage, and Cowork local-mode data. The documented purge command removes project transcripts, auto memory, tasks/, debug/, file-history/, history.jsonl and project entries in ~/.claude.json; removing a seat or account deletes nothing on the computer, and /logout does not delete session data, so device-management wiping is the documented offboarding path. This entry records the local data lifecycle boundary only; it does not expand BAA coverage or describe model-service retention.",
        "sources": ["https://code.claude.com/docs/en/hipaa-setup"],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "hipaa-local-session-data-offboarding",
            "page": "hipaa-setup",
        },
    },
    # doc_marketplace_deprecated_claude_code_plugins was added by a concurrent phase and already exists.
]

new_relations = [
    ("class:PermissionBoundary", "instance_of", "doc_approvals_policy_spend_limit_boundary", "归类为权限边界"),
    ("doc_approvals_policy_spend_limit_boundary", "integrates_with", "doc_approvals_observe_mode_policy_preview_and_billing", "计费观察模式与支出限额边界对照"),
    ("doc_approvals_policy_spend_limit_boundary", "depends_on", "review_spend_limit_skip_conditions", "限额触发后的跳过条件与限额口径互补"),
    ("doc_claude_approvals_policy_file", "constrained_by", "doc_approvals_policy_spend_limit_boundary", "策略文件启动的模型运行受支出限额范围约束"),
    ("class:PermissionBoundary", "instance_of", "doc_approvals_disable_scope_boundary", "归类为权限边界"),
    ("doc_approvals_disable_scope_boundary", "integrates_with", "doc_approvals_policy_merge_access_and_owner_disable_boundary", "关闭范围是 Owner 关闭边界的细分说明"),
    ("doc_claude_approvals_policy_file", "constrained_by", "doc_approvals_disable_scope_boundary", "策略文件的关闭路径受仓库、组织与全局范围约束"),
    ("class:SecurityBoundary", "instance_of", "doc_hipaa_local_session_data_offboarding_boundary", "归类为安全边界"),
    ("doc_hipaa_local_session_data_offboarding_boundary", "constrained_by", "doc_legal_hipaa_baa_configuration", "本地数据生命周期边界依附于既有 HIPAA/BAA 覆盖边界"),
    ("doc_hipaa_local_session_data_offboarding_boundary", "integrates_with", "session_purge", "本地会话数据清理命令与 HIPAA 本地数据生命周期衔接"),
]

for inst in new_instances:
    if inst["id"] in existing_ids:
        continue
    instances.append(inst)

for source, relation, target, note in new_relations:
    key = (source, relation, target)
    if key in existing_rel:
        continue
    source_label = next((i["label"] for i in instances if i["id"] == source), source)
    target_label = next((i["label"] for i in instances if i["id"] == target), target)
    relations.append(
        {
            "source_id": source,
            "source_label": source_label,
            "relation": relation,
            "relation_label": next(
                (r["label"] for r in ontology["ontology"]["relation_types"] if r["id"] == relation),
                relation,
            ),
            "target_id": target,
            "target_label": target_label,
            "channel_or_note": note,
        }
    )

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={len(new_instances)} relations={len(new_relations)}")
print(f"total instances={len(instances)} relations={len(relations)}")
