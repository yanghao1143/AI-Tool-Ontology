#!/usr/bin/env python3
"""Phase 30 round 196: append verified self-hosted identity and auto-mode boundary concepts."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

IDENTITY = "https://code.claude.com/docs/en/self-hosted-environments-identity"
AUTO_MODE = "https://code.claude.com/docs/en/auto-mode-config"

new_instances = [
    {
        "id": "doc_self_hosted_session_token_decode_token_session_wrapper",
        "class": "SecurityBoundary",
        "label": "Self-hosted session token: in-session wrapper decode-token checks signature and expiry only; issuer, audience and role must be compared explicitly",
        "license_status": "official-public-docs-derived",
        "summary": "Official self-hosted identity documentation: a wrapper script running inside the session can use the runner binary's self-hosted-runner decode-token subcommand instead of a JWT library. The subcommand reads the token from a positional argument, CLAUDE_CODE_SESSION_ACCESS_TOKEN, or piped stdin, strips the sk-ant-cc- prefix, verifies the signature against the published JWKS, checks expiry, and prints claims as JSON. It performs signature and expiry checks only; it does not check iss, aud, or ccr:role, so those claims must be read from the printed JSON and compared explicitly when the wrapper makes an authorization decision.",
        "sources": [IDENTITY],
        "attributes": {
            "topic": "self-hosted-session-token-verification",
            "boundary": "two verification locations: external service verifies cryptographically; in-session wrapper decoder covers signature and expiry only; token proves session/environment issuance, not which runner process presents it",
        },
    },
    {
        "id": "doc_auto_mode_classifier_config_scope_files",
        "class": "SecurityBoundary",
        "label": "Auto mode classifier reads autoMode from personal settings, managed settings, or --settings/SDK inline JSON; project settings files are excluded",
        "license_status": "official-public-docs-derived",
        "summary": "Official auto-mode configuration documentation: the classifier reads autoMode from ~/.claude/settings.json for one developer, organization-wide managed settings for trusted infrastructure distributed to all developers, and inline JSON supplied through the --settings flag or Agent SDK for per-invocation automation. It does not read autoMode from project .claude/settings.json or .claude/settings.local.json, because a checked-in repository or build step could otherwise inject allow rules. Entries from each scope combine; a developer can extend environment, allow, soft_deny and hard_deny but cannot remove entries supplied by managed settings. A developer-added allow entry can override an organization soft_deny entry, so this combination is additive rather than a hard policy boundary.",
        "sources": [AUTO_MODE],
        "attributes": {
            "topic": "auto-mode-classifier-configuration-scope",
            "boundary": "configuration scope and combination rules; classifier remains a second gate after the permissions system",
        },
    },
    {
        "id": "doc_auto_mode_ask_checkpoint_rule_order_before_classifier",
        "class": "SecurityBoundary",
        "label": "Auto mode human checkpoint: permissions.ask prompts before the classifier, permissions.deny blocks before the classifier, and a conversation-only boundary can be lost after compaction",
        "license_status": "official-public-docs-derived",
        "summary": "Official auto-mode configuration documentation: permissions.ask rules such as Bash(git push *) and Bash(gh pr create *) are evaluated before the classifier, so a matching command prompts for a human checkpoint and the classifier cannot auto-approve it. permissions.deny blocks before the classifier is consulted; neither the classifier nor user intent can override it. A one-off boundary stated only in conversation can be blocked by the classifier while reviewed, but it may be lost if context compaction removes the message that stated it; an ask or deny rule should be used when the boundary must persist.",
        "sources": [AUTO_MODE],
        "attributes": {
            "topic": "auto-mode-permission-rule-order",
            "boundary": "ask/deny ordering relative to the classifier and compaction persistence of an informal conversation boundary",
        },
    },
]

relations = [
    (
        "doc_self_hosted_session_token_decode_token_session_wrapper",
        "constrained_by",
        "doc_self_hosted_session_token_verification_audience_role_expiry",
        "wrapper decoder sits under the same prefix, signature, issuer, audience, role and expiry verification checklist",
    ),
    (
        "doc_self_hosted_session_token_decode_token_session_wrapper",
        "integrates_with",
        "doc_self_hosted_session_access_token_jwt_identity_boundary",
        "decode-token operates on the session access token presented as a bearer credential",
    ),
    (
        "doc_self_hosted_session_token_decode_token_session_wrapper",
        "integrates_with",
        "doc_self_hosted_session_token_claims_reference",
        "issuer, audience and role decisions rely on claims printed after the decoder runs",
    ),
    (
        "doc_auto_mode_classifier_config_scope_files",
        "constrained_by",
        "cli_cmd_auto_mode_defaults",
        "config scope applies to the auto-mode classifier defaults and effective configuration",
    ),
    (
        "doc_auto_mode_classifier_config_scope_files",
        "integrates_with",
        "settings_user",
        "personal trusted infrastructure entries come from the developer user settings file",
    ),
    (
        "doc_auto_mode_classifier_config_scope_files",
        "integrates_with",
        "settings_managed",
        "organization-wide trusted infrastructure entries come from managed settings",
    ),
    (
        "doc_auto_mode_classifier_config_scope_files",
        "integrates_with",
        "doc_settings_command_line_settings_session_override",
        "inline JSON from the --settings flag or Agent SDK provides per-invocation overrides",
    ),
    (
        "doc_auto_mode_classifier_config_scope_files",
        "constrained_by",
        "doc_auto_mode_trusted_infrastructure_boundary_slots",
        "scope rules govern where trusted-infrastructure slots may be configured",
    ),
    (
        "doc_auto_mode_ask_checkpoint_rule_order_before_classifier",
        "constrained_by",
        "setting_permissions_ask_rule_list",
        "ask rules define the human checkpoint evaluated before the classifier",
    ),
    (
        "doc_auto_mode_ask_checkpoint_rule_order_before_classifier",
        "integrates_with",
        "perm_rule_deny",
        "deny rules block before the classifier and cannot be overridden by classifier intent",
    ),
    (
        "doc_auto_mode_ask_checkpoint_rule_order_before_classifier",
        "integrates_with",
        "doc_sdk_permissions_page",
        "rule ordering follows the SDK and CLI permissions evaluation flow",
    ),
    (
        "doc_auto_mode_ask_checkpoint_rule_order_before_classifier",
        "constrained_by",
        "doc_auto_mode_trusted_infrastructure_boundary_slots",
        "checkpoint rules protect the same internal/external trust boundary modeled by autoMode.environment",
    ),
]

relation_labels = {
    "depends_on": "依赖",
    "integrates_with": "集成",
    "connects_via": "经由协议连通",
    "constrained_by": "受边界约束",
}

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in ontology["instances"]}
existing_labels = {i["label"].lower() for i in ontology["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]}

added_instances = []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"].lower() in existing_labels:
        continue
    ontology["instances"].append(inst)
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"].lower())
    added_instances.append(inst["id"])

inst_by_id = {i["id"]: i for i in ontology["instances"]}
added_relations = []
for source, relation, target, note in relations:
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    if source not in inst_by_id or target not in inst_by_id:
        raise SystemExit(f"missing anchor for {triple}")
    ontology["relations"].append(
        {
            "source_id": source,
            "source_label": inst_by_id[source]["label"],
            "relation": relation,
            "relation_label": relation_labels[relation],
            "target_id": target,
            "target_label": inst_by_id[target]["label"],
            "channel_or_note": note,
        }
    )
    existing_triples.add(triple)
    added_relations.append(triple)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
print("instances=", added_instances)
print("relations=", added_relations)
print(
    f"total_instances={len(ontology['instances'])} total_relations={len(ontology['relations'])} boundaries={len(ontology['boundaries'])}"
)
