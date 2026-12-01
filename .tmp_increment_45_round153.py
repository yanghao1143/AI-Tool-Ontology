#!/usr/bin/env python3
"""Phase 45 round 153: add only deduped, traceable official documentation concepts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
PROMPT_LIBRARY_URL = "https://code.claude.com/docs/en/prompt-library"

data = json.loads(DATA.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data["instances"]}
relations = data["relations"]
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

rel_type_labels = {rt["id"]: rt["label"] for rt in data["ontology"].get("relation_types", [])}

CLI = "claude_code_cli"
RELATED_LINK = "doc_prompt_library_related_workflows_practices_external_blog"

candidates = [
    {
        "id": "doc_prompt_library_collection",
        "class": "IntegrationArtifact",
        "label": "Prompt library: tagged copy-paste prompt starting points collected from official Anthropic guides",
        "license_status": "official-public-documentation-entry",
        "permissions": "公开文档参考入口；提示词本身不携带自动执行授权，实际运行权限仍以当前会话的权限模式、设置与审批规则为准。",
        "summary": (
            "Official public documentation: the prompt library groups copy-paste prompts by task and role as "
            "starting points rather than finished scripts; each prompt exposes its 'why this works' pattern so "
            "the user can adapt it. The collection links Common workflows, Best practices and Anthropic team "
            "usage. Boundary: this records the public reference collection only; prompt execution, internal "
            "recommendation ranking and any hidden scoring are not modeled."
        ),
        "sources": [PROMPT_LIBRARY_URL],
        "attributes": {
            "source_page": PROMPT_LIBRARY_URL,
            "documentation_status": "official public documentation",
            "concept": "prompt-library-collection",
        },
        "anchor": (CLI, "exposes"),
        "cross": (RELATED_LINK, "integrates_with"),
        "note": "Official prompt-library documentation: public tagged prompt reference collection mounted on the Claude Code CLI.",
    }
]

added_instances = []
added_relations = []

for c in candidates:
    if c["id"] in instances:
        continue
    anchor_id, anchor_rel = c["anchor"]
    cross_id, cross_rel = c["cross"]
    if anchor_id not in instances:
        raise SystemExit(f"Missing anchor {anchor_id} for {c['id']}")
    if cross_id not in instances:
        raise SystemExit(f"Missing cross anchor {cross_id} for {c['id']}")

    instance = {
        "id": c["id"],
        "class": c["class"],
        "label": c["label"],
        "license_status": c["license_status"],
        "permissions": c["permissions"],
        "summary": c["summary"],
        "sources": c["sources"],
        "attributes": c["attributes"],
    }
    instances[c["id"]] = instance
    added_instances.append(instance)

    class_source = f"class:{c['class']}"
    instance_of = {
        "source_id": class_source,
        "source_label": class_source,
        "relation": "instance_of",
        "relation_label": rel_type_labels.get("instance_of", "instance_of"),
        "target_id": c["id"],
        "target_label": c["label"],
        "channel_or_note": "Official TBox class membership edge.",
    }
    anchor_edge = {
        "source_id": anchor_id,
        "source_label": instances[anchor_id]["label"],
        "relation": anchor_rel,
        "relation_label": rel_type_labels.get(anchor_rel, anchor_rel),
        "target_id": c["id"],
        "target_label": c["label"],
        "channel_or_note": c["note"],
    }
    cross_edge = {
        "source_id": c["id"],
        "source_label": c["label"],
        "relation": cross_rel,
        "relation_label": rel_type_labels.get(cross_rel, cross_rel),
        "target_id": cross_id,
        "target_label": instances[cross_id]["label"],
        "channel_or_note": "Mounts the collection onto the existing prompt-library reference-link record.",
    }

    for edge in (instance_of, anchor_edge, cross_edge):
        key = (edge["source_id"], edge["relation"], edge["target_id"])
        if key not in rel_keys:
            relations.append(edge)
            rel_keys.add(key)
            added_relations.append(edge)

data["instances"] = list(instances.values())
data["relations"] = relations

DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

print(
    json.dumps(
        {
            "added_instances": len(added_instances),
            "added_relations": len(added_relations),
            "instances": len(data["instances"]),
            "relations": len(data["relations"]),
            "boundaries": len(data["boundaries"]),
            "ids": [i["id"] for i in added_instances],
        },
        ensure_ascii=False,
        indent=2,
    )
)
