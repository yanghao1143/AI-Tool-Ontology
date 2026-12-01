#!/usr/bin/env python3
"""Temporary round269 Google/Gemini official-source ABox increment; excluded from formal commit."""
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

new_repos = [
    {
        "id": "repo_agents_cli_github",
        "class": "RepositoryArtifact",
        "label": "google/agents-cli official GitHub repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "summary": "Official public source repository for the ADK Agents CLI toolchain. The Python package metadata identifies google-agents-cli, Apache-2.0 licensing, and a Google LLC author; the repository README documents the CLI and skills for building and deploying agents on Google Cloud. Repository source license remains separate from hosted model-service and platform terms.",
        "sources": [
            "https://github.com/google/agents-cli",
            "https://raw.githubusercontent.com/google/agents-cli/main/README.md",
            "https://raw.githubusercontent.com/google/agents-cli/main/LICENSE",
        ],
        "attributes": {
            "vendor": "Google",
            "repository": "google/agents-cli",
            "package": "google-agents-cli",
            "license": "Apache-2.0",
        },
    },
    {
        "id": "repo_adk_web_github",
        "class": "RepositoryArtifact",
        "label": "google/adk-web official GitHub repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "summary": "Official public source repository for the ADK Web built-in developer UI. The README describes it as the ADK web interface used to develop and debug agents; the root LICENSE identifies Apache-2.0. The repository is a client-side development surface source and does not imply production hosting qualification beyond the ADK documentation.",
        "sources": [
            "https://github.com/google/adk-web",
            "https://raw.githubusercontent.com/google/adk-web/main/README.md",
            "https://raw.githubusercontent.com/google/adk-web/main/LICENSE",
        ],
        "attributes": {
            "vendor": "Google",
            "repository": "google/adk-web",
            "package": "agent-framework-web",
            "license": "Apache-2.0",
        },
    },
    {
        "id": "repo_gemini_skills_github",
        "class": "RepositoryArtifact",
        "label": "google-gemini/gemini-skills official GitHub repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "summary": "Official public GitHub organization repository containing reusable Gemini API, SDK and model-interaction skill packs. The README lists Gemini API development, Gemini API CLI, Live API and Omni Flash skills and describes installation into supported coding assistants; the root LICENSE identifies Apache-2.0. The README's unsupported-project disclaimer does not change the public repository Apache license record.",
        "sources": [
            "https://github.com/google-gemini/gemini-skills",
            "https://raw.githubusercontent.com/google-gemini/gemini-skills/main/README.md",
            "https://raw.githubusercontent.com/google-gemini/gemini-skills/main/LICENSE",
        ],
        "attributes": {
            "vendor": "Google",
            "repository": "google-gemini/gemini-skills",
            "license": "Apache-2.0",
        },
    },
    {
        "id": "repo_adk_docs_github",
        "class": "RepositoryArtifact",
        "label": "google/adk-docs official ADK documentation source repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "summary": "Official public source repository for the Google Agent Development Kit documentation and supporting ADK project assets. The README introduces ADK as an open-source, code-first toolkit for building, evaluating and deploying AI agents; the root LICENSE identifies Apache-2.0. This artifact anchors the public documentation source for the existing ADK framework instance.",
        "sources": [
            "https://github.com/google/adk-docs",
            "https://raw.githubusercontent.com/google/adk-docs/main/README.md",
            "https://raw.githubusercontent.com/google/adk-docs/main/LICENSE",
        ],
        "attributes": {
            "vendor": "Google",
            "repository": "google/adk-docs",
            "license": "Apache-2.0",
        },
    },
]

new_skill = {
    "id": "skill_gemini_api_skills",
    "class": "Skill",
    "label": "Gemini API official Skill pack collection",
    "license_status": "apache-2.0-open-source-repository-verify-license",
    "summary": "Collection of official public skill packs for Gemini API, SDK and model/agent interactions. The repository README groups skills for API application development, shell-based Gemini API CLI use, bidirectional Live API applications and Omni Flash video generation; the corresponding source repository carries the Apache-2.0 license record.",
    "sources": [
        "https://github.com/google-gemini/gemini-skills",
        "https://raw.githubusercontent.com/google-gemini/gemini-skills/main/README.md",
        "https://raw.githubusercontent.com/google-gemini/gemini-skills/main/LICENSE",
    ],
    "attributes": {
        "vendor": "Google",
        "framework": "Gemini API / Gemini SDK",
        "license": "Apache-2.0",
    },
}

