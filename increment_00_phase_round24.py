#!/usr/bin/env python3
"""0-minute phase round 24: add verified uncovered official settings-reference entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC_SETTINGS = "https://code.claude.com/docs/en/settings-reference"

NEW = [
    {
        "id": "doc_setting_output_style_key",
        "class": "Capability",
        "label": "outputStyle setting selects a built-in or custom output style by name",
        "summary": "Official settings-reference: outputStyle names a saved output style that changes Claude's role, tone and response format. An unset value uses the default style; changing the key during a session applies the new style from the next message, and prompt-cache behavior follows the documented output-style change boundary.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_output_style_role_tone_format",
        "relation": "integrates_with",
        "note": "Settings key hangs on the existing output-style role/tone/format capability.",
        "attributes": {"setting_key": "outputStyle", "type": "string", "default": "unset", "scope": "Any file"},
    },
    {
        "id": "doc_setting_show_thinking_summaries",
        "class": "Capability",
        "label": "showThinkingSummaries exposes full extended-thinking summaries when expanded",
        "summary": "Official settings-reference: showThinkingSummaries controls whether interactive sessions show full extended-thinking summaries after Ctrl+O expansion. When unset or false, the Anthropic API redacts thinking blocks and Claude Code displays a collapsed stub; this records the display/redaction boundary, not model internals.",
        "sources": [DOC_SETTINGS],
        "anchor": "setting_always_thinking_enabled",
        "relation": "integrates_with",
        "note": "Thinking-summary display setting hangs on the existing extended-thinking setting anchor.",
        "attributes": {"setting_key": "showThinkingSummaries", "type": "Boolean", "default": False, "scope": "Any file"},
    },
    {
        "id": "doc_setting_switch_models_on_flag",
        "class": "PermissionMode",
        "label": "switchModelsOnFlag chooses automatic fallback versus pausing after a flagged request",
        "summary": "Official settings-reference: when a safety classifier flags a request, true switches to the fallback model and continues; false pauses an interactive session so the user can switch or edit the prompt. In a context without a dialog, such as a -p run, the flagged request ends as an error.",
        "sources": [DOC_SETTINGS],
        "anchor": "set_fallback_model",
        "relation": "depends_on",
        "note": "Flag-triggered model-switch policy hangs on the existing fallback-model anchor.",
        "attributes": {"setting_key": "switchModelsOnFlag", "type": "Boolean", "scope": "Any file"},
    },
    {
        "id": "doc_setting_ultracode_session_start",
        "class": "Capability",
        "label": "ultracode starts sessions with workflow-first planning when supported",
        "summary": "Official settings-reference: ultracode turns on workflow-first planning for a substantive task instead of waiting for a request. Planning occurs only when dynamic workflows are enabled and the model supports xhigh effort; the setting does not change session effort level, and Claude Code reads but never writes this key. Per-session /effort ultracode or --effort ultracode overrides it for one session.",
        "sources": [DOC_SETTINGS],
        "anchor": "feat_keybindings_effort",
        "relation": "integrates_with",
        "note": "Session-start ultracode setting hangs on the existing effort/ultracode keybinding anchor.",
        "attributes": {"setting_key": "ultracode", "type": "Boolean", "default": "unset", "scope": "Any file"},
    },
    {
        "id": "doc_setting_allow_managed_hooks_only",
        "class": "PermissionBoundary",
        "label": "allowManagedHooksOnly restricts hook execution to organization-deployed hooks",
        "summary": "Official settings-reference: true runs only managed hooks, Agent SDK hooks, and hooks from plugins force-enabled by managed enabledPlugins. false lets hooks from every settings scope and plugin run. This is a managed-scope hook execution boundary; force-enabled plugin hook matching uses the full plugin@marketplace ID.",
        "sources": [DOC_SETTINGS],
        "anchor": "hook_lifecycle",
        "relation": "constrained_by",
        "note": "Managed-only hook policy hangs on the existing hooks lifecycle anchor.",
        "attributes": {"setting_key": "allowManagedHooksOnly", "type": "Boolean", "scope": "Managed"},
    },
    {
        "id": "doc_setting_strict_known_marketplaces",
        "class": "PermissionBoundary",
        "label": "strictKnownMarketplaces allowlists marketplace sources for add, install and update",
        "summary": "Official settings-reference: the managed array restricts which marketplace sources can be added and used. The policy is enforced on marketplace add and on plugin install, update, refresh and auto-update before network or filesystem operations; an empty array locks every source including the official Anthropic marketplace. This entry records the policy gate only, not marketplace registration.",
        "sources": [DOC_SETTINGS],
        "anchor": "plugin_marketplace",
        "relation": "constrained_by",
        "note": "Marketplace source allowlist hangs on the existing plugin marketplace anchor.",
        "attributes": {"setting_key": "strictKnownMarketplaces", "type": "array of marketplace source objects", "scope": "Managed"},
    },
    {
        "id": "doc_setting_enabled_plugins",
        "class": "Plugin",
        "label": "enabledPlugins maps plugin@marketplace names to per-scope on/off booleans",
        "summary": "Official settings-reference: enabledPlugins turns individual plugins on or off, keyed by plugin-name@marketplace-name. A plugin with no entry at any scope follows its manifest defaultEnabled value; the /plugin or claude plugin enable command writes this key when a user changes the setting.",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_plugin_skill",
        "relation": "integrates_with",
        "note": "Per-plugin enablement map hangs on the existing Skill/Plugin retrieval and execution anchor.",
        "attributes": {"setting_key": "enabledPlugins", "type": "object mapping plugin@marketplace to Boolean", "scope": "Any file"},
    },
    {
        "id": "doc_setting_extra_known_marketplaces",
        "class": "Plugin",
        "label": "extraKnownMarketplaces pre-registers additional marketplace sources by name",
        "summary": "Official settings-reference: this object registers additional marketplaces so repository users or every managed-settings recipient receive the marketplace without manually adding it. Claude Code registers unknown marketplaces; whether an enabledPlugins-named plugin installs still depends on the plugin source and settings file. Repository entries are honored only after workspace trust acceptance.",
        "sources": [DOC_SETTINGS],
        "anchor": "plugin_marketplace",
        "relation": "integrates_with",
        "note": "Pre-registered marketplace configuration hangs on the existing plugin marketplace anchor.",
        "attributes": {"setting_key": "extraKnownMarketplaces", "type": "object mapping marketplace name to source and optional autoUpdate", "scope": "Any file"},
    },
    {
        "id": "doc_setting_prepend_plugins",
        "class": "Plugin",
        "label": "prependPlugins orders managed-plugin mods before every user-installed mod",
        "summary": "Official settings-reference: prependPlugins lists managed plugins whose mods run before every mod installed by the user, in the listed order. In managed settings, an id whose plugin does not count as the organization's plugin is skipped; an id present in both prependPlugins and appendPlugins is prepended. Project, local and --settings files are ignored for this key.",
        "sources": [DOC_SETTINGS],
        "anchor": "enabledPlugins" if False else "doc_setting_enabled_plugins",
        "relation": "integrates_with",
        "note": "Mod ordering list hangs on the existing per-plugin enablement configuration.",
        "attributes": {"setting_key": "prependPlugins", "type": "array of plugin-name@marketplace-name", "scope": "User or managed"},
    },
    {
        "id": "doc_setting_append_plugins",
        "class": "Plugin",
        "label": "appendPlugins orders managed-plugin mods after every user-installed mod",
        "summary": "Official settings-reference: appendPlugins lists managed plugins whose mods run after every mod installed by the user, in listed order. A plugin id listed in both prependPlugins and appendPlugins is prepended; managed settings skip plugins that do not count as the organization's plugin. The key ignores project, local and --settings files.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_setting_enabled_plugins",
        "relation": "integrates_with",
        "note": "Secondary mod ordering list hangs on the existing per-plugin enablement configuration.",
        "attributes": {"setting_key": "appendPlugins", "type": "array of plugin-name@marketplace-name", "scope": "User or managed"},
    },
    {
        "id": "doc_setting_allowed_mcp_servers",
        "class": "PermissionBoundary",
        "label": "allowedMcpServers allowlists MCP servers regardless of where the server definition appears",
        "summary": "Official settings-reference: the MCP server allowlist blocks any server that does not match an entry, including plugin servers, servers passed with --mcp-config, and servers from claude.ai. Some managed or SDK in-process servers skip the allowlist; denylist entries still apply to those servers where documented. Entries match serverName, serverCommand exactly, or a wildcard serverUrl pattern.",
        "sources": [DOC_SETTINGS],
        "anchor": "mcp_server_scope",
        "relation": "constrained_by",
        "note": "MCP server allowlist hangs on the existing MCP registration-scope protocol anchor.",
        "attributes": {"setting_key": "allowedMcpServers", "type": "array of serverName, serverCommand or serverUrl match objects", "scope": "Any file"},
    },
    {
        "id": "doc_setting_disable_direct_mcp_skills",
        "class": "PermissionBoundary",
        "label": "disableDirectMcpSkills turns organization MCP-server skills on or off outside connectors",
        "summary": "Official settings-reference: this managed key controls skills from MCP servers other than claude.ai connectors; connectors use the Owner's Organization settings > Connectors Skills over MCP switch. true hides and loads no direct MCP skills while servers keep their tools; false allows them on eligible Team and Enterprise plans. MCP-server skills require Claude Code v2.1.331 or later.",
        "sources": [DOC_SETTINGS],
        "anchor": "skill_mcp_server_publish",
        "relation": "constrained_by",
        "note": "Direct MCP skill policy hangs on the existing MCP-server skill entry.",
        "attributes": {"setting_key": "disableDirectMcpSkills", "type": "Boolean", "scope": "Managed", "minimum_version": "2.1.331"},
    },
    {
        "id": "doc_setting_disable_remote_control",
        "class": "PermissionBoundary",
        "label": "disableRemoteControl refuses remote-control CLI, flag, auto-start and session toggle",
        "summary": "Official settings-reference: true makes Claude Code refuse claude remote-control, the --remote-control flag, auto-start and the in-session toggle; false leaves Remote Control available. The key may be placed in managed settings for per-device MDM enforcement; this records an availability boundary, not an authentication implementation.",
        "sources": [DOC_SETTINGS],
        "anchor": "chan_remote_control",
        "relation": "constrained_by",
        "note": "Remote Control availability policy hangs on the existing Remote Control product anchor.",
        "attributes": {"setting_key": "disableRemoteControl", "type": "Boolean", "default": False, "scope": "Any file"},
    },
    {
        "id": "doc_setting_agent_push_notification_enabled",
        "class": "Capability",
        "label": "agentPushNotifEnabled permits Claude to send phone push notifications when it decides one matters",
        "summary": "Official settings-reference: true allows Claude to send a phone push notification when it decides one is worth sending, such as a long task finishing; false suppresses those notifications. A local session may send one while Remote Control is connected; the setting appears in /config as Push when Claude decides and falls back to the account-saved value or false.",
        "sources": [DOC_SETTINGS],
        "anchor": "chan_remote_control",
        "relation": "communicates_with",
        "note": "Push-notification preference hangs on the existing Remote Control/session channel anchor.",
        "attributes": {"setting_key": "agentPushNotifEnabled", "type": "Boolean", "scope": "Any file"},
    },
    {
        "id": "doc_setting_api_key_helper_command",
        "class": "SecurityBoundary",
        "label": "apiKeyHelper runs a shell command to produce rotating model-request credentials",
        "summary": "Official settings-reference: apiKeyHelper names a command run through the system shell (/bin/sh on macOS/Linux, cmd on Windows); its output is sent as both X-Api-Key and Authorization: Bearer for model requests. It targets dynamic or rotating credentials such as short-lived vault tokens. Credential values themselves are not stored as ontology facts.",
        "sources": [DOC_SETTINGS],
        "anchor": "set_allowed_providers",
        "relation": "depends_on",
        "note": "Credential helper boundary hangs on the existing managed provider policy anchor.",
        "attributes": {"setting_key": "apiKeyHelper", "type": "shell command line", "scope": "Any file", "headers": ["X-Api-Key", "Authorization: Bearer"]},
    },
    {
        "id": "doc_setting_otel_headers_helper_command",
        "class": "SecurityBoundary",
        "label": "otelHeadersHelper generates rotating OpenTelemetry export headers from a command",
        "summary": "Official settings-reference: otelHeadersHelper names an executable path or shell command that supplies headers for OpenTelemetry exports, intended for backends whose tokens rotate. Claude Code runs it at startup and periodically afterward; stdout must be a JSON object of string header values. The helper is separate from the model API key helper.",
        "sources": [DOC_SETTINGS],
        "anchor": "otel_exporter_otlp_headers_var",
        "relation": "depends_on",
        "note": "Telemetry header helper hangs on the existing OTLP header/credential-masking boundary.",
        "attributes": {"setting_key": "otelHeadersHelper", "type": "executable path or shell command", "scope": "Any file", "output": "JSON object of string header values"},
    },
    {
        "id": "doc_setting_disable_sideload_flags",
        "class": "PermissionBoundary",
        "label": "disableSideloadFlags rejects CLI flags that sideload plugins, agents or MCP servers for one run",
        "summary": "Official settings-reference: true rejects --plugin-dir, --plugin-url, --agents and --mcp-config at startup and exits with an error naming the rejected flags; in cloud sessions it instead starts and drops server-delivered --mcp-config entries except in-process SDK entries and a Claude Tag session's Slack tools. The managed policy complements strictKnownMarketplaces; CLI acceptance for SDK in-process servers remains documented.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_setting_strict_known_marketplaces",
        "relation": "constrained_by",
        "note": "Sideload-flag rejection policy hangs on the existing marketplace source allowlist.",
        "attributes": {"setting_key": "disableSideloadFlags", "type": "Boolean", "default": False, "scope": "Managed", "minimum_version": "2.1.193"},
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
