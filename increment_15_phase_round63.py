#!/usr/bin/env python3
"""15-minute phase round63: append verified official Mods admin/API concepts.

Rules:
- Re-read latest JSON before writing; dedupe by ID, label and relation triple.
- Only official public documentation sources; changelog entries tagged changelog-derived.
- Every new instance attaches to an existing anchor; no orphaned ABox record.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

ADMIN = "https://code.claude.com/docs/en/admin.md"
API = "https://code.claude.com/docs/en/api.md"
CHANGELOG = "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"

NEW = [
    {
        "id": "doc_admin_builtin_guard_sec_default",
        "class": "SecurityBoundary",
        "label": "Built-in guard `sec-default@builtin` (listed as `cc-plugin-sec-default`): policy Mod loaded ahead of every user Mod; fail-closed",
        "license_status": "official-public-docs-derived",
        "summary": "Official Manage-mods admin documentation: Claude Code loads a built-in Mod named sec-default@builtin ahead of every Mod a user installs; users cannot turn it off, and /plugin plus the debug log list it as cc-plugin-sec-default. It loads when the machine has managed settings or a managed-mcp.json file, or the session runs on Team/Enterprise /login credentials; API-key, Bedrock, Vertex and Foundry sessions load it only on a machine with managed settings or managed-mcp.json, and a long-lived CLAUDE_CODE_OAUTH_TOKEN session does not count as that login. The guard fails closed: if it cannot read managed settings it refuses every user Mod at load; if it cannot check deny rules for a call a user Mod approved, it refuses the call. Records the documented load-trigger and fail-closed boundary only; the guard source is public in the mods/sec-default directory of the Claude Code repository.",
        "sources": [ADMIN],
        "attributes": {
            "guard_id": "sec-default@builtin",
            "debug_listing_id": "cc-plugin-sec-default",
            "managed_settings_key": "pluginConfigs:cc-plugin-sec-default@builtin",
            "fail_closed": True,
            "source_repo_dir": "anthropics/claude-code mods/sec-default",
        },
        "anchor": "doc_mod_other_mods_plugin_register_event",
        "relation": "constrained_by",
        "note": "Built-in guard anchored to existing plugin.register Mod event entry; records load triggers and fail-closed semantics from official admin docs.",
    },
    {
        "id": "doc_admin_guard_allow_managed_mods_only",
        "class": "PermissionBoundary",
        "label": "`allowManagedModsOnly` guard option: refuse users' own Mods; only organization Mods and built-in Mods run their hooks",
        "license_status": "official-public-docs-derived",
        "summary": "Official admin documentation: allowManagedModsOnly is an option on the built-in guard, set in managed settings under pluginConfigs keyed by cc-plugin-sec-default@builtin. When true, Claude Code refuses every other Mod including one installed by the user or named with --plugin-dir; only the organization's Mods and Mods built into Claude Code run their hooks. Users' settings hooks, status lines and /goal keep working. The option is ignored in user, project, local or --settings files and applies only where the guard loads.",
        "sources": [ADMIN],
        "attributes": {"option": "allowManagedModsOnly", "scope": "managed-settings pluginConfigs", "kept_user_features": ["settings hooks", "status lines", "/goal"]},
        "anchor": "doc_mod_other_mods_plugin_register_event",
        "relation": "depends_on",
        "note": "Managed-only Mod policy option anchored to the built-in guard boundary.",
    },
    {
        "id": "doc_admin_guard_allow_mods_override_deny",
        "class": "PermissionBoundary",
        "label": "`allowModsToOverrideDenyRules` guard option: permit a user Mod's approval to pass a deny rule in the default guarded outcomes",
        "license_status": "official-public-docs-derived",
        "summary": "Official admin documentation: unset by default, deny rules take precedence over users' Mods. When allowModsToOverrideDenyRules is true, a user Mod that approves tool calls can approve a call past most of the guarded default outcomes, including a deny rule. Like allowManagedModsOnly the option lives in managed settings pluginConfigs under cc-plugin-sec-default@builtin, is ignored in other settings files, and applies only where the guard loads.",
        "sources": [ADMIN],
        "attributes": {"option": "allowModsToOverrideDenyRules", "default": "deny precedence over user Mods", "scope": "managed-settings pluginConfigs"},
        "anchor": "doc_mod_other_mods_plugin_register_event",
        "relation": "depends_on",
        "note": "Deny-override policy option anchored to the built-in guard boundary.",
    },
    {
        "id": "doc_mod_event_plugin_register",
        "class": "HookEvent",
        "label": "`plugin.register` Mod event: fired as each other Mod is about to load; carries e.tier, e.uses.calls and e.provides.modules",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods admin documentation: each time another Mod is about to load, a Mod receives the list printed by claude plugin validate in a plugin.register event. The event carries e.tier (prepend / user / append / builtin), e.uses.calls (the mods API method names its code calls) and e.provides.modules. A Mod in prependPlugins can read that list and refuse the Mod; on v2.1.326 or later it can leave out the hooks module and load the rest of the plugin by clearing provides.modules, while earlier versions refuse the plugin whole. Event hooks can also observe any mods API call by its method name without the $. prefix.",
        "sources": [ADMIN],
        "attributes": {"event": "plugin.register", "fields": ["e.tier", "e.uses.calls", "e.provides.modules"], "tiers": ["prepend", "user", "append", "builtin"], "min_version_partial_drop": "2.1.326"},
        "anchor": "hook_lifecycle",
        "relation": "integrates_with",
        "note": "plugin.register load-time event anchored to existing hook lifecycle capability.",
    },
    {
        "id": "doc_cli_plugin_validate",
        "class": "Tool",
        "label": "`claude plugin validate <dir>`: offline audit of a Mod's hooks: and calls: lines; default matcher key `plugin`",
        "license_status": "official-public-docs-derived",
        "summary": "Official admin documentation: claude plugin validate runs on a plugin directory without executing it. Output hooks: lines list the events the Mod receives; calls: lines list the mods API methods its code calls. A `default matcher key: plugin` note means the preceding hook skips other Mods' controls and drawings. Claude Code refuses to load a Mod that uses the mods API in a way this command cannot read. v2.1.323 or later wraps long manifests onto continuation lines.",
        "sources": [ADMIN],
        "attributes": {"command": "claude plugin validate", "output_lines": ["hooks:", "calls:"], "offline": True, "default_matcher_key": "plugin"},
        "anchor": "doc_mod_other_mods_plugin_register_event",
        "relation": "depends_on",
        "note": "Offline Mod capability audit command anchored to plugin.register event that consumes the same manifest list.",
    },
    {
        "id": "doc_mod_api_command_register",
        "class": "Capability",
        "label": "Mods API `$.command.register`: name, description, argumentHint, immediate and isTextDisplayOnly; taken name throws",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.command.register adds a user-slash command in the session.start hook alongside tool registration. Options: argumentHint shown after the command and a space; immediate: true lets the command run while Claude is working; isTextDisplayOnly: true on the returned text prints in the transcript without Claude reading it (before v2.1.326, or otherwise, Claude can read the text). Registering a name already used by a built-in command throws; the throwing hook is skipped, so commands should be registered last or wrapped in try/catch.",
        "sources": [API],
        "attributes": {"method": "$.command.register", "fields": ["name", "description", "argumentHint", "immediate", "isTextDisplayOnly"], "taken_name_behavior": "throws; hook skipped"},
        "anchor": "mods_api_command_tool_registration",
        "relation": "exposes",
        "note": "Command registration method anchored to existing session.start command/tool registration capability.",
    },
    {
        "id": "doc_mod_api_model_complete_fork",
        "class": "Capability",
        "label": "Mods API `$.model.complete` vs `$.model.fork`: standalone prompt request vs conversation repeated with appended prompt",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.model.complete sends the passed model and one user prompt, a short attribution system block plus optional system, and no project CLAUDE.md context or tools. $.model.fork({ prompt }) repeats the current conversation, appending the prompt as a user message; it keeps the session model and session system prompt, includes project context, and Claude's tools are exposed but the model cannot call them. Both calls use the session credentials and bill to the user plan, API key or cloud provider; a fork repeats the last request so the Claude API serves most of it from prompt cache while the conversation stays cached.",
        "sources": [API],
        "attributes": {"methods": ["$.model.complete", "$.model.fork"], "complete_context": "no CLAUDE.md/project context, no tools", "fork_context": "conversation so far, session system prompt, project context; tools not callable", "credentials": "session credentials; billed to plan/API key/cloud provider"},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "Model request methods anchored to existing Mods API model/background/session-messages capability.",
    },
    {
        "id": "doc_mod_api_wasm_compile",
        "class": "Capability",
        "label": "Mods API `$.wasm.compile`: load a file up to 64 MiB as a WebAssembly module; v2.1.326 or later",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.wasm.compile('./engine.wasm') turns a file of up to 64 MiB into a module passed to WebAssembly.instantiate. The path is a string literal relative to the calling file. Available on Claude Code v2.1.326 or later. Records the documented namespace method, size bound and version threshold only; no internal module structure.",
        "sources": [API],
        "attributes": {"method": "$.wasm.compile", "size_bound_mib": 64, "min_version": "2.1.326", "path_rule": "string literal, relative to calling file"},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "WASM compile namespace method anchored to existing Mods API capability entry.",
    },
    {
        "id": "doc_mod_api_fs_namespace",
        "class": "Capability",
        "label": "Mods API `$.fs`: read, write, exists, stat, list over files and directories; list is non-recursive",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.fs covers read(path), write(path, text), exists(path), stat(path) and list(path) on files and directories. In $.fs and $.process a relative path resolves against the session working directory, or that of the subagent whose event the hook handles. $.fs.list returns one directory's entries as { name, kind, size, isLink } and is not recursive. Mods reach these with the same permissions as the user running Claude Code; the hooks module itself has no Node APIs, timers, network or file access of its own.",
        "sources": [API],
        "attributes": {"namespace": "$.fs", "methods": ["read", "write", "exists", "stat", "list"], "list_recursive": False, "path_resolution": "session or subagent working directory"},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "Filesystem namespace anchored to existing Mods API capability entry.",
    },
    {
        "id": "doc_mod_api_process_namespace",
        "class": "Capability",
        "label": "Mods API `$.process.run` and `$.process.spawn`: argument-list command, no shell; spawn output withhold after exit is not undone",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.process.run(['git', 'status']) starts a command and resolves when it exits; it takes an argument list and uses no shell, resolving to { exitCode, stdout, stderr } whatever the exit code, and rejects if the program cannot start or is still running at the default 30-second timeout. $.process.spawn streams a long-running command's output. A Mod can refuse a $.process.spawn call after the command has produced output or exited; nothing the command did is undone. The rejection ends with `$.process.spawn started, and a plugin withheld its result:` (command still running; stopped) or `$.process.spawn ran, and a plugin withheld its result:` (command had exited).",
        "sources": [API],
        "attributes": {"namespace": "$.process", "methods": ["run", "spawn"], "shell": False, "default_timeout_seconds": 30, "spawn_withhold_undoable": False},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "Process namespace anchored to existing Mods API capability entry; records non-undoable spawn withhold boundary.",
    },
    {
        "id": "doc_mod_api_http_fetch_namespace",
        "class": "Capability",
        "label": "Mods API `$.http.fetch`: http/https request resolving to { status, ok, headers, text }; up to five redirects, origin-switch header drop",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.http.fetch(url, init) works over http or https and resolves to { status, ok, headers, text } once the body is read. It follows up to five redirects; on a redirect to a different origin it keeps only accept, accept-language, content-type and user-agent request headers and drops the rest, so a request depending on another header such as Authorization can fail after that redirect. Timeout and body-size limits are documented in the Mods reference limits section.",
        "sources": [API],
        "attributes": {"namespace": "$.http", "method": "fetch", "max_redirects": 5, "origin_switch_kept_headers": ["accept", "accept-language", "content-type", "user-agent"]},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "HTTP namespace anchored to existing Mods API capability entry; redirect header-drop boundary recorded.",
    },
    {
        "id": "doc_mod_api_store_namespace",
        "class": "Capability",
        "label": "Mods API `$.store`: plugin-private JSON key-value store kept between sessions",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.store is a JSON key-value store belonging to the plugin itself, kept between sessions. Records the documented namespace and persistence boundary only; stored keys, values and internal serialization are not part of this entry.",
        "sources": [API],
        "attributes": {"namespace": "$.store", "type": "plugin-private JSON key-value store", "persistence": "kept between sessions"},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "Store namespace anchored to existing Mods API capability entry.",
    },
    {
        "id": "doc_mod_api_env_namespace",
        "class": "Capability",
        "label": "Mods API `$.env.get` and `$.env.set`: read and write environment variables; name written as a string literal",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.env exposes get and set for environment variables; the name is written as a string literal. Records the documented namespace method pair and literal-name boundary only; specific environment variables and values are not enumerated here.",
        "sources": [API],
        "attributes": {"namespace": "$.env", "methods": ["get", "set"], "name_rule": "string literal"},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "Environment namespace anchored to existing Mods API capability entry.",
    },
    {
        "id": "doc_mod_api_settings_read",
        "class": "Capability",
        "label": "Mods API `$.settings.read()`: merged settings, one source, or one key; source user/project/local/flag/policy",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.settings.read() resolves to all settings merged by precedence as one object whose top-level keys match a settings.json file (such as permissions and hooks). Pass { source } to read one source, { key } to read one key in the merged settings, or both. Source names: user (~/.claude/settings.json), project (.claude/settings.json), local (.claude/settings.local.json), flag (--settings and SDK inline settings), policy (managed settings). The key argument requires Claude Code v2.1.304 or later; key is a top-level key, not a dotted nested path.",
        "sources": [API],
        "attributes": {"method": "$.settings.read", "sources": ["user", "project", "local", "flag", "policy"], "key_min_version": "2.1.304", "key_rule": "top-level key, not dotted nested path"},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "Settings read method anchored to existing Mods API capability entry.",
    },
    {
        "id": "doc_mod_api_session_messages_usage",
        "class": "Capability",
        "label": "Mods API `$.session.messages()` transcript list and `$.session.usage()` context-window use and plan limits",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.session.messages() returns the transcript as a list of { role, text, toolUses }, along with the working directory, model and more. $.session.usage() returns context-window use and plan limits. Records the documented read-only session accessors only; transcript contents and internal usage accounting are not part of this entry.",
        "sources": [API],
        "attributes": {"namespace": "$.session", "methods": ["messages", "usage"], "messages_shape": "{ role, text, toolUses }"},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "Session read accessors anchored to existing Mods API session-messages capability entry.",
    },
    {
        "id": "doc_mod_api_mcp_call_namespace",
        "class": "Capability",
        "label": "Mods API `$.mcp.call`: call a tool on a connected MCP server from a Mod hook",
        "license_status": "official-public-docs-derived",
        "summary": "Official Mods API documentation: $.mcp.call invokes a tool on a connected MCP server from inside a Mod. Like $.tool.call it can skip permission rules, permission prompts, a hook's ask and the auto-mode classifier by default under the guard boundary documented in admin.md. Records the documented namespace method and permission-skip boundary only; server connection details stay with existing MCP entries.",
        "sources": [API],
        "attributes": {"namespace": "$.mcp", "method": "call", "target": "connected MCP server tool"},
        "anchor": "doc_mod_api_model_background_session_messages",
        "relation": "exposes",
        "note": "MCP call namespace anchored to existing Mods API capability entry.",
    },
    {
        "id": "entry_2_1_332_vscode_second_logout_success",
        "class": "Surface",
        "label": "2.1.332 VS Code: second Logout in same window no longer reports success while first run still active; failure adds Show logs button",
        "license_status": "official-changelog-derived-entry",
        "summary": "Official CHANGELOG 2.1.332 VS Code fix: a second Logout in the same window previously reported success while the first logout was still running; the fix removes that false success, and the error shown when logout fails now includes a Show logs button. Records the changelog-described UI behavior and boundary only; no internal sign-out protocol fields.",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "surface": "VS Code", "fix": "second concurrent logout false-success; Show logs button on failure error"},
        "anchor": "surface_vscode",
        "relation": "exposes",
        "note": "VS Code changelog fix anchored to existing VS Code surface entry.",
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    existing_instances = {i["id"]: i for i in data["instances"]}
    existing_labels = {i["label"].lower() for i in data["instances"]}
    existing_relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    anchor_ids = set(existing_instances)

    added_instances = []
    added_relations = []

    for item in NEW:
        if item["id"] in existing_instances:
            continue
        if item["label"].lower() in existing_labels:
            continue
        anchor = item["anchor"]
        if anchor not in anchor_ids:
            raise SystemExit(f"Missing anchor: {anchor}")

        instance = {
            "id": item["id"],
            "class": item["class"],
            "label": item["label"],
            "license_status": item["license_status"],
            "summary": item["summary"],
            "sources": item["sources"],
            "attributes": item["attributes"],
        }
        data["instances"].append(instance)
        existing_instances[item["id"]] = instance
        added_instances.append(instance)

        triple = (item["id"], item["relation"], anchor)
        if triple not in existing_relations:
            anchor_rec = next(i for i in data["instances"] if i["id"] == anchor)
            relation = {
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": item["relation"],
                "relation_label": item["relation"],
                "target_id": anchor,
                "target_label": anchor_rec["label"],
                "channel_or_note": item["note"],
            }
            data["relations"].append(relation)
            existing_relations.add(triple)
            added_relations.append(relation)

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(added_instances)} relations={len(added_relations)}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
