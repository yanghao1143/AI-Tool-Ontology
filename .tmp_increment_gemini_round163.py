#!/usr/bin/env python3
"""Gemini / ADK parallel ontology increment for round 163.

Adds only evidence-backed official ADK documentation nodes. Temporary helper;
not intended for formal commit.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
TBOX = ROOT / "tbox_definition.json"

tbox = json.loads(TBOX.read_text(encoding="utf-8"))
ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))

relation_label = {item["id"]: item["label"] for item in tbox["relation_types"]}

existing_ids = {item["id"] for item in ontology["instances"]}
existing_labels = {item.get("label", "").lower() for item in ontology["instances"]}
existing_triples = {
    (rel["source_id"], rel["relation"], rel["target_id"]) for rel in ontology["relations"]
}

new_instances = [
    {
        "id": "cap_adk_context_caching",
        "class": "Capability",
        "label": "ADK Context Caching model-side context reuse",
        "license_status": "official-public-docs-derived",
        "summary": "ADK Context Caching caches reusable long instructions or large datasets on a supporting generative model, including Gemini 2.0 and newer models, so the data need not be resent on every agent request. ContextCacheConfig is experimental and its API or behavior may change.",
        "sources": ["https://google.github.io/adk-docs/context/caching/"],
        "attributes": {"framework": "ADK", "experimental": True, "mechanism": "model-context-cache"},
    },
    {
        "id": "cap_adk_context_compaction",
        "class": "Capability",
        "label": "ADK EventsCompactionConfig automatic context compression",
        "license_status": "official-public-docs-derived",
        "summary": "ADK context compression is governed by EventsCompactionConfig rules. Token-based compaction is checked before a model call in SingleFlow by CompactionRequestProcessor and checked again in the Runner, reducing processing latency as session context grows.",
        "sources": ["https://google.github.io/adk-docs/context/compaction/"],
        "attributes": {"framework": "ADK", "configuration": "EventsCompactionConfig"},
    },
    {
        "id": "cap_adk_ambient_agents",
        "class": "Capability",
        "label": "ADK event-triggered ambient agents",
        "license_status": "official-public-docs-derived",
        "summary": "Ambient ADK agents run in response to an event or newly available data rather than human input. Because they run without human interaction, their outputs must be routed to a notification channel; the /run endpoint can create sessions automatically and connect an external HTTP client.",
        "sources": ["https://google.github.io/adk-docs/runtime/ambient-agents/"],
        "attributes": {"framework": "ADK", "trigger": "event-or-new-data", "human_interaction": False},
    },
    {
        "id": "perm_adk_tool_confirmation",
        "class": "PermissionBoundary",
        "label": "ADK Tool Confirmation human or supervising-system approval gate",
        "license_status": "official-public-docs-derived",
        "summary": "Tool Confirmation obtains a response from a human or supervising system before a workflow proceeds, covering decision-making, verification, security and oversight. The feature is experimental in ADK TypeScript, Go and Kotlin.",
        "sources": ["https://google.github.io/adk-docs/tools-custom/confirmation/"],
        "attributes": {
            "framework": "ADK",
            "experimental_languages": ["TypeScript", "Go", "Kotlin"],
            "gate": "before-tool-workflow-continuation",
        },
    },
    {
        "id": "tool_adk_openapi_toolset",
        "class": "Tool",
        "label": "ADK OpenAPIToolset REST API generated tools",
        "license_status": "official-public-docs-derived",
        "summary": "OpenAPIToolset generates callable RestApiTool instances directly from an OpenAPI Specification v3.x, so an agent can call external REST web services without manually defining a separate function tool for each endpoint.",
        "sources": ["https://google.github.io/adk-docs/tools-custom/openapi-tools/"],
        "attributes": {"framework": "ADK", "specification": "OpenAPI v3.x", "generated_tool": "RestApiTool"},
    },
    {
        "id": "integration_adk_mcp_tools",
        "class": "IntegrationArtifact",
        "label": "ADK MCP external data, resource and tool connector",
        "license_status": "official-public-docs-derived",
        "summary": "ADK uses an MCP client to reach external data sources, resources, prompts and tool functions exposed by an MCP Server. MCP follows an open client-server architecture as the connection mechanism between a generative AI model and external systems.",
        "sources": ["https://google.github.io/adk-docs/tools-custom/mcp-tools/"],
        "attributes": {"framework": "ADK", "protocol": "MCP", "architecture": "client-server"},
    },
    {
        "id": "session_adk_rewind",
        "class": "Session",
        "label": "ADK session Rewind prior request state restoration",
        "license_status": "official-public-docs-derived",
        "summary": "ADK Session Rewind reverts a session to a previous request state, undoing a specified request and the requests after it to correct mistakes, explore alternatives or restart from a known good point. Rewind restores only ADK-managed session-level resources; app-level or user-level global resources are outside this restore scope.",
        "sources": ["https://google.github.io/adk-docs/sessions/session/rewind/"],
        "attributes": {"framework": "ADK", "restore_scope": "adk-managed-session-level-resources"},
    },
    {
        "id": "session_adk_state_scratchpad",
        "class": "Session",
        "label": "ADK session.state per-conversation mutable scratchpad",
        "license_status": "official-public-docs-derived",
        "summary": "session.state is the dedicated mutable key-value scratchpad for one agent conversation, holding information the agent must recall or track for the current exchange. The full history remains in session.events; whether state survives an application restart depends on the selected Session Service implementation.",
        "sources": ["https://google.github.io/adk-docs/sessions/state/"],
        "attributes": {"framework": "ADK", "history_field": "session.events", "state_field": "session.state"},
    },
]

business_relations = [
    ("agent_google_adk", "exposes", "cap_adk_context_caching", "ADK exposes model-side context caching"),
    ("agent_google_adk", "exposes", "cap_adk_context_compaction", "ADK exposes automatic context compression"),
    ("agent_google_adk", "exposes", "cap_adk_ambient_agents", "ADK exposes event-triggered ambient agents"),
    ("agent_google_adk", "constrained_by", "perm_adk_tool_confirmation", "ADK workflow continuation is gated by tool confirmation"),
    ("agent_google_adk", "integrates_with", "tool_adk_openapi_toolset", "ADK integrates OpenAPI-generated REST tools"),
    ("agent_google_adk", "integrates_with", "integration_adk_mcp_tools", "ADK integrates MCP external connectors"),
    ("integration_adk_mcp_tools", "connects_via", "mcp_protocol", "ADK MCP connector communicates over MCP"),
    ("session_adk_rewind", "depends_on", "agent_adk_session_service", "Session Rewind operates through the ADK Session Service"),
    ("session_adk_state_scratchpad", "depends_on", "agent_adk_session_service", "Session state persistence depends on the Session Service"),
]

added_instances = []
added_relations = []
skipped = []

for inst in new_instances:
    if inst["id"] in existing_ids:
        skipped.append(inst["id"])
        continue
    if inst["label"].lower() in existing_labels:
        skipped.append(inst["id"] + " (label duplicate)")
        continue
    ontology["instances"].append(inst)
    added_instances.append(inst)
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"].lower())

    triple = ("class:" + inst["class"], "instance_of", inst["id"])
    if triple not in existing_triples:
        ontology["relations"].append(
            {
                "source_id": triple[0],
                "source_label": inst["class"],
                "relation": "instance_of",
                "relation_label": relation_label["instance_of"],
                "target_id": inst["id"],
                "target_label": inst["label"],
                "channel_or_note": "",
            }
        )
        added_relations.append(triple)

for source, relation, target, note in business_relations:
    triple = (source, relation, target)
    if triple in existing_triples:
        skipped.append(source + " " + relation + " " + target)
        continue
    if source not in existing_ids or target not in existing_ids:
        raise SystemExit(f"missing endpoint: {source} -> {target}")
    source_inst = next(x for x in ontology["instances"] if x["id"] == source)
    target_inst = next(x for x in ontology["instances"] if x["id"] == target)
    ontology["relations"].append(
        {
            "source_id": source,
            "source_label": source_inst["label"],
            "relation": relation,
            "relation_label": relation_label[relation],
            "target_id": target,
            "target_label": target_inst["label"],
            "channel_or_note": note,
        }
    )
    added_relations.append(triple)
    existing_triples.add(triple)

shutil.copy2(ONTOLOGY, ROOT / "claude_code_ontology.json.bak-gemini-round163")
ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"added_instances={len(added_instances)} added_relations={len(added_relations)} skipped={skipped}")
