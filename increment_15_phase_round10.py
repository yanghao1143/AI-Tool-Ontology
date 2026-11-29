#!/usr/bin/env python3
"""15-minute phase: add verified official worktree-doc concepts absent from the ontology."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
WORKTREES = "https://code.claude.com/docs/en/worktrees.md"

NEW = [
    {
        "id": "doc_worktree_interactive_cleanup_work_preservation",
        "class": "Session",
        "label": "Interactive worktree cleanup: changed files, submodule work and new commits kept or removed",
        "summary": "Official worktree cleanup: when an interactive worktree session exits, Claude Code checks changed or untracked files, uncommitted work inside checked-out submodules and new commits. Another active session keeps the worktree and branch; a clean unnamed worktree is removed automatically, a named session prompts first, a worktree with pending work prompts to keep or remove, and an unverifiable state prompts rather than deleting. These rules apply to Git-created worktrees; a WorktreeCreate hook-created worktree uses WorktreeRemove cleanup.",
        "sources": [WORKTREES],
        "anchor": "doc_worktree_parallel_isolated_sessions",
        "relation": "integrates_with",
        "note": "Interactive cleanup preservation rules hang on the existing parallel-worktree session workflow anchor.",
        "attributes": {
            "area": "worktree-cleanup",
            "checks": ["changed or untracked files", "submodule checked-out uncommitted work", "new commits"],
            "hook_created_cleanup_event": "WorktreeRemove",
        },
    },
    {
        "id": "doc_worktree_shared_main_checkout_state",
        "class": "IntegrationArtifact",
        "label": "Worktree shares repository .git, project-scope plugins, saved approvals and read-through agents/commands",
        "summary": "Official shared-state boundary: a worktree has its own files and branch but shares the main repository's .git directory; project-scope plugins installed from the main checkout load in same-repository worktrees; a Bash approval saved with \"Yes, and don't ask again\" writes to the main checkout's .claude/settings.local.json and applies in the main checkout and every other repository worktree until the worktree is removed; when a worktree checkout lacks its own .claude/skills, .claude/agents or .claude/commands directory, the main checkout's untracked project files are read through. Windows and other non-root settings-file exceptions remain governed by the local settings-file location rule.",
        "sources": [WORKTREES],
        "anchor": "doc_settings_local_file_git_root_location",
        "relation": "integrates_with",
        "note": "Shared main-checkout state hangs on the existing local-settings location boundary anchor; plugin and skills read-through are recorded as public scope behavior.",
        "attributes": {
            "area": "worktree-shared-main-checkout",
            "shared": ["repository .git directory", "project-scope plugins", "saved permission approvals", "untracked project agents and commands"],
        },
    },
    {
        "id": "doc_worktree_manual_git_lifecycle",
        "class": "IntegrationArtifact",
        "label": "Manual Git worktree lifecycle: add a branch, list checkouts and remove an external worktree",
        "summary": "Official manual-worktree workflow: use git worktree add with a new branch or an existing branch when the required checkout must sit outside the repository; run git worktree list to inspect checkouts, start claude inside the chosen directory, and use git worktree remove when finished. This records public Git command-level workflow and its boundary with Claude-managed --worktree sessions; it does not expose internal Git implementation details.",
        "sources": [WORKTREES],
        "anchor": "cap_git_workflow",
        "relation": "integrates_with",
        "note": "Manual Git worktree lifecycle hangs on the existing Git workflow capability anchor.",
        "attributes": {
            "area": "worktree-manual-git",
            "commands": ["git worktree add", "git worktree list", "git worktree remove"],
        },
    },
    {
        "id": "doc_worktree_isolation_command_shape_check",
        "class": "PermissionBoundary",
        "label": "Worktree isolation command-shape check: unverifiable runtime command text must stay inside the worktree",
        "summary": "Official isolation check: besides file-edit targets and command working directories, Claude Code blocks a Bash or Monitor command when it cannot verify from the command text that any Git command it runs stays inside the worktree. Refusal cases include a command name computed at runtime, syntax that cannot be parsed, or an expansion such as ${!name} or ${ command; } that may run a command absent from the spelled-out text. The check reads target paths, working directory and command text; it does not track which files a shell command writes, so ordinary shell writes remain under permission and sandbox rules.",
        "sources": [WORKTREES],
        "anchor": "doc_worktree_git_redirect_block",
        "relation": "constrained_by",
        "note": "Command-shape isolation check hangs on the existing worktree Git-redirect boundary anchor; its text-only inspection limit matches the existing Bash command-text permission boundary.",
        "attributes": {
            "area": "worktree-isolation-command-shape",
            "unverifiable_shapes": ["runtime-computed command name", "unparseable syntax", "shell expansion that may hide a command"],
            "inspected_inputs": ["edit target path", "command working directory", "command text"],
        },
    },
    {
        "id": "doc_worktree_fresh_checkout_environment_setup",
        "class": "Session",
        "label": "Fresh worktree checkout environment: install dependencies or run project setup inside the worktree",
        "summary": "Official worktree setup: a worktree starts as a fresh checkout, so its development environment must be initialized there; Claude can install dependencies on request, or the user can run project setup in the .claude/worktrees/ directory. Gitignored files such as .env are carried into new worktrees through the existing .worktreeinclude mechanism. This entry records the public fresh-checkout setup boundary, not package-manager or dependency internals.",
        "sources": [WORKTREES],
        "anchor": "doc_worktree_parallel_isolated_sessions",
        "relation": "depends_on",
        "note": "Fresh-checkout environment setup hangs on the existing parallel-worktree workflow anchor and depends on the recorded worktree include file mechanism.",
        "attributes": {
            "area": "worktree-fresh-checkout-setup",
            "worktree_directory": ".claude/worktrees/",
            "env_file_mechanism": ".worktreeinclude",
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
            "license_status": "official-public-docs-derived",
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
