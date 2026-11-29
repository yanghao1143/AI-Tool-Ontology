#!/usr/bin/env python3
"""10-minute phase round 41: verified Agent SDK hosting, loop, streaming and input entries."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
DOC_HOSTING = "https://code.claude.com/docs/en/agent-sdk/hosting"
DOC_LOOP = "https://code.claude.com/docs/en/agent-sdk/agent-loop"
DOC_STREAM = "https://code.claude.com/docs/en/agent-sdk/streaming-output"
DOC_INPUT = "https://code.claude.com/docs/en/agent-sdk/user-input"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {x["id"] for x in data["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

new_instances = [
    {
        "id": "doc_sdk_hosting_auth_secrets_api_key_inbound_outbound_proxy",
        "class": "SecurityBoundary",
        "label": "Agent SDK hosting auth and secrets: API key in subprocess env, gateway authenticates inbound requests; outbound tool credentials are injected by proxy",
        "license_status": "official-public-documentation-entry",
        "permissions": "Hosting-time credential separation; the agent container does not validate user tokens and does not hold outbound tool credentials.",
        "summary": "Official hosting documentation distinguishes three auth concerns: the subprocess reads ANTHROPIC_API_KEY from its environment or receives model calls through a proxy that injects the key; inbound requests should be authenticated at a gateway in front of the agent container; outbound tool credentials stay outside the agent environment and are added by a proxy after the request leaves the container.",
        "sources": [DOC_HOSTING],
        "attributes": {
            "boundary_topic": "credential separation at hosted Agent SDK runtime",
            "components": ["subprocess API key", "inbound gateway authentication", "outbound credential-injecting proxy"],
        },
    },
    {
        "id": "doc_sdk_hosting_concurrency_subprocess_ram_consistent_hash",
        "class": "Capability",
        "label": "Agent SDK hosting concurrency: one subprocess per session; host capacity sized by RAM, long-running sessions pinned by consistent sessionId hash",
        "license_status": "official-public-documentation-entry",
        "permissions": "Deployment capacity planning; no credential or internal implementation detail beyond documented public hosting behavior.",
        "summary": "Official hosting documentation: each session runs in its own subprocess, so a host's concurrency is bounded by how many subprocesses its RAM can hold; capacity follows (host RAM minus overhead) divided by a per-session RAM ceiling measured from representative peak RSS. For long-running sessions, a pool sits behind a load balancer and each session is pinned to one container with consistent hashing on sessionId until eviction or restart.",
        "sources": [DOC_HOSTING],
        "attributes": {
            "capacity_formula": "agents per host = (host RAM - overhead) / per-session RAM ceiling",
            "routing": "consistent sessionId hash pins long-running sessions to a container and subprocess",
        },
    },
    {
        "id": "doc_sdk_loop_parallel_tools_readonly_stateful_custom_readonly_hint",
        "class": "Capability",
        "label": "Agent SDK loop parallel tool execution: read-only tools may run concurrently; state-changing tools and custom tools default to sequential unless readOnlyHint marks the custom tool",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public agent-loop execution rule; tool annotations control the documented concurrency class.",
        "summary": "Official agent-loop documentation: when one turn requests multiple tool calls, read-only tools such as Read, Glob, Grep and read-only MCP tools can run concurrently; tools that modify state such as Edit, Write and Bash run sequentially to avoid conflicts. Custom tools default to sequential execution; parallel execution for a custom tool is enabled by setting readOnlyHint in its annotations, using the same field name in the TypeScript and Python SDKs.",
        "sources": [DOC_LOOP],
        "attributes": {
            "concurrent_class": "read-only",
            "sequential_class": "state-changing and default custom tools",
            "custom_tool_annotation": "readOnlyHint",
        },
    },
    {
        "id": "doc_sdk_hosting_resources_1gib_ram_5gib_disk_1cpu_starting_floor",
        "class": "Capability",
        "label": "Agent SDK container resources: 1 GiB RAM, 5 GiB disk and 1 CPU per agent as a fresh-instance starting floor; size upward for session length and tool load",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public resource-sizing guidance; the baseline is a floor, not a measured production ceiling.",
        "summary": "Official hosting documentation gives 1 GiB RAM, 5 GiB disk and 1 CPU per agent as a reasonable starting point for a freshly started instance. Memory grows with session length and tool activity, so operators must size for actual session lengths and concurrency rather than the idle baseline; per-host agent capacity is then derived from the measured per-session RAM ceiling.",
        "sources": [DOC_HOSTING],
        "attributes": {
            "starting_resources": {"ram": "1 GiB", "disk": "5 GiB", "cpu": "1 CPU"},
            "boundary": "baseline is a floor; session length and tool activity increase memory use",
        },
    },
    {
        "id": "doc_sdk_stream_tool_input_json_delta_block_lifecycle",
        "class": "AgentSDK",
        "label": "StreamEvent tool-use input lifecycle: content_block_start begins the tool, input_json_delta chunks accumulate partial JSON, content_block_stop marks completion",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public streaming-message event mapping for SDK applications; no internal source structure.",
        "summary": "Official streaming-output documentation tracks streamed tool calls with three events: content_block_start identifies that a tool-use block begins; content_block_delta with input_json_delta carries arriving input chunks, which the application accumulates into JSON; content_block_stop marks that the tool call has completed. This entry complements the already-recorded generic tool-input JSON delta event with the start/stop block lifecycle around it.",
        "sources": [DOC_STREAM],
        "attributes": {
            "event_sequence": ["content_block_start", "content_block_delta/input_json_delta", "content_block_stop"],
            "accumulated_state": "current tool name and partial tool-input JSON",
        },
    },
    {
        "id": "doc_sdk_user_input_ask_user_question_canusetool_callback_tools_array",
        "class": "Tool",
        "label": "AskUserQuestion clarification flow: canUseTool callback receives the tool request; when restricting the tool list, AskUserQuestion must be included",
        "license_status": "official-public-documentation-entry",
        "permissions": "SDK user-input approval callback contract; AskUserQuestion remains available only if retained in an explicit tools array.",
        "summary": "Official user-input documentation: when Claude needs a multiple-choice clarifying question, it calls AskUserQuestion and the SDK triggers the canUseTool callback with toolName AskUserQuestion; the application displays the questions and options and returns the user selections. If query options restrict Claude to an explicit tools array, AskUserQuestion must be listed there, otherwise Claude cannot ask clarifying questions.",
        "sources": [DOC_INPUT],
        "attributes": {
            "callback": "canUseTool",
            "restricted_list_requirement": "include AskUserQuestion in the explicit tools array",
            "common_mode": "clarifying questions are especially common in plan mode",
        },
    },
]

relations = [
    ("doc_sdk_hosting_auth_secrets_api_key_inbound_outbound_proxy", "constrained_by", "agent_sdk_python", "Hosting credential-separation boundary hangs on the Python Agent SDK anchor; TypeScript SDK runtime follows the same documented hosting concerns.", DOC_HOSTING),
    ("doc_sdk_hosting_auth_secrets_api_key_inbound_outbound_proxy", "constrained_by", "agent_sdk_typescript", "Mirror SDK anchor for the public hosting auth and secrets boundary; credential separation applies to the hosted application, not to repository source disclosure.", DOC_HOSTING),
    ("doc_sdk_hosting_concurrency_subprocess_ram_consistent_hash", "integrates_with", "doc_sdk_hosting_subprocess_one_session_one_cli_process", "Concurrency capacity and routing attach to the existing one-session-to-one-subprocess hosting anchor.", DOC_HOSTING),
    ("doc_sdk_loop_parallel_tools_readonly_stateful_custom_readonly_hint", "integrates_with", "agent_sdk_python", "Parallel/sequential tool execution rule hangs on the Python SDK loop anchor; readOnlyHint naming matches the TypeScript SDK annotation field.", DOC_LOOP),
    ("doc_sdk_loop_parallel_tools_readonly_stateful_custom_readonly_hint", "integrates_with", "agent_sdk_typescript", "Mirror TypeScript SDK anchor for the documented tool-concurrency rule and custom-tool annotation.", DOC_LOOP),
    ("doc_sdk_hosting_resources_1gib_ram_5gib_disk_1cpu_starting_floor", "integrates_with", "doc_sdk_hosting_concurrency_subprocess_ram_consistent_hash", "Starting resource floor attaches to the existing capacity-planning entry; memory ceiling and session-load growth remain operator-measured.", DOC_HOSTING),
    ("doc_sdk_stream_tool_input_json_delta_block_lifecycle", "integrates_with", "doc_sdk_stream_event_partial_messages", "Tool-use block start/stop lifecycle attaches to the existing partial-message StreamEvent anchor.", DOC_STREAM),
    ("doc_sdk_user_input_ask_user_question_canusetool_callback_tools_array", "integrates_with", "tool_ask_user", "Clarifying-question callback flow attaches to the existing AskUserQuestion tool anchor.", DOC_INPUT),
]

added_inst = 0
for inst in new_instances:
    if inst["id"] in existing_ids:
        continue
    data["instances"].append(inst)
    existing_ids.add(inst["id"])
    added_inst += 1

added_rel = 0
for source, relation, target, note, source_url in relations:
    if source not in existing_ids or target not in existing_ids:
        raise RuntimeError(f"Missing anchor for relation {source} -> {relation} -> {target}")
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    data["relations"].append({
        "source_id": source,
        "source_label": next(i["label"] for i in data["instances"] if i["id"] == source),
        "relation": relation,
        "relation_label": relation,
        "target_id": target,
        "target_label": next(i["label"] for i in data["instances"] if i["id"] == target),
        "channel_or_note": note,
        "sources": [source_url],
    })
    existing_triples.add(triple)
    added_rel += 1

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel} total_instances={len(data['instances'])} total_relations={len(data['relations'])}")
