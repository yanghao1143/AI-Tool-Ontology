#!/usr/bin/env python3
"""45-minute phase round 7: append verified official Agent SDK and changelog concepts.

Rules:
- Re-read latest JSON before writing; dedupe by ID, label and relation triple.
- Only official public documentation or changelog sources.
- Each new instance attaches to an existing anchor; no orphaned ABox record.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

CUSTOM_TOOLS = "https://code.claude.com/docs/en/agent-sdk/custom-tools.md"
SESSION_STORAGE = "https://code.claude.com/docs/en/agent-sdk/session-storage.md"
STRUCTURED_OUTPUTS = "https://code.claude.com/docs/en/agent-sdk/structured-outputs.md"
TODO_TRACKING = "https://code.claude.com/docs/en/agent-sdk/todo-tracking.md"
CHANGELOG = "https://code.claude.com/docs/en/changelog.md"

NEW = [
    {
        "id": "doc_sdk_custom_tool_definition_four_parts",
        "class": "Tool",
        "label": "Custom tool definition: name, description, input schema and validated handler",
        "license_status": "official-document-derived-entry",
        "summary": "Agent SDK custom-tools documentation: a tool helper registers a unique callable name, a description Claude reads when choosing a call, the accepted input schema, and an async handler that receives validated arguments. The handler result separates required content blocks from optional structuredContent and isError metadata.",
        "sources": [CUSTOM_TOOLS],
        "attributes": {"parts": ["name", "description", "input schema", "handler"], "result_fields": ["content", "structuredContent", "isError"]},
        "anchor": "doc_sdk_custom_tool_annotation_and_access_policy",
        "relation": "integrates_with",
        "note": "Definition structure anchored to existing SDK custom-tool policy entry.",
    },
    {
        "id": "doc_sdk_custom_tool_in_process_server",
        "class": "AgentSDK",
        "label": "SDK in-process MCP server wraps custom tools inside the host application",
        "license_status": "official-document-derived-entry",
        "summary": "Agent SDK custom-tools documentation: createSdkMcpServer / create_sdk_mcp_server bundles listed tools into a server that runs in-process with the host application rather than as a separate MCP process; the server is supplied through query options under mcpServers / mcp_servers.",
        "sources": [CUSTOM_TOOLS],
        "attributes": {"server_lifecycle": "in-process", "registration_option": "mcpServers / mcp_servers"},
        "anchor": "sdk_external_tools_mcp",
        "relation": "integrates_with",
        "note": "In-process server concept attached to existing SDK external-tool MCP capability.",
    },
    {
        "id": "doc_sdk_custom_tool_optional_schema_required_default",
        "class": "Capability",
        "label": "Optional schema parameter omitted from required; handler applies fallback default",
        "license_status": "official-document-derived-entry",
        "summary": "Agent SDK custom-tools documentation: a parameter is optional when the schema omits it from required; TypeScript marks the Zod field optional, while Python JSON Schema leaves the key out of required and reads it with args.get(). The handler itself applies the fallback default; absence in the schema does not create the runtime value.",
        "sources": [CUSTOM_TOOLS],
        "attributes": {"schema_rule": "omit parameter from required", "default_location": "handler"},
        "anchor": "doc_sdk_custom_tool_annotation_and_access_policy",
        "relation": "integrates_with",
        "note": "Optional-parameter boundary anchored to custom-tool entry.",
    },
    {
        "id": "doc_sdk_custom_tool_content_block_types",
        "class": "Tool",
        "label": "Tool result content array accepts text, image, audio, resource and resource_link blocks",
        "license_status": "official-document-derived-entry",
        "summary": "Agent SDK custom-tools documentation: the required content array may mix result block types text, image, audio, resource and resource_link. TypeScript saves audio to disk and returns a file-path text block; Python drops audio blocks and logs a warning. Resource links expose name, URI and description, with SDK language differences for structured link exposure.",
        "sources": [CUSTOM_TOOLS],
        "attributes": {"block_types": ["text", "image", "audio", "resource", "resource_link"]},
        "anchor": "doc_sdk_custom_tool_annotation_and_access_policy",
        "relation": "integrates_with",
        "note": "Result block boundary anchored to custom-tool entry.",
    },
    {
        "id": "doc_sdk_custom_tool_error_is_error_raw_exception",
        "class": "SecurityBoundary",
        "label": "Custom tool error: caught isError result versus uncaught raw exception continuation",
        "license_status": "official-document-derived-entry",
        "summary": "Agent SDK custom-tools documentation: the in-process MCP server catches an uncaught handler exception and returns the raw exception message as an error result; the agent loop continues. A handler that catches the failure and returns isError: true composes the message Claude reads, allowing added context. The error report determines wording, not whether the query fails.",
        "sources": [CUSTOM_TOOLS],
        "attributes": {"uncaught": "raw exception message in error result", "caught_isError": "application-composed failure message"},
        "anchor": "doc_sdk_custom_tool_annotation_and_access_policy",
        "relation": "constrained_by",
        "note": "Error-message boundary anchored to custom-tool policy entry.",
    },
    {
        "id": "doc_sdk_session_store_conformance_suite",
        "class": "AgentSDK",
        "label": "SessionStore adapter conformance suite checks append, load and optional method contract",
        "license_status": "official-document-derived-entry",
        "summary": "Session-storage documentation: both SDKs ship a conformance suite asserting the append, load and optional SessionStore method contract; optional-method tests skip when unimplemented. Python exposes run_session_store_conformance for a zero-argument factory returning a fresh isolated store; TypeScript copies the shared conformance test into the application suite.",
        "sources": [SESSION_STORAGE],
        "attributes": {"required_methods": ["append", "load"], "optional_methods": ["listSessions", "listSessionSummaries", "delete", "listSubkeys"]},
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Adapter validation anchored to external SessionStore interface.",
    },
    {
        "id": "doc_sdk_session_store_in_memory_development_adapter",
        "class": "AgentSDK",
        "label": "InMemorySessionStore development and testing transcript mirror",
        "license_status": "official-document-derived-entry",
        "summary": "Session-storage documentation: the SDK includes InMemorySessionStore for development and testing. A first query captures the session ID from its result message; a second query passes the same store with resume so the transcript loads from memory instead of the local filesystem.",
        "sources": [SESSION_STORAGE],
        "attributes": {"adapter_scope": "development and testing", "resume_input": "same store plus session resume"},
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "Built-in development adapter anchored to SessionStore interface.",
    },
    {
        "id": "doc_sdk_session_store_optional_delete_cascade",
        "class": "SecurityBoundary",
        "label": "SessionStore delete: main-key cascade to subkeys and summary; omission is append-only no-op",
        "license_status": "official-document-derived-entry",
        "summary": "Session-storage documentation: the optional delete method removes the main key, all subkeys for that session, and the summary entry so a deleted session disappears from listSessionSummaries. If delete is omitted, deletion is a no-op, which suits append-only backends; retention remains adapter-managed.",
        "sources": [SESSION_STORAGE],
        "attributes": {"cascade_targets": ["subkeys", "summary entry"], "omitted_behavior": "no-op append-only backend"},
        "anchor": "doc_sdk_session_store_adapter_retention_boundary",
        "relation": "constrained_by",
        "note": "Delete cascade boundary anchored to retention boundary entry.",
    },
    {
        "id": "doc_sdk_session_store_resume_temp_config_copy",
        "class": "Session",
        "label": "Store resume seeds temporary config directory; copied credentials and settings differ by SDK",
        "license_status": "official-document-derived-entry",
        "summary": "Session-storage documentation: when resume or continue runs against a store, the SDK writes the transcript into a temporary config directory, points CLAUDE_CONFIG_DIR there, and deletes it at run end. TypeScript copies credentials, .claude.json and user settings while stripping incompatible plugin/marketplace and env keys; Python copies credentials and .claude.json only, so settings-file apiKeyHelper authentication may fail on Python resume.",
        "sources": [SESSION_STORAGE],
        "attributes": {"temp_directory_cleanup": "deleted at run end", "typescript_copies": ["credentials", ".claude.json", "user settings.json"], "python_copies": ["credentials", ".claude.json"]},
        "anchor": "doc_sdk_session_store_dual_write_boundary",
        "relation": "integrates_with",
        "note": "Resume temporary-config behavior anchored to dual-write boundary.",
    },
    {
        "id": "doc_sdk_structured_output_draft07_typed_parse",
        "class": "AgentSDK",
        "label": "Structured output draft-07 schema validation and Zod/Pydantic typed parse",
        "license_status": "official-document-derived-entry",
        "summary": "Structured-outputs documentation: the SDK validates with JSON Schema draft-07; newer schema drafts are rejected. Zod output must target draft-7; Pydantic generates JSON Schema from the model. After structured_output arrives, TypeScript safeParse and Python model_validate produce the typed application object for UI, database or business logic.",
        "sources": [STRUCTURED_OUTPUTS],
        "attributes": {"schema_dialect": "JSON Schema draft-07", "typed_libraries": ["Zod", "Pydantic"]},
        "anchor": "doc_sdk_structured_output_schema_runtime",
        "relation": "integrates_with",
        "note": "Schema dialect and typed parsing anchored to structured-output runtime entry.",
    },
    {
        "id": "doc_sdk_todo_tool_use_result_created_task_id",
        "class": "Tool",
        "label": "TaskCreate assigned ID arrives in paired tool_use_result; tracker correlates by tool_use_id",
        "license_status": "official-document-derived-entry",
        "summary": "Todo-tracking documentation: the TaskCreate input does not carry the assigned task ID. The paired user message carries the structured tool output in tool_use_result; for TaskCreate that output contains task.id and subject. A progress tracker matches the tool_result block to its tool_use call by tool_use_id before reading the returned task ID.",
        "sources": [TODO_TRACKING],
        "attributes": {"output_field": "tool_use_result", "correlation_key": "tool_use_id", "created_id_field": "task.id"},
        "anchor": "doc_sdk_todo_lifecycle_and_progress_watch",
        "relation": "integrates_with",
        "note": "Task ID result correlation anchored to todo lifecycle/progress observation entry.",
    },
    {
        "id": "entry_2_1_332_mcp_server_skills_beta",
        "class": "PluginSkill",
        "label": "MCP server skills shown as `server:skill` in the `/` menu (beta)",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: skills supplied by MCP servers appear in the slash menu with the `server:skill` naming form; ordinary skills keep their names. This records the menu naming and beta status, not internal MCP skill transport implementation.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "status": "beta", "menu_pattern": "server:skill"},
        "anchor": "tool_plugin_skill",
        "relation": "integrates_with",
        "note": "MCP-sourced skill menu naming anchored to plugin/skill search group.",
    },
    {
        "id": "entry_2_1_332_model_footer_held_flagged_message",
        "class": "Capability",
        "label": "Flagged message on a different model keeps footer until `/model` selection",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: when a flagged message leaves the session on another model, a footer line remains while that condition persists until the user picks a model with /model. This records the persistent UI state and selection boundary; it does not record message contents.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "cleared_by": "/model selection"},
        "anchor": "feat_model_footer_different_model_flag",
        "relation": "integrates_with",
        "note": "Different-model message footer anchored to existing model-footer flag entry.",
    },
    {
        "id": "entry_2_1_332_auto_mode_missing_mode_managed_platforms",
        "class": "PermissionMode",
        "label": "Bedrock Mantle, Agent Platform and Foundry sessions start in auto mode without a set mode",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: terminal and VS Code sessions moved to Sonnet 5 or 5.5 on Bedrock Mantle, Google Cloud Agent Platform and Foundry start in auto mode when no mode is set; disableAutoMode set to disable stops this behavior. Records platform permission-mode default, not model weights or account credentials.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "platforms": ["Bedrock Mantle", "Google Cloud Agent Platform", "Foundry"], "setting": "disableAutoMode"},
        "anchor": "fix_auto_mode_bedrock_mantle_classifier_fallback",
        "relation": "integrates_with",
        "note": "Managed-platform auto-mode default anchored to existing Bedrock/Mantle auto-mode entry.",
    },
    {
        "id": "entry_2_1_332_unavailable_model_fallback_selection_rule",
        "class": "ModelService",
        "label": "Unavailable requested model falls back to an older available model; auto mode accepts only accepted models",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: `--model default` and a Default pick move to an older model when the requested model is unavailable instead of stopping with an error. In auto mode the fallback must remain within the model set auto mode accepts; the rule concerns selection, not authentication or deployment inventory.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "auto_mode_boundary": "fallback limited to auto-mode accepted models"},
        "anchor": "improve_bedrock_vertex_switch_older_available_model_same_tier",
        "relation": "integrates_with",
        "note": "Model fallback selection rule anchored to existing platform model-switch fallback entry.",
    },
    {
        "id": "entry_2_1_332_retired_model_step_down_warning",
        "class": "SecurityBoundary",
        "label": "Retired Foundry models stop step-downs above them; pinned retired model warns",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: Microsoft Foundry treats Claude Sonnet 4, Opus 4 and Opus 4.1 as retired, so model step-downs stop above those versions and a pin to a retired model warns. The entry records retirement status and selection boundary; it does not expose deployment credentials or internal model identifiers beyond public release names.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "platform": "Microsoft Foundry"},
        "anchor": "feat_gateway_bedrock_role",
        "relation": "constrained_by",
        "note": "Retired-model selection boundary anchored to gateway/platform model group.",
    },
    {
        "id": "entry_2_1_332_synthetic_midturn_relayed_message_flag",
        "class": "Channel",
        "label": "SDK and `claude -p` relayed mid-turn messages mark synthetic text with isSynthetic",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: where feature flags are not fetched (for example clouds or telemetry off), SDK and `claude -p` mid-turn messages count as the user's from Opus 4.8 onward; relayed text is marked `isSynthetic: true`. This distinguishes relayed application messages from ordinary user input in the message stream.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "flag": "isSynthetic", "affected_clients": ["Agent SDK", "claude -p"]},
        "anchor": "sdk_stream_response",
        "relation": "integrates_with",
        "note": "Mid-turn relayed-message flag anchored to SDK stream response entry.",
    },
    {
        "id": "entry_2_1_332_otel_tool_input_text_length_boundary",
        "class": "Capability",
        "label": "OTel tool_input records SendUserMessage/Cowork message text length unless response logging is enabled",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: OpenTelemetry tool_input normally shows only the length of text sent through SendUserMessage or the Cowork message tool; full response logging is controlled by OTEL_LOG_ASSISTANT_RESPONSES=1. This records a telemetry text-content boundary, not a request for credential handling.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "logging_env": "OTEL_LOG_ASSISTANT_RESPONSES=1"},
        "anchor": "feat_otel_prompt_text",
        "relation": "integrates_with",
        "note": "OTel input-length boundary anchored to existing prompt-text telemetry entry.",
    },
    {
        "id": "entry_2_1_332_desktop_ignores_sidecar_model_ids_boundary",
        "class": "PermissionBoundary",
        "label": "Desktop Code tab ignores non-Claude sidecar model IDs beside a gateway address",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: on Anthropic's API, the Desktop Code tab ignores default, side-request, alias and subagent model IDs from local settings that do not start with `claude` when they appear beside a gateway address. The entry records the settings-ignore boundary; it does not grant model access.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "ignored_id_rule": "non-`claude`-prefixed sidecar model IDs beside gateway"},
        "anchor": "entry_2_1_332_desktop_ignores_gateway_sidecar_model_ids",
        "relation": "constrained_by",
        "note": "Related desktop gateway setting boundary anchored to its existing changelog entry.",
    },
    {
        "id": "entry_2_1_332_feedback_draft_not_now_separate_rows",
        "class": "Tool",
        "label": "Terminal `/feedback` draft opens on Not now; separate rows send report alone or with transcript",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: terminal `/feedback` drafts open on Not now, with separate rows above to send the report alone or with the transcript. This records the feedback cancellation affordance and submission split; transcript contents remain outside the ontology.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "default": "Not now", "submission_rows": ["report alone", "report with transcript"]},
        "anchor": "tool_send_feedback",
        "relation": "integrates_with",
        "note": "Feedback draft state anchored to SendFeedback tool entry.",
    },
    {
        "id": "entry_2_1_332_plan_mode_unjudgeable_command_approval",
        "class": "PermissionMode",
        "label": "Plan mode asks approval instead of refusing when no auto-mode safety check can judge a command",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: in the desktop app Code tab and VS Code, plan mode asks for approval rather than refusing when no auto-mode safety check can judge a command, for plans entered from Manual or Accept Edits. This records approval-flow fallback; it does not classify individual shell commands.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "entry_modes": ["Manual", "Accept Edits"]},
        "anchor": "tool_enter_plan_mode",
        "relation": "integrates_with",
        "note": "Plan-mode approval fallback anchored to EnterPlanMode tool entry.",
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    existing_instances = {i["id"]: i for i in data["instances"]}
    existing_labels = {i["label"].lower() for i in data["instances"]}
    existing_relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    anchor_ids = set(existing_instances)

    added_instances = []
    added_relations = []

    for item in NEW:
        if item["id"] in existing_instances:
            continue
        if item["label"].lower() in existing_labels:
            continue
        if item["anchor"] not in anchor_ids:
            raise SystemExit(f"Missing anchor: {item['anchor']}")

        instance = {
            "id": item["id"],
            "class": item["class"],
            "label": item["label"],
            "license_status": item["license_status"],
            "summary": item["summary"],
            "sources": item["sources"],
            "attributes": item["attributes"],
        }
        data["instances"].append(instance)
        existing_instances[item["id"]] = instance
        added_instances.append(instance)

        triple = (item["id"], item["relation"], item["anchor"])
        if triple not in existing_relations:
            anchor = next(i for i in data["instances"] if i["id"] == item["anchor"])
            relation = {
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": item["relation"],
                "relation_label": item["relation"],
                "target_id": item["anchor"],
                "target_label": anchor["label"],
                "channel_or_note": item["note"],
            }
            data["relations"].append(relation)
            existing_relations.add(triple)
            added_relations.append(relation)

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(added_instances)} relations={len(added_relations)}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
