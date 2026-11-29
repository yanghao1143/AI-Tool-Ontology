#!/usr/bin/env python3
"""30-phase round 64: merge verified official public documentation surface, channel,
plugin, capability and product-overview entries for concepts not yet in the ABox.

Dedup against the on-disk ontology by instance id and source->relation->target triple.
Only official public documentation-derived concepts are added; community-sourced
material stays excluded.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

PLATFORM = "https://code.claude.com/docs/en/platforms.md"
SLACK = "https://code.claude.com/docs/en/slack.md"
DESKTOP_Q = "https://code.claude.com/docs/en/desktop-quickstart.md"
VSCODE = "https://code.claude.com/docs/en/vs-code.md"
SELF_HOSTED_Q = "https://code.claude.com/docs/en/self-hosted-environments-quickstart.md"
CODE_INTEL = "https://code.claude.com/docs/en/plugins/code-intelligence.md"
GALLERY = "https://code.claude.com/docs/en/plugins/mods/gallery.md"
SHIP = "https://code.claude.com/docs/en/claude-ship.md"

instances = [
    {
        "id": "doc_platforms_integrations_overview",
        "class": "Surface",
        "label": "Platforms and integrations: CLI, Desktop, VS Code, JetBrains, Web, Mobile and integration surface comparison page",
        "license_status": "official-public-docs-derived",
        "permissions": "Public documentation boundary; the entry describes a supported user-facing surface and its documented prerequisites; it does not grant filesystem, network or tool approval beyond the session permission mode.",
        "summary": "Official platforms page compares where Claude Code runs: CLI (terminal workflows, scripting and Agent SDK; scripting and the Agent SDK are CLI-only), Desktop (visual review, parallel sessions), VS Code, JetBrains, Web (Anthropic-managed cloud sessions that continue after disconnect), Mobile (thin client into cloud sessions or a local session via Remote Control; can send tasks to Desktop through Dispatch), plus Chrome, Slack and CI/CD integrations. The same underlying engine runs on every surface; configuration, project memory and MCP servers are shared across local surfaces. The entry records the documented surface matrix and CLI-only feature boundary, not feature implementation internals.",
        "sources": [PLATFORM],
        "attributes": {"origin": "official-public-docs", "concept": "platform-surface-matrix", "page": "platforms"},
    },
    {
        "id": "doc_slack_retired_replacement_plans",
        "class": "Channel",
        "label": "Claude Code in Slack retired: replacement entry points by Team/Enterprise and Pro/Max/Ultra plans",
        "license_status": "official-public-docs-derived",
        "permissions": "Public channel boundary; the retired earlier Slack integration was replaced by documented plan-specific entry points; the entry records availability differences, not a new approval policy.",
        "summary": "Official Slack page: the earlier Claude Code in Slack integration is retired. In a workspace not connected to Claude Tag, @Claude replies that the workspace is not set up for Claude Tag. Team and Enterprise plans use Claude Tag when present (with admin setup and migration guidance); Pro, Max and Ultra individual plans cannot use Claude Tag and start tasks in Projects (where available) or cloud sessions. The entry records the documented plan-based replacement boundary only; it does not model the Slack app internals or approval policy.",
        "sources": [SLACK],
        "attributes": {"origin": "official-public-docs", "concept": "slack-retired-replacement", "page": "slack"},
    },
    {
        "id": "doc_desktop_app_quickstart",
        "class": "Surface",
        "label": "Get started with the Claude desktop app: Code tab sidebar, installers and subscription prerequisite",
        "license_status": "official-public-docs-derived",
        "permissions": "Public documentation boundary; the entry describes the supported desktop setup surface and plan prerequisite; it does not expose desktop runtime internals or relax session sandbox and approval rules.",
        "summary": "Official desktop quickstart: the desktop app provides a graphical Claude Code interface for working on a project folder without a terminal; Claude Code sits in the Code tab at the top of the app sidebar. Installation covers the macOS Universal build (Intel and Apple Silicon), Windows x64 and Windows ARM64 installer, and the Linux beta apt/.deb package; the app requires a Pro, Max, Ultra, Team or Enterprise subscription. The entry records the documented setup surface and plan prerequisite, not desktop runtime internals.",
        "sources": [DESKTOP_Q],
        "attributes": {"origin": "official-public-docs", "concept": "desktop-quickstart", "page": "desktop-quickstart"},
    },
    {
        "id": "doc_vscode_extension_page",
        "class": "Surface",
        "label": "Use Claude Code in VS Code: extension panel, inline diffs, @-mentions, plan review and multi-tab conversations",
        "license_status": "official-public-docs-derived",
        "permissions": "Public documentation boundary; the entry describes the supported VS Code extension surface and prerequisites; it does not grant tool or filesystem access beyond the session permission mode.",
        "summary": "Official VS Code page: the extension provides a native graphical interface inside VS Code: review and edit plans before accepting, auto-accept edits, @-mention files with specific line ranges from selection, access conversation history, and open multiple conversations in separate tabs or windows. Prerequisites are VS Code 1.94.0 or later and an Anthropic account (any paid Pro/Max/Ultra/Team/Enterprise subscription or a Claude Console account; no API key required). The extension bundles its own CLI copy for the chat panel; a standalone CLI install is still needed to run claude in the VS Code integrated terminal. Third-party providers are supported; the entry records this documented surface boundary only.",
        "sources": [VSCODE],
        "attributes": {"origin": "official-public-docs", "concept": "vscode-extension-surface", "page": "vs-code"},
    },
    {
        "id": "doc_self_hosted_environments_quickstart",
        "class": "Capability",
        "label": "Self-hosted environments quickstart: create environment, register runner, route session to self-hosted compute",
        "license_status": "official-public-docs-derived",
        "permissions": "Public runtime capability boundary; the quickstart records supported host prerequisites, version gates and runner lifecycle signals; it does not expose runner internals, secrets or control-plane protocol details.",
        "summary": "Official self-hosted quickstart: a self-hosted environment runs Claude Code cloud sessions on organization-operated infrastructure, executed by deployed runner processes. The quickstart stands up the smallest working setup: one runner on a single host serving one test session. Host and network prerequisites: Linux or macOS host/container (Windows is not supported as a runner host; use a Linux container), outbound HTTPS to api.anthropic.com, claude.ai, download hosts and the git host; Claude Code v2.1.224 or later (runner serving Claude Tag sessions needs v2.1.229 or later and python3 on PATH); Git 2.24 or newer. The environment key/secret is shown once and expires 365 days after creation; the runner starts with --environment-secret-file and --base-dir (default /workspace), logs Registered: runner_id=<id> then polls for work, and the environment status moves from No runners deployed to Healthy. The guided claude self-hosted-runner setup writes ./runner-setup/CHEAT-SHEET.md; a runner holding a revoked secret fails its next authenticated poll and exits. The entry records documented prerequisites, flags and lifecycle signals only; secrets and control-plane protocol internals are not modeled.",
        "sources": [SELF_HOSTED_Q],
        "attributes": {"origin": "official-public-docs", "concept": "self-hosted-quickstart", "page": "self-hosted-environments-quickstart"},
    },
    {
        "id": "doc_code_intelligence_plugins_page",
        "class": "Plugin",
        "label": "Code intelligence plugins: LSP language-server plugin for live diagnostics and symbol navigation; cloud-session non-start boundary",
        "license_status": "official-public-docs-derived",
        "permissions": "Public plugin boundary; the plugin connects Claude Code to a language server; the language-server binary remains a separately installed dependency, and cloud sessions do not start plugin language servers.",
        "summary": "Official code-intelligence plugins page: a code intelligence plugin connects Claude Code to a language server for one language through LSP, giving live diagnostics (type errors, missing imports introduced by edits) and go-to-definition / references by symbol rather than text search. The plugin connects to the server only; it does not include the language-server binary, which must be installed first, then the plugin, then confirm the server starts. Plugins are installed from Anthropic's official marketplace. Code intelligence plugins work in terminal sessions; in cloud sessions Claude Code does not start plugin language servers, so diagnostics and code navigation are unavailable there. The entry records this documented plugin and LSP activation boundary; the LSP tool activation rule remains the existing LSP tool anchor.",
        "sources": [CODE_INTEL],
        "attributes": {"origin": "official-public-docs", "concept": "code-intelligence-plugin", "page": "plugins/code-intelligence"},
    },
    {
        "id": "doc_mods_interface_gallery",
        "class": "PluginSkill",
        "label": "Interface gallery for Mods: element sample code and terminal screenshots; /gallery pane sample mod scaffold",
        "license_status": "official-public-docs-derived",
        "permissions": "Public Mods documentation boundary; gallery samples are element snippets rather than complete mods; the entry records the sample mod scaffold and /gallery command surface only.",
        "summary": "Official Mods gallery page: a Mod draws its interface from elements such as text, boxes, buttons, fields, Markdown, code and diffs; gallery samples show the drawing code for one element, most with a terminal-pane screenshot. Samples are snippets, not whole mods. To run a sample in the terminal, create a small mod under a gallery directory with .claude-plugin and hooks directories, save the manifest at gallery/.claude-plugin/plugin.json, register the entry point in gallery/hooks/hooks.json, and add a /gallery command that opens a pane: a sidebar beside the transcript in a wide fullscreen terminal, or a framed region above the prompt otherwise. The entry records the documented sample scaffold and pane surface only; it does not model Mod runtime internals.",
        "sources": [GALLERY],
        "attributes": {"origin": "official-public-docs", "concept": "mods-interface-gallery", "page": "plugins/mods/gallery"},
    },
    {
        "id": "doc_claude_ship_agent_trio_overview",
        "class": "Product",
        "label": "Claude Ship: Code Review, PR Steward and Claude Approvals agent trio for GitHub pull requests",
        "license_status": "official-public-docs-derived",
        "permissions": "Public product documentation boundary; Ship availability is restricted to Team and Enterprise plans; merge decisions remain governed by settings and GitHub branch rules, and the agents do not approve or merge on their own.",
        "summary": "Official Claude Ship page: Ship is a set of agents that help prepare team GitHub pull requests for merge. Code Review flags logic errors, security vulnerabilities and broken edge cases; PR Steward works on review feedback and failing checks and pushes fix commits; Claude Approvals checks the PR against an approval policy the team writes. Together they can take a PR through review, fixes and an approval decision; what merges is determined by settings and GitHub branch rules. Ship is available on Team and Enterprise plans; Code Review is generally available while PR Steward and Claude Approvals are in public beta; the agents are unavailable to organizations with Zero Data Retention enabled, HIPAA configuration applied, or customer-managed encryption keys. PR Steward is designed not to approve or merge pull requests. The local /ship command reviews and fixes one of the user's own PRs. The entry records the documented trio scope, availability and merge-governance boundary.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "claude-ship-overview", "page": "claude-ship"},
    },
]

relations = [
    (
        "doc_platforms_integrations_overview",
        "integrates_with",
        "claude_code_cli",
        "Platforms comparison page documents the CLI-led terminal surface; scripting and the Agent SDK remain CLI-only per the overview.",
    ),
    (
        "doc_platforms_integrations_overview",
        "integrates_with",
        "claude_code_ide_extensions",
        "Overview page covers the IDE, Desktop, Web and Mobile surfaces delivered alongside the CLI.",
    ),
    (
        "doc_platforms_integrations_overview",
        "integrates_with",
        "surface_terminal",
        "Terminal CLI row of the documented platform matrix.",
    ),
    (
        "doc_platforms_integrations_overview",
        "integrates_with",
        "surface_desktop",
        "Desktop row of the documented platform matrix.",
    ),
    (
        "doc_platforms_integrations_overview",
        "integrates_with",
        "surface_vscode",
        "VS Code row of the documented platform matrix.",
    ),
    (
        "doc_platforms_integrations_overview",
        "integrates_with",
        "surface_jetbrains",
        "JetBrains row of the documented platform matrix.",
    ),
    (
        "doc_platforms_integrations_overview",
        "integrates_with",
        "surface_web",
        "Web cloud-session row of the documented platform matrix.",
    ),
    (
        "doc_platforms_integrations_overview",
        "integrates_with",
        "mobile_app_surface",
        "Mobile thin-client row of the documented platform matrix.",
    ),
    (
        "doc_slack_retired_replacement_plans",
        "integrates_with",
        "chan_claude_slack",
        "Retired earlier Slack integration page sits on the existing Slack channel anchor; the entry records its plan-based replacement boundary.",
    ),
    (
        "doc_slack_retired_replacement_plans",
        "integrates_with",
        "doc_project_when_to_use",
        "Individual Pro/Max/Ultra plans replace the retired Slack entry with Projects where available.",
    ),
    (
        "doc_slack_retired_replacement_plans",
        "integrates_with",
        "doc_web_cloud_session_parallel_repo_clone_non_steered_tasks",
        "Individual plans may instead start replacement tasks in cloud sessions.",
    ),
    (
        "doc_desktop_app_quickstart",
        "integrates_with",
        "surface_desktop",
        "Desktop quickstart page documents the existing desktop application surface.",
    ),
    (
        "doc_vscode_extension_page",
        "integrates_with",
        "surface_vscode",
        "VS Code extension page documents the existing VS Code extension surface.",
    ),
    (
        "doc_self_hosted_environments_quickstart",
        "integrates_with",
        "cli_cmd_self_hosted_runner",
        "Self-hosted quickstart walks through the existing runner registration process documented on the runner command anchor.",
    ),
    (
        "doc_code_intelligence_plugins_page",
        "integrates_with",
        "tool_lsp",
        "Code intelligence plugin connects Claude Code to a language server through the existing LSP tool anchor.",
    ),
    (
        "doc_code_intelligence_plugins_page",
        "integrates_with",
        "doc_large_codebase_lsp_code_intelligence_plugin",
        "Plugin page mounts alongside the existing large-codebase LSP code-intelligence plugin lookup boundary.",
    ),
    (
        "doc_mods_interface_gallery",
        "integrates_with",
        "mod_render_site_interface_layout",
        "Mods interface gallery documents element samples on the existing Mod render-site layout anchor.",
    ),
    (
        "doc_claude_ship_agent_trio_overview",
        "integrates_with",
        "ci_code_review_service",
        "Ship overview mounts the Code Review service anchor as the first agent in the documented trio.",
    ),
    (
        "doc_claude_ship_agent_trio_overview",
        "integrates_with",
        "doc_pr_steward_agent",
        "Ship overview mounts the PR Steward agent anchor as the fixes-and-checks member of the trio.",
    ),
    (
        "doc_claude_ship_agent_trio_overview",
        "integrates_with",
        "doc_claude_approvals_check",
        "Ship overview mounts the Claude Approvals check anchor as the policy-approval member of the trio.",
    ),
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_inst = {item["id"]: item for item in ontology.get("instances", [])}
    existing_rel = {
        (r["source_id"], r["relation"], r["target_id"]): r
        for r in ontology.get("relations", [])
    }

    added_inst = 0
    added_rel = 0
    for item in instances:
        if item["id"] not in existing_inst:
            existing_inst[item["id"]] = item
            added_inst += 1
    for source_id, relation, target_id, note in relations:
        key = (source_id, relation, target_id)
        if key in existing_rel:
            continue
        if source_id not in existing_inst or target_id not in existing_inst:
            continue
        source = existing_inst[source_id]
        target = existing_inst[target_id]
        existing_rel[key] = {
            "source_id": source_id,
            "source_label": source["label"],
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target_id,
            "target_label": target["label"],
            "channel_or_note": note,
        }
        added_rel += 1

    ontology["instances"] = list(existing_inst.values())
    ontology["relations"] = list(existing_rel.values())
    ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={added_inst} added_relations={added_rel}")


if __name__ == "__main__":
    main()
