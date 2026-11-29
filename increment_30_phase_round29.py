#!/usr/bin/env python3
"""Phase 30 round 29: merge verified official Agent SDK, cloud, gateway and analytics concepts."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

SRC_STREAM = "https://code.claude.com/docs/en/agent-sdk/streaming-output.md"
SRC_INPUT = "https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode.md"
SRC_COST = "https://code.claude.com/docs/en/agent-sdk/cost-tracking.md"
SRC_CLOUD = "https://code.claude.com/docs/en/claude-code-on-the-web.md"
SRC_GATEWAY = "https://code.claude.com/docs/en/claude-apps-gateway-config.md"
SRC_ANALYTICS = "https://code.claude.com/docs/en/analytics.md"

instances = [
    {
        "id": "doc_sdk_stream_message_start_event",
        "class": "AgentSDK",
        "label": "StreamEvent message_start: start of a new SDK message",
        "license_status": "official-public-docs-derived",
        "summary": "The Agent SDK partial-message stream emits message_start when a new message begins. It is a raw API streaming event; the application receives StreamEvent before accumulating deltas itself.",
        "sources": [SRC_STREAM],
        "attributes": {"topic": "agent-sdk-streaming", "concept": "message_start event"},
    },
    {
        "id": "doc_sdk_stream_content_block_start_event",
        "class": "AgentSDK",
        "label": "StreamEvent content_block_start: start of a text or tool-use content block",
        "license_status": "official-public-docs-derived",
        "summary": "content_block_start marks the start of one content block, either a text block or a tool-use block, in the partial SDK message stream.",
        "sources": [SRC_STREAM],
        "attributes": {"topic": "agent-sdk-streaming", "concept": "content_block_start event"},
    },
    {
        "id": "doc_sdk_stream_content_block_delta_event",
        "class": "AgentSDK",
        "label": "StreamEvent content_block_delta: incremental content-block update",
        "license_status": "official-public-docs-derived",
        "summary": "content_block_delta carries an incremental update for the open content block; callers inspect the nested delta type to distinguish text chunks from tool-input chunks.",
        "sources": [SRC_STREAM],
        "attributes": {"topic": "agent-sdk-streaming", "concept": "content_block_delta event"},
    },
    {
        "id": "doc_sdk_stream_content_block_stop_event",
        "class": "AgentSDK",
        "label": "StreamEvent content_block_stop: end of a content block",
        "license_status": "official-public-docs-derived",
        "summary": "content_block_stop marks the end of the open content block. A completed AssistantMessage arrives before that block's stop event when partial messages are enabled.",
        "sources": [SRC_STREAM],
        "attributes": {"topic": "agent-sdk-streaming", "concept": "content_block_stop event"},
    },
    {
        "id": "doc_sdk_stream_message_delta_event",
        "class": "AgentSDK",
        "label": "StreamEvent message_delta: message-level stop reason and usage update",
        "license_status": "official-public-docs-derived",
        "summary": "message_delta carries message-level updates such as stop reason and usage. On a dropped connection or non-streaming fallback it may be absent, so callers must not wait for it on a cut message.",
        "sources": [SRC_STREAM],
        "attributes": {"topic": "agent-sdk-streaming", "concept": "message_delta event"},
    },
    {
        "id": "doc_sdk_stream_message_stop_event",
        "class": "AgentSDK",
        "label": "StreamEvent message_stop: end of the message",
        "license_status": "official-public-docs-derived",
        "summary": "message_stop marks the end of a message. If a stream is cut off mid-message, the SDK still delivers message_stop before the turn ends, but preceding block or delta events can be missing.",
        "sources": [SRC_STREAM],
        "attributes": {"topic": "agent-sdk-streaming", "concept": "message_stop event"},
    },
    {
        "id": "doc_sdk_stream_tool_input_json_delta_event",
        "class": "AgentSDK",
        "label": "StreamEvent content_block_delta input_json_delta: streaming tool-input JSON chunks",
        "license_status": "official-public-docs-derived",
        "summary": "Tool calls stream incrementally through content_block_delta with input_json_delta; the application accumulates the JSON input while tracking the tool that started in content_block_start.",
        "sources": [SRC_STREAM],
        "attributes": {"topic": "agent-sdk-streaming", "concept": "tool input_json_delta event"},
    },
    {
        "id": "doc_sdk_stream_cutoff_missing_delta_boundary",
        "class": "SecurityBoundary",
        "label": "Cut-off SDK stream may omit content_block_stop and message_delta before message_stop",
        "license_status": "official-public-docs-derived",
        "summary": "After an interrupted turn, dropped connection, or fallback to non-streaming, message_stop can arrive without content_block_stop or message_delta. An open tool-call block must then be treated as incomplete; do not block on the missing delta.",
        "sources": [SRC_STREAM],
        "attributes": {"topic": "agent-sdk-streaming", "boundary": "cut-off stream missing event handling"},
    },
    {
        "id": "doc_sdk_stream_event_subagent_exclusion_boundary",
        "class": "SecurityBoundary",
        "label": "StreamEvent token deltas exclude subagents; complete messages retain parent_tool_use_id",
        "license_status": "official-public-docs-derived",
        "summary": "Partial stream events are emitted for the main session only; token-level deltas from subagents are not forwarded. To attribute output to a subagent, use complete messages carrying parent_tool_use_id.",
        "sources": [SRC_STREAM],
        "attributes": {"topic": "agent-sdk-streaming", "boundary": "subagent stream event exclusion"},
    },
    {
        "id": "doc_sdk_single_shot_query_call_mode",
        "class": "AgentSDK",
        "label": "Single-shot query(): one prompt, one answer, then the call ends",
        "license_status": "official-public-docs-derived",
        "summary": "A single-shot call passes one prompt string to query() and ends after Claude answers. It fits one task such as a serverless function; follow-up work after the call ends starts a resumed session rather than reopening the same call.",
        "sources": [SRC_INPUT],
        "attributes": {"topic": "agent-sdk-session-mode", "concept": "single-shot call mode"},
    },
    {
        "id": "doc_sdk_streaming_input_session_mode",
        "class": "AgentSDK",
        "label": "Streaming input keeps an Agent SDK session open for multiple follow-up messages",
        "license_status": "official-public-docs-derived",
        "summary": "Streaming input holds the SDK session open so an application can send more than one message while it runs. It supports image attachments, interrupting a response, and switching model or permission mode mid-session.",
        "sources": [SRC_INPUT],
        "attributes": {"topic": "agent-sdk-session-mode", "concept": "streaming input session mode"},
    },
    {
        "id": "doc_sdk_user_message_object",
        "class": "AgentSDK",
        "label": "SDKUserMessage: TypeScript async-generator message object passed to query()",
        "license_status": "official-public-docs-derived",
        "summary": "The TypeScript SDK application yields SDKUserMessage objects from an async generator and passes that generator as query()'s prompt. The message object carries the user role, content, and optional parent_tool_use_id.",
        "sources": [SRC_INPUT],
        "attributes": {"topic": "agent-sdk-message", "concept": "SDKUserMessage"},
    },
    {
        "id": "doc_sdk_python_claude_sdk_client",
        "class": "AgentSDK",
        "label": "ClaudeSDKClient: Python Agent SDK client passed to client.query()",
        "license_status": "official-public-docs-derived",
        "summary": "The Python SDK opens a ClaudeSDKClient and sends each message through client.query(). Text messages use a string; image messages use an async generator yielding user-message dictionaries.",
        "sources": [SRC_INPUT],
        "attributes": {"topic": "agent-sdk-message", "concept": "ClaudeSDKClient"},
    },
    {
        "id": "doc_sdk_conversation_reset_message",
        "class": "AgentSDK",
        "label": "SDKConversationResetMessage / ConversationResetMessage detects SDK conversation resets",
        "license_status": "official-public-docs-derived",
        "summary": "The TypeScript SDK emits SDKConversationResetMessage and Python emits ConversationResetMessage at each reset. Before Python SDK v0.2.137 the iterator dropped this message, so resets had to be counted from the /clear turns the application sent.",
        "sources": [SRC_COST],
        "attributes": {"topic": "agent-sdk-usage", "concept": "conversation reset message"},
    },
    {
        "id": "doc_sdk_result_message_cumulative_estimate",
        "class": "AgentSDK",
        "label": "ResultMessage total_cost_usd and cumulative usage cover the query call and restored session spend",
        "license_status": "official-public-docs-derived",
        "summary": "The final ResultMessage carries total_cost_usd and cumulative usage. A call that resumes a session also counts the session's earlier spend; the result field is an estimate, not authoritative billing.",
        "sources": [SRC_COST],
        "attributes": {"topic": "agent-sdk-usage", "concept": "result message cumulative estimate"},
    },
    {
        "id": "doc_sdk_per_step_message_usage_dedup",
        "class": "AgentSDK",
        "label": "Deduplicate same-ID assistant messages before counting per-step token usage",
        "license_status": "official-public-docs-derived",
        "summary": "When multiple tools run in one turn, all assistant messages in that turn share the same ID. Per-step token usage must be deduplicated by message ID to avoid double-counting.",
        "sources": [SRC_COST],
        "attributes": {"topic": "agent-sdk-usage", "concept": "per-step usage deduplication"},
    },
    {
        "id": "doc_sdk_query_step_session_usage_scope",
        "class": "AgentSDK",
        "label": "Usage scope separates query() call, step request/response cycle and resumed session",
        "license_status": "official-public-docs-derived",
        "summary": "A query() call is one invocation; a step is one request/response cycle inside it; a session links query() calls through the resume option. Resumed results report the whole session's spend, not only that call's spend.",
        "sources": [SRC_COST],
        "attributes": {"topic": "agent-sdk-usage", "concept": "query/step/session scope"},
    },
    {
        "id": "doc_sdk_streaming_input_result_message_scope",
        "class": "AgentSDK",
        "label": "Streaming-input result usage covers that turn; cost fields carry the running call and restored session total",
        "license_status": "official-public-docs-derived",
        "summary": "In streaming input mode, result usage covers only that turn and the main agent loop, excluding subagents. total_cost_usd and modelUsage or Python model_usage carry the running total for the call plus restored session spend; read the latest result unless /clear, /reset, or /new reset totals.",
        "sources": [SRC_COST],
        "attributes": {"topic": "agent-sdk-usage", "concept": "streaming input result scope"},
    },
    {
        "id": "doc_sdk_cost_usd_client_estimate_boundary",
        "class": "SecurityBoundary",
        "label": "total_cost_usd / costUSD are client-side estimates, not authoritative billing data",
        "license_status": "official-public-docs-derived",
        "summary": "The SDK computes USD cost locally from a build-time price table, or from an active modelPricing table. Pricing changes, an unrecognized model, or billing rules the client cannot model can drift from actual charges; do not bill end users or make financial decisions from these fields.",
        "sources": [SRC_COST],
        "attributes": {"topic": "agent-sdk-usage", "boundary": "client-side cost estimate versus authoritative billing"},
    },
    {
        "id": "doc_sdk_data_residency_pricing_multiplier",
        "class": "AgentSDK",
        "label": "Data residency pricing multiplies eligible listed-token price by 1.1; per-request fees are excluded",
        "license_status": "official-public-docs-derived",
        "summary": "When a response usage reports inference_geo: \"us\", the SDK multiplies the listed price for that response's tokens by 1.1. Per-request fees such as web search are not multiplied; this requires TypeScript Agent SDK v0.3.239+ or Python Agent SDK v0.2.144+.",
        "sources": [SRC_COST],
        "attributes": {"topic": "agent-sdk-usage", "concept": "data residency pricing multiplier"},
    },
    {
        "id": "doc_cloud_web_setup_local_gh_token_transfer",
        "class": "Session",
        "label": "/web-setup sends the local gh CLI token to the Claude account for cloud GitHub access",
        "license_status": "official-public-docs-derived",
        "summary": "Running /web-setup in the terminal connects GitHub by sending the local gh CLI token to the Claude account. It covers repositories that token can access, independently of whether the Claude GitHub App is installed on the repository.",
        "sources": [SRC_CLOUD],
        "attributes": {"topic": "cloud-session-github", "concept": "/web-setup token transfer"},
    },
    {
        "id": "doc_cloud_github_proxy_credential_vm_boundary",
        "class": "SecurityBoundary",
        "label": "Cloud GitHub credentials stay encrypted server-side and are not placed in the session VM",
        "license_status": "official-public-docs-derived",
        "summary": "In Anthropic-hosted environments, GitHub credentials are encrypted on Anthropic servers and never enter a session VM. VM-side GitHub operations go through a GitHub proxy that attaches the credential on the server side.",
        "sources": [SRC_CLOUD],
        "attributes": {"topic": "cloud-session-github", "boundary": "credential isolation from cloud session VM"},
    },
    {
        "id": "doc_cloud_team_enterprise_quick_setup_toggle",
        "class": "Session",
        "label": "Team/Enterprise Quick Setup org toggle hides /web-setup, GitHub App prompt and environment form steps",
        "license_status": "official-public-docs-derived",
        "summary": "Quick Setup is an organization setting, off by default for Team and Enterprise. When enabled, members may connect GitHub with /web-setup, browser onboarding skips the Claude GitHub App install prompt, and onboarding creates the Default environment; an Owner toggles it in Organization settings > Claude Code.",
        "sources": [SRC_CLOUD],
        "attributes": {"topic": "cloud-session-onboarding", "concept": "Quick Setup organization toggle"},
    },
    {
        "id": "doc_gateway_required_listen_config",
        "class": "IntegrationArtifact",
        "label": "Gateway required listen block: bind address, public origin and optional TLS",
        "license_status": "official-public-docs-derived",
        "summary": "The listen block controls where the gateway serves: host binds by default to 0.0.0.0, port to 8080, and public_url is required unless host is loopback. TLS certificate and key paths are optional; trusted_proxies governs client-IP resolution for allowed frontends.",
        "sources": [SRC_GATEWAY],
        "attributes": {"topic": "claude-apps-gateway", "section": "listen"},
    },
    {
        "id": "doc_gateway_required_oidc_config",
        "class": "IntegrationArtifact",
        "label": "Gateway required OIDC block: issuer, OAuth client and optional email/group restrictions",
        "license_status": "official-public-docs-derived",
        "summary": "The oidc block connects the identity provider and decides who may sign in. issuer and client_id are required; client_secret is omitted only with private_key_jwt authentication. allowed_email_domains and allowed_groups restrict sign-in independently.",
        "sources": [SRC_GATEWAY],
        "attributes": {"topic": "claude-apps-gateway", "section": "oidc"},
    },
    {
        "id": "doc_gateway_required_session_config",
        "class": "IntegrationArtifact",
        "label": "Gateway required session block mints bearer tokens with secret and lifetime",
        "license_status": "official-public-docs-derived",
        "summary": "The session block defines the bearer tokens the gateway mints for session access, including the secret used to sign or verify them and their lifetime. This is a required gateway configuration section.",
        "sources": [SRC_GATEWAY],
        "attributes": {"topic": "claude-apps-gateway", "section": "session"},
    },
    {
        "id": "doc_gateway_required_postgres_store",
        "class": "IntegrationArtifact",
        "label": "Gateway required PostgreSQL store holds device grants and rate-limit counters",
        "license_status": "official-public-docs-derived",
        "summary": "The store section uses PostgreSQL to persist device grants and rate-limit counters across gateway restarts. It is one of the five required gateway.yaml sections.",
        "sources": [SRC_GATEWAY],
        "attributes": {"topic": "claude-apps-gateway", "section": "store"},
    },
    {
        "id": "doc_gateway_required_upstreams_config",
        "class": "IntegrationArtifact",
        "label": "Gateway required upstreams block selects the inference destination",
        "license_status": "official-public-docs-derived",
        "summary": "upstreams defines where inference goes: Anthropic, Amazon Bedrock, Claude Platform on AWS, Google Cloud Anthropic-managed models, Google Cloud Agent Platform, or Microsoft Foundry. It is a required gateway configuration section.",
        "sources": [SRC_GATEWAY],
        "attributes": {"topic": "claude-apps-gateway", "section": "upstreams"},
    },
    {
        "id": "doc_gateway_secret_env_file_expansion",
        "class": "IntegrationArtifact",
        "label": "Gateway gateway.yaml secrets use ${VAR} environment expansion or ${file:/path} contents",
        "license_status": "official-public-docs-derived",
        "summary": "Do not write client_secret, jwt_secret, or postgres_url directly into gateway.yaml. ${VAR} resolves an environment variable and fails at boot if undefined; ${file:/path} trims an absolute file's contents. A file reference must be the entire field value, not embedded in a longer string.",
        "sources": [SRC_GATEWAY],
        "attributes": {"topic": "claude-apps-gateway", "section": "secret expansion"},
    },
    {
        "id": "doc_gateway_optional_managed_settings_policy",
        "class": "IntegrationArtifact",
        "label": "Gateway optional managed section applies settings policies by IdP group",
        "license_status": "official-public-docs-derived",
        "summary": "The optional managed section supplies managed-settings policies keyed to identity-provider groups. It governs which hosted Claude Code settings reach a signed-in developer, not upstream model routing by itself.",
        "sources": [SRC_GATEWAY],
        "attributes": {"topic": "claude-apps-gateway", "section": "managed"},
    },
    {
        "id": "doc_gateway_optional_pricing_rate_multiplier",
        "class": "IntegrationArtifact",
        "label": "Gateway optional pricing section sets contracted rates and spend-meter multiplier",
        "license_status": "official-public-docs-derived",
        "summary": "The optional pricing section supplies contracted rates and a multiplier applied to the spend meter and to cost figures shown to developers. It configures gateway-facing pricing presentation; authoritative billing remains outside this local estimate.",
        "sources": [SRC_GATEWAY],
        "attributes": {"topic": "claude-apps-gateway", "section": "pricing"},
    },
    {
        "id": "doc_analytics_team_enterprise_dashboard",
        "class": "Capability",
        "label": "Team/Enterprise Claude Code dashboard: usage, contribution metrics, leaderboard and CSV export",
        "license_status": "official-public-docs-derived",
        "summary": "The claude.ai/analytics/claude-code dashboard for Team and Enterprise is viewed by admins and owners. It includes usage metrics, contribution metrics with GitHub integration, a usage leaderboard, and CSV data export for custom reporting.",
        "sources": [SRC_ANALYTICS],
        "attributes": {"topic": "usage-analytics", "audience": "Team and Enterprise"},
    },
    {
        "id": "doc_analytics_contribution_metrics_github_integration",
        "class": "Capability",
        "label": "Contribution metrics require Owner setup, GitHub App install and GitHub organization authorization",
        "license_status": "official-public-docs-derived",
        "summary": "Contribution metrics are public beta for Team and Enterprise and cover users inside the claude.ai organization only. A Claude Owner enables analytics and a GitHub admin installs the GitHub app; contribution coverage applies to github.com repositories, while GitHub Enterprise Server shows usage metrics only.",
        "sources": [SRC_ANALYTICS],
        "attributes": {"topic": "usage-analytics", "concept": "contribution metrics GitHub integration"},
    },
    {
        "id": "doc_analytics_suggestion_accept_rate_metric",
        "class": "Capability",
        "label": "Suggestion accept rate counts accepted Edit, Write and NotebookEdit tool usage",
        "license_status": "official-public-docs-derived",
        "summary": "The suggestion accept rate is the percentage of times users accept code-editing tool usage, including Edit, Write, and NotebookEdit tools. It is a dashboard adoption metric rather than a billing charge.",
        "sources": [SRC_ANALYTICS],
        "attributes": {"topic": "usage-analytics", "concept": "suggestion accept rate"},
    },
    {
        "id": "doc_analytics_zdr_contribution_metrics_boundary",
        "class": "SecurityBoundary",
        "label": "Zero Data Retention organizations see usage metrics only; contribution metrics are unavailable",
        "license_status": "official-public-docs-derived",
        "summary": "Contribution metrics are not available when an organization has Zero Data Retention enabled. The analytics dashboard still shows usage metrics; this boundary separates retained usage reporting from GitHub-assisted contribution attribution.",
        "sources": [SRC_ANALYTICS],
        "attributes": {"topic": "usage-analytics", "boundary": "ZDR contribution-metric exclusion"},
    },
    {
        "id": "doc_analytics_api_console_dashboard",
        "class": "Capability",
        "label": "API Console dashboard: UsageView access, usage and spend; GitHub contribution metrics absent",
        "license_status": "official-public-docs-derived",
        "summary": "API customers access platform.claude.com/claude-code with UsageView permission, held by Developer, Billing, Admin, Owner, and Primary Owner roles. The Console dashboard shows accepted lines, suggestion accept rate, active users, sessions and spend; contribution metrics with GitHub integration are not available for API customers.",
        "sources": [SRC_ANALYTICS],
        "attributes": {"topic": "usage-analytics", "audience": "Claude Console API customer"},
    },
]

relations = [
    ("class:AgentSDK", "instance_of", "doc_sdk_stream_message_start_event"),
    ("class:AgentSDK", "instance_of", "doc_sdk_stream_content_block_start_event"),
    ("class:AgentSDK", "instance_of", "doc_sdk_stream_content_block_delta_event"),
    ("class:AgentSDK", "instance_of", "doc_sdk_stream_content_block_stop_event"),
    ("class:AgentSDK", "instance_of", "doc_sdk_stream_message_delta_event"),
    ("class:AgentSDK", "instance_of", "doc_sdk_stream_message_stop_event"),
    ("class:AgentSDK", "instance_of", "doc_sdk_stream_tool_input_json_delta_event"),
    ("class:SecurityBoundary", "instance_of", "doc_sdk_stream_cutoff_missing_delta_boundary"),
    ("class:SecurityBoundary", "instance_of", "doc_sdk_stream_event_subagent_exclusion_boundary"),
    ("class:AgentSDK", "instance_of", "doc_sdk_single_shot_query_call_mode"),
    ("class:AgentSDK", "instance_of", "doc_sdk_streaming_input_session_mode"),
    ("class:AgentSDK", "instance_of", "doc_sdk_user_message_object"),
    ("class:AgentSDK", "instance_of", "doc_sdk_python_claude_sdk_client"),
    ("class:AgentSDK", "instance_of", "doc_sdk_conversation_reset_message"),
    ("class:AgentSDK", "instance_of", "doc_sdk_result_message_cumulative_estimate"),
    ("class:AgentSDK", "instance_of", "doc_sdk_per_step_message_usage_dedup"),
    ("class:AgentSDK", "instance_of", "doc_sdk_query_step_session_usage_scope"),
    ("class:AgentSDK", "instance_of", "doc_sdk_streaming_input_result_message_scope"),
    ("class:SecurityBoundary", "instance_of", "doc_sdk_cost_usd_client_estimate_boundary"),
    ("class:AgentSDK", "instance_of", "doc_sdk_data_residency_pricing_multiplier"),
    ("class:Session", "instance_of", "doc_cloud_web_setup_local_gh_token_transfer"),
    ("class:SecurityBoundary", "instance_of", "doc_cloud_github_proxy_credential_vm_boundary"),
    ("class:Session", "instance_of", "doc_cloud_team_enterprise_quick_setup_toggle"),
    ("class:IntegrationArtifact", "instance_of", "doc_gateway_required_listen_config"),
    ("class:IntegrationArtifact", "instance_of", "doc_gateway_required_oidc_config"),
    ("class:IntegrationArtifact", "instance_of", "doc_gateway_required_session_config"),
    ("class:IntegrationArtifact", "instance_of", "doc_gateway_required_postgres_store"),
    ("class:IntegrationArtifact", "instance_of", "doc_gateway_required_upstreams_config"),
    ("class:IntegrationArtifact", "instance_of", "doc_gateway_secret_env_file_expansion"),
    ("class:IntegrationArtifact", "instance_of", "doc_gateway_optional_managed_settings_policy"),
    ("class:IntegrationArtifact", "instance_of", "doc_gateway_optional_pricing_rate_multiplier"),
    ("class:Capability", "instance_of", "doc_analytics_team_enterprise_dashboard"),
    ("class:Capability", "instance_of", "doc_analytics_contribution_metrics_github_integration"),
    ("class:Capability", "instance_of", "doc_analytics_suggestion_accept_rate_metric"),
    ("class:SecurityBoundary", "instance_of", "doc_analytics_zdr_contribution_metrics_boundary"),
    ("class:Capability", "instance_of", "doc_analytics_api_console_dashboard"),
    # Business mounting edges to existing anchors.
    ("doc_sdk_stream_event_partial_messages", "integrates_with", "doc_sdk_stream_message_start_event"),
    ("doc_sdk_stream_event_partial_messages", "integrates_with", "doc_sdk_stream_content_block_start_event"),
    ("doc_sdk_stream_event_partial_messages", "integrates_with", "doc_sdk_stream_content_block_delta_event"),
    ("doc_sdk_stream_event_partial_messages", "integrates_with", "doc_sdk_stream_content_block_stop_event"),
    ("doc_sdk_stream_event_partial_messages", "integrates_with", "doc_sdk_stream_message_delta_event"),
    ("doc_sdk_stream_event_partial_messages", "integrates_with", "doc_sdk_stream_message_stop_event"),
    ("doc_sdk_stream_event_partial_messages", "integrates_with", "doc_sdk_stream_tool_input_json_delta_event"),
    ("doc_sdk_stream_event_partial_messages", "constrained_by", "doc_sdk_stream_cutoff_missing_delta_boundary"),
    ("doc_sdk_stream_event_partial_messages", "constrained_by", "doc_sdk_stream_event_subagent_exclusion_boundary"),
    ("sdk_cap_sessions", "integrates_with", "doc_sdk_single_shot_query_call_mode"),
    ("sdk_cap_sessions", "integrates_with", "doc_sdk_streaming_input_session_mode"),
    ("sdk_cap_sessions", "integrates_with", "doc_sdk_user_message_object"),
    ("sdk_cap_sessions", "integrates_with", "doc_sdk_python_claude_sdk_client"),
    ("doc_sdk_result_message_limit_subtype", "integrates_with", "doc_sdk_conversation_reset_message"),
    ("doc_sdk_result_message_limit_subtype", "integrates_with", "doc_sdk_result_message_cumulative_estimate"),
    ("sdk_cost_usage_track", "integrates_with", "doc_sdk_per_step_message_usage_dedup"),
    ("sdk_cost_usage_track", "integrates_with", "doc_sdk_query_step_session_usage_scope"),
    ("sdk_cost_usage_track", "integrates_with", "doc_sdk_streaming_input_result_message_scope"),
    ("sdk_cost_usage_track", "constrained_by", "doc_sdk_cost_usd_client_estimate_boundary"),
    ("sdk_cost_usage_track", "integrates_with", "doc_sdk_data_residency_pricing_multiplier"),
    ("glossary_cloud_session", "integrates_with", "doc_cloud_web_setup_local_gh_token_transfer"),
    ("glossary_cloud_session", "constrained_by", "doc_cloud_github_proxy_credential_vm_boundary"),
    ("glossary_cloud_session", "integrates_with", "doc_cloud_team_enterprise_quick_setup_toggle"),
    ("cli_cmd_gateway", "integrates_with", "doc_gateway_required_listen_config"),
    ("cli_cmd_gateway", "integrates_with", "doc_gateway_required_oidc_config"),
    ("cli_cmd_gateway", "integrates_with", "doc_gateway_required_session_config"),
    ("cli_cmd_gateway", "integrates_with", "doc_gateway_required_postgres_store"),
    ("cli_cmd_gateway", "integrates_with", "doc_gateway_required_upstreams_config"),
    ("cli_cmd_gateway", "integrates_with", "doc_gateway_secret_env_file_expansion"),
    ("cli_cmd_gateway", "integrates_with", "doc_gateway_optional_managed_settings_policy"),
    ("cli_cmd_gateway", "integrates_with", "doc_gateway_optional_pricing_rate_multiplier"),
    ("claude_code_cli", "integrates_with", "doc_analytics_team_enterprise_dashboard"),
    ("claude_code_cli", "integrates_with", "doc_analytics_contribution_metrics_github_integration"),
    ("claude_code_cli", "integrates_with", "doc_analytics_suggestion_accept_rate_metric"),
    ("claude_code_cli", "constrained_by", "doc_analytics_zdr_contribution_metrics_boundary"),
    ("claude_code_cli", "integrates_with", "doc_analytics_api_console_dashboard"),
]

labels = {item["id"]: item["label"] for item in instances}
notes = {
    "doc_sdk_stream_message_start_event": "SDK stream anchor: raw message_start event in the partial-message stream.",
    "doc_sdk_stream_content_block_start_event": "SDK stream anchor: content-block start event for text or tool use.",
    "doc_sdk_stream_content_block_delta_event": "SDK stream anchor: incremental content-block delta event.",
    "doc_sdk_stream_content_block_stop_event": "SDK stream anchor: content-block stop event.",
    "doc_sdk_stream_message_delta_event": "SDK stream anchor: message-level stop reason and usage delta.",
    "doc_sdk_stream_message_stop_event": "SDK stream anchor: final message-stop event.",
    "doc_sdk_stream_tool_input_json_delta_event": "SDK stream anchor: streaming tool-input JSON delta.",
    "doc_sdk_stream_cutoff_missing_delta_boundary": "Stream boundary: missing block stop or delta after a cut-off message.",
    "doc_sdk_stream_event_subagent_exclusion_boundary": "Stream boundary: subagent token deltas are not forwarded through main-session events.",
    "doc_sdk_single_shot_query_call_mode": "SDK session anchor: one-shot query invocation mode.",
    "doc_sdk_streaming_input_session_mode": "SDK session anchor: open session for follow-up streaming input.",
    "doc_sdk_user_message_object": "SDK message anchor: TypeScript SDKUserMessage object.",
    "doc_sdk_python_claude_sdk_client": "SDK message anchor: Python ClaudeSDKClient query entry point.",
    "doc_sdk_conversation_reset_message": "Result-message anchor: reset marker in TypeScript and Python streams.",
    "doc_sdk_result_message_cumulative_estimate": "Result-message anchor: cumulative call and restored-session cost estimate.",
    "doc_sdk_per_step_message_usage_dedup": "Usage anchor: same-ID assistant messages must be deduplicated before usage counting.",
    "doc_sdk_query_step_session_usage_scope": "Usage anchor: query call, step and session reporting scope.",
    "doc_sdk_streaming_input_result_message_scope": "Usage anchor: per-turn usage versus running streaming-input cost total.",
    "doc_sdk_cost_usd_client_estimate_boundary": "Cost boundary: local USD estimate is not authoritative billing data.",
    "doc_sdk_data_residency_pricing_multiplier": "Usage anchor: residency pricing multiplier and excluded per-request fees.",
    "doc_cloud_web_setup_local_gh_token_transfer": "Cloud session anchor: /web-setup GitHub CLI token connection.",
    "doc_cloud_github_proxy_credential_vm_boundary": "Cloud boundary: GitHub credentials remain server-side and outside the session VM.",
    "doc_cloud_team_enterprise_quick_setup_toggle": "Cloud onboarding anchor: organization Quick Setup toggle scope.",
    "doc_gateway_required_listen_config": "Gateway anchor: required listen network and TLS configuration.",
    "doc_gateway_required_oidc_config": "Gateway anchor: required OIDC identity-provider sign-in configuration.",
    "doc_gateway_required_session_config": "Gateway anchor: required bearer-token session configuration.",
    "doc_gateway_required_postgres_store": "Gateway anchor: required PostgreSQL grant and counter store.",
    "doc_gateway_required_upstreams_config": "Gateway anchor: required upstream inference destination configuration.",
    "doc_gateway_secret_env_file_expansion": "Gateway anchor: secret environment-variable or file expansion rules.",
    "doc_gateway_optional_managed_settings_policy": "Gateway anchor: optional IdP-group managed settings policy section.",
    "doc_gateway_optional_pricing_rate_multiplier": "Gateway anchor: optional contracted-rate and spend-meter pricing section.",
    "doc_analytics_team_enterprise_dashboard": "Product analytics anchor: Team/Enterprise dashboard capabilities.",
    "doc_analytics_contribution_metrics_github_integration": "Analytics anchor: contribution metrics setup and GitHub integration scope.",
    "doc_analytics_suggestion_accept_rate_metric": "Analytics anchor: accepted editing-tool usage metric definition.",
    "doc_analytics_zdr_contribution_metrics_boundary": "Analytics boundary: ZDR organizations exclude contribution metrics.",
    "doc_analytics_api_console_dashboard": "Analytics anchor: Console API customer dashboard access and metric scope.",
}


def main() -> None:
    disk = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    prev_inst = {item["id"]: item for item in disk.get("instances", [])}
    prev_rel = {
        (r["source_id"], r["relation"], r["target_id"]): r
        for r in disk.get("relations", []) if isinstance(r, dict)
    }

    added_instances = []
    for inst in instances:
        if inst["id"] in prev_inst:
            continue
        prev_inst[inst["id"]] = inst
        added_instances.append(inst)

    added_relations = []
    for source, relation, target in relations:
        key = (source, relation, target)
        if key in prev_rel:
            continue
        if source.startswith("class:"):
            source_label = source.removeprefix("class:")
            target_label = labels[target]
        else:
            source_label = prev_inst[source]["label"]
            target_label = labels[target]
        rel = {
            "source_id": source,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation,
            "target_id": target,
            "target_label": target_label,
            "channel_or_note": notes[target],
        }
        prev_rel[key] = rel
        added_relations.append(rel)

    disk["instances"] = list(prev_inst.values())
    disk["relations"] = list(prev_rel.values())
    ONTOLOGY.write_text(json.dumps(disk, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"added_instances={len(added_instances)} added_relations={len(added_relations)} "
        f"total_instances={len(disk['instances'])} total_relations={len(disk['relations'])}"
    )


if __name__ == "__main__":
    main()
