#!/usr/bin/env python3
"""20-minute phase round 21: add verified official goal, telemetry, headless and skills boundaries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOCS = {
    "goal": "https://code.claude.com/docs/en/goal.md",
    "observability": "https://code.claude.com/docs/en/observability.md",
    "headless": "https://code.claude.com/docs/en/headless.md",
    "large_codebases": "https://code.claude.com/docs/en/large-codebases.md",
    "skills": "https://code.claude.com/docs/en/skills.md",
    "hooks": "https://code.claude.com/docs/en/hooks.md",
}

NEW = [
    {
        "id": "doc_goal_evaluator_small_fast_model_no_tools",
        "class": "Capability",
        "label": "/goal evaluator: session-configured provider, small fast model and tool-free verdict",
        "summary": "Official goal documentation: each finished turn sends the condition and conversation to the configured small fast model; the evaluator runs on the session provider and does not call tools, so it judges only available conversation evidence. This entry records the public evaluation boundary, not an internal model route or ranking.",
        "sources": [DOCS["goal"]],
        "anchor": "bp_goal_condition",
        "relation": "depends_on",
        "note": "Evaluator model boundary hangs on the existing goal condition anchor.",
        "attributes": {"area": "goal-evaluator-model", "evaluator_calls_tools": False},
    },
    {
        "id": "doc_goal_haiku_model_global_background_use",
        "class": "Capability",
        "label": "ANTHROPIC_DEFAULT_HAIKU_MODEL also resolves haiku alias, title generation and other small-model tasks",
        "summary": "Official goal documentation warns that ANTHROPIC_DEFAULT_HAIKU_MODEL is not scoped only to /goal evaluation: Claude Code reads it everywhere the small fast model is used, including the haiku alias resolution, session title generation and other background tasks.",
        "sources": [DOCS["goal"]],
        "anchor": "doc_goal_evaluator_verdicts",
        "relation": "depends_on",
        "note": "Global small-model variable boundary hangs on the existing goal verdict anchor.",
        "attributes": {"area": "goal-haiku-model-scope", "environment_variable": "ANTHROPIC_DEFAULT_HAIKU_MODEL"},
    },
    {
        "id": "doc_otel_agent_resource_metadata_filter",
        "class": "Capability",
        "label": "Telemetry service name and resource attributes filter multiple agents or SDK-backed services in one collector",
        "summary": "Official observability documentation: with several agents or an SDK beside other services exporting to the same collector, override service.name and attach resource metadata; each emitted span, metric and event carries those resource attributes for backend filtering. The entry records public telemetry labeling, not sensitive payload contents.",
        "sources": [DOCS["observability"]],
        "anchor": "doc_otel_service_name_and_resource_attributes",
        "relation": "integrates_with",
        "note": "Multi-agent telemetry filtering hangs on the existing resource-attribute anchor.",
        "attributes": {"area": "telemetry-agent-resource-filter", "default_service_name": "claude-code"},
    },
    {
        "id": "doc_otel_agent_trace_reading_span_model",
        "class": "IntegrationArtifact",
        "label": "Agent traces expose interaction, request, tool and hook spans for reading an agent run",
        "summary": "Official observability documentation groups enhanced agent-loop spans into readable agent traces; these public span surfaces let callers inspect an interaction and its tool/hook work. Internal span ordering, sampling policy and private data contents are not inferred from this entry.",
        "sources": [DOCS["observability"]],
        "anchor": "doc_otel_enhanced_agent_loop_trace_spans",
        "relation": "exposes",
        "note": "Trace-reading surface hangs on the existing enhanced agent-loop span anchor.",
        "attributes": {"area": "telemetry-agent-traces-read"},
    },
    {
        "id": "doc_headless_init_plugins_and_plugin_errors_fields",
        "class": "AgentSDK",
        "label": "system/init plugins array and plugin_errors array record loaded plugins versus load failures",
        "summary": "Official headless documentation: system/init exposes a plugins array for successfully loaded plugins with name and path; plugin_errors lists load-time failures with plugin, type and message, including unsatisfied dependency versions and --plugin-dir archive or missing-path failures. A failed plugin is absent from plugins; the errors key is omitted when there are none.",
        "sources": [DOCS["headless"]],
        "anchor": "doc_headless_subagent_stream_parent_tool_use_id",
        "relation": "integrates_with",
        "note": "Init plugin/error fields hang on the existing headless stream-event anchor.",
        "attributes": {"area": "headless-init-plugin-fields", "event": "system/init"},
    },
    {
        "id": "doc_headless_plugin_install_event_statuses",
        "class": "AgentSDK",
        "label": "system/plugin_install stream event reports started, installed, failed and completed marketplace install states",
        "summary": "Official headless documentation: when CLAUDE_CODE_SYNC_PLUGIN_INSTALL is set, Claude Code emits system/plugin_install events before the first turn. started and completed bracket the overall install; installed and failed report individual marketplaces. The event stream supports external UI progress, not internal marketplace resolution.",
        "sources": [DOCS["headless"]],
        "anchor": "doc_headless_api_retry_system_event",
        "relation": "integrates_with",
        "note": "Plugin install event states hang on the existing headless system-event anchor.",
        "attributes": {
            "area": "headless-plugin-install-event",
            "environment_variable": "CLAUDE_CODE_SYNC_PLUGIN_INSTALL",
            "statuses": ["started", "installed", "failed", "completed"],
        },
    },
    {
        "id": "doc_headless_stdin_pipe_and_script_reviewer",
        "class": "Skill",
        "label": "Non-interactive stdin pipe feeds diff or log to claude -p; wrapper script acts as project linter or reviewer",
        "summary": "Official headless documentation: a non-interactive call reads stdin, so a build log or diff can be piped in and the response redirected out; a package script can wrap claude -p as a project-specific typo linter or reviewer. Piping the diff means the reviewer does not need Bash permission to read it; this entry records the documented script boundary, not a general permission bypass.",
        "sources": [DOCS["headless"]],
        "anchor": "wf_pipe_noninteractive",
        "relation": "integrates_with",
        "note": "Scripted reviewer pattern hangs on the existing non-interactive pipe workflow anchor.",
        "attributes": {"area": "headless-stdin-script-reviewer", "command_shape": "git diff main | claude -p"},
    },
    {
        "id": "doc_headless_init_metadata_precedence",
        "class": "AgentSDK",
        "label": "system/init reports model, tools, MCP servers and loaded plugins; install or hook events may precede it",
        "summary": "Official headless documentation: system/init carries session metadata such as model, tools, MCP servers and loaded plugins. It is normally the first stream event, but plugin_install events can appear when synchronization is enabled, and hook_started, hook_progress and hook_response events can stream while SessionStart or Setup hooks run.",
        "sources": [DOCS["headless"]],
        "anchor": "doc_headless_subagent_stream_parent_tool_use_id",
        "relation": "exposes",
        "note": "Init metadata and startup-event precedence hang on the existing headless stream anchor.",
        "attributes": {"area": "headless-init-metadata-precedence", "event": "system/init"},
    },
    {
        "id": "doc_skill_per_directory_scope_skill_md",
        "class": "PluginSkill",
        "label": "Per-directory skills under .claude/skills scope a package or subsystem and load on demand",
        "summary": "Official large-codebase documentation: a subdirectory may define stack-specific skills in its .claude/skills directory; commit SKILL.md with the area's code so clones receive them. In a monorepo this is one set per package; in a single large tree it can be one set per subsystem such as src/db/.claude/skills.",
        "sources": [DOCS["large_codebases"], DOCS["skills"]],
        "anchor": "doc_feature_skill_subagent_composition",
        "relation": "integrates_with",
        "note": "Per-directory skill layout hangs on the existing skill composition anchor.",
        "attributes": {"area": "skill-per-directory-scope", "skill_file": "SKILL.md", "directory": ".claude/skills/"},
    },
    {
        "id": "doc_skill_discovery_name_description_on_demand_content",
        "class": "PluginSkill",
        "label": "Skill discovery reads name and description; only the chosen skill's full content enters context",
        "summary": "Official large-codebase documentation: when many directories contribute skills, Claude chooses from each discovered skill's name and description; the selected skill's full content then loads into context. Keeping the description list small is a discoverability and context-size boundary.",
        "sources": [DOCS["large_codebases"], DOCS["skills"]],
        "anchor": "doc_feature_skill_mcp_composition",
        "relation": "depends_on",
        "note": "Discovery-on-demand loading boundary hangs on the existing skill/MCP composition anchor.",
        "attributes": {"area": "skill-discovery-description-on-demand"},
    },
    {
        "id": "doc_skill_scope_subdir_parent_root_user_enterprise",
        "class": "PermissionBoundary",
        "label": "Skill scope follows launch directory: subdirectory, ancestors to root, user and enterprise levels",
        "summary": "Official large-codebase documentation: starting from a subdirectory exposes skills in that directory, every parent up to the repository root, and user/enterprise levels; starting at the root adds root skills and skills from subdirectories touched during the session. This records filesystem-scope visibility, not plugin installation scope.",
        "sources": [DOCS["large_codebases"], DOCS["skills"]],
        "anchor": "doc_feature_skill_subagent_composition",
        "relation": "constrained_by",
        "note": "Skill filesystem scope hangs on the existing skill composition anchor as a boundary.",
        "attributes": {"area": "skill-directory-scope", "levels": ["subdirectory", "parent-to-root", "user", "enterprise"]},
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}
    added_i = added_r = 0

    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor: {entry['anchor']}")
        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "official-doc-derived",
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": entry.get("attributes", {}),
        }
        instances[entry["id"]] = inst
        added_i += 1

        type_key = (f"class:{entry['class']}", "instance_of", entry["id"])
        if type_key not in relations:
            data["relations"].append({
                "source_id": f"class:{entry['class']}",
                "source_label": entry["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": entry["id"],
                "target_label": inst["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })
            relations.add(type_key)
            added_r += 1

        rel_key = (entry["id"], entry["relation"], entry["anchor"])
        if rel_key not in relations:
            data["relations"].append({
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": relation_labels[entry["relation"]],
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            })
            relations.add(rel_key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
