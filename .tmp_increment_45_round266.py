#!/usr/bin/env python3
"""45-minute phase round 266: incremental self-hosted runner configuration entries."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
JSON_PATH = ROOT / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/self-hosted-environments-configuration"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
instances = {x["id"]: x for x in data.get("instances", [])}
relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in data.get("relations", [])}

RUNNER = "cli_cmd_self_hosted_runner"

new_instances = [
    {
        "id": "runner_exec_path_wrapper_config",
        "class": "Capability",
        "label": "SELF_HOSTED_RUNNER_EXEC_PATH / --exec-path runner wrapper executable path",
        "license_status": "configuration-documentation",
        "summary": "Official self-hosted runner configuration: --exec-path or SELF_HOSTED_RUNNER_EXEC_PATH selects the wrapper executable started in place of the Claude Code binary. The wrapper should exec $CLAUDE_RUNNER_CLAUDE_BIN so signals and exit codes propagate. Boundary: public runner configuration contract; internal runner filesystem layout and secrets are excluded.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-documentation", "topic": "self-hosted-runner-wrapper-exec-path", "provenance_timestamp": NOW},
    },
    {
        "id": "runner_hooks_dir_config",
        "class": "Capability",
        "label": "SELF_HOSTED_RUNNER_HOOKS_DIR / --hooks-dir runner lifecycle hook directory",
        "license_status": "configuration-documentation",
        "summary": "Official runner configuration: --hooks-dir or SELF_HOSTED_RUNNER_HOOKS_DIR points the runner to executable lifecycle hook scripts. A missing hook falls through to built-in behavior. Hooks run with runner privileges, so the hook directory should be mounted read-only or baked into the deployment image.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-documentation", "topic": "self-hosted-runner-hooks-dir", "provenance_timestamp": NOW},
    },
    {
        "id": "runner_order_id_spawn_key",
        "class": "Session",
        "label": "CLAUDE_RUNNER_ORDER_ID spawn-request idempotency key",
        "license_status": "configuration-documentation",
        "summary": "Spawn-runner hook environment variable carrying an opaque, per-spawn-request idempotency key safe for Kubernetes-style resource names. The provisioner must deduplicate on order ID, not session ID, because a session repeats its ID across re-requests with a new order ID. Boundary: identifier only; it is not a credential or authorization claim.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-documentation", "topic": "self-hosted-runner-spawn-order-id", "provenance_timestamp": NOW},
    },
    {
        "id": "runner_pool_id_environment_variable",
        "class": "Session",
        "label": "CLAUDE_RUNNER_POOL_ID runner environment identifier in ccpool_... form",
        "license_status": "configuration-documentation",
        "summary": "Runner registration hook variable identifying the environment the new runner joins, represented in ccpool_... form. The variable name retains the older pool wording while CLI flags and env vars otherwise use environment. Boundary: environment identifier only, not an account secret, token, or authorization claim.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-documentation", "topic": "self-hosted-runner-pool-environment-id", "provenance_timestamp": NOW},
    },
    {
        "id": "runner_exit_reason_session_variable",
        "class": "Session",
        "label": "CLAUDE_RUNNER_EXIT_REASON post-session termination reason",
        "license_status": "configuration-documentation",
        "summary": "Post-session hook variable recording how the session ended. The hook cannot fire after abrupt runner termination such as VM preemption or power loss; workloads needing crash guarantees must snapshot periodically from inside the session. Boundary: records termination reason and lifecycle correlation only, not session contents.",
        "sources": [SOURCE],
        "attributes": {"origin": "official-documentation", "topic": "self-hosted-runner-exit-reason", "provenance_timestamp": NOW},
    },
]

added = 0
for inst in new_instances:
    if inst["id"] in instances:
        continue
    instances[inst["id"]] = inst
    added += 1

    class_key = ("class:" + inst["class"], "instance_of", inst["id"])
    if class_key not in relations:
        c = next(x for x in json.loads(ROOT.joinpath("tbox_definition.json").read_text(encoding="utf-8"))["classes"] if x["id"] == inst["class"])
        relations[class_key] = {
            "source_id": "class:" + inst["class"],
            "source_label": "class:" + inst["class"],
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": inst["id"],
            "target_label": inst["label"],
            "channel_or_note": "TBox class membership edge",
        }

    rel_key = (inst["id"], "integrates_with", RUNNER)
    if rel_key not in relations:
        runner_label = instances[RUNNER]["label"]
        relations[rel_key] = {
            "source_id": inst["id"],
            "source_label": inst["label"],
            "relation": "integrates_with",
            "relation_label": "集成",
            "target_id": RUNNER,
            "target_label": runner_label,
            "channel_or_note": "Official self-hosted runner configuration or session hook variable mounted to the runner process",
        }

data["instances"] = list(instances.values())
data["relations"] = list(relations.values())
JSON_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added={added} instances={len(data['instances'])} relations={len(data['relations'])}")
