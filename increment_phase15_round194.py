#!/usr/bin/env python3
"""Phase 15 round 194: append verified plugin eval fixture and MCP mock concepts."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

EVALS = "https://code.claude.com/docs/en/plugin-evals"

new_instances = [
    {
        "id": "doc_plugin_eval_case_fixture_context_block",
        "class": "Capability",
        "label": "Plugin eval fixture context block: case.yaml scaffold_script, history_file transcript and add_dirs seed repeatable case files and conversation state",
        "license_status": "official-public-docs-derived",
        "summary": "Official plugin-evals documentation: when a case needs more than a prompt, a case.yaml beside prompt.md carries a context block. scaffold_script names a Bash fixture script that runs as the user outside the agent sandbox and only when --scaffold is passed; history_file points to a .jsonl transcript continued as the next user turn; add_dirs lists fixture directories readable during the run. case.yaml also requires schema_version and name. Fixture setup keeps runs repeatable; project configuration written by the scaffold script is not loaded because runs are isolated.",
        "sources": [EVALS],
        "attributes": {
            "topic": "plugin-eval-fixtures",
            "boundary": "case-level fixture and conversation seeding; internal plugin source layout remains outside the public ontology",
        },
    },
    {
        "id": "doc_plugin_eval_mock_mcp_server_substitute_layout",
        "class": "Tool",
        "label": "Eval MCP mock layout: per-tool Markdown file under evals/mocks/<server>/<tool>.md registers a substitute server answering mocked tools without a tool grant",
        "license_status": "official-public-docs-derived",
        "summary": "Official plugin-evals documentation: a plugin whose skills call MCP tools can be evaluated without the real service. One Markdown mock file per tool sits under evals/mocks/<server>/<tool>.md for the suite, or under a case-local mocks/ directory. Claude Code registers the substitute under the server's own name; a mocked tool answers from the file and is allowed without an --allow-tools grant, while a tool with no mock file is unavailable. The plugin's real MCP servers do not start unless a real-server flag is passed.",
        "sources": [EVALS],
        "attributes": {
            "topic": "plugin-eval-mock-mcp",
            "boundary": "mock file layout and substitute-server registration; mock bodies are public example responses, not internal server implementation",
        },
    },
    {
        "id": "doc_plugin_eval_mock_expect_error_agent_type_input_assertion",
        "class": "Capability",
        "label": "Eval MCP mock controls: expect guards input, error:true returns a tool error, type:agent answers through the judge model under a four-times-max-turns shared budget",
        "license_status": "official-public-docs-derived",
        "summary": "Official plugin-evals documentation: a mock file's expect block guards the call input; a violating call aborts the run with score 0 and records why. error:true returns the body as a tool error instead of a normal answer. type:agent makes the judge model answer as the server from the body instructions. Agent mocks share one per-run budget of four times the case's max_turns; a call past that budget aborts the run with score 0. Mock files may substitute call input fields and referenced fixture file contents.",
        "sources": [EVALS],
        "attributes": {
            "topic": "plugin-eval-mock-controls",
            "boundary": "mock input assertion, error shape, agent-mock model role and call budget; no unreleased mock runtime internals",
        },
    },
    {
        "id": "doc_plugin_eval_real_mcp_server_flags_allow_real_servers_mocks_off",
        "class": "Capability",
        "label": "Eval real MCP server flags: --allow-real-servers starts un-mocked real processes while mocked tools still answer; --mocks off ignores mocks and starts every declared server",
        "license_status": "official-public-docs-derived",
        "summary": "Official plugin-evals documentation: --allow-real-servers starts the real process for each server that has no mock, keeping mocked tools answering from their files. --mocks off ignores the mocks/ directory entirely and starts every server the plugin declares. Either way real MCP processes run as the user outside the run sandbox, and their tools need a named --allow-tools grant; mocked MCP tools need no grant. Real-server selection is a test-isolation control, not a production deployment description.",
        "sources": [EVALS],
        "attributes": {
            "topic": "plugin-eval-real-mcp-servers",
            "boundary": "flag semantics, process execution context and tool-grant requirement; production server credentials stay outside the ontology",
        },
    },
]

relations = [
    ("doc_plugin_eval_case_fixture_context_block", "integrates_with", "doc_plugin_eval_case_directory_prompt_grader_layout", "case.yaml fixture context belongs to the eval case directory layout"),
    ("doc_plugin_eval_case_fixture_context_block", "integrates_with", "doc_plugin_eval_suite_isolated_noneductive_session", "fixture state seeds the fresh isolated non-interactive eval session"),
    ("doc_plugin_eval_case_fixture_context_block", "depends_on", "feat_plugin_eval", "fixture context block is a feature of the plugin eval runner"),

    ("doc_plugin_eval_mock_mcp_server_substitute_layout", "integrates_with", "feat_plugin_eval", "MCP substitute mocks are part of the plugin eval runner"),
    ("doc_plugin_eval_mock_mcp_server_substitute_layout", "integrates_with", "doc_plugin_eval_case_fixture_context_block", "mock files are case-level fixture resources alongside scaffold and history setup"),
    ("doc_plugin_eval_mock_mcp_server_substitute_layout", "connects_via", "mcp_protocol", "the substitute stands in for an MCP server connection"),

    ("doc_plugin_eval_mock_expect_error_agent_type_input_assertion", "integrates_with", "doc_plugin_eval_mock_mcp_server_substitute_layout", "expect/error/agent-type controls apply to the MCP mock file"),
    ("doc_plugin_eval_mock_expect_error_agent_type_input_assertion", "integrates_with", "doc_plugin_eval_case_fixture_context_block", "mock assertions share the repeatable case fixture model"),

    ("doc_plugin_eval_real_mcp_server_flags_allow_real_servers_mocks_off", "integrates_with", "doc_plugin_eval_mock_mcp_server_substitute_layout", "real-server flags determine which mocked substitute servers are bypassed"),
    ("doc_plugin_eval_real_mcp_server_flags_allow_real_servers_mocks_off", "depends_on", "feat_plugin_eval", "real-server flags are command options of the plugin eval runner"),
]

relation_labels = {
    "depends_on": "依赖",
    "integrates_with": "集成",
    "connects_via": "经由协议连通",
}

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in ontology["instances"]}
existing_labels = {i["label"].lower() for i in ontology["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]}

added_instances = []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"].lower() in existing_labels:
        continue
    ontology["instances"].append(inst)
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"].lower())
    added_instances.append(inst["id"])

inst_by_id = {i["id"]: i for i in ontology["instances"]}
added_relations = []
for source, relation, target, note in relations:
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    if source not in inst_by_id or target not in inst_by_id:
        raise SystemExit(f"missing anchor for {triple}")
    ontology["relations"].append({
        "source_id": source,
        "source_label": inst_by_id[source]["label"],
        "relation": relation,
        "relation_label": relation_labels[relation],
        "target_id": target,
        "target_label": inst_by_id[target]["label"],
        "channel_or_note": note,
    })
    existing_triples.add(triple)
    added_relations.append(triple)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
print("instances=", added_instances)
print("relations=", added_relations)
print(f"total_instances={len(ontology['instances'])} total_relations={len(ontology['relations'])} boundaries={len(ontology['boundaries'])}")
