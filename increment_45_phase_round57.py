#!/usr/bin/env python3
"""45-phase round 57: merge verified changelog-derived ontology increment."""
from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/changelog"

instances = [
    {
        "id": "feat_runner_start_dir",
        "class": "Capability",
        "label": "Self-hosted runner --start-dir / SELF_HOSTED_RUNNER_START_DIR repository starting directory",
        "license_status": "official-public-changelog-entry",
        "permissions": "Public runner CLI/env directory-selection behavior; repository permissions and approval rules remain governed by the active session policy.",
        "summary": "Official changelog: the self-hosted runner accepts --start-dir and SELF_HOSTED_RUNNER_START_DIR so Claude starts its work in a repository folder; settings and hooks continue to load as without it. The entry records only the public directory-selection contract, not internal runner filesystem or process layout.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-changelog", "topic": "self-hosted-runner-start-dir"},
    },
    {
        "id": "feat_plugin_install_json_status_fields",
        "class": "Capability",
        "label": "claude plugin install --json commandPrinted and commandFailed install-result status fields",
        "license_status": "official-public-changelog-entry",
        "permissions": "Public plugin CLI JSON result fields; plugin installation authorization remains controlled by marketplace, repository and permission policy.",
        "summary": "Official changelog: commandPrinted is true when the plugin install command wrote to stderr; commandFailed marks an install command that exited with an error, was killed, or timed out. The entry records only the public CLI JSON result boundary.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-changelog", "topic": "plugin-install-json-status-fields"},
    },
    {
        "id": "feat_runner_order_to_registered_metric",
        "class": "CIIntegration",
        "label": "claude_code_self_hosted_runner_order_to_registered_seconds: runner order to registration accepted",
        "license_status": "official-public-changelog-entry",
        "permissions": "Public runner /metrics stage metric; no repository source, credential or internal scheduling implementation is recorded.",
        "summary": "Official changelog runner /metrics metric: seconds from work order issued to registration accepted on orchestrator-spawned runners. This is a lifecycle stage duration only and does not rank runner quality or model capability.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-changelog", "topic": "runner-order-to-registered-metric"},
    },
    {
        "id": "feat_runner_order_to_first_session_metric",
        "class": "CIIntegration",
        "label": "claude_code_self_hosted_runner_order_to_first_session_seconds: runner order to first session handed over",
        "license_status": "official-public-changelog-entry",
        "permissions": "Public runner /metrics stage metric; no internal session queue implementation or source code structure is recorded.",
        "summary": "Official changelog runner /metrics metric: seconds from work order to first session handed over on runners started for a session. This metric describes a runner lifecycle stage only.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-changelog", "topic": "runner-order-to-first-session-metric"},
    },
    {
        "id": "feat_signin_link_full",
        "class": "Capability",
        "label": "CLAUDE_CODE_FULL_SIGN_IN_LINK=1: print the full sign-in link when the short link errors or a script reads values",
        "license_status": "official-public-changelog-entry",
        "permissions": "Opt-in sign-in link presentation only; credentials, tokens and the internal authentication exchange are not part of this entry.",
        "summary": "Official changelog: CLAUDE_CODE_FULL_SIGN_IN_LINK=1 prints the full sign-in link when the short link shows an error or a script reads values from it. The boundary covers link presentation only, not auth secrets or internal implementation.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-changelog", "topic": "full-sign-in-link"},
    },
    {
        "id": "feat_easel_builtin_mod",
        "class": "Plugin",
        "label": "Easel: built-in Mod that draws charts on request and under MCP metrics results",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "Built-in Mod feature availability follows plan, platform and /config controls; no source internals, rendering algorithms or unpublished identifiers are recorded.",
        "summary": "Official changelog: Easel is a built-in Mod that draws charts when asked and under MCP metrics results; it is available on Pro, Max and, where available, Team and Enterprise on macOS and Linux, and automatic charts can be turned off in /config. The entry preserves the built-in Mod boundary.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-changelog", "topic": "easel-builtin-mod"},
    },
    {
        "id": "entry_2_1_332_session_title",
        "class": "HookEvent",
        "label": "SessionStart hookSpecificOutput.sessionTitle: set session title at startup and resume",
        "license_status": "official-public-changelog-entry",
        "permissions": "Public hook output contract; hook commands still run under the configured permission and hook policy.",
        "summary": "Official changelog: SessionStart hooks can set the session title through hookSpecificOutput.sessionTitle on startup and resume. The entry records the public hook output field and lifecycle point, not hook internals.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-changelog", "topic": "sessionstart-session-title"},
    },
]

relations = [
    ("claude_code_cli", "exposes", "feat_runner_start_dir", "CLI runner starting-directory capability mounted on the official CLI product."),
    ("claude_code_cli", "exposes", "feat_plugin_install_json_status_fields", "CLI plugin install JSON status fields mounted on the official CLI product."),
    ("doc_self_hosted_runner_health_metrics", "exposes", "feat_runner_order_to_registered_metric", "Runner /metrics endpoint exposes the order-to-registration lifecycle duration metric."),
    ("doc_self_hosted_runner_health_metrics", "exposes", "feat_runner_order_to_first_session_metric", "Runner /metrics endpoint exposes the order-to-first-session lifecycle duration metric."),
    ("claude_code_cli", "exposes", "feat_signin_link_full", "CLI sign-in link presentation option mounted on the official CLI product."),
    ("doc_mod_create_self_contained_component", "bundles", "feat_easel_builtin_mod", "Mod component model groups the built-in Easel Mod as a public changelog feature."),
    ("hook_session_start", "exposes", "entry_2_1_332_session_title", "SessionStart lifecycle hook exposes the sessionTitle output field on startup and resume."),
]

disk = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
prev_inst = {i["id"]: i for i in disk.get("instances", [])}
prev_rel = {(r["source_id"], r["relation"], r["target_id"]): r for r in disk.get("relations", [])}

added_instances = 0
for inst in instances:
    if inst["id"] not in prev_inst:
        prev_inst[inst["id"]] = inst
        added_instances += 1

added_relations = 0
for source, relation, target, note in relations:
    key = (source, relation, target)
    if key not in prev_rel:
        source_label = next((i["label"] for i in prev_inst.values() if i["id"] == source), source)
        target_label = next((i["label"] for i in prev_inst.values() if i["id"] == target), target)
        prev_rel[key] = {
            "source_id": source,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target,
            "target_label": target_label,
            "channel_or_note": note,
        }
        added_relations += 1

disk["instances"] = list(prev_inst.values())
disk["relations"] = list(prev_rel.values())
ONTOLOGY.write_text(json.dumps(disk, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"total_instances={len(disk['instances'])} total_relations={len(disk['relations'])}")
