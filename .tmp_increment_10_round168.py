#!/usr/bin/env python3
"""Round 168 phase-10 ABox increment: dedupe against fresh disk JSON, then add
only official Skill documentation-derived concepts with closed relations."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
SKILLS_DOC = "https://code.claude.com/docs/en/skills"

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

new_instances = [
    {
        "id": "skill_frontmatter_display_text_sanitization",
        "class": "Skill",
        "label": "Skill frontmatter 展示文本消毒：去除控制字符并转义尖括号",
        "license_status": "official-public-docs-derived",
        "summary": "Official Skills documentation: Claude Code sanitizes display text supplied by a synced skill, such as its description. Control characters are removed; in Claude-facing text such as the description, angle brackets are escaped so the text cannot imitate Claude Code's internal formatting. Boundary: this records the public sanitization behavior only, not any internal parser or renderer implementation.",
        "permissions": "公开文档描述的 Skill 展示文本处理；账号、组织策略与运行时权限以官方文档和托管配置为准。",
        "sources": [SKILLS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "Skill frontmatter display text sanitization: control characters removed, angle brackets escaped",
            "provenance_source": "official-doc",
            "frontmatter_area": "description and other Claude-facing skill display text",
        },
    },
    {
        "id": "skill_frontmatter_yaml_parse_coercion_rules",
        "class": "Skill",
        "label": "Skill frontmatter YAML 解析规则：未知字段忽略、布尔值兼容写法与坏 YAML 空字段加载",
        "license_status": "official-public-docs-derived",
        "summary": "Official Skills documentation: a frontmatter field name must match the documented table exactly; an unrecognized field is ignored without reporting an error. Boolean fields accept yes, no, on, off, 1 and 0 in any letter case, in addition to true and false. If the YAML between the opening and closing markers does not parse, the skill still loads with no fields set. Boundary: public parsing rules only; no internal parser code or algorithm detail is recorded.",
        "permissions": "公开文档描述的 frontmatter 解析行为；Skill 可见性与工具授权仍受权限流程和托管策略约束。",
        "sources": [SKILLS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "Skill frontmatter unknown-field ignore, boolean coercion and invalid-YAML empty-field loading",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "skill_frontmatter_inert_spec_fields_metadata_map",
        "class": "Skill",
        "label": "Skill Agent Skills 规格惰性字段：license/compatibility 仅接收不执行；metadata 非映射值丢弃",
        "license_status": "official-public-docs-derived",
        "summary": "Official Skills documentation: license records the license covering the skill and compatibility records intended product or prerequisite environment requirements; both are part of the Agent Skills spec, and Claude Code accepts the fields but does not act on their contents. metadata is a free-form YAML map for the author's own tooling; Claude Code does not act on it, and a value that is not a map is dropped. Boundary: this does not infer license compatibility or validate package licenses from these fields.",
        "permissions": "公开文档描述的规格字段语义；真实许可证与开源复用边界须以仓库许可证文件和模型/包卡片为准。",
        "sources": [SKILLS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "Inert Agent Skills license/compatibility fields and metadata non-map dropping",
            "provenance_source": "official-doc",
        },
    },
]

new_relations = [
    {
        "source_id": "class:Skill",
        "relation": "instance_of",
        "target_id": "skill_frontmatter_display_text_sanitization",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "skill_frontmatter_display_text_sanitization",
        "relation": "integrates_with",
        "target_id": "skill_frontmatter_fields",
        "channel_or_note": "Official Skills doc entry anchored to existing Skill frontmatter field group",
    },
    {
        "source_id": "class:Skill",
        "relation": "instance_of",
        "target_id": "skill_frontmatter_yaml_parse_coercion_rules",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "skill_frontmatter_yaml_parse_coercion_rules",
        "relation": "integrates_with",
        "target_id": "skill_frontmatter_fields",
        "channel_or_note": "Official Skills doc entry anchored to existing Skill frontmatter field group",
    },
    {
        "source_id": "class:Skill",
        "relation": "instance_of",
        "target_id": "skill_frontmatter_inert_spec_fields_metadata_map",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "skill_frontmatter_inert_spec_fields_metadata_map",
        "relation": "integrates_with",
        "target_id": "skill_frontmatter_fields",
        "channel_or_note": "Official Skills doc entry anchored to existing Skill frontmatter field group",
    },
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in ontology.get("instances", [])}
    relation_keys = {
        (r["source_id"], r["relation"], r["target_id"])
        for r in ontology.get("relations", [])
    }

    added_instances: list[dict] = []
    added_relations: list[dict] = []

    for inst in new_instances:
        if inst["id"] in instances:
            continue
        missing = [
            f
            for f in ("id", "class", "label", "license_status", "summary", "sources")
            if not inst.get(f)
        ]
        if missing:
            raise SystemExit(f"reject {inst['id']}: missing {missing}")
        instances[inst["id"]] = inst
        added_instances.append(inst)

    anchors = set(instances)
    for rel in new_relations:
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        if key in relation_keys:
            continue
        if rel["relation"] != "instance_of":
            if rel["source_id"] not in anchors or rel["target_id"] not in anchors:
                raise SystemExit(f"reject dangling relation {key}")
        elif rel["target_id"] not in anchors:
            raise SystemExit(f"reject missing instance_of target {rel['target_id']}")
        source_label = instances.get(rel["source_id"], {}).get("label", rel["source_id"])
        target_label = instances[rel["target_id"]]["label"]
        added_relations.append(
            {
                "source_id": rel["source_id"],
                "source_label": source_label,
                "relation": rel["relation"],
                "relation_label": rel["relation"].replace("_", " "),
                "target_id": rel["target_id"],
                "target_label": target_label,
                "channel_or_note": rel["channel_or_note"],
            }
        )
        relation_keys.add(key)

    ontology["instances"] = list(instances.values())
    ontology["relations"] = ontology.get("relations", []) + added_relations

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
    print(f"disk_instances={len(ontology['instances'])} disk_relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
