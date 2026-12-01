#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))

existing_ids = {x["id"] for x in data["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
existing_labels = {x["id"]: x["label"] for x in data["instances"]}

instances = [
    {
        "id": "doc_desktop_scheduled_task_local_runtime_conditions",
        "class": "Capability",
        "label": "Desktop local scheduled task runtime conditions: version, minute check, fresh session and deterministic stagger",
        "license_status": "official-public-docs-derived",
        "permissions": "Public local Desktop scheduling behavior; task execution still follows the task permission mode, local settings allow rules and Desktop session approval rules.",
        "summary": "Official Desktop scheduled-tasks documentation: local scheduled tasks require Claude Desktop 1.1.5368 or later. While the app is open, Desktop checks the schedule every minute and starts a fresh session for a due task; that run is independent of any manual session already open. Each task receives a small delay of a few minutes after the scheduled time to stagger API traffic; the delay is deterministic, so the same task always starts at the same offset. Tasks run only while the Desktop app is running and the computer is awake; sleep through a scheduled time is handled by the documented missed-run catch-up boundary. This entry records runtime conditions and scheduling cadence only, not cloud-task or CLI /loop semantics.",
        "sources": ["https://code.claude.com/docs/en/desktop-scheduled-tasks.md"],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "desktop-scheduled-task-local-runtime-conditions",
            "minimum_desktop_version": "1.1.5368",
            "schedule_check_interval": "every minute while the Desktop app is open",
            "fresh_session_per_run": True,
            "stagger": "deterministic few-minute offset per task to stagger API traffic",
            "required_runtime_state": ["Desktop app running", "computer awake"],
        },
    },
    {
        "id": "doc_ship_agent_usage_credit_billing_boundary",
        "class": "PermissionBoundary",
        "label": "Claude Ship agent usage-credit billing: separate plan usage, Approvals classifier and review charges, and disable-agent stop-charge boundary",
        "license_status": "official-public-docs-derived",
        "permissions": "Public billing-scope boundary; this entry records how usage credits and agent disablement relate, not pricing, quota entitlement, promotional-credit eligibility or an authorization to run agents.",
        "summary": "Official Claude Ship documentation: each Ship agent bills token usage through the organization's usage credits, separately from the usage included with the plan. Claude Approvals bills for classifier runs and for Code Reviews requested by its policy. Eligible Enterprise organizations may claim promotional Claude Ship credits; credit qualification, amount and dates are governed by separate credit terms. Turning off usage credits in Organization settings > Usage does not stop an enabled agent from running and billing the organization; to stop charges, the agent itself must be disabled. This boundary separates organization-level Ship billing from the Code Review-only and Approvals policy spend-control entries and does not infer model pricing or server-side classifier details.",
        "sources": ["https://code.claude.com/docs/en/claude-ship.md"],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "claude-ship-usage-credit-billing-boundary",
            "billing_channel": "organization usage credits",
            "separate_from_plan_included_usage": True,
            "approvals_charged_components": ["classifier runs", "policy-requested Code Reviews"],
            "stop_charge_rule": "disable the enabled agent; disabling organization usage credits alone does not stop an enabled agent",
        },
    },
    {
        "id": "doc_ship_agent_turnoff_order_boundary",
        "class": "SecurityBoundary",
        "label": "Claude Ship agent turn-off order: disable Approvals before Code Review; /ship and /steward commands remain unless separately disabled",
        "license_status": "official-public-docs-derived",
        "permissions": "Public administrative ordering boundary; disabling agents does not by itself remove the local /ship or /steward command entry, and GitHub merge approval remains governed by branch protection and required checks.",
        "summary": "Official Claude Ship documentation: Approvals must be turned off before Code Review because an Approvals policy can start billed reviews in a situation where Code Review is otherwise off. The documented order is Approvals, then PR Steward, then Code Review. These agent disablement steps leave the local /ship and /steward commands in place; the commands are removed or disabled only through the separately documented command/skill disablement mechanism. This entry records the administrative order and command-scope boundary only, not billing amounts or internal service topology.",
        "sources": ["https://code.claude.com/docs/en/claude-ship.md"],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "claude-ship-agent-turnoff-order-boundary",
            "disablement_order": ["Claude Approvals", "PR Steward", "Code Review"],
            "reason": "Approvals policy can start billed reviews while Code Review is off",
            "command_scope": "/ship and /steward commands remain after agent disablement unless separately disabled",
        },
    },
]

