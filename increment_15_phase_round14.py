#!/usr/bin/env python3
"""15-minute phase: add verified official SDK documentation concepts absent from the ontology."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

SESSION_STORAGE = "https://code.claude.com/docs/en/agent-sdk/session-storage"
STRUCTURED_OUTPUTS = "https://code.claude.com/docs/en/agent-sdk/structured-outputs"
TODO_TRACKING = "https://code.claude.com/docs/en/agent-sdk/todo-tracking"
TOOL_SEARCH = "https://code.claude.com/docs/en/agent-sdk/tool-search"

NEW = [
    {
        "id": "doc_sdk_session_store_append_required_method",
        "class": "AgentSDK",
        "label": "SessionStore.append required method: ordered transcript-entry batch write",
        "summary": "Official SessionStore contract: append is a required method that receives SessionKey and an ordered batch of SessionStoreEntry records during a query. Entries are opaque JSON-safe values; the adapter must persist them in order and return them in the same order from load. This records the public adapter method boundary, not backend storage internals.",
        "sources": [SESSION_STORAGE],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Mounted on the external SessionStore adapter anchor; append is one of the two required interface methods.",
        "attributes": {"area": "session-store-interface", "required_method": "append", "input": ["SessionKey", "SessionStoreEntry[]"]},
    },
    {
        "id": "doc_sdk_session_store_load_required_method",
        "class": "AgentSDK",
        "label": "SessionStore.load required method: read transcript entries back for resume",
        "summary": "Official SessionStore contract: load is a required method that reads transcript entries for a stored session and returns them, or null when the store has no transcript for the key. The SDK uses load during resume; entry order must match the order supplied to append.",
        "sources": [SESSION_STORAGE],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Mounted on the external SessionStore adapter anchor; load is the companion required method to append.",
        "attributes": {"area": "session-store-interface", "required_method": "load", "return": "SessionStoreEntry[] | null"},
    },
    {
        "id": "doc_sdk_session_store_conformance_optional_method_skip",
        "class": "AgentSDK",
        "label": "SessionStore conformance suite skips optional-method tests when an adapter omits them",
        "summary": "Official adapter validation: the conformance suite asserts append, load and optional methods satisfy the behavioral contract; tests for optional methods skip automatically when the adapter does not implement them. This records the public test-contract boundary, not the TypeScript or Python test implementation details.",
        "sources": [SESSION_STORAGE],
        "anchor": "doc_sdk_session_store_conformance_suite",
        "relation": "constrained_by",
        "note": "Hangs on the existing conformance-suite anchor; optional omission is allowed and exercised by skipping its contract tests.",
        "attributes": {"area": "session-store-conformance", "policy": "optional-method tests skip when method is absent"},
    },
    {
        "id": "doc_sdk_structured_output_output_format_option",
        "class": "AgentSDK",
        "label": "Structured output outputFormat / output_format option: json_schema type and schema object",
        "summary": "Official structured-output configuration: TypeScript passes outputFormat and Python passes output_format to query(); the option object uses type json_schema and a schema field holding the JSON Schema describing the required output structure. This entry records the public option surface; model request internals are not inferred.",
        "sources": [STRUCTURED_OUTPUTS],
        "anchor": "doc_sdk_structured_output_schema_runtime",
        "relation": "integrates_with",
        "note": "Mounted on the existing schema-runtime anchor; records the language-specific option names and option object fields.",
        "attributes": {"area": "structured-output-option", "typescript_option": "outputFormat", "python_option": "output_format", "option_fields": ["type", "schema"]},
    },
    {
        "id": "doc_sdk_structured_output_tool_call_stream_contract",
        "class": "Tool",
        "label": "StructuredOutput tool call: injected schema-returning tool call and paired tool_result block",
        "summary": "Official structured-output stream contract: when outputFormat or output_format is set, the message stream carries an undeclared StructuredOutput tool call. Its tool_use input is the object produced for the schema; a matching tool_result reports success, or is_error when the object does not match. Applications should skip StructuredOutput when displaying or logging tool calls.",
        "sources": [STRUCTURED_OUTPUTS],
        "anchor": "doc_sdk_structured_output_schema_retry_error",
        "relation": "integrates_with",
        "note": "Hangs on the existing validation retry/error anchor; records the injected tool call and paired result block boundary.",
        "attributes": {"area": "structured-output-stream", "tool_name": "StructuredOutput", "result_block": "tool_result", "failure_flag": "is_error"},
    },
    {
        "id": "doc_sdk_structured_output_format_annotation_not_enforced",
        "class": "SecurityBoundary",
        "label": "JSON Schema format keyword accepted as annotation and not enforced by the SDK validator",
        "summary": "Official schema boundary: standard JSON Schema basic types, enum, const, required, nested objects and $ref definitions are supported; the format keyword such as email is accepted as an annotation and the SDK validator does not enforce it. This records validation scope, not the validator's internal schema parser.",
        "sources": [STRUCTURED_OUTPUTS],
        "anchor": "doc_sdk_structured_output_draft07_typed_parse",
        "relation": "constrained_by",
        "note": "Mounted on the draft-07 typed parse anchor; distinguishes supported schema constraints from non-enforced format annotations.",
        "attributes": {"area": "structured-output-schema-scope", "non_enforced_keyword": "format", "examples": ["email"]},
    },
    {
        "id": "doc_sdk_todo_creation_trigger_conditions",
        "class": "Capability",
        "label": "Todo creation conditions: multi-step work, provided lists, longer operations and explicit organization requests",
        "summary": "Official todo-tracking behavior: in a session with task-tracking tools, Claude creates todos for most multi-step work, user-provided lists with multiple items, longer operations that benefit from progress tracking, and explicit requests to organize todos; very short or single-step requests may skip todos. This records when the tracker is used, not a guaranteed todo for every turn.",
        "sources": [TODO_TRACKING],
        "anchor": "doc_sdk_todo_lifecycle_and_progress_watch",
        "relation": "exposes",
        "note": "Hangs on the lifecycle/progress anchor; creation conditions complement the existing pending, in_progress, completed and deleted status records.",
        "attributes": {"area": "todo-creation", "conditions": ["complex multi-step task", "user-provided multi-item list", "longer progress-tracking operation", "explicit todo-organization request"], "exceptions": ["very short or single-step requests"]},
    },
    {
        "id": "doc_sdk_todo_active_form_progress_label",
        "class": "Tool",
        "label": "Todo activeForm: optional in-progress display label carried by task tracker state",
        "summary": "Official tracker state: a tracked task may carry subject, optional activeForm and status. The real-time progress view uses activeForm when a task is in_progress and activeForm exists; otherwise it shows subject. This records the public tracker field and display-selection boundary.",
        "sources": [TODO_TRACKING],
        "anchor": "tool_task_update",
        "relation": "integrates_with",
        "note": "Mounted on TaskUpdate anchor; activeForm is a display label rather than a separate lifecycle status.",
        "attributes": {"area": "todo-tracker-state", "fields": ["subject", "activeForm", "status"], "display_rule": "activeForm when in_progress and present; otherwise subject"},
    },
    {
        "id": "doc_sdk_task_notification_message_stream_type",
        "class": "AgentSDK",
        "label": "Task notification message: SDKTaskNotificationMessage / TaskNotificationMessage task-system stream type",
        "summary": "Official SDK stream type: task system messages are surfaced as SDKTaskNotificationMessage in TypeScript or TaskNotificationMessage in Python. This entry records the public message-type boundary for task notifications; message routing and internal notification queue implementation are not modeled.",
        "sources": [TODO_TRACKING],
        "anchor": "tool_task_create",
        "relation": "integrates_with",
        "note": "Hangs on TaskCreate anchor as the companion notification message type for task-tracking streams.",
        "attributes": {"area": "task-notification-message", "typescript_type": "SDKTaskNotificationMessage", "python_type": "TaskNotificationMessage"},
    },
    {
        "id": "doc_tool_search_registered_tool_scope_mcp_and_custom",
        "class": "Capability",
        "label": "Tool search applies to every registered tool, including remote MCP servers and custom SDK MCP servers",
        "summary": "Official tool-search scope: search applies to all registered tools, whether they come from remote MCP servers or custom SDK MCP servers. The auto threshold counts every deferrable tool definition that tool search can withhold. This records the public coverage boundary; tool discovery scoring internals are not inferred.",
        "sources": [TOOL_SEARCH],
        "anchor": "doc_tool_search_catalog_context_budget",
        "relation": "integrates_with",
        "note": "Mounted on the catalog context-budget anchor; records remote MCP and custom SDK MCP inclusion in the registered-tool set.",
        "attributes": {"area": "tool-search-scope", "tool_sources": ["remote MCP servers", "custom SDK MCP servers"]},
    },
    {
        "id": "doc_tool_search_catalog_size_limit",
        "class": "SecurityBoundary",
        "label": "Tool search catalog maximum: 10,000 tools; default search returns up to five relevant results",
        "summary": "Official tool-search limits: the tool catalog supports a maximum of 10,000 tools, and each search returns up to the five most relevant tools by default. This entry records public catalog-size and result-count boundaries, not ranking model internals.",
        "sources": [TOOL_SEARCH],
        "anchor": "doc_tool_search_model_support_and_platform_defaults",
        "relation": "constrained_by",
        "note": "Hangs on the model-support/defaults anchor; complements the existing platform and beta-header availability boundary.",
        "attributes": {"area": "tool-search-limits", "max_catalog_tools": 10000, "default_max_results": 5},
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
            "license_status": "official-public-docs-derived",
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
