#!/usr/bin/env python3
"""35-minute phase round 11: add verified official commands-documentation entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en/commands.md"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

NEW = [
    {
        "id": "cmd_list_agents_peers",
        "class": "Capability",
        "label": "`/list-agents` (`/peers`): list messageable subagents, teammates and sessions",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /list-agents, also available as /peers, lists subagents, agent-team teammates and other Claude Code sessions that Claude can message, with the name to use for each. It applies only where cross-session messaging is enabled; teammate rows and the local session's own name require v2.1.239 or later.",
        "sources": [DOC],
        "attributes": {"aliases": ["/peers"], "availability": "cross-session messaging enabled", "version_note": "teammate rows and own session name require v2.1.239+"},
    },
    {
        "id": "cmd_install_github_app",
        "class": "CIIntegration",
        "label": "`/install-github-app`: install Claude GitHub App and optional Actions workflow setup",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /install-github-app installs the Claude GitHub App for a repository, with an optional step to set up GitHub Actions workflows and secrets. It walks through selecting a repository and configuring integration; it works only with github.com repositories. GitLab or Bitbucket remotes print a notice and exit instead of starting setup.",
        "sources": [DOC],
        "attributes": {"platform": "github.com only", "optional_setup": ["GitHub Actions workflows", "secrets"], "excluded_remotes": ["gitlab.com", "bitbucket.org"]},
    },
    {
        "id": "cmd_install_slack_app",
        "class": "Channel",
        "label": "`/install-slack-app`: install Claude Slack app through browser OAuth flow",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /install-slack-app installs the Claude Slack app and opens a browser to complete the OAuth flow. It records the Slack application installation entry point; OAuth consent and workspace access remain outside this local ontology instance.",
        "sources": [DOC],
        "attributes": {"flow": "browser OAuth", "boundary": "install channel only; does not record granted workspace scopes or credentials"},
    },
    {
        "id": "cmd_reload_skills",
        "class": "Capability",
        "label": "`/reload-skills`: rescan on-disk skill and command directories without restart",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /reload-skills re-scans skill and command directories so skills added or changed on disk during the session become available without restarting. It reports how many skills are available and how many were added or removed; this runtime rescanning is distinct from a SessionStart hook returning reloadSkills.",
        "sources": [DOC],
        "attributes": {"rescanned_directories": ["skill directories", "command directories"], "report_fields": ["available skill count", "added count", "removed count"]},
    },
    {
        "id": "cmd_plugin_authoring",
        "class": "PluginSkill",
        "label": "`/plugin-authoring`: built-in plugin reference for writing a Mod",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /plugin-authoring loads the reference Claude uses to write a Mod, and can be loaded on demand when the user asks for a Mod. It is a skill supplied by a built-in plugin and can be turned off in /plugin; it requires Claude Code v2.1.287 or later.",
        "sources": [DOC],
        "attributes": {"source": "built-in plugin skill", "target_artifact": "Mod", "disable_surface": "/plugin", "version_required": "2.1.287+"},
    },
    {
        "id": "cmd_skill_doctor",
        "class": "Capability",
        "label": "`/skill-doctor`: skill context cost and usage-frequency diagnostics",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /skill-doctor shows the context cost of each installed skill and how often it is used, supporting identification of skills to turn off. It requires Claude Code v2.1.252 or later and feature-flag fetching.",
        "sources": [DOC],
        "attributes": {"reported_metrics": ["context cost", "usage frequency"], "version_required": "2.1.252+", "feature_dependency": "feature-flag fetching"},
    },
    {
        "id": "cmd_tasks_bashes",
        "class": "Session",
        "label": "`/tasks` (`/bashes`): manage background work and finished subagents in the current session",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /tasks views and manages background work in the current session, including subagents that have finished; it is also available as /bashes. This session-local task listing is separate from the agent-team teammate retention boundary and from cross-session messageable peers.",
        "sources": [DOC],
        "attributes": {"aliases": ["/bashes"], "scope": "current session", "listed_work": ["background work", "finished subagents"]},
    },
    {
        "id": "cmd_team_onboarding",
        "class": "Skill",
        "label": "`/team-onboarding`: generate teammate onboarding guide from recent usage history",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /team-onboarding analyzes the past 30 days of Claude Code sessions, commands and MCP server usage and produces a Markdown guide a teammate can paste as a first message to start quickly. Team and Enterprise claude.ai subscribers may also receive a share link a teammate can open directly in Claude Code.",
        "sources": [DOC],
        "attributes": {"history_window_days": 30, "analyzed_signals": ["sessions", "commands", "MCP server usage"], "share_link_plans": ["Team", "Enterprise"]},
    },
    {
        "id": "cmd_setup_bedrock_wizard",
        "class": "ModelService",
        "label": "`/setup-bedrock`: interactive Amazon Bedrock authentication, region and model-pin wizard",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /setup-bedrock configures Amazon Bedrock authentication, region and model pins through an interactive wizard. The command is hidden from the command menu until CLAUDE_CODE_USE_BEDROCK=1 is set and must be typed in full; first-time Bedrock users can also open the wizard from the login screen.",
        "sources": [DOC],
        "attributes": {"provider": "Amazon Bedrock", "configured_fields": ["authentication", "region", "model pins"], "visibility_flag": "CLAUDE_CODE_USE_BEDROCK=1"},
    },
    {
        "id": "cmd_setup_vertex_wizard",
        "class": "ModelService",
        "label": "`/setup-vertex`: interactive Google Cloud Agent Platform auth, project, region and model-pin wizard",
        "license_status": "official-public-docs-derived",
        "summary": "Official commands documentation: /setup-vertex configures Google Cloud's Agent Platform authentication, project, region and model pins through an interactive wizard. It is hidden from the command menu until CLAUDE_CODE_USE_VERTEX=1 is set and typed in full; first-time users can also reach it from the login screen.",
        "sources": [DOC],
        "attributes": {"provider": "Google Cloud Agent Platform", "configured_fields": ["authentication", "project", "region", "model pins"], "visibility_flag": "CLAUDE_CODE_USE_VERTEX=1"},
    },
]

LINKS = [
    ("cmd_list_agents_peers", "integrates_with", "tool_list_agents", "Command surface hangs on the existing ListAgents tool anchor."),
    ("cmd_list_agents_peers", "integrates_with", "doc_agent_team_context_communication", "Listing teammates hangs on the existing Agent Teams context communication anchor."),
    ("cmd_list_agents_peers", "constrained_by", "doc_cross_session_inbound_controls", "Availability follows the existing cross-session messaging control anchor."),
    ("cmd_install_github_app", "integrates_with", "claude_code_action", "GitHub App setup hangs on the existing Claude Code Action integration anchor."),
    ("cmd_install_github_app", "depends_on", "doc_github_app_shared_permissions", "Shared permission scope hangs on the existing GitHub App permissions anchor."),
    ("cmd_install_slack_app", "connects_via", "chan_claude_slack", "Slack app installation hangs on the existing Claude-in-Slack channel anchor."),
    ("cmd_reload_skills", "integrates_with", "tool_plugin_skill", "Skill/command rescanning hangs on the existing Skill/Plugin retrieval anchor."),
    ("cmd_reload_skills", "integrates_with", "doc_hook_session_start_reload_skills", "Runtime rescan is distinguished from the existing SessionStart reloadSkills hook boundary."),
    ("cmd_plugin_authoring", "bundles", "plugin_manifest", "Built-in plugin authoring reference hangs on the existing plugin manifest anchor."),
    ("cmd_skill_doctor", "exposes", "cap_skills_hooks_memory", "Skill cost diagnostics hang on the existing Skills/Hooks/Memory capability anchor."),
    ("cmd_tasks_bashes", "integrates_with", "team_teammate_task_and_cron_tool_retention", "Session task listing is separated from the existing teammate retained task-tools boundary."),
    ("cmd_team_onboarding", "delegates_to", "cap_subagents", "Onboarding guide generation hangs on the existing subagent/capability orchestration anchor."),
    ("cmd_setup_bedrock_wizard", "depends_on", "vendor_aws_bedrock", "Bedrock wizard hangs on the existing AWS Bedrock vendor anchor."),
    ("cmd_setup_vertex_wizard", "depends_on", "env_google_cloud_workspace", "Vertex wizard hangs on the existing Google Cloud workspace configuration anchor."),
    ("cmd_plugin_authoring", "integrates_with", "skill_mcp_server_publish", "Built-in plugin authoring reference anchors alongside existing server-published skill entries; MCP server skills remain the separate beta entry."),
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
