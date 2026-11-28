#!/usr/bin/env python3
"""Validate the formal ontology against the controlled TBox definition.

The TBox file defines classes, relation signatures, standard terms and validation
rules. Candidate registries may add ABox instances only after mapping to this TBox.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
ONTOLOGY_JSON = ROOT / "claude_code_ontology.json"
TBOX_JSON = ROOT / "tbox_definition.json"
REPORT_JSON = ROOT / "validation_report.json"
REPORT_MD = ROOT / "docs" / "validation-report.md"

REQUIRED_INSTANCE_FIELDS = ["id", "class", "label", "license_status", "summary", "sources"]


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    ontology = load_json(ONTOLOGY_JSON)
    tbox = load_json(TBOX_JSON)

    tbox_classes = {item["id"] for item in tbox["classes"]}
    tbox_relations = {item["id"] for item in tbox["relation_types"]}
    instances = {item["id"]: item for item in ontology.get("instances", [])}
    relations = ontology.get("relations", [])

    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    # Existing metadata classes should agree with the controlled TBox.
    metadata_classes = {item["id"] for item in ontology["ontology"].get("classes", [])}
    for missing in sorted(tbox_classes - metadata_classes):
        warnings.append({"code": "metadata-class-missing", "message": f"TBox class {missing} is not registered in ontology metadata"})
    for extra in sorted(metadata_classes - tbox_classes):
        errors.append({"code": "metadata-class-unknown", "message": f"Metadata class {extra} is outside controlled TBox"})

    metadata_relations = {item["id"] for item in ontology["ontology"].get("relation_types", [])}
    for missing in sorted(tbox_relations - metadata_relations):
        warnings.append({"code": "metadata-relation-missing", "message": f"TBox relation {missing} is not registered in ontology metadata"})
    for extra in sorted(metadata_relations - tbox_relations):
        errors.append({"code": "metadata-relation-unknown", "message": f"Metadata relation {extra} is outside controlled TBox"})

    for item in ontology.get("instances", []):
        missing_fields = [field for field in REQUIRED_INSTANCE_FIELDS if not item.get(field)]
        if missing_fields:
            warnings.append({"code": "instance-field-missing", "message": f"{item.get('id', '<unknown>')}: missing {', '.join(missing_fields)}"})
        if item.get("class") not in tbox_classes:
            errors.append({"code": "instance-class-unknown", "message": f"{item.get('id', '<unknown>')}: class {item.get('class')} is outside TBox"})
        if not isinstance(item.get("sources", []), list):
            errors.append({"code": "instance-sources-type", "message": f"{item.get('id', '<unknown>')}: sources must be a list"})
        elif item.get("sources") == []:
            warnings.append({"code": "instance-source-missing", "message": f"{item.get('id')}: no public source URL; keep in evidence-backlog rather than treating as newly sourced fact"})

    relation_keys: set[tuple[str, str, str]] = set()
    duplicate_relations: list[tuple[str, str, str]] = []
    for rel in relations:
        key = (rel.get("source_id", ""), rel.get("relation", ""), rel.get("target_id", ""))
        if key in relation_keys:
            duplicate_relations.append(key)
        relation_keys.add(key)

        relation = rel.get("relation")
        if relation not in tbox_relations:
            errors.append({"code": "relation-unknown", "message": f"{key[0]} -> {key[1]} -> {key[2]}: relation {relation} is outside TBox"})
            continue

        if relation == "instance_of":
            source_class = rel.get("source_id", "").removeprefix("class:")
            if source_class not in tbox_classes:
                errors.append({"code": "instance-of-class-unknown", "message": f"归类边 source class {source_class} is outside TBox"})
            if rel.get("target_id") not in instances:
                errors.append({"code": "instance-of-target-missing", "message": f"归类边 target {rel.get('target_id')} does not exist"})
            continue

        if rel.get("source_id") not in instances:
            errors.append({"code": "relation-source-missing", "message": f"业务关系 source {rel.get('source_id')} does not exist"})
        if rel.get("target_id") not in instances:
            errors.append({"code": "relation-target-missing", "message": f"业务关系 target {rel.get('target_id')} does not exist"})

    class_counts = Counter(item["class"] for item in ontology.get("instances", []))
    relation_counts = Counter(rel["relation"] for rel in relations)

    report = {
        "counts": {
            "instances": len(instances),
            "relations": len(relations),
            "boundaries": len(ontology.get("boundaries", [])),
            "tbox_classes": len(tbox_classes),
            "tbox_relations": len(tbox_relations),
            "errors": len(errors),
            "warnings": len(warnings),
            "duplicate_relations": len(duplicate_relations),
        },
        "class_counts": dict(sorted(class_counts.items())),
        "relation_counts": dict(sorted(relation_counts.items())),
        "errors": errors,
        "warnings": warnings,
        "duplicate_relations": [{"source_id": a, "relation": b, "target_id": c} for a, b, c in duplicate_relations],
    }
    REPORT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [
        "# 本体校验报告",
        "",
        "## 规模概览",
        "",
        "| 项目 | 数值 |",
        "| --- | --- |",
        f"| 实例 | {report['counts']['instances']} |",
        f"| 业务与归类关系 | {report['counts']['relations']} |",
        f"| 边界规则 | {report['counts']['boundaries']} |",
        f"| TBox 类 | {report['counts']['tbox_classes']} |",
        f"| TBox 关系 | {report['counts']['tbox_relations']} |",
        f"| 错误 | {report['counts']['errors']} |",
        f"| 警告 | {report['counts']['warnings']} |",
        f"| 重复关系 | {report['counts']['duplicate_relations']} |",
        "",
        "## 错误",
        "",
    ]
    if errors:
        lines += ["| 代码 | 说明 |", "| --- | --- |"]
        lines += [f"| {item['code']} | {item['message']} |" for item in errors]
    else:
        lines.append("无阻断错误。")
    lines += ["", "## 警告", ""]
    if warnings:
        lines += ["| 代码 | 说明 |", "| --- | --- |"]
        lines += [f"| {item['code']} | {item['message']} |" for item in warnings[:200]]
        if len(warnings) > 200:
            lines.append(f"仅展示前 200 条；完整明细见 `validation_report.json`。")
    else:
        lines.append("无警告。")
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"instances={len(instances)} relations={len(relations)} errors={len(errors)} warnings={len(warnings)} duplicates={len(duplicate_relations)}")
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
