#!/usr/bin/env python3
"""Phase 15 round 185: incremental deep-link launch-surface boundaries.

Re-reads the on-disk ontology, dedupes by instance id / label / relation triple,
appends only verified official-doc-derived entries, and saves before the build.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY_JSON = ROOT / "claude_code_ontology.json"
DOC_URL = "https://code.claude.com/docs/en/deep-links.md"

data = json.loads(ONTOLOGY_JSON.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data.get("instances", [])}
labels = {i["label"] for i in instances.values()}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data.get("relations", [])}

CLI_ID = "claude_code_cli"
CLI_LABEL = "Claude Code CLI"

new_instances = [
    {
        "id": "doc_deep_link_external_prompt_warning_line",
        "class": "Surface",
        "label": "Deep link external-prompt warning: `Prompt from an external link` line; prompts over 1,000 characters show a count and review advisory",
        "license_status": "official-doc-derived",
        "summary": (
            "Official deep-links doc: a session launched from a deep link shows a warning line below the "
            "input box reading `Prompt from an external link`; it stays visible until the prompt is sent or cleared. "
            "For prompts over 1,000 characters the warning includes the character count and tells the user to scroll "
            "and review the full text before pressing Enter. Permission rules, CLAUDE.md and the selected directory's "
            "trust prompts apply the same way as any other session."
        ),
        "sources": [DOC_URL],
        "attributes": {
            "warning_text": "Prompt from an external link",
            "warning_threshold_characters": 1000,
            "prompt_inert_until_enter": True,
        },
    },
    {
        "id": "doc_deep_link_cwd_path_rejection_boundary",
        "class": "PermissionBoundary",
        "label": "Deep link `cwd` rejects network/UNC paths, `..` segments and invisible/bidirectional control characters",
        "license_status": "official-doc-derived",
        "summary": (
            "Official deep-links doc: the `cwd` parameter must be an absolute local working directory. Network and UNC "
            "paths are rejected, as are paths containing `..` segments or invisible/bidirectional control characters. "
            "The boundary constrains where a locally launched session may start; it does not relax directory trust or "
            "file permission rules."
        ),
        "sources": [DOC_URL],
        "attributes": {
            "rejects_network_and_unc_paths": True,
            "rejects_dotdot_segments": True,
            "rejects_invisible_bidi_control_characters": True,
        },
    },
    {
        "id": "doc_deep_link_repo_slug_resolution_clone_worktree_boundary",
        "class": "Surface",
        "label": "Deep link `repo` slug resolves only a previously recorded clone or worktree; it leaves the checked-out branch unchanged; a missing match opens the home directory",
        "license_status": "official-doc-derived",
        "summary": (
            "Official deep-links doc: `repo` accepts a GitHub `owner/name` slug and resolves to a local clone or worktree "
            "where `claude` was previously run; clones and worktrees are tracked separately. The link does not switch the "
            "checked-out branch, and when no matching recorded clone exists the session opens in the home directory instead "
            "of a repository path."
        ),
        "sources": [DOC_URL],
        "attributes": {
            "resolves_recorded_clone_or_worktree": True,
            "does_not_change_checked_out_branch": True,
            "missing_match_falls_back_to_home_directory": True,
        },
    },
    {
        "id": "doc_deep_link_markdown_scheme_stripping_codeblock_workaround",
        "class": "Surface",
        "label": "Renderers strip non-http(s) schemes from Markdown links; keep `claude-cli://` URLs in a code block for copy-paste",
        "license_status": "official-doc-derived",
        "summary": (
            "Official deep-links doc: some Markdown renderers allow only `http` and `https` links and strip other URL "
            "schemes; GitHub READMEs, issues, pull requests and wikis render such a link as a plain label without the URL. "
            "The documented workaround is to place the deep link in a code block so readers can copy it into the browser "
            "address bar. This is a renderer compatibility boundary, not a protocol or permission restriction."
        ),
        "sources": [DOC_URL],
        "attributes": {
            "stripped_scheme": "claude-cli://",
            "workaround": "code block preserves the URL for manual paste",
        },
    },
]

new_relations = []
for inst in new_instances:
    if inst["id"] in instances or inst["label"] in labels:
        continue
    cls = inst["class"]
    class_triple = (f"class:{cls}", "instance_of", inst["id"])
    if class_triple not in triples:
        new_relations.append({
            "source_id": f"class:{cls}",
            "source_label": f"class:{cls}",
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": inst["id"],
            "target_label": inst["label"],
            "channel_or_note": "",
        })
    relation = "constrained_by" if cls == "PermissionBoundary" else "integrates_with"
    business_triple = (CLI_ID, relation, inst["id"])
    if business_triple not in triples:
        new_relations.append({
            "source_id": CLI_ID,
            "source_label": CLI_LABEL,
            "relation": relation,
            "relation_label": "受边界约束" if relation == "constrained_by" else "集成",
            "target_id": inst["id"],
            "target_label": inst["label"],
            "channel_or_note": "Official deep-links.md launch surface / boundary.",
        })
    instances[inst["id"]] = inst

data["instances"] = list(instances.values())
data["relations"] = data.get("relations", []) + new_relations

ONTOLOGY_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={len(new_instances)} added_relations={len(new_relations)}")
print(f"instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
