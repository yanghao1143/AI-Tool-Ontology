#!/usr/bin/env python3
"""20-minute phase round 3: add verified official plugin, mod, Approvals and SDK concepts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOCS = {
    "publish": "https://code.claude.com/docs/en/plugins/publish.md",
    "measure": "https://code.claude.com/docs/en/plugins/measure.md",
    "dependencies": "https://code.claude.com/docs/en/plugins/dependencies.md",
    "cli_hints": "https://code.claude.com/docs/en/plugins/cli-hints.md",
    "classifiers": "https://code.claude.com/docs/en/approvals-classifiers.md",
    "mod_api": "https://code.claude.com/docs/en/plugins/mods/api.md",
    "mod_events": "https://code.claude.com/docs/en/plugins/mods/events.md",
    "mod_test": "https://code.claude.com/docs/en/plugins/mods/test.md",
    "mod_interface": "https://code.claude.com/docs/en/plugins/mods/interface.md",
    "quickstart": "https://code.claude.com/docs/en/quickstart.md",
}

NEW = [
    {
        "id": "plugin_publish_distribution",
        "class": "Plugin",
        "label": "Plugin publish distribution: marketplace listing, folder/zip share and per-marketplace auto-update",
        "summary": "Official publish documentation: a plugin reaches users through a marketplace catalog, a sent folder, or a .zip; the plugin name and version are permanent release boundaries. Auto-update is a per-marketplace user-side background setting. This entry records public distribution routes only, not marketplace ranking, license, or compatibility claims.",
        "sources": [DOCS["publish"]],
        "anchor": "plugin_marketplace",
        "relation": "integrates_with",
        "note": "Distribution routes hang on the existing plugin marketplace catalog anchor.",
        "attributes": {
            "area": "plugin-publish-distribution",
            "routes": ["marketplace listing", "plugin folder", ".zip archive"],
            "update_boundary": "auto-update is a per-marketplace user-side setting",
        },
    },
    {
        "id": "plugin_cost_usage_measurement",
        "class": "Capability",
        "label": "Plugin cost and usage measurement: plugin details reports always-on and on-invoke token estimates",
        "summary": "Official measure documentation: claude plugin details inventories skills, agents, hooks, MCP servers and LSP servers, then separates always-on names and descriptions from per-invoke body cost. Token counts are estimates; hooks and MCP tool schemas do not receive the same per-component cost row.",
        "sources": [DOCS["measure"]],
        "anchor": "feat_plugin_eval",
        "relation": "depends_on",
        "note": "Cost measurement hangs on the existing plugin evaluation run anchor; evaluation and token estimation are separate documented concerns.",
        "attributes": {
            "area": "plugin-cost-usage-measurement",
            "command": "claude plugin details",
            "cost_split": ["always-on", "on-invoke"],
        },
    },
    {
        "id": "plugin_dependency_semver_range",
        "class": "Plugin",
        "label": "Plugin dependency version range: semver constraint, marketplace resolution and cross-marketplace allowlist",
        "summary": "Official dependencies documentation: a bare dependency string follows the version supplied by its marketplace; an object pins name, semver range such as ^2.0 or ~2.1.0, and optional marketplace. Pre-release ranges require an explicit pre-release suffix; cross-marketplace resolution follows an allowlist.",
        "sources": [DOCS["dependencies"]],
        "anchor": "feat_plugin_optional_dependencies",
        "relation": "integrates_with",
        "note": "Semver dependency constraints hang on the existing optional-dependency declaration entry.",
        "attributes": {
            "area": "plugin-dependency-semver-range",
            "manifest_key": "dependencies",
            "range_examples": ["^2.0", "~2.1.0", ">=1.4", "=2.1.0"],
        },
    },
    {
        "id": "plugin_cli_hint_tag",
        "class": "Capability",
        "label": "CLI plugin hint: claude-code-hint tag on stderr gates official-marketplace install prompt",
        "summary": "Official CLI hints documentation: a CLI or SDK running inside Claude Code may emit a one-line stderr <claude-code-hint /> tag; Claude removes the line before model context and shows a one-time install prompt. The mechanism applies to official-marketplace plugins only; CLAUDECODE and CLAUDE_CODE_CHILD_SESSION gate the emitter.",
        "sources": [DOCS["cli_hints"]],
        "anchor": "plugin_marketplace",
        "relation": "integrates_with",
        "note": "Hint-tag install prompt hangs on the official marketplace plugin grouping.",
        "attributes": {
            "area": "plugin-cli-hint-tag",
            "tag": "<claude-code-hint />",
            "channel": "stderr",
            "gate_variables": ["CLAUDECODE", "CLAUDE_CODE_CHILD_SESSION"],
        },
    },
    {
        "id": "approvals_custom_classifier",
        "class": "CIIntegration",
        "label": "Approvals classifier: named question, defined outputs, rule condition and per-run usage billing",
        "summary": "Official Approvals classifiers documentation: claude/code_review and claude/diff are built in; a custom classifier lives at .claude/classifiers/<name>/def.yml with prompt, model and outputs. Its answer feeds a rule condition; each model-calling run bills to the organization usage credits.",
        "sources": [DOCS["classifiers"]],
        "anchor": "doc_claude_approvals_check",
        "relation": "integrates_with",
        "note": "Classifier concept hangs on the existing Approvals PR check; rule conditions read the classifier answer.",
        "attributes": {
            "area": "approvals-classifier",
            "custom_path": ".claude/classifiers/<name>/def.yml",
            "builtin_classifiers": ["claude/code_review", "claude/diff"],
        },
    },
    {
        "id": "mods_api_command_tool_registration",
        "class": "Capability",
        "label": "Mods API: session.start registers user commands and Claude-callable tools with input schema",
        "summary": "Official Mods API documentation: a mod registers a command for the user or a tool for Claude in session.start; tool calls arrive through tool.call filtered by the full mcp__plugin__name identifier. The API exposes namespaces such as $.ui and $.fs; this entry records the public registration surface only.",
        "sources": [DOCS["mod_api"]],
        "anchor": "plugin_mod_hooks_module",
        "relation": "integrates_with",
        "note": "Mod API registration hangs on the existing Mod hook module anchor.",
        "attributes": {
            "area": "mods-api-command-tool-registration",
            "registration_hook": "session.start",
            "tool_name_prefix": "mcp__",
        },
    },
    {
        "id": "mod_event_middleware_observe_rewrite_answer",
        "class": "HookEvent",
        "label": "Mod event handler: observe unchanged, rewrite event copy, or answer in place via next middleware chain",
        "summary": "Official Mod events documentation: an on() handler receives the $ API, event e and next; it observes by returning next(e), rewrites by passing a modified event copy, or answers itself. Handlers form a middleware chain before Claude Code native behavior runs.",
        "sources": [DOCS["mod_events"]],
        "anchor": "doc_mod_event_matcher_filter",
        "relation": "integrates_with",
        "note": "Event middleware behavior hangs on the existing Mod event matcher filter anchor.",
        "attributes": {
            "area": "mod-event-middleware",
            "handler_arguments": ["$", "event", "next"],
            "handler_modes": ["observe", "rewrite", "answer"],
        },
    },
    {
        "id": "mod_test_kit_no_session_network",
        "class": "Capability",
        "label": "Mod test kit: fire events and stub answers with no session, sign-in, or network",
        "summary": "Official Mod test documentation: claude plugin test loads the mod, sends events through hooks and checks behavior; tests import claude-code/testing, use *.test.ts files, and the command exits 1 on failure for CI. No live session, login, or network connection is required.",
        "sources": [DOCS["mod_test"]],
        "anchor": "feat_plugin_eval",
        "relation": "integrates_with",
        "note": "Mod test kit hangs on the existing plugin evaluation run anchor; tests do not require a session or network.",
        "attributes": {
            "area": "mod-test-kit",
            "command": "claude plugin test",
            "test_module": "claude-code/testing",
            "test_suffix": ".test.ts",
            "ci_exit_code_on_failure": 1,
        },
    },
    {
        "id": "mod_render_site_interface_layout",
        "class": "Capability",
        "label": "Mod render sites: pane, prompt band, spinner and other UI locations supplied through ui.render",
        "summary": "Official Mod interface documentation: each drawable location is a render site; Claude Code fires ui.render before drawing it and the hook returns the element to draw. A pane sits beside the transcript in a wide terminal or above the prompt in a narrow one; state can persist across redraws and sessions.",
        "sources": [DOCS["mod_interface"]],
        "anchor": "plugin_mod_hooks_module",
        "relation": "integrates_with",
        "note": "Render-site layout hangs on the Mod hook module anchor; interface positions and state boundaries come from public documentation.",
        "attributes": {
            "area": "mod-render-site-interface-layout",
            "render_event": "ui.render",
            "render_sites": ["pane", "band above prompt", "spinner", "toast", "log line"],
        },
    },
    {
        "id": "sdk_quickstart_runtime_prerequisites",
        "class": "AgentSDK",
        "label": "Agent SDK quickstart prerequisites: Node.js 18.14+ or Python 3.10+ and language package install",
        "summary": "Official quickstart documentation: the Python or TypeScript Agent SDK project requires Node.js 18.14+ or Python 3.10+; TypeScript installs @anthropic-ai/claude-agent-sdk with tsx, Python uses uv or pip with claude-agent-sdk. This entry records public runtime prerequisites, not internal SDK implementation.",
        "sources": [DOCS["quickstart"]],
        "anchor": "agent_sdk_python",
        "relation": "integrates_with",
        "note": "SDK runtime prerequisites hang on the Python SDK anchor; TypeScript runtime and package are recorded in attributes.",
        "attributes": {
            "area": "sdk-quickstart-runtime-prerequisites",
            "node_minimum": "18.14+",
            "python_minimum": "3.10+",
            "typescript_package": "@anthropic-ai/claude-agent-sdk",
            "python_package": "claude-agent-sdk",
        },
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
