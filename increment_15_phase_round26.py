#!/usr/bin/env python3
"""Phase 15 round 26: merge verified official documentation increment into ontology JSON."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

SOURCE_SCHEDULED = "https://code.claude.com/docs/en/scheduled-tasks.md"
SOURCE_MODEL = "https://code.claude.com/docs/en/model-config.md"

instances = [
    {
        "id": "doc_scheduled_task_loop_md_default_prompt",
        "class": "Capability",
        "label": "loop.md customizes the bare /loop default maintenance prompt",
        "license_status": "capability-derived",
        "summary": "A project loop.md file replaces the built-in /loop maintenance prompt for bare /loop; it supplies one default prompt and does not become a list of separate scheduled tasks, while an explicit command-line prompt overrides it.",
        "sources": [SOURCE_SCHEDULED],
        "attributes": {"topic": "scheduled-tasks", "scope": "session-scoped loop prompt"},
    },
    {
        "id": "doc_scheduled_task_one_shot_early_reminder_boundary",
        "class": "PermissionBoundary",
        "label": "One-shot scheduled reminder may run up to 90 seconds before the :00 or :30 slot",
        "license_status": "capability-derived",
        "summary": "A one-shot task scheduled on the hour or half hour can run slightly early; other minute slots are not shifted. Timing-sensitive reminders should use an off-hour-and-half-hour cron expression.",
        "sources": [SOURCE_SCHEDULED],
        "attributes": {"topic": "scheduled-tasks", "boundary": "one-shot early-run timing"},
    },
    {
        "id": "doc_scheduled_task_recurring_expiry_boundary",
        "class": "PermissionBoundary",
        "label": "Recurring scheduled task expires after 30 days and performs one final firing before deleting itself",
        "license_status": "capability-derived",
        "summary": "Recurring sessions-bound loops have a creation-date expiry: they fire once more, then remove themselves to bound a forgotten loop. Earlier-version retained limits differ; a longer-lived loop must be canceled and recreated before expiry.",
        "sources": [SOURCE_SCHEDULED],
        "attributes": {"topic": "scheduled-tasks", "boundary": "recurring task expiry and self-deletion"},
    },
    {
        "id": "doc_model_surface_coverage_available_models",
        "class": "Capability",
        "label": "availableModels allowlist coverage differs by delivery mechanism across CLI, IDE, desktop, web, mobile, cloud and SDK surfaces",
        "license_status": "capability-derived",
        "summary": "Each surface enforces the allowlist it receives; the delivery mechanism that reaches terminal/IDE, local desktop, web/mobile/cloud, Agent SDK, non-interactive mode and Cowork differs. This documents surface propagation, not a guarantee that every policy reaches every surface.",
        "sources": [SOURCE_MODEL],
        "attributes": {"topic": "model-config", "scope": "availableModels policy surface coverage"},
    },
    {
        "id": "doc_model_restricted_selection_default_model_enforcement",
        "class": "PermissionBoundary",
        "label": "enforceAvailableModels extends the availableModels allowlist to the Default model option",
        "license_status": "capability-derived",
        "summary": "Managed settings pair a non-empty availableModels list with enforceAvailableModels: true to constrain the Default model option as well. This is a managed policy boundary; it does not authorize a model omitted from the allowlist.",
        "sources": [SOURCE_MODEL],
        "attributes": {"topic": "model-config", "boundary": "default-model allowlist enforcement"},
    },
    {
        "id": "doc_model_automatic_content_based_fallback",
        "class": "Capability",
        "label": "Automatic content-based fallback for classifier-flagged requests",
        "license_status": "capability-derived",
        "summary": "Documented automatic fallback applies to content flagged by safety classifiers for the listed Fable, Opus 5.5, Sonnet 5.5 and Opus 5 model families; availability-based overloaded/unavailable-model fallback is a separate fallbackModel chain topic.",
        "sources": [SOURCE_MODEL],
        "attributes": {"topic": "model-config", "scope": "automatic content-based fallback"},
    },
    {
        "id": "doc_model_effort_subagents_teammates_inheritance",
        "class": "Capability",
        "label": "Subagent and teammate effort level follows explicit setting, otherwise the main conversation model level",
        "license_status": "capability-derived",
        "summary": "When a subagent or teammate has no separate effort level configured, it runs at the level selected for the main conversation model; explicit subagent/teammate configuration takes precedence. This documents inheritance only, not model or tool access.",
        "sources": [SOURCE_MODEL],
        "attributes": {"topic": "model-config", "scope": "subagent and teammate effort inheritance"},
    },
    {
        "id": "doc_model_adaptive_reasoning_fixed_thinking_budget",
        "class": "Capability",
        "label": "Adaptive reasoning chooses thinking per step; fixed thinking budgets are a separate configuration mode",
        "license_status": "capability-derived",
        "summary": "Adaptive reasoning makes thinking optional on each step, reserving deeper thinking for steps that benefit from it. Prompt or CLAUDE.md guidance can adjust frequency, while fixed thinking budgets remain a separate budget boundary rather than the adaptive behavior itself.",
        "sources": [SOURCE_MODEL],
        "attributes": {"topic": "model-config", "scope": "reasoning mode configuration boundary"},
    },
]

relations = [
    # Class classification edges
    ("class:Capability", "instance_of", "doc_scheduled_task_loop_md_default_prompt"),
    ("class:PermissionBoundary", "instance_of", "doc_scheduled_task_one_shot_early_reminder_boundary"),
    ("class:PermissionBoundary", "instance_of", "doc_scheduled_task_recurring_expiry_boundary"),
    ("class:Capability", "instance_of", "doc_model_surface_coverage_available_models"),
    ("class:PermissionBoundary", "instance_of", "doc_model_restricted_selection_default_model_enforcement"),
    ("class:Capability", "instance_of", "doc_model_automatic_content_based_fallback"),
    ("class:Capability", "instance_of", "doc_model_effort_subagents_teammates_inheritance"),
    ("class:Capability", "instance_of", "doc_model_adaptive_reasoning_fixed_thinking_budget"),
    # Mounting business edges to existing anchors
    ("sched_loop", "integrates_with", "doc_scheduled_task_loop_md_default_prompt"),
    ("tool_cron_create", "constrained_by", "doc_scheduled_task_one_shot_early_reminder_boundary"),
    ("tool_cron_create", "constrained_by", "doc_scheduled_task_recurring_expiry_boundary"),
    ("set_managed_model_lock", "integrates_with", "doc_model_surface_coverage_available_models"),
    ("set_managed_model_lock", "constrained_by", "doc_model_restricted_selection_default_model_enforcement"),
    ("set_fallback_model", "integrates_with", "doc_model_automatic_content_based_fallback"),
    ("cap_subagents", "integrates_with", "doc_model_effort_subagents_teammates_inheritance"),
    ("model_service_claude", "integrates_with", "doc_model_adaptive_reasoning_fixed_thinking_budget"),
]

labels = {
    "doc_scheduled_task_loop_md_default_prompt": "loop.md customizes the bare /loop default maintenance prompt",
    "doc_scheduled_task_one_shot_early_reminder_boundary": "One-shot scheduled reminder may run up to 90 seconds before the :00 or :30 slot",
    "doc_scheduled_task_recurring_expiry_boundary": "Recurring scheduled task expires after 30 days and performs one final firing before deleting itself",
    "doc_model_surface_coverage_available_models": "availableModels allowlist coverage differs by delivery mechanism across CLI, IDE, desktop, web, mobile, cloud and SDK surfaces",
    "doc_model_restricted_selection_default_model_enforcement": "enforceAvailableModels extends the availableModels allowlist to the Default model option",
    "doc_model_automatic_content_based_fallback": "Automatic content-based fallback for classifier-flagged requests",
    "doc_model_effort_subagents_teammates_inheritance": "Subagent and teammate effort level follows explicit setting, otherwise the main conversation model level",
    "doc_model_adaptive_reasoning_fixed_thinking_budget": "Adaptive reasoning chooses thinking per step; fixed thinking budgets are a separate configuration mode",
}

notes = {
    "doc_scheduled_task_loop_md_default_prompt": "Capability anchor: loop.md default prompt attaches to session /loop scheduling",
    "doc_scheduled_task_one_shot_early_reminder_boundary": "Permission boundary: one-shot cron early-run timing scope",
    "doc_scheduled_task_recurring_expiry_boundary": "Permission boundary: recurring cron expiry and self-deletion scope",
    "doc_model_surface_coverage_available_models": "Managed model policy anchor: allowlist surface coverage",
    "doc_model_restricted_selection_default_model_enforcement": "Managed policy boundary: Default-model allowlist enforcement",
    "doc_model_automatic_content_based_fallback": "Fallback model anchor: separate content-based automatic fallback",
    "doc_model_effort_subagents_teammates_inheritance": "Subagent anchor: explicit versus inherited effort level",
    "doc_model_adaptive_reasoning_fixed_thinking_budget": "Model service anchor: adaptive reasoning versus fixed thinking budget boundary",
}


def main() -> None:
    disk = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    prev_inst = {item["id"]: item for item in disk.get("instances", [])}
    prev_rel = {
        (r["source_id"], r["relation"], r["target_id"]): r
        for r in disk.get("relations", []) if isinstance(r, dict)
    }

    added_instances = []
    for inst in instances:
        if inst["id"] in prev_inst:
            continue
        prev_inst[inst["id"]] = inst
        added_instances.append(inst)

    added_relations = []
    for source, relation, target in relations:
        key = (source, relation, target)
        if key in prev_rel:
            continue
        if source.startswith("class:"):
            source_label = source.removeprefix("class:")
            target_label = labels[target]
        else:
            source_label = prev_inst[source]["label"]
            target_label = labels[target]
        rel = {
            "source_id": source,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation,
            "target_id": target,
            "target_label": target_label,
            "channel_or_note": notes[target],
        }
        prev_rel[key] = rel
        added_relations.append(rel)

    disk["instances"] = list(prev_inst.values())
    disk["relations"] = list(prev_rel.values())
    ONTOLOGY.write_text(json.dumps(disk, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={len(added_instances)} added_relations={len(added_relations)} total_instances={len(disk['instances'])} total_relations={len(disk['relations'])}")


if __name__ == "__main__":
    main()
