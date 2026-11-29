#!/usr/bin/env python3
"""45-minute phase round33: add official Approvals policy facts missing from disk.

Re-reads the latest JSON, deduplicates IDs, labels and triples, then merges only
non-conflicting official-document instances and their attachment relations.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

APPROVALS_POLICY = "https://code.claude.com/docs/en/approvals-policy.md"

NEW_INSTANCES = [
    {
        "id": "doc_approvals_strictest_verdict_selection",
        "class": "CIIntegration",
        "label": "Approvals strictest-verdict combination: blocks > comments > approves; every applicable seat must be filled",
        "license_status": "official-public-document",
        "summary": "For one changed file, applicable rules produce verdicts; Approvals selects the strictest applicable verdict across all changed files. blocks outranks comments, comments outrank approves, and each applicable rule's seats must be filled. A rule matches paths, applies when enforce and if is true or absent, and covers a file when enforce with a verdict regardless of if.",
        "sources": [APPROVALS_POLICY],
    },
    {
        "id": "doc_approvals_author_seat_exclusion_rule",
        "class": "PermissionBoundary",
        "label": "Approvals author seat: opener or latest commit author counts; exclude with !pr/authors; fork/contributor limits apply",
        "license_status": "official-public-document",
        "summary": "On a write-access-opened pull request, the author may fill one admitting seat without approving. The seat holder is the opener at the opening commit, normally the latest commit writer-and-pusher afterward; a split-write-push commit may leave nobody holding it. Authors are excluded from a people list with !pr/authors; fork and outside-contributor pull requests have special limits.",
        "sources": [APPROVALS_POLICY],
    },
    {
        "id": "doc_approvals_earlier_approval_reuse_after_push",
        "class": "CIIntegration",
        "label": "Approvals earlier approvals after a new push: unchanged text can count; changed text normally stops unless reuse keeps seats/classifiers",
        "license_status": "official-public-document",
        "summary": "After a push, an earlier approval that GitHub has not dismissed can continue to count only when the diff text stays identical. When the diff text changes, earlier approvals normally stop counting; policy reuse can preserve people's approvals and classifier answers under its declared conditions. Approvals normally asks GitHub to dismiss Claude's own approval on a push and reapprove only when the check passes again.",
        "sources": [APPROVALS_POLICY],
    },
    {
        "id": "doc_approvals_builtin_protected_file_list",
        "class": "SecurityBoundary",
        "label": "Approvals built-in protected files: policy/classifier files, REVIEW.md, Git metadata, CODEOWNERS",
        "license_status": "official-public-document",
        "summary": "A protected file controls how pull requests are reviewed, so editing it can weaken later review. Built-in protected files cover policy and classifier files, everything under .claude/classifiers/, root REVIEW.md, .gitmodules, .gitattributes, symlinks, submodule pointers and any CODEOWNERS file. Other important files must be protected by an explicit rule; do not rely on other files being built in.",
        "sources": [APPROVALS_POLICY],
    },
    {
        "id": "doc_approvals_policy_size_count_and_pr_limits",
        "class": "CIIntegration",
        "label": "Approvals policy size/count limits and large-PR limits: 448 KiB file, 512 rules, 2,000 changed files and 250 commits thresholds",
        "license_status": "official-public-document",
        "summary": "Approvals refuses policy files past configured size/count thresholds, including 448 KiB per file, 1,024 files or 8 MiB repository total, 512 rules, 512 locals, 256 patterns per rule, 16 overrides per rule and 128 per file, 1,024 list entries, and listed verdict/condition/seat bounds. A pull request with 2,000 or more changed files, or more than 250 commits when excluding authors, reaches GitHub Action-required sizing limits.",
        "sources": [APPROVALS_POLICY],
    },
    {
        "id": "doc_approvals_people_list_bot_machine_user_boundary",
        "class": "PermissionBoundary",
        "label": "Approvals people list: humans, bots, teams, accounts and machine-user rules; only write-access accounts count",
        "license_status": "official-public-document",
        "summary": "A people list names accounts admitted to seats or findings. Only repository write-access accounts count; humans includes people and script/agent-driven machine users, but the Claude cloud-commit account does not; bots cover bots and GitHub Apps. A bot fills a seat only in an admitting list on a bot-opened pull request whose latest commit it pushed. Teams, logins, bot: accounts, pr/authors, pr/opened_by and ! exclusions have their own documented matching rules.",
        "sources": [APPROVALS_POLICY],
    },
]

ANCHOR_CHECK = "doc_claude_approvals_check"
ANCHOR_POLICY = "doc_claude_approvals_policy_file"

NEW_RELATIONS = [
    {
        "source_id": ANCHOR_CHECK,
        "source_label": "Claude Approvals PR 检查与审批策略评估",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_approvals_strictest_verdict_selection",
        "target_label": NEW_INSTANCES[0]["label"],
        "channel_or_note": "Official Approvals policy verdict-combination rule attached to the PR check",
    },
    {
        "source_id": ANCHOR_POLICY,
        "source_label": ".claude/approvals.yml 审批策略文件",
        "relation": "depends_on",
        "relation_label": "依赖",
        "target_id": "doc_approvals_author_seat_exclusion_rule",
        "target_label": NEW_INSTANCES[1]["label"],
        "channel_or_note": "Policy seats admit or exclude authors under the approval-counting rule",
    },
    {
        "source_id": ANCHOR_POLICY,
        "source_label": ".claude/approvals.yml 审批策略文件",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_approvals_earlier_approval_reuse_after_push",
        "target_label": NEW_INSTANCES[2]["label"],
        "channel_or_note": "Policy reuse section controls whether earlier approvals and classifier answers survive a push",
    },
    {
        "source_id": ANCHOR_CHECK,
        "source_label": "Claude Approvals PR 检查与审批策略评估",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_approvals_builtin_protected_file_list",
        "target_label": NEW_INSTANCES[3]["label"],
        "channel_or_note": "Protected-file boundary determines who must approve a review-control change",
    },
    {
        "source_id": ANCHOR_POLICY,
        "source_label": ".claude/approvals.yml 审批策略文件",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_approvals_policy_size_count_and_pr_limits",
        "target_label": NEW_INSTANCES[4]["label"],
        "channel_or_note": "Policy file and pull-request size/count thresholds are refused or reported by the check",
    },
    {
        "source_id": ANCHOR_POLICY,
        "source_label": ".claude/approvals.yml 审批策略文件",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_approvals_people_list_bot_machine_user_boundary",
        "target_label": NEW_INSTANCES[5]["label"],
        "channel_or_note": "People-list membership determines which write-access accounts fill approval seats",
    },
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    existing_ids = {item["id"] for item in instances}
    existing_labels = {item["label"] for item in instances}
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

    added_instances = []
    for item in NEW_INSTANCES:
        if item["id"] in existing_ids or item["label"] in existing_labels:
            continue
        if any(a["id"] == item["id"] or a["label"] == item["label"] for a in added_instances):
            continue
        instances.append(item)
        added_instances.append(item)

    added_relations = []
    for rel in NEW_RELATIONS:
        triple = (rel["source_id"], rel["relation"], rel["target_id"])
        if triple in existing_triples:
            continue
        if rel["source_id"] not in existing_ids or rel["target_id"] not in {i["id"] for i in instances}:
            raise RuntimeError(f"Missing relation endpoint for {triple}")
        relations.append(rel)
        added_relations.append(rel)

    instance_of = [r for r in relations if r["relation"] == "instance_of"]
    # Preserve existing class membership and add missing class edges for new ABox instances.
    class_ids = {r["target_id"] for r in instance_of}
    for item in added_instances:
        if item["id"] not in class_ids:
            relations.append({
                "source_id": f"class:{item['class']}",
                "source_label": item["class"],
                "relation": "instance_of",
                "relation_label": "归类为",
                "target_id": item["id"],
                "target_label": item["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={len(added_instances)} added_business_relations={len(added_relations)} total_instances={len(instances)} total_relations={len(relations)}")
    for item in added_instances:
        print("INSTANCE", item["id"], item["class"])
    for rel in added_relations:
        print("RELATION", rel["source_id"], rel["relation"], rel["target_id"])


if __name__ == "__main__":
    main()
