#!/usr/bin/env python3
"""Phase 30 round 152: add only deduped, traceable official changelog concepts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

data = json.loads(DATA.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data["instances"]}
relations = data["relations"]
rel_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

rel_labels = {r["id"]: r["label"] for r in data["ontology"]["relation_types"]}

candidates = [
    {
        "id": "entry_2_1_332_subagent_background_reply_missing_usage_model_id",
        "class": "Session",
        "label": "Background or sub-agent final streamed reply missing token usage or model ID no longer reports a failed agent with lost result",
        "license_status": "official-changelog-derived",
        "summary": "Official 2.1.332 changelog fix: sub-agents and background agents were reported as failed with the result never delivered when the final streamed reply omitted token usage or carried no model ID. This entry records the result-delivery condition and boundary; it does not model internal message serialization or wire-format internals.",
        "anchor": ("tool_subagent_handback", "integrates_with"),
        "note": "Official changelog 2.1.332: sub-agent/background-agent result delivery boundary.",
        "concept": "subagent-background-reply-usage-model-id",
    },
    {
        "id": "entry_2_1_332_vscode_run_command_subagent_background",
        "class": "Surface",
        "label": "VS Code: Run in background moves a running command or sub-agent to the background while work continues",
        "license_status": "official-changelog-derived",
        "summary": "Official 2.1.332 changelog [VSCode] addition: a running command or sub-agent can be moved to the background with Run in background, and work continues there. Records the VS Code interaction surface; internal process isolation details are excluded.",
        "anchor": ("surface_vscode", "integrates_with"),
        "note": "Official changelog 2.1.332: VS Code background command/sub-agent action.",
        "concept": "vscode-run-in-background",
    },
    {
        "id": "entry_2_1_332_artifact_db_update_remove_single_field",
        "class": "Capability",
        "label": "Artifact database update can remove a single field instead of rewriting the whole document",
        "license_status": "official-changelog-derived",
        "summary": "Official 2.1.332 changelog improvement: an Artifact database update can now remove a single field instead of rewriting the whole document. This records the public write-capability boundary; internal database schema, storage layout and persistence implementation are excluded.",
        "anchor": ("tool_artifact", "integrates_with"),
        "note": "Official changelog 2.1.332: Artifact database partial-update capability.",
        "concept": "artifact-db-single-field-removal",
    },
    {
        "id": "entry_2_1_332_config_cycling_settings_narrow_layout_paging",
        "class": "Surface",
        "label": "/config cycling settings show chevrons and step both ways; narrow terminals stack values under labels; PgUp/PgDn page the list",
        "license_status": "official-changelog-derived",
        "summary": "Official 2.1.332 changelog improvement to /config: cycling settings show ‹ › and step both ways; narrow terminals stack each value under its label; PgUp/PgDn page the list. Records the terminal settings-menu interaction layout only.",
        "anchor": ("set_config_menu", "integrates_with"),
        "note": "Official changelog 2.1.332: /config menu cycling, narrow layout and paging.",
        "concept": "config-menu-cycling-narrow-paging",
    },
    {
        "id": "entry_2_1_332_account_signin_claudeai_plugins_access_scope",
        "class": "SecurityBoundary",
        "label": "Claude account sign-in also requests access to claude.ai plugins",
        "license_status": "official-changelog-derived",
        "summary": "Official 2.1.332 changelog: signing in with a Claude account now also requests access to claude.ai plugins. Records the account consent/access-scope boundary only; plugin internals, OAuth token storage and credential material are not modeled.",
        "anchor": ("plugin_marketplace", "constrained_by"),
        "note": "Official changelog 2.1.332: account sign-in plugin access scope boundary.",
        "concept": "account-signin-plugin-access-scope",
    },
]

added_instances = []
added_relations = []

for c in candidates:
    if c["id"] in instances:
        continue
    target_id, relation = c["anchor"]
    if target_id not in instances:
        raise SystemExit(f"Missing anchor {target_id} for {c['id']}")
    triple = (c["id"], relation, target_id)
    if triple in rel_keys:
        continue

    instance = {
        "id": c["id"],
        "class": c["class"],
        "label": c["label"],
        "license_status": c["license_status"],
        "summary": c["summary"],
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "official-changelog",
            "version": "2.1.332",
            "concept": c["concept"],
        },
    }
    instances[c["id"]] = instance
    added_instances.append(instance)

    class_source = f"class:{c['class']}"
    instance_of = {
        "source_id": class_source,
        "source_label": class_source,
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": c["id"],
        "target_label": c["label"],
        "channel_or_note": "Official TBox class membership edge.",
    }
    anchor_rel = {
        "source_id": c["id"],
        "source_label": c["label"],
        "relation": relation,
        "relation_label": rel_labels[relation],
        "target_id": target_id,
        "target_label": instances[target_id]["label"],
        "channel_or_note": c["note"],
    }
    relations.append(instance_of)
    relations.append(anchor_rel)
    added_relations.extend([instance_of, anchor_rel])
    rel_keys.add(triple)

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
