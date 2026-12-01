#!/usr/bin/env python3
"""Temporary round258 Gemini/Antigravity repository ABox increment; excluded from formal commit."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = ontology["instances"]
relations = ontology["relations"]
by_id = {item["id"]: item for item in instances}

existing_ids = set(by_id)
existing_labels = {item["label"].lower() for item in instances}
existing_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_instance = {
    "id": "repo_antigravity_sdk_python",
    "class": "RepositoryArtifact",
    "label": "google-antigravity/antigravity-sdk-python official GitHub repository",
    "license_status": "official-open-source-repository-verify-apache-2-0",
    "summary": "Antigravity Python SDK 的官方源码仓库，承载代理循环、工具调用、声明式策略、生命周期钩子、程序化子代理与示例代码；README 说明 SDK 依赖平台 wheel 内发布的编译运行时，仅克隆仓库不足以直接运行。仓库根目录 LICENSE 为 Apache-2.0。",
    "sources": [
        "https://github.com/google-antigravity/antigravity-sdk-python",
        "https://raw.githubusercontent.com/google-antigravity/antigravity-sdk-python/main/README.md",
        "https://raw.githubusercontent.com/google-antigravity/antigravity-sdk-python/main/LICENSE",
        "https://antigravity.google/docs/sdk/overview/"
    ],
    "attributes": {
        "framework": "Antigravity",
        "language": "Python",
        "repository": "https://github.com/google-antigravity/antigravity-sdk-python",
        "license": "Apache-2.0",
        "package": "google-antigravity"
    }
}

new_relations = [
    {
        "source_id": "class:RepositoryArtifact",
        "source_label": "class:RepositoryArtifact",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": new_instance["id"],
        "target_label": new_instance["label"],
        "channel_or_note": "TBox class membership; official public Antigravity SDK documentation and GitHub repository."
    },
    {
        "source_id": new_instance["id"],
        "source_label": new_instance["label"],
        "relation": "implements",
        "relation_label": "实现",
        "target_id": "sdk_impl_antigravity",
        "target_label": by_id["sdk_impl_antigravity"]["label"],
        "channel_or_note": "The official Python repository implements the Antigravity Python SDK implementation."
    }
]

if new_instance["id"] in existing_ids:
    raise SystemExit(f"Duplicate instance id: {new_instance['id']}")
if new_instance["label"].lower() in existing_labels:
    raise SystemExit(f"Duplicate instance label: {new_instance['label']}")
instances.append(new_instance)

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_keys:
        raise SystemExit(f"Duplicate relation: {key}")
    if rel["target_id"] not in by_id and rel["target_id"] != new_instance["id"]:
        raise SystemExit(f"Missing target: {rel['target_id']}")
    relations.append(rel)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added instances=1 relations=2 total_instances={len(instances)} total_relations={len(relations)}")
