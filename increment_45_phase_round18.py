#!/usr/bin/env python3
"""45-minute phase round 18: add verified commands, artifact, SessionStore and SDK tool-access entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
COMMANDS = "https://code.claude.com/docs/en/commands"
ARTIFACTS = "https://code.claude.com/docs/en/artifacts"
SESSION_STORAGE = "https://code.claude.com/docs/en/session-storage"
CUSTOM_TOOLS = "https://code.claude.com/docs/en/custom-tools"

NEW = [
    {
        "id": "doc_command_skill_chain_six_limit",
        "class": "Skill",
        "label": "Command skill chaining: up to six skills in one message",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: a terminal message can load several skills with separate slash entries; up to six skills may be chained, and trailing text is passed to each as arguments. This records the message-level composition limit, not per-skill internals.",
        "sources": [COMMANDS],
        "attributes": {"chain_limit": 6, "argument_boundary": "trailing message text supplied to each loaded skill"},
    },
    {
        "id": "doc_command_responder_queue_and_immediate",
        "class": "Session",
        "label": "Command while Claude responds: queue versus immediate command handling",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: most commands submitted while Claude is responding are queued until the current turn finishes; /status, /tasks and /usage run immediately without interrupting the response. Fullscreen dialog commands such as /theme and /help open immediately in current rendering; before v2.1.234 they were queued.",
        "sources": [COMMANDS],
        "attributes": {"immediate_examples": ["/status", "/tasks", "/usage"], "version_note": "dialog immediate behavior changed after v2.1.234"},
    },
    {
        "id": "doc_artifact_republish_same_url_session_update",
        "class": "Tool",
        "label": "Artifact republished to the same URL; another session needs URL or /artifacts attachment",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: revisions and long-running progress updates publish again to the same artifact URL. To update that artifact from a different session, Claude needs its URL or an /artifacts attachment; without either, the session creates a new artifact.",
        "sources": [ARTIFACTS],
        "attributes": {"update_handles": ["artifact URL", "/artifacts attachment"], "new_artifact_boundary": "missing handle causes a separate new artifact"},
    },
    {
        "id": "doc_artifact_owner_gallery_and_session_picker",
        "class": "Surface",
        "label": "Artifact gallery and /artifacts owner-plus-shared session picker",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: the browser page header links to the claude.ai gallery listing artifacts the user created; /artifacts lists owned artifacts and shared artifacts, with current-session entries first. Selector actions open, attach, copy the link or delete an owned non-cloud artifact after confirmation.",
        "sources": [ARTIFACTS],
        "attributes": {"selector_actions": ["Enter open/attach", "o open", "c copy link", "d delete outside cloud session"], "source_account_boundary": "list reads from the claude.ai account"},
    },
    {
        "id": "doc_artifact_viewer_editor_role_and_conflict_republish",
        "class": "PermissionBoundary",
        "label": "Artifact viewer versus editor role; stale-copy republish refusal and newer-version merge",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: shared recipients are viewers by default and see published versions without editing. Team and Enterprise shares may promote a person to editor; an editor updates via URL or /artifacts attachment. If Claude holds an older copy when an editor publishes, that stale publish is refused and changes merge onto the newer version.",
        "sources": [ARTIFACTS],
        "attributes": {"default_role": "viewer", "editor_plans": ["Team", "Enterprise"], "conflict_rule": "refuse older-copy publish; merge onto newer version"},
    },
    {
        "id": "doc_artifact_one_step_publish_edit_env_gate",
        "class": "PermissionBoundary",
        "label": "CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS=0 disables one-step publish edits",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: a one-step update changes an artifact file directly as part of publish rather than through an Edit or Write call. Set CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS to 0 to disable it; the variable is read at launch, so a running session must quit and relaunch before the setting applies.",
        "sources": [ARTIFACTS],
        "attributes": {"opt_out_value": "0", "application_boundary": "settings env block; running session does not reread until relaunch"},
    },
    {
        "id": "doc_artifact_specific_view_anchor_link",
        "class": "Capability",
        "label": "Artifact direct-view anchor link for tabs or sections",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: when a page exposes several views such as tabs or sections, Claude can produce direct links that append a view anchor (for example #overview) to the artifact link. This records the link-level navigation surface, not the page's rendered UI implementation.",
        "sources": [ARTIFACTS],
        "attributes": {"anchor_example": "#overview", "request": "ask Claude for a link to each tab or section"},
    },
    {
        "id": "doc_artifact_compliance_activity_feed_boundary",
        "class": "SecurityBoundary",
        "label": "Enterprise Artifact activity audit via Compliance API Activity Feed",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: Enterprise plans can query the Compliance API Activity Feed for who published, shared or deleted an artifact; activity types containing artifact in the Activity Feed reference identify the relevant filters. This records the audit boundary, not credentials, API payloads or retained artifact contents.",
        "sources": [ARTIFACTS],
        "attributes": {"plan_scope": "Enterprise", "audit_actions": ["publish", "share", "delete"], "boundary": "activity metadata audit only; artifact body retention remains separate"},
    },
    {
        "id": "doc_artifact_viewer_allowlist_sandbox_origin",
        "class": "SecurityBoundary",
        "label": "Artifact viewer sandboxed claudeusercontent.com origin allowlist boundary",
        "license_status": "official-public-docs-derived",
        "summary": "Official Artifacts documentation: the claude.ai viewer loads each artifact from a sandboxed *.claudeusercontent.com origin; organizations restricting outbound network access must allowlist that domain alongside claude.ai. External typefaces and viewer-side dependencies may impose additional network requirements.",
        "sources": [ARTIFACTS],
        "attributes": {"viewer_origin_pattern": "*.claudeusercontent.com", "companion_host": "claude.ai"},
    },
    {
        "id": "doc_session_store_required_optional_method_contract",
        "class": "AgentSDK",
        "label": "SessionStore method contract: append and load required; four methods optional",
        "license_status": "official-public-docs-derived",
        "summary": "Official session-storage documentation: append writes ordered transcript-entry batches during a query and load reads entries back for resume; listSessions, listSessionSummaries, delete and listSubkeys are optional adapter methods. The conformance contract separates required resume methods from optional discovery or lifecycle methods.",
        "sources": [SESSION_STORAGE],
        "attributes": {"required_methods": ["append", "load"], "optional_methods": ["listSessions", "listSessionSummaries", "delete", "listSubkeys"]},
    },
    {
        "id": "doc_session_store_fresh_run_local_durable_store_copy",
        "class": "Session",
        "label": "Fresh-session dual-write durability: local transcript outlives run; store receives mirror copy",
        "license_status": "official-public-docs-derived",
        "summary": "Official SessionStore behavior notes: a fresh session, or a resume with no stored session, writes local transcript under the config directory as the durable run copy while the external store receives a mirror copy. A run resumed from the store deletes its local copy at run end, leaving the store as the only durable copy. A private temporary CLAUDE_CONFIG_DIR can prevent a fresh session from leaving local transcript.",
        "sources": [SESSION_STORAGE],
        "attributes": {"fresh_run_durable_copy": "local transcript", "store_resume_durable_copy": "external store", "local_cleanup_option": "private temporary CLAUDE_CONFIG_DIR in options.env"},
    },
    {
        "id": "doc_custom_tool_availability_vs_permission_layers",
        "class": "PermissionBoundary",
        "label": "Custom tool availability versus approval permission: tools, allowedTools and disallowedTools layers",
        "license_status": "official-public-docs-derived",
        "summary": "Official custom-tools documentation: the tools option controls whether a built-in tool appears in Claude's context; allowedTools pre-approves listed calls, while disallowedTools can both remove a bare built-in and define scoped permission denial. Unlisted built-ins are removed by tools; MCP tools are unaffected by that availability filter. Permission rules do not by themselves expose an absent tool.",
        "sources": [CUSTOM_TOOLS],
        "attributes": {"availability_options": ["tools", "bare built-in in disallowedTools"], "permission_options": ["allowedTools", "scoped disallowedTools rule"], "mcp_boundary": "tools availability filter does not remove MCP tools"},
    },
    {
        "id": "doc_custom_tool_permission_policy_ask_deny_ts_only",
        "class": "PermissionBoundary",
        "label": "TypeScript custom-tool permission_policy: always_ask reaches callback; always_deny blocks tool",
        "license_status": "official-public-docs-derived",
        "summary": "Official custom-tools documentation: a tool permission_policy of always_ask keeps allowedTools from approving calls so they can reach canUseTool; always_deny blocks the tool. This field is TypeScript-only and requires Agent SDK v0.3.301 or later; the policy entry belongs in the tools array on the createSdkMcpServer config object.",
        "sources": [CUSTOM_TOOLS],
        "attributes": {"policy_values": ["always_ask", "always_deny"], "runtime_boundary": "TypeScript-only; Agent SDK v0.3.301+", "config_location": "tools array on createSdkMcpServer config object"},
    },
]

LINKS = [
    ("doc_command_skill_chain_six_limit", "depends_on", "skill_workflow", "Skill chaining hangs on the existing reusable skill workflow anchor."),
    ("doc_command_responder_queue_and_immediate", "integrates_with", "session_script_export", "Command queue timing hangs on the existing session interaction anchor."),
    ("doc_artifact_republish_same_url_session_update", "integrates_with", "doc_artifact_private_interactive_web_page", "Same-URL republish hangs on the existing private artifact page anchor."),
    ("doc_artifact_owner_gallery_and_session_picker", "exposes", "tool_artifact", "Gallery and picker actions hang on the existing artifact tool anchor."),
    ("doc_artifact_viewer_editor_role_and_conflict_republish", "constrained_by", "doc_artifact_private_interactive_web_page", "Viewer/editor sharing boundary hangs on the existing artifact page anchor."),
    ("doc_artifact_one_step_publish_edit_env_gate", "constrained_by", "tool_artifact", "Publish-edit environment gate hangs on the existing artifact tool anchor."),
    ("doc_artifact_specific_view_anchor_link", "exposes", "tool_artifact", "Direct-view anchor capability hangs on the existing artifact tool anchor."),
    ("doc_artifact_compliance_activity_feed_boundary", "constrained_by", "tool_artifact", "Audit boundary hangs on the existing artifact tool anchor."),
    ("doc_artifact_viewer_allowlist_sandbox_origin", "constrained_by", "doc_artifact_private_interactive_web_page", "Viewer origin allowlist boundary hangs on the existing artifact page anchor."),
    ("doc_session_store_required_optional_method_contract", "implements", "doc_sdk_session_store_append_required_method", "Method contract anchors the existing required append method."),
    ("doc_session_store_required_optional_method_contract", "implements", "doc_sdk_session_store_list_sessions_method", "Optional method grouping anchors the existing listSessions anchor."),
    ("doc_session_store_fresh_run_local_durable_store_copy", "depends_on", "doc_sdk_session_store_dual_write_boundary", "Durability copy rule hangs on the existing dual-write anchor."),
    ("doc_custom_tool_availability_vs_permission_layers", "integrates_with", "doc_sdk_custom_tool_annotation_and_access_policy", "Availability/permission layers hang on the existing custom-tool access-policy anchor."),
    ("doc_custom_tool_permission_policy_ask_deny_ts_only", "constrained_by", "doc_sdk_custom_tool_in_process_server", "Per-tool policy hangs on the existing in-process custom MCP server anchor."),
]

RELATION_LABELS = {
    "depends_on": "依赖",
    "integrates_with": "集成关联",
    "exposes": "暴露能力",
    "constrained_by": "受边界约束",
    "implements": "实现",
}


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    ids = {item["id"] for item in instances}
    labels = {item["label"].lower() for item in instances}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
    targets = set(ids)

    added_instances = 0
    added_relations = 0

    for item in NEW:
        if item["id"] in ids or item["label"].lower() in labels:
            continue
        missing = [key for key in ("id", "class", "label", "license_status", "summary", "sources", "attributes") if key not in item]
        if missing:
            raise SystemExit(f"{item['id']} missing fields: {missing}")
        if not item["sources"]:
            raise SystemExit(f"{item['id']} has no traceable source")
        instances.append(item)
        ids.add(item["id"])
        labels.add(item["label"].lower())
        added_instances += 1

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
