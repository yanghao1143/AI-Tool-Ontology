#!/usr/bin/env python3
"""45-minute phase: append verified official changelog/docs concepts to the on-disk ontology.

Rules enforced:
- Re-read latest JSON before writing; dedupe by instance ID, label and relation triple.
- Only official public documentation/changelog sources; community topics stay out of this increment.
- Every new instance attaches to an existing anchor through a declared relation; no orphans.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY_JSON = BASE / "claude_code_ontology.json"

ENV_URL = "https://code.claude.com/docs/en/env-vars.md"
OVERVIEW_URL = "https://code.claude.com/docs/en/features-overview.md"
CHANGELOG_URL = "https://code.claude.com/docs/en/changelog"

# id, class, label, license, summary, source, attributes, anchor_id, relation, note
NEW_INSTANCES: list[dict] = [
    {
        "id": "entry_2_1_332_session_save_compact_warning",
        "class": "Session",
        "label": "Session partial-save warning suggesting /compact in VS Code / Desktop Code tab",
        "license_status": "official-document-derived-entry",
        "summary": "Changelog 2.1.332: when part of a session could not be saved, the VS Code and Desktop Code tab warn and explain saving the remaining session with /compact; records the warning affordance, not transcript contents.",
        "sources": [CHANGELOG_URL],
        "attributes": {"version": "2.1.332", "origin": "official-changelog"},
        "anchor": "session_resume",
        "relation": "integrates_with",
        "note": "Attaches session-save warning to session resume/compact lifecycle.",
    },
    {
        "id": "entry_2_1_332_vertex_region_env_sonnet",
        "class": "Capability",
        "label": "VERTEX_REGION_CLAUDE_5_5_SONNET region selection for Vertex Sonnet and background requests",
        "license_status": "official-document-derived-entry",
        "summary": "Changelog 2.1.332: sonnet and background requests on Google Cloud Agent Platform read VERTEX_REGION_CLAUDE_5_5_SONNET; with only the 4_5 variable set they fall back to CLOUD_ML_REGION or us-east5. This records routing behavior, not credentials.",
        "sources": [CHANGELOG_URL, ENV_URL],
        "attributes": {"version": "2.1.332", "provider": "Google Cloud Agent Platform"},
        "anchor": "feat_third_party_provider",
        "relation": "integrates_with",
        "note": "Provider routing boundary anchored to third-party provider group.",
    },
    {
        "id": "entry_2_1_332_env_empty_string_unset_boundary",
        "class": "SecurityBoundary",
        "label": "Settings env empty string treated as unset; subprocess still inherits empty value",
        "license_status": "official-document-derived-entry",
        "summary": "Env-vars documentation: an empty settings-file env value is treated as unset for provider selection; subprocesses still inherit the empty value. Distinguishes selection-time unset semantics from process-environment inheritance.",
        "sources": [ENV_URL],
        "attributes": {"topic": "environment-variable-precedence-boundary"},
        "anchor": "doc_env_subprocess_scrub",
        "relation": "constrained_by",
        "note": "Attaches empty-value selection boundary to subprocess environment boundary.",
    },
    {
        "id": "doc_output_style_role_tone_format",
        "class": "Capability",
        "label": "Output style: session-wide role, tone and response format",
        "license_status": "official-document-derived-entry",
        "summary": "Overview documentation: an output style sets Claude's role, tone and response format for every response in a session; one active style can be switched at a time. It concerns response presentation rather than project facts stored in CLAUDE.md.",
        "sources": [OVERVIEW_URL],
        "attributes": {"extension_layer": "output-style"},
        "anchor": "feat_output_style",
        "relation": "integrates_with",
        "note": "Anchors response-format concept to existing output-style command entry.",
    },
    {
        "id": "doc_rules_paths_frontmatter_file_scope",
        "class": "MemoryFile",
        "label": ".claude/rules files with paths frontmatter scoped to matching files",
        "license_status": "official-document-derived-entry",
        "summary": "Overview documentation: rules files under .claude/rules can use paths frontmatter so language- or directory-specific guidance loads only when Claude works with matching files; this keeps CLAUDE.md focused on core conventions.",
        "sources": [OVERVIEW_URL],
        "attributes": {"extension_layer": "rules"},
        "anchor": "mem_rules_directory",
        "relation": "integrates_with",
        "note": "Attaches path-scoped rules concept to existing rules directory.",
    },
    {
        "id": "doc_skill_reference_vs_action",
        "class": "Skill",
        "label": "Reference skill versus action skill: knowledge supply versus invocable workflow",
        "license_status": "official-document-derived-entry",
        "summary": "Overview documentation: reference skills provide knowledge Claude uses through the session; action skills tell Claude to perform a specific workflow such as a /deploy checklist. The distinction separates reusable reference material from runnable procedures.",
        "sources": [OVERVIEW_URL],
        "attributes": {"extension_layer": "skill-kind"},
        "anchor": "skill_workflow",
        "relation": "integrates_with",
        "note": "Anchors skill-kind distinction to reusable skill workflow group.",
    },
    {
        "id": "doc_subagent_preloaded_skill_context_fork",
        "class": "PluginSkill",
        "label": "Subagent preloads named skills; a skill can run in isolated fork context",
        "license_status": "official-document-derived-entry",
        "summary": "Overview documentation: a custom subagent can preload skills through its skills field; a skill may run in an isolated context using context: fork. This records context-loading composition, not internal process implementation.",
        "sources": [OVERVIEW_URL],
        "attributes": {"extension_layer": "skill-subagent-composition"},
        "anchor": "plugin_subagent",
        "relation": "integrates_with",
        "note": "Attaches skill/subagent composition to plugin subagent anchor.",
    },
    {
        "id": "doc_extension_source_precedence_and_hook_merge",
        "class": "Capability",
        "label": "Extension name precedence by source scope; hooks merge across registered sources",
        "license_status": "official-document-derived-entry",
        "summary": "Overview documentation: skills/subagents and MCP servers override by name across managed, user, project, plugin and local/project scope; hooks instead merge so all registered matching-source hooks fire for their events. Records source layering, not a permission grant.",
        "sources": [OVERVIEW_URL],
        "attributes": {"extension_layer": "source-precedence"},
        "anchor": "mcp_protocol",
        "relation": "integrates_with",
        "note": "Protocol group anchor carries MCP scope precedence; hooks merge behavior noted in summary.",
    },
    {
        "id": "doc_hook_determinism_vs_skill_interpretation",
        "class": "HookEvent",
        "label": "Hook deterministic lifecycle execution versus skill instruction interpretation",
        "license_status": "official-document-derived-entry",
        "summary": "Overview documentation: a hook fires on its lifecycle event without Claude deciding; a skill loads instructions that Claude interprets, so outcome can vary. Hooks are enforcement points; skills supply reasoning and reference material.",
        "sources": [OVERVIEW_URL],
        "attributes": {"extension_layer": "hook-skill-comparison"},
        "anchor": "hook_permission",
        "relation": "integrates_with",
        "note": "Hook comparison anchored to permission hook event group.",
    },
    {
        "id": "doc_feature_context_cost_tradeoff",
        "class": "Capability",
        "label": "Extension context-window cost versus retained signal tradeoff",
        "license_status": "official-document-derived-entry",
        "summary": "Overview documentation: every added extension consumes context; too much context adds noise, can prevent correct skill triggers and weaken retained conventions. Records the documented cost/benefit tradeoff, not a tuning threshold.",
        "sources": [OVERVIEW_URL],
        "attributes": {"topic": "context-cost"},
        "anchor": "session_compact",
        "relation": "integrates_with",
        "note": "Context-cost tradeoff attached to compact/context management anchor.",
    },
    {
        "id": "doc_artifact_private_interactive_web_page",
        "class": "Tool",
        "label": "Artifact published as a private interactive web page rather than terminal text",
        "license_status": "official-document-derived-entry",
        "summary": "Overview documentation: an artifact publishes session output as a private, interactive web page for output the user wants to see or share visually instead of terminal text. Privacy and sharing remain governed by product permissions.",
        "sources": [OVERVIEW_URL],
        "attributes": {"extension_layer": "artifact"},
        "anchor": "tool_artifact",
        "relation": "integrates_with",
        "note": "Attaches artifact presentation boundary to existing artifact tool.",
    },
    {
        "id": "doc_dynamic_workflow_script_background_subagents",
        "class": "Capability",
        "label": "Dynamic workflow: script-written background run of many subagents returning one result",
        "license_status": "official-document-derived-entry",
        "summary": "Overview documentation: a dynamic workflow is a script Claude writes that runs many subagents in the background and returns one result; it suits work that outgrows a handful of subagents or findings needing cross-checking.",
        "sources": [OVERVIEW_URL],
        "attributes": {"extension_layer": "workflow"},
        "anchor": "sched_loop",
        "relation": "depends_on",
        "note": "Background workflow capability anchored to existing background loop/schedule group.",
    },
    {
        "id": "entry_env_settings_absolute_path_shorthand_boundary",
        "class": "SecurityBoundary",
        "label": "Settings env values copied as written; shell shorthand remains literal, paths need absolute form",
        "license_status": "official-document-derived-entry",
        "summary": "Env-vars documentation: settings-file env values are copied into the process environment as written and are not shell-processed; shorthand such as ~ or $HOME stays typed, so path variables must use an absolute path.",
        "sources": [ENV_URL],
        "attributes": {"topic": "environment-variable-value-encoding"},
        "anchor": "doc_env_settings_file_application",
        "relation": "constrained_by",
        "note": "Value-encoding boundary attached to settings env application entry.",
    },
]


def main() -> None:
    data = json.loads(ONTOLOGY_JSON.read_text())
    existing_instances = {i["id"]: i for i in data["instances"]}
    existing_labels = {i["label"].lower() for i in data["instances"]}
    existing_relations = {
        (r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]
    }

    added_instances: list[dict] = []
    added_relations: list[dict] = []
    anchor_ids = {i["id"] for i in data["instances"]}

    for item in NEW_INSTANCES:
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
            relation = {
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": item["relation"],
                "relation_label": item["relation"],
                "target_id": item["anchor"],
                "target_label": next(
                    i["label"] for i in data["instances"] if i["id"] == item["anchor"]
                ),
                "channel_or_note": item["note"],
            }
            data["relations"].append(relation)
            existing_relations.add(triple)
            added_relations.append(relation)

    ONTOLOGY_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(f"added instances={len(added_instances)} relations={len(added_relations)}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
