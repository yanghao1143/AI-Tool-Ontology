#!/usr/bin/env python3
"""35-minute phase round 17: add verified settings, notebook, artifact and changelog entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
SETTINGS = "https://code.claude.com/docs/en/settings-reference.md"
ARTIFACTS = "https://code.claude.com/docs/en/artifacts.md"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

NEW = [
    {
        "id": "setting_spinner_verbs",
        "class": "Capability",
        "label": "`spinnerVerbs`: customize turn-progress spinner verbs and append/replace mode",
        "license_status": "official-public-docs-derived",
        "summary": "Official settings reference: spinnerVerbs supplies an optional verbs array and mode. Append adds verbs to the built-in rotation; replace shows only configured verbs, but an empty verbs array keeps the built-in list. This setting controls only progress wording, not turn state, hooks, model selection or tool approval.",
        "sources": [SETTINGS],
        "attributes": {"fields": ["verbs", "mode"], "mode_values": ["append", "replace"], "empty_replace_boundary": "empty verbs array retains built-in verbs"},
    },
    {
        "id": "fix_notebook_attachment_cell_type_refused",
        "class": "Tool",
        "label": "NotebookEdit refuses changing an attachment-bearing cell to a code cell",
        "license_status": "official-public-docs-derived",
        "summary": "Official 2.1.332 changelog: NotebookEdit no longer saves an invalid notebook when an edit changes a cell's type. Converting a cell that contains attachments to a code cell is refused; the boundary applies to cell type transitions and preserves attachment-bearing notebook structure.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "refused_transition": "attachment-bearing cell to code cell", "tool": "NotebookEdit"},
    },
    {
        "id": "fix_artifact_design_system_file_list_retained",
        "class": "Tool",
        "label": "Artifact deck/design retains migrated design-system README file load list",
        "license_status": "official-public-docs-derived",
        "summary": "Official 2.1.332 changelog: when a long README in a design system moved from standalone Claude Design, Claude previously lost the list of files to load when starting a deck or design; the fix retains that file list. This is an Artifact design-asset preservation boundary, not a separate model or permission rule.",
        "sources": [CHANGELOG, ARTIFACTS],
        "attributes": {"version": "2.1.332", "artifact_context": "deck or design", "preserved_asset": "design-system file load list"},
    },
    {
        "id": "fix_vscode_spinner_verbs_user_managed_settings",
        "class": "Capability",
        "label": "VS Code spinnerVerbs loaded from user and managed settings",
        "license_status": "official-public-docs-derived",
        "summary": "Official 2.1.332 changelog: spinnerVerbs entries supplied through Claude Code user and managed settings were previously ignored in VS Code; the fix applies those configured progress verbs. Managed settings remain a separate policy source, while the key itself controls spinner wording only.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "settings_sources": ["user settings", "managed settings"], "surface": "VS Code"},
    },
]

LINKS = [
    ("setting_spinner_verbs", "integrates_with", "settings_precedence", "Spinner wording follows the existing settings precedence stack."),
    ("setting_spinner_verbs", "constrained_by", "settings_managed", "Managed-settings source remains distinct from the spinner verb configuration."),
    ("fix_notebook_attachment_cell_type_refused", "constrained_by", "tool_notebook_edit", "The refusal boundary hangs on the existing NotebookEdit tool anchor."),
    ("fix_notebook_attachment_cell_type_refused", "constrained_by", "fix_notebook_edit_cell_attachment_refused", "Cell attachment refusal is grouped with the existing NotebookEdit attachment boundary."),
    ("fix_artifact_design_system_file_list_retained", "integrates_with", "tool_artifact", "Design-system file retention hangs on the existing Artifact tool anchor."),
    ("fix_artifact_design_system_file_list_retained", "depends_on", "fix_artifact_org_design_system_missing", "The retained design-system list is grouped with the existing Artifact design-system boundary entry."),
    ("fix_vscode_spinner_verbs_user_managed_settings", "integrates_with", "setting_spinner_verbs", "The VS Code fix applies to the existing spinnerVerbs configuration anchor."),
    ("fix_vscode_spinner_verbs_user_managed_settings", "constrained_by", "settings_managed", "Managed settings source is preserved as the existing managed settings anchor."),
]

RELATION_LABELS = {
    "instance_of": "instance of",
    "depends_on": "依赖",
    "integrates_with": "集成关联",
    "constrained_by": "受边界约束",
    "exposes": "提供能力",
    "bundles": "捆绑",
    "connects_via": "经由协议连通",
    "delegates_to": "委派给",
}


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    ids = {item["id"] for item in instances}
    labels = {item["label"].lower() for item in instances}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
    targets = set(ids)

    for item in NEW:
        if item["id"] not in ids:
            missing = [key for key in ("id", "class", "label", "license_status", "summary", "sources", "attributes") if key not in item]
            if missing:
                raise SystemExit(f"{item['id']} missing fields: {missing}")
            if not item["sources"]:
                raise SystemExit(f"{item['id']} has no traceable source")
            instances.append(item)
            ids.add(item["id"])
            labels.add(item["label"].lower())
            targets.add(item["id"])

    added_instances = len(NEW)
    added_relations = 0

    for source_id, relation, target_id, note in LINKS:
        if source_id not in ids:
            raise SystemExit(f"missing source anchor {source_id}")
        if target_id not in targets:
            raise SystemExit(f"missing target anchor {target_id}")
        triple = (source_id, relation, target_id)
        if triple in triples:
            continue
        source_label = next(i["label"] for i in instances if i["id"] == source_id)
        target_label = next(i["label"] for i in instances if i["id"] == target_id)
        relations.append({
            "source_id": source_id,
            "source_label": source_label,
            "relation": relation,
            "relation_label": RELATION_LABELS[relation],
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": note,
        })
        triples.add(triple)
        added_relations += 1

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(instances)} total_relations={len(relations)}")


if __name__ == "__main__":
    main()
