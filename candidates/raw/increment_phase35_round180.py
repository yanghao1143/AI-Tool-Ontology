#!/usr/bin/env python3
"""Phase 35 round 180: incremental verified Claude Code cloud documentation entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ONTOLOGY = ROOT / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/claude-code-on-the-web.md"

new_instances = [
    {
        "id": "doc_cloud_plugin_suggestion_account_scope",
        "class": "Capability",
        "label": "Cloud plugin suggestion Add: account-scoped install persists after the session",
        "license_status": "official-public-docs-derived",
        "summary": "Official claude-code-on-web: a conversation suggestion card offers plugins with an Add button. Adding the plugin turns it on for the claude.ai account and remains on after the session; Manage opens the plugin's claude.ai page where it can be removed. This entry records account install scope only, not plugin internals.",
        "sources": [SOURCE],
        "attributes": {
            "area": "cloud-plugin-suggestion",
            "install_scope": "claude.ai account",
            "official_section": "Plugin suggestions in the conversation",
        },
    },
    {
        "id": "perm_cloud_plugin_suggestion_deny_tools",
        "class": "PermissionBoundary",
        "label": "Deny SearchPlugins and SuggestPluginInstall to turn off cloud plugin suggestions",
        "license_status": "official-public-docs-derived",
        "summary": "Official cloud documentation: suggestions can be disabled by denying SearchPlugins and SuggestPluginInstall in permission rules. In a single-repository session outside a project, rules belong in .claude/settings.json; when allowManagedPermissionRulesOnly applies, repository rules are ignored and rules must come from managed settings.",
        "sources": [SOURCE],
        "attributes": {
            "area": "cloud-plugin-suggestion-permission",
            "denied_tools": ["SearchPlugins", "SuggestPluginInstall"],
            "official_section": "Turn off plugin suggestions",
        },
    },
    {
        "id": "doc_cloud_diff_raw_git_blob_textconv_boundary",
        "class": "Capability",
        "label": "Cloud diff view computes raw git blobs; diff drivers and textconv filters do not apply",
        "license_status": "official-public-docs-derived",
        "summary": "Official cloud documentation: the Changes/diff view compares session changes with the base branch or another selected branch. Diffs come from raw git blob content, so repository diff drivers and textconv filters are not applied. A missing file may omit formatter or command changes before or after push; asking Claude to commit and push restores the missing change to the list.",
        "sources": [SOURCE],
        "attributes": {
            "area": "cloud-diff-view",
            "diff_source": "raw git blob content",
            "official_section": "Review changes",
        },
    },
    {
        "id": "sec_cloud_self_hosted_isolation_responsibility_split",
        "class": "SecurityBoundary",
        "label": "Cloud isolation responsibility: Anthropic-managed VM versus organization self-hosted deployment",
        "license_status": "official-public-docs-derived",
        "summary": "Official cloud documentation: a cloud session runs shell commands and file edits in an isolated Anthropic-managed VM by default. Sessions routed to an organization self-hosted environment run on that own infrastructure, where isolation is the deployment's responsibility. Network egress, credentials and network secrets have separate documented boundaries; this entry records only the responsibility split.",
        "sources": [SOURCE],
        "attributes": {
            "area": "cloud-isolation-boundary",
            "official_section": "Security and isolation",
        },
    },
    {
        "id": "doc_cloud_cli_followup_queue_no_reply",
        "class": "Channel",
        "label": "CLI cloud follow-up queues a message and exits without waiting for the reply",
        "license_status": "official-public-docs-derived",
        "summary": "Official cloud documentation: after a cloud session is running, claude --cloud <session-id> sends a follow-up from any logged-in machine. The CLI authenticates with Anthropic account credentials, sends no local session state, queues the message into the session, and exits without waiting for a reply; stdin can supply the message instead of an argument.",
        "sources": [SOURCE],
        "attributes": {
            "area": "cloud-cli-follow-up",
            "behavior": "queued message; CLI exits without waiting for reply",
            "official_section": "Send follow-ups from the CLI",
        },
    },
    {
        "id": "doc_cloud_expired_vm_restoration_boundary",
        "class": "Session",
        "label": "Expired cloud VM restoration: history and MCP task tracking retained; other background work does not carry over",
        "license_status": "official-public-docs-derived",
        "summary": "Official cloud documentation: after inactivity the VM is reclaimed; reopening provisions a fresh VM. Conversation history and tracking of MCP tasks still running on a connector are restored. Other stopped background work is not restored: shell commands, resumable subagents, session-scoped scheduled tasks and a /loop waiting for its next iteration must be rerun or rescheduled.",
        "sources": [SOURCE],
        "attributes": {
            "area": "cloud-vm-expiry",
            "restored": ["conversation history", "MCP task tracking"],
            "not_restored": ["shell commands", "subagents", "session-scoped scheduled tasks", "/loop"],
            "official_section": "Environment expired",
        },
    },
]

business_relations = [
    ("doc_cloud_plugin_suggestion_account_scope", "integrates_with", "glossary_cloud_session", "Official cloud-on-web suggestion card mounted to the cloud session anchor."),
    ("doc_cloud_plugin_suggestion_account_scope", "integrates_with", "plugin_install_scope", "Account-scoped install scope linked to the existing plugin scope anchor."),
    ("glossary_cloud_session", "constrained_by", "perm_cloud_plugin_suggestion_deny_tools", "Cloud plugin suggestion visibility is constrained by the documented deny-tool permission boundary."),
    ("doc_cloud_diff_raw_git_blob_textconv_boundary", "integrates_with", "doc_cloud_session_per_task_session_and_branch", "Cloud diff comparison mounted to the existing per-task session and branch anchor."),
    ("glossary_cloud_session", "constrained_by", "sec_cloud_self_hosted_isolation_responsibility_split", "Cloud session isolation responsibility split constrains the cloud session anchor."),
    ("doc_cloud_cli_followup_queue_no_reply", "integrates_with", "cli_flag_cloud_session", "CLI follow-up channel mounted to the existing --cloud flag anchor."),
    ("doc_cloud_cli_followup_queue_no_reply", "integrates_with", "glossary_cloud_session", "Follow-up queue behavior belongs to the cloud session model."),
    ("doc_cloud_expired_vm_restoration_boundary", "integrates_with", "glossary_cloud_session", "Expired-VM restoration boundary mounted to the cloud session anchor."),
]

def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in data.get("instances", [])}
    labels = {item["label"] for item in instances.values()}
    existing_rels = {(r["source_id"], r["relation"], r["target_id"]) for r in data.get("relations", [])}

    added_instances = []
    for item in new_instances:
        if item["id"] in instances:
            continue
        if item["label"] in labels:
            raise SystemExit(f"duplicate label: {item['label']}")
        instances[item["id"]] = item
        added_instances.append(item)

    added_relations = []
    rel_by_id = {r["relation"]: r.get("relation_label", r["relation"].replace("_", " ")) for r in data.get("relations", [])}
    for source, relation, target, note in business_relations:
        if source not in instances:
            raise SystemExit(f"missing source anchor {source}")
        if target not in instances:
            raise SystemExit(f"missing target anchor {target}")
        key = (source, relation, target)
        if key in existing_rels:
            continue
        source_label = instances[source]["label"]
        target_label = instances[target]["label"]
        added_relations.append({
            "source_id": source,
            "source_label": source_label,
            "relation": relation,
            "relation_label": rel_by_id.get(relation, relation.replace("_", " ")),
            "target_id": target,
            "target_label": target_label,
            "channel_or_note": note,
        })
        existing_rels.add(key)

    for item in added_instances:
        added_relations.append({
            "source_id": f"class:{item['class']}",
            "source_label": f"class:{item['class']}",
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": item["id"],
            "target_label": item["label"],
            "channel_or_note": "Phase 35 round 180 verified official documentation instance.",
        })

    data["instances"] = list(instances.values())
    data["relations"] = data.get("relations", []) + added_relations
    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={len(added_instances)} added_relations={len(added_relations)} total_instances={len(data['instances'])} total_relations={len(data['relations'])}")

if __name__ == "__main__":
    main()
