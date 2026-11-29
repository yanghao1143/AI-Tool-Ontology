"""Cron 18498684068866 round 25: append verified official-doc SessionStore, custom-tool and worktree boundaries."""

import json
import pathlib

DATA = pathlib.Path("claude_code_ontology.json")

NEW = [
    {
        "id": "doc_sdk_session_store_resume_temporary_config_dir",
        "class": "Session",
        "anchor": "doc_sdk_session_store_dual_write_boundary",
        "relation": "integrates_with",
        "note": "Store-resume transcript materializes in a temporary config directory; local copy is removed at run end.",
        "label": "SessionStore resume writes transcript to a temporary config directory",
        "summary": "Official session-storage documentation: when resume or continue uses a SessionStore, the SDK requests the transcript before spawning the subprocess, writes it to a temporary config directory, points CLAUDE_CONFIG_DIR there, and deletes that directory when the run ends. The real config directory is seeded selectively; because the local transcript disappears with the temporary directory, the external store is the only durable copy on this resume path.",
        "sources": ["https://code.claude.com/docs/en/agent-sdk/session-storage"],
        "attributes": {"resume_modes": ["resume session id", "continue newest session"], "durable_copy": "external SessionStore"},
    },
    {
        "id": "doc_sdk_session_store_subagent_list_subkeys_fallback",
        "class": "AgentSDK",
        "anchor": "doc_sdk_session_store_subagent_subpath",
        "relation": "depends_on",
        "note": "Subagent transcript discovery uses listSubkeys when implemented and falls back to the fixed subpath otherwise.",
        "label": "SessionStore subagent transcript discovery falls back to fixed subpath when listSubkeys is absent",
        "summary": "Official session-storage documentation: listSubagents requires the adapter to implement listSubkeys. getSubagentMessages uses listSubkeys when available, but falls back to the documented subagents/agent-<id> subpath when it is undefined. Resume likewise calls listSubkeys to restore subagent files; without that method, only the main transcript is materialized.",
        "sources": ["https://code.claude.com/docs/en/agent-sdk/session-storage"],
        "attributes": {"optional_method": "listSubkeys", "fallback_subpath": "subagents/agent-<id>"},
    },
    {
        "id": "doc_sdk_session_store_adapter_retention_lifecycle_boundary",
        "class": "SecurityBoundary",
        "anchor": "doc_sdk_session_store_adapter_retention_boundary",
        "relation": "constrained_by",
        "note": "SDK does not delete store transcripts; backend expiry, lifecycle policy or scheduled cleanup owns external retention.",
        "label": "SessionStore external retention is adapter- or backend-managed, not SDK-deleted",
        "summary": "Official session-storage documentation: the SDK never deletes transcripts from an external store on its own. Retention belongs to the adapter and its backend through expiry, lifecycle rules, or scheduled cleanup chosen for compliance. Local transcripts under CLAUDE_CONFIG_DIR are swept independently by cleanupPeriodDays; a store-resumed run leaves no local transcript, so its store retention is the only retention on that path.",
        "sources": ["https://code.claude.com/docs/en/agent-sdk/session-storage"],
        "attributes": {"sdk_deletes_external_store": False, "local_retention_setting": "cleanupPeriodDays"},
    },
    {
        "id": "doc_sdk_custom_tool_audio_block_sdk_difference",
        "class": "Tool",
        "anchor": "doc_sdk_custom_tool_content_block_types",
        "relation": "integrates_with",
        "note": "Audio tool-result blocks have documented TypeScript and Python SDK handling differences.",
        "label": "Custom-tool audio block: TypeScript saves to disk; Python drops the block with a warning",
        "summary": "Official custom-tools documentation: the tool-result content array accepts audio blocks alongside text, image, resource and resource_link blocks. In TypeScript, the SDK saves audio blocks to disk and Claude receives a text block carrying the saved file path. In Python, the SDK drops audio blocks from the tool result and logs a warning.",
        "sources": ["https://code.claude.com/docs/en/agent-sdk/custom-tools"],
        "attributes": {"typescript_handling": "save audio block to disk; return saved path as text", "python_handling": "drop audio block and log warning"},
    },
    {
        "id": "doc_sdk_custom_tool_python_binary_resource_drop_boundary",
        "class": "SecurityBoundary",
        "anchor": "doc_sdk_custom_tool_resource_blob_field",
        "relation": "constrained_by",
        "note": "Python SDK drops binary resource blocks; TypeScript carries base64 resource blob content.",
        "label": "Custom-tool binary resource blob: TypeScript supports blob; Python drops it with a warning",
        "summary": "Official custom-tools documentation: a resource block identifies content by URI and carries either inline text or binary blob content, not both. TypeScript SDK can pass the base64 binary resource blob; the Python SDK drops binary resources from the tool result and logs a warning. Text resources remain the portable cross-language path when binary payload support differs.",
        "sources": ["https://code.claude.com/docs/en/agent-sdk/custom-tools"],
        "attributes": {"resource_fields": ["uri", "text", "blob", "mimeType"], "python_binary_resource": "dropped with warning"},
    },
    {
        "id": "doc_worktree_partial_clone_object_fetch_boundary",
        "class": "SecurityBoundary",
        "anchor": "doc_worktree_parallel_isolated_sessions",
        "relation": "constrained_by",
        "note": "Partial-clone worktree creation can fail when the starting commit objects are not fetched.",
        "label": "Worktree creation in a partial clone requires the starting commit objects to be available",
        "summary": "Official worktrees documentation: an error naming a partial clone means Claude Code could not fetch every Git object needed for the worktree's starting commit. Follow the repository fetch step named in the message, then retry claude --worktree or start Claude in that worktree. This is a Git object-availability boundary, not a permission grant for an existing checkout.",
        "sources": ["https://code.claude.com/docs/en/worktrees"],
        "attributes": {"failure_mode": "partial clone missing starting-commit objects"},
    },
    {
        "id": "doc_worktree_existing_directory_git_identity_refusal",
        "class": "PermissionBoundary",
        "anchor": "doc_worktree_parallel_isolated_sessions",
        "relation": "constrained_by",
        "note": "A directory whose Git metadata resolves to the main checkout is refused as an isolated worktree.",
        "label": "Claude Code refuses a directory whose Git identity resolves back to the main checkout",
        "summary": "Official worktrees documentation: before adopting an existing directory as a session or subagent isolated checkout, Claude Code checks its Git identity. The refusal covers creation, entering an existing worktree, and reuse of an earlier worktree. A .git file pointing at the main repository's own .git directory, or a core.worktree redirect resolving to the main checkout, makes ordinary Git commands act on the main checkout; such a directory cannot provide isolation and is declined.",
        "sources": ["https://code.claude.com/docs/en/worktrees"],
        "attributes": {"checked_paths": ["create worktree", "enter existing worktree", "reuse earlier-run worktree"]},
    },
    {
        "id": "doc_worktree_binding_clear_recorded_in_transcript",
        "class": "Session",
        "anchor": "doc_worktree_parallel_isolated_sessions",
        "relation": "integrates_with",
        "note": "Clearing a missing worktree binding is recorded in the transcript; suppressed writes defer the clear to a later resume check.",
        "label": "Worktree binding clearance is recorded in the session transcript",
        "summary": "Official worktrees documentation: when a resumed interactive session cannot return to its worktree and the worktree binding is cleared, the clearance is recorded in the session transcript. If transcript writes are suppressed, the message instead records that the binding could not be cleared and Claude Code will re-check the worktree on a later resume.",
        "sources": ["https://code.claude.com/docs/en/worktrees"],
        "attributes": {"suppressed_transcript_path": "binding remains for later resume recheck"},
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in data["instances"]}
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
