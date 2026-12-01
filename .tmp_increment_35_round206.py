#!/usr/bin/env python3
"""Phase 35 round 206: add verified GitLab token-family secret redaction boundary."""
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
    "id": "security_gitlab_token_family_secret_redaction",
    "class": "SecurityBoundary",
    "label": "GitLab token 家族日志/转录脱敏与 glab CLI 配置凭据路径保护",
    "license_status": "official-public-changelog",
    "permissions": "记录公开 changelog 中的脱敏边界；不建模令牌签发、GitLab API、glab 内部实现或凭据存储结构。",
    "summary": (
        "Official Claude Code changelog 2.1.232 (2026-08-13): GitLab token families are redacted, "
        "routable glpat-/gldt- tokens are fully redacted, and the glab CLI config store receives the same "
        "sandbox and credential-path protection as gh. The entry records this log/transcript and local "
        "credential-path boundary only; it does not describe token issuance, GitLab permissions, glab source "
        "internals, or any bypass procedure."
    ),
    "sources": ["https://code.claude.com/docs/en/changelog"],
    "attributes": {
        "origin": "official-public-changelog",
        "changelog_version": "2.1.232",
        "changelog_date": "2026-08-13",
        "concept": "gitlab-token-family-secret-redaction",
        "redacted_prefixes": [
            "glrt-", "gloas-", "glptt-", "glagent-", "glimt-",
            "glsoat-", "glcbt-", "glft-", "glffct-", "glpat-", "gldt-",
        ],
        "boundary_note": "Public token-family prefixes are recorded as redaction patterns; token values and internal storage layout are not modeled.",
    },
}

new_relations = [
    {
        "source_id": new_instance["id"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "ci_gitlab_pipeline",
        "target_label": "GitLab CI/CD 流水线集成",
        "source_label": new_instance["label"],
        "channel_or_note": "Anchored to the existing GitLab CI integration; redaction applies to logs/transcripts and is not a repository authorization grant.",
    },
    {
        "source_id": new_instance["id"],
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "boundary_permission_sandbox",
        "target_label": "权限与沙箱边界",
        "source_label": new_instance["label"],
        "channel_or_note": "glab CLI config-store credential-path protection follows the existing sandbox and credential-path boundary.",
    },
]

added_instances = 0
added_relations = 0

if new_instance["id"] not in instances and not any(
    i.get("label") == new_instance["label"] for i in instances.values()
):
    instances[new_instance["id"]] = new_instance
    added_instances += 1

for rel in new_relations:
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
