#!/usr/bin/env python3
"""Phase 10 round 193: append verified Agent SDK hosting/loop concepts."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

AGENT_LOOP = "https://code.claude.com/docs/en/agent-sdk/agent-loop"
HOSTING = "https://code.claude.com/docs/en/agent-sdk/hosting"

new_instances = [
    {
        "id": "doc_sdk_loop_budget_headroom_response_and_subagent_overshoot",
        "class": "SecurityBoundary",
        "label": "Agent SDK budget headroom: the cap is checked after a response arrives; that response still completes, and spend can exceed the cap by its cost plus running subagent spend",
        "license_status": "official-public-docs-derived",
        "summary": "The official agent-loop documentation states max_budget_usd / maxBudgetUsd is compared after model responses arrive because each response's cost comes from API-returned token usage. The response that reaches the cap still completes and counts toward total_cost_usd. Spend can therefore pass the cap by up to that one response's cost, plus spend by subagents still running before they stop; operators should leave headroom rather than assume the cap prevents every overshoot.",
        "sources": [AGENT_LOOP],
        "attributes": {
            "topic": "agent-sdk-agent-loop-budget",
            "boundary": "budget enforcement timing permits one-response and active-subagent overshoot",
        },
    },
    {
        "id": "doc_sdk_hosting_known_limits_timeout_memory_fanout_subagent_deadline",
        "class": "SecurityBoundary",
        "label": "Agent SDK hosting known limits: no top-level session timeout, long-session memory growth, parallel-subagent fanout rate limits, and no per-subagent wall-clock deadline",
        "license_status": "official-public-docs-derived",
        "summary": "Official hosting documentation records four deployment limits: a session has no top-level timeout, so bound it with maxTurns / max_turns; long sessions grow memory, so cap session length or recycle subprocesses; large parallel-subagent fanouts can hit rate limits, so break work into smaller batches; and there is no per-subagent wall-clock deadline. A subagent must be capped with maxTurns in its AgentDefinition; the stall watchdog fires when output stops and is not a total runtime deadline.",
        "sources": [HOSTING],
        "attributes": {
            "topic": "agent-sdk-hosting-known-limitations",
            "boundary": "documented deployment limits and their documented control knobs",
        },
    },
    {
        "id": "doc_sdk_hosting_deployment_failure_modes_cli_path_launch_exit",
        "class": "Capability",
        "label": "Agent SDK deployment troubleshooting: CLI not found at service start, CLI present but unable to launch, and Claude Code process exits mid-run",
        "license_status": "official-public-documentation-entry",
        "summary": "Official hosting troubleshooting maps deployed failures to three modes: CLI not found at service start can result from a service-manager PATH different from the shell, skipped optional TypeScript dependencies, or a missing pathToClaudeCodeExecutable; a CLI present in the image can fail to launch on a container architecture/libc mismatch or lost execute permission; a mid-run process exit depends on SDK language and whether the CLI reported an error result first. This entry records public failure modes and pointers only, not internal binary structure.",
        "sources": [HOSTING],
        "attributes": {
            "topic": "agent-sdk-hosting-troubleshooting",
            "boundary": "failure-mode catalog; binary internals remain outside the public ontology",
        },
    },
    {
        "id": "doc_sdk_hosting_inbound_port_app_subprocess_no_network_listen",
        "class": "SecurityBoundary",
        "label": "Hosting network boundary: the host application exposes the HTTP/WebSocket inbound port; the agent subprocess itself does not listen on the network",
        "license_status": "official-public-docs-derived",
        "summary": "Inbound traffic reaches an HTTP or WebSocket port on the container; the application handles client requests and calls the SDK internally. The supervised claude CLI subprocess does not listen on the network. Outbound HTTPS goes to api.anthropic.com or the regional Bedrock / Agent Platform endpoint, and also to MCP servers and external tool endpoints; production egress should route through a proxy that enforces domain allowlists, injects credentials and logs requests.",
        "sources": [HOSTING],
        "attributes": {
            "topic": "agent-sdk-hosting-network",
            "boundary": "application-owned inbound listener versus subprocess with no network listener",
        },
    },
    {
        "id": "doc_sdk_hosting_token_cost_dominates_container_infrastructure",
        "class": "SecurityBoundary",
        "label": "Hosting cost boundary: Anthropic token cost typically dominates container infrastructure cost; a minimal container starts around $0.05 per hour while a long session can spend dollars in tokens",
        "license_status": "official-public-docs-derived",
        "summary": "The official hosting documentation states token cost usually exceeds container infrastructure cost by an order of magnitude or more. A minimally provisioned container runs roughly $0.05 per hour, while one long agent session can spend dollars in tokens. Per-session token accounting belongs to cost tracking; this entry separates infrastructure sizing from authoritative billing, which remains covered by the client-side estimate boundary.",
        "sources": [HOSTING],
        "attributes": {
            "topic": "agent-sdk-hosting-cost",
            "boundary": "infrastructure sizing versus billing authority; client USD fields are estimates",
        },
    },
]

relations = [
    ("doc_sdk_loop_budget_headroom_response_and_subagent_overshoot", "constrained_by", "doc_sdk_cost_budget_call_scope", "official Agent SDK agent-loop budget documentation"),
    ("doc_sdk_loop_budget_headroom_response_and_subagent_overshoot", "integrates_with", "sdk_cost_usage_track", "budget headroom relates to per-query cost and usage tracking"),
    ("doc_sdk_loop_budget_headroom_response_and_subagent_overshoot", "constrained_by", "agent_sdk_python", "Python option max_budget_usd"),
    ("doc_sdk_loop_budget_headroom_response_and_subagent_overshoot", "constrained_by", "agent_sdk_typescript", "TypeScript option maxBudgetUsd"),

    ("doc_sdk_hosting_known_limits_timeout_memory_fanout_subagent_deadline", "constrained_by", "doc_sdk_hosting_deployment", "deployment-level hosting limits"),
    ("doc_sdk_hosting_known_limits_timeout_memory_fanout_subagent_deadline", "integrates_with", "doc_sdk_hosting_concurrency_subprocess_ram_consistent_hash", "memory growth and concurrency sizing share the subprocess model"),
    ("doc_sdk_hosting_known_limits_timeout_memory_fanout_subagent_deadline", "integrates_with", "doc_sdk_hosting_subprocess_one_session_one_cli_process", "one subprocess per session bounds session and subagent lifecycle"),

    ("doc_sdk_hosting_deployment_failure_modes_cli_path_launch_exit", "depends_on", "doc_sdk_hosting_deployment", "failure modes belong to self-hosted Agent SDK deployment"),
    ("doc_sdk_hosting_deployment_failure_modes_cli_path_launch_exit", "integrates_with", "doc_sdk_container_runtime_language_binary_pinned_to_sdk_version", "runtime and bundled binary version context for launch failures"),
    ("doc_sdk_hosting_deployment_failure_modes_cli_path_launch_exit", "integrates_with", "doc_sdk_hosting_subprocess_one_session_one_cli_process", "CLI subprocess lifecycle covers mid-run exits"),

    ("doc_sdk_hosting_inbound_port_app_subprocess_no_network_listen", "constrained_by", "doc_sdk_hosting_auth_secrets_api_key_inbound_outbound_proxy", "inbound authentication and outbound proxy controls frame the network boundary"),
    ("doc_sdk_hosting_inbound_port_app_subprocess_no_network_listen", "integrates_with", "doc_sdk_hosting_subprocess_one_session_one_cli_process", "the supervised subprocess has no inbound network listener"),

    ("doc_sdk_hosting_token_cost_dominates_container_infrastructure", "constrained_by", "doc_sdk_cost_usd_client_estimate_boundary", "billing figures remain client-side estimates, not authoritative charges"),
    ("doc_sdk_hosting_token_cost_dominates_container_infrastructure", "integrates_with", "sdk_cost_usage_track", "per-session token and usage accounting"),
    ("doc_sdk_hosting_token_cost_dominates_container_infrastructure", "integrates_with", "doc_sdk_hosting_resources_1gib_ram_5gib_disk_1cpu_starting_floor", "container resource sizing sits alongside token-cost dominance"),
]

relation_labels = {
    "depends_on": "依赖",
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
}

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in ontology["instances"]}
existing_labels = {i["label"].lower() for i in ontology["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]}

added_instances = []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"].lower() in existing_labels:
        continue
    ontology["instances"].append(inst)
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"].lower())
    added_instances.append(inst["id"])

inst_by_id = {i["id"]: i for i in ontology["instances"]}
added_relations = []
for source, relation, target, note in relations:
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    if source not in inst_by_id or target not in inst_by_id:
        raise SystemExit(f"missing anchor for {triple}")
    ontology["relations"].append({
        "source_id": source,
        "source_label": inst_by_id[source]["label"],
        "relation": relation,
        "relation_label": relation_labels[relation],
        "target_id": target,
        "target_label": inst_by_id[target]["label"],
        "channel_or_note": note,
    })
    existing_triples.add(triple)
    added_relations.append(triple)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
print("instances=", [x for x in added_instances])
print("relations=", added_relations)
print(f"total_instances={len(ontology['instances'])} total_relations={len(ontology['relations'])} boundaries={len(ontology['boundaries'])}")