new_instances = new_repos + [new_skill]

new_relations = [
    {
        "source_id": "class:RepositoryArtifact",
        "source_label": "class:RepositoryArtifact",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "repo_agents_cli_github",
        "target_label": new_repos[0]["label"],
        "channel_or_note": "TBox class membership; official ADK Agents CLI source repository.",
    },
    {
        "source_id": "product_adk_cli",
        "source_label": by_id["product_adk_cli"]["label"],
        "relation": "bundles",
        "relation_label": "捆绑",
        "target_id": "repo_agents_cli_github",
        "target_label": new_repos[0]["label"],
        "channel_or_note": "The ADK Agents CLI product corresponds to its official source repository artifact.",
    },
    {
        "source_id": "class:RepositoryArtifact",
        "source_label": "class:RepositoryArtifact",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "repo_adk_web_github",
        "target_label": new_repos[1]["label"],
        "channel_or_note": "TBox class membership; repository artifact for the existing ADK web development surface.",
    },
    {
        "source_id": "surface_adk_web_interface",
        "source_label": by_id["surface_adk_web_interface"]["label"],
        "relation": "bundles",
        "relation_label": "捆绑",
        "target_id": "repo_adk_web_github",
        "target_label": new_repos[1]["label"],
        "channel_or_note": "The ADK web development surface corresponds to its official source repository artifact.",
    },
    {
        "source_id": "class:Skill",
        "source_label": "class:Skill",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "skill_gemini_api_skills",
        "target_label": new_skill["label"],
        "channel_or_note": "TBox class membership; official public Gemini API skill pack collection.",
    },
    {
        "source_id": "class:RepositoryArtifact",
        "source_label": "class:RepositoryArtifact",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "repo_gemini_skills_github",
        "target_label": new_repos[2]["label"],
        "channel_or_note": "TBox class membership; official public Gemini skills source repository.",
    },
    {
        "source_id": "skill_gemini_api_skills",
        "source_label": new_skill["label"],
        "relation": "documented_by",
        "relation_label": "由公开文档说明",
        "target_id": "repo_gemini_skills_github",
        "target_label": new_repos[2]["label"],
        "channel_or_note": "The skill pack collection is documented and anchored by its official source repository README and LICENSE.",
    },
    {
        "source_id": "class:RepositoryArtifact",
        "source_label": "class:RepositoryArtifact",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "repo_adk_docs_github",
        "target_label": new_repos[3]["label"],
        "channel_or_note": "TBox class membership; official ADK documentation source repository.",
    },
    {
        "source_id": "repo_adk_docs_github",
        "source_label": new_repos[3]["label"],
        "relation": "documented_by",
        "relation_label": "由公开文档说明",
        "target_id": "agent_google_adk",
        "target_label": by_id["agent_google_adk"]["label"],
        "channel_or_note": "The ADK documentation repository anchors the existing ADK framework documentation entry.",
    },
]

for item in new_instances:
    if item["id"] in existing_ids:
        raise SystemExit(f"Duplicate instance id: {item['id']}")
    if item["label"].lower() in existing_labels:
        raise SystemExit(f"Duplicate instance label: {item['label']}")
    instances.append(item)
    existing_ids.add(item["id"])
    existing_labels.add(item["label"].lower())

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_keys:
        raise SystemExit(f"Duplicate relation: {key}")
    if rel["target_id"] not in by_id and rel["target_id"] not in {x["id"] for x in new_instances}:
        raise SystemExit(f"Missing target: {rel['target_id']}")
    relations.append(rel)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added instances={len(new_instances)} relations={len(new_relations)} total_instances={len(instances)} total_relations={len(relations)}")
