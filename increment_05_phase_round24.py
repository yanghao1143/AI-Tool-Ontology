#!/usr/bin/env python3
"""05-minute phase round: add verified uncovered settings-reference concepts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_SETTINGS = "https://code.claude.com/docs/en/settings-reference"

NEW = [
    {
        "id": "setting_plans_directory",
        "class": "Capability",
        "label": "`plansDirectory`: plan-mode plan files directory, relative to project root",
        "summary": "Official settings-reference: plansDirectory chooses where Claude Code writes plan-mode plan files. The path resolves relative to the project root; unset means ~/.claude/plans. Paths outside the root or containing a backslash on macOS, Linux and WSL fall back to the default directory.",
        "sources": [DOC_SETTINGS],
        "anchor": "perm_plan",
        "relation": "integrates_with",
        "note": "Plan-file directory hangs on the existing Plan mode anchor.",
        "attributes": {"setting_key": "plansDirectory", "default": "~/.claude/plans", "scope": "Any file"},
    },
    {
        "id": "setting_pr_url_template",
        "class": "IntegrationArtifact",
        "label": "`prUrlTemplate`: internal review-tool URL template for rendered PR links",
        "summary": "Official settings-reference: prUrlTemplate replaces github.com in PR links shown in the footer badge and tool-result summaries. It substitutes {host}, {owner}, {repo}, {number} and {title}; the template applies only to links Claude Code renders, not to a bare PR number written in message text.",
        "sources": [DOC_SETTINGS],
        "anchor": "feat_commit_attribution_off",
        "relation": "integrates_with",
        "note": "Review-link template hangs on the existing commit/PR attribution setting anchor.",
        "attributes": {"setting_key": "prUrlTemplate", "placeholders": ["host", "owner", "repo", "number", "title"]},
    },
    {
        "id": "setting_workflow_size_guideline_key",
        "class": "Capability",
        "label": "`workflowSizeGuideline`: advisory agent-count guideline for generated dynamic workflows",
        "summary": "Official settings-reference: workflowSizeGuideline sends an advisory agent-count target to the model when Claude writes a dynamic workflow; it is not an enforced cap. Values are unrestricted, small (fewer than 5 agents), medium (fewer than 10) or large (fewer than 50); medium is the default, with small for signed-in Pro sessions on v2.1.271 or later.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_workflow_size_guideline",
        "relation": "integrates_with",
        "note": "Settings key hangs on the existing workflow size-guideline concept.",
        "attributes": {"setting_key": "workflowSizeGuideline", "default": "medium", "options": ["unrestricted", "small", "medium", "large"]},
    },
    {
        "id": "setting_skill_listing_budget_fraction",
        "class": "Capability",
        "label": "`skillListingBudgetFraction`: context-window share reserved for the per-turn skill listing",
        "summary": "Official settings-reference: each turn Claude sees the skill listing with descriptions, and skillListingBudgetFraction caps that listing at a share of the context window. The value must be greater than 0 and at most 1; the default is 0.01, reserving one percent of the context window.",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_plugin_skill",
        "relation": "integrates_with",
        "note": "Skill listing budget setting hangs on the existing Skill/Plugin retrieval anchor.",
        "attributes": {"setting_key": "skillListingBudgetFraction", "default": 0.01, "type": "number"},
    },
    {
        "id": "setting_skill_listing_max_desc_chars",
        "class": "Capability",
        "label": "`skillListingMaxDescChars`: character cap on each listed skill description",
        "summary": "Official settings-reference: skillListingMaxDescChars caps the description and when_to_use text shown for each skill in the per-turn listing. It is a positive-character count; the default is 1536. Raising the value preserves longer descriptions at the cost of more context per turn; lowering it fits more skills under the budget fraction.",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_plugin_skill",
        "relation": "integrates_with",
        "note": "Per-skill description character cap hangs on the existing Skill/Plugin retrieval anchor.",
        "attributes": {"setting_key": "skillListingMaxDescChars", "default": 1536, "type": "positive integer"},
    },
    {
        "id": "setting_disable_skill_shell_execution",
        "class": "PermissionBoundary",
        "label": "`disableSkillShellExecution`: policy blocks inline shell commands in skills and custom commands",
        "summary": "Official settings-reference: disableSkillShellExecution turns off inline shell execution for !`...` and fenced ! blocks in skills and custom commands from user, project, plugin and additional-directory sources. When true, each inline shell command is replaced by a disabled-policy marker instead of running; a managed-settings true cannot be overridden to false elsewhere.",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_plugin_skill",
        "relation": "constrained_by",
        "note": "Inline shell policy boundary hangs on the existing Skill/Plugin retrieval anchor.",
        "attributes": {"setting_key": "disableSkillShellExecution", "managed_lock": True},
    },
    {
        "id": "setting_strict_plugin_only_customization",
        "class": "SecurityBoundary",
        "label": "`strictPluginOnlyCustomization`: lock skills, agents, hooks and MCP servers to non-user/project sources",
        "summary": "Official settings-reference: strictPluginOnlyCustomization blocks skills, agents, hooks and MCP servers supplied by user and project sources. The value is true to lock all surfaces, or an array naming skills, agents, hooks or mcp to lock. Any locked surface also stops loading skills-directory plugins that users keep locally; combine it with strictKnownMarketplaces to restrict install marketplaces.",
        "sources": [DOC_SETTINGS],
        "anchor": "setting_sync_ai_plugins",
        "relation": "constrained_by",
        "note": "Strict source-lock boundary hangs on the existing plugin synchronization anchor.",
        "attributes": {"setting_key": "strictPluginOnlyCustomization", "surfaces": ["skills", "agents", "hooks", "mcp"], "scope": "Managed"},
    },
    {
        "id": "setting_plugin_trust_message",
        "class": "Plugin",
        "label": "`pluginTrustMessage`: organization text appended to the pre-install plugin trust warning",
        "summary": "Official settings-reference: pluginTrustMessage adds an organization-owned message to the trust warning Claude Code shows before plugin installation, for example to confirm plugins from an internal marketplace have been vetted. The key is managed-scope; unset means Claude Code shows the standard warning alone.",
        "sources": [DOC_SETTINGS],
        "anchor": "plugin_publish_distribution",
        "relation": "integrates_with",
        "note": "Trust-warning custom text hangs on the existing plugin distribution anchor.",
        "attributes": {"setting_key": "pluginTrustMessage", "scope": "Managed"},
    },
    {
        "id": "setting_plugin_configs",
        "class": "Plugin",
        "label": "`pluginConfigs`: stored non-sensitive userConfig answers keyed by plugin ID",
        "summary": "Official settings-reference: pluginConfigs stores non-sensitive answers to a plugin's userConfig dialog, keyed by plugin ID. Each entry has an options field mapping option names to strings, numbers, Booleans or string arrays, and an optional mcpServers field holding per-server user configuration. Claude Code writes this key to the user settings file.",
        "sources": [DOC_SETTINGS],
        "anchor": "plugin_publish_distribution",
        "relation": "integrates_with",
        "note": "Persistent plugin configuration answers hang on the existing plugin distribution anchor.",
        "attributes": {"setting_key": "pluginConfigs", "stored_secrets": False},
    },
    {
        "id": "setting_include_git_instructions",
        "class": "Capability",
        "label": "`includeGitInstructions`: built-in commit/PR instructions and git status snapshot inclusion gate",
        "summary": "Official settings-reference: includeGitInstructions controls two git-related context pieces: built-in commit and pull-request writing instructions in the Bash tool description, and a repository git status snapshot. True includes both; false leaves both out. Cloud sessions never include the snapshot; CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS overrides the key for one session.",
        "sources": [DOC_SETTINGS],
        "anchor": "feat_commit_attribution_off",
        "relation": "integrates_with",
        "note": "Git instruction inclusion gate hangs on the existing commit/PR attribution anchor.",
        "attributes": {"setting_key": "includeGitInstructions", "default": True},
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
