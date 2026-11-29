#!/usr/bin/env python3
"""30-minute phase round 37: add verified public documentation concepts."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_DATA = "https://code.claude.com/docs/en/data-usage.md"
DOC_LEGAL = "https://code.claude.com/docs/en/legal-and-compliance.md"
DOC_DEBUG = "https://code.claude.com/docs/en/debug-your-config.md"
DOC_MONITOR = "https://code.claude.com/docs/en/monitoring-usage.md"
DOC_MEASURE = "https://code.claude.com/docs/en/plugins/measure.md"
DOC_MCP = "https://code.claude.com/docs/en/mcp.md"

NEW_INSTANCES = [
    {
        "id": "doc_data_partner_program_org_admin_firstparty_only",
        "class": "SecurityBoundary",
        "label": "Development Partner Program: explicit org-admin opt-in; first-party API only, Bedrock and Agent Platform excluded",
        "license_status": "official-public-docs-derived",
        "summary": "Official data-usage documentation: an organization admin expressly opts an organization into Development Partner Program materials. The program applies only to Anthropic first-party API; Amazon Bedrock and Google Cloud Agent Platform users are excluded from this program.",
        "sources": [DOC_DATA],
    },
    {
        "id": "doc_data_feedback_bug_share_transcript_five_year_retention",
        "class": "SecurityBoundary",
        "label": "/feedback, /bug and /share shared transcript reports are retained five years; drafted report follows the same path only after the user sends it",
        "license_status": "official-public-docs-derived",
        "summary": "Official data-usage documentation: feedback submitted through /feedback, and reports that share the same path from /bug or /share, retain transcripts for five years. A Claude-drafted report stays queued locally and sends nothing until the user chooses to send it; once sent it follows the same submission path and retention.",
        "sources": [DOC_DATA],
    },
    {
        "id": "doc_data_metrics_exclude_code_prompts_paths",
        "class": "SecurityBoundary",
        "label": "Operational metrics record latency, reliability and usage patterns; code, prompts and file paths are excluded",
        "license_status": "official-public-docs-derived",
        "summary": "Official data-usage documentation: usage metrics are operational reliability and usage-pattern signals sent over TLS. Metrics do not include source code, user prompts, or file paths; this boundary separates aggregate metrics from feedback transcripts and error reports.",
        "sources": [DOC_DATA],
    },
    {
        "id": "doc_data_error_reporting_eligibility_boundary",
        "class": "PermissionBoundary",
        "label": "Error reporting is enabled only for Pro/Max/Ultra sign-in, v2.1.198+, direct Claude API, and no ZDR or HIPAA agreement",
        "license_status": "official-public-docs-derived",
        "summary": "Official data-usage documentation: Claude Code's own internal error messages and stack traces are reported over TLS after redaction. Reporting is active only when the session signs in with a Pro, Max or Ultra subscription, runs v2.1.198 or later, connects directly to the Claude API, and the organization has neither a zero-data-retention nor HIPAA agreement.",
        "sources": [DOC_DATA],
    },
    {
        "id": "doc_data_third_party_provider_feedback_local_archive_boundary",
        "class": "SecurityBoundary",
        "label": "Bedrock, Agent Platform, Foundry and signed-in gateway feedback writes a local archive; known API key and token patterns are redacted before archiving",
        "license_status": "official-public-docs-derived",
        "summary": "Official data-usage documentation: with Amazon Bedrock, Google Cloud Agent Platform, Microsoft Foundry, or a signed-in Claude apps gateway session, /feedback writes a report to a local feedback-bundle archive instead of uploading to Anthropic. Known API-key and token patterns are redacted before the archive is written; nothing leaves the machine until the user forwards it.",
        "sources": [DOC_DATA],
    },
    {
        "id": "doc_data_host_managed_provider_metrics_default_boundary",
        "class": "SecurityBoundary",
        "label": "Provider-managed host makes third-party-provider metrics default-on with DISABLE_TELEMETRY opt-out; error reports and /feedback remain off",
        "license_status": "official-public-docs-derived",
        "summary": "Official data-usage documentation: when CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST is set, Google Agent Platform, Amazon Bedrock, Microsoft Foundry and Claude Platform on AWS metrics default on and follow the standard DISABLE_TELEMETRY opt-out. Error reporting and /feedback reports remain off by default on those providers.",
        "sources": [DOC_DATA],
    },
    {
        "id": "doc_legal_customer_offering_unmodified_binary_enduser_credential_boundary",
        "class": "SecurityBoundary",
        "label": "Hosted or preinstalled Claude Code must run the unmodified Anthropic binary; each end user authenticates with their own credential and usage is not resold or intermediated",
        "license_status": "official-public-docs-derived",
        "summary": "Official legal-and-compliance documentation: offering Claude Code inside a product or hosted sandbox requires the Commercial Terms. The binary must be installed and run as published; customers may not remove, disable, or restrict built-in authentication. Each end user must authenticate with their own Anthropic API key, subscription credential, or supported third-party inference credential; usage cannot be paid for, resold, or intermediated on the end user's behalf.",
        "sources": [DOC_LEGAL],
    },
    {
        "id": "doc_legal_third_party_developer_api_key_no_oauth_login_boundary",
        "class": "PermissionBoundary",
        "label": "Third-party products should authenticate with API keys; developers may not offer claude.ai login, resell subscription credentials, or collect claude.ai session tokens",
        "license_status": "official-public-docs-derived",
        "summary": "Official legal-and-compliance documentation: developers building products or services that interact with Claude capabilities, including Agent SDK products, should use API-key authentication through Claude Console or a supported cloud provider. Third-party developers may not offer claude.ai login in their own applications, route Free/Pro/Max/Ultra credentials for users, or collect, store, or intermediate claude.ai credentials or session tokens; sign-in must complete through Anthropic's own flow.",
        "sources": [DOC_LEGAL],
    },
    {
        "id": "doc_legal_security_vulnerability_reporting_hackerone_boundary",
        "class": "SecurityBoundary",
        "label": "Anthropic security vulnerabilities are reported through the official HackerOne program; this records the reporting channel, not internal vulnerability details",
        "license_status": "official-public-docs-derived",
        "summary": "Official legal-and-compliance documentation: Anthropic manages its security program through HackerOne and uses the embedded submission form for vulnerability reports. This ontology entry records only the public reporting channel and trust-center boundary; it does not store exploit details, internal source structure, undisclosed algorithms, or secret constants.",
        "sources": [DOC_LEGAL],
    },
    {
        "id": "doc_debug_context_command_context_window_breakdown",
        "class": "Capability",
        "label": "/context lists system prompt, tools, MCP tools, subagents and sources, memory, skills and messages occupying the current context window",
        "license_status": "configuration-documentation",
        "summary": "Official debug-your-configuration documentation: /context shows everything occupying the current session context, split by system prompt, system tools, MCP tools, custom subagents with source, memory files, skills, and conversation messages. In fullscreen mode use /context all to expand the per-item breakdown. Missing files can be checked against memory-file loading rules.",
        "sources": [DOC_DEBUG],
    },
    {
        "id": "doc_debug_clean_config_dir_setting_sources_isolation",
        "class": "PermissionBoundary",
        "label": "Clean-configuration test uses a fresh CLAUDE_CONFIG_DIR and --setting-sources user; managed settings and signed-in connectors still apply",
        "license_status": "configuration-documentation",
        "summary": "Official debug-your-configuration documentation: an isolated clean run sets CLAUDE_CONFIG_DIR to a fresh directory and passes --setting-sources user to exclude project configuration such as .claude/settings.json, CLAUDE.md, and .mcp.json. Managed settings still apply, and connectors still load when the session signs in with a claude.ai account.",
        "sources": [DOC_DEBUG],
    },
    {
        "id": "doc_hook_matcher_array_case_sensitive_boundary",
        "class": "PermissionBoundary",
        "label": "Hook matcher must be one string, not an array; tool-name matching is case-sensitive and uses capitalized Bash, Edit, Write or Read",
        "license_status": "configuration-documentation",
        "summary": "Official debug-your-configuration documentation: a hook matcher must be a single string; an array under PreToolUse, PermissionRequest, or PreSkillShellCommand invalidates that file's other hooks. Matching is case-sensitive, so tool names are capitalized such as Bash, Edit, Write, and Read. On versions before v2.1.191, comma separators in matchers fall through to regex evaluation.",
        "sources": [DOC_DEBUG],
    },
    {
        "id": "doc_project_mcp_config_root_mcp_servers_key_boundary",
        "class": "PermissionBoundary",
        "label": "Project MCP servers live in root .mcp.json under mcpServers; settings.json has no mcpServers key, and project servers require one-time approval",
        "license_status": "configuration-documentation",
        "summary": "Official MCP and debug documentation: project-scoped servers are defined in repository-root .mcp.json under the mcpServers key, not inside .claude/. settings.json does not read an mcpServers key. Project servers require one-time approval; if the approval prompt was dismissed, run claude mcp reset-project-choices and restart before approving again.",
        "sources": [DOC_MCP, DOC_DEBUG],
    },
    {
        "id": "doc_otel_plugin_installed_event",
        "class": "IntegrationArtifact",
        "label": "claude_code.plugin_installed: one plugin-install event per CLI or UI install, with official-marketplace flag, trigger and attribution",
        "license_status": "official-public-docs-derived",
        "summary": "Official monitoring-usage documentation: plugin_installed logs when a plugin finishes installing through claude plugin install or the interactive /plugin UI. Attributes include standard event fields, marketplace.is_official, install.trigger, and plugin.name, plugin.version, and marketplace.name; third-party marketplace names are omitted unless OTEL_LOG_TOOL_DETAILS=1.",
        "sources": [DOC_MONITOR],
    },
    {
        "id": "doc_otel_plugin_loaded_event",
        "class": "IntegrationArtifact",
        "label": "claude_code.plugin_loaded: session-start enabled-plugin inventory with scope, enablement source, hook/MCP flags, path counts, id hash and safe-mode inventory",
        "license_status": "official-public-docs-derived",
        "summary": "Official monitoring-usage documentation: plugin_loaded emits once per enabled plugin at session start to inventory active plugins across a fleet. Attributes cover plugin scope, enabled_via, has_hooks, has_mcp, host_owned_mcp, skill/command/agent path counts, deterministic plugin_id_hash, and safe-mode inventory reporting; third-party names are redacted unless OTEL_LOG_TOOL_DETAILS=1.",
        "sources": [DOC_MONITOR],
    },
    {
        "id": "doc_otel_skill_activated_event",
        "class": "IntegrationArtifact",
        "label": "claude_code.skill_activated: invocation trigger, source and kind; owning plugin and marketplace appear under official-marketplace or OTEL_LOG_TOOL_DETAILS conditions",
        "license_status": "official-public-docs-derived",
        "summary": "Official monitoring-usage documentation: skill_activated logs a skill invocation whether it reaches the Skill tool or runs as a / command. Attributes record invocation_trigger, skill.source, and optional workflow kind. Owning plugin.name and marketplace.name appear for official-marketplace plugins, or when OTEL_LOG_TOOL_DETAILS=1; custom and third-party skill names use the custom_skill placeholder otherwise.",
        "sources": [DOC_MONITOR],
    },
    {
        "id": "doc_otel_hook_plugin_metrics_event",
        "class": "IntegrationArtifact",
        "label": "claude_code.hook_plugin_metrics: official-marketplace plugin hook per-invocation metrics; third-party and user-configured hooks do not emit it",
        "license_status": "official-public-docs-derived",
        "summary": "Official monitoring-usage documentation: hook_plugin_metrics logs per-invocation metrics for hooks in plugins installed from an official Anthropic marketplace. The event carries plugin_id in name@marketplace form, hook_event, and up to 20 plugin-emitted Boolean or numeric metric keys. Third-party marketplace plugins and user-configured hooks do not emit this event.",
        "sources": [DOC_MONITOR],
    },
    {
        "id": "doc_plugin_unused_recently_usage_signal_boundary",
        "class": "Capability",
        "label": "Unused-plugin evidence appears in /plugin, /skill-doctor, /doctor and /usage; a standalone installation sends no usage signal back to the plugin author",
        "license_status": "official-public-docs-derived",
        "summary": "Official measure-plugin documentation: local user-facing evidence of unused plugins appears in the /plugin panel, /skill-doctor, /doctor, and /usage. Claude Code does not report a standalone installed plugin's usage back to its author; organization-wide fleet usage comes from configured OpenTelemetry events or the Enterprise Analytics API.",
        "sources": [DOC_MEASURE],
    },
]

RELATION_SPECS = [
    ("doc_data_training_policy_consumer_commercial_optin_boundary", "constrained_by", "doc_data_partner_program_org_admin_firstparty_only", "Partner opt-in boundary hangs on the existing training-policy boundary anchor."),
    ("doc_feedback_survey_rating_only_transcript_optin_retention_boundary", "constrained_by", "doc_data_feedback_bug_share_transcript_five_year_retention", "Five-year feedback-report retention boundary extends the existing survey transcript retention anchor."),
    ("doc_data_retention_consumer_commercial_local_transcript_boundary", "integrates_with", "doc_data_metrics_exclude_code_prompts_paths", "Metrics content exclusion boundary mounted beside existing local transcript retention policy."),
    ("doc_data_error_reporting_eligibility_boundary", "constrained_by", "doc_data_third_party_provider_feedback_local_archive_boundary", "Third-party feedback archive condition hangs on the existing error-report eligibility boundary."),
    ("setting_host_provider_managed", "integrates_with", "doc_data_host_managed_provider_metrics_default_boundary", "Host-managed provider telemetry default condition mounted on the existing provider override anchor."),
    ("boundary_license", "constrained_by", "doc_legal_customer_offering_unmodified_binary_enduser_credential_boundary", "Commercial offering and credential non-resale boundary constrains the existing license anchor."),
    ("doc_legal_authentication_oauth_api_key_purpose", "constrained_by", "doc_legal_third_party_developer_api_key_no_oauth_login_boundary", "Developer API-key and no-OAuth-login boundary hangs on the existing authentication-purpose boundary."),
    ("boundary_network", "integrates_with", "doc_legal_security_vulnerability_reporting_hackerone_boundary", "Official reporting channel mounted on the existing network/trust boundary; entry records no exploit details."),
    ("claude_code_cli", "exposes", "doc_debug_context_command_context_window_breakdown", "Context-inspection capability mounted on the CLI product anchor."),
    ("settings_config_dir", "constrained_by", "doc_debug_clean_config_dir_setting_sources_isolation", "Clean configuration directory isolation boundary constrains the existing config-directory anchor."),
    ("hook_matcher_group", "constrained_by", "doc_hook_matcher_array_case_sensitive_boundary", "Matcher syntax and case-sensitivity boundary hangs on the existing matcher group anchor."),
    ("doc_mcp_project_server_trust_approvals", "integrates_with", "doc_project_mcp_config_root_mcp_servers_key_boundary", "Project MCP file location and approval boundary mounted on the existing project-server trust anchor."),
    ("otel_assistant_response_event", "integrates_with", "doc_otel_plugin_installed_event", "Plugin install telemetry event mounted beside the existing OpenTelemetry event anchor."),
    ("otel_assistant_response_event", "integrates_with", "doc_otel_plugin_loaded_event", "Plugin loaded telemetry event mounted beside the existing OpenTelemetry event anchor."),
    ("otel_assistant_response_event", "integrates_with", "doc_otel_skill_activated_event", "Skill activation telemetry event mounted beside the existing OpenTelemetry event anchor."),
    ("otel_assistant_response_event", "integrates_with", "doc_otel_hook_plugin_metrics_event", "Plugin hook metrics telemetry event mounted beside the existing OpenTelemetry event anchor."),
    ("plugin_cost_usage_measurement", "integrates_with", "doc_plugin_unused_recently_usage_signal_boundary", "Usage-signal boundary mounted on the existing plugin cost-and-usage measurement anchor."),
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    existing_ids = {item["id"] for item in instances}
    existing_labels = {item["label"] for item in instances}
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

    added_instances = []
    for item in NEW_INSTANCES:
        if item["id"] in existing_ids or item["label"] in existing_labels:
            continue
        if any(a["id"] == item["id"] or a["label"] == item["label"] for a in added_instances):
            continue
        instances.append(item)
        added_instances.append(item)

    added_relations = []
    instance_by_id = {item["id"]: item for item in instances}
    for source_id, relation, target_id, note in RELATION_SPECS:
        triple = (source_id, relation, target_id)
        if triple in existing_triples:
            continue
        if source_id not in instance_by_id or target_id not in instance_by_id:
            raise RuntimeError(f"Missing relation endpoint for {triple}")
        relations.append({
            "source_id": source_id,
            "source_label": instance_by_id[source_id]["label"],
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target_id,
            "target_label": instance_by_id[target_id]["label"],
            "channel_or_note": note,
        })
        added_relations.append(relations[-1])

    existing_class_edges = {
        (r["source_id"], r["relation"], r["target_id"])
        for r in relations
        if r["relation"] == "instance_of"
    }
    for item in added_instances:
        edge = (f"class:{item['class']}", "instance_of", item["id"])
        if edge not in existing_class_edges:
            relations.append({
                "source_id": f"class:{item['class']}",
                "source_label": item["class"],
                "relation": "instance_of",
                "relation_label": "归类为",
                "target_id": item["id"],
                "target_label": item["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={len(added_instances)} added_business_relations={len(added_relations)} total_instances={len(instances)} total_relations={len(relations)}")
    for item in added_instances:
        print("INSTANCE", item["id"], item["class"])
    for rel in added_relations:
        print("RELATION", rel["source_id"], rel["relation"], rel["target_id"])


if __name__ == "__main__":
    main()