relations = [
    (
        "class:Capability",
        "instance_of",
        "doc_desktop_scheduled_task_local_runtime_conditions",
        "instance_of",
        "Capability",
        "归类为定时任务运行条件能力",
    ),
    (
        "doc_desktop_scheduled_task_local_runtime_conditions",
        "integrates_with",
        "sched_desktop",
        "集成",
        "Desktop Scheduled Tasks",
        "Official local Desktop task runtime conditions mounted to the existing desktop scheduled-task anchor",
    ),
    (
        "doc_desktop_scheduled_task_local_runtime_conditions",
        "integrates_with",
        "doc_desktop_scheduled_task_missed_catchup_run",
        "集成",
        "Desktop local scheduled task missed-run catch-up",
        "Awake/running conditions complement the existing seven-day single catch-up rule",
    ),
    (
        "class:PermissionBoundary",
        "instance_of",
        "doc_ship_agent_usage_credit_billing_boundary",
        "instance_of",
        "PermissionBoundary",
        "归类为计费与使用额度权限边界",
    ),
    (
        "doc_claude_ship_agent_trio_overview",
        "constrained_by",
        "doc_ship_agent_usage_credit_billing_boundary",
        "受边界约束",
        "Claude Ship agent usage-credit billing boundary",
        "Ship trio agents run under organization usage-credit billing and agent-disablement stop-charge rules",
    ),
    (
        "doc_ship_agent_usage_credit_billing_boundary",
        "integrates_with",
        "review_billing_organization_usage_credits",
        "集成",
        "Code Review billed to organization through usage credits",
        "Ship-wide usage-credit boundary complements the existing Code Review-only billing entry",
    ),
    (
        "doc_ship_agent_usage_credit_billing_boundary",
        "integrates_with",
        "doc_approvals_policy_spend_limit_boundary",
        "集成",
        "Approvals policy spend limits: organization usage credits, Code Review reviews and classifier runs",
        "Approvals classifier and review charges are recorded beside the existing policy spend-limit boundary",
    ),
    (
        "class:SecurityBoundary",
        "instance_of",
        "doc_ship_agent_turnoff_order_boundary",
        "instance_of",
        "SecurityBoundary",
        "归类为代理关闭顺序与命令范围安全边界",
    ),
    (
        "doc_claude_ship_agent_trio_overview",
        "constrained_by",
        "doc_ship_agent_turnoff_order_boundary",
        "受边界约束",
        "Claude Ship agent turn-off order boundary",
        "Trio agent disablement follows the documented Approvals-first order and preserves command scope",
    ),
    (
        "doc_ship_agent_turnoff_order_boundary",
        "integrates_with",
        "doc_pr_steward_agent",
        "集成",
        "PR Steward agent",
        "PR Steward is disabled after Approvals and before Code Review in the documented order",
    ),
    (
        "doc_ship_agent_turnoff_order_boundary",
        "integrates_with",
        "ci_code_review_service",
        "集成",
        "Code Review managed automatic PR review service",
        "Code Review is the last agent in the documented turn-off sequence",
    ),
]

for inst in instances:
    if inst["id"] not in existing_ids:
        data["instances"].append(inst)

for source_id, relation, target_id, relation_label, target_label, note in relations:
    triple = (source_id, relation, target_id)
    if triple not in existing_triples:
        data["relations"].append(
            {
                "source_id": source_id,
                "source_label": existing_labels.get(source_id, source_id),
                "relation": relation,
                "relation_label": relation_label,
                "target_id": target_id,
                "target_label": existing_labels.get(target_id, target_label),
                "channel_or_note": note,
            }
        )

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
