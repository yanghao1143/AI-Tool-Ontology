#!/usr/bin/env python3
"""15-minute phase: add verified official Agent SDK detail and changelog concepts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en"

NEW = [
    {
        "id": "doc_sdk_session_key_identity",
        "class": "AgentSDK",
        "label": "SessionKey projectKey, sessionId and optional subpath transcript address",
        "summary": "Official session-storage reference: a SessionKey identifies one transcript with a filesystem-safe projectKey for the working directory, a session UUID, and an optional subpath. It is an adapter address/key concept, not a hosted session store.",
        "sources": [f"{DOC}/agent-sdk/session-storage.md"],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "SessionKey address fields hang on the existing SessionStore external adapter anchor.",
        "attributes": {"area": "session-storage-key", "fields": ["projectKey", "sessionId", "subpath"]},
    },
    {
        "id": "doc_sdk_session_store_entry_transcript_record",
        "class": "AgentSDK",
        "label": "SessionStoreEntry transcript entry passed to append and load",
        "summary": "Official session-storage reference: SessionStoreEntry objects are the transcript records the SDK forwards in append batches and reads back through load. The adapter preserves entry uuid-based dedupe metadata; this records the public record boundary, not an internal transcript format beyond that reference.",
        "sources": [f"{DOC}/agent-sdk/session-storage.md"],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Transcript record type hangs on the existing SessionStore adapter anchor.",
        "attributes": {"area": "session-storage-entry", "identifier_field": "uuid"},
    },
    {
        "id": "doc_sdk_session_summary_entry",
        "class": "AgentSDK",
        "label": "SessionSummaryEntry session metadata with sessionId, mtime and data",
        "summary": "Official session-storage reference: SessionSummaryEntry exposes a session identifier, modification time, and arbitrary summary data for listing session summaries. It supplements the transcript entry rather than storing full history.",
        "sources": [f"{DOC}/agent-sdk/session-storage.md"],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Summary metadata entry hangs on the existing SessionStore adapter anchor.",
        "attributes": {"area": "session-summary-entry", "fields": ["sessionId", "mtime", "data"]},
    },
    {
        "id": "doc_sdk_session_store_dual_write_boundary",
        "class": "Session",
        "label": "SessionStore local-first dual-write: external store mirrors local transcript",
        "summary": "Official session-storage reference: the CLI subprocess writes each transcript batch to local disk first; the SDK then forwards the same batch to the external store append() method. The store is a mirror, not a replacement for local transcript handling during a fresh run.",
        "sources": [f"{DOC}/agent-sdk/session-storage.md"],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Local-first mirror boundary hangs on the existing SessionStore anchor.",
        "attributes": {"area": "session-storage-dual-write", "write_order": ["local disk", "external append()"]},
    },
    {
        "id": "doc_sdk_session_store_mirror_best_effort",
        "class": "SecurityBoundary",
        "label": "SessionStore mirror append retry, timeout and mirror_error failure boundary",
        "summary": "Official session-storage reference: rejected append batches retry up to two more times, three attempts total; timeouts are not retried because the original call may still land. Failed batches are logged as mirror_error and dropped without stopping the query; adapter implementations should dedupe by entry uuid.",
        "sources": [f"{DOC}/agent-sdk/session-storage.md"],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "constrained_by",
        "note": "Mirror reliability and failure boundary hangs on the existing SessionStore anchor.",
        "attributes": {"area": "session-store-best-effort", "max_attempts": 3, "failure_message_type": "mirror_error"},
    },
    {
        "id": "doc_sdk_session_store_compaction_message_chain",
        "class": "Session",
        "label": "getSessionMessages returns post-compaction linked message chain",
        "summary": "Official session-storage reference: getSessionMessages with sessionStore returns the linked message chain visible on resume after auto-compaction; earlier raw turns are replaced by a summary. Raw pre-compaction history and metadata require direct store.load(key).",
        "sources": [f"{DOC}/agent-sdk/session-storage.md"],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Compaction-aware message chain boundary hangs on the existing SessionStore anchor.",
        "attributes": {"area": "session-store-compaction-chain", "raw_history_method": "store.load(key)"},
    },
    {
        "id": "doc_sdk_session_store_fork_id_remap",
        "class": "Session",
        "label": "forkSession rewrites sessionId and remaps message UUIDs under a new key",
        "summary": "Official session-storage reference: forkSession reads source entries, rewrites every sessionId field, remaps message UUIDs, and appends transformed entries under a new key. An adapter byte-copy shortcut would retain references to the old session ID and is not used.",
        "sources": [f"{DOC}/agent-sdk/session-storage.md"],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Fork transcript remap boundary hangs on the existing SessionStore anchor.",
        "attributes": {"area": "session-store-fork", "rewritten_fields": ["sessionId", "message UUID"]},
    },
    {
        "id": "doc_sdk_session_store_subagent_subpath",
        "class": "Session",
        "label": "Subagent transcripts mirrored under subagents/agent-<id> subpath",
        "summary": "Official session-storage reference: subagent transcripts are mirrored with subpath subagents/agent-<id>; listSubagents requires listSubkeys, getSubagentMessages falls back to the direct subpath when that method is absent, and resuming restores subagent files only when listSubkeys is implemented.",
        "sources": [f"{DOC}/agent-sdk/session-storage.md"],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Subagent transcript address boundary hangs on the existing SessionStore anchor.",
        "attributes": {"area": "session-store-subagent-transcripts", "subpath_pattern": "subagents/agent-<id>"},
    },
    {
        "id": "doc_sdk_session_store_adapter_retention_boundary",
        "class": "SecurityBoundary",
        "label": "SessionStore retention is adapter-managed; SDK does not delete external transcripts",
        "summary": "Official session-storage reference: the SDK never deletes records from an external store on its own; expiry, lifecycle, access controls and compliance retention belong to the adapter/backend. Local transcripts under CLAUDE_CONFIG_DIR are independently swept by cleanupPeriodDays.",
        "sources": [f"{DOC}/agent-sdk/session-storage.md"],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "constrained_by",
        "note": "External retention responsibility boundary hangs on the existing SessionStore anchor.",
        "attributes": {"area": "session-store-retention", "local_retention_setting": "cleanupPeriodDays"},
    },
    {
        "id": "doc_sdk_tool_search_five_result_default",
        "class": "Capability",
        "label": "Tool search returns up to five most relevant tools per search by default",
        "summary": "Official tool-search reference: when discovery runs, the catalog search returns up to the five most relevant tools by default; those definitions remain available for subsequent turns until the messages that discovered them are compacted.",
        "sources": [f"{DOC}/agent-sdk/tool-search.md"],
        "anchor": "doc_sdk_tool_search_deferral_optimization_limit",
        "relation": "integrates_with",
        "note": "Default result count hangs on the existing tool-search deferral anchor.",
        "attributes": {"area": "tool-search-limits", "default_max_results": 5},
    },
    {
        "id": "doc_sdk_tool_search_rediscovery_after_compaction",
        "class": "Session",
        "label": "Discovered tools are rediscovered after compaction removes discovery messages",
        "summary": "Official tool-search reference: loaded tool definitions stay available until the SDK compacts the messages in which the tools were discovered; after that compaction, the agent searches again when the same tools are needed. This records context-lifetime behavior, not persistent tool registration.",
        "sources": [f"{DOC}/agent-sdk/tool-search.md"],
        "anchor": "doc_sdk_tool_search_deferral_optimization_limit",
        "relation": "integrates_with",
        "note": "Post-compaction rediscovery boundary hangs on the existing tool-search anchor.",
        "attributes": {"area": "tool-search-compaction-rediscovery"},
    },
    {
        "id": "doc_sdk_structured_output_schema_retry_error",
        "class": "AgentSDK",
        "label": "Structured output validation re-prompts and returns error after retry limit",
        "summary": "Official structured-outputs reference: the SDK validates agent output against the chosen schema and re-prompts on mismatch; if validation does not succeed within the retry limit, the result is an error rather than structured JSON. Schema complexity or task mismatch are documented failure causes.",
        "sources": [f"{DOC}/agent-sdk/structured-outputs.md"],
        "anchor": "doc_sdk_structured_output_schema_runtime",
        "relation": "integrates_with",
        "note": "Validation retry and error boundary hangs on the existing structured-output schema anchor.",
        "attributes": {"area": "structured-output-error-handling", "failure_result": "error instead of validated structured data"},
    },
    {
        "id": "entry_2_1_332_model_default_stepdown_unavailable",
        "class": "ModelService",
        "label": "Default model selection steps to an available older model instead of stopping on error",
        "summary": "Changelog 2.1.332: --model default and a Default pick move to an older model when the requested model is unavailable; in auto mode, step-downs are limited to models auto mode accepts. This records public selection fallback behavior, not an unlisted model route.",
        "sources": ["https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"],
        "anchor": "entry_2_1_332_foundry_vertex_model_alias_region_mapping",
        "relation": "integrates_with",
        "note": "Model selection fallback hangs on the existing platform model alias and mapping anchor.",
        "attributes": {"version": "2.1.332", "area": "model-default-step-down", "auto_mode_constraint": "only models auto mode accepts"},
    },
    {
        "id": "entry_2_1_332_selfhosted_oauth_prefix_oat02",
        "class": "SecurityBoundary",
        "label": "Self-hosted runner OAuth token accepts oat02- prefix alongside oat01-",
        "summary": "Changelog 2.1.332: CLAUDE_CODE_OAUTH_TOKEN may now use a prefix ending oat02- in addition to oat01-; proxy rules and log scrubbers matching oat01- should be updated and the full value masked. Entry records public token-format boundary only, not token contents or validation internals.",
        "sources": ["https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"],
        "anchor": "feat_third_party_provider",
        "relation": "constrained_by",
        "note": "Runner token prefix boundary hangs on the existing third-party provider/runner capability anchor.",
        "attributes": {"version": "2.1.332", "area": "self-hosted-runner-token", "prefixes": ["oat01-", "oat02-"], "masking": "full value"},
    },
    {
        "id": "improvement_permissions_refuse_unskippable_rule",
        "class": "PermissionBoundary",
        "label": "Permissions rejects a rule that would be skipped at next startup and shows reason",
        "summary": "Changelog 2.1.332 improvement: /permissions refuses a rule that would be skipped on the next start, such as rm -rf without a tool name, and displays the reason. This records rule-input validation behavior, not an approved bypass.",
        "sources": ["https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"],
        "anchor": "tool_schedule_notify",
        "relation": "constrained_by",
        "note": "Invalid rule validation boundary hangs on an existing permissions-facing utility anchor.",
        "attributes": {"version": "2.1.332", "area": "permissions-rule-validation", "example": "rm -rf without tool name"},
    },
    {
        "id": "improvement_long_conversation_resume_memory",
        "class": "Session",
        "label": "Memory use improved when resuming a long conversation",
        "summary": "Changelog 2.1.332 improvement: resuming a long conversation uses less memory after the improvement. Entry records a public session resume resource characteristic; it does not disclose heap layout, compression internals or platform memory limits.",
        "sources": ["https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"],
        "anchor": "improvement_proxy_413_compact_recovery",
        "relation": "integrates_with",
        "note": "Long-session resume memory behavior hangs on the existing long-conversation recovery anchor.",
        "attributes": {"version": "2.1.332", "area": "session-resume-memory"},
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
