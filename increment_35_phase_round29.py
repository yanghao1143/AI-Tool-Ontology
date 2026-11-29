#!/usr/bin/env python3
"""35-minute phase round 29: add verified advisor, channel, artifact and agent-view entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
ADVISOR = "https://code.claude.com/docs/en/advisor"
CHANNELS_REF = "https://code.claude.com/docs/en/channels-reference"
ARTIFACTS = "https://code.claude.com/docs/en/artifacts"
AGENT_VIEW = "https://code.claude.com/docs/en/agent-view"

NEW = [
    {
        "id": "doc_advisor_consultation_decision_timing",
        "class": "Capability",
        "label": "Advisor consultation timing is model-driven; prompt can request a consultation",
        "license_status": "official-public-docs-derived",
        "summary": "Official advisor documentation: Claude decides when to call the advisor, typically before committing to an approach, when an error recurs, or before declaring a task complete. Timing is model-driven rather than rule-based; there is no setting to cap or force calls, but a prompt may ask to consult the advisor before continuing.",
        "sources": [ADVISOR],
        "attributes": {"decision_points": ["before committing to an approach", "recurring error", "before declaring task complete"], "boundary": "no setting caps or forces advisor calls"},
    },
    {
        "id": "doc_advisor_token_cost_billing_boundary",
        "class": "PermissionBoundary",
        "label": "Advisor tokens are billed at advisor-model rates; API and subscription boundaries differ",
        "license_status": "official-public-docs-derived",
        "summary": "Official advisor documentation: each advisor call reads the conversation and consumes advisor-model tokens in addition to main-model usage. API billing pays advisor input and output rates; subscription usage counts toward plan limits, except a Fable advisor bills usage credits where Fable usage does. Advisor calls occur at decision points rather than every turn, and usage appears in session totals.",
        "sources": [ADVISOR],
        "attributes": {"billing_modes": ["API billing", "subscription plan", "Fable usage credits"], "boundary": "advisor usage is separate from main-model token accounting"},
    },
    {
        "id": "doc_advisor_provider_gateway_main_model_requirements",
        "class": "SecurityBoundary",
        "label": "Advisor availability depends on supported provider, gateway forwarding and supported main model",
        "license_status": "official-public-docs-derived",
        "summary": "Official advisor documentation: the advisor requires the Anthropic API, Claude Platform on AWS, or Anthropic-managed Claude Models on Google Cloud; it is unavailable on Amazon Bedrock, Google Cloud Agent Platform, or Microsoft Foundry. AWS and Google Cloud managed paths require Claude Code v2.1.300 or later. Through an LLM gateway, availability depends on intact forwarding; an unsupported main model limits advisor use.",
        "sources": [ADVISOR],
        "attributes": {"minimum_version_managed_platform": "2.1.300", "unsupported_providers": ["Amazon Bedrock", "Google Cloud Agent Platform", "Microsoft Foundry"]},
    },
    {
        "id": "doc_channel_mcp_sdk_runtime_requirement",
        "class": "Protocol",
        "label": "Channel server requires MCP SDK and a Node.js-compatible runtime over stdio",
        "license_status": "official-public-docs-derived",
        "summary": "Official Channels reference: the hard requirement is the @modelcontextprotocol/sdk package and a Node.js-compatible runtime; Bun, Node and Deno work. A channel server must declare the claude/channel capability, emit notifications/claude/channel events, and connect over stdio transport.",
        "sources": [CHANNELS_REF],
        "attributes": {"runtimes": ["Bun", "Node", "Deno"], "transport": "stdio", "event": "notifications/claude/channel"},
    },
    {
        "id": "doc_channel_experimental_permission_capability_option",
        "class": "Capability",
        "label": "Channel permission relay is an optional experimental claude/channel/permission capability",
        "license_status": "official-public-docs-derived",
        "summary": "Official Channels reference: capabilities.experimental['claude/channel'] is required and registers the notification listener. The optional claude/channel/permission object declares that the channel can receive permission relay requests; omit it or set false to opt out. Before v2.1.234, Claude Code treated false as declared.",
        "sources": [CHANNELS_REF],
        "attributes": {"experimental_key": "claude/channel/permission", "legacy_version_note": "before v2.1.234, false was treated as declared"},
    },
    {
        "id": "doc_channel_plugin_marketplace_allowlist_boundary",
        "class": "SecurityBoundary",
        "label": "Channel plugins shareable via marketplace remain outside the approved channel allowlist",
        "license_status": "official-public-docs-derived",
        "summary": "Official Channels reference: a channel can be wrapped as a plugin and installed through /plugin install, enabled per session with --channels plugin:<name>@<marketplace>. A self-published marketplace channel still needs the development-channel flag because it is not on the approved allowlist; the community marketplace is not allowlisted, and Team/Enterprise admins may add a plugin through allowedChannelPlugins.",
        "sources": [CHANNELS_REF],
        "attributes": {"install_command": "/plugin install", "session_enable_flag": "--channels", "organization_setting": "allowedChannelPlugins"},
    },
    {
        "id": "doc_artifact_artifacts_list_command_keys",
        "class": "Surface",
        "label": "/artifacts lists owned and shared artifacts; Enter, o, c and d control open, copy and delete",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: /artifacts lists artifacts owned by the user and those shared with them; current-session artifacts appear first. Enter opens or attaches the artifact, o opens it in a browser, c copies its link, and d permanently deletes an owned artifact outside a cloud session after confirmation. The list reads the claude.ai account and survives a new session or /clear.",
        "sources": [ARTIFACTS],
        "attributes": {"keys": ["Enter", "o", "c", "d"], "data_source": "claude.ai account artifact list"},
    },
    {
        "id": "doc_artifact_publisher_identity_visibility_boundary",
        "class": "PermissionBoundary",
        "label": "Artifact publisher identity is visible to signed-in organization viewers; public unknown viewers see an unverified label",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: on an organization-shared artifact, the publisher's name appears in the title menu; on a public artifact it appears in the page header for signed-in viewers in the organization. A viewer opening a public link without signing in, or from outside the organization, sees the user-generated and unverified label instead of the publisher name.",
        "sources": [ARTIFACTS],
        "attributes": {"unauthenticated_label": "Content is user-generated and unverified.", "identity_scope": "signed-in organization viewer"},
    },
    {
        "id": "doc_artifact_shared_source_approval_boundary",
        "class": "PermissionBoundary",
        "label": "Reading a shared artifact page can require approval in cloud, public-org or bypass-permission cases",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: Claude can read a shared artifact from its URL or attach it through /artifacts and save the page source to a local file. The Artifact tool may ask approval when a cloud session has no network access at the None access level, or when reading another organization's public artifact; where approval cannot be asked, bypassPermissions behavior applies in addition to permission mode and rules.",
        "sources": [ARTIFACTS],
        "attributes": {"approval_triggers": ["cloud session None network access", "another organization public artifact"], "saved_artifact_copy": "full page source saved to local file"},
    },
    {
        "id": "doc_artifact_design_system_font_precedence_boundary",
        "class": "Capability",
        "label": "Artifact design system precedes built-in choices; prompt precedes both; only Google Fonts loads externally",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: a supplied design system has higher precedence than Claude's own visual choices, and the prompt has higher precedence than both. Artifact pages may load a typeface from Google Fonts, the one external font source; other typefaces are inlined as @font-face data URIs with a fallback stack so the page still renders if the font does not load.",
        "sources": [ARTIFACTS],
        "attributes": {"precedence": ["prompt", "design system", "built-in choices"], "external_font_source": "Google Fonts"},
    },
    {
        "id": "doc_artifact_template_account_plan_availability_boundary",
        "class": "PermissionBoundary",
        "label": "Account artifact templates work in Claude Code; Team and Enterprise templates may be disabled by policy",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: claude.ai account templates such as Claude Design and Claude Docs work from Claude Code, alongside Sheets, Whiteboards or Data templates when present. Using a template requires an artifacts-available session; on Team and Enterprise plans, an Owner may turn the template on or off at the organization level.",
        "sources": [ARTIFACTS],
        "attributes": {"examples": ["Claude Design", "Claude Docs"], "plan_policy": "Team and Enterprise template availability controlled by Owner policy"},
    },
    {
        "id": "doc_agent_view_row_summary_freshness_boundary",
        "class": "Capability",
        "label": "Agent-view row summary: Haiku-class model, fresh output updates at most every 15 seconds",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: each row's one-line summary uses a Haiku-class model to show what the session is doing, needs, or produced without opening the transcript. While working, row text updates at most once every 15 seconds from recent output without sending a model request; the model writes a fresh summary at turn end and periodically during a long turn.",
        "sources": [AGENT_VIEW],
        "attributes": {"summary_model_class": "Haiku-class", "freshness_interval_seconds": 15, "boundary": "active working row does not send a model request for the 15-second output update"},
    },
    {
        "id": "doc_agent_view_list_grouping_keyboard_actions",
        "class": "Surface",
        "label": "Agent-view grouping separates Ready for review; Ctrl+S, Ctrl+T, Ctrl+R, Shift arrows and Enter organize rows",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: sessions needing input appear above Working and Completed; Ready for review groups sessions with an open review PR or failing checks, while Completed collects finished, failed and stopped sessions. Ctrl+S groups by directory and persists; Ctrl+T pins a session and keeps its idle process running; Shift arrows reorder; Ctrl+R renames; Enter collapses a group unless a filter keeps every group expanded.",
        "sources": [AGENT_VIEW],
        "attributes": {"keys": ["Ctrl+S", "Ctrl+T", "Shift+Up", "Shift+Down", "Ctrl+R", "Enter"], "review_group": "Ready for review"},
    },
    {
        "id": "doc_agent_view_shell_id_logs_stop_commands",
        "class": "Tool",
        "label": "Background session short ID supports agents --cwd/--json, attach, logs and stop from shell",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: every background session has a short ID printed by claude --bg and used as its directory name under ~/.claude/jobs/. Shell commands include claude agents, claude agents --cwd <path>, claude agents --json, claude attach <id|name>, claude logs <id|name>, and claude stop <id>; claude kill is accepted as an alias.",
        "sources": [AGENT_VIEW],
        "attributes": {"job_directory": "~/.claude/jobs/", "stop_alias": "claude kill", "scripting_output": "claude agents --json session array"},
    },
    {
        "id": "doc_agent_view_configuration_flag_propagation_boundary",
        "class": "PermissionBoundary",
        "label": "Agent-view settings, source, add-dir and plugin-dir flags apply to the view and dispatched sessions",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: agent view accepts the same configuration flags as claude for settings, plugins, MCP servers and additional directories. --settings, --setting-sources and --plugin-dir apply to agent view itself and pass every configuration flag through to dispatched sessions, so a plugin or MCP server loaded this way is available to those sessions.",
        "sources": [AGENT_VIEW],
        "attributes": {"propagated_flags": ["--settings", "--setting-sources", "--add-dir", "--plugin-dir"], "scope": "agent view and dispatched background sessions"},
    },
    {
        "id": "doc_agent_view_preview_local_quota_worktree_limits",
        "class": "SecurityBoundary",
        "label": "Agent-view preview limits: subscription quota is shared; local sessions stop on shutdown; created worktrees delete with the session",
        "license_status": "official-public-docs-derived",
        "summary": "Official agent-view documentation: agent view remains research preview. Background sessions consume subscription usage like interactive sessions, so ten parallel agents use quota roughly ten times as fast as one. Sessions run locally, survive sleep but stop when the machine shuts down; Claude-created worktrees are deleted with the session in agent view, so commit changes before deleting such a session.",
        "sources": [AGENT_VIEW],
        "attributes": {"local_hosting": True, "quota_rule": "parallel background sessions share interactive session subscription quota", "worktree_boundary": "Claude-created agent-view worktrees are deleted with the session"},
    },
]

LINKS = [
    ("doc_advisor_consultation_decision_timing", "integrates_with", "doc_advisor_model_pairing", "Consultation timing hangs on the existing advisor model-pairing anchor."),
    ("doc_advisor_token_cost_billing_boundary", "constrained_by", "doc_advisor_toggle_prompt_cache", "Billing boundary groups with the existing advisor prompt-cache entry."),
    ("doc_advisor_provider_gateway_main_model_requirements", "constrained_by", "doc_advisor_advisor_model_source_precedence", "Provider and gateway requirement boundary groups with advisor source precedence."),
    ("doc_channel_mcp_sdk_runtime_requirement", "connects_via", "mcp_protocol", "The channel runtime requirement hangs on the existing MCP protocol anchor."),
    ("doc_channel_mcp_sdk_runtime_requirement", "integrates_with", "mcp_typescript_sdk", "The required SDK package groups with the existing MCP TypeScript SDK anchor."),
    ("doc_channel_experimental_permission_capability_option", "integrates_with", "doc_channel_two_way_reply_tool_capability", "Permission capability option groups with the existing channel reply capability."),
    ("doc_channel_experimental_permission_capability_option", "constrained_by", "doc_channel_inbound_sender_identity_gate", "Relay capability remains subject to the existing sender-identity gate."),
    ("doc_channel_plugin_marketplace_allowlist_boundary", "constrained_by", "doc_channel_inbound_sender_identity_gate", "Marketplace allowlist boundary groups with the existing channel security gate."),
    ("doc_artifact_artifacts_list_command_keys", "integrates_with", "doc_artifact_owner_gallery_and_session_picker", "List commands hang on the existing artifact gallery and picker anchor."),
    ("doc_artifact_publisher_identity_visibility_boundary", "constrained_by", "doc_artifact_viewer_editor_role_and_conflict_republish", "Publisher visibility boundary groups with the existing viewer/editor artifact boundary."),
    ("doc_artifact_shared_source_approval_boundary", "constrained_by", "doc_artifact_comment_auto_reply_permission_mode", "Shared-page approval boundary groups with the existing artifact permission-mode entry."),
    ("doc_artifact_design_system_font_precedence_boundary", "integrates_with", "doc_artifact_mcp_connector_live_data", "Visual precedence entry groups with the existing artifact live-data page capability."),
    ("doc_artifact_template_account_plan_availability_boundary", "constrained_by", "doc_artifact_provider_organization_policy_availability_boundary", "Template availability hangs on the existing artifact organization-policy boundary."),
    ("doc_agent_view_row_summary_freshness_boundary", "integrates_with", "doc_agent_view_row_summary", "Freshness rule extends the existing agent-view row-summary anchor."),
    ("doc_agent_view_list_grouping_keyboard_actions", "integrates_with", "doc_agent_view_filter_sessions", "Grouping and keyboard actions group with the existing session filter entry."),
    ("doc_agent_view_shell_id_logs_stop_commands", "integrates_with", "doc_agent_view_shell_dispatch", "Shell ID commands extend the existing agent-view shell dispatch anchor."),
    ("doc_agent_view_configuration_flag_propagation_boundary", "constrained_by", "doc_agent_view_launch_flags_carryover", "Flag propagation boundary hangs on the existing launch-flags carryover entry."),
    ("doc_agent_view_preview_local_quota_worktree_limits", "constrained_by", "doc_agent_view_state_storage_files", "Preview limits group with the existing agent-view session storage boundary."),
]

RELATION_LABELS = {
    "instance_of": "instance of",
    "depends_on": "依赖",
    "integrates_with": "集成关联",
    "constrained_by": "受边界约束",
    "exposes": "提供能力",
    "bundles": "捆绑",
    "connects_via": "经由协议连通",
    "delegates_to": "委派给",
}


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    ids = {item["id"] for item in instances}
    labels = {item["label"].lower() for item in instances}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
    targets = set(ids)

    for item in NEW:
        if item["id"] not in ids:
            missing = [key for key in ("id", "class", "label", "license_status", "summary", "sources", "attributes") if key not in item]
            if missing:
                raise SystemExit(f"{item['id']} missing fields: {missing}")
            if not item["sources"]:
                raise SystemExit(f"{item['id']} has no traceable source")
            instances.append(item)
            ids.add(item["id"])
            labels.add(item["label"].lower())
            targets.add(item["id"])

    added_instances = len(NEW)
    added_relations = 0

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
