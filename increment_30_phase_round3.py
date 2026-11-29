#!/usr/bin/env python3
"""30-minute phase round 3: add verified official agent/teammate and worktree setting concepts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
SETTINGS = "https://code.claude.com/docs/en/settings-reference.md"
WORKTREES = "https://code.claude.com/docs/en/worktrees.md"

NEW = [
    {
        "id": "doc_setting_named_agent_main_thread",
        "class": "Capability",
        "label": "`agent` setting: run the main thread as a named subagent",
        "license_status": "official-public-docs-derived",
        "summary": "Official settings reference: the agent key names a built-in or custom agent whose system prompt, tool restrictions, and model apply to the main session; `--agent` overrides this key for one session and also sets the default agent for `claude agents` dispatch.",
        "sources": [SETTINGS],
        "attributes": {"setting_key": "agent", "per_session_override": "--agent", "scope": "main-thread agent identity"},
    },
    {
        "id": "doc_setting_disable_agent_view",
        "class": "SecurityBoundary",
        "label": "`disableAgentView`: background agents and agent-view availability boundary",
        "license_status": "official-public-docs-derived",
        "summary": "Official settings reference: disabling this key turns off `claude agents`, `--bg`, `/background`, and the on-demand supervisor; managed settings can enforce it organization-wide. The environment variable and setting cannot re-enable each other after either disables the view.",
        "sources": [SETTINGS],
        "attributes": {"setting_key": "disableAgentView", "env_var": "CLAUDE_CODE_DISABLE_AGENT_VIEW", "disabled_surfaces": ["claude agents", "--bg", "/background", "on-demand supervisor"]},
    },
    {
        "id": "doc_setting_process_wrapper_launcher",
        "class": "IntegrationArtifact",
        "label": "`processWrapper`: corporate argv-prefix launcher for background processes",
        "license_status": "official-public-docs-derived",
        "summary": "Official settings reference: on macOS and Linux the wrapper command is prepended to background processes Claude Code starts and must exec into Claude Code; Windows ignores the launcher and starts processes unwrapped. The environment variable overrides the setting for one session.",
        "sources": [SETTINGS],
        "attributes": {"setting_key": "processWrapper", "env_var": "CLAUDE_CODE_PROCESS_WRAPPER", "platforms": ["macOS", "Linux"], "windows_behavior": "unwrapped"},
    },
    {
        "id": "doc_setting_teammate_mode_values",
        "class": "Capability",
        "label": "`teammateMode`: in-process, auto, tmux and iTerm2 teammate display values",
        "license_status": "official-public-docs-derived",
        "summary": "Official settings reference: teammateMode chooses whether teammates appear in the main terminal pane or split panes. Values are `in-process`, `auto`, `tmux`, and `iterm2`; `--teammate-mode` overrides the setting for one session.",
        "sources": [SETTINGS],
        "attributes": {"setting_key": "teammateMode", "values": ["in-process", "auto", "tmux", "iterm2"], "per_session_override": "--teammate-mode"},
    },
    {
        "id": "doc_setting_worktree_base_ref",
        "class": "Capability",
        "label": "`worktree.baseRef`: fresh remote default branch or local HEAD branch source",
        "license_status": "official-public-docs-derived",
        "summary": "Official worktree settings: `fresh` branches from the remote default branch for a clean tree; `head` branches from the current local HEAD and carries unpushed commits and feature-branch state. Inside a linked worktree, `head` resolves to that worktree's HEAD rather than the main checkout's HEAD.",
        "sources": [SETTINGS, WORKTREES],
        "attributes": {"setting_path": "worktree.baseRef", "values": ["fresh", "head"], "default": "fresh"},
    },
    {
        "id": "doc_setting_worktree_symlink_directories",
        "class": "IntegrationArtifact",
        "label": "`worktree.symlinkDirectories`: shared large directories symlinked into worktrees",
        "license_status": "official-public-docs-derived",
        "summary": "Official worktree settings: listed repository-root-relative directories are symlinked from the main checkout into each new worktree to avoid duplicating large directories on disk; no directories are symlinked when the array is unset.",
        "sources": [SETTINGS, WORKTREES],
        "attributes": {"setting_path": "worktree.symlinkDirectories", "type": "array of repository-root-relative paths"},
    },
    {
        "id": "doc_setting_worktree_sparse_paths",
        "class": "IntegrationArtifact",
        "label": "`worktree.sparsePaths`: sparse-checkout directories retained in each worktree",
        "license_status": "official-public-docs-derived",
        "summary": "Official worktree settings: sparsePaths checks out only listed directories plus root-level files through git sparse-checkout, which helps large monorepos; while a sparse worktree exists, git enables `extensions.worktreeConfig` in the shared `.git/config`.",
        "sources": [SETTINGS, WORKTREES],
        "attributes": {"setting_path": "worktree.sparsePaths", "type": "array of repository-root-relative paths", "git_config_extension": "extensions.worktreeConfig"},
    },
    {
        "id": "doc_setting_worktree_background_isolation",
        "class": "SecurityBoundary",
        "label": "`worktree.bgIsolation`: background session worktree or direct working-copy edit mode",
        "license_status": "official-public-docs-derived",
        "summary": "Official worktree settings: `worktree` blocks Edit and Write in the main checkout until a background session calls EnterWorktree; `none` lets background jobs edit the working copy directly. A session moved to the background with `←` or `/background` edits in place regardless of this key.",
        "sources": [SETTINGS, WORKTREES],
        "attributes": {"setting_path": "worktree.bgIsolation", "values": ["worktree", "none"], "default": "worktree"},
    },
    {
        "id": "doc_setting_worktree_desktop_location",
        "class": "Surface",
        "label": "`worktree.location`: Desktop SSH remote-machine worktree folder",
        "license_status": "official-public-docs-derived",
        "summary": "Official worktree settings: only the desktop app reads this user-scoped remote-machine folder for SSH session worktrees; `--worktree`, EnterWorktree, isolated subagents, and background sessions ignore it. A Worktree folder configured on the SSH connection takes precedence.",
        "sources": [SETTINGS, WORKTREES],
        "attributes": {"setting_path": "worktree.location", "scope": "user settings on remote machine", "readers": ["Claude Desktop SSH sessions"]},
    },
    {
        "id": "doc_worktree_pr_mr_ref_creation",
        "class": "Session",
        "label": "PR/MR number, GitHub URL or GitLab MR URL worktree creation reference",
        "license_status": "official-public-docs-derived",
        "summary": "Official worktree workflow: `--worktree` accepts a `#number`, GitHub pull-request URL, or GitLab merge-request URL; Claude Code fetches the change's head commit from origin and creates `.claude/worktrees/pr-<number>`. The fetch never waits for terminal input and fails on password, passphrase, or new-host confirmation prompts.",
        "sources": [WORKTREES],
        "attributes": {"inputs": ["#<number>", "GitHub PR URL", "GitLab MR URL"], "fetch_source": "origin", "directory_pattern": ".claude/worktrees/pr-<number>"},
    },
    {
        "id": "doc_worktree_name_reuse_reset_boundary",
        "class": "Session",
        "label": "Existing worktree name reuse: reopen at old tip or reset to fresh default branch",
        "license_status": "official-public-docs-derived",
        "summary": "Official worktree workflow: an existing worktree with the requested name is opened instead of creating a new one. With the fresh base, it resets to the default branch only when sandbox write restrictions are absent, there are no uncommitted or untracked changes, it remains on its created branch, and it has no own commits or a merged remote-branch-deleted state; otherwise it reopens at its old tip.",
        "sources": [WORKTREES],
        "attributes": {"mechanism": "name reuse", "reset_conditions": ["sandbox absent", "clean tree", "original branch", "no own commits or merged PR/MR"]},
    },
    {
        "id": "doc_worktree_non_git_vcs_hook_boundary",
        "class": "HookEvent",
        "label": "Non-git VCS: WorktreeCreate/WorktreeRemove hooks replace default git worktree logic",
        "license_status": "official-public-docs-derived",
        "summary": "Official worktree boundary: for SVN, Perforce, Mercurial, or other non-git systems, WorktreeCreate and WorktreeRemove hooks provide custom creation and cleanup. Because the hook replaces default git behavior, `.worktreeinclude` is not processed under `--worktree`; local configuration files must be copied inside the hook script.",
        "sources": [WORKTREES],
        "attributes": {"vcs_scope": ["SVN", "Perforce", "Mercurial", "other non-git systems"], "replaced_default": "git worktree", "worktreeinclude_processed": False},
    },
]

LINKS = [
    ("doc_setting_named_agent_main_thread", "delegates_to", "cap_subagents", "Named main-thread agent hangs on the existing subagent orchestration anchor."),
    ("doc_setting_disable_agent_view", "constrained_by", "doc_agent_view_default_open", "Disable boundary hangs on the existing agent-view surface anchor."),
    ("doc_setting_process_wrapper_launcher", "integrates_with", "bg_session", "Wrapper applies to background processes started by a background session."),
    ("doc_setting_teammate_mode_values", "integrates_with", "cli_teammate_mode", "Setting values supplement the existing teammate-mode CLI anchor."),
    ("doc_setting_worktree_base_ref", "depends_on", "doc_worktree_parallel_isolated_sessions", "Base-ref selection hangs on the existing parallel isolated worktree workflow."),
    ("doc_setting_worktree_symlink_directories", "integrates_with", "doc_worktree_parallel_isolated_sessions", "Shared directory symlinks hang on the existing worktree workflow."),
    ("doc_setting_worktree_sparse_paths", "integrates_with", "doc_worktree_parallel_isolated_sessions", "Sparse checkout paths hang on the existing worktree workflow."),
    ("doc_setting_worktree_background_isolation", "constrained_by", "bg_session", "Background edit isolation boundary hangs on the existing background session anchor."),
    ("doc_setting_worktree_desktop_location", "exposes_surface", "doc_worktree_parallel_isolated_sessions", "Desktop remote folder setting hangs on the existing worktree session surface."),
    ("doc_worktree_pr_mr_ref_creation", "integrates_with", "doc_worktree_parallel_isolated_sessions", "PR/MR creation reference hangs on the existing worktree workflow."),
    ("doc_worktree_name_reuse_reset_boundary", "integrates_with", "doc_session_resume_worktree_project_behavior", "Reuse/reset boundary hangs on the existing worktree resume behavior anchor."),
    ("doc_worktree_non_git_vcs_hook_boundary", "integrates_with", "hook_worktree_create", "Non-git VCS creation hangs on the existing WorktreeCreate hook anchor."),
    ("doc_worktree_non_git_vcs_hook_boundary", "integrates_with", "hook_worktree_remove", "Non-git VCS cleanup hangs on the existing WorktreeRemove hook anchor."),
]

RELATION_LABELS = {
    "instance_of": "instance of",
    "depends_on": "依赖",
    "integrates_with": "集成关联",
    "constrained_by": "受边界约束",
    "delegates_to": "委派",
    "exposes_surface": "暴露界面",
}


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    ids = {item["id"] for item in instances}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
    targets = {item["id"] for item in instances}

    added_instances = 0
    added_relations = 0

    for item in NEW:
        if item["id"] in ids:
            continue
        missing = [key for key in ("id", "class", "label", "license_status", "summary", "sources", "attributes") if key not in item]
        if missing:
            raise SystemExit(f"{item['id']} missing fields: {missing}")
        if not item["sources"]:
            raise SystemExit(f"{item['id']} has no traceable source")
        instances.append(item)
        ids.add(item["id"])
        added_instances += 1

    for source_id, relation, target_id, note in LINKS:
        if source_id not in ids:
            raise SystemExit(f"missing source anchor {source_id}")
        if target_id not in targets:
            raise SystemExit(f"missing target anchor {target_id}")
        triple = (source_id, relation, target_id)
        if triple in triples:
            continue
        source_label = next(i["label"] for i in instances if i["id"] == source_id)
        target_label = next(i["label"] for i in instances if i["id"] == target_id)
        relations.append({
            "source_id": source_id,
            "source_label": source_label,
            "relation": relation,
            "relation_label": RELATION_LABELS[relation],
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": note,
        })
        triples.add(triple)
        added_relations += 1

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(instances)} total_relations={len(relations)}")


if __name__ == "__main__":
    main()
