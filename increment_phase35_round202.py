#!/usr/bin/env python3
"""Phase 35 round 202: append verified Approvals policy reference concepts.

Concepts sourced only from the official public approvals-policy documentation;
duplicates are skipped by instance id, label, and relation triple before write.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

POLICY_REF = "https://code.claude.com/docs/en/approvals-policy.md"

new_instances = [
    {
        "id": "doc_approvals_policy_rule_key_semantics",
        "class": "CIIntegration",
        "label": "Approvals policy rule keys: paths, if, verdict, override, advisory, reuse, findings, locals and use semantics",
        "license_status": "official-public-documentation-entry",
        "summary": "Official .claude/approvals.yml reference: each rule matches changed files through paths and an optional if condition; verdict states Claude's action (approves, comments, blocks) and the required seats; override lists condition-scoped replacement verdicts read top-down, first true applied; advisory lists classifiers that run and decide nothing and are still billed; reuse keeps earlier approvals or classifier answers after a push that changes the diff; findings names who may close a classifier finding thread; locals names reusable values and use copies maps into a rule. Keys and fixed values are lower case; an unknown key refuses the file. This entry records public YAML reference semantics, not internal policy evaluation implementation.",
        "sources": [POLICY_REF],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "approvals-policy-rule-key-semantics",
            "rule_keys": [
                "paths",
                "if",
                "verdict",
                "override",
                "advisory",
                "reuse",
                "findings",
                "locals",
                "use",
            ],
            "boundary": "Modeled as public configuration reference; seat and finding lists still resolve through the documented people-list boundary.",
        },
    },
    {
        "id": "doc_approvals_policy_scope_timing_subdirectory_boundary",
        "class": "PermissionBoundary",
        "label": "Approvals policy scope and timing: nearest enforcing subdirectory policy, nested inherit, default-branch rules and merge-effective evaluation",
        "license_status": "official-public-documentation-entry",
        "summary": "Official Approvals policy reference: the root policy may be .claude/approvals.yml or .claude/approvals.yaml and is read from the default branch. While a policy-file change sits in an open pull request, its changed rules do not apply; default-branch rules decide that pull request. After merge, new pull requests receive the new rules and open pull requests apply them at the next evaluation; the earlier copy may remain readable for a few more minutes, and @claude approvals rerun evaluates an open pull request immediately. For each changed file, Approvals walks up to the nearest enforcing policy file that covers it; nested:inherit rules from higher policy files still count; subdirectory paths start at that directory, and each policy file keeps its own mode.",
        "sources": [POLICY_REF],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "approvals-policy-scope-timing-subdirectory-boundary",
            "boundary": "Policy file selection and evaluation timing precedes strictest-verdict combination; this entry records public precedence and timing, not server-side rule execution internals.",
        },
    },
]

relations = [
    (
        "doc_approvals_policy_rule_key_semantics",
        "integrates_with",
        "doc_claude_approvals_policy_file",
        "Rule-key semantics describe the fields read from the existing .claude/approvals.yml policy artifact.",
    ),
    (
        "doc_approvals_policy_rule_key_semantics",
        "constrained_by",
        "doc_approvals_people_list_bot_machine_user_boundary",
        "Verdict seats and findings resolution lists resolve through the documented humans, bots, teams and machine-user people-list rules.",
    ),
    (
        "doc_approvals_policy_rule_key_semantics",
        "constrained_by",
        "doc_approvals_strictest_verdict_selection",
        "Per-rule verdicts produced by these keys feed the existing strictest-verdict combination boundary.",
    ),
    (
        "doc_approvals_policy_scope_timing_subdirectory_boundary",
        "integrates_with",
        "doc_claude_approvals_policy_file",
        "Scope, subdirectory precedence and effective timing attach to the existing policy-file artifact.",
    ),
    (
        "doc_approvals_policy_scope_timing_subdirectory_boundary",
        "constrained_by",
        "doc_approvals_strictest_verdict_selection",
        "The nearest enforcing policy file and applicable rules are selected before verdicts are combined into one pull-request verdict.",
    ),
]

relation_labels = {
    "constrained_by": "受边界约束",
    "integrates_with": "集成",
    "instance_of": "归类为实例",
}

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in ontology["instances"]}
existing_labels = {i["label"].lower() for i in ontology["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]}

added_instances = []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"].lower() in existing_labels:
        continue
    ontology["instances"].append(inst)
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"].lower())
    added_instances.append(inst["id"])

inst_by_id = {i["id"]: i for i in ontology["instances"]}
added_relations = []
for source, relation, target, note in relations:
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    if source not in inst_by_id or target not in inst_by_id:
        raise SystemExit(f"missing anchor for {triple}")
    ontology["relations"].append(
        {
            "source_id": source,
            "source_label": inst_by_id[source]["label"],
            "relation": relation,
            "relation_label": relation_labels[relation],
            "target_id": target,
            "target_label": inst_by_id[target]["label"],
            "channel_or_note": note,
        }
    )
    existing_triples.add(triple)
    added_relations.append(triple)

for inst_id in added_instances:
    class_id = inst_by_id[inst_id]["class"]
    triple = (f"class:{class_id}", "instance_of", inst_id)
    if triple in existing_triples:
        continue
    ontology["relations"].append(
        {
            "source_id": f"class:{class_id}",
            "source_label": f"class:{class_id}",
            "relation": "instance_of",
            "relation_label": relation_labels["instance_of"],
            "target_id": inst_id,
            "target_label": inst_by_id[inst_id]["label"],
            "channel_or_note": "",
        }
    )
    existing_triples.add(triple)
    added_relations.append(triple)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
print("instances=", added_instances)
print("relations=", added_relations)
print(
    f"total_instances={len(ontology['instances'])} total_relations={len(ontology['relations'])} boundaries={len(ontology['boundaries'])}"
)
