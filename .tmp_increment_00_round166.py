#!/usr/bin/env python3
"""Round 166 phase-00 ABox increment: dedupe against fresh disk JSON, then add only
official changelog-derived concepts with closed relations."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

new_instances = [
    {
        "id": "entry_2_1_288_prompt_draft_recovery_up_arrow",
        "class": "Capability",
        "label": "Ctrl+C 清空提示词后的草稿恢复：空提示词按 ↑ 找回草稿（含粘贴文本与图片）",
        "license_status": "official-public-changelog-entry",
        "summary": "Official 2.1.288 changelog: after a prompt is cleared with Ctrl+C, pressing Up on the empty prompt restores the draft, including pasted text and attached images. This covers terminal input draft recovery only; it does not restore sent session turns or filesystem files.",
        "permissions": "公开 changelog 描述的界面行为；账号、模型、配额与运行权限以官方文档和托管策略为准。",
        "sources": [CHANGELOG],
        "attributes": {
            "provenance_timestamp": now,
            "version": "2.1.288",
            "topic": "Prompt draft recovery after Ctrl+C: Up on empty prompt restores pasted text and images",
            "provenance_source": "official-changelog",
        },
    },
    {
        "id": "entry_2_1_326_mod_box_text_layout_props",
        "class": "Capability",
        "label": "Mod Box/Text 布局属性：Box overflowX=scroll；Text maxLines 与 wrap=clip",
        "license_status": "official-public-changelog-entry",
        "summary": "Official 2.1.326 changelog: a Mod Box accepts overflowX=\"scroll\", and a Mod Text accepts maxLines and wrap=\"clip\" for clipped wrapped text. These are Mod UI layout properties only; no internal renderer implementation, source structure, or model detail is recorded.",
        "permissions": "公开 changelog 描述的 Mod UI 属性；Mod 运行时与宿主界面的权限边界以官方插件文档为准。",
        "sources": [CHANGELOG],
        "attributes": {
            "provenance_timestamp": now,
            "version": "2.1.326",
            "topic": "Mod Box overflowX scroll; Mod Text maxLines and wrap clip layout properties",
            "provenance_source": "official-changelog",
        },
    },
]

new_relations = [
    {
        "source_id": "class:Capability",
        "relation": "instance_of",
        "target_id": "entry_2_1_288_prompt_draft_recovery_up_arrow",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "surface_terminal_cli",
        "relation": "integrates_with",
        "target_id": "entry_2_1_288_prompt_draft_recovery_up_arrow",
        "channel_or_note": "changelog 2.1.288 entry; anchored to existing Terminal CLI surface",
    },
    {
        "source_id": "class:Capability",
        "relation": "instance_of",
        "target_id": "entry_2_1_326_mod_box_text_layout_props",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_mod_ui_layout_text_markdown_code_box_input",
        "relation": "integrates_with",
        "target_id": "entry_2_1_326_mod_box_text_layout_props",
        "channel_or_note": "changelog 2.1.326 entry; anchored to existing Mod UI elements reference",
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
        missing = [f for f in ("id", "class", "label", "license_status", "summary", "sources") if not inst.get(f)]
        if missing:
            raise SystemExit(f"reject {inst['id']}: missing {missing}")
        instances[inst["id"]] = inst
        added_instances.append(inst)

    anchors = {i["id"] for i in instances.values()}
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
