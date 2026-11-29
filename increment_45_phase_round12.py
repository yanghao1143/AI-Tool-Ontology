#!/usr/bin/env python3
"""45-minute phase round 12: add verified OpenTelemetry documentation entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
OBS = "https://code.claude.com/docs/en/observability.md"
ENV = "https://code.claude.com/docs/en/env-vars.md"
SETTINGS = "https://code.claude.com/docs/en/settings-reference.md"

NEW = [
    {
        "id": "otel_metrics_exporter_var",
        "class": "Capability",
        "label": "`OTEL_METRICS_EXPORTER`: OpenTelemetry metrics signal exporter selector",
        "license_status": "official-public-docs-derived",
        "summary": "Official observability documentation: OTEL_METRICS_EXPORTER selects the exporter for token, cost, session, line-of-code and tool-decision counters. Metrics are one of the three independent OTel signals; this entry records exporter selection, not exporter implementation or a hosted backend.",
        "sources": [OBS, ENV],
        "attributes": {"signal": "metrics", "documented_exporter_values": "otlp; exporter backend implementation remains outside this ontology"},
    },
    {
        "id": "otel_logs_exporter_var",
        "class": "Capability",
        "label": "`OTEL_LOGS_EXPORTER`: OpenTelemetry log-event exporter selector",
        "license_status": "official-public-docs-derived",
        "summary": "Official observability documentation: OTEL_LOGS_EXPORTER selects the exporter for structured prompt, API request, API error and tool-result log events. It applies to the log-event signal separately from traces and metrics.",
        "sources": [OBS, ENV],
        "attributes": {"signal": "log events", "exporter_boundary": "selector only; exporter destination and processing are documented by OpenTelemetry outside this ontology"},
    },
    {
        "id": "otel_traces_exporter_var",
        "class": "Capability",
        "label": "`OTEL_TRACES_EXPORTER`: OpenTelemetry trace-span exporter selector",
        "license_status": "official-public-docs-derived",
        "summary": "Official observability documentation: OTEL_TRACES_EXPORTER selects the exporter for interaction, model-request, tool-call and hook spans. Enhanced trace spans also require CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1; this entry does not model beta span internals beyond the public documentation boundary.",
        "sources": [OBS],
        "attributes": {"signal": "traces", "beta_prerequisite": "CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1"},
    },
    {
        "id": "otel_exporter_otlp_endpoint_var",
        "class": "Capability",
        "label": "`OTEL_EXPORTER_OTLP_ENDPOINT`: OTLP collector endpoint for telemetry export",
        "license_status": "official-public-docs-derived",
        "summary": "Official environment-vars documentation: OTEL_EXPORTER_OTLP_ENDPOINT sets the collector address contacted by the standard OpenTelemetry exporter configuration. It records the public endpoint-configuration variable, not network credentials or backend deployment details.",
        "sources": [ENV, OBS],
        "attributes": {"transport_family": "OTLP", "boundary": "configuration variable only; credentials and collector deployment are outside the ontology"},
    },
    {
        "id": "otel_exporter_otlp_protocol_var",
        "class": "Capability",
        "label": "`OTEL_EXPORTER_OTLP_PROTOCOL`: OTLP exporter protocol configuration",
        "license_status": "official-public-docs-derived",
        "summary": "Official observability documentation example: OTEL_EXPORTER_OTLP_PROTOCOL configures the standard OTLP transport protocol; the documented example uses http/protobuf. This entry records the configuration surface, not the serializer implementation.",
        "sources": [OBS, ENV],
        "attributes": {"documented_example_protocol": "http/protobuf", "boundary": "protocol configuration variable only"},
    },
    {
        "id": "otel_exporter_otlp_headers_var",
        "class": "PermissionBoundary",
        "label": "`OTEL_EXPORTER_OTLP_HEADERS`: OTLP exporter request headers and credential-masking boundary",
        "license_status": "official-public-docs-derived",
        "summary": "Official observability documentation: OTEL_EXPORTER_OTLP_HEADERS supplies request headers for the OTLP exporter; the example Authorization bearer value must remain confidential. This ontology records the header-configuration boundary only and does not store token values, endpoint credentials or collected telemetry bodies.",
        "sources": [OBS, ENV],
        "attributes": {"secret_boundary": "header credential values are not recorded; documentation example uses Authorization=Bearer <token>"},
    },
    {
        "id": "otel_metrics_include_session_id_var",
        "class": "Capability",
        "label": "`OTEL_METRICS_INCLUDE_SESSION_ID`: session ID inclusion in metric and event attributes",
        "license_status": "official-public-docs-derived",
        "summary": "Official observability and environment-vars documentation: set OTEL_METRICS_INCLUDE_SESSION_ID to false to omit the session ID from metric and event attributes; the session ID is included by default. This controls attribution metadata, not prompt or tool content.",
        "sources": [OBS, ENV],
        "attributes": {"default": "included", "opt_out_value": "false", "attribute_scope": ["metric labels", "event attributes"]},
    },
    {
        "id": "otel_metrics_include_resource_attributes_var",
        "class": "Capability",
        "label": "`OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES`: resource-attribute labels on metric datapoints",
        "license_status": "official-public-docs-derived",
        "summary": "Official environment-vars documentation: since v2.1.161 Claude Code attaches OTEL_RESOURCE_ATTRIBUTES keys to metric datapoint labels; set OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES to false to exclude them. Default inclusion applies to metric labels only.",
        "sources": [ENV],
        "attributes": {"version_note": "v2.1.161+", "default": "included", "opt_out_value": "false"},
    },
    {
        "id": "otel_log_user_prompts_var",
        "class": "PermissionBoundary",
        "label": "`OTEL_LOG_USER_PROMPTS=1`: opt-in prompt-text telemetry content gate",
        "license_status": "official-public-docs-derived",
        "summary": "Official observability documentation: OTEL_LOG_USER_PROMPTS=1 adds prompt text to claude_code.user_prompt events and the claude_code.interaction span. Leave it unset unless the observability pipeline is approved to store agent-handled prompt content.",
        "sources": [OBS, SETTINGS],
        "attributes": {"opt_in_value": "1", "content_recorded": "user prompt text", "approval_boundary": "content logging requires approved observability pipeline"},
    },
    {
        "id": "otel_log_tool_details_var",
        "class": "PermissionBoundary",
        "label": "`OTEL_LOG_TOOL_DETAILS=1`: tool arguments, actor names and classifier-category telemetry gate",
        "license_status": "official-public-docs-derived",
        "summary": "Official observability documentation: OTEL_LOG_TOOL_DETAILS=1 records tool input arguments such as file paths, shell commands and search patterns on tool_result events, plus agent, skill, plugin and MCP server names on cost/token metrics and the auto-mode classifier category on tool_decision events. It is a separate content gate from tool-output content.",
        "sources": [OBS, SETTINGS],
        "attributes": {"opt_in_value": "1", "recorded_details": ["file paths", "shell commands", "search patterns", "agent/skill/plugin/MCP server names", "classifier_category"]},
    },
    {
        "id": "otel_log_raw_api_bodies_var",
        "class": "PermissionBoundary",
        "label": "`OTEL_LOG_RAW_API_BODIES`: full Messages API request and response body telemetry gate",
        "license_status": "official-public-docs-derived",
        "summary": "Official observability documentation: OTEL_LOG_RAW_API_BODIES records full Anthropic Messages API request and response JSON as api_request_body and api_response_body log events. Inline bodies are truncated by default; file:<dir> keeps untruncated bodies on disk with a body_ref path. Bodies may include conversation history; extended-thinking content is redacted. Enabling it implies consent to what the preceding prompt, tool-detail and tool-content gates would reveal.",
        "sources": [OBS, SETTINGS],
        "attributes": {"event_names": ["claude_code.api_request_body", "claude_code.api_response_body"], "body_modes": ["inline truncated", "file:<dir> untruncated with body_ref"], "privacy_boundary": "conversation history and related content; extended-thinking content redacted"},
    },
]

LINKS = [
    ("otel_metrics_exporter_var", "depends_on", "doc_otel_signal_exporters", "Metrics exporter selector hangs on the existing independent-signals OTel anchor."),
    ("otel_logs_exporter_var", "depends_on", "doc_otel_signal_exporters", "Log-event exporter selector hangs on the existing independent-signals OTel anchor."),
    ("otel_traces_exporter_var", "depends_on", "doc_otel_signal_exporters", "Trace exporter selector hangs on the existing independent-signals OTel anchor."),
    ("otel_exporter_otlp_endpoint_var", "connects_via", "doc_otel_w3c_trace_context_propagation", "OTLP endpoint configuration sits alongside the existing W3C trace-context channel anchor; endpoint and context propagation remain distinct."),
    ("otel_exporter_otlp_headers_var", "constrained_by", "doc_sdk_otel_trace_link_enduser_and_export_control", "Header credential boundary hangs on the existing SDK export-control anchor."),
    ("otel_metrics_include_session_id_var", "integrates_with", "doc_otel_service_name_and_resource_attributes", "Session-ID attribution metadata hangs on the existing resource-tagging OTel anchor."),
    ("otel_metrics_include_resource_attributes_var", "integrates_with", "doc_otel_service_name_and_resource_attributes", "Resource-attribute metric labels hang on the existing resource-tagging OTel anchor."),
    ("otel_log_user_prompts_var", "constrained_by", "doc_sdk_otel_trace_link_enduser_and_export_control", "Prompt-content gate hangs on the existing export-control anchor."),
    ("otel_log_tool_details_var", "constrained_by", "doc_sdk_otel_trace_link_enduser_and_export_control", "Tool-detail gate hangs on the existing export-control anchor."),
    ("otel_log_raw_api_bodies_var", "constrained_by", "doc_sdk_otel_trace_link_enduser_and_export_control", "Raw API-body gate hangs on the existing export-control anchor."),
]

RELATION_LABELS = {
    "depends_on": "依赖",
    "connects_via": "经由协议连通",
    "integrates_with": "集成关联",
    "constrained_by": "受边界约束",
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
