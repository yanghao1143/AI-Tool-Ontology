#!/usr/bin/env python3
"""Pure-Python ontology reasoner and consistency report builder.

This module performs controlled TBox checks, class hierarchy closure, relation
domain/range validation, rule closure and derived-edge reporting. It does not
call any LLM, external model, vector service or GPU runtime.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict, deque
from datetime import datetime, timezone as tz
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY_JSON = ROOT / "claude_code_ontology.json"
TBOX_JSON = ROOT / "tbox_definition.json"
REPORT_JSON = ROOT / "reasoner_report.json"
REPORT_MD = ROOT / "docs" / "reasoner-report.md"
DERIVED_JSON = ROOT / "reasoner_derived_relations.json"

ROOT_CLASSES = {"Product", "Capability", "Protocol", "SecurityBoundary", "RepositoryArtifact"}
RELATION_DOMAIN_OVERRIDES = {"instance_of"}
NON_INSTANCE_RELATIONS = {"instance_of", "documented_by"}


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def ancestors(class_id: str, parents: dict[str, str | None]) -> set[str]:
    seen: set[str] = set()
    current = class_id
    while current and current not in seen:
        seen.add(current)
        current = parents.get(current)
    return seen


def classify_endpoint(instance: dict[str, Any], relation: str, side: str) -> str:
    if relation == "instance_of":
        return "Class" if side == "source" else "Instance"
    if relation == "documented_by":
        return "Instance" if side == "source" else "RepositoryArtifact"
    return instance.get("class", "<missing-class>")


def build_class_hierarchy(tbox: dict[str, Any]) -> tuple[dict[str, str | None], dict[str, list[str]], list[dict[str, str]]]:
    parents: dict[str, str | None] = {}
    children: dict[str, list[str]] = defaultdict(list)
    cycles: list[dict[str, str]] = []
    for cls in tbox.get("classes", []):
        parents[cls["id"]] = cls.get("parent")
    for cls_id, parent in parents.items():
        if parent:
            children[parent].append(cls_id)
    for start in parents:
        seen: list[str] = []
        current: str | None = start
        while current:
            if current in seen:
                cycles.append({"class": start, "cycle": " -> ".join(seen[seen.index(current):] + [current])})
                break
            seen.append(current)
            current = parents.get(current)
    return parents, dict(children), cycles


def compatible(actual: str, expected: str, parents: dict[str, str | None]) -> bool:
    if actual == expected:
        return True
    return expected in ancestors(actual, parents)


def collect_rule_closure(instances: list[dict[str, Any]], relations: list[dict[str, Any]], parents: dict[str, str | None]) -> list[dict[str, Any]]:
    by_id = {item["id"]: item for item in instances}
    derived: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()

    def add(source_id: str, relation: str, target_id: str, rule: str, note: str) -> None:
        key = (source_id, relation, target_id)
        if key in seen or source_id == target_id:
            return
        source = by_id.get(source_id)
        target = by_id.get(target_id)
        if not source or not target:
            return
        seen.add(key)
        derived.append({
            "source_id": source_id,
            "source_label": source.get("label", source_id),
            "source_class": source.get("class"),
            "relation": relation,
            "relation_label": relation,
            "target_id": target_id,
            "target_label": target.get("label", target_id),
            "target_class": target.get("class"),
            "derived_by_rule": rule,
            "channel_or_note": note,
        })

    direct: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rel in relations:
        direct[rel["relation"]].append(rel)

    # Vendor -> Product/Service: surface ModelService as an offered backend capability.
    for offer in direct.get("offers", []):
        target = by_id.get(offer["target_id"])
        if target and target.get("class") == "ModelService":
            add(offer["source_id"], "offers", offer["target_id"], "vendor-offers-model-service", "Vendor offers the model service exposed through this product line.")

    # Backend serving chain: ModelService serves CodingAgent; CodingAgent communicates with or integrates with SDK/Surface.
    for backend in direct.get("serves_backend_for", []):
        agent = by_id.get(backend["target_id"])
        service = by_id.get(backend["source_id"])
        if agent and service:
            add(agent["id"], "communicates_with", service["id"], "agent-uses-model-backend", "Coding agent reaches the model service recorded as its backend.")
        for rel in direct.get("integrates_with", []):
            if rel["source_id"] == backend["target_id"]:
                other = by_id.get(rel["target_id"])
                if other and other.get("class") in {"AgentSDK", "ClientSDK", "APISurface", "Surface"}:
                    add(backend["source_id"], "integrates_with", other["id"], "backend-shares-agent-sdk-surface", "Backend reaches the SDK or surface integrated by its serving agent.")

    # Protocol used by an agent/SDK; implementors connect via the same protocol.
    for rel in direct.get("connects_via", []):
        protocol = by_id.get(rel["target_id"])
        if protocol and protocol.get("class") in {"Protocol", "Channel"}:
            for impl in direct.get("implements", []):
                if protocol["id"] == impl["target_id"]:
                    add(rel["source_id"], "integrates_with", impl["source_id"], "agent-uses-protocol-implementation", "Agent connects through a component implementing the recorded protocol.")

    return derived


def reason(ontology: dict[str, Any], tbox: dict[str, Any]) -> dict[str, Any]:
    instances = ontology.get("instances", [])
    relations = ontology.get("relations", [])
    instance_map = {item["id"]: item for item in instances}
    tbox_classes = {item["id"]: item for item in tbox.get("classes", [])}
    tbox_relations = {item["id"]: item for item in tbox.get("relation_types", [])}
    parents, children, cycles = build_class_hierarchy(tbox)

    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    info: list[dict[str, Any]] = []
    duplicate: list[dict[str, str]] = []
    relation_keys: set[tuple[str, str, str]] = set()

    # Class hierarchy closure.
    closure: dict[str, list[str]] = {cls_id: sorted(ancestors(cls_id, parents) - {cls_id}) for cls_id in tbox_classes}
    for cls_id, ancestor_list in closure.items():
        if ancestor_list:
            info.append({"code": "class-ancestor", "message": f"{cls_id} inherits {', '.join(ancestor_list)}"})

    # Instance and relation checks.
    for item in instances:
        if item.get("class") not in tbox_classes:
            errors.append({"code": "instance-class-unknown", "message": f"{item.get('id')}: unknown class {item.get('class')}"})

    for rel in relations:
        key = (rel.get("source_id", ""), rel.get("relation", ""), rel.get("target_id", ""))
        if key in relation_keys:
            duplicate.append({"source_id": key[0], "relation": key[1], "target_id": key[2]})
        relation_keys.add(key)

        relation_id = rel.get("relation", "")
        signature = tbox_relations.get(relation_id)
        if not signature:
            errors.append({"code": "relation-unknown", "message": f"{key[0]} -> {relation_id} -> {key[2]}: unknown TBox relation"})
            continue

        source = instance_map.get(rel.get("source_id"))
        target = instance_map.get(rel.get("target_id"))

        if relation_id == "instance_of":
            if not rel.get("source_id", "").removeprefix("class:") in tbox_classes:
                errors.append({"code": "instance-of-class-unknown", "message": f"Unknown TBox class edge source {rel.get('source_id')}"})
            if not target:
                errors.append({"code": "instance-of-target-missing", "message": f"Instance edge target {rel.get('target_id')} does not exist"})
            continue

        if not source:
            errors.append({"code": "relation-source-missing", "message": f"Missing source {rel.get('source_id')}"})
        if not target:
            errors.append({"code": "relation-target-missing", "message": f"Missing target {rel.get('target_id')}"})
        if not source or not target:
            continue

        expected_source = signature.get("domain")
        expected_target = signature.get("range")
        actual_source = classify_endpoint(source, relation_id, "source")
        actual_target = classify_endpoint(target, relation_id, "target")

        if expected_source and actual_source not in {"Class", "Instance"} and not compatible(actual_source, expected_source, parents):
            warnings.append({"code": "relation-domain-mismatch", "message": f"{source['id']} ({actual_source}) as {relation_id} source does not match TBox domain {expected_source}"})
        if expected_target and actual_target not in {"Class", "Instance"} and not compatible(actual_target, expected_target, parents):
            warnings.append({"code": "relation-range-mismatch", "message": f"{target['id']} ({actual_target}) as {relation_id} target does not match TBox range {expected_target}"})

    derived = collect_rule_closure(instances, relations, parents)

    counts = Counter(rel["relation"] for rel in relations)
    class_counts = Counter(item["class"] for item in instances)
    report = {
        "generated_at": datetime.now(tz.utc).isoformat(),
        "engine": "pure-python-rule-reasoner",
        "model_required": False,
        "counts": {
            "instances": len(instances),
            "relations": len(relations),
            "boundaries": len(ontology.get("boundaries", [])),
            "tbox_classes": len(tbox_classes),
            "tbox_relations": len(tbox_relations),
            "errors": len(errors),
            "warnings": len(warnings),
            "duplicate_relations": len(duplicate),
            "derived_relations": len(derived),
            "class_ancestor_edges": sum(len(v) for v in closure.values()),
        },
        "class_hierarchy": closure,
        "class_children": children,
        "rule_closure": derived,
        "errors": errors,
        "warnings": warnings,
        "duplicate_relations": duplicate,
        "info": info,
        "class_counts": dict(sorted(class_counts.items())),
        "relation_counts": dict(sorted(counts.items())),
    }

    REPORT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    DERIVED_JSON.write_text(json.dumps({"generated_at": report["generated_at"], "derived_relations": derived}, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [
        "# 本体推理报告",
        "",
        "本报告由纯 Python 规则推理模块生成；不调用 LLM、模型 API、向量服务或 GPU。",
        "",
        "## 规模与结论",
        "",
        "| 项目 | 数值 |",
        "| --- | --- |",
        f"| 实例 | {report['counts']['instances']} |",
        f"| 原始关系 | {report['counts']['relations']} |",
        f"| 边界规则 | {report['counts']['boundaries']} |",
        f"| TBox 类 | {report['counts']['tbox_classes']} |",
        f"| TBox 关系 | {report['counts']['tbox_relations']} |",
        f"| 错误 | {report['counts']['errors']} |",
        f"| 警告 | {report['counts']['warnings']} |",
        f"| 重复关系 | {report['counts']['duplicate_relations']} |",
        f"| 规则推导关系 | {report['counts']['derived_relations']} |",
        "",
        "## 类层级闭包",
        "",
        "| 类 | 祖先类 |",
        "| --- | --- |",
    ]
    for cls_id, ancestor_list in sorted(closure.items()):
        lines.append(f"| {cls_id} | {', '.join(ancestor_list) if ancestor_list else '—'} |")
    lines += ["", "## 错误", ""]
    if errors:
        lines += ["| 代码 | 说明 |", "| --- | --- |"]
        lines += [f"| {item['code']} | {item['message']} |" for item in errors]
    else:
        lines.append("无阻断错误。")
    lines += ["", "## 域值域警告", ""]
    if warnings:
        lines += ["| 代码 | 说明 |", "| --- | --- |"]
        lines += [f"| {item['code']} | {item['message']} |" for item in warnings[:200]]
        if len(warnings) > 200:
            lines.append("仅展示前 200 条；完整明细见 `reasoner_report.json`。")
    else:
        lines.append("无域值域警告。")
    lines += ["", "## 规则推导样例", ""]
    if derived:
        lines += ["| 来源 | 关系 | 目标 | 规则 |", "| --- | --- | --- | --- |"]
        for item in derived[:50]:
            lines.append(f"| {item['source_label']} | {item['relation']} | {item['target_label']} | {item['derived_by_rule']} |")
    else:
        lines.append("本轮没有规则推导边。")
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report


def main() -> None:
    ontology = load_json(ONTOLOGY_JSON)
    tbox = load_json(TBOX_JSON)
    report = reason(ontology, tbox)
    print(
        f"instances={report['counts']['instances']} relations={report['counts']['relations']} "
        f"errors={report['counts']['errors']} warnings={report['counts']['warnings']} "
        f"duplicates={report['counts']['duplicate_relations']} derived={report['counts']['derived_relations']}"
    )
    if report["counts"]["errors"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
