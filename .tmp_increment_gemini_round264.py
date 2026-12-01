#!/usr/bin/env python3
"""Temporary round264 Gemini API CLI ABox increment; excluded from formal commit."""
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

new_product = {
    "id": "product_gemini_api_cli",
    "class": "Product",
    "label": "Gemini API CLI (`gemini-api`)",
    "license_status": "official-open-source-repository-verify-apache-2-0",
    "summary": "Stateless official CLI binary for shell-access coding agents, assistant tools and scripts. It exposes Gemini text/reasoning models, multimodal file analysis, image/audio/music/video generation and managed-agent runs through standard shell commands, with dry-run request validation, structured JSON/TOON output and background managed-agent interaction IDs. Each invocation runs independently; the calling agent supplies context. This API helper CLI is distinct from the interactive Gemini CLI coding agent.",
    "sources": [
        "https://github.com/google-gemini/gemini-api-cli",
        "https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/README.md",
        "https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/LICENSE"
    ],
    "attributes": {
        "vendor": "Google",
        "language": "Go",
        "executable": "gemini-api",
        "runtime_platforms": ["macOS", "Linux", "Windows"],
        "repository": "https://github.com/google-gemini/gemini-api-cli",
        "license": "Apache-2.0",
        "execution_model": "Stateless per-invocation CLI; the caller supplies context."
    }
}

new_repo = {
    "id": "repo_gemini_api_cli_github",
    "class": "RepositoryArtifact",
    "label": "google-gemini/gemini-api-cli official GitHub repository",
    "license_status": "official-open-source-repository-verify-apache-2-0",
    "summary": "Official public source repository for the Gemini API CLI. It carries the CLI source, README documentation and issue tracker; the root LICENSE file identifies Apache-2.0. Model service terms and API-key access remain separate from this repository license.",
    "sources": [
        "https://github.com/google-gemini/gemini-api-cli",
        "https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/README.md",
        "https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/LICENSE"
    ],
    "attributes": {
        "vendor": "Google",
        "repository": "google-gemini/gemini-api-cli",
        "license": "Apache-2.0"
    }
}

new_relations = [
    {
        "source_id": "class:Product",
        "source_label": "class:Product",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": new_product["id"],
        "target_label": new_product["label"],
        "channel_or_note": "TBox class membership; official public Gemini API CLI README and GitHub repository."
    },
    {
        "source_id": "class:RepositoryArtifact",
        "source_label": "class:RepositoryArtifact",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": new_repo["id"],
        "target_label": new_repo["label"],
        "channel_or_note": "TBox class membership; official public source repository artifact."
    },
    {
        "source_id": "vendor_google",
        "source_label": by_id["vendor_google"]["label"],
        "relation": "offers",
        "relation_label": "提供",
        "target_id": new_product["id"],
        "target_label": new_product["label"],
        "channel_or_note": "Google provides the official Gemini API CLI product surface."
    },
    {
        "source_id": new_product["id"],
        "source_label": new_product["label"],
        "relation": "bundles",
        "relation_label": "捆绑",
        "target_id": new_repo["id"],
        "target_label": new_repo["label"],
        "channel_or_note": "The CLI product corresponds to its official open-source source repository artifact."
    },
    {
        "source_id": new_product["id"],
        "source_label": new_product["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "model_gemini_series",
        "target_label": by_id["model_gemini_series"]["label"],
        "channel_or_note": "The CLI calls the Gemini model service and managed-agent capabilities on behalf of the calling shell agent."
    }
]

for new_instance in (new_product, new_repo):
    if new_instance["id"] in existing_ids:
        raise SystemExit(f"Duplicate instance id: {new_instance['id']}")
    if new_instance["label"].lower() in existing_labels:
        raise SystemExit(f"Duplicate instance label: {new_instance['label']}")
    instances.append(new_instance)
    existing_ids.add(new_instance["id"])
    existing_labels.add(new_instance["label"].lower())

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_keys:
        raise SystemExit(f"Duplicate relation: {key}")
    if rel["target_id"] not in by_id and rel["target_id"] not in {new_product["id"], new_repo["id"]}:
        raise SystemExit(f"Missing target: {rel['target_id']}")
    relations.append(rel)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added instances=2 relations={len(new_relations)} total_instances={len(instances)} total_relations={len(relations)}")
