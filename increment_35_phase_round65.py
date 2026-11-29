#!/usr/bin/env python3
"""35-phase round 65: merge verified official tools-reference and SDK sessions facts.

Dedup against the on-disk ontology by instance id, label and source->relation->target triple.
Only official public documentation-derived concepts are added; community-sourced material stays excluded.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

TOOLS_REF = "https://code.claude.com/docs/en/tools-reference"
SDK_SESSIONS = "https://code.claude.com/docs/en/agent-sdk/sessions"
MEMORY = "https://code.claude.com/docs/en/memory"
HOOKS = "https://code.claude.com/docs/en/hooks"

instances = [
    {
        "id": "doc_tool_read_image_and_notebook_size_limits",
        "class": "Tool",
        "label": "Read image 128 MB refusal and Jupyter notebook 256 KB / 100 MB limits",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Read tool boundary; size thresholds describe refusal conditions only and do not grant or relax filesystem access.",
        "summary": "Official tools-reference: PNG/JPEG/GIF/WebP images are returned as visual content after resize and recompression to fit model image limits; Read refuses an image larger than 128 MB with an error to resize or export a smaller copy. Jupyter .ipynb files return all cells with outputs; a notebook whose cells exceed 256 KB or the token limit returns an error, and a notebook over 100 MB is refused with guidance to read a portion through a shell command. The entry records these documented file-type size thresholds; PDF page-range limits and the 25,000-token text read cap are separate existing Read entries.",
        "sources": [TOOLS_REF],
        "attributes": {"origin": "official-public-docs", "concept": "read-tool-file-size-limit", "page": "tools-reference"},
    },
    {
        "id": "doc_tool_edit_match_uniqueness_rule",
        "class": "Tool",
        "label": "Edit old_string exact match and uniqueness rule: context expansion or replace_all",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Edit tool behavior boundary; match and uniqueness rules govern string replacement and do not change path permission checks or approval decisions.",
        "summary": "Official tools-reference: Edit performs exact string replacement. old_string must appear in the file exactly as written; a single whitespace or indentation character difference is enough to miss. old_string must appear exactly once; when it appears more than once, Claude either supplies a longer surrounding-context string to pin one occurrence or sets replace_all: true to replace them all. The entry records this documented match-uniqueness rule; the read-before-edit model split is a separate Write/Edit entry.",
        "sources": [TOOLS_REF],
        "attributes": {"origin": "official-public-docs", "concept": "edit-tool-match-rule", "page": "tools-reference"},
    },
    {
        "id": "doc_ask_user_question_timer_exclusion_and_prompt_boundary",
        "class": "PermissionBoundary",
        "label": "AskUserQuestion timer never starts in background, screen-reader or Remote Control; permission prompts never auto-resolve",
        "license_status": "official-public-docs-derived",
        "permissions": "Permission boundary: idle timeout applies only to AskUserQuestion multiple-choice questions; permission prompts, including plan approval, never auto-resolve while idle.",
        "summary": "Official tools-reference: the AskUserQuestion countdown timer never starts for a question asked in a background session, in screen reader mode, or while the session is connected to Remote Control; those questions wait until answered. The timeout applies only to AskUserQuestion multiple-choice questions; permission prompts, including plan approval, never auto-resolve on idle. The entry records these documented exclusions and the prompt-approval boundary; the 60s/5m/10m auto-close values remain on the existing timeout anchor.",
        "sources": [TOOLS_REF],
        "attributes": {"origin": "official-public-docs", "concept": "ask-user-question-timeout-exclusion", "page": "tools-reference"},
    },
    {
        "id": "doc_web_fetch_subagent_deny_rule_managed_only",
        "class": "PermissionBoundary",
        "label": "Deny rule Agent(web-fetch) turns off the built-in web-fetch subagent; ignored under allowManagedPermissionRulesOnly",
        "license_status": "official-public-docs-derived",
        "permissions": "Permission rule boundary: the deny rule removes the web-fetch subagent; when the organization sets allowManagedPermissionRulesOnly, a deny rule in the user's own settings file is ignored and must be added to managed settings by an administrator.",
        "summary": "Official tools-reference: to turn the web-fetch subagent off when a setup depends on Claude calling WebFetch itself, add a permissions.deny rule naming Agent(web-fetch) to a settings file, or to managed settings to cover the organization. If the organization sets allowManagedPermissionRulesOnly, Claude Code ignores the deny rule in the user's own settings files, so the administrator must add it to managed settings. The entry records this documented deny-rule boundary; subagent model selection and direct-WebFetch fallback stay on the existing web-fetch subagent anchor.",
        "sources": [TOOLS_REF],
        "attributes": {"origin": "official-public-docs", "concept": "web-fetch-subagent-deny-rule", "page": "tools-reference"},
    },
    {
        "id": "doc_web_fetch_page_character_limits",
        "class": "Tool",
        "label": "WebFetch page read limits: web-fetch subagent about 48,000 characters; direct WebFetch first 100,000",
        "license_status": "official-public-docs-derived",
        "permissions": "Public WebFetch tool boundary; character limits describe how much of a page is read and do not change domain safety checks, allow rules or sandbox network access.",
        "summary": "Official tools-reference: the web-fetch subagent reads pages of up to about 48,000 characters in full; when Claude calls WebFetch directly it reads the first 100,000 characters. Fetching the next part of a long page requires Claude Code v2.1.290 or later. The entry records these documented page-character limits; the WebFetch deadline timeout and preflight host cache are separate existing entries.",
        "sources": [TOOLS_REF],
        "attributes": {"origin": "official-public-docs", "concept": "webfetch-page-char-limit", "page": "tools-reference"},
    },
    {
        "id": "doc_feedback_draft_queue_capacity_retention_transcript",
        "class": "Tool",
        "label": "SendFeedback draft queue: 10 drafts across sessions, 30-day expiry; transcript carried only when Send transcript stays yes",
        "license_status": "official-public-docs-derived",
        "permissions": "Public feedback draft boundary: drafts stay local on the machine until sent; queue capacity and retention describe local draft storage, while a sent report follows the separate documented five-year transcript retention.",
        "summary": "Official tools-reference: the feedback draft queue holds 10 drafts across all sessions; when an eleventh is queued, the oldest is deleted. A draft left in the queue expires after 30 days, or after cleanupPeriodDays when that setting is shorter. A sent report carries the conversation transcript only when Send transcript was left at yes in the review screen; sending from the card never includes the transcript. The entry records local queue capacity, retention and transcript-option behavior; post-send five-year retention remains on the existing data-usage retention anchor.",
        "sources": [TOOLS_REF],
        "attributes": {"origin": "official-public-docs", "concept": "feedback-draft-queue", "page": "tools-reference"},
    },
    {
        "id": "doc_sdk_session_cross_host_file_move_and_state_fallback",
        "class": "Session",
        "label": "Cross-host resume: move the session JSONL file, or capture results as application state for a fresh session",
        "license_status": "official-public-docs-derived",
        "permissions": "Session durability boundary: transcript files are local to the creating machine; moving a JSONL file mirrors the transcript, while capturing results as application state avoids shipping transcript files and is often the more robust fallback.",
        "summary": "Official sessions documentation: session files are local to the machine that created them. Besides attaching a SessionStore adapter to mirror transcripts to shared storage, a second approach is to persist ~/.claude/projects/<encoded-cwd>/<session-id>.jsonl from the first run and restore it under ~/.claude/projects/ on the new host before calling resume. A third fallback does not rely on session resume at all: capture the needed results (analysis output, decisions, file diffs) as application state and pass them into a fresh session's prompt; this is often more robust than shipping transcript files around. The entry records these documented cross-host options; the SessionStore adapter mirroring stays on the existing multi-host durability anchor.",
        "sources": [SDK_SESSIONS, "https://code.claude.com/docs/en/sessions"],
        "attributes": {"origin": "official-public-docs", "concept": "session-cross-host-resume", "page": "agent-sdk/sessions"},
    },
    {
        "id": "doc_sdk_typescript_continue_true_session_option",
        "class": "AgentSDK",
        "label": "TypeScript SDK continue: true resumes the most recent session in the directory on each query()",
        "license_status": "official-public-docs-derived",
        "permissions": "SDK session-management boundary: continue: true resumes the most recent on-disk session in the current directory; no session ID tracking is required, and the option does not grant access to sessions outside the working directory lookup scope.",
        "summary": "Official Agent SDK sessions documentation: the TypeScript SDK has no session-holding client object like Python's ClaudeSDKClient. Instead, pass continue: true on each subsequent query() call and the SDK picks up the most recent session in the current directory; no ID tracking is required. The entry records this documented TypeScript continue option; Python ClaudeSDKClient session holding and resume by captured session ID are separate existing SDK session entries.",
        "sources": [SDK_SESSIONS],
        "attributes": {"origin": "official-public-docs", "concept": "typescript-sdk-continue-session", "page": "agent-sdk/sessions"},
    },
    {
        "id": "doc_tool_glob_sort_cap_null_byte_rule",
        "class": "Tool",
        "label": "Glob results sorted by modification time, capped at 100 files; null byte in pattern or path returns an error",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Glob tool boundary: ordering, the 100-file cap and null-byte error describe result handling; permission for a missing path outside working directories is still checked separately.",
        "summary": "Official tools-reference: Glob results are sorted by modification time and capped at 100 files; when the cap is hit, Claude sees a truncation flag in the result and can narrow the pattern. A pattern or path value containing a null byte returns an error asking Claude to remove that byte. The entry records these documented Glob result rules; the .gitignore ignore switch remains on the existing gitignore Glob entry.",
        "sources": [TOOLS_REF],
        "attributes": {"origin": "official-public-docs", "concept": "glob-result-ordering-limit", "page": "tools-reference"},
    },
    {
        "id": "doc_tool_grep_count_total_covers_all_matches",
        "class": "Tool",
        "label": "Grep count mode total covers every match even when head_limit or offset truncates listed per-file entries",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Grep tool boundary: the count total is an aggregate over all matches; truncation of listed per-file entries by head_limit or offset does not reduce that total.",
        "summary": "Official tools-reference: Grep count mode returns the match count per file followed by a total across all matching files. The total covers every match even when the tool's head_limit or offset parameters truncate the listed per-file entries. The entry records this documented count-total truncation coverage; ripgrep syntax and the files_with_matches/content/count mode names remain on the existing Grep modes anchor.",
        "sources": [TOOLS_REF],
        "attributes": {"origin": "official-public-docs", "concept": "grep-count-total-coverage", "page": "tools-reference"},
    },
    {
        "id": "doc_memory_files_context_not_enforced_config",
        "class": "MemoryContext",
        "label": "CLAUDE.md and auto memory are context, not enforced configuration; blocking an action requires a PreToolUse hook",
        "license_status": "official-public-docs-derived",
        "permissions": "Memory context boundary: memory files shape Claude's behavior but are not a hard enforcement layer; an unconditional action block must be implemented with a PreToolUse hook rather than a memory instruction.",
        "summary": "Official memory documentation: Claude treats CLAUDE.md files and auto memory as context; they are not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead. The entry records this documented context-versus-enforcement boundary; settings permission rules remain the client-enforced layer separate from memory instructions.",
        "sources": [MEMORY, HOOKS],
        "attributes": {"origin": "official-public-docs", "concept": "memory-context-not-enforced-config", "page": "memory"},
    },
    {
        "id": "doc_tool_write_read_before_write_model_split",
        "class": "Tool",
        "label": "Write read-before-write split: older models always require the read; notebooks and PARTIAL-view files require it on every model",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Write tool boundary: the read-before-write requirement depends on model family and file type; the rule does not relax Read deny rules or approval decisions, and new files are exempt.",
        "summary": "Official tools-reference: whether Claude must read an existing file before overwriting it depends on the model and the file. Claude Opus 4.6, Claude Haiku 4.5 and older models always require the read, so a Write to an unread existing file fails with an error. Newer models can overwrite a file never read this session when reading it would not need a permission prompt and the Read tool is available. Jupyter notebooks, and files Claude has read only partially with a PARTIAL view notice, require the read on every model; the constraint does not apply to new files, and viewing the file with Bash satisfies the requirement under the same Edit rules. The entry records this documented Write model split; Edit match uniqueness is a separate entry.",
        "sources": [TOOLS_REF],
        "attributes": {"origin": "official-public-docs", "concept": "write-read-before-write-model-split", "page": "tools-reference"},
    },
]

relations = [
    (
        "doc_tool_read_image_and_notebook_size_limits",
        "integrates_with",
        "tool_read",
        "Read file-type size thresholds mounted on the existing Read tool anchor.",
    ),
    (
        "doc_tool_edit_match_uniqueness_rule",
        "integrates_with",
        "tool_edit",
        "Edit match-uniqueness rule mounted on the existing Edit tool anchor.",
    ),
    (
        "doc_ask_user_question_timer_exclusion_and_prompt_boundary",
        "constrained_by",
        "doc_ask_user_question_timeout",
        "Timer exclusions and permission-prompt non-resolution boundary mounted on the existing AskUserQuestion timeout anchor.",
    ),
    (
        "doc_web_fetch_subagent_deny_rule_managed_only",
        "constrained_by",
        "doc_tool_web_fetch_subagent_model_and_disable",
        "web-fetch subagent deny-rule and managed-only ignore boundary mounted on the existing web-fetch subagent anchor.",
    ),
    (
        "doc_web_fetch_page_character_limits",
        "integrates_with",
        "tool_web_fetch",
        "WebFetch page character limits mounted on the existing WebFetch tool anchor.",
    ),
    (
        "doc_feedback_draft_queue_capacity_retention_transcript",
        "integrates_with",
        "tool_send_feedback",
        "Feedback draft queue capacity, retention and transcript option mounted on the existing SendFeedback tool anchor.",
    ),
    (
        "doc_sdk_session_cross_host_file_move_and_state_fallback",
        "integrates_with",
        "doc_sdk_sessions_page",
        "Cross-host session resume file-move and state-fallback options mounted on the existing Agent SDK sessions anchor.",
    ),
    (
        "doc_sdk_typescript_continue_true_session_option",
        "integrates_with",
        "doc_sdk_sessions_page",
        "TypeScript continue: true session option mounted on the existing Agent SDK sessions anchor.",
    ),
    (
        "doc_tool_glob_sort_cap_null_byte_rule",
        "integrates_with",
        "tool_glob",
        "Glob ordering, 100-file cap and null-byte rule mounted on the existing Glob tool anchor.",
    ),
    (
        "doc_tool_grep_count_total_covers_all_matches",
        "integrates_with",
        "tool_grep",
        "Grep count-total truncation coverage mounted on the existing Grep tool anchor.",
    ),
    (
        "doc_memory_files_context_not_enforced_config",
        "connects_via",
        "mem_claude_md",
        "Memory context-not-enforced boundary mounted on the existing CLAUDE.md memory anchor.",
    ),
    (
        "doc_memory_files_context_not_enforced_config",
        "delegates_to",
        "hook_pre_tool_use",
        "Unconditional action blocking delegated to the documented PreToolUse hook anchor.",
    ),
    (
        "doc_tool_write_read_before_write_model_split",
        "integrates_with",
        "tool_write",
        "Write read-before-write model split mounted on the existing Write tool anchor.",
    ),
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_inst = {item["id"]: item for item in ontology.get("instances", [])}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]): r for r in ontology.get("relations", [])}

    added_inst = 0
    added_rel = 0
    for item in instances:
        if item["id"] not in existing_inst:
            existing_inst[item["id"]] = item
            added_inst += 1
    for source_id, relation, target_id, note in relations:
        key = (source_id, relation, target_id)
        if key not in existing_rel:
            source = existing_inst[source_id]
            target = existing_inst[target_id]
            existing_rel[key] = {
                "source_id": source_id,
                "source_label": source["label"],
                "relation": relation,
                "relation_label": relation.replace("_", " "),
                "target_id": target_id,
                "target_label": target["label"],
                "channel_or_note": note,
            }
            added_rel += 1

    ontology["instances"] = list(existing_inst.values())
    ontology["relations"] = list(existing_rel.values())
    ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={added_inst} added_relations={added_rel}")


if __name__ == "__main__":
    main()
