#!/usr/bin/env python3
"""45-minute phase round38: add official self-hosted, watch, review and managed-settings facts.

Re-reads the latest JSON, deduplicates IDs, labels and triples, then merges only
non-conflicting official-document instances and their attachment relations.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

SELF_HOST_REF = "https://code.claude.com/docs/en/self-hosted-environments-reference.md"
SELF_HOST_TEST = "https://code.claude.com/docs/en/self-hosted-environments-testing.md"
SHIP_TROUBLE = "https://code.claude.com/docs/en/ship-command-troubleshooting.md"
SHIP_COMMAND = "https://code.claude.com/docs/en/ship-command.md"
ULTRAREVIEW = "https://code.claude.com/docs/en/ultrareview.md"
MANAGED_SETTINGS = "https://code.claude.com/docs/en/server-managed-settings.md"

NEW_INSTANCES = [
    {
        "id": "doc_self_hosted_podmonitor_manifest",
        "class": "IntegrationArtifact",
        "label": "Self-hosted Runner and Orchestrator Prometheus Operator PodMonitor example",
        "license_status": "official-public-document",
        "summary": "Official reference provides an example PodMonitor for the self-hosted runner and optional orchestrator. Namespace and label selectors are deployment-specific; both processes expose /metrics on the configured health port, whose default is 8080. This entry records the monitoring artifact boundary, not internal metric implementation.",
        "sources": [SELF_HOST_REF],
        "attributes": {"origin": "official-public-docs", "topic": "self-hosted-prometheus-podmonitor"},
    },
    {
        "id": "doc_self_hosted_alert_rules_missing_runner_and_queue",
        "class": "CIIntegration",
        "label": "Self-hosted runner lost-runner and waiting-session Prometheus alert rules",
        "license_status": "official-public-document",
        "summary": "Sample alert rules watch runner presence and queued/waiting sessions; thresholds are tuned to fleet size and SLO. The source distinguishes runner inventory, capacity, active sessions, poll age, poll errors and session lifecycle counters; only documented metric-series responsibilities are recorded here.",
        "sources": [SELF_HOST_REF],
        "attributes": {"origin": "official-public-docs", "topic": "self-hosted-alert-rules"},
    },
    {
        "id": "doc_self_hosted_e2e_stop_capture_hook",
        "class": "HookEvent",
        "label": "Self-hosted E2E test Stop hook captures final assistant reply for the local test driver",
        "license_status": "official-public-document",
        "summary": "The test-only Stop hook receives last_assistant_message on stdin and appends it to E2E_REPLY_DIR/<session_id>.txt. It requires jq, installs on the test runner only, is a no-op unless the driver listens, and must never fail the turn. A tool-use-only turn with no text yields an empty file rather than a null string.",
        "sources": [SELF_HOST_TEST],
        "attributes": {"origin": "official-public-docs", "hook": "Stop", "scope": "test-runner-only"},
    },
    {
        "id": "doc_self_hosted_remote_capture_endpoint",
        "class": "Channel",
        "label": "Remote self-hosted test runner forwards captured replies to driver endpoint through POST",
        "license_status": "official-public-document",
        "summary": "When test runners and the CI driver do not share a filesystem, such as a separate Kubernetes fleet, the Stop hook variant replaces the local file write with a POST to an endpoint controlled by the driver. E2E_REPLY_URL names that endpoint; the local directory capture applies only to co-located runners.",
        "sources": [SELF_HOST_TEST],
        "attributes": {"origin": "official-public-docs", "transport": "HTTP POST", "topic": "remote-test-feedback-channel"},
    },
    {
        "id": "doc_self_hosted_ci_session_oauth_refresh_boundary",
        "class": "SecurityBoundary",
        "label": "CI self-hosted session calls use claude.ai OAuth; API keys are rejected and refresh grant expires after 30 days",
        "license_status": "official-public-document",
        "summary": "Both claude -p --environment and --cloud session calls authenticate with a claude.ai OAuth token; API keys such as sk-ant-... are not accepted. A long-lived CI host stores the token and refreshes the short-lived access token automatically, but the refresh-token grant is capped at 30 days from initial login. Ephemeral runners have no long-lived CI token; the session-control scope is capped server-side at 30 days.",
        "sources": [SELF_HOST_TEST],
        "attributes": {"origin": "official-public-docs", "credential_kind": "OAuth", "refresh_grant_days": 30},
    },
    {
        "id": "doc_self_hosted_dedicated_test_environment_admin_token",
        "class": "SecurityBoundary",
        "label": "Dedicated CI test environment creation uses fresh Owner-scoped admin token and masked pool secret",
        "license_status": "official-public-document",
        "summary": "Programmatic create/delete lets each CI run register its runner into a clean environment. The admin token belongs to an Owner account, should be read fresh each run because the CLI rotates access tokens, and passes via stdin so it does not appear in a curl argument list or build log. The returned pool_secret is a long-lived runner-registration credential and must be stored only as a masked CI secret; its value and token material are not modeled as public facts.",
        "sources": [SELF_HOST_TEST],
        "attributes": {"origin": "official-public-docs", "topic": "ci-test-environment-secret-boundary"},
    },
    {
        "id": "doc_watch_stopped_reason_classification",
        "class": "Session",
        "label": "PR Steward watch termination reasons: cancellation, session change, command takeover, deny rule, limit or stalled check-in",
        "license_status": "official-public-document",
        "summary": "A running watch ends when the user cancels or stops the task, the original process closes and is not resumed with the watch, the user moves to another session, another loop or command replaces it, a deny rule blocks a watched command, the seven-day time limit is reached, a permission prompt/error/usage limit stalls the check-in, plan mode or background state blocks continuation, or the user stops it. The Stopped watching line reports the reason and any restart command.",
        "sources": [SHIP_TROUBLE, SHIP_COMMAND],
        "attributes": {"origin": "official-public-docs", "topic": "watch-lifecycle-termination"},
    },
    {
        "id": "doc_watch_relied_on_file_change_boundary",
        "class": "SecurityBoundary",
        "label": "Watch stops when Git settings, local permission settings or a relied-on runner file changes",
        "license_status": "official-public-document",
        "summary": "A watch ends when gh, git or /steward relies on a file that changes. Documented examples include Git settings changed by push -u, branch -u, remote add or an editor writing .git/config, and .claude/settings.local.json written when a permission prompt is answered with do-not-ask-again. On Linux/WSL2, a sandboxed command starting or ending during the watch can be another cause; review the change before restarting through the reported command.",
        "sources": [SHIP_TROUBLE],
        "attributes": {"origin": "official-public-docs", "topic": "watch-relied-file-boundary"},
    },
    {
        "id": "doc_ship_enterprise_fork_pr_opening_boundary",
        "class": "CIIntegration",
        "label": "/ship does not open GitHub Enterprise or fork pull requests; fork checkout needs the target-repository remote for a watch",
        "license_status": "official-public-document",
        "summary": "/ship leaves GitHub Enterprise and fork pull-request opening to the user: push the branch, open the PR manually, then run /ship. From a fork, the checkout must also carry a remote for the repository that the pull request targets; without it, no watch starts.",
        "sources": [SHIP_TROUBLE],
        "attributes": {"origin": "official-public-docs", "topic": "ship-github-enterprise-fork-boundary"},
    },
    {
        "id": "doc_ship_steward_builtin_disable_env",
        "class": "PermissionMode",
        "label": "CLAUDE_CODE_DISABLE_SHIP turns off built-in /ship and /steward together for a custom command",
        "license_status": "official-public-document",
        "summary": "A custom skill or command named ship, ship-local or steward collides with reserved built-in names and stops loading unless renamed. CLAUDE_CODE_DISABLE_SHIP=1 disables both built-in commands together, requires Claude Code v2.1.331 or later, and must follow removal of any off skillOverrides entry for the command. The repository .claude/skills/steward/SKILL.md remains instructions for PR Steward and the watch and is not counted as the conflicting custom command.",
        "sources": [SHIP_TROUBLE],
        "attributes": {"origin": "official-public-docs", "setting_key": "CLAUDE_CODE_DISABLE_SHIP", "min_version": "2.1.331"},
    },
    {
        "id": "doc_ultrareview_pricing_free_run_allocation",
        "class": "Product",
        "label": "UltraReview premium usage-credit billing: three one-time free Pro/Max/Ultra runs, then size-dependent credits",
        "license_status": "official-public-document",
        "summary": "UltraReview bills against usage credits rather than the plan's included usage. Pro, Max and Ultra each receive three free runs once per account; the allotment does not refresh. After free runs, reviews typically cost five to twenty-five usage credits depending on change size, matching the launch-dialog estimate. A cloud-session start counts the run; an early-stopped or failed review still uses a free run, while a paid review bills only for the portion that ran. Usage credits must be enabled before a paid review can launch.",
        "sources": [ULTRAREVIEW],
        "attributes": {"origin": "official-public-docs", "billing_model": "usage-credits", "free_runs_per_account": 3},
    },
    {
        "id": "doc_managed_settings_owner_access_control",
        "class": "PermissionBoundary",
        "label": "Only Primary Owner and Owner roles manage server-managed settings; changes apply organization-wide",
        "license_status": "official-public-document",
        "summary": "Server-managed configuration may be managed by Primary Owner or Owner roles. Access should be restricted to trusted personnel because a settings change can apply to every user in the organization. This records role authorization and deployment blast-radius boundary; it does not describe per-member credentials.",
        "sources": [MANAGED_SETTINGS],
        "attributes": {"origin": "official-public-docs", "roles": ["Primary Owner", "Owner"]},
    },
    {
        "id": "doc_managed_only_settings_scope",
        "class": "PermissionBoundary",
        "label": "Managed-only settings keys are read only from managed settings and do not apply in user or project files",
        "license_status": "official-public-document",
        "summary": "Most settings keys operate in every scope; a handful are managed-only and have no effect when placed in a user settings file or project settings file. The full set and permission/plugin controls are listed in the managed-settings documentation and the Scope column of the all-settings index.",
        "sources": [MANAGED_SETTINGS],
        "attributes": {"origin": "official-public-docs", "topic": "managed-only-setting-scope"},
    },
    {
        "id": "doc_managed_source_per_key_exceptions",
        "class": "PermissionBoundary",
        "label": "Per-key managed-source exceptions: lock keys, env merging, telemetry unit, credential-paired routing and sign-in keys",
        "license_status": "official-public-document",
        "summary": "Most keys come from one selected managed source, but exceptions span cross-source lock keys; the env block merged per admin-controlled variable; the OTEL exporter/logging unit; routing variables paired with a selected-source-only credential helper; allowedProviders combination; first-party sign-in keys; enforceAnthropicSignIn; and gateway sign-in keys excluded from server-managed settings. Version floors and source-specific helper behavior are stated in the official reference.",
        "sources": [MANAGED_SETTINGS],
        "attributes": {"origin": "official-public-docs", "topic": "managed-source-per-key-exceptions"},
    },
    {
        "id": "doc_managed_settings_fetch_cache_expiry_and_withheld_env",
        "class": "SecurityBoundary",
        "label": "Server-managed settings cache expires 24 hours after successful fetch; startup proxy, routing and credential env values remain withheld until confirmed",
        "license_status": "official-public-document",
        "summary": "Settings fetch at startup and poll hourly in active sessions. A cached policy applies immediately except explicitly withheld categories: cached model pricing, managed MCP servers, guarded plugin-list changes, startup-withheld proxy/TLS, provider routing, authentication credentials, configuration-directory selectors, workload-identity and profile/directory selectors. The cached settings expire 24 hours after the last successful fetch; startup failures before expiry warn that cached policy applies, while expired or absent cache starts without server policy unless fail-closed refresh is enforced. The hardening applies only to the server-fetched cache, not endpoint-managed MDM or managed-settings.json deployment.",
        "sources": [MANAGED_SETTINGS],
        "attributes": {"origin": "official-public-docs", "cache_ttl_hours": 24},
    },
    {
        "id": "doc_managed_invalid_payload_salvage_boundary",
        "class": "SecurityBoundary",
        "label": "Invalid delivered managed settings: valid keys survive validation; empty failed payload leaves cache unchanged and stripped entries skip approval",
        "license_status": "official-public-document",
        "summary": "When part of a payload fails schema validation, Claude Code surfaces the error and applies every remaining valid setting. Cache replay preserves previously dropped invalid entries and stricter fail-closed fallback values; an invalid retention-period value stays in cache and is never applied. If every setting fails, none falls back to a stricter value, and the payload has another key, the client applies nothing and leaves the cache unchanged. The security approval dialog evaluates only the salvaged payload, so a stripped invalid entry is neither approved nor executed.",
        "sources": [MANAGED_SETTINGS],
        "attributes": {"origin": "official-public-docs", "topic": "managed-settings-invalid-payload"},
    },
    {
        "id": "doc_managed_settings_audit_event_fields",
        "class": "IntegrationArtifact",
        "label": "Server-managed settings audit events expose action type, actor account/device and previous-to-new value references",
        "license_status": "official-public-document",
        "summary": "Audit-log events for settings changes are available through the compliance API or audit-log export and require access arranged with the Anthropic account team. Documented event information covers the action performed, the account and device that performed it, and references to previous and new values. No secret material or credential value is recorded as an audit field.",
        "sources": [MANAGED_SETTINGS],
        "attributes": {"origin": "official-public-docs", "topic": "managed-settings-audit-log"},
    },
]

ANCHOR_RUNNER_METRICS = "doc_self_hosted_runner_health_metrics"
ANCHOR_RUNNER = "cli_cmd_self_hosted_runner"
ANCHOR_STEWARD = "doc_pr_steward_agent"
ANCHOR_STEWARD_BOUNDARY = "doc_pr_steward_security_boundary"
ANCHOR_ULTRAREVIEW = "doc_ultrareview_diff_size_limit"
ANCHOR_MANAGED_BOUNDARY = "settings_managed_non_editable_source"

NEW_RELATIONS = [
    {
        "source_id": ANCHOR_RUNNER_METRICS,
        "source_label": "Runner /healthz 与 /metrics 健康和指标端点",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_self_hosted_podmonitor_manifest",
        "target_label": NEW_INSTANCES[0]["label"],
        "channel_or_note": "Official Prometheus Operator monitoring manifest mounted to the runner/orchestrator metrics endpoint",
    },
    {
        "source_id": ANCHOR_RUNNER_METRICS,
        "source_label": "Runner /healthz 与 /metrics 健康和指标端点",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_self_hosted_alert_rules_missing_runner_and_queue",
        "target_label": NEW_INSTANCES[1]["label"],
        "channel_or_note": "Alert rules consume the documented self-hosted runner and session metric series",
    },
    {
        "source_id": ANCHOR_RUNNER,
        "source_label": "claude self-hosted-runner 自托管环境注册进程",
        "relation": "bundles",
        "relation_label": "附带",
        "target_id": "doc_self_hosted_e2e_stop_capture_hook",
        "target_label": NEW_INSTANCES[2]["label"],
        "channel_or_note": "Test-only Stop hook captures runner replies for an end-to-end test driver",
    },
    {
        "source_id": "doc_self_hosted_e2e_stop_capture_hook",
        "source_label": NEW_INSTANCES[2]["label"],
        "relation": "connects_via",
        "relation_label": "经由通道连接",
        "target_id": "doc_self_hosted_remote_capture_endpoint",
        "target_label": NEW_INSTANCES[3]["label"],
        "channel_or_note": "Separate-infrastructure runners use HTTP POST to the driver endpoint instead of a shared file",
    },
    {
        "source_id": ANCHOR_RUNNER,
        "source_label": "claude self-hosted-runner 自托管环境注册进程",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_self_hosted_ci_session_oauth_refresh_boundary",
        "target_label": NEW_INSTANCES[4]["label"],
        "channel_or_note": "CI session authentication accepts OAuth only and caps the refresh grant at 30 days",
    },
    {
        "source_id": ANCHOR_RUNNER,
        "source_label": "claude self-hosted-runner 自托管环境注册进程",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_self_hosted_dedicated_test_environment_admin_token",
        "target_label": NEW_INSTANCES[5]["label"],
        "channel_or_note": "Clean CI environments use a fresh Owner admin token and masked registration secret",
    },
    {
        "source_id": ANCHOR_STEWARD,
        "source_label": "PR Steward 代理（GitHub PR 检查、冲突与评审反馈修复）",
        "relation": "exposes",
        "relation_label": "暴露",
        "target_id": "doc_watch_stopped_reason_classification",
        "target_label": NEW_INSTANCES[6]["label"],
        "channel_or_note": "Steward watch lifecycle reports documented stop reasons and restart instructions",
    },
    {
        "source_id": ANCHOR_STEWARD_BOUNDARY,
        "source_label": "PR Steward 不批准、不合并 PR 的权限边界",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_watch_relied_on_file_change_boundary",
        "target_label": NEW_INSTANCES[7]["label"],
        "channel_or_note": "Watch continuity depends on unchanged Git settings, local permission settings and relied-on files",
    },
    {
        "source_id": ANCHOR_STEWARD,
        "source_label": "PR Steward 代理（GitHub PR 检查、冲突与评审反馈修复）",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_ship_enterprise_fork_pr_opening_boundary",
        "target_label": NEW_INSTANCES[8]["label"],
        "channel_or_note": "Enterprise and fork PRs must be opened by the user; fork watch requires target-repository remote",
    },
    {
        "source_id": ANCHOR_STEWARD,
        "source_label": "PR Steward 代理（GitHub PR 检查、冲突与评审反馈修复）",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_ship_steward_builtin_disable_env",
        "target_label": NEW_INSTANCES[9]["label"],
        "channel_or_note": "Custom reserved-name commands require disabling both built-in ship and steward through the documented env variable",
    },
    {
        "source_id": ANCHOR_ULTRAREVIEW,
        "source_label": "UltraReview diff size limit and empty-diff fallback",
        "relation": "depends_on",
        "relation_label": "依赖",
        "target_id": "doc_ultrareview_pricing_free_run_allocation",
        "target_label": NEW_INSTANCES[10]["label"],
        "channel_or_note": "Review eligibility and run counting follow the documented usage-credit free-run allocation",
    },
    {
        "source_id": ANCHOR_MANAGED_BOUNDARY,
        "source_label": "Managed settings non-editable deployment source boundary",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_managed_settings_owner_access_control",
        "target_label": NEW_INSTANCES[11]["label"],
        "channel_or_note": "Managed configuration changes are restricted to Owner and Primary Owner roles",
    },
    {
        "source_id": ANCHOR_MANAGED_BOUNDARY,
        "source_label": "Managed settings non-editable deployment source boundary",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_managed_only_settings_scope",
        "target_label": NEW_INSTANCES[12]["label"],
        "channel_or_note": "Managed-only keys do not take effect when placed in user or project settings files",
    },
    {
        "source_id": ANCHOR_MANAGED_BOUNDARY,
        "source_label": "Managed settings non-editable deployment source boundary",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_managed_source_per_key_exceptions",
        "target_label": NEW_INSTANCES[13]["label"],
        "channel_or_note": "Selected-source precedence has documented per-key exceptions for lock, env, telemetry, routing and sign-in keys",
    },
    {
        "source_id": ANCHOR_MANAGED_BOUNDARY,
        "source_label": "Managed settings non-editable deployment source boundary",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_managed_settings_fetch_cache_expiry_and_withheld_env",
        "target_label": NEW_INSTANCES[14]["label"],
        "channel_or_note": "Cached policy TTL and withheld startup env categories define the remote-settings fetch boundary",
    },
    {
        "source_id": ANCHOR_MANAGED_BOUNDARY,
        "source_label": "Managed settings non-editable deployment source boundary",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_managed_invalid_payload_salvage_boundary",
        "target_label": NEW_INSTANCES[15]["label"],
        "channel_or_note": "Validation salvage, cache preservation and approval scope govern invalid delivered managed settings",
    },
    {
        "source_id": ANCHOR_MANAGED_BOUNDARY,
        "source_label": "Managed settings non-editable deployment source boundary",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_managed_settings_audit_event_fields",
        "target_label": NEW_INSTANCES[16]["label"],
        "channel_or_note": "Compliance export records managed-settings action, actor account/device and previous/new value references",
    },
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
    instance_ids = {i["id"] for i in instances}
    for rel in NEW_RELATIONS:
        triple = (rel["source_id"], rel["relation"], rel["target_id"])
        if triple in existing_triples:
            continue
        if rel["source_id"] not in instance_ids or rel["target_id"] not in instance_ids:
            raise RuntimeError(f"Missing relation endpoint for {triple}")
        relations.append(rel)
        added_relations.append(rel)

    instance_of = [r for r in relations if r["relation"] == "instance_of"]
    class_ids = {r["target_id"] for r in instance_of}
    for item in added_instances:
        if item["id"] not in class_ids:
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
