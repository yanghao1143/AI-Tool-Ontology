#!/usr/bin/env python3
"""00-phase round 58: merge verified documentation-derived ontology increment."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_SESSIONS = "https://code.claude.com/docs/en/sessions.md"
DOC_ENV = "https://code.claude.com/docs/en/env-vars.md"
DOC_HOOKS = "https://code.claude.com/docs/en/hooks.md"
DOC_WORKFLOWS = "https://code.claude.com/docs/en/workflows.md"
DOC_SCHEDULED = "https://code.claude.com/docs/en/scheduled-tasks.md"
DOC_BEST_PRACTICES = "https://code.claude.com/docs/en/best-practices.md"
DOC_APPROVALS_POLICY = "https://code.claude.com/docs/en/approvals-policy.md"
DOC_APPROVALS_CLASSIFIERS = "https://code.claude.com/docs/en/approvals-classifiers.md"
DOC_DESKTOP_SCHEDULED = "https://code.claude.com/docs/en/desktop-scheduled-tasks.md"

instances = [
    {
        "id": "env_transcript_local_gc",
        "class": "Capability",
        "label": "CLAUDE_CODE_TRANSCRIPT_LOCAL_GC: cap long -p or Agent SDK session transcript growth",
        "license_status": "configuration-documentation",
        "permissions": "Public transcript GC configuration; repository, file and session permissions remain governed by the active permission policy.",
        "summary": "Official session and environment documentation: set to 1 to limit how large the transcript file of a long -p or Agent SDK session grows. After each compaction, once the file exceeds 5 MB, Claude Code removes history before that compaction; on v2.1.296 or later it preserves the file when removal would shrink it by less than 10%. The entry records only the public transcript-size boundary, not the internal JSONL layout.",
        "sources": [DOC_SESSIONS, DOC_ENV],
        "attributes": {"origin": "official-public-docs", "topic": "transcript-local-gc"},
    },
    {
        "id": "env_stop_hook_block_cap",
        "class": "HookEvent",
        "label": "CLAUDE_CODE_STOP_HOOK_BLOCK_CAP: consecutive Stop or SubagentStop hook block cap",
        "license_status": "configuration-documentation",
        "permissions": "Public hook-block iteration limit; hook handlers themselves remain subject to configured hook and permission policy.",
        "summary": "Official Hooks and environment documentation: maximum number of consecutive times a Stop or SubagentStop hook may block the turn from ending before Claude Code overrides it and ends the turn anyway. The default is 8; 0 disables the cap. The entry records the public iteration boundary only, not hook internals.",
        "sources": [DOC_HOOKS, DOC_ENV],
        "attributes": {"origin": "official-public-docs", "topic": "stop-hook-block-cap", "default_cap": 8},
    },
    {
        "id": "env_workflow_prefix_stagger_ms",
        "class": "Capability",
        "label": "CLAUDE_CODE_WORKFLOW_PREFIX_STAGGER_MS: same-prefix sibling workflow agent stagger bound",
        "license_status": "configuration-documentation",
        "permissions": "Public workflow fan-out timing configuration; workflow agent permissions and repository access still follow the session policy.",
        "summary": "Official Workflow and environment documentation: upper bound in milliseconds on how long a workflow agent waits for a same-prefix sibling's first response to begin before sending its own first request. When a fan-out starts several agents sharing a prompt-cache prefix, Claude Code holds all but the first agent for up to this bound so the others read the cached prefix. Default bound is 5000 ms; set 0 to disable the hold.",
        "sources": [DOC_WORKFLOWS, DOC_ENV],
        "attributes": {"origin": "official-public-docs", "topic": "workflow-prefix-stagger-ms", "default_ms": 5000},
    },
    {
        "id": "env_loop_keepalive",
        "class": "Capability",
        "label": "CLAUDE_CODE_LOOP_KEEPALIVE=1: one extra self-paced /loop iteration after an unscheduled turn",
        "license_status": "configuration-documentation",
        "permissions": "Public session-loop keepalive option; a recurring loop still runs under the session's scheduled-task and permission boundaries.",
        "summary": "Official scheduled-task and environment documentation: set to 1 to run one extra iteration of an interactive self-paced /loop when its second or later iteration ends with nothing scheduled. The entry preserves the session-scoped loop boundary and does not describe cloud RemoteTrigger scheduling.",
        "sources": [DOC_SCHEDULED, DOC_ENV],
        "attributes": {"origin": "official-public-docs", "topic": "loop-keepalive"},
    },
    {
        "id": "mem_spec_md",
        "class": "MemoryFile",
        "label": "SPEC.md specification file produced by interview workflow and referenced for review",
        "license_status": "configuration-documentation",
        "permissions": "Repository-local specification document; review, write and delete access follow the project permission model.",
        "summary": "Official best-practices workflow: Claude can interview the user until answers form a spec, then write it to SPEC.md. Once SPEC.md exists, a fresh session builds from the written definition of done; a reviewer can compare the rate-limiter diff against SPEC.md, verify requirements and edge-case tests, and report correctness gaps while skipping style. The entry records the documented repository specification file, not an internal memory format.",
        "sources": [DOC_BEST_PRACTICES],
        "attributes": {"origin": "official-public-docs", "topic": "spec-md", "workflow_role": "written definition of done used by fresh build and review"},
    },
    {
        "id": "doc_approvals_rule_files_added",
        "class": "PermissionBoundary",
        "label": "Approvals rule/files_added: added files counted among this rule's path matches",
        "license_status": "official-public-document",
        "permissions": "Public policy predicate for approval rules; actual approval seats, repository write access and Code Review results remain controlled by the Approvals policy.",
        "summary": "Official Approvals policy documentation: rule/files_added counts files added among the files matched by this rule's paths, analogous to the whole-PR pr/files_added predicate. This entry records the public rule-predicate name and matching scope only.",
        "sources": [DOC_APPROVALS_POLICY],
        "attributes": {"origin": "official-public-docs", "topic": "approvals-rule-files-predicate", "predicate": "rule/files_added"},
    },
    {
        "id": "doc_approvals_rule_files_changed",
        "class": "PermissionBoundary",
        "label": "Approvals rule/files_changed: changed files counted among this rule's path matches",
        "license_status": "official-public-document",
        "permissions": "Public policy predicate for approval rules; approval decisions still require the configured Approvals policy and eligible seat holders.",
        "summary": "Official Approvals policy documentation: rule/files_changed counts changed files among the files matched by this rule's paths, alongside rule/files_added and rule/files_removed. The entry records the public predicate and per-rule path-matching scope.",
        "sources": [DOC_APPROVALS_POLICY],
        "attributes": {"origin": "official-public-docs", "topic": "approvals-rule-files-predicate", "predicate": "rule/files_changed"},
    },
    {
        "id": "doc_approvals_rule_files_removed",
        "class": "PermissionBoundary",
        "label": "Approvals rule/files_removed: removed files counted among this rule's path matches",
        "license_status": "official-public-document",
        "permissions": "Public policy predicate for approval rules; deletion-related approval seats and repository permissions remain defined by the policy file.",
        "summary": "Official Approvals policy documentation: rule/files_removed counts removed files among the files matched by this rule's paths, with rule/files_changed and rule/files_added covering the other file-change categories. This entry records the public predicate name and local per-rule match scope.",
        "sources": [DOC_APPROVALS_POLICY],
        "attributes": {"origin": "official-public-docs", "topic": "approvals-rule-files-predicate", "predicate": "rule/files_removed"},
    },
    {
        "id": "doc_approvals_finding_severity_classifier_input",
        "class": "CIIntegration",
        "label": "Approvals finding/severity classifier input: review finding severity read by an approval rule if",
        "license_status": "official-public-document",
        "permissions": "Public classifier input used by policy conditions; classifier execution and approval billing follow the documented Approvals model.",
        "summary": "Official Approvals policy documentation: a rule condition's if clause can read finding/severity, as in finding/severity >= high; where it reads this alone, the first matching if decides. This entry records the public classifier input boundary and does not infer internal severity scoring.",
        "sources": [DOC_APPROVALS_POLICY],
        "attributes": {"origin": "official-public-docs", "topic": "approvals-classifier-input", "predicate": "finding/severity"},
    },
    {
        "id": "doc_approvals_change_risk_custom_classifier",
        "class": "CIIntegration",
        "label": "Approvals repo/change_risk: custom change-risk classifier name used in a rule condition",
        "license_status": "official-public-document",
        "permissions": "Public custom classifier reference; the classifier prompt, model and outputs are configured in the documented .claude/classifiers location.",
        "summary": "Official Approvals classifiers documentation: for a custom classifier in the change_risk folder, the rule condition name is repo/change_risk, as in repo/change_risk = low. The classifier runs on the pull request and its answer feeds the approval rule condition. The entry records this public classifier naming boundary only.",
        "sources": [DOC_APPROVALS_CLASSIFIERS],
        "attributes": {"origin": "official-public-docs", "topic": "approvals-custom-classifier", "predicate": "repo/change_risk"},
    },
    {
        "id": "doc_approvals_diff_same_intent_answer",
        "class": "CIIntegration",
        "label": "claude/diff same_intent answer: unchanged-intent change category for approval reuse",
        "license_status": "official-public-document",
        "permissions": "Built-in diff classifier answer used by reuse rules; approval reuse still depends on seat eligibility and unchanged-text conditions in the policy.",
        "summary": "Official Approvals classifiers documentation: claude/diff tells a rule how much a pull request changed since an approval or earlier answer, answering trivial, same_intent, or different. same_intent marks an unchanged-intent change and can be read under reuse in an approvals rule. The entry records the public answer category, not internal diff matching.",
        "sources": [DOC_APPROVALS_CLASSIFIERS],
        "attributes": {"origin": "official-public-docs", "topic": "approvals-diff-classifier", "answer": "same_intent"},
    },
    {
        "id": "tool_update_scheduled_task",
        "class": "Tool",
        "label": "update_scheduled_task MCP tool: scheduled task updates its own schedule or prompt",
        "license_status": "official-public-document",
        "permissions": "MCP-style scheduled-task control tool; a task can change its own schedule or prompt only when the Run now call is approved each time, per the documented Desktop scheduled-task boundary.",
        "summary": "Official Desktop scheduled-task documentation: for a task to change its own schedule or prompt with the update_scheduled_task MCP tool, the user clicks Run now and approves the call each time. This entry records the public task-update tool name and approval boundary; it does not expose internal scheduler implementation.",
        "sources": [DOC_DESKTOP_SCHEDULED],
        "attributes": {"origin": "official-public-docs", "topic": "scheduled-task-update-tool", "tool_name": "update_scheduled_task"},
    },
]

relations = [
    ("session_transcript_storage", "exposes", "env_transcript_local_gc", "Transcript storage configuration exposes the public local-GC environment variable for long -p and SDK sessions."),
    ("hook_stop", "exposes", "env_stop_hook_block_cap", "Stop and SubagentStop hook lifecycle exposes the public consecutive-block cap environment variable."),
    ("doc_workflow_fanout_cache", "exposes", "env_workflow_prefix_stagger_ms", "Workflow prompt-prefix fan-out exposes the documented sibling-agent stagger delay bound."),
    ("doc_scheduled_task_loop_fixed_interval_maintenance_jitter_reminder_boundary", "exposes", "env_loop_keepalive", "Session-scoped self-paced loop documentation exposes the optional one-extra-iteration keepalive setting."),
    ("mem_review_md", "integrates_with", "mem_spec_md", "REVIEW.md-style review guidance links the workflow-produced SPEC.md specification as the comparison document."),
    ("doc_claude_approvals_policy_file", "exposes", "doc_approvals_rule_files_added", "Approvals policy file exposes the local rule/files_added predicate for its path-matched file set."),
    ("doc_claude_approvals_policy_file", "exposes", "doc_approvals_rule_files_changed", "Approvals policy file exposes the local rule/files_changed predicate for its path-matched file set."),
    ("doc_claude_approvals_policy_file", "exposes", "doc_approvals_rule_files_removed", "Approvals policy file exposes the local rule/files_removed predicate for its path-matched file set."),
    ("approvals_custom_classifier", "exposes", "doc_approvals_finding_severity_classifier_input", "Approvals classifier model exposes finding/severity as a public classifier input readable by an approval rule condition."),
    ("approvals_custom_classifier", "exposes", "doc_approvals_change_risk_custom_classifier", "Custom Approvals classifier registration exposes the repo/change_risk rule-condition name for a change-risk classifier."),
    ("approvals_custom_classifier", "exposes", "doc_approvals_diff_same_intent_answer", "Built-in claude/diff classifier exposes the same_intent answer used by approval-reuse conditions."),
    ("sched_desktop", "exposes", "tool_update_scheduled_task", "Desktop scheduled-task capability exposes the update_scheduled_task MCP tool for approved self-updating schedule or prompt changes."),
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
