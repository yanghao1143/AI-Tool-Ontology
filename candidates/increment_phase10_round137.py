#!/usr/bin/env python3
"""Round 137 phase-10 increment: Approvals policy rule/check source and HIPAA credential boundary."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ONTO = ROOT / "claude_code_ontology.json"

APPROVALS_URL = "https://code.claude.com/docs/en/approvals-setup"
HIPAA_URL = "https://code.claude.com/docs/en/hipaa-setup"

new_instances = [
    {
        "id": "doc_approvals_two_person_change_rule_boundary",
        "class": "PermissionBoundary",
        "label": "Approvals two-person change rule: author-independent reviewer requirement and Code Review advisory override",
        "license_status": "official-public-docs-derived",
        "permissions": "公开策略规则与审批边界；不代表源码开放、模型授权或服务条款放宽。",
        "summary": "Official Approvals setup documentation: the starter policy requires two people on a change; after enforcement a pull request usually needs one person besides the author, and Claude only comments. The rule covering changes under `.claude/` likewise requires two people. A `claude/code_review` advisory entry can follow Code Review settings; its override lowers the requirement to one person and lets Claude approve when the review passes. This entry records the documented reviewer-count rule and override scope only.",
        "sources": [APPROVALS_URL],
        "attributes": {
            "topic": "Approvals policy reviewer-count rule",
            "source_page": APPROVALS_URL,
        },
    },
    {
        "id": "doc_approvals_github_status_check_source_boundary",
        "class": "CIIntegration",
        "label": "Approvals GitHub required status-check source: select the Claude app that reported the approval check",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 GitHub 集成配置流程；不代表 GitHub 组织权限或模型服务授权。",
        "summary": "Official Approvals setup documentation: for the default branch and each configured branch, branch protection requires status checks to pass and adds Claude Approvals. The approval check's source is the Claude app that reported it. This entry records the documented status-check source configuration boundary; it does not infer repository review permissions, merge rules, or internal check implementation.",
        "sources": [APPROVALS_URL],
        "attributes": {
            "topic": "GitHub required status-check approval source",
            "source_page": APPROVALS_URL,
        },
    },
    {
        "id": "doc_hipaa_anthropic_credential_subprocess_boundary",
        "class": "SecurityBoundary",
        "label": "HIPAA local-mode Anthropic credential removal from shell commands, hooks and MCP servers; external cloud/GitHub credentials retained",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 HIPAA 配置边界；不扩大 BAA 覆盖范围，不记录内部凭证值或算法。",
        "summary": "Official HIPAA setup documentation: when the HIPAA configuration applies, Claude Code removes the credentials it uses to reach Anthropic, such as `ANTHROPIC_API_KEY` and `ANTHROPIC_AUTH_TOKEN`, from the environment of shell commands, hooks, and MCP servers it starts. Cloud-provider and GitHub credentials are not removed, so a command pushing to GitHub or calling another service still works with that developer's access; the Anthropic BAA does not cover data sent to those external services. This entry separates the HIPAA-scoped credential boundary from the general subprocess environment scrub.",
        "sources": [HIPAA_URL],
        "attributes": {
            "topic": "HIPAA subprocess Anthropic credential egress boundary",
            "source_page": HIPAA_URL,
        },
    },
]

new_relations = [
    ("class:PermissionBoundary", "instance_of", "doc_approvals_two_person_change_rule_boundary", "归类为审批权限边界"),
    ("doc_approvals_two_person_change_rule_boundary", "constrained_by", "doc_claude_approvals_policy_file", "两人评审规则由 `.claude/approvals.yml` 策略文件定义"),
    ("doc_approvals_two_person_change_rule_boundary", "integrates_with", "doc_approvals_builtin_code_review_classifier", "Code Review 分类器结果支撑 advisory 覆盖与单人审批条件"),
    ("doc_approvals_two_person_change_rule_boundary", "integrates_with", "approvals_policy_consumes_review_result", "审批策略消费 Code Review 结果以决定覆盖后的审批结论"),
    ("class:CIIntegration", "instance_of", "doc_approvals_github_status_check_source_boundary", "归类为 GitHub CI 集成边界"),
    ("doc_approvals_github_status_check_source_boundary", "integrates_with", "doc_claude_approvals_check", "状态检查来源选择依附 Claude Approvals PR 检查"),
    ("doc_approvals_github_status_check_source_boundary", "integrates_with", "doc_approvals_github_rules_interaction", "状态检查来源与分支规则、CODEOWNERS 及合并队列交互边界衔接"),
    ("class:SecurityBoundary", "instance_of", "doc_hipaa_anthropic_credential_subprocess_boundary", "归类为安全边界"),
    ("doc_hipaa_anthropic_credential_subprocess_boundary", "constrained_by", "doc_legal_hipaa_baa_configuration", "凭证移除边界受既有 HIPAA/BAA 配置覆盖范围约束"),
    ("doc_hipaa_anthropic_credential_subprocess_boundary", "integrates_with", "doc_env_subprocess_scrub", "HIPAA 范围凭证移除与通用子代理环境变量清洗机制衔接；两者范围分开建模"),
]

RELATION_LABELS = {
    "instance_of": "instance_of",
    "constrained_by": "受边界约束",
    "integrates_with": "集成",
}


def main():
    onto = json.loads(ONTO.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in onto["instances"]}
    relation_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in onto["relations"]}
    labels = {item["id"]: item["label"] for item in onto["instances"]}
    labels["class:PermissionBoundary"] = "class:PermissionBoundary"
    labels["class:CIIntegration"] = "class:CIIntegration"
    labels["class:SecurityBoundary"] = "class:SecurityBoundary"

    added_instances = []
    for item in new_instances:
        if item["id"] in instances:
            continue
        if not item["sources"]:
            raise ValueError(f"missing source: {item['id']}")
        instances[item["id"]] = item
        labels[item["id"]] = item["label"]
        added_instances.append(item)

    added_relations = []
    for source, relation, target, note in new_relations:
        key = (source, relation, target)
        if key in relation_keys:
            continue
        if target not in instances and not target.startswith("class:"):
            raise ValueError(f"dangling target: {target}")
        if source not in instances and not source.startswith("class:"):
            raise ValueError(f"dangling source: {source}")
        relation_keys.add(key)
        added_relations.append({
            "source_id": source,
            "source_label": labels[source],
            "relation": relation,
            "relation_label": RELATION_LABELS[relation],
            "target_id": target,
            "target_label": labels[target],
            "channel_or_note": note,
        })

    onto["instances"] = list(instances.values())
    onto["relations"].extend(added_relations)

    ONTO.write_text(json.dumps(onto, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(added_instances)} relations={len(added_relations)}")
    for item in added_instances:
        print(" ", item["id"])


if __name__ == "__main__":
    main()
