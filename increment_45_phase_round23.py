#!/usr/bin/env python3
"""45-minute phase round 23: add verified uncovered SDK SessionStore and tool-result entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_SESSION_STORAGE = "https://code.claude.com/docs/en/agent-sdk/session-storage"
DOC_CUSTOM_TOOLS = "https://code.claude.com/docs/en/agent-sdk/custom-tools"

NEW = [
    {
        "id": "doc_sdk_session_store_delete_method",
        "class": "Capability",
        "label": "SessionStore.delete optional method: main-key deletion cascades subkeys and summary",
        "summary": "Official SessionStore interface: delete is optional. Removing the main key, which has no subpath, must cascade to every subkey for that session and also remove its summary entry; otherwise a deleted session still appears in listSessionSummaries. Omitting the method makes deletion a no-op, suitable for append-only backends.",
        "sources": [DOC_SESSION_STORAGE],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Optional adapter delete operation hangs on the existing SessionStore external adapter anchor.",
        "attributes": {"method": "delete", "required": False, "cascade": ["subkeys", "summary entry"]},
    },
    {
        "id": "doc_sdk_session_store_delete_session_operation",
        "class": "Surface",
        "label": "deleteSession SDK operation routes to the optional SessionStore.delete adapter method",
        "summary": "Official supported-operations list: deleteSession accepts a sessionStore and, when the adapter implements delete, calls the adapter deletion path. The Python equivalent is delete_session_via_store; without an adapter method, store-backed deletion remains a no-op.",
        "sources": [DOC_SESSION_STORAGE],
        "anchor": "doc_sdk_session_store_delete_method",
        "relation": "delegates_to",
        "note": "SDK deletion operation hangs on the optional adapter delete method.",
        "attributes": {"typescript": "deleteSession", "python": "delete_session_via_store"},
    },
    {
        "id": "doc_sdk_session_store_fold_summary_helper",
        "class": "Capability",
        "label": "foldSessionSummary helper derives main-session summary entries from append batches",
        "summary": "Official SessionStore behavior: exported foldSessionSummary (fold_session_summary in Python) builds a SessionSummaryEntry from each append batch. Batches with a subpath must be skipped because subagent transcripts do not contribute to the main session summary; the fold itself is pure, while mtime is stamped at persist time and concurrent append calls must serialize the read-fold-write step.",
        "sources": [DOC_SESSION_STORAGE],
        "anchor": "doc_sdk_session_store_list_summaries_method",
        "relation": "depends_on",
        "note": "Summary fold helper hangs on the existing session summary listing method.",
        "attributes": {"typescript": "foldSessionSummary", "python": "fold_session_summary"},
    },
    {
        "id": "doc_sdk_custom_tool_resource_uri_field",
        "class": "Capability",
        "label": "Custom-tool resource block uri field identifies the referenced resource",
        "summary": "Official custom-tools result contract: resource blocks carry a URI-identified resource reference. The URI names the resource; inline content is supplied separately through text or blob fields, and the block remains distinct from a resource_link result block.",
        "sources": [DOC_CUSTOM_TOOLS],
        "anchor": "doc_sdk_custom_tool_resource_block",
        "relation": "integrates_with",
        "note": "Resource URI field hangs on the existing custom-tool resource block anchor.",
        "attributes": {"block_type": "resource", "field": "uri"},
    },
    {
        "id": "doc_sdk_custom_tool_resource_text_field",
        "class": "Capability",
        "label": "Custom-tool resource block text field carries inline plaintext resource content",
        "summary": "Official custom-tools result contract: a resource block may place plaintext resource content in its text field alongside the resource URI. This field carries readable inline content; binary payload belongs in the blob field instead.",
        "sources": [DOC_CUSTOM_TOOLS],
        "anchor": "doc_sdk_custom_tool_resource_uri_field",
        "relation": "integrates_with",
        "note": "Inline resource text field hangs on the resource URI field record.",
        "attributes": {"block_type": "resource", "field": "text", "content_kind": "plaintext"},
    },
    {
        "id": "doc_sdk_custom_tool_resource_blob_field",
        "class": "Capability",
        "label": "Custom-tool resource block blob field carries inline binary resource payload",
        "summary": "Official custom-tools result contract: a resource block may place binary payload in its blob field, paired with a URI and mimeType. The blob carries the resource bytes; it does not replace the text field used for plaintext content.",
        "sources": [DOC_CUSTOM_TOOLS],
        "anchor": "doc_sdk_custom_tool_resource_uri_field",
        "relation": "integrates_with",
        "note": "Inline resource blob field hangs on the resource URI field record.",
        "attributes": {"block_type": "resource", "field": "blob", "content_kind": "binary"},
    },
    {
        "id": "doc_sdk_custom_tool_resource_mime_type_field",
        "class": "Capability",
        "label": "Custom-tool resource block mimeType field declares the inline resource media type",
        "summary": "Official custom-tools result contract: resource blocks declare their media type through mimeType, matching the image-block metadata boundary. The field identifies the inline text or blob resource format; unsupported resource formats follow the tool-result handling documented for non-supported content.",
        "sources": [DOC_CUSTOM_TOOLS],
        "anchor": "doc_sdk_custom_tool_resource_uri_field",
        "relation": "integrates_with",
        "note": "Resource media-type field hangs on the resource URI field record.",
        "attributes": {"block_type": "resource", "field": "mimeType"},
    },
    {
        "id": "doc_sdk_custom_tool_resource_link_block",
        "class": "Capability",
        "label": "Custom-tool resource_link result block associates a referenced resource with linked content",
        "summary": "Official custom-tools result contract: the content array accepts resource_link as a separate block type from resource. A resource_link references a resource together with associated linked content; this entry records the block-type boundary only, not an internal MCP implementation detail.",
        "sources": [DOC_CUSTOM_TOOLS],
        "anchor": "doc_sdk_custom_tool_content_block_types",
        "relation": "integrates_with",
        "note": "Resource-link block hangs on the existing tool-result content block type anchor.",
        "attributes": {"block_type": "resource_link"},
    },
    {
        "id": "doc_sdk_custom_tool_toolsearch_deferred_schema",
        "class": "Capability",
        "label": "ToolSearch defers SDK MCP tool full schemas; name list loads before schema on demand",
        "summary": "Official custom-tools note: ToolSearch is on by default and defers SDK MCP tools. Claude first sees each tool name in a compact list and loads the full schema on demand; with tool search disabled, every registered tool's schema consumes context window space on every turn. TypeScript can pass alwaysLoad in extras or server options to keep a schema in the initial prompt.",
        "sources": [DOC_CUSTOM_TOOLS],
        "anchor": "tool_tool_search",
        "relation": "integrates_with",
        "note": "Deferred custom-tool schema behavior hangs on the existing ToolSearch anchor.",
        "attributes": {"default": "enabled", "typescript_alwaysLoad": True},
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
