#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))

instance_id = "doc_auth_login_expiry_renewal_boundary"
source_url = "https://code.claude.com/docs/en/authentication.md"
existing_ids = {x["id"] for x in data["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

if instance_id not in existing_ids:
    instance = {
        "id": instance_id,
        "class": "SecurityBoundary",
        "label": "Stored claude.ai login expiry warning, /login renewal, and expired-credential fallback boundary",
        "license_status": "official-public-docs-derived",
        "permissions": "Public login-lifecycle boundary; the recorded expiry warning, renewal command and credential fallback do not weaken provider login policy, token scope, or another saved credential's organization billing rules.",
        "summary": "Official authentication reference: when the active credential is a claude.ai login, Claude Code warns at startup that the login expires in three days and directs the user to run /login to renew. After a stored login expires and cannot be refreshed, requests fail when no other credential is saved; another saved credential, such as an Anthropic profile or federation credential, may be used instead and billed to its organization. /status shows the expired Login row. Unattended Remote Control sessions disconnect until sign-in; a background Agent-view session stops progressing without another saved credential. This entry records the documented public lifecycle and fallback boundary only, not internal token refresh or encryption.",
        "sources": [source_url],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "auth-login-expiry-renewal",
            "page": "authentication",
            "warning_threshold_days": 3,
            "renewal_command": "/login",
            "status_command": "/status",
            "credential_scope": "active claude.ai login",
            "affected_surfaces": ["Remote Control unattended session", "Agent-view background session"],
        },
    }
    data["instances"].append(instance)

relations = [
    (instance_id, "instance_of", "SecurityBoundary", "归类为", "SecurityBoundary", "instance boundary"),
    (instance_id, "integrates_with", "doc_auth_credential_resolution_order", "集成", "Authentication credential resolution order", "login expiry lifecycle sits beside the documented credential resolution chain"),
    (instance_id, "integrates_with", "chan_remote_control", "集成", "Remote Control 跨设备会话遥控", "unattended Remote Control session disconnects after login expiry until sign-in"),
]
for source_id, relation, target_id, relation_label, target_label, note in relations:
    triple = (source_id, relation, target_id)
    if triple not in existing_triples:
        data["relations"].append({
            "source_id": source_id,
            "source_label": instance_id if source_id == instance_id else target_label,
            "relation": relation,
            "relation_label": relation_label,
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": note,
        })

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
