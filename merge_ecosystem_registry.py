#!/usr/bin/env python3
"""Merge a candidate ecosystem registry into the formal ABox under controlled TBox rules.

The registry may add instances and business relations only. It must not define new
TBox classes, relation types, or boundary rules. TBox definitions live in
`tbox_definition.json` and are synced into ontology metadata by the validation/build flow.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY_JSON = ROOT / "claude_code_ontology.json"
RELATIONS_CSV = ROOT / "claude_code_relations.csv"
BOUNDARIES_CSV = ROOT / "claude_code_boundaries.csv"
REGISTRY_JSON = ROOT / "ecosystem_registry.json"
TBOX_JSON = ROOT / "tbox_definition.json"


def reject_tbox_override(registry: dict) -> None:
    updates = registry.get("ontology_updates", {})
    forbidden = ["new_classes", "new_relation_types"]
    for field in forbidden:
        if updates.get(field):
            raise ValueError(f"Registry must not define TBox {field}; update tbox_definition.json through controlled review.")
    if registry.get("boundaries"):
        raise ValueError("Registry must not override boundary rules; boundary definitions belong to the controlled TBox governance layer.")


def main() -> None:
    ontology = json.loads(ONTOLOGY_JSON.read_text(encoding="utf-8"))
    registry = json.loads(REGISTRY_JSON.read_text(encoding="utf-8"))
    tbox = json.loads(TBOX_JSON.read_text(encoding="utf-8"))
    reject_tbox_override(registry)

    allowed_classes = {item["id"] for item in tbox["classes"]}
    allowed_relations = {item["id"] for item in tbox["relation_types"]}

    updates = registry.get("ontology_updates", {})
    if updates.get("title"):
        ontology["ontology"]["title"] = updates["title"]

    # Keep TBox metadata aligned with the controlled definition; candidate data cannot extend it.
    ontology["ontology"]["classes"] = tbox["classes"]
    ontology["ontology"]["relation_types"] = tbox["relation_types"]

    instances = {item["id"]: item for item in ontology.get("instances", [])}
    for item in registry.get("instances", []):
        if item.get("class") not in allowed_classes:
            raise ValueError(f"Instance {item.get('id')} uses unknown TBox class {item.get('class')}")
        instances.setdefault(item["id"], item)
    ontology["instances"] = list(instances.values())

    relations: dict[tuple[str, str, str], dict] = {}
    for rel in ontology.get("relations", []):
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        relations[key] = rel

    labels = {item["id"]: item["label"] for item in ontology["instances"]}
    rel_label_map = {r["id"]: r["label"] for r in ontology["ontology"]["relation_types"]}

    for source_id, relation, target_id, note in registry.get("relations", []):
        if relation not in allowed_relations:
            raise ValueError(f"Registry relation {relation} is outside controlled TBox")
        if relation != "instance_of":
            if source_id not in labels or target_id not in labels:
                raise ValueError(f"Business relation endpoint missing: {source_id} -> {relation} -> {target_id}")
        key = (source_id, relation, target_id)
        relations[key] = {
            "source_id": source_id,
            "source_label": labels.get(source_id, source_id),
            "relation": relation,
            "relation_label": rel_label_map.get(relation, relation.replace("_", " ")),
            "target_id": target_id,
            "target_label": labels.get(target_id, target_id),
            "channel_or_note": note,
        }
    ontology["relations"] = list(relations.values())

    boundaries = {b["boundary_id"]: b for b in ontology.get("boundaries", [])}
    ontology["boundaries"] = list(boundaries.values())

    ONTOLOGY_JSON.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    with RELATIONS_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["source_id", "source_label", "relation", "relation_label", "target_id", "target_label", "channel_or_note"])
        for rel in ontology["relations"]:
            writer.writerow([
                rel["source_id"], rel["source_label"], rel["relation"], rel["relation_label"],
                rel["target_id"], rel["target_label"], rel["channel_or_note"],
            ])

    with BOUNDARIES_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(ontology["boundaries"][0].keys()))
        writer.writeheader()
        writer.writerows(ontology["boundaries"])

    missing_sources = [i["id"] for i in ontology["instances"] if not i.get("sources")]
    missing_targets = [
        rel for rel in ontology["relations"]
        if rel["relation"] != "instance_of" and (rel["target_id"] not in labels or rel["source_id"] not in labels)
    ]

    print(f"instances={len(ontology['instances'])}")
    print(f"relations={len(ontology['relations'])}")
    print(f"boundaries={len(ontology['boundaries'])}")
    print(f"missing_source_instances={len(missing_sources)}")
    print(f"dangling_relations={len(missing_targets)}")
    if missing_targets:
        for rel in missing_targets[:10]:
            print("dangling:", rel["source_id"], rel["relation"], rel["target_id"])


if __name__ == "__main__":
    main()
