#!/usr/bin/env python3
"""35-minute phase round 6: add verified official dynamic-workflow runtime concepts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en/workflows.md"

NEW = [
    {
        "id": "doc_workflow_runtime_isolated_script_environment",
        "class": "Capability",
        "label": "Workflow runtime isolated script environment and retained script file",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: the workflow runtime runs its script in an isolated environment separate from the conversation; intermediate results remain in script variables instead of entering Claude's context. Unless started from an existing script path, Claude Code writes the run script under the current session's directory in ~/.claude/projects, and the script can only be started from a file the session is already allowed to read.",
        "sources": [DOC],
        "attributes": {"isolation_scope": "script runtime versus conversation context", "script_location": "session directory under ~/.claude/projects", "read_permission": "session Read allow rule or /add-dir required for external scripts"},
    },
    {
        "id": "doc_workflow_saved_meta_block_and_body",
        "class": "Skill",
        "label": "Saved workflow `meta` block, JavaScript body and helper functions",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: a saved .js workflow begins with an `export const meta` object literal containing name and description; the plain-JavaScript body orchestrates agents with `agent()`, `pipeline()`, and `parallel()`, and may also call `phase()` for titled progress groups, `log()` for messages, and read the global `args`. Non-literal values in `meta` remove `/<name>` autocomplete; body syntax errors are reported when the workflow runs.",
        "sources": [DOC],
        "attributes": {"meta_fields": ["name", "description"], "body_functions": ["agent", "pipeline", "parallel", "phase", "log"], "global_input": "args"},
    },
    {
        "id": "doc_workflow_deterministic_timestamps_randomness_boundary",
        "class": "SecurityBoundary",
        "label": "Workflow deterministic replay: Date.now, Math.random and no-arg Date throw",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: `Date.now()`, `Math.random()`, and a no-argument `new Date()` throw inside the workflow script so a relaunched run repeats the same `agent()` calls. Pass any required timestamp or random value through `args` instead of reading nondeterministic runtime APIs in the script.",
        "sources": [DOC],
        "attributes": {"throwing_apis": ["Date.now()", "Math.random()", "new Date()"], "replay_boundary": "same agent calls on relaunch"},
    },
    {
        "id": "doc_workflow_script_resource_caps",
        "class": "Capability",
        "label": "Workflow script caps: agent count, concurrent agents and list-item length",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: the script body may not use module loading through `import()`; it has no direct filesystem or shell access, and the agents perform reads, writes and commands. By default up to 16 agents run concurrently (fewer on constrained CPUs; configurable through the existing maximum-concurrent-agent setting), one `parallel()` or `pipeline()` call accepts at most 4,096 items, and a single run contains at most 1,000 agents to bound runaway work.",
        "sources": [DOC],
        "attributes": {"default_concurrent_agents": 16, "max_list_items_per_call": 4096, "max_agents_per_run": 1000, "module_loading": "import() rejected before run start"},
    },
    {
        "id": "doc_workflow_structured_schema_contradiction_and_retries",
        "class": "AgentSDK",
        "label": "Workflow agent schema: self-contradiction checked before start; validation retries before failure",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: when an `agent()` call supplies a schema, Claude Code checks the schema before starting the subagent; a provable contradiction, such as a `required` key ruled out by `additionalProperties: false`, fails without starting the agent. If returned output still fails validation after five attempts, the call fails with the last validation failure; the retry count can be changed through `MAX_STRUCTURED_OUTPUT_RETRIES`.",
        "sources": [DOC],
        "attributes": {"pre_start_check": "provable schema contradiction", "validation_attempts": 5, "retry_env": "MAX_STRUCTURED_OUTPUT_RETRIES"},
    },
    {
        "id": "doc_workflow_usage_limit_pause_scope",
        "class": "Session",
        "label": "Workflow usage-limit pause scope versus failing agent",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: an agent that reaches a claude.ai usage limit pauses rather than failing when the session is an eligible signed-in interactive terminal or local Code-tab session, `autoContinueAtUsageLimit` is enabled, the limit resets within the allowed window, and the run has not already waited twice. Non-interactive `-p`/Agent SDK sessions, background sessions, Remote Control or teammate sessions, SSH/WSL/Dispatch/scheduled-task sessions, corporate launcher sessions, and sessions with nonessential traffic disabled do not pause under these rules; on a third limit hit the agent fails.",
        "sources": [DOC],
        "attributes": {"eligible_session_types": ["interactive terminal", "local Code-tab session"], "non_pausing_excluded": ["headless -p", "Agent SDK", "background", "Remote Control", "teammate", "SSH", "WSL", "Dispatch", "scheduled task", "corporate launcher"], "max_wait_count": 2},
    },
    {
        "id": "doc_workflow_stall_restart_attempts_and_null_result",
        "class": "Capability",
        "label": "Workflow stalled-agent restart: six attempts, transcript gap and null pipeline result",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: an agent whose output stops arriving restarts from the same prompt; the new attempt omits the stalled transcript, files already changed remain changed, and spent tokens remain in the run total. The agent restarts at most five manual or automatic restarts; a sixth stalled or lost-reply attempt fails the `agent()` call. Inside `parallel()` or `pipeline()`, the run continues with `null` for that result; a directly awaited agent() failure ends the run. Per-agent `stallMs` or `CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS` widens the stall window; waiting on an own tool call or usage-limit reset does not count toward it.",
        "sources": [DOC],
        "attributes": {"restart_count": "five restarts before sixth-attempt failure", "stalled_transcript": "omitted from new attempt", "null_in_fanout": True, "per_agent_option": "stallMs", "global_env": "CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS"},
    },
    {
        "id": "doc_workflow_large_run_advisory_warning",
        "class": "Capability",
        "label": "Workflow large-run advisory warning: agent count and projected token threshold",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: a run that schedules more than 25 agents, or whose projected token total passes 1.5 million, shows a `Large workflow` warning in the task panel and `/workflows` view. The warning is advisory only: it does not pause or limit the run. A user-selected size guideline replaces the 25-agent threshold; sessions with ultracode enabled do not show the warning because large runs are already opted into.",
        "sources": [DOC],
        "attributes": {"default_agent_threshold": 25, "projected_token_threshold": 1500000, "warning_effect": "advisory only, no pause or enforcement"},
    },
    {
        "id": "doc_workflow_agent_model_selection_and_allowlist_substitution",
        "class": "ModelService",
        "label": "Workflow agent model selection order and allowlist substitution",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: a workflow agent chooses its model in the same order as subagents; a model named by the script stage counts as the per-invocation model, and otherwise the agent runs on the session model. When an `availableModels` allowlist blocks the requested script-stage model, the agent runs on a substituted model following the same substitution rules as subagents.",
        "sources": [DOC],
        "attributes": {"selection_order": "subagent model order", "stage_override": "script-named model", "allowlist_substitution": "existing subagent substitution rules"},
    },
    {
        "id": "doc_workflow_save_symlink_guard",
        "class": "SecurityBoundary",
        "label": "Workflow save symlink guard for project and personal locations",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: before writing a saved workflow, Claude Code checks symlinks and shows an error rather than writing through one. In the project location it refuses if `.claude`, `.claude/workflows`, or the target file is a symlink; in the personal home location it refuses only when the target file itself is a symlink, leaving a dotfiles-managed `~/.claude` directory usable.",
        "sources": [DOC],
        "attributes": {"project_symlink_targets": [".claude", ".claude/workflows", "target file"], "personal_symlink_target": "target file only"},
    },
    {
        "id": "doc_workflow_name_scope_project_personal_precedence",
        "class": "Skill",
        "label": "Project and personal workflow loading: nearest project directory, project wins on name clash",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: in a monorepo with several `.claude/` directories, saving to the project location writes to the closest existing `.claude/workflows/` between the working directory and repository root, or the root if none exists. Project workflows load from every such directory along the path; when two project entries define the same name, the one nearest the working directory runs. If a project workflow and a personal workflow share a name, the project workflow runs.",
        "sources": [DOC],
        "attributes": {"project_resolution": "closest existing .claude/workflows", "same_name_project_rule": "nearest working-directory entry wins", "project_personal_clash": "project workflow wins"},
    },
    {
        "id": "doc_plugin_workflow_namespaced_command",
        "class": "Plugin",
        "label": "Plugin workflow namespaced command: `<plugin-name>:<workflow-name>`",
        "license_status": "official-public-docs-derived",
        "summary": "Official workflows documentation: plugin workflows are placed in the plugin-root `workflows/` directory or referenced by the plugin manifest `workflows` field. Plugin workflows are namespaced by plugin name: a plugin named `acme-tools` whose script `meta.name` is `release-audit` runs as `/acme-tools:release-audit`.",
        "sources": [DOC],
        "attributes": {"directory": "plugin-root workflows/", "manifest_field": "workflows", "command_pattern": "<plugin-name>:<workflow-name>"},
    },
]

LINKS = [
    ("doc_workflow_runtime_isolated_script_environment", "depends_on", "tool_workflow", "Runtime isolation hangs on the existing Workflow tool anchor."),
    ("doc_workflow_saved_meta_block_and_body", "integrates_with", "skill_workflow", "Saved script structure hangs on the existing reusable workflow skill anchor."),
    ("doc_workflow_deterministic_timestamps_randomness_boundary", "constrained_by", "session_resume", "Replay determinism hangs on the existing session resume anchor."),
    ("doc_workflow_script_resource_caps", "integrates_with", "doc_subagent_concurrent_limit", "Script caps hang on the existing concurrent subagent limit anchor."),
    ("doc_workflow_structured_schema_contradiction_and_retries", "integrates_with", "doc_sdk_structured_output_schema_retry_error", "Workflow schema checks hang on the existing structured-output retry anchor."),
    ("doc_workflow_usage_limit_pause_scope", "depends_on", "tool_workflow", "Pause eligibility hangs on the existing Workflow tool anchor."),
    ("doc_workflow_stall_restart_attempts_and_null_result", "depends_on", "tool_workflow", "Stall restart semantics hang on the existing Workflow tool anchor."),
    ("doc_workflow_large_run_advisory_warning", "exposes", "doc_workflow_size_guideline", "Advisory warning hangs on the existing workflow size guideline anchor."),
    ("doc_workflow_agent_model_selection_and_allowlist_substitution", "integrates_with", "doc_workflow_fanout_cache", "Workflow model selection hangs on the existing workflow fan-out anchor."),
    ("doc_workflow_save_symlink_guard", "constrained_by", "doc_workflow_saved_reuse", "Save symlink guard hangs on the existing saved-workflow anchor."),
    ("doc_workflow_name_scope_project_personal_precedence", "integrates_with", "doc_workflow_saved_reuse", "Name-scope resolution hangs on the existing saved-workflow anchor."),
    ("doc_plugin_workflow_namespaced_command", "bundles", "doc_workflow_plugin_distribution", "Namespaced plugin command hangs on the existing plugin distribution anchor."),
]

RELATION_LABELS = {
    "instance_of": "instance of",
    "depends_on": "依赖",
    "integrates_with": "集成关联",
    "constrained_by": "受边界约束",
    "exposes": "提供能力",
    "bundles": "捆绑",
}


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    ids = {item["id"] for item in instances}
    labels = {item["label"].lower() for item in instances}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
    targets = set(ids)

    added_instances = 0
    added_relations = 0

    for item in NEW:
        if item["id"] in ids or item["label"].lower() in labels:
            continue
        missing = [key for key in ("id", "class", "label", "license_status", "summary", "sources", "attributes") if key not in item]
        if missing:
            raise SystemExit(f"{item['id']} missing fields: {missing}")
        if not item["sources"]:
            raise SystemExit(f"{item['id']} has no traceable source")
        instances.append(item)
        ids.add(item["id"])
        labels.add(item["label"].lower())
        added_instances += 1

    for source_id, relation, target_id, note in LINKS:
        if source_id not in ids:
            raise SystemExit(f"missing source anchor {source_id}")
        if target_id not in targets:
            raise SystemExit(f"missing target anchor {target_id}")
        triple = (source_id, relation, target_id)
        if triple in triples:
            continue
        source_label = next(i["label"] for i in instances if i["id"] == source_id)
        target_label = next(i["label"] for i in instances if i["id"] == target_id)
        relations.append({
            "source_id": source_id,
            "source_label": source_label,
            "relation": relation,
            "relation_label": RELATION_LABELS[relation],
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": note,
        })
        triples.add(triple)
        added_relations += 1

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(instances)} total_relations={len(relations)}")


if __name__ == "__main__":
    main()
