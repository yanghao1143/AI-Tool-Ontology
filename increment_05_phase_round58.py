#!/usr/bin/env python3
"""05-phase round 58: merge verified official documentation-derived ontology increment."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

instances = [
    {
        "id": "doc_mcp_server_scope_hierarchy_precedence",
        "class": "Capability",
        "label": "MCP server definition scope hierarchy and precedence",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public MCP configuration precedence boundary; server definitions still follow repository, connector, plugin and permission policy.",
        "summary": "Official MCP documentation: when the same server appears in more than one scope, Claude Code connects once and uses the highest-precedence source definition; fields are not merged across scopes. The entry records source precedence and duplicate-matching boundary, not internal configuration storage implementation.",
        "sources": ["https://code.claude.com/docs/en/mcp"],
        "attributes": {"origin": "official-documentation", "topic": "mcp-scope-hierarchy-precedence"},
    },
    {
        "id": "doc_mcp_automatic_reconnection_backoff",
        "class": "Capability",
        "label": "MCP automatic reconnection and retry backoff",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public connection-retry behavior; authentication failures, server availability and configuration changes remain governed by MCP and permission policy.",
        "summary": "Official MCP documentation: dropped remote servers reconnect with exponential backoff; transient HTTP/SSE first-connection failures and capability discovery requests have separate retry limits. Authentication, not-found, stdio first-connection and WebSocket first-connection cases are excluded from these automatic retries.",
        "sources": ["https://code.claude.com/docs/en/mcp"],
        "attributes": {"origin": "official-documentation", "topic": "mcp-automatic-reconnection-backoff"},
    },
    {
        "id": "doc_troubleshooting_terminal_table_row_display_cap",
        "class": "Capability",
        "label": "Terminal Markdown table row display cap",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public terminal display boundary; conversation contents and /copy output are not truncated by this display cap.",
        "summary": "Official troubleshooting documentation: a Markdown table with more than 200 rows renders the first 200 rows followed by a hidden-row notice. Only the terminal display is capped; the full table remains in the conversation and /copy copies every row.",
        "sources": ["https://code.claude.com/docs/en/troubleshooting"],
        "attributes": {"origin": "official-documentation", "topic": "terminal-table-row-display-cap"},
    },
    {
        "id": "doc_troubleshooting_autocompact_thrashing_recovery",
        "class": "Session",
        "label": "Auto-compaction thrashing stop and recovery path",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public compaction recovery boundary; file reads, subagent isolation and /clear remain subject to permission mode and repository policy.",
        "summary": "Official troubleshooting documentation: after automatic compaction succeeds but a file or tool output refills the context window repeatedly, Claude Code stops retrying to avoid a non-progressing loop. Recovery uses smaller chunked reads, a focused /compact, a separate-context subagent, or /clear when earlier conversation is no longer needed.",
        "sources": ["https://code.claude.com/docs/en/troubleshooting"],
        "attributes": {"origin": "official-documentation", "topic": "autocompact-thrashing-recovery"},
    },
    {
        "id": "doc_troubleshooting_sandbox_clipboard_command_boundary",
        "class": "SecurityBoundary",
        "label": "Sandboxed Bash clipboard command boundary",
        "license_status": "official-public-documentation-entry",
        "permissions": "Sandbox isolation remains enforced on Bash commands; /copy writes from the Claude Code process rather than from a sandboxed command.",
        "summary": "Official troubleshooting documentation: clipboard utilities such as pbcopy, xclip and wl-copy may fail to reach the system clipboard from inside a sandboxed Bash command. excludedCommands alone does not remove this sandbox boundary; /copy writes from the Claude Code process itself and provides a file-path fallback.",
        "sources": ["https://code.claude.com/docs/en/troubleshooting"],
        "attributes": {"origin": "official-documentation", "topic": "sandbox-clipboard-command-boundary"},
    },
]

relations = [
    ("cap_mcp_tools", "exposes", "doc_mcp_server_scope_hierarchy_precedence", "MCP tool integration exposes the documented server-definition scope precedence boundary."),
    ("cap_mcp_tools", "exposes", "doc_mcp_automatic_reconnection_backoff", "MCP tool integration exposes the documented automatic reconnection and retry-backoff behavior."),
    ("surface_terminal", "exposes", "doc_troubleshooting_terminal_table_row_display_cap", "Terminal surface exposes the documented Markdown table row display cap."),
    ("session_compact", "exposes", "doc_troubleshooting_autocompact_thrashing_recovery", "Compact session capability exposes the documented thrashing stop and recovery path."),
    ("boundary_permission_sandbox", "constrained_by", "doc_troubleshooting_sandbox_clipboard_command_boundary", "Sandbox permission boundary constrains clipboard utility commands and records the /copy process-side exception."),
]

disk = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
prev_inst = {item["id"]: item for item in disk.get("instances", [])}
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
        source_label = next((item["label"] for item in prev_inst.values() if item["id"] == source), source)
        target_label = next((item["label"] for item in prev_inst.values() if item["id"] == target), target)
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
