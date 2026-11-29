#!/usr/bin/env python3
"""Round132 (15 phase): VS Code official-doc selection, session group and math rendering facts.

Deduped by instance id, label and relation triple against disk latest JSON.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

DOC_VSCODE = "https://code.claude.com/docs/en/vs-code"

entries = [
    (
        "doc_vscode_attach_selection_setting_context",
        "Capability",
        "VS Code Attach Selection：选中文本自动进入上下文，可关闭或移除单项选择",
        "VS Code 面板默认把编辑器选中文本作为上下文；Attach Selection 设置可关闭该行为（需 Claude Code v2.1.300 或更高版本）；要移除某一项选择，点击选择行数旁的 X。",
        "official-doc-derived",
        [("integrates_with", "surface_vscode")],
        DOC_VSCODE,
        "selection context inclusion toggle and per-selection removal",
    ),
    (
        "doc_vscode_session_group_rightclick_one_group",
        "Surface",
        "VS Code 会话分组：右键创建/移入/移出分组；同一会话同时只属于一个分组",
        "在会话列表右键某一会话，可新建分组、移入既有分组或从分组移除；每个会话在同一时间只归属于一个分组。",
        "official-doc-derived",
        [("integrates_with", "surface_vscode"), ("integrates_with", "entry_2_1_281_vscode_session_list_arrow_keys_archive")],
        DOC_VSCODE,
        "right-click session grouping; one group per session",
    ),
    (
        "doc_vscode_latex_math_panel_rendering",
        "Capability",
        "VS Code 面板 LaTeX 数学渲染：独立行块公式与同行内联公式规则",
        "展示型数学公式为独立成行的 $$ … $$ 或 \\[ … \\] 块，或 math 语言围栏代码块；内联公式为在同一行内开闭的 $…$ 或 \\(…\\)；面板不把行内公式误判为块级数学。",
        "official-doc-derived",
        [("integrates_with", "surface_vscode")],
        DOC_VSCODE,
        "display and inline LaTeX math detection in VS Code panel",
    ),
]

batch_ids = {e[0] for e in entries}
anchor_ids = {i["id"] for i in ont["instances"]}
missing = sorted(({t for _, _, _, _, _, anchors, _, _ in entries for _, t in anchors} - anchor_ids) - batch_ids)
if missing:
    raise SystemExit(f"missing anchors: {missing}")

added_inst = 0
added_rel = 0
for (iid, cls, label, summary, license_status, anchors, source, note) in entries:
    if iid in existing or label in labels:
        continue
    inst = {
        "id": iid,
        "class": cls,
        "label": label,
        "license_status": license_status,
        "summary": summary,
        "sources": [source],
        "attributes": {"concept": label, "area": "vscode-extension"},
    }
    ont["instances"].append(inst)
    existing[iid] = inst
    added_inst += 1
    for rel, target in anchors:
        triple = (iid, rel, target)
        if triple in triples:
            continue
        ont["relations"].append({
            "source_id": iid,
            "source_label": label,
            "relation": rel,
            "relation_label": rel,
            "target_id": target,
            "target_label": target,
            "channel_or_note": note,
        })
        triples.add(triple)
        added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"totals instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont.get('boundaries', []))}")
