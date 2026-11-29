#!/usr/bin/env python3
"""15-minute phase: add official glossary concepts not yet represented."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
GLOSSARY = "https://code.claude.com/docs/en/glossary.md"

NEW = [
    {
        "id": "glossary_agentic_harness",
        "class": "Capability",
        "label": "Agentic harness: tools, context management and execution environment around the model",
        "summary": "Official glossary: the harness supplies file access, shell execution, permission gating, memory loading and the loop that chains actions. Claude Code is the harness; Claude is the model inside it. This records the public boundary between model and harness, not internal source structure.",
        "sources": [GLOSSARY],
        "anchor": "doc_sdk_agent_loop_message_types",
        "relation": "integrates_with",
        "note": "Harness concept hangs on the SDK agent-loop message-type anchor.",
        "attributes": {"area": "glossary-agentic-harness"},
    },
    {
        "id": "glossary_agentic_loop",
        "class": "Capability",
        "label": "Agentic loop: gather context, act, verify, repeat until done",
        "summary": "Official glossary: every task follows the context-gather, action, verify cycle; each tool result informs the next step. Hooks, skills and MCP plug into specific loop phases. The loop is observable public workflow, not a disclosed scheduler or algorithm.",
        "sources": [GLOSSARY],
        "anchor": "doc_sdk_agent_loop_message_types",
        "relation": "integrates_with",
        "note": "Agent loop concept hangs on the existing SDK loop anchor.",
        "attributes": {"area": "glossary-agentic-loop", "phases": ["gather context", "take action", "verify results", "repeat"]},
    },
    {
        "id": "glossary_system_prompt",
        "class": "Capability",
        "label": "System prompt: pre-request instructions for tools, safety and response format",
        "summary": "Official glossary: system prompt precedes every request and explains tool use, safe behavior and response formatting. CLAUDE.md and output-style instructions are delivered as conversation system reminders rather than included in the system prompt.",
        "sources": [GLOSSARY],
        "anchor": "cli_system_prompt_flags",
        "relation": "integrates_with",
        "note": "System prompt definition hangs on the existing system-prompt CLI flag anchor.",
        "attributes": {"area": "glossary-system-prompt"},
    },
    {
        "id": "glossary_system_reminder",
        "class": "Capability",
        "label": "System reminder: harness-injected conversation context beyond the system prompt",
        "summary": "Official glossary: the harness inserts reminders during a session, including CLAUDE.md files, output-style instructions, Hook additionalContext, available skills, on-disk change notes and attribution lines. Users do not send reminders themselves.",
        "sources": [GLOSSARY],
        "anchor": "cli_system_prompt_flags",
        "relation": "integrates_with",
        "note": "System reminder boundary hangs on the system-prompt anchor that separates prompt layers.",
        "attributes": {"area": "glossary-system-reminder"},
    },
    {
        "id": "glossary_project_trust",
        "class": "SecurityBoundary",
        "label": "Project trust: directory approval before repository configuration loads",
        "summary": "Official glossary: a directory is accepted before Claude Code loads its configuration; acceptance is saved per project directory except the home directory, where trust lasts only the current session. Untrusted project allow rules and marketplaces are withheld.",
        "sources": [GLOSSARY],
        "anchor": "doc_perm_workspace_trust_home_session_only_no_disk",
        "relation": "constrained_by",
        "note": "Project trust concept hangs on the existing home-directory trust boundary anchor.",
        "attributes": {"area": "glossary-project-trust"},
    },
    {
        "id": "glossary_prompt_injection",
        "class": "SecurityBoundary",
        "label": "Prompt injection: hostile instructions embedded in files, web pages or tool results",
        "summary": "Official glossary: injected instructions attempt to redirect Claude toward actions not requested by the user. Defenses documented publicly include the permission system, command-injection detection, trust verification and, in auto mode, a server-side probe/classifier over tool results.",
        "sources": [GLOSSARY],
        "anchor": "doc_subagent_output_report_scan",
        "relation": "constrained_by",
        "note": "Prompt-injection threat boundary hangs on the existing report-scan security anchor.",
        "attributes": {"area": "glossary-prompt-injection"},
    },
    {
        "id": "glossary_verification_loop",
        "class": "Capability",
        "label": "Verification loop: iterate until a supplied check passes instead of trusting a plausible result",
        "summary": "Official glossary: a supplied check such as a test suite, build or screenshot comparison lets the session keep iterating until it passes. A verification loop is the prerequisite for /goal, unattended runs and dynamic workflows; without one, the agent alone decides it is finished.",
        "sources": [GLOSSARY],
        "anchor": "bp_goal_condition",
        "relation": "integrates_with",
        "note": "Verification-loop prerequisite hangs on the existing goal condition-check anchor.",
        "attributes": {"area": "glossary-verification-loop", "prerequisite_for": ["/goal", "unattended runs", "dynamic workflows"]},
    },
    {
        "id": "glossary_bundled_skills",
        "class": "Skill",
        "label": "Bundled skills: prompt-based playbooks included with Claude Code",
        "summary": "Official glossary: bundled skills such as /batch, /code-review, /debug and /loop differ from fixed-logic built-in commands; they give Claude a detailed prompt that can spawn agents, read files and adapt to the codebase.",
        "sources": [GLOSSARY],
        "anchor": "doc_workflow_bundled",
        "relation": "integrates_with",
        "note": "Bundled skill concept hangs on the existing bundled-workflow anchor.",
        "attributes": {"area": "glossary-bundled-skills", "examples": ["/batch", "/code-review", "/debug", "/loop"]},
    },
    {
        "id": "glossary_settings_layers",
        "class": "Capability",
        "label": "Settings layers: managed policy, --settings, local, shared project and user precedence",
        "summary": "Official glossary: configuration is read as a hierarchy; most lists such as permissions.allow merge across files rather than overriding wholesale. This entry records the public layer order and merge boundary, not a hidden settings parser.",
        "sources": [GLOSSARY],
        "anchor": "settings_precedence",
        "relation": "integrates_with",
        "note": "Settings-layer concept hangs on the existing precedence-stack anchor.",
        "attributes": {"area": "glossary-settings-layers", "precedence": ["managed policy", "--settings", "settings.local.json", "project settings.json", "user settings.json"]},
    },
    {
        "id": "glossary_permission_rule",
        "class": "PermissionMode",
        "label": "Permission rule: allow/ask/deny entry matched by tool name and argument pattern",
        "summary": "Official glossary: rules evaluate deny→ask→allow with first match winning; permission rules are fine-grained controls layered above the broader permission mode. Existing rule records cover name wildcards and input-parameter matching.",
        "sources": [GLOSSARY],
        "anchor": "perm_rule_eval_order",
        "relation": "integrates_with",
        "note": "Canonical permission-rule concept hangs on the existing rule evaluation-order anchor.",
        "attributes": {"area": "glossary-permission-rule", "evaluation_order": ["deny", "ask", "allow"]},
    },
    {
        "id": "glossary_worktree_isolation",
        "class": "IntegrationArtifact",
        "label": "Worktree isolation: separate git worktree directory and branch for parallel edits",
        "summary": "Official glossary: enabling worktree isolation runs Claude in a separate git worktree under .claude/worktrees/, with changes kept on a separate branch and directory so parallel agents edit their own file copy.",
        "sources": [GLOSSARY],
        "anchor": "doc_worktree_parallel_isolated_sessions",
        "relation": "integrates_with",
        "note": "Canonical worktree-isolation concept hangs on the existing parallel-worktree workflow anchor.",
        "attributes": {"area": "glossary-worktree-isolation", "directory": ".claude/worktrees/"},
    },
    {
        "id": "glossary_cloud_session",
        "class": "Session",
        "label": "Cloud session: session kept running on cloud infrastructure after the laptop closes",
        "summary": "Official glossary: a cloud session runs on Anthropic-managed infrastructure by default, or an organization-operated self-hosted environment; a local session on terminal/IDE/Desktop uses the machine itself. Remote Control continues a local session from another device and differs from a cloud sandbox session.",
        "sources": [GLOSSARY],
        "anchor": "doc_mcp_task_cloud_session_availability",
        "relation": "integrates_with",
        "note": "Cloud session concept hangs on the existing cloud-session availability anchor; Remote Control distinction is recorded in the summary.",
        "attributes": {"area": "glossary-cloud-session", "contrast": "Remote Control keeps files and execution on the local machine; the interface is remote."},
    },
    {
        "id": "glossary_account_connector",
        "class": "Protocol",
        "label": "Connector: claude.ai-account MCP server shown beside locally configured servers",
        "summary": "Official glossary: a connector is an MCP server added to the claude.ai account rather than configured in Claude Code; after account sign-in it appears in /mcp alongside local servers. Organizations can provision connectors and apply per-tool controls.",
        "sources": [GLOSSARY],
        "anchor": "setting_disable_connectors",
        "relation": "integrates_with",
        "note": "Account-connector concept hangs on the existing connector-disable setting anchor.",
        "attributes": {"area": "glossary-account-connector", "server_kind": "MCP server"},
    },
    {
        "id": "glossary_mcp_tool_search",
        "class": "Capability",
        "label": "MCP Tool Search: defer full MCP tool schemas until a tool is needed",
        "summary": "Official glossary: startup loads only tool names and server instructions; Claude fetches the full schema on demand when it decides to use a specific tool, keeping idle MCP servers from consuming context. This public deferral boundary complements the existing on-demand tool-search optimization record.",
        "sources": [GLOSSARY],
        "anchor": "doc_sdk_tool_search_deferral_optimization_limit",
        "relation": "integrates_with",
        "note": "MCP Tool Search canonical concept hangs on the existing tool-search deferral anchor.",
        "attributes": {"area": "glossary-mcp-tool-search", "startup_loaded": ["tool names", "server instructions"]},
    },
    {
        "id": "glossary_sandboxing",
        "class": "SecurityBoundary",
        "label": "Sandboxing: OS-level filesystem and network isolation for the Bash tool",
        "summary": "Official glossary: commands run inside an upfront-defined boundary; sandboxing is a separate layer from permission rules. Existing sandbox records break out filesystem isolation, protected paths, network isolation, OS enforcement, credential masking, excluded commands and unavailable-fail behavior.",
        "sources": [GLOSSARY],
        "anchor": "doc_sandbox_filesystem_isolation",
        "relation": "constrained_by",
        "note": "Canonical sandboxing boundary hangs on the existing filesystem-isolation sandbox anchor.",
        "attributes": {"area": "glossary-sandboxing", "separate_from": "permission rules"},
    },
    {
        "id": "entry_2_1_332_dictated_text_10000_characters_preserved",
        "class": "Capability",
        "label": "Dictated text past 10,000 characters no longer lost",
        "summary": "Official changelog 2.1.332 bug fix: dictated text past 10,000 characters was previously lost; this entry records the public character-length preservation boundary only, not audio processing internals.",
        "sources": ["https://code.claude.com/docs/en/changelog"],
        "anchor": "cap_voice_dictation",
        "relation": "integrates_with",
        "note": "Dictation length fix hangs on the existing voice dictation capability anchor.",
        "attributes": {"version": "2.1.332", "area": "voice-dictation-character-limit", "limit_characters": 10000},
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
