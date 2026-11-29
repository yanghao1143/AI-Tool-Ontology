#!/usr/bin/env python3
"""45-phase round 89: add verified public-doc concepts absent from disk.

Sources: official public Claude Code documentation fetched this round.
Only concepts not already present are added; duplicates are skipped.
Every new instance hangs off an existing anchor through a whitelisted relation.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

PERMISSIONS_DOC = "https://code.claude.com/docs/en/permissions.md"
MEMORY_DOC = "https://code.claude.com/docs/en/memory.md"

instance_payloads = [
    {
        "id": "doc_perm_approved_path_gitignore_escape",
        "class": "PermissionBoundary",
        "label": "Approved file-path rule escapes gitignore pattern characters so it matches the literal path",
        "license_status": "official-public-docs-derived",
        "permissions": "Public rule-generation boundary: escaping applies only to the path approved through the permission prompt; hand-written rules are not escaped. Approval, sandbox and workspace-trust rules still follow the existing permission entries.",
        "summary": "Official permissions documentation: when a path is approved with \"Yes, and don't ask again\", Claude Code escapes gitignore pattern characters such as [, ] and * in that path, so the generated rule matches only the literal approved path. Rules the user writes themselves are not escaped. The entry hangs off the existing allow-rule anchor and records this path-character boundary only; it does not model the internal rule parser.",
        "sources": [PERMISSIONS_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "approved-path-gitignore-pattern-escape",
            "doc_section": "permission-rule-syntax",
        },
    },
    {
        "id": "doc_rules_user_level_preferences_file",
        "class": "MemoryFile",
        "label": "User-level rules files preferences.md and workflows.md under ~/.claude/rules/ apply across every project",
        "license_status": "official-public-docs-derived",
        "permissions": "Public memory/rules loading boundary: user-level rules load before project rules; neither side overrides the other, and conflicting user/project rules may resolve to either one. The entry records only the named files and scope, not internal rule matching.",
        "summary": "Official memory documentation: personal rules live in ~/.claude/rules/ and apply to every project on the machine; the tree names preferences.md for personal coding preferences and workflows.md for preferred workflows. User-level rules load before project rules, so a project rule appears later in context; the two sets do not override each other. The entry hangs off the existing rules-directory anchor.",
        "sources": [MEMORY_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "user-level-rules-preferences-workflows-files",
            "doc_section": "individual-preferences",
        },
    },
]

business_relations = [
    (
        "doc_perm_approved_path_gitignore_escape",
        "integrates_with",
        "perm_rule_allow",
        "Generated permanent allow rule carries the escaped literal approved path; anchor records the allow-rule surface.",
    ),
    (
        "doc_rules_user_level_preferences_file",
        "integrates_with",
        "mem_rules_directory",
        "Named user-level rules files sit inside the existing rules directory; scope and load order follow the directory anchor.",
    ),
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in ontology["instances"]}
    existing_relations = {
        (r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]
    }

    added_inst = 0
    for item in instance_payloads:
        if item["id"] not in instances:
            instances[item["id"]] = item
            added_inst += 1

    missing = [
        rel
        for rel in business_relations
        if rel[1] != "instance_of"
        and (rel[0] not in instances or rel[2] not in instances)
    ]
    if missing:
        raise SystemExit(f"Missing relation endpoint: {missing[:3]}")

    rel_label_map = {
        r["relation"]: r["relation_label"]
        for r in ontology["relations"]
    }
    added_rel = 0
    for source, relation, target, note in business_relations:
        key = (source, relation, target)
        if key in existing_relations:
            continue
        ontology["relations"].append(
            {
                "source_id": source,
                "source_label": instances[source]["label"],
                "relation": relation,
                "relation_label": rel_label_map.get(
                    relation, relation.replace("_", " ")
                ),
                "target_id": target,
                "target_label": instances[target]["label"],
                "channel_or_note": note,
            }
        )
        added_rel += 1

    ontology["instances"] = list(instances.values())
    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"added_instances={added_inst} added_relations={added_rel}")
    print(
        f"instances={len(ontology['instances'])} relations={len(ontology['relations'])}"
    )


if __name__ == "__main__":
    main()
