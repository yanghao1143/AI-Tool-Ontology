#!/usr/bin/env python3
"""05-minute phase round34: add missing official attribution, telemetry gate and SDK checkpoint facts.

Re-reads the latest JSON on disk, deduplicates IDs, labels and triples, then merges only
non-conflicting public-document instances and their attachment relations.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ANALYTICS = "https://code.claude.com/docs/en/analytics.md"
MONITORING = "https://code.claude.com/docs/en/monitoring-usage.md"
FILE_CHECKPOINT = "https://code.claude.com/docs/en/agent-sdk/file-checkpointing.md"

NEW_INSTANCES = [
    {
        "id": "doc_analytics_pr_attribution_matching_process",
        "class": "Capability",
        "label": "PR attribution process: diff added lines, session matching, multi-strategy output match and normalized comparison",
        "license_status": "official-public-docs-derived",
        "summary": "When a pull request is merged, contribution attribution extracts added lines from the PR diff, identifies Claude Code sessions that edited matching files within the time window, matches PR lines against Claude output using multiple strategies, and calculates AI-assisted and total-line metrics. Before comparison, whitespace is trimmed, repeated spaces collapsed, quotes standardized and text lowercased.",
        "sources": [ANALYTICS],
        "attributes": {"topic": "contribution-analytics", "workflow": "pr-attribution"},
    },
    {
        "id": "doc_analytics_attribution_session_time_window",
        "class": "Capability",
        "label": "Attribution time window: sessions from 21 days before through 2 days after PR merge date are matched",
        "license_status": "official-public-docs-derived",
        "summary": "Only Claude Code sessions in the documented attribution window are considered for matching: 21 days before to 2 days after the pull-request merge date. Sessions outside that window are not attributed; the source algorithm does not consider the PR source or destination branch.",
        "sources": [ANALYTICS],
        "attributes": {"window_before_merge_days": 21, "window_after_merge_days": 2},
    },
    {
        "id": "doc_analytics_attribution_excluded_generated_files",
        "class": "SecurityBoundary",
        "label": "Attribution excluded generated files: lockfiles, generated code, build directories, fixtures and very long lines are excluded",
        "license_status": "official-public-docs-derived",
        "summary": "Contribution attribution excludes auto-generated or non-source files: package-lock/yarn/Cargo-style lockfiles, Protobuf outputs, build artifacts and minified files, dist/build/node_modules/target directories, snapshots, cassettes and mock data, and lines over 1,000 characters likely to be minified or generated. This boundary keeps generated noise out of assisted-line attribution; it does not assert file authorship.",
        "sources": [ANALYTICS],
        "attributes": {"excluded_categories": ["lockfiles", "generated-code", "build-directories", "test-fixtures", "very-long-lines"]},
    },
    {
        "id": "otel_log_assistant_response_var",
        "class": "PermissionBoundary",
        "label": "`OTEL_LOG_ASSISTANT_RESPONSES=1`: assistant-response telemetry text gate; unset falls back to OTEL_LOG_USER_PROMPTS",
        "license_status": "official-public-docs-derived",
        "summary": "OTEL_LOG_ASSISTANT_RESPONSES enables assistant response text on claude_code.assistant_response events; the response remains redacted by default. When the variable is unset, OTEL_LOG_USER_PROMPTS controls response logging instead, so setting OTEL_LOG_ASSISTANT_RESPONSES=0 keeps responses redacted while prompt logging stays enabled. Content reaches only the configured OpenTelemetry endpoint, not Anthropic.",
        "sources": [MONITORING],
        "attributes": {
            "opt_in_value": "1",
            "fallback_variable": "OTEL_LOG_USER_PROMPTS",
            "content_recorded": "assistant response text",
        },
    },
    {
        "id": "doc_sdk_file_checkpoint_rewind_method",
        "class": "AgentSDK",
        "label": "Agent SDK file-checkpoint restore: capture checkpoint UUID from response stream; TypeScript rewindFiles(), Python rewind_files()",
        "license_status": "official-doc-derived",
        "summary": "With file checkpointing enabled, the SDK captures the checkpoint UUID and session ID from the response stream. To restore tracked files after the stream completes, resume the session with an empty prompt and call TypeScript rewindFiles() or Python rewind_files() with the checkpoint UUID. RewindFilesResult counts skipped non-regular or unsafe paths in skippedLinks; this restores files on disk and does not rewind conversation history.",
        "sources": [FILE_CHECKPOINT],
        "attributes": {
            "typescript_method": "rewindFiles()",
            "python_method": "rewind_files()",
            "restore_point": "checkpoint UUID captured from the response stream",
        },
    },
]

NEW_RELATIONS = [
    {
        "source_id": "doc_analytics_contribution_metrics_github_integration",
        "source_label": "Contribution metrics require Owner setup, GitHub App install and GitHub organization authorization",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_analytics_pr_attribution_matching_process",
        "target_label": NEW_INSTANCES[0]["label"],
        "channel_or_note": "Official PR attribution matching process mounted under the GitHub contribution-metrics anchor.",
    },
    {
        "source_id": "doc_analytics_contribution_metrics_github_integration",
        "source_label": "Contribution metrics require Owner setup, GitHub App install and GitHub organization authorization",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_analytics_attribution_session_time_window",
        "target_label": NEW_INSTANCES[1]["label"],
        "channel_or_note": "Attribution session match window mounted under the existing contribution-metrics setup anchor.",
    },
    {
        "source_id": "doc_analytics_team_enterprise_dashboard",
        "source_label": "Team/Enterprise Claude Code dashboard: usage, contribution metrics, leaderboard and CSV export",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_analytics_attribution_excluded_generated_files",
        "target_label": NEW_INSTANCES[2]["label"],
        "channel_or_note": "Generated-file exclusions bound what contribution attribution counts; mounted to the existing Team/Enterprise dashboard anchor.",
    },
    {
        "source_id": "otel_log_user_prompts_var",
        "source_label": "`OTEL_LOG_USER_PROMPTS=1`: opt-in prompt-text telemetry content gate",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "otel_log_assistant_response_var",
        "target_label": NEW_INSTANCES[3]["label"],
        "channel_or_note": "Assistant-response gate shares the existing prompt-content opt-in boundary and fallback to the prompt-logging variable.",
    },
    {
        "source_id": "agent_sdk_python",
        "source_label": "Claude Agent SDK (Python wrapper)",
        "relation": "exposes",
        "relation_label": "暴露",
        "target_id": "doc_sdk_file_checkpoint_rewind_method",
        "target_label": NEW_INSTANCES[4]["label"],
        "channel_or_note": "Python Agent SDK exposes rewind_files() alongside the captured checkpoint UUID restore pattern.",
    },
    {
        "source_id": "agent_sdk_typescript",
        "source_label": "Claude Agent SDK (TypeScript)",
        "relation": "exposes",
        "relation_label": "暴露",
        "target_id": "doc_sdk_file_checkpoint_rewind_method",
        "target_label": NEW_INSTANCES[4]["label"],
        "channel_or_note": "TypeScript Agent SDK exposes rewindFiles() alongside the captured checkpoint UUID restore pattern.",
    },
    {
        "source_id": "doc_sdk_file_checkpoint_rewind_method",
        "source_label": NEW_INSTANCES[4]["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "session_checkpoint",
        "target_label": "检查点回溯 Checkpointing",
        "channel_or_note": "SDK file restore method mounted to the existing session checkpoint group; disk file restore does not rewind conversation history.",
    },
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    existing_ids = {item["id"] for item in instances}
    existing_labels = {item["label"] for item in instances}
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
    instance_ids = existing_ids

    added_instances = []
    for item in NEW_INSTANCES:
        if item["id"] in existing_ids or item["label"] in existing_labels:
            continue
        if any(a["id"] == item["id"] or a["label"] == item["label"] for a in added_instances):
            continue
        instances.append(item)
        instance_ids.add(item["id"])
        added_instances.append(item)

    added_relations = []
    for rel in NEW_RELATIONS:
        triple = (rel["source_id"], rel["relation"], rel["target_id"])
        if triple in existing_triples:
            continue
        if rel["source_id"] not in instance_ids or rel["target_id"] not in instance_ids:
            raise RuntimeError(f"Missing relation endpoint for {triple}")
        relations.append(rel)
        existing_triples.add(triple)
        added_relations.append(rel)

    existing_rel_targets = {r["target_id"] for r in relations}
    for item in added_instances:
        if item["id"] not in existing_rel_targets:
            relations.append({
                "source_id": f"class:{item['class']}",
                "source_label": item["class"],
                "relation": "instance_of",
                "relation_label": "归类为",
                "target_id": item["id"],
                "target_label": item["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={len(added_instances)} added_business_relations={len(added_relations)} total_instances={len(instances)} total_relations={len(relations)}")
    for item in added_instances:
        print("INSTANCE", item["id"], item["class"])
    for rel in added_relations:
        print("RELATION", rel["source_id"], rel["relation"], rel["target_id"])


if __name__ == "__main__":
    main()
