#!/usr/bin/env python3
"""Phase 30 round 44: add verified official-doc ABox entries after disk dedup."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

DOC_BASE = "https://code.claude.com/docs/en"
SOURCES = {
    "runner_ref": [f"{DOC_BASE}/self-hosted-environments-reference"],
    "security": [f"{DOC_BASE}/security-guidance"],
    "model_config": [f"{DOC_BASE}/model-config"],
    "voice": [f"{DOC_BASE}/voice-dictation"],
}

instances = [
    {
        "id": "doc_self_hosted_confine_repo_settings_guard_modes",
        "class": "SecurityBoundary",
        "label": "Self-hosted runner --confine-repo-settings guard: warn, enforce, off modes",
        "license_status": "official-public-docs-derived",
        "summary": "Guard detects repository committed settings that try to grant workspace read/write outside the session, set environment variables, or override operator sandbox/hook posture such as sandbox.enabled: false or disableAllHooks. warn logs and starts the session; enforce refuses the session; off disables the scan.",
        "sources": SOURCES["runner_ref"],
        "attributes": {"flag": "--confine-repo-settings", "env": "SELF_HOSTED_RUNNER_CONFINE_REPO_SETTINGS", "default": "warn"},
    },
    {
        "id": "doc_orchestrator_spawn_hook_concurrency_timeout",
        "class": "HookEvent",
        "label": "On-demand runner orchestrator spawn-runner hook concurrency and process timeout",
        "license_status": "official-public-docs-derived",
        "summary": "Orchestrator spawn-runner hooks run with a configurable maximum parallel count; the hook process tree terminates after the configured timeout. Default concurrency is 4 and default timeout is 60 seconds; timeout plus the five-second kill grace must remain below expected-spawn seconds.",
        "sources": SOURCES["runner_ref"],
        "attributes": {"flags": ["--hook-concurrency", "--hook-timeout"]},
    },
    {
        "id": "doc_orchestrator_spawn_metadata_label_policy",
        "class": "Capability",
        "label": "Orchestrator --hook-label passes session metadata to spawn-runner hook as allowed labels",
        "license_status": "official-public-docs-derived",
        "summary": "A --hook-label entry forwards a session's metadata label to the hook as CLAUDE_RUNNER_META_<LABEL>; listed values are allowlisted, such as size=small,large or cpus=1..64. A spawn request carrying another value blocks the session from spawning; fixed-fleet runners ignore labels.",
        "sources": SOURCES["runner_ref"],
        "attributes": {"requires": "--min-idle 0; Claude Code v2.1.328 or later"},
    },
    {
        "id": "doc_orchestrator_expected_spawn_lease_and_prewarm",
        "class": "Capability",
        "label": "Orchestrator expected-spawn-seconds lease and --min-idle pre-warm runner slots",
        "license_status": "official-public-docs-derived",
        "summary": "Expected spawn seconds is the p99 time from spawn request to runner registration, including platform capacity wait; the server-side lease range is 10 to 3600 seconds, and all replicas share the value. --min-idle keeps a configured number of idle slots free by proactively spawning standby runners; 0 disables pre-warming and pairs with idle runner exit.",
        "sources": SOURCES["runner_ref"],
        "attributes": {"flags": ["--expected-spawn-seconds", "--min-idle"]},
    },
    {
        "id": "doc_self_hosted_scm_connector_reserved_ws_boundary",
        "class": "Channel",
        "label": "Self-hosted SCM connector: standing orchestrator-to-control-plane WebSocket for internal GHE routing",
        "license_status": "official-public-docs-derived",
        "summary": "The reserved SCM connector is a standing WebSocket from the orchestrator to Anthropic's control plane so hosted pre-session flows such as repository picker and ref resolver can reach an internal-network GitHub Enterprise Server. The SCM connector itself is not available; if its host flag is set, the orchestrator keeps retrying it while runners still start queued sessions.",
        "sources": SOURCES["runner_ref"],
        "attributes": {"flags": ["--scm-connector-host", "--scm-connector-id", "--scm-connector-provider", "--scm-connector-ca-file"]},
    },
    {
        "id": "doc_security_review_plugin_three_review_points",
        "class": "PluginSkill",
        "label": "Security guidance plugin reviews Claude's work at file-edit, end-of-turn, and commit/push points",
        "license_status": "official-public-docs-derived",
        "summary": "The security plugin reviews agent work at three depths: per-file edit pattern match, background end-of-turn model review of everything changed that turn, and deeper agentic review of each Claude-made commit or push. Each layer can be extended by rules; built-in checks cannot be removed individually, but layers can be disabled independently.",
        "sources": SOURCES["security"],
    },
    {
        "id": "doc_security_review_per_edit_pattern_no_model_call",
        "class": "Capability",
        "label": "Per-edit security pattern check is deterministic string match with no model call and no usage cost",
        "license_status": "official-public-docs-derived",
        "summary": "When Claude writes a file, the plugin scans new content for known risky patterns such as dynamic execution, unsafe deserialization, DOM injection, or workflow-file edits. This is a deterministic string match with no model call; warnings append to the next-step context and fire once per pattern, file, and session.",
        "sources": SOURCES["security"],
    },
    {
        "id": "doc_security_review_end_turn_background_diff_review",
        "class": "Capability",
        "label": "End-of-turn security review sends working-tree diff to separate background model reviewer",
        "license_status": "official-public-docs-derived",
        "summary": "After a turn, the plugin computes the git diff of working-tree changes from edit tools, Bash commands, and subagents, then sends it to a separate focused security reviewer in the background. The reply is not delayed; if issues are found, Claude is re-prompted with findings as a follow-up. Coverage caps at 30 changed files per turn and three consecutive findings rounds.",
        "sources": SOURCES["security"],
    },
    {
        "id": "doc_security_review_commit_push_agentic_context_review",
        "class": "Capability",
        "label": "Commit/push agentic review reads surrounding callers, sanitizers and related files",
        "license_status": "official-public-docs-derived",
        "summary": "When Claude runs git commit or git push through the Bash tool, a deeper background agentic review reads surrounding code including callers, sanitizers and related files before deciding whether a finding is real. It fires only on Claude-made Bash commits/pushes; shell commits and the in-session ! shell escape are not reviewed, and review is capped at 20 per rolling hour.",
        "sources": SOURCES["security"],
    },
    {
        "id": "doc_security_review_independence_nonblocking_defense_boundary",
        "class": "SecurityBoundary",
        "label": "Security reviewer uses fresh independent context; no layer blocks writes or commits",
        "license_status": "official-public-docs-derived",
        "summary": "The writing Claude instance does not grade itself: the per-edit check is a deterministic match, while end-of-turn and commit reviews use a separate Claude call with fresh context and a security-focused prompt. No layer blocks writes or commits; findings reach the writing Claude as instructions, the review model can miss issues, and the plugin is one defense-in-depth layer rather than a complete security solution.",
        "sources": SOURCES["security"],
    },
    {
        "id": "doc_security_review_rule_file_scope_locations_size_cap",
        "class": "MemoryFile",
        "label": "Security guidance and pattern files load from user/project/local scopes; concatenated guidance capped at 8 KB",
        "license_status": "official-public-docs-derived",
        "summary": "claude-security-guidance.md and security-patterns.yaml are checked independently in user (~/.claude), project (.claude), and project-local (.claude/*.local.md) locations. Existing locations load and concatenate, with an 8 KB guidance-file cap; administrators may distribute organization rules through the user-scope file via device management.",
        "sources": SOURCES["security"],
    },
    {
        "id": "doc_mantle_custom_model_id_picker_specific_entry_boundary",
        "class": "ModelService",
        "label": "availableModels anthropic. entries become Mantle custom picker options; specific ID disables family wildcard",
        "license_status": "official-public-docs-derived",
        "summary": "availableModels entries beginning with anthropic. are added to the /model picker as custom options, an exception to third-party deployment alias matching. With Bedrock Mantle enabled, matching Mantle-format entries route to that endpoint. The setting still restricts the picker; a Mantle ID embeds a family name and counts as a specific entry, disabling that family wildcard unless other version prefixes or full IDs are listed.",
        "sources": SOURCES["model_config"],
    },
    {
        "id": "doc_voice_tap_mode_submit_threshold_and_recording_resume",
        "class": "Capability",
        "label": "Tap-mode voice dictation submits at three-plus words; stopped recording resumes unsent until edited",
        "license_status": "official-public-docs-derived",
        "summary": "Tap mode starts on one keypress and stops on the next; after the second tap, transcripts of three words or more submit automatically, while fewer words insert without sending. A recording that stops by itself keeps words unsent in the prompt; Enter sends them, or appending text at the cursor and a second tap resends all text when at least three words were added.",
        "sources": SOURCES["voice"],
    },
    {
        "id": "doc_voice_dictation_cancel_transcript_discard_prompt_restore",
        "class": "SecurityBoundary",
        "label": "Esc/Ctrl+C cancels dictation: microphone stops, transcript discarded, prior prompt restored",
        "license_status": "official-public-docs-derived",
        "summary": "With no panel, question, or permission prompt open, Esc or Ctrl+C cancels a dictation instead of finalizing it: the microphone stops, transcript is discarded, and prompt content returns to what it held before recording. The same keys can cancel while a finished transcript processes; the cancel press does not interrupt Claude's response, clear the prompt, or count as the two-press exit.",
        "sources": SOURCES["voice"],
    },
]

relations = [
    ("doc_self_hosted_confine_repo_settings_guard_modes", "constrained_by", "doc_self_hosted_act_delegation_chain_identity", "Repository-settings guard mounts on the existing self-hosted session identity/operator boundary group."),
    ("doc_orchestrator_spawn_hook_concurrency_timeout", "integrates_with", "doc_self_hosted_checkout_lifecycle_hook", "Spawn hook concurrency/timeout attaches to the existing runner lifecycle hook group."),
    ("doc_orchestrator_spawn_metadata_label_policy", "integrates_with", "doc_self_hosted_checkout_lifecycle_hook", "Metadata label policy mounts on the existing spawn/runner lifecycle hook anchor."),
    ("doc_orchestrator_expected_spawn_lease_and_prewarm", "integrates_with", "cli_cmd_self_hosted_runner", "Spawn lease and standby pre-warm attach to the existing self-hosted runner command anchor."),
    ("doc_self_hosted_scm_connector_reserved_ws_boundary", "connects_via", "cli_cmd_self_hosted_runner", "Reserved SCM WebSocket channel mounts on the existing orchestrator/runner command anchor."),
    ("doc_security_review_plugin_three_review_points", "integrates_with", "bp_code_review_subagent", "Security review plugin review points attach to the existing independent review-subagent anchor."),
    ("doc_security_review_per_edit_pattern_no_model_call", "depends_on", "doc_security_review_plugin_three_review_points", "Per-edit pattern layer belongs under the three-point security review grouping."),
    ("doc_security_review_end_turn_background_diff_review", "depends_on", "doc_security_review_plugin_three_review_points", "End-of-turn background review belongs under the three-point security review grouping."),
    ("doc_security_review_commit_push_agentic_context_review", "depends_on", "doc_security_review_plugin_three_review_points", "Commit/push agentic review belongs under the three-point security review grouping."),
    ("doc_security_review_independence_nonblocking_defense_boundary", "constrained_by", "doc_security_review_plugin_three_review_points", "Independence and non-blocking boundary constrains the security review plugin layers."),
    ("doc_security_review_rule_file_scope_locations_size_cap", "bundles", "bp_code_review_subagent", "Guidance/pattern files are review inputs mounted to the existing independent review anchor."),
    ("doc_mantle_custom_model_id_picker_specific_entry_boundary", "connects_via", "provider_mantle", "Mantle-format model IDs attach to the existing Mantle upstream provider anchor."),
    ("doc_voice_tap_mode_submit_threshold_and_recording_resume", "integrates_with", "cap_voice_dictation", "Tap-mode submit and resume behavior attaches to the existing voice dictation capability anchor."),
    ("doc_voice_dictation_cancel_transcript_discard_prompt_restore", "constrained_by", "cap_voice_dictation", "Cancel/restore boundary constrains the existing voice dictation capability."),
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_ids = {item["id"] for item in data["instances"]}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    instance_by_id = {item["id"]: item for item in data["instances"]}

    add_instances = [item for item in instances if item["id"] not in existing_ids]
    skipped_instances = len(instances) - len(add_instances)

    data["instances"].extend(add_instances)
    for item in add_instances:
        instance_by_id[item["id"]] = item

    add_relations = []
    skipped_relations = 0
    for source, relation, target, note in relations:
        triple = (source, relation, target)
        if triple in existing_rel or source not in instance_by_id or target not in instance_by_id:
            skipped_relations += 1
            continue
        add_relations.append({
            "source_id": source,
            "source_label": instance_by_id[source]["label"],
            "relation": relation,
            "relation_label": relation,
            "target_id": target,
            "target_label": instance_by_id[target]["label"],
            "channel_or_note": note,
        })

    data["relations"].extend(add_relations)
    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(add_instances)} skipped_instances={skipped_instances}; added relations={len(add_relations)} skipped_relations={skipped_relations}")


if __name__ == "__main__":
    main()
