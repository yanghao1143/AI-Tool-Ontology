#!/usr/bin/env python3
"""Cron 17623624891394: append verified official documentation and changelog concepts.

Rules:
- Re-read latest JSON before writing; dedupe by ID, label and relation triple.
- Only official public documentation or changelog sources.
- Each new instance attaches to an existing anchor; no orphaned ABox record.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

OBSERVABILITY = "https://code.claude.com/docs/en/observability.md"
LARGE_CODEBASES = "https://code.claude.com/docs/en/large-codebases.md"
CONTEXT_WINDOW = "https://code.claude.com/docs/en/context-window.md"
TOOL_SEARCH = "https://code.claude.com/docs/en/tool-search.md"
TODO_TRACKING = "https://code.claude.com/docs/en/todo-tracking.md"
CHANGELOG = "https://code.claude.com/docs/en/changelog.md"

NEW = [
    {
        "id": "doc_otel_telemetry_enable_and_exporter_selection",
        "class": "Capability",
        "label": "Telemetry remains disabled until CLAUDE_CODE_ENABLE_TELEMETRY=1 and an exporter is selected",
        "license_status": "official-document-derived-entry",
        "summary": "Official observability documentation: telemetry is off until CLAUDE_CODE_ENABLE_TELEMETRY=1 is set and at least one exporter is configured. The common configuration sends traces, metrics and events over OTLP HTTP to a collector; SDK per-call env options can pass the exporter configuration to the CLI child process. This records the enablement boundary, not collector credentials or internal telemetry payloads.",
        "sources": [OBSERVABILITY],
        "attributes": {"enablement_env": "CLAUDE_CODE_ENABLE_TELEMETRY=1", "exporter_required": True, "transport": "OTLP HTTP"},
        "anchor": "doc_otel_signal_exporters",
        "relation": "depends_on",
        "note": "Enablement and exporter selection anchored to existing OTel signal exporter entry.",
    },
    {
        "id": "doc_otel_w3c_trace_context_propagation",
        "class": "Channel",
        "label": "SDK propagates W3C TRACEPARENT and TRACESTATE into the CLI subprocess",
        "license_status": "official-document-derived-entry",
        "summary": "Official observability documentation: when query() runs inside an active application OpenTelemetry span, the SDK injects TRACEPARENT and TRACESTATE into the child process environment. The CLI reads them so claude_code.interaction becomes a child of the application span; OTLP event records emitted during the run carry matching trace_id and span_id for joining events to spans.",
        "sources": [OBSERVABILITY],
        "attributes": {"context_fields": ["TRACEPARENT", "TRACESTATE"], "child_span": "claude_code.interaction"},
        "anchor": "doc_sdk_otel_trace_link_enduser_and_export_control",
        "relation": "integrates_with",
        "note": "W3C trace propagation anchored to existing SDK trace-linking entry.",
    },
    {
        "id": "doc_otel_service_name_and_resource_attributes",
        "class": "Capability",
        "label": "OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES tag every emitted span, metric and event",
        "license_status": "official-document-derived-entry",
        "summary": "Official observability documentation: the CLI defaults service.name to claude-code. Several agents or SDK services sharing one collector can override the service name and attach deployment metadata through OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES; these values are applied as OpenTelemetry resource attributes on every span, metric and event the agent emits.",
        "sources": [OBSERVABILITY],
        "attributes": {"default_service_name": "claude-code", "service_env": "OTEL_SERVICE_NAME", "resource_env": "OTEL_RESOURCE_ATTRIBUTES"},
        "anchor": "feat_otel_resource_attributes",
        "relation": "integrates_with",
        "note": "Service-name and resource tagging anchored to existing fixed telemetry resource-attribute entry.",
    },
    {
        "id": "doc_otel_enhanced_agent_loop_trace_spans",
        "class": "IntegrationArtifact",
        "label": "Enhanced telemetry exposes interaction, llm_request, tool and hook agent-loop spans",
        "license_status": "official-document-derived-entry",
        "summary": "Official observability documentation: with CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1, each agent-loop step becomes an inspectable span. claude_code.interaction wraps one turn; claude_code.llm_request wraps each API call with model, latency and token attributes; claude_code.tool wraps tool invocation with permission-wait and execution child spans; claude_code.hook wraps hook execution. This records public span boundaries, not internal model routing.",
        "sources": [OBSERVABILITY],
        "attributes": {"beta_env": "CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1", "spans": ["claude_code.interaction", "claude_code.llm_request", "claude_code.tool", "claude_code.hook"]},
        "anchor": "doc_sdk_otel_trace_link_enduser_and_export_control",
        "relation": "integrates_with",
        "note": "Agent-loop span inventory anchored to existing SDK trace-linking entry.",
    },
    {
        "id": "doc_large_codebase_launch_directory_access_and_memory_scope",
        "class": "PermissionBoundary",
        "label": "Launch directory determines granted file access, startup CLAUDE.md scope and applicable project settings",
        "license_status": "official-document-derived-entry",
        "summary": "Official large-codebase documentation: launching claude from the repository root exposes every file and loads only the root CLAUDE.md at startup, while a subdirectory launch grants that subtree and loads its CLAUDE.md plus ancestors. Project settings in .claude/settings.json are not inherited from parent directories the way CLAUDE.md files are. The entry records directory-scoped access and memory-loading boundaries.",
        "sources": [LARGE_CODEBASES],
        "attributes": {"root_access": "every file", "subtree_access": "subdirectory plus granted additions", "settings_inheritance": "project settings are not inherited like CLAUDE.md"},
        "anchor": "doc_large_codebase_layered_claude_md",
        "relation": "constrained_by",
        "note": "Launch-directory access boundary anchored to layered CLAUDE.md entry.",
    },
    {
        "id": "doc_large_codebase_additional_directories_cross_package_access",
        "class": "PermissionBoundary",
        "label": "additionalDirectories grants sibling package or separate-checkout access outside the working directory",
        "license_status": "official-document-derived-entry",
        "summary": "Official large-codebase documentation: a subdirectory launch initially reads and writes only that directory. When a change spans sibling packages or another checked-out repository, additionalDirectories in .claude/settings.json grants access to directories outside the working directory. This records the cross-package authorization mechanism, not a blanket filesystem grant.",
        "sources": [LARGE_CODEBASES],
        "attributes": {"setting": "additionalDirectories", "scope": "directories outside the working directory"},
        "anchor": "perm_additional_dirs",
        "relation": "integrates_with",
        "note": "Cross-package directory grant anchored to existing additional-directories permission entry.",
    },
    {
        "id": "doc_large_codebase_on_demand_skills_plugins_central_conventions",
        "class": "Plugin",
        "label": "Centralize stale layered conventions in on-demand skills and centrally owned plugins",
        "license_status": "official-document-derived-entry",
        "summary": "Official large-codebase documentation: as per-directory CLAUDE.md files drift, conventions and reference material should move out of always-loaded instructions into mechanisms that load on demand. Skills hold reference material relevant to a task; plugins are versioned bundles of skills, hooks and commands owned centrally by the team maintaining the repository setup.",
        "sources": [LARGE_CODEBASES],
        "attributes": {"on_demand_components": ["Skills", "Plugins"], "plugin_components": ["skills", "hooks", "commands"]},
        "anchor": "plugin_bundle",
        "relation": "integrates_with",
        "note": "Centralized convention packaging anchored to existing plugin bundle entry.",
    },
    {
        "id": "doc_large_codebase_sessionstart_hook_plugin_recommendation",
        "class": "HookEvent",
        "label": "SessionStart hook maps launch directory to a repository-owned plugin recommendation",
        "license_status": "official-document-derived-entry",
        "summary": "Official large-codebase documentation: after conventions live in plugins, a teammate in an unfamiliar tree may lack a signal for the area plugin. A SessionStart hook can read the launch directory from hook input, look it up in a committed path-to-plugin map, and print plain recommendation text to stdout; Claude Code adds that text to context before the first prompt.",
        "sources": [LARGE_CODEBASES],
        "attributes": {"hook": "SessionStart", "input": "launch directory", "output": "plain recommendation text on stdout"},
        "anchor": "hook_session_start",
        "relation": "integrates_with",
        "note": "Directory-to-plugin recommendation hook anchored to existing SessionStart event entry.",
    },
    {
        "id": "doc_context_window_compaction_survivors",
        "class": "MemoryContext",
        "label": "Compaction preserves system prompt, output style, disk-reinjected rules, memory, rebuilt skill descriptions and fresh Git snapshot",
        "license_status": "official-document-derived-entry",
        "summary": "Official context-window documentation: after compaction, the system prompt and output style still apply; project-root CLAUDE.md and unscoped rules are reinjected from disk; auto memory is reinjected from disk; skill descriptions are rebuilt from current skills and reinjected; a Git status snapshot present at session start is read fresh from the repository. The entry records what survives rather than transcript message contents.",
        "sources": [CONTEXT_WINDOW],
        "attributes": {"survivors": ["system prompt", "output style", "root CLAUDE.md and unscoped rules", "auto memory", "rebuilt skill descriptions", "fresh Git status snapshot"]},
        "anchor": "mem_compaction_reinject",
        "relation": "integrates_with",
        "note": "Compaction survivor inventory anchored to existing post-compaction reinjection entry.",
    },
    {
        "id": "doc_context_window_automatic_compaction_before_limit",
        "class": "Session",
        "label": "Automatic compaction runs near the context limit; a full window does not end the session",
        "license_status": "official-document-derived-entry",
        "summary": "Official context-window documentation: Claude Code compacts automatically as it approaches the limit, so a full context window does not end the session. The automatic pass follows the same compaction behavior as /compact; users can also run a focused /compact before a long new task, and idle compaction applies separately to conversations left idle.",
        "sources": [CONTEXT_WINDOW],
        "attributes": {"trigger": "near context limit", "manual_focused_command": "/compact", "idle_compaction": "separate setting-driven behavior"},
        "anchor": "session_compact",
        "relation": "integrates_with",
        "note": "Automatic compaction trigger anchored to existing Compact session entry.",
    },
    {
        "id": "doc_tool_search_model_support_and_platform_defaults",
        "class": "Capability",
        "label": "Tool search defaults on except unsupported models; Agent Platform generation and beta-header limits override ENABLE_TOOL_SEARCH",
        "license_status": "official-document-derived-entry",
        "summary": "Official tool-search documentation: tool search is on by default. Models on the SDK unsupported-model list load definitions upfront and no ENABLE_TOOL_SEARCH value overrides that. On Google Cloud Agent Platform, Opus 4.5, Sonnet 4.5, Haiku 4.5 and later default to tool search; earlier platform models load definitions upfront because their serving stack rejects the required beta header, and ENABLE_TOOL_SEARCH cannot override this.",
        "sources": [TOOL_SEARCH],
        "attributes": {"default": "on", "unsupported_model_override": "none", "agent_platform_earlier_models": "upfront definitions due to beta-header rejection"},
        "anchor": "doc_sdk_tool_search_deferral_optimization_limit",
        "relation": "constrained_by",
        "note": "Model and platform tool-search defaults anchored to existing deferral/limit entry.",
    },
    {
        "id": "doc_todo_creation_conditions_for_multistep_work",
        "class": "Tool",
        "label": "Task-tracking todos are created for multi-step tasks, listed work, longer operations and explicit todo requests",
        "license_status": "official-document-derived-entry",
        "summary": "Official todo-tracking documentation: in a session with task-tracking tools, Claude creates todos for complex multi-step work requiring three or more distinct actions, user-provided lists with multiple items, longer operations that benefit from progress tracking, and explicit requests to organize work. Very short or single-step requests may skip todos.",
        "sources": [TODO_TRACKING],
        "attributes": {"creation_conditions": ["three-or-more-action complex task", "user-provided multi-item list", "longer operation", "explicit todo request"], "skipped": "very short or single-step requests"},
        "anchor": "doc_sdk_todo_lifecycle_and_progress_watch",
        "relation": "integrates_with",
        "note": "Todo creation conditions anchored to existing todo lifecycle/progress observation entry.",
    },
    {
        "id": "entry_2_1_332_task_id_reuse_deleted_task_and_blocker_fix",
        "class": "Tool",
        "label": "Task ID reuse, deleted-task revival and completed-task blocker listing fixed after concurrent task updates",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: after several tasks are deleted or updated at once, task IDs no longer reuse values, deleted tasks do not return, and TaskGet no longer lists completed tasks as blockers. This records the task-list consistency boundary; it does not expose internal task storage layout.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "fixed_behavior": ["task ID reuse", "deleted task revival", "completed tasks listed as blockers"]},
        "anchor": "tool_task_update",
        "relation": "integrates_with",
        "note": "Task-list consistency fix anchored to existing TaskUpdate tool entry.",
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    existing_instances = {i["id"]: i for i in data["instances"]}
    existing_labels = {i["label"].lower() for i in data["instances"]}
    existing_relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    anchor_ids = set(existing_instances)

    added_instances = []
    added_relations = []

    for item in NEW:
        if item["id"] in existing_instances:
            continue
        if item["label"].lower() in existing_labels:
            continue
        if item["anchor"] not in anchor_ids:
            raise SystemExit(f"Missing anchor: {item['anchor']}")

        instance = {
            "id": item["id"],
            "class": item["class"],
            "label": item["label"],
            "license_status": item["license_status"],
            "summary": item["summary"],
            "sources": item["sources"],
            "attributes": item["attributes"],
        }
        data["instances"].append(instance)
        existing_instances[item["id"]] = instance
        added_instances.append(instance)

        triple = (item["id"], item["relation"], item["anchor"])
        if triple not in existing_relations:
            anchor = next(i for i in data["instances"] if i["id"] == item["anchor"])
            relation = {
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": item["relation"],
                "relation_label": item["relation"],
                "target_id": item["anchor"],
                "target_label": anchor["label"],
                "channel_or_note": item["note"],
            }
            data["relations"].append(relation)
            existing_relations.add(triple)
            added_relations.append(relation)

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(added_instances)} relations={len(added_relations)}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
