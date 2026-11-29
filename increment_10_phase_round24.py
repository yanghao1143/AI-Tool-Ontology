#!/usr/bin/env python3
"""10-minute phase round: add verified uncovered official settings-reference entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_SETTINGS = "https://code.claude.com/docs/en/settings-reference"
DOC_WORKFLOWS = "https://code.claude.com/docs/en/workflows"
DOC_CHROME = "https://code.claude.com/docs/en/chrome"
DOC_MCP = "https://code.claude.com/docs/en/mcp"

NEW = [
    {
        "id": "setting_policy_helper_executable",
        "class": "PermissionBoundary",
        "label": "policyHelper: startup executable derives managed session policy",
        "summary": "Official settings reference: policyHelper runs a deployed executable before the first prompt and treats its emitted output as this session's managed settings. It derives policy from device posture, identity, or a remote service instead of a static file; the object contains path, timeoutMs, and refreshIntervalMs. The helper runs only from macOS plist, Windows HKLM registry, or a managed settings file, and server-managed settings delivered at launch take precedence.",
        "sources": [DOC_SETTINGS],
        "anchor": "settings_managed_non_editable_source",
        "relation": "constrained_by",
        "note": "Policy helper hangs on the existing managed-settings deployment source anchor.",
        "attributes": {"fields": ["path", "timeoutMs", "refreshIntervalMs"], "scope": "Managed"},
    },
    {
        "id": "setting_http_hook_allowed_env_vars",
        "class": "SecurityBoundary",
        "label": "httpHookAllowedEnvVars lists environment variables an HTTP hook may expose",
        "summary": "Official settings reference: an HTTP hook can place an environment variable value in a request header only when both the hook's own allowedEnvVars and this setting's merged list name it. Arrays merge across settings files; managed settings can cover organization-deployed hooks. This records the credential/header exposure boundary, not hook internals.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_http_hook_endpoint",
        "relation": "constrained_by",
        "note": "HTTP hook environment-variable allowlist hangs on the existing HTTP hook endpoint anchor.",
        "attributes": {"type": "array of environment variable names", "merge": "across settings files"},
    },
    {
        "id": "setting_http_hook_allowed_urls",
        "class": "SecurityBoundary",
        "label": "allowedHttpHookUrls restricts HTTP hook target URL patterns",
        "summary": "Official settings reference: this setting limits which URLs HTTP hooks can target. A covered hook runs only when its URL matches a wildcard pattern in the list merged across settings files; unset means no URL restriction. It constrains outbound hook destinations rather than hook script execution details.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_http_hook_endpoint",
        "relation": "constrained_by",
        "note": "HTTP hook destination allowlist hangs on the existing HTTP hook endpoint anchor.",
        "attributes": {"type": "array of URL patterns", "wildcard": "*"},
    },
    {
        "id": "setting_mcp_allow_managed_only",
        "class": "PermissionBoundary",
        "label": "allowManagedMcpServersOnly locks the MCP allowlist to managed settings",
        "summary": "Official settings reference: when true, allowedMcpServers is read from managed settings alone and user, project, and local allowlists are ignored. deniedMcpServers still merges from every settings scope, so users may continue to block servers for themselves. The setting prevents a user's own settings from broadening what the managed allowlist permits.",
        "sources": [DOC_SETTINGS, DOC_MCP],
        "anchor": "doc_setting_allowed_mcp_servers",
        "relation": "constrained_by",
        "note": "Managed-only MCP allowlist boundary hangs on the existing MCP allowlist anchor.",
        "attributes": {"type": "Boolean", "denylist_scope": "merges from every settings scope"},
    },
    {
        "id": "setting_mcp_denied_servers",
        "class": "PermissionBoundary",
        "label": "deniedMcpServers blocks matching MCP servers from any defined source",
        "summary": "Official settings reference: deniedMcpServers refuses a matching server wherever it is defined, including plugin servers, --mcp-config servers, managed-mcp.json servers, managedMcpServers entries, and fetched claude.ai connectors. In-process type:sdk servers are exempt because the starting application registers them. Each entry matches by serverName, exact serverCommand arguments, or wildcard serverUrl; denylist entries merge across files and allowManagedMcpServersOnly does not change that.",
        "sources": [DOC_SETTINGS, DOC_MCP],
        "anchor": "mcp_managed_config",
        "relation": "constrained_by",
        "note": "MCP server denylist hangs on the existing managed MCP configuration anchor.",
        "attributes": {"match": ["serverName", "serverCommand", "serverUrl"], "exempt": ["type: sdk in-process servers"]},
    },
    {
        "id": "setting_mcp_managed_servers",
        "class": "Capability",
        "label": "managedMcpServers distributes remote MCP servers from managed settings",
        "summary": "Official settings reference: managedMcpServers provides remote MCP servers to every user from managed settings. Users keep servers they added themselves and cannot edit or remove the managed entries. Entries follow the .mcp.json http or sse shape, with a required https URL and optional headers, oauth, and other transport options; invalid entries are dropped.",
        "sources": [DOC_SETTINGS, DOC_MCP],
        "anchor": "mcp_managed_config",
        "relation": "integrates_with",
        "note": "Managed distributed MCP server entries hang on the existing managed MCP configuration anchor.",
        "attributes": {"transport": ["http", "sse"], "required_url_scheme": "https"},
    },
    {
        "id": "setting_project_mcp_servers_approve_all",
        "class": "PermissionBoundary",
        "label": "enableAllProjectMcpServers approves every project .mcp.json server without prompting",
        "summary": "Official settings reference: this Boolean approves every MCP server defined in project .mcp.json files without a prompt. Claude Code writes it to .claude/settings.local.json after an approval-dialog choice. In an untrusted folder, honored sources are user settings, managed settings, and --settings; the shared project file is ignored for this session and CLI listing/get commands.",
        "sources": [DOC_SETTINGS, DOC_MCP],
        "anchor": "doc_mcp_project_server_trust_approvals",
        "relation": "constrained_by",
        "note": "Project-wide MCP approval gate hangs on the existing project-server trust approval anchor.",
        "attributes": {"type": "Boolean", "settings_file": ".claude/settings.local.json"},
    },
    {
        "id": "setting_project_mcp_servers_enabled",
        "class": "PermissionBoundary",
        "label": "enabledMcpjsonServers approves named project .mcp.json servers on connection",
        "summary": "Official settings reference: this array approves specific servers defined in project .mcp.json files so Claude Code connects without asking. Names match the server names in .mcp.json; the setting is written to .claude/settings.local.json when approved in the dialog. Untrusted-folder source precedence matches enableAllProjectMcpServers.",
        "sources": [DOC_SETTINGS, DOC_MCP],
        "anchor": "doc_mcp_project_server_trust_approvals",
        "relation": "constrained_by",
        "note": "Named project MCP allowlist hangs on the existing project-server trust approval anchor.",
        "attributes": {"type": "array of server name strings"},
    },
    {
        "id": "setting_project_mcp_servers_disabled",
        "class": "PermissionBoundary",
        "label": "disabledMcpjsonServers rejects named project .mcp.json servers before approval",
        "summary": "Official settings reference: this array rejects specific servers defined in a project's .mcp.json file so Claude Code never connects or asks to approve them. A rejection in any settings file applies, including a checked-in project .claude/settings.json.",
        "sources": [DOC_SETTINGS, DOC_MCP],
        "anchor": "doc_mcp_project_server_trust_approvals",
        "relation": "constrained_by",
        "note": "Named project MCP denylist hangs on the existing project-server trust approval anchor.",
        "attributes": {"type": "array of server name strings"},
    },
    {
        "id": "setting_claude_ai_mcp_connectors_allowed",
        "class": "PermissionBoundary",
        "label": "allowAllClaudeAiMcps loads fetched claude.ai connectors beside managed-mcp.json",
        "summary": "Official settings reference: without this key, a deployed managed-mcp.json takes exclusive control and suppresses the claude.ai connectors Claude Code fetches itself. When true, those connectors load alongside managed MCP servers. Users cannot re-enable connectors that exclusive control suppressed.",
        "sources": [DOC_SETTINGS, DOC_MCP],
        "anchor": "mcp_managed_config",
        "relation": "constrained_by",
        "note": "claude.ai connector coexistence rule hangs on the existing managed MCP configuration anchor.",
        "attributes": {"type": "Boolean", "scope": "Managed"},
    },
    {
        "id": "setting_workflow_keyword_trigger",
        "class": "Capability",
        "label": "workflowKeywordTriggerEnabled controls the ultracode dynamic-workflow keyword",
        "summary": "Official workflows/settings reference: this Boolean chooses whether typing the keyword ultracode in a prompt triggers a dynamic workflow. True triggers a workflow; false lets the word be typed without triggering one. It appears in /config as Ultracode keyword trigger and applies to any settings file scope.",
        "sources": [DOC_SETTINGS, DOC_WORKFLOWS],
        "anchor": "doc_workflow_disable_scope",
        "relation": "integrates_with",
        "note": "Workflow keyword trigger hangs on the existing dynamic-workflow scope anchor.",
        "attributes": {"keyword": "ultracode", "default": True},
    },
    {
        "id": "setting_plugin_suggestion_marketplaces",
        "class": "Plugin",
        "label": "pluginSuggestionMarketplaces names sources for contextual plugin install suggestions",
        "summary": "Official settings reference: this array names marketplaces whose plugins can appear as contextual install suggestions, spinner tips, and pinned entries at the top of the /plugin Discover tab. The built-in first-party frontend-design tip is unaffected; suggestions follow each marketplace entry's relevance declaration. The setting is Managed scope.",
        "sources": [DOC_SETTINGS],
        "anchor": "plugin_marketplace",
        "relation": "integrates_with",
        "note": "Plugin suggestion marketplace allowlist hangs on the existing plugin marketplace anchor.",
        "attributes": {"type": "array of marketplace names", "scope": "Managed"},
    },
    {
        "id": "setting_ide_auto_connect",
        "class": "Surface",
        "label": "autoConnectIde connects to a running IDE from an external terminal",
        "summary": "Official settings reference: this Boolean connects Claude Code to a running IDE automatically when started from an external terminal. Inside a VS Code or JetBrains terminal, or with --ide, connection still applies. CLAUDE_CODE_AUTO_CONNECT_IDE overrides the key for one session in either direction.",
        "sources": [DOC_SETTINGS],
        "anchor": "claude_code_ide_extensions",
        "relation": "integrates_with",
        "note": "IDE auto-connect surface behavior hangs on the existing IDE/desktop/web surface product anchor.",
        "attributes": {"type": "Boolean", "scope": "Global config"},
    },
    {
        "id": "setting_ide_extension_auto_install",
        "class": "Surface",
        "label": "autoInstallIdeExtension lets /ide install the running IDE extension from an external terminal",
        "summary": "Official settings reference: this Boolean lets /ide install the Claude Code IDE extension in a running VS Code, Cursor, or Devin Desktop when the command runs from an external terminal. Claude Code does not install or update the extension when starting claude. CLAUDE_CODE_IDE_SKIP_AUTO_INSTALL=1 skips one session even when the key is true.",
        "sources": [DOC_SETTINGS],
        "anchor": "claude_code_ide_extensions",
        "relation": "integrates_with",
        "note": "IDE extension auto-install setting hangs on the existing IDE surface product anchor.",
        "attributes": {"type": "Boolean", "default": True},
    },
    {
        "id": "setting_required_minimum_version",
        "class": "PermissionBoundary",
        "label": "requiredMinimumVersion blocks startup below the organization's oldest allowed version",
        "summary": "Official settings reference: this Managed version string sets the oldest Claude Code version an organization allows to start. An older running version exits at startup and tells the user to update through the approved organizational method. The check runs at startup only; an already running session continues. Invalid version values are ignored.",
        "sources": [DOC_SETTINGS],
        "anchor": "settings_managed_non_editable_source",
        "relation": "constrained_by",
        "note": "Managed startup version floor hangs on the existing managed-settings source anchor.",
        "attributes": {"scope": "Managed", "check_timing": "startup only"},
    },
    {
        "id": "setting_required_maximum_version",
        "class": "PermissionBoundary",
        "label": "requiredMaximumVersion blocks startup above the organization's newest allowed version",
        "summary": "Official settings reference: this Managed version string sets the newest Claude Code version an organization allows to start. A newer running version exits at startup and directs the user to an approved installation; claude install <version> may also work. The check runs at startup only, and invalid version values are ignored.",
        "sources": [DOC_SETTINGS],
        "anchor": "settings_managed_non_editable_source",
        "relation": "constrained_by",
        "note": "Managed startup version ceiling hangs on the existing managed-settings source anchor.",
        "attributes": {"scope": "Managed", "check_timing": "startup only"},
    },
    {
        "id": "setting_webfetch_skip_preflight",
        "class": "SecurityBoundary",
        "label": "skipWebFetchPreflight skips the per-hostname WebFetch domain safety check",
        "summary": "Official settings reference: the WebFetch domain safety check normally sends each requested hostname to api.anthropic.com before fetching. This Boolean skips that check in environments that block traffic to Anthropic, such as restrictive-egress Bedrock, Agent Platform, or Foundry deployments. False or unset runs the check before the first fetch to each hostname in a session, and again after a blocked or failed earlier check.",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_web_fetch",
        "relation": "constrained_by",
        "note": "WebFetch preflight bypass boundary hangs on the existing WebFetch tool anchor.",
        "attributes": {"type": "Boolean", "check_target": "hostname before first fetch"},
    },
    {
        "id": "setting_feedback_survey_rate",
        "class": "Capability",
        "label": "feedbackSurveyRate controls session quality survey appearance probability",
        "summary": "Official settings reference: this number between 0 and 1 sets the probability an eligible session quality survey appears; zero keeps the survey from appearing. Unset uses Anthropic's remote rate, or the built-in 0.005 on Bedrock, Agent Platform, and Foundry, which do not receive remote configuration. CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY=1 turns the survey off for one session regardless of the rate.",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_send_feedback",
        "relation": "integrates_with",
        "note": "Survey rate setting hangs on the existing feedback tool anchor.",
        "attributes": {"type": "number", "range": "0 to 1", "built_in_platform_rate": 0.005},
    },
    {
        "id": "setting_desktop_transcript_cleanup_days",
        "class": "Session",
        "label": "desktopSessionCleanupPeriodDays ages out Desktop or Cowork transcripts after both retention limits",
        "summary": "Official settings reference: this age-limit-in-days setting applies to transcripts of sessions the user started or most recently continued in Claude Desktop or Cowork. Without it, transcripts are kept at any age except documented deleted-session cases. A transcript is deleted only after it is older than both this limit and cleanupPeriodDays; with cleanupPeriodDays at its default 30, a seven-day value still retains 30 days. The key is User or Managed scope and ignored in project/local settings.",
        "sources": [DOC_SETTINGS],
        "anchor": "session_transcript",
        "relation": "depends_on",
        "note": "Desktop transcript retention limit hangs on the existing transcript session anchor.",
        "attributes": {"type": "whole number of days", "minimum": 0, "combined_with": "cleanupPeriodDays"},
    },
    {
        "id": "setting_desktop_ssh_host_allowlist",
        "class": "PermissionBoundary",
        "label": "sshHostAllowlist restricts Desktop SSH session host patterns",
        "summary": "Official settings reference: only the Desktop app reads this Managed array; the CLI does not. Patterns are case-insensitive: * matches any host, *.example.com matches the host and subdomains, otherwise matching is exact after ~/.ssh/config resolution. An empty array turns SSH sessions off. Since Claude Desktop v3.1623.0, jump hosts must also match a pattern. Server-managed deployments should mirror the list on each computer.",
        "sources": [DOC_SETTINGS],
        "anchor": "surface_desktop",
        "relation": "constrained_by",
        "note": "Desktop SSH host allowlist hangs on the existing desktop surface anchor.",
        "attributes": {"type": "array of hostname patterns", "scope": "Managed", "cli_reads": False},
    },
    {
        "id": "setting_desktop_ssh_configs",
        "class": "IntegrationArtifact",
        "label": "sshConfigs distributes shared Desktop SSH connections to a team",
        "summary": "Official settings reference: sshConfigs adds SSH connections to the Desktop environment selector. Administrators use it to distribute shared connections; users may select a managed connection and set their own worktree folder, but cannot edit other fields or delete it in the app. Each object requires id, name, and sshHost, with optional sshPort and sshIdentityFile; the desktop app reads User or Managed scope.",
        "sources": [DOC_SETTINGS],
        "anchor": "surface_desktop",
        "relation": "integrates_with",
        "note": "Shared SSH connection configuration hangs on the existing desktop surface anchor.",
        "attributes": {"required": ["id", "name", "sshHost"], "optional": ["sshPort", "sshIdentityFile"]},
    },
    {
        "id": "setting_away_summary_enabled",
        "class": "Session",
        "label": "awaySummaryEnabled shows a one-line session recap after returning from away",
        "summary": "Official settings reference: this Boolean shows a one-line session recap when the user returns to the terminal after a few minutes away; false, or disabling Session recap in /config, stops it. CLAUDE_CODE_ENABLE_AWAY_SUMMARY overrides the key for one session in either direction.",
        "sources": [DOC_SETTINGS],
        "anchor": "session_transcript",
        "relation": "depends_on",
        "note": "Return recap setting hangs on the existing transcript session anchor.",
        "attributes": {"type": "Boolean", "default": "on when unset"},
    },
    {
        "id": "setting_input_needed_push_notification",
        "class": "Tool",
        "label": "inputNeededNotifEnabled pushes a phone notification when input is waiting",
        "summary": "Official settings reference: this Boolean sends a phone push notification when a permission prompt or question waits for user input. In a local session, notifications are sent only while Remote Control is connected. It appears in /config as Push when actions required; older versions may leave a value in ~/.claude.json.",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_push_notification",
        "relation": "integrates_with",
        "note": "Input-needed notification gate hangs on the existing push-notification tool anchor.",
        "attributes": {"type": "Boolean", "local_session_condition": "Remote Control connected"},
    },
    {
        "id": "setting_deep_link_registration_disabled",
        "class": "SecurityBoundary",
        "label": "disableDeepLinkRegistration suppresses the claude-cli:// OS protocol handler",
        "summary": "Official settings reference: this string value stops Claude Code from registering the claude-cli:// protocol handler with the operating system. Deep links let external tools open a Claude Code session with a pre-filled prompt; the setting suits environments where handler registration is restricted or managed separately. Unset means Claude Code registers the handler.",
        "sources": [DOC_SETTINGS],
        "anchor": "surface_terminal",
        "relation": "constrained_by",
        "note": "Protocol-handler registration boundary hangs on the existing terminal surface anchor.",
        "attributes": {"value": "disable", "protocol": "claude-cli://"},
    },
    {
        "id": "setting_desktop_local_sessions_disabled",
        "class": "PermissionBoundary",
        "label": "disableDesktopLocalSessions refuses on-device Code sessions for remote-only deployments",
        "summary": "Official settings reference: this Managed Boolean turns off Code sessions that run on the device in the desktop app, for deployments where developers should work on remote machines over SSH. The local computer entry and Windows WSL entry are grayed out and unselectable; new sessions default to the first configured SSH connection; the app refuses to start or resume an on-device session, including an SSH connection back to the same machine. Other-host SSH and cloud sessions are unaffected; the CLI ignores the key.",
        "sources": [DOC_SETTINGS],
        "anchor": "surface_desktop",
        "relation": "constrained_by",
        "note": "On-device desktop session lock hangs on the existing desktop surface anchor.",
        "attributes": {"type": "Boolean", "scope": "Managed", "cli_reads": False},
    },
    {
        "id": "setting_desktop_browser_external_navigation_disabled",
        "class": "PermissionBoundary",
        "label": "disableBrowserExternalNavigation turns off external browsing in the desktop Browser pane",
        "summary": "Official settings reference: this Managed Boolean disables external browsing in the desktop app Browser pane for people and Claude alike; localhost dev-server previews keep working. HTML previews in SSH and WSL sessions still open, but do not run scripts. Only JSON true takes effect; the desktop app reads the key and the terminal CLI ignores it.",
        "sources": [DOC_SETTINGS],
        "anchor": "surface_desktop",
        "relation": "constrained_by",
        "note": "External browser navigation boundary hangs on the existing desktop surface anchor.",
        "attributes": {"type": "Boolean", "scope": "Managed", "cli_reads": False},
    },
    {
        "id": "setting_desktop_browser_external_page_tools_disabled",
        "class": "PermissionBoundary",
        "label": "browserExternalPageTools stops Claude tools from acting on external desktop Browser pages",
        "summary": "Official settings reference: this Managed string disables Claude's tools for reading or acting on external pages in the desktop app Browser pane. People in the organization can still open external sites themselves, and local dev-server previews keep working. The desktop app reads the key; the terminal CLI ignores it. The accepted disabled value is disabled, with disable also accepted.",
        "sources": [DOC_SETTINGS],
        "anchor": "surface_desktop",
        "relation": "constrained_by",
        "note": "Agent tool access to external pages hangs on the existing desktop surface anchor.",
        "attributes": {"scope": "Managed", "accepted_values": ["disabled", "disable"], "cli_reads": False},
    },
    {
        "id": "setting_desktop_mobile_simulator_tools_disabled",
        "class": "PermissionBoundary",
        "label": "disableMobileSimulatorTools blocks Claude tools for the desktop iOS Simulator pane",
        "summary": "Official settings reference: this Managed Boolean blocks Claude's tools for the desktop app's iOS Simulator pane. People keep manual use of the pane; only Claude's access is removed, and nobody can turn it back on from inside the app. Only JSON true takes effect; the desktop app reads the key and the terminal CLI ignores it.",
        "sources": [DOC_SETTINGS],
        "anchor": "surface_desktop",
        "relation": "constrained_by",
        "note": "Simulator tool-access boundary hangs on the existing desktop surface anchor.",
        "attributes": {"type": "Boolean", "scope": "Managed", "cli_reads": False},
    },
    {
        "id": "setting_desktop_remote_preview_scripts_disabled",
        "class": "SecurityBoundary",
        "label": "disableRemotePreviewScripts keeps SSH/WSL HTML preview scripts from running",
        "summary": "Official settings reference: this Managed Boolean keeps scripts from running when people preview an HTML file in the desktop Browser pane from an SSH or WSL session. External browsing in that pane is unaffected. The desktop app does not read the key from the remote machine or WSL distribution; earlier Desktop versions ignore it, and there disableBrowserExternalNavigation also disables external browsing.",
        "sources": [DOC_SETTINGS],
        "anchor": "surface_desktop",
        "relation": "constrained_by",
        "note": "Remote HTML preview script boundary hangs on the existing desktop surface anchor.",
        "attributes": {"type": "Boolean", "scope": "Managed", "cli_reads": False},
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
        if entry["relation"] not in relation_labels:
            raise SystemExit(f"unknown relation: {entry['relation']}")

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
