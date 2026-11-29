#!/usr/bin/env python3
"""35-minute phase round 45: add verified public documentation concepts."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_FEATURES = "https://code.claude.com/docs/en/features-overview.md"
DOC_WEB = "https://code.claude.com/docs/en/web-quickstart"
DOC_DIRECTORY = "https://code.claude.com/docs/en/claude-directory"
DOC_CLOUD_ENV = "https://code.claude.com/docs/en/cloud-environments"
DOC_WORKS = "https://code.claude.com/docs/en/how-claude-code-works"

NEW_INSTANCES = [
    {
        "id": "doc_feature_setup_overtime_additive_context_layering",
        "class": "Capability",
        "label": "Extension setup grows over time; CLAUDE.md loads additively, while skills, subagents and MCP resolve same-name conflicts by source priority",
        "license_status": "official-public-docs-derived",
        "summary": "Official features-overview documentation: start with project conventions in CLAUDE.md and add skills, subagents, hooks, MCP and plugins as concrete triggers arise. Instruction files contribute additively; same-named skills, subagents and MCP servers resolve by documented source priority. Hooks merge across sources instead of resolving by name.",
        "sources": [DOC_FEATURES],
    },
    {
        "id": "doc_cloud_session_per_task_session_and_branch",
        "class": "Session",
        "label": "Each cloud task receives its own session and branch; the agent pushes the branch at a stopping point for review or follow-up",
        "license_status": "official-public-docs-derived",
        "summary": "Official cloud quickstart: after repository preparation and configured setup script, a cloud task gets its own session and its own branch, so tasks do not block each other. At a stopping point Claude pushes the branch to GitHub; the human reviews the diff, leaves inline comments, opens a PR, or sends another message to continue.",
        "sources": [DOC_WEB, DOC_CLOUD_ENV],
    },
    {
        "id": "doc_cloud_setup_script_network_access_level_boundary",
        "class": "SecurityBoundary",
        "label": "Cloud environment network access level governs session internet access; configured setup script installs dependencies at session preparation",
        "license_status": "official-public-docs-derived",
        "summary": "Official cloud quickstart and cloud-environment documentation: internet access during a cloud session follows the configured environment network access level. When a setup script is configured it runs during repository preparation; package registries available to that level, Ubuntu invocation differences, long retry sleeps and background SessionStart hook moves are documented operational boundaries rather than code facts.",
        "sources": [DOC_WEB, DOC_CLOUD_ENV],
    },
    {
        "id": "doc_directory_project_files_committed_shared_home_files_personal",
        "class": "RepositoryArtifact",
        "label": "Project .claude files are committed to Git and shared; ~/.claude home-directory files remain personal configuration across projects",
        "license_status": "official-public-docs-derived",
        "summary": "Official .claude directory documentation: project-level configuration lives in the repository and is committed to Git to share with teammates. Files under the home-directory ~/.claude path are personal configuration applied across all projects; CLAUDE_CONFIG_DIR changes the effective home-configuration root, and the boundary records file location/ownership, not source code or an open-source license.",
        "sources": [DOC_DIRECTORY],
    },
    {
        "id": "doc_session_plaintext_jsonl_transcript_disk_record",
        "class": "Session",
        "label": "Conversation, tool use and results are written as a plaintext JSONL transcript file on disk during the session",
        "license_status": "official-public-docs-derived",
        "summary": "Official how-Code-works and directory documentation: Claude Code saves the conversation locally as it works. Each message, tool use and result passes through the session transcript and is recorded in a plaintext JSONL file on disk; this entry records the public transcript persistence boundary and its role in resume/continue/branch/fork, not internal transcript encoding details beyond that public statement.",
        "sources": [DOC_WORKS, DOC_DIRECTORY],
    },
]

RELATION_SPECS = [
    (
        "doc_extension_source_precedence_and_hook_merge",
        "integrates_with",
        "doc_feature_setup_overtime_additive_context_layering",
        "Feature-layering growth record mounted on the existing source-priority and hook-merge anchor.",
    ),
    (
        "glossary_cloud_session",
        "integrates_with",
        "doc_cloud_session_per_task_session_and_branch",
        "Per-task session and branch record mounted on the existing cloud-session anchor.",
    ),
    (
        "doc_cloud_env_setup_script_cache",
        "constrained_by",
        "doc_cloud_setup_script_network_access_level_boundary",
        "Setup-script operational boundary constrained by the cloud network-access-level record.",
    ),
    (
        "doc_claude_dir_file_reference",
        "integrates_with",
        "doc_directory_project_files_committed_shared_home_files_personal",
        "Shared-versus-personal configuration location mounted on the existing directory reference anchor.",
    ),
    (
        "session_transcript",
        "integrates_with",
        "doc_session_plaintext_jsonl_transcript_disk_record",
        "Plaintext JSONL on-disk transcript record mounted on the existing transcript session anchor.",
    ),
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

    instance_by_id = {item["id"]: item for item in instances}
    added_relations = []
    for source_id, relation, target_id, note in RELATION_SPECS:
        triple = (source_id, relation, target_id)
        if triple in existing_triples:
            continue
        if source_id not in instance_by_id or target_id not in instance_by_id:
            raise RuntimeError(f"Missing relation endpoint for {triple}")
        relations.append(
            {
                "source_id": source_id,
                "source_label": instance_by_id[source_id]["label"],
                "relation": relation,
                "relation_label": relation.replace("_", " "),
                "target_id": target_id,
                "target_label": instance_by_id[target_id]["label"],
                "channel_or_note": note,
            }
        )
        added_relations.append(relations[-1])

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"added instances={len(added_instances)} "
        f"skipped_instances={len(NEW_INSTANCES) - len(added_instances)}; "
        f"added relations={len(added_relations)} "
        f"skipped_relations={len(RELATION_SPECS) - len(added_relations)}"
    )


if __name__ == "__main__":
    main()
