#!/usr/bin/env python3
"""45-minute phase round 146: incremental official-doc boundary entries.

Reads the on-disk ontology, dedupes by instance id and relation triple, and adds
only traceable subprocess-environment scrub boundary concepts already anchored to
the existing doc_env_subprocess_scrub instance.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ONTOLOGY = ROOT / "claude_code_ontology.json"

SOURCE = "https://code.claude.com/docs/en/env-vars.md"
ANCHOR_ID = "doc_env_subprocess_scrub"

new_instances = [
    {
        "id": "env_git_config_passthrough",
        "class": "SecurityBoundary",
        "label": "`GIT_CONFIG_COUNT` / `GIT_CONFIG_KEY_<n>` / `GIT_CONFIG_VALUE_<n>`: retained Git configuration subprocess variables",
        "license_status": "official-public-docs-derived",
        "summary": "Official env-vars scrub table: the indexed Git configuration variables are left in place for sandboxed commands regardless of the value they hold. Recorded as a subprocess environment passthrough boundary only; Git configuration contents, repository credentials, and repository access rights remain outside the ontology.",
        "sources": [SOURCE],
        "attributes": {
            "variables": [
                "GIT_CONFIG_COUNT",
                "GIT_CONFIG_KEY_<n>",
                "GIT_CONFIG_VALUE_<n>",
            ],
            "scrub_behavior": "retained in place for sandboxed commands; contents are not inspected by this ontology",
            "boundary": "configuration-variable passthrough boundary only; credentials, Git config content and repository access are outside the ontology",
        },
    },
    {
        "id": "env_registry_url_credential_strip",
        "class": "SecurityBoundary",
        "label": "`PIP_INDEX_URL` / `NPM_CONFIG_REGISTRY`: registry URL retained while embedded username and password are cut",
        "license_status": "official-public-docs-derived",
        "summary": "Official env-vars scrub table: a package registry URL containing a password keeps the URL but its embedded username and password are removed. Recorded as a credential-stripping boundary only; registry index contents, authentication details, package source policy and package material remain outside the ontology.",
        "sources": [SOURCE],
        "attributes": {
            "variables": [
                "PIP_INDEX_URL",
                "NPM_CONFIG_REGISTRY",
            ],
            "scrub_behavior": "retain registry URL; remove embedded username and password",
            "boundary": "credential-stripping boundary only; registry credentials, index contents and package material are outside the ontology",
        },
    },
]

new_relations = []
anchor = None

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {item["id"]: item for item in data["instances"]}
relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]}

for item in data["instances"]:
    if item["id"] == ANCHOR_ID:
        anchor = item
        break
if anchor is None:
    raise SystemExit(f"missing anchor {ANCHOR_ID}")

for inst in new_instances:
    if inst["id"] in instances:
        continue
    instances[inst["id"]] = inst

    class_row = {
        "source_id": f"class:{inst['class']}",
        "source_label": f"class:{inst['class']}",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": inst["id"],
        "target_label": inst["label"],
        "channel_or_note": "official env-vars documentation; subprocess environment scrub boundary group",
    }
    key = (class_row["source_id"], class_row["relation"], class_row["target_id"])
    relations.setdefault(key, class_row)

    link = {
        "source_id": inst["id"],
        "source_label": inst["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": anchor["id"],
        "target_label": anchor["label"],
        "channel_or_note": "subprocess environment scrub table; retained-variable and credential-stripping rows are grouped under the existing scrub boundary",
    }
    key = (link["source_id"], link["relation"], link["target_id"])
    relations.setdefault(key, link)

data["instances"] = list(instances.values())
data["relations"] = list(relations.values())
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
