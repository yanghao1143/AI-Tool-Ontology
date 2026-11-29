#!/usr/bin/env python3
"""15-phase round 60: merge verified Agent SDK documentation-surface increment."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_ROOT = "https://code.claude.com/docs/en/agent-sdk/"

instances = [
    {
        "id": "doc_sdk_overview_page",
        "class": "AgentSDK",
        "label": "Agent SDK overview: product comparison surface and SDK capability inventory",
        "license_status": "official-public-docs-derived",
        "permissions": "Public documentation surface; SDK application deployment, model access and CLI binary usage remain governed by the SDK and commercial terms documented for each component.",
        "summary": "Official Agent SDK overview: an SDK-embedded agent plans its own steps and calls tools to read files, run commands or edit code. The page compares the Agent SDK with the CLI, Client SDK and Managed Agents on who runs the agent, built-in features and access path. This entry records the documentation surface and comparison boundary only; it does not infer source availability beyond the public SDK packaging.",
        "sources": [DOC_ROOT + "overview.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "overview.md"},
    },
    {
        "id": "doc_sdk_quickstart_page",
        "class": "AgentSDK",
        "label": "Agent SDK quickstart: prerequisites, setup and first bug-fixing agent workflow",
        "license_status": "official-public-docs-derived",
        "permissions": "Public quickstart workflow; installed SDK packages, API credentials and repository access still follow the host project's normal installation and permission rules.",
        "summary": "Official Agent SDK quickstart: Node.js 18.14+ or Python 3.10+ are prerequisites; the setup builds a first agent that reads code, finds bugs and fixes them. The entry records the documented quickstart path and its tools/key-concept boundary, not internal agent scheduling or SDK package internals.",
        "sources": [DOC_ROOT + "quickstart.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "quickstart.md"},
    },
    {
        "id": "doc_sdk_troubleshooting_page",
        "class": "AgentSDK",
        "label": "Agent SDK troubleshooting: CLI startup, process exit, stream and structured-output failure reference",
        "license_status": "official-public-docs-derived",
        "permissions": "Public failure-type reference; troubleshooting does not grant process, file, network or credential access beyond the host SDK session policy.",
        "summary": "Official Agent SDK troubleshooting page groups reported failures into CLI startup, CLI process exit, large tool calls or results, streaming input and structured-output problems. The entry preserves these public failure categories and their recovery boundary; internal process wiring, error-code storage and unsupported provider internals are not modeled.",
        "sources": [DOC_ROOT + "troubleshooting.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "troubleshooting.md"},
    },
    {
        "id": "doc_sdk_examples_page",
        "class": "AgentSDK",
        "label": "Agent SDK examples: minimal demos, complete applications, cookbook recipes and reference implementations",
        "license_status": "official-public-docs-derived",
        "permissions": "Public example and recipe routing; cloned demos and reference implementations must be checked under their own licenses and repository access rules before reuse.",
        "summary": "Official SDK examples page routes developers to runnable demo projects, local-development applications, complete reference implementations and Python cookbook recipes progressing from a simple research agent to multi-agent systems. This entry records the public discovery surface; it does not claim bundled demos are open-source or free to redistribute.",
        "sources": [DOC_ROOT + "examples.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "examples.md"},
    },
    {
        "id": "doc_sdk_agent_loop_page",
        "class": "AgentSDK",
        "label": "Agent SDK agent loop: autonomous cycle, turns, messages, tool execution and session continuity",
        "license_status": "official-public-docs-derived",
        "permissions": "Public loop contract; turn count, budget, reasoning depth and tool approval controls remain set on the documented SDK options and enforced by the host session policy.",
        "summary": "Official agent-loop documentation: the SDK embeds Claude Code's autonomous loop in a host application; each turn produces output, executes tool calls when present, and feeds tool results back to Claude without yielding control to host code. The entry records message lifecycle, tool execution, context-window continuity and ResultMessage termination boundary; internal loop scheduling and cache implementation are not modeled.",
        "sources": [DOC_ROOT + "agent-loop.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "agent-loop.md"},
    },
    {
        "id": "doc_sdk_claude_features_page",
        "class": "AgentSDK",
        "label": "Claude Code features in SDK: setting sources, project instructions, on-demand skills and filesystem/programmatic hooks",
        "license_status": "official-public-docs-derived",
        "permissions": "Public feature-loading boundary; filesystem settings, project instructions, skills and hooks loaded through SDK sources remain subject to session permissions and the documented setting-source scope.",
        "summary": "Official SDK features page: SDK agents share the Claude Code foundation and receive filesystem-based project instructions, rules, skills and hooks. settingSources/setting_sources controls which filesystem settings load; filesystem hooks and programmatic hooks run side by side. The entry records these public feature-loading boundaries, not hidden configuration storage or hook runtime internals.",
        "sources": [DOC_ROOT + "claude-code-features.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "claude-code-features.md"},
    },
    {
        "id": "doc_sdk_sessions_page",
        "class": "AgentSDK",
        "label": "Agent SDK sessions: continue, resume, fork, session ID capture and cross-host continuity",
        "license_status": "official-public-docs-derived",
        "permissions": "Public session-lifecycle boundary; session continuation, resume and fork do not bypass transcript, workspace or host permission controls.",
        "summary": "Official SDK sessions documentation covers choosing between continue, resume and fork, automatic session management for Python ClaudeSDKClient and TypeScript continue mode, session options with query(), captured session ID, resume by ID, fork to explore alternatives and resume across hosts. The entry records these public continuity paths; transcript storage details and external adapter internals are handled by separate session-storage entries.",
        "sources": [DOC_ROOT + "sessions.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "sessions.md"},
    },
    {
        "id": "doc_sdk_user_input_page",
        "class": "AgentSDK",
        "label": "Agent SDK user input: approval-request handling, clarifying questions, option previews and free-text response flow",
        "license_status": "official-public-docs-derived",
        "permissions": "Public input-handling flow; approval decisions and clarifying answers remain host-application controlled and do not change underlying tool, directory or network permissions.",
        "summary": "Official SDK user-input documentation detects when Claude needs input, handles tool approval requests through the callback flow, and responds to clarifying questions with the documented question format, TypeScript option previews and optional free-text input. The entry records this public approval-and-question boundary; the dummy-stream workaround, internal prompt rendering and host authentication internals are not expanded here.",
        "sources": [DOC_ROOT + "user-input.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "user-input.md"},
    },
    {
        "id": "doc_sdk_external_mcp_page",
        "class": "Protocol",
        "label": "Agent SDK MCP connection: server configuration, transport, permission, tool search, authentication and error boundary",
        "license_status": "official-public-docs-derived",
        "permissions": "Public MCP integration boundary; MCP tools require explicit permission, and credentials passed in server configuration remain protected by the SDK session and host policy.",
        "summary": "Official SDK MCP page connects agents to external tools and data sources through the Model Context Protocol. MCP servers can be configured in query() code or a .mcp.json file loaded through settingSources; the page covers session-start connection timing, explicit MCP tool permission, transport types, tool search for large tool sets, authentication and connection failure handling. This entry records the SDK-facing protocol boundary, not MCP server internals or stored secrets.",
        "sources": [DOC_ROOT + "mcp.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "mcp.md"},
    },
    {
        "id": "doc_sdk_subagents_page",
        "class": "AgentSDK",
        "label": "Agent SDK subagents: AgentDefinition, filesystem definitions, invocation, inheritance, restrictions and resume",
        "license_status": "official-public-docs-derived",
        "permissions": "Public subagent definition and invocation boundary; inherited context, tool restrictions, depth, concurrency and spend limits remain governed by the SDK configuration and session permission policy.",
        "summary": "Official SDK subagents documentation covers benefits, programmatic AgentDefinition configuration and filesystem-based definitions, whether Claude waits for subagents, what subagents inherit, automatic and explicit invocation, forked subagents, dynamic configuration, invocation detection, resuming subagents, tool restrictions and depth/concurrency/spend caps. The entry records the public subagent boundary; isolated transcript internals are not modeled here.",
        "sources": [DOC_ROOT + "subagents.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "subagents.md"},
    },
    {
        "id": "doc_sdk_system_prompt_page",
        "class": "AgentSDK",
        "label": "Agent SDK system prompts: preset, CLAUDE.md, output style, append, custom prompt and mid-session update",
        "license_status": "official-public-docs-derived",
        "permissions": "Public prompt-customization boundary; prompt changes do not override permission rules, settings files or the model/provider policy enforced by the host application.",
        "summary": "Official modifying-system-prompts documentation compares starting from the claude_code preset, project-level CLAUDE.md instructions, persistent output styles, appending to the preset, and fully custom system prompts. It also covers caching a custom prompt's static part, updating an existing session's prompt, turning recording off during wording iteration and context Claude Code adds outside the system prompt. The entry records public approaches only, not prompt composition internals or model reasoning.",
        "sources": [DOC_ROOT + "modifying-system-prompts.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "modifying-system-prompts.md"},
    },
    {
        "id": "doc_sdk_skills_page",
        "class": "PluginSkill",
        "label": "Agent SDK skills: discovery, allowlist, command dispatch, /compact, /clear and tool pre-approval",
        "license_status": "official-public-docs-derived",
        "permissions": "Public skill workflow; restricting available skills and pre-approving skill tools still leaves execution bounded by the SDK session permissions and declared tool policy.",
        "summary": "Official SDK skills documentation explains how skills work in the Agent SDK, setting up a session and confirming loaded skills, allowing only specific skills, discovering and dispatching commands by name, compacting history with /compact and resetting context with /clear, creating skills by discovery level, and pre-approving tools for skills. The entry records the public skill-discovery and command boundary; skill file internals and unresolved-not-loaded troubleshooting are separate evidence-backed records where present.",
        "sources": [DOC_ROOT + "skills.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "skills.md"},
    },
    {
        "id": "doc_sdk_plugins_page",
        "class": "PluginSkill",
        "label": "Agent SDK plugins: loading, path specifications, running-session reload, added plugins and installation verification",
        "license_status": "official-public-docs-derived",
        "permissions": "Public plugin-loading boundary; plugin sources, enabled components and installed plugin verification remain subject to SDK session configuration and host trust/permission policy.",
        "summary": "Official SDK plugins documentation covers loading plugins, path specifications, reloading plugins in a running session, adding plugins to a running session, verifying installation, using plugin skills, the complete example, plugin structure reference and multiple plugin sources. The entry records this public loading and verification surface; plugin package internals, marketplace provenance and installation failure internals are not inferred beyond the documented page.",
        "sources": [DOC_ROOT + "plugins.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "plugins.md"},
    },
    {
        "id": "doc_sdk_permissions_page",
        "class": "PermissionBoundary",
        "label": "Agent SDK permissions: evaluation flow, allow/deny rules and permission-mode boundary",
        "license_status": "official-public-docs-derived",
        "permissions": "Public permission evaluation boundary; rules and modes constrain tool calls, but permission enforcement remains outside the model and follows the configured SDK host policy.",
        "summary": "Official SDK permissions documentation describes how Claude requests a tool and how each evaluation step can decide the call, send it to the canUseTool callback, or pass it onward. allowedTools/disallowedTools and allowed_tools/disallowed_tools populate allow and deny rule lists; permission modes provide global control and can be set at query() time or changed dynamically in streaming sessions. The entry records this public permission boundary, not policy storage or hidden classification internals.",
        "sources": [DOC_ROOT + "permissions.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "permissions.md"},
    },
    {
        "id": "doc_sdk_hooks_page",
        "class": "HookEvent",
        "label": "Agent SDK hooks: callback functions, available events, matchers, configuration and interception examples",
        "license_status": "official-public-docs-derived",
        "permissions": "Public hook-callback boundary; hook callbacks observe, rewrite or intercept documented events, and do not grant filesystem, command or network permissions beyond the session policy.",
        "summary": "Official SDK hooks documentation defines callbacks fired on agent events such as a tool being called, a tool returning, a subagent starting or stopping, idle state or execution stopping. Hooks are configured in the agent options hooks field; the page covers available events, matchers, callback inputs and outputs, asynchronous output, failure-blocking behavior and examples such as modifying tool input, adding context, blocking a tool, auto-approving specific tools, registering multiple hooks, filtering multi-tool matchers and tracking subagent activity. The entry records the public interception surface only.",
        "sources": [DOC_ROOT + "hooks.md"],
        "attributes": {"origin": "official-public-docs", "concept": "documentation-surface", "page": "hooks.md"},
    },
]

# Mount each documentation surface under the corresponding existing SDK capability anchor.
relations = [
    ("sdk_cap_builtin_tools", "integrates_with", "doc_sdk_overview_page", "SDK built-in tool capability references the Agent SDK overview and comparison surface."),
    ("sdk_cap_builtin_tools", "integrates_with", "doc_sdk_quickstart_page", "SDK built-in tool capability references the quickstart first-agent workflow."),
    ("sdk_cap_builtin_tools", "integrates_with", "doc_sdk_examples_page", "SDK built-in tool capability references SDK demos, recipes and reference implementations."),
    ("sdk_cap_builtin_tools", "integrates_with", "doc_sdk_agent_loop_page", "SDK built-in tool capability references the autonomous agent loop and tool-execution cycle."),
    ("sdk_cap_hooks", "integrates_with", "doc_sdk_claude_features_page", "SDK hook capability references the filesystem and programmatic feature-loading documentation page."),
    ("sdk_cap_hooks", "integrates_with", "doc_sdk_hooks_page", "SDK hook capability mounts the SDK callback, event, matcher and interception documentation surface."),
    ("sdk_cap_subagents", "integrates_with", "doc_sdk_subagents_page", "SDK subagent capability mounts the SDK definition, invocation, inheritance and restriction documentation surface."),
    ("sdk_cap_permissions", "integrates_with", "doc_sdk_user_input_page", "SDK permission capability links approval-request and clarifying-question input handling."),
    ("sdk_cap_permissions", "integrates_with", "doc_sdk_permissions_page", "SDK permission capability mounts the SDK evaluation-flow, rule-list and mode boundary documentation surface."),
    ("sdk_cap_sessions", "integrates_with", "doc_sdk_troubleshooting_page", "SDK session capability references SDK process, startup, stream and structured-output troubleshooting categories."),
    ("sdk_cap_sessions", "integrates_with", "doc_sdk_sessions_page", "SDK session capability mounts the continue, resume, fork and cross-host continuity documentation surface."),
    ("sdk_cap_skills_memory", "integrates_with", "doc_sdk_system_prompt_page", "SDK skill and memory capability links system-prompt preset, CLAUDE.md, style and custom prompt approaches."),
    ("sdk_cap_skills_memory", "integrates_with", "doc_sdk_skills_page", "SDK skill capability mounts the SDK skill discovery, allowlist, dispatch and pre-approval documentation surface."),
    ("sdk_cap_plugins", "integrates_with", "doc_sdk_plugins_page", "SDK plugin capability mounts the SDK plugin loading, reload, path and verification documentation surface."),
    ("sdk_external_tools_mcp", "connects_via", "doc_sdk_external_mcp_page", "SDK external-tool capability references the SDK-facing MCP configuration, transport, permission, tool-search and authentication boundary."),
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_inst = {item["id"]: item for item in ontology.get("instances", [])}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]): r for r in ontology.get("relations", [])}

    added_inst = 0
    added_rel = 0
    for item in instances:
        if item["id"] not in existing_inst:
            existing_inst[item["id"]] = item
            added_inst += 1
    for source_id, relation, target_id, note in relations:
        key = (source_id, relation, target_id)
        if key not in existing_rel:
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
