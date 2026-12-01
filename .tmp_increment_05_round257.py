#!/usr/bin/env python3
"""Phase 05 round 257: add verified narrow official-doc sandbox/security boundaries."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data["instances"]}
relations = {
    (r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]
}

new_instances = [
    {
        "id": "doc_security_cli_shell_scan_runtime_boundary",
        "class": "SecurityBoundary",
        "label": "claude-security shell scan: current-folder report, plugin sandbox and login/provider credential boundary",
        "license_status": "official-doc-derived",
        "summary": "Official Claude Security docs: the shell `claude-security` command scans the current folder and writes the same report there; the scan runs inside the plugin sandbox and signs in with the active Claude Code login or provider environment variables. This records the runtime and credential boundary, not internal scanner implementation.",
        "sources": ["https://code.claude.com/docs/en/claude-security.md"],
        "attributes": {
            "command": "claude-security",
            "scan_scope": "current folder",
            "execution_boundary": "plugin sandbox",
            "credential_source": "active Claude Code login or provider environment variables",
        },
    },
    {
        "id": "doc_sandbox_jest_watchman_incompatibility_boundary",
        "class": "SecurityBoundary",
        "label": "Jest/Watchman sandbox incompatibility: use jest --no-watchman",
        "license_status": "official-doc-derived",
        "summary": "Official sandbox troubleshooting: Watchman is incompatible with the sandbox, so Jest may hang or fail; run `jest --no-watchman` as the documented workaround. This records the command workaround boundary and does not change filesystem or network isolation.",
        "sources": ["https://code.claude.com/docs/en/sandboxing.md"],
        "attributes": {
            "incompatible_tool": "Watchman",
            "affected_command": "Jest",
            "workaround_command": "jest --no-watchman",
        },
    },
]

new_relations = [
    {
        "source_id": "class:SecurityBoundary",
        "source_label": "class:SecurityBoundary",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "doc_security_cli_shell_scan_runtime_boundary",
        "target_label": new_instances[0]["label"],
        "channel_or_note": "TBox SecurityBoundary standard class membership edge.",
    },
    {
        "source_id": "doc_plugin_claude_security_scan",
        "source_label": "Claude Security vulnerability-scan plugin: multi-agent findings review and manual patch workflow",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_security_cli_shell_scan_runtime_boundary",
        "target_label": new_instances[0]["label"],
        "channel_or_note": "Shell CLI scan runs in the plugin sandbox; authentication uses the active Claude Code login or provider environment variables.",
    },
    {
        "source_id": "class:SecurityBoundary",
        "source_label": "class:SecurityBoundary",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "doc_sandbox_jest_watchman_incompatibility_boundary",
        "target_label": new_instances[1]["label"],
        "channel_or_note": "TBox SecurityBoundary standard class membership edge.",
    },
    {
        "source_id": "doc_sandbox_os_enforcement",
        "source_label": "Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_sandbox_jest_watchman_incompatibility_boundary",
        "target_label": new_instances[1]["label"],
        "channel_or_note": "Watchman remains incompatible with the sandbox; Jest must use --no-watchman when running sandboxed.",
    },
]

for inst in new_instances:
    if inst["id"] in instances:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    if any(i["label"] == inst["label"] for i in instances.values()):
        raise SystemExit(f"duplicate instance label: {inst['label']}")
    instances[inst["id"]] = inst

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in relations:
        continue
    if rel["target_id"] not in instances:
        raise SystemExit(f"dangling target: {rel['target_id']}")
    relations[key] = rel

data["instances"] = list(instances.values())
data["relations"] = list(relations.values())
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={len(new_instances)} relations={len(new_relations)}")
print(f"totals instances={len(data['instances'])} relations={len(data['relations'])}")
