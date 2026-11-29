#!/usr/bin/env python3
"""Round 159 (phase 35): add the Mod hooks-worker crash unloading boundary.

Only official public documentation is cited; community/internal material is excluded.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

NEW_ID = "doc_mod_hooks_worker_crash_unload_boundary"
NEW_INSTANCE = {
    "id": NEW_ID,
    "class": "SecurityBoundary",
    "label": "Mod hooks-worker crash unloading boundary（hooks worker 崩溃卸载规则）",
    "license_status": "official-public-docs-derived",
    "summary": (
        "Official Mod troubleshooting documentation: installed Mods share one hooks worker thread. "
        "When a crash or non-responsive stop can be traced to a single Mod, Claude Code unloads that Mod only. "
        "When the worker stops three times and the stops cannot be attributed to one Mod, every non-built-in Mod "
        "(including organization-deployed Mods) is unloaded for the session; built-in Mods keep running. "
        "Reload with /reload-plugins or start a new session. This boundary covers worker-lifecycle unloading, "
        "not the permissions or policy decisions made by the built-in guard."
    ),
    "sources": [
        "https://code.claude.com/docs/en/plugins/mods/troubleshoot.md",
    ],
    "attributes": {
        "worker_scope": "shared hooks worker thread for all installed Mods",
        "traced_crash": "unload the single Mod traced as the cause",
        "untraced_crash_threshold": "worker stopped three times without attribution",
        "untraced_crash_unload": "all non-built-in Mods unloaded; built-in Mods remain loaded",
        "recovery": "/reload-plugins in the session, or start a new session",
    },
}

TARGETS = {
    "event": "doc_mod_other_mods_plugin_register_event",
    "guard": "doc_admin_builtin_guard_sec_default",
}

RELATIONS = [
    {
        "source_id": "class:SecurityBoundary",
        "relation": "instance_of",
        "target_id": NEW_ID,
        "channel_or_note": "hooks worker 崩溃卸载规则归属安全边界类",
    },
    {
        "source_id": NEW_ID,
        "relation": "integrates_with",
        "target_id": TARGETS["event"],
        "channel_or_note": "卸载规则作用于 plugin.register 加载判定所共享的 Mod hooks worker 生命周期",
    },
    {
        "source_id": NEW_ID,
        "relation": "integrates_with",
        "target_id": TARGETS["guard"],
        "channel_or_note": "非内置 Mod 被卸载时内置 guard Mod 继续运行；边界与内置守卫衔接",
    },
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]

    existing_ids = {i["id"] for i in instances}
    existing_labels = {i["label"] for i in instances}
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

    if NEW_ID in existing_ids:
        raise SystemExit("instance id already present")
    if NEW_INSTANCE["label"] in existing_labels:
        raise SystemExit("instance label already present")
    for rel in RELATIONS:
        if (rel["source_id"], rel["relation"], rel["target_id"]) in existing_triples:
            raise SystemExit("relation triple already present")
    for target in TARGETS.values():
        if target not in existing_ids:
            raise SystemExit(f"dangling target: {target}")

    instances.append(NEW_INSTANCE)

    label_by_id = {i["id"]: i["label"] for i in instances}
    rel_type_label = {r["id"]: r["label"] for r in data["ontology"]["relation_types"]}
    for rel in RELATIONS:
        relations.append(
            {
                "source_id": rel["source_id"],
                "source_label": label_by_id.get(rel["source_id"], rel["source_id"]),
                "relation": rel["relation"],
                "relation_label": rel_type_label.get(rel["relation"], rel["relation"]),
                "target_id": rel["target_id"],
                "target_label": label_by_id.get(rel["target_id"], rel["target_id"]),
                "channel_or_note": rel["channel_or_note"],
            }
        )

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instance {NEW_ID}; relations {len(RELATIONS)}; total instances {len(instances)}, relations {len(relations)}")


if __name__ == "__main__":
    main()
