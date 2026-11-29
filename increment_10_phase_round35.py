#!/usr/bin/env python3
"""10-minute phase round 35: add verified official Skills documentation concepts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_SKILLS = "https://code.claude.com/docs/en/skills"

NEW = [
    {
        "id": "skill_standard_open_standard",
        "class": "Skill",
        "label": "Agent Skills open standard; Claude Code adds invocation control, subagent execution and dynamic context injection",
        "summary": "Official Skills documentation: Claude Code skills follow the Agent Skills open standard so the same skill format can work across multiple AI tools. Claude Code extends that standard with invocation control, subagent execution and dynamic context injection. This entry records the public standard-to-product boundary; it does not infer compatibility with any specific tool implementation.",
        "sources": [DOC_SKILLS],
        "anchor": "skill_workflow",
        "relation": "integrates_with",
        "note": "Open-standard skill format hangs on the reusable skill workflow anchor; extension features come from the official Skills page.",
        "attributes": {"standard": "Agent Skills", "claude_code_extensions": ["invocation control", "subagent execution", "dynamic context injection"]},
    },
    {
        "id": "skill_directory_supporting_files",
        "class": "Skill",
        "label": "Skill supporting files and scripts are referenced through the skill directory via ${CLAUDE_SKILL_DIR}",
        "summary": "Official Skills documentation: a skill can include supporting files such as scripts beside SKILL.md. The ${CLAUDE_SKILL_DIR} substitution resolves to the directory containing the skill's SKILL.md; for plugin skills it points to the skill subdirectory inside the plugin rather than the plugin root. The variable lets bash injection commands reference bundled skill scripts or files independent of the current working directory.",
        "sources": [DOC_SKILLS],
        "anchor": "skill_frontmatter_fields",
        "relation": "integrates_with",
        "note": "Skill directory substitution and bundled supporting files mount on the frontmatter field anchor; scope and plugin-root boundary come from the official Skills page.",
        "attributes": {"placeholder": "${CLAUDE_SKILL_DIR}", "points_to": "directory containing SKILL.md"},
    },
    {
        "id": "mcp_skill_supporting_files_resource_delivery",
        "class": "Skill",
        "label": "MCP-served skill supporting files are fetched as MCP resources; local-only skill features do not apply to the server-provided skill",
        "summary": "Official Skills documentation: MCP servers can provide skills, and Claude reads the skill's supporting files from the server as MCP resources. Because the server supplies the content, local-only skill features do not apply; the documentation lists ignored frontmatter/local behavior such as tool grants, hooks, model, effort, context, agent, background, shell, paths, metadata, commands, @ file references and the listed project/session placeholders. This entry records that availability boundary only, not server internals.",
        "sources": [DOC_SKILLS],
        "anchor": "skill_mcp_server_publish",
        "relation": "integrates_with",
        "note": "Server-provided skill resource delivery hangs on the existing MCP-server skill entry; unsupported local-only feature boundary comes from the official Skills page.",
        "attributes": {"delivery": "MCP resources", "source_server_provided": True},
    },
    {
        "id": "skill_stacked_invocation",
        "class": "Skill",
        "label": "Stacked skill invocation: terminal stacks several skills; headless/SDK loads the first skill and passes the rest as arguments",
        "summary": "Official Skills documentation: in the interactive Claude Code prompt several skills can be stacked at the start of one message. In SDK or claude -p execution, Claude Code loads only the first skill; the remainder of the line becomes its arguments. Expansion stops at the first token that is not an inline user-invocable skill, and that token plus everything after it becomes argument text for every expanded skill.",
        "sources": [DOC_SKILLS],
        "anchor": "tool_plugin_skill",
        "relation": "integrates_with",
        "note": "Stacked invocation differs by interactive versus headless/SDK surface and mounts on the Skill/Plugin retrieval anchor; expansion stop rule comes from the official Skills page.",
        "attributes": {"headless_first_skill_only": True},
    },
    {
        "id": "skill_command_name_source_precedence",
        "class": "Skill",
        "label": "Skill command-name source precedence follows the skill layout: frontmatter name, directory name, added-directory name, plugin namespace or synced account name",
        "summary": "Official Skills documentation: the command shown in the /menu and typed to invoke a skill comes from the layout rather than a single universal field. Personal/project skills use frontmatter name or the skill directory name; nested or added-directory clashes use the relative added-directory path before the skill directory name; plugin skills retain the plugin prefix and use the frontmatter name for the final command segment; synced account skills retain their account-origin display rule. This entry records public naming precedence, not hidden resolution implementation.",
        "sources": [DOC_SKILLS],
        "anchor": "skill_workflow",
        "relation": "integrates_with",
        "note": "Command-name source precedence hangs on the reusable skill workflow anchor; layout-specific sources come from the official Skills naming table.",
        "attributes": {"sources": ["frontmatter name", "directory name", "added-directory name", "plugin namespace", "synced account display name"]},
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
            "license_status": "official-public-documentation-entry",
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
                "relation_label": relation_labels.get(entry["relation"], entry["relation"]),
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
