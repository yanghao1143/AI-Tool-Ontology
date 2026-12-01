#!/usr/bin/env python3
"""Phase 35 round 197: append verified settings-reference boundary concepts.

Concepts sourced only from the official public settings-reference documentation;
duplicates are skipped by instance id, label, and relation triple before write.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

SETTINGS_REF = "https://code.claude.com/docs/en/settings-reference"

new_instances = [
    {
        "id": "doc_settings_sandbox_path_prefix_resolution",
        "class": "SecurityBoundary",
        "label": "Sandbox filesystem rule path prefixes: / absolute, ~/ home, ./ project-root for project settings or ~/.claude for user settings",
        "license_status": "official-public-docs-derived",
        "summary": "Official settings-reference: paths in allowWrite, denyWrite, denyRead, allowRead and credentials.files resolve by prefix. A leading / denotes an absolute filesystem-root path; ~/ resolves relative to the home directory; ./ or no prefix resolves relative to the project root for project settings, or to ~/.claude for user settings. The prefix decides how a rule path matches a sandboxed command's filesystem access before any allow/deny decision.",
        "sources": [SETTINGS_REF],
        "attributes": {
            "topic": "sandbox-filesystem-rule-path-prefix-resolution",
            "prefixes": ["/", "~/", "./"],
            "boundary": "prefix resolution differs between project settings (project root) and user settings (~/.claude); matching location is resolved before the rule allow/deny verdict.",
        },
    },
    {
        "id": "doc_footer_badge_link_constraints",
        "class": "SecurityBoundary",
        "label": "Footer badge link constraints: locked template origin, 2048-char drop, scheme allowlist, 28-column label truncation, max five badges",
        "license_status": "official-public-docs-derived",
        "summary": "Official settings-reference: each footerLinksRegexes entry's URL, label and badge count are bounded. Captured values are URL-encoded and the constructed URL must share the template's literal origin; a capture may fill a path segment or query value but cannot change where the link points. Constructed URLs longer than 2048 characters are dropped. The scheme must be https, http, or a recognized editor/workspace deep-link scheme. The label defaults to the matched text and is truncated to 28 display columns; at most five badges render, and the oldest badge is displaced by newer matches.",
        "sources": [SETTINGS_REF],
        "attributes": {
            "topic": "footer-badge-link-safety-constraints",
            "max_badges": 5,
            "max_url_length_chars": 2048,
            "label_truncation_columns": 28,
            "boundary": "captures cannot redirect origin; oversized links, disallowed schemes and excess badges are dropped rather than rendered.",
        },
    },
    {
        "id": "doc_sandbox_mask_entry_extract_decode_fields",
        "class": "SecurityBoundary",
        "label": "Mask entry fields: extract regex group-1 capture, decode, mutually exclusive; whole-content sentinel by default; macOS isolation denies before extract/decode",
        "license_status": "official-public-docs-derived",
        "summary": "Official settings-reference: a sandbox mask entry accepts optional extract and decode fields. Without extract or decode, Claude Code replaces the entire file content or environment value with one sentinel. extract is a regular expression with at least one capturing group and masks only the text captured by group 1 of each match, leaving the rest parseable; extract and decode cannot be combined on the same entry. On macOS with filesystem isolation on, Claude Code applies a mask entry as a deny rule before extract or decode runs.",
        "sources": [SETTINGS_REF],
        "attributes": {
            "topic": "sandbox-mask-entry-extract-decode-field-semantics",
            "fields": ["extract", "decode"],
            "boundary": "partial masking preserves surrounding parseable text; extract and decode are exclusive; macOS isolation applies the mask as deny before extraction or decoding.",
        },
    },
]

# (source_id, relation, target_id, note)
relations = [
    (
        "setting_sandbox_fs_allow_write",
        "constrained_by",
        "doc_settings_sandbox_path_prefix_resolution",
        "allowWrite rule paths resolve by the documented prefix before write access is judged.",
    ),
    (
        "setting_sandbox_credentials_files",
        "constrained_by",
        "doc_settings_sandbox_path_prefix_resolution",
        "credentials.files rule paths resolve by the same prefix scheme as read/write filesystem rules.",
    ),
    (
        "doc_settings_sandbox_path_prefix_resolution",
        "integrates_with",
        "settings_user",
        "For user settings, a bare ./ or no prefix resolves to ~/.claude.",
    ),
    (
        "doc_settings_sandbox_path_prefix_resolution",
        "integrates_with",
        "settings_project_shared",
        "For project settings, a bare ./ or no prefix resolves relative to the project root.",
    ),
    (
        "setting_footer_links_regexes",
        "constrained_by",
        "doc_footer_badge_link_constraints",
        "Rendered footer badge links obey origin, length, scheme, label and count limits.",
    ),
    (
        "setting_sandbox_credentials_files",
        "constrained_by",
        "doc_sandbox_mask_entry_extract_decode_fields",
        "File mask entries use the extract/decode field semantics and default whole-content sentinel.",
    ),
    (
        "setting_sandbox_credentials_env_vars",
        "constrained_by",
        "doc_sandbox_mask_entry_extract_decode_fields",
        "Environment variable mask entries use the same extract/decode field semantics and whole-value sentinel default.",
    ),
    (
        "doc_sandbox_mask_entry_extract_decode_fields",
        "constrained_by",
        "doc_sandbox_mask_credentials",
        "Field-level masking semantics sit under the existing sandbox credential masking sentinel and proxy boundary.",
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

# instance_of edges for the new boundary instances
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
