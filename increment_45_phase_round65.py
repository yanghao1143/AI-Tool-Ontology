#!/usr/bin/env python3
"""45-phase round 65: merge verified gateway, platform and /ship watch entries.

Sources are official public Claude Code documentation fetched this round.
Only concepts not already present on disk are added; duplicates are skipped.
Every new instance hangs off an existing anchor through a whitelisted relation.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

GATEWAYS = "https://code.claude.com/docs/en/gateways.md"
PLATFORMS = "https://code.claude.com/docs/en/platforms.md"
SHIP = "https://code.claude.com/docs/en/ship-command.md"

instances = [
    {
        "id": "doc_gateway_developer_credential_per_dev",
        "class": "SecurityBoundary",
        "label": "Gateway developer credential: per-developer gateway-issued credential for authentication and usage attribution",
        "license_status": "official-public-docs-derived",
        "permissions": "Public gateway boundary; the developer credential authenticates to the gateway and identifies usage in tracking; it does not expose the provider account credential.",
        "summary": "Official gateway documentation: each developer holds their own credential issued by the gateway. It authenticates the developer to the gateway and identifies them in usage tracking. The entry records the per-developer developer-credential role alongside the shared provider credential; gateway forwarding, budget and audit rules themselves remain existing gateway entries.",
        "sources": [GATEWAYS],
        "attributes": {"origin": "official-public-docs", "concept": "gateway-credential", "page": "gateways"},
    },
    {
        "id": "doc_gateway_provider_credential_shared_org",
        "class": "SecurityBoundary",
        "label": "Gateway provider credential: one organization-held provider credential shared by all forwarded traffic",
        "license_status": "official-public-docs-derived",
        "permissions": "Public gateway boundary; the provider credential stays server-side on the gateway and is never handed to developer machines; it authenticates forwarded traffic to the configured provider.",
        "summary": "Official gateway documentation: the gateway holds one credential for the organization's provider account, shared by all forwarded traffic. Developers do not hold this provider credential. The entry records this shared organization provider-credential boundary and its separation from the per-developer credential.",
        "sources": [GATEWAYS],
        "attributes": {"origin": "official-public-docs", "concept": "gateway-credential", "page": "gateways"},
    },
    {
        "id": "doc_gateway_no_non_claude_model_route",
        "class": "SecurityBoundary",
        "label": "Other-gateway boundary: Anthropic does not support routing Claude Code to non-Claude models through any gateway",
        "license_status": "official-public-docs-derived",
        "permissions": "Public compatibility boundary; the restriction concerns routed model compatibility; it does not model internal provider routing implementation or undisclosed model identifiers.",
        "summary": "Official gateway documentation: Anthropic does not endorse, maintain, or audit third-party gateway products, and does not support routing Claude Code to non-Claude models through any gateway. The entry records this documented unsupported-route boundary; a separate existing entry covers provider-key server-side placement on other LLM gateways.",
        "sources": [GATEWAYS],
        "attributes": {"origin": "official-public-docs", "concept": "gateway-compatibility-boundary", "page": "gateways"},
    },
    {
        "id": "doc_platform_away_modes_overview",
        "class": "Surface",
        "label": "Away-from-terminal working modes: Dispatch, Remote Control, Channels, self-hosted environments and scheduled tasks compared by trigger, runtime and setup",
        "license_status": "official-public-docs-derived",
        "permissions": "Public surface overview; each listed mode keeps its own existing permission, credential and session boundary; this entry only records the comparison dimension and route.",
        "summary": "Official platforms documentation: when the user is away from the terminal, work differs by trigger, where Claude runs, and setup: Dispatch sends a task from the mobile app to the Desktop machine; Remote Control drives a running session from claude.ai/code or the mobile app; Channels push external events into a CLI session; self-hosted environments start an organization-internal cloud session; scheduled tasks run on a frequency in CLI, Desktop or the cloud. The entry hangs these existing mode anchors off the platform overview and records the documented comparison boundary only.",
        "sources": [PLATFORMS],
        "attributes": {"origin": "official-public-docs", "concept": "platform-remote-mode", "page": "platforms"},
    },
    {
        "id": "doc_ship_prereq_gh_cli_git_versions",
        "class": "CIIntegration",
        "label": "/ship and /steward prerequisites: GitHub CLI 2.63+ signed in and git 2.38+ for watch start and branch merges",
        "license_status": "official-public-docs-derived",
        "permissions": "Public prerequisite boundary: version and sign-in requirements gate whether a watch starts; they do not relax repository permissions, branch rules or the session permission mode.",
        "summary": "Official /ship documentation: on a GitHub repository the GitHub CLI 2.63 or later must be signed in with gh auth login; an older version starts no watch. git 2.38 or later is required to merge new commits into the branch; with an older git those merges are left to the user and no watch starts on another host. The entry records the documented prerequisite version gates alongside the existing GitHub Enterprise/fork opening boundary.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-prerequisite", "page": "ship-command"},
    },
    {
        "id": "doc_ship_secret_filename_scan_boundary",
        "class": "PermissionBoundary",
        "label": "/ship secret filename scan: uncommitted files named like secrets such as .env are not committed on non-public repositories; a Read deny rule does not exclude the file",
        "license_status": "official-public-docs-derived",
        "permissions": "Public commit-boundary observation; the filename scan decides what /ship commits; it does not replace repository secret review or a permission deny rule on the file.",
        "summary": "Official /ship documentation: /ship looks for secrets by file name, such as .env, and the reviewer should inspect file contents themselves. In a repository that is not public, an uncommitted file whose name suggests a secret causes /ship to commit or push nothing. A deny rule such as Read(./notes.txt) does not keep that file out of the commit. The entry records this documented filename-scan and permission-rule boundary.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-commit-boundary", "page": "ship-command"},
    },
    {
        "id": "doc_ship_watch_non_github_host_7d_limit",
        "class": "Session",
        "label": "Watch on GitLab, Bitbucket or Azure DevOps: branch watch lasts up to seven days and runs without the GitHub CLI",
        "license_status": "official-public-docs-derived",
        "permissions": "Public watch-lifecycle boundary; the seven-day limit and host set are documented limits; the watch still inherits the session permission rules and hooks recorded on existing watch entries.",
        "summary": "Official /ship documentation: on a host other than GitHub such as GitLab, Bitbucket or Azure DevOps, Claude can watch the branch for up to seven days. The watch needs git 2.38 or later and works without the GitHub CLI; /ship and /steward do not commit, push, or open anything when they start there. The entry records this non-GitHub host watch duration and tool boundary alongside existing watch termination reasons.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-watch-lifecycle", "page": "ship-command"},
    },
    {
        "id": "doc_ship_watch_bot_comment_argument",
        "class": "Tool",
        "label": "/steward +botname argument: read an additional bot's review comments on GitHub watches",
        "license_status": "official-public-docs-derived",
        "permissions": "Public command-argument boundary; the +botname flag extends comment sources read on GitHub; it does not grant the watch new tool approvals or change repository review permissions.",
        "summary": "Official /ship documentation: on GitHub Claude reads comments from the user and people with write access, and on github.com also comments from Claude's bot. To read another bot's comments, type /steward + and the bot name, such as /steward +my-lint-bot; repeat the flag when starting a watch again. The entry records this documented bot-comment argument channel; command execution and approval remain governed by the session permission mode.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-command-argument", "page": "ship-command"},
    },
    {
        "id": "doc_ship_watch_blocked_mutating_gh_git_commands",
        "class": "PermissionBoundary",
        "label": "Watch blocks mutating gh/git commands: merge, approve, auto-merge enable and force-push are blocked; non-watch tools such as connectors, WebFetch and WebSearch refused",
        "license_status": "official-public-docs-derived",
        "permissions": "Public watch restriction boundary; the blocked command list and refused tools apply while Claude acts without a user message; a session permission rule or hook may let commands past the limits as documented.",
        "summary": "Official /ship documentation: when Claude acts without a message from the user, it blocks gh and git commands that merge the pull request, approve it, turn on auto-merge, or force-push. At those times its gh/git commands are limited to a short list, and tools the watch does not need, such as connectors, WebFetch and WebSearch, are refused; /ship terms shows these limits. The entry records this documented watch command and tool restriction boundary.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-watch-restriction", "page": "ship-command"},
    },
    {
        "id": "doc_ship_watch_end_cases_checkout_session",
        "class": "Session",
        "label": "Watch end cases: another branch checkout or changed git settings in the checkout; session end, another watch, /loop, /clear, /resume, /branch, or plan mode at the next check",
        "license_status": "official-public-docs-derived",
        "permissions": "Public watch-lifecycle boundary; recorded stop conditions describe when the ongoing watch ends; they do not change the watch's git, gh or hook behavior while running.",
        "summary": "Official /ship documentation: a watch ends in the checkout when another branch is checked out or git settings change. In the session it ends when the session ends, another watch or a /loop task starts, /clear, /resume or /branch runs, or the session is in plan mode when Claude next checks the pull request. An error, declined prompt, or usage limit can also end it early. The entry records these documented end conditions alongside existing watch termination reason classification.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-watch-lifecycle", "page": "ship-command"},
    },
    {
        "id": "doc_ship_skilloverrides_managed_disable_keys",
        "class": "Capability",
        "label": "Disable /ship and /steward via managed skillOverrides: ship-local and steward set to off; separate from CLAUDE_CODE_DISABLE_SHIP",
        "license_status": "official-public-docs-derived",
        "permissions": "Public managed-settings boundary: skillOverrides keys hide the built-in skills; the documented env disable flag remains a separate existing entry. Neither key grants extra repository or approval rights.",
        "summary": "Official /ship documentation: to turn off both commands, set keys under skillOverrides in managed settings; ship-local is the skill behind /ship. The documented example sets \"ship-local\": \"off\" and \"steward\": \"off\". CLAUDE_CODE_DISABLE_SHIP is a separate environment-variable route recorded on the existing disable-env entry. The entry records the managed-settings skill-override keys and their documented separation from the env flag.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-managed-disable", "page": "ship-command"},
    },
    {
        "id": "doc_ship_watch_outside_sandbox_hookspath_push",
        "class": "SecurityBoundary",
        "label": "/ship commit/push and watch git writes run outside the sandbox; watch pushes form git -c core.hooksPath=/dev/null push",
        "license_status": "official-public-docs-derived",
        "permissions": "Public sandbox boundary: the documented outside-sandbox command route applies to /ship's own commit, push and PR commands and watch fetches, merges, commits and pushes; repository git hooks do not run on Claude's watch writes as documented.",
        "summary": "Official /ship documentation: Claude Code runs /ship's own commit, push, and pull request commands itself, outside the sandbox. During a watch, its git fetches, merges, commits and pushes are written as git -c core.hooksPath=/dev/null push. Repository git hooks run on /ship's own commands but do not run for Claude's watch fetches, merges, commits and pushes on those turns. The entry records this documented sandbox-exclusion and hook-path boundary.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-sandbox-boundary", "page": "ship-command"},
    },
    {
        "id": "doc_ship_default_branch_public_repo_commit_cases",
        "class": "CIIntegration",
        "label": "/ship commit and push branch cases: default branch commits move to a new branch; public repositories do not commit uncommitted changes; open own PR may receive unpushed commits",
        "license_status": "official-public-docs-derived",
        "permissions": "Public commit-scope boundary: recorded cases describe which working-tree changes /ship commits or pushes; branch rules, review approval and the session permission mode remain separate existing boundaries.",
        "summary": "Official /ship documentation: on a github.com non-fork repository /ship can commit uncommitted changes, push the branch, and open the pull request; on the default branch it commits on a new branch and switches the checkout. In a public repository it does not commit uncommitted changes; on a non-public repository whose commits sit on the default branch with nothing uncommitted, it creates a new branch, pushes and opens the pull request. On the user's already-open PR, it may commit uncommitted changes then push them and unpushed commits onto it, except public repositories or enabled auto-merge. The entry records these documented branch and commit-scope cases.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-commit-boundary", "page": "ship-command"},
    },
    {
        "id": "doc_ship_host_api_readonly_get_boundary",
        "class": "SecurityBoundary",
        "label": "Watch host API reads: git-supplied sign-in sent to GitLab, Bitbucket or Azure DevOps API in GET requests; read-only before the first read; SSH remote or denied-domain setting prevents it",
        "license_status": "official-public-docs-derived",
        "permissions": "Public external-read boundary: the watch reads host checks and comments using git's stored sign-in; the documented read method and prevention options do not model host-side API internals or undisclosed endpoints.",
        "summary": "Official /ship documentation: in a terminal session Claude Code can read merge request or pull request details, checks and comments, asking git for the sign-in kept for the remote; that sign-in goes to the gitlab.com, bitbucket.org or dev.azure.com API in GET requests, without asking first. Such reads repeat until the watch ends. They occur only when the fetch line of the pushed-to remote shows an HTTPS address on one of those hosts. Switching the remote to SSH or adding the host to sandbox.network.deniedDomains prevents the git sign-in lookup and API call; the sandbox-on watch git commands still contact the host with git's sign-in. The entry records this documented read-only host-API boundary and its prevention options.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-external-read", "page": "ship-command"},
    },
    {
        "id": "doc_ship_watch_refused_uncommitted_mutating_commands",
        "class": "PermissionBoundary",
        "label": "Watch refuses uncommitted-work mutating commands: git stash, reset, checkout, add -A and commit -a are blocked when Claude acts without a user message",
        "license_status": "official-public-docs-derived",
        "permissions": "Public watch restriction boundary: refused commands protect the user's uncommitted work; this entry records the documented command list, not an expansion to other git subcommands.",
        "summary": "Official /ship documentation: while a watch runs, Claude edits files in the same checkout as the user. The user's uncommitted work can be edited and committed by Claude; when Claude acts without a message from the user, Claude Code refuses these commands from Claude: git stash, git reset, git checkout, git add -A, and git commit -a. The entry records this documented uncommitted-work mutating-command refusal list alongside the broader watch command restriction entry.",
        "sources": [SHIP],
        "attributes": {"origin": "official-public-docs", "concept": "ship-watch-restriction", "page": "ship-command"},
    },
]

# (source_id, relation, target_id, note)
relations = [
    ("doc_gateway_developer_credential_per_dev", "integrates_with", "doc_gateway_subscription_separate_configuration_boundary", "The per-developer developer credential sits on the existing gateway-vs-subscription configuration anchor."),
    ("doc_gateway_provider_credential_shared_org", "integrates_with", "doc_llm_gateway_provider_key_server_side_developer_credentials", "The shared organization provider credential extends the existing server-side provider-key boundary on other LLM gateways."),
    ("doc_gateway_no_non_claude_model_route", "integrates_with", "cli_cmd_gateway", "The unsupported non-Claude model route boundary hangs off the existing claude gateway command anchor."),
    ("doc_platform_away_modes_overview", "integrates_with", "doc_platforms_integrations_overview", "The away-from-terminal comparison modes hang off the existing platforms and integrations overview surface."),
    ("doc_ship_prereq_gh_cli_git_versions", "integrates_with", "doc_ship_enterprise_fork_pr_opening_boundary", "The GitHub CLI and git version prerequisites attach to the existing /ship host-opening boundary anchor."),
    ("doc_ship_secret_filename_scan_boundary", "integrates_with", "doc_ship_enterprise_fork_pr_opening_boundary", "The secret filename commit-scan boundary attaches to the existing /ship repository case anchor."),
    ("doc_ship_watch_non_github_host_7d_limit", "integrates_with", "doc_watch_stopped_reason_classification", "The non-GitHub host seven-day watch limit attaches to the existing watch termination-reason anchor."),
    ("doc_ship_watch_bot_comment_argument", "integrates_with", "doc_ship_enterprise_fork_pr_opening_boundary", "The +botname comment-source argument attaches to the existing /ship command anchor."),
    ("doc_ship_watch_blocked_mutating_gh_git_commands", "constrained_by", "doc_watch_stopped_reason_classification", "The watch mutation-command restriction is recorded against the existing watch lifecycle anchor; restrictions do not change stop reasons."),
    ("doc_ship_watch_end_cases_checkout_session", "integrates_with", "doc_watch_stopped_reason_classification", "The documented checkout and session watch end cases attach to the existing watch termination-reason anchor."),
    ("doc_ship_skilloverrides_managed_disable_keys", "integrates_with", "doc_ship_steward_builtin_disable_env", "The managed skillOverrides disable keys attach to the existing built-in /ship and /steward disable entry."),
    ("doc_ship_watch_outside_sandbox_hookspath_push", "constrained_by", "doc_watch_relied_on_file_change_boundary", "The outside-sandbox git write and hooksPath boundary attaches to the existing watch relied-on configuration anchor."),
    ("doc_ship_default_branch_public_repo_commit_cases", "integrates_with", "doc_ship_enterprise_fork_pr_opening_boundary", "The default-branch and public-repository commit cases attach to the existing /ship repository case anchor."),
    ("doc_ship_host_api_readonly_get_boundary", "integrates_with", "doc_watch_relied_on_file_change_boundary", "The read-only host API GET read boundary attaches to the existing watch configuration anchor."),
    ("doc_ship_watch_refused_uncommitted_mutating_commands", "constrained_by", "doc_watch_stopped_reason_classification", "The refused uncommitted-work mutating command list attaches to the existing watch lifecycle anchor."),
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
