#!/usr/bin/env python3
"""45-minute phase round 24: add verified Code Review documentation and changelog entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

SOURCE_1 = 'https://code.claude.com/docs/en/changelog'
SOURCE_2 = 'https://code.claude.com/docs/en/code-review'
SOURCE_3 = 'https://code.claude.com/docs/en/code-review-costs'
SOURCE_4 = 'https://code.claude.com/docs/en/code-review-customize'
SOURCE_5 = 'https://code.claude.com/docs/en/code-review-local'
SOURCE_6 = 'https://code.claude.com/docs/en/code-review-pull-requests'
SOURCE_7 = 'https://code.claude.com/docs/en/code-review-setup'

NEW = [
    {
        "id": 'review_severity_important',
        "class": 'Capability',
        "label": 'Important severity: bug that should be fixed before merge',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official pull-request review documentation marks 🔴 Important as a bug that should be fixed before merging; it is the blocking finding class, distinct from Nit and Pre-existing.',
        "sources": ['https://code.claude.com/docs/en/code-review-pull-requests'],
        "attributes": {'marker': '🔴', 'severity': 'Important'},
    },
    {
        "id": 'review_severity_nit',
        "class": 'Capability',
        "label": 'Nit severity: minor issue worth fixing but non-blocking',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official pull-request review documentation marks 🟡 Nit as a minor issue worth fixing but not blocking; it does not prevent merge.',
        "sources": ['https://code.claude.com/docs/en/code-review-pull-requests'],
        "attributes": {'marker': '🟡', 'severity': 'Nit'},
    },
    {
        "id": 'review_severity_preexisting',
        "class": 'Capability',
        "label": 'Pre-existing severity: bug already in codebase and not introduced by this PR',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official pull-request review documentation marks 🟣 Pre-existing as a bug that exists in the codebase but was not introduced by this pull request.',
        "sources": ['https://code.claude.com/docs/en/code-review-pull-requests'],
        "attributes": {'marker': '🟣', 'severity': 'Pre-existing'},
    },
    {
        "id": 'review_check_run_status_neutral_skipped',
        "class": 'Capability',
        "label": 'Claude Code Review check run ends neutral or skipped; never failure',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official pull-request review documentation: the check run concludes neutral, or skipped after pushes that change no files and keep the earlier result; it never concludes as a failure, so a finished review does not fail a required check.',
        "sources": ['https://code.claude.com/docs/en/code-review-pull-requests'],
        "attributes": {'possible_statuses': ['neutral', 'skipped'], 'failure_conclusion': False},
    },
    {
        "id": 'review_severity_count_html_comment',
        "class": 'Capability',
        "label": 'Review body counts omitted findings in HTML comment count sentences',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official pull-request review documentation: a later review leaves out unchanged-code findings and nits/pre-existing findings; the review body sentences count those omitted findings rather than posting them as comments.',
        "sources": ['https://code.claude.com/docs/en/code-review-pull-requests'],
        "attributes": {'reported_location': 'review body HTML comment count sentences'},
    },
    {
        "id": 'review_comment_command_gate',
        "class": 'PermissionBoundary',
        "label": '@claude review comment command starts reviews; access gate applies to caller',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official pull-request review documentation: @claude review starts a single review without push subscription; @claude review always subscribes future pushes, @claude review once repeats the single-review command, and @claude review stop ends subscription. A bot or non-author without write access cannot start the review.',
        "sources": ['https://code.claude.com/docs/en/code-review-pull-requests'],
        "attributes": {'commands': ['@claude review', '@claude review always', '@claude review once', '@claude review stop']},
    },
    {
        "id": 'review_draft_fork_automatic_skip',
        "class": 'Capability',
        "label": 'Automatic reviews skip draft PRs and fork pull requests',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official pull-request review documentation: automatic reviews skip both draft pull requests and pull requests from forks; a comment command can still request the review in those cases.',
        "sources": ['https://code.claude.com/docs/en/code-review-pull-requests'],
        "attributes": {'skipped_pr_types': ['draft pull request', 'fork pull request'], 'manual_request': True},
    },
    {
        "id": 'approvals_policy_consumes_review_result',
        "class": 'CIIntegration',
        "label": 'Claude Approvals policy can consume Code Review result',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official Code Review and Approvals documentation: by itself a review neither approves nor blocks the PR; where a repository has a Claude Approvals policy file, the policy can use the review result to decide who must approve and which pull requests receive an automatic review.',
        "sources": ['https://code.claude.com/docs/en/code-review', 'https://code.claude.com/docs/en/code-review-pull-requests'],
        "attributes": {},
    },
    {
        "id": 'github_action_trigger_phrase_separation',
        "class": 'CIIntegration',
        "label": 'Action trigger_phrase separates @claude review from interactive Action trigger',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official pull-request review documentation: when a repository also runs the Claude Code GitHub Action interactively with its default @claude trigger phrase, an @claude review comment starts the Action as well; set the Action trigger_phrase input to a different phrase to keep the two apart.',
        "sources": ['https://code.claude.com/docs/en/code-review-pull-requests'],
        "attributes": {'input': 'trigger_phrase'},
    },
    {
        "id": 'review_md_at_included_files_rule',
        "class": 'MemoryFile',
        "label": 'REVIEW.md @ line includes a root-side file in place of that line',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official customize documentation: put an @ file-name line in root REVIEW.md; Code Review replaces that line with the included file contents. Included files belong beside REVIEW.md in the repository root and match the name exactly, including case, without spaces.',
        "sources": ['https://code.claude.com/docs/en/code-review-customize'],
        "attributes": {'include_syntax': '@ <file-name>'},
    },
    {
        "id": 'review_md_subdirectory_exclusion_limit',
        "class": 'MemoryFile',
        "label": 'REVIEW.md non-skill include paths from subdirectories are excluded',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official customize documentation: except for a skill file, a subdirectory path such as @docs/review-rules.md is not included. The root REVIEW.md lists files in one level; an @ line inside an included file or subdirectory REVIEW.md remains plain text, as does a Markdown link.',
        "sources": ['https://code.claude.com/docs/en/code-review-customize'],
        "attributes": {'excluded_example': '@docs/review-rules.md', 'skill_file_exception': True},
    },
    {
        "id": 'review_md_skill_source_copy_boundary',
        "class": 'MemoryFile',
        "label": 'SKILL.md included in REVIEW.md requires copied guidance, not direct skill runtime execution',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official customize documentation: to follow skill guidance, copy guidance from another file under .claude/ or from a bundled, personal, or plugin skill into a file beside REVIEW.md; Code Review cannot include those skill sources directly and does not run skills. The committed SKILL.md path follows .claude/skills/<folder>/SKILL.md and remains under its size/count rules.',
        "sources": ['https://code.claude.com/docs/en/code-review-customize'],
        "attributes": {'skill_runtime_executed': False, 'path_pattern': '.claude/skills/<folder>/SKILL.md'},
    },
    {
        "id": 'review_instructions_base_default_branch_boundary',
        "class": 'MemoryFile',
        "label": 'REVIEW.md and included files read from base or default branch, never PR changes',
        "license_status": 'official-public-docs-derived',
        "summary": "Official customize documentation: protected default branch reads default-branch files; a ruleset-protected base branch reads that base branch; unprotected defaults read the default branch; unverifiable protection reads none. The review and included files come from the same commit, never from the pull request's own changes.",
        "sources": ['https://code.claude.com/docs/en/code-review-customize'],
        "attributes": {'never_read_from': 'pull request own changes'},
    },
    {
        "id": 'review_setup_owner_role_requirement',
        "class": 'CIIntegration',
        "label": 'Code Review admin setup requires Claude organization Owner role',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official setup documentation: an Owner role in the Claude organization is needed for every admin-page step to turn on Code Review.',
        "sources": ['https://code.claude.com/docs/en/code-review-setup'],
        "attributes": {'required_role': 'Owner'},
    },
    {
        "id": 'review_setup_github_org_owner_app_install',
        "class": 'CIIntegration',
        "label": 'GitHub organization Owner installs and links the Claude GitHub App',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official setup documentation: installing the Claude GitHub App and linking it to the Claude organization requires an Owner of the GitHub organization; a non-owner must have that owner install and link the app first.',
        "sources": ['https://code.claude.com/docs/en/code-review-setup'],
        "attributes": {},
    },
    {
        "id": 'review_setup_repository_write_access',
        "class": 'CIIntegration',
        "label": 'Adding a repository requires write access from connected GitHub account',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official setup documentation: the GitHub account connected to Claude must have write access to each repository added to Code Review.',
        "sources": ['https://code.claude.com/docs/en/code-review-setup'],
        "attributes": {'access': 'write access'},
    },
    {
        "id": 'review_runs_once_after_pr_creation',
        "class": 'CIIntegration',
        "label": 'Review runs once after PR creation on open, reopen, or ready-for-review',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official setup documentation: Once after PR creation runs a review when the pull request is opened, reopened, or marked ready for review.',
        "sources": ['https://code.claude.com/docs/en/code-review-setup'],
        "attributes": {'mode': 'Once after PR creation'},
    },
    {
        "id": 'review_runs_after_every_push',
        "class": 'CIIntegration',
        "label": 'Review runs after every push to the pull request branch',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official setup and costs documentation: After every push runs on pushes to the pull-request branch, catches new issues as the PR evolves, auto-resolves threads on fixes, and multiplies review cost by push count.',
        "sources": ['https://code.claude.com/docs/en/code-review-setup', 'https://code.claude.com/docs/en/code-review-costs'],
        "attributes": {'mode': 'After every push'},
    },
    {
        "id": 'review_runs_manual_comment_command',
        "class": 'CIIntegration',
        "label": 'Manual review-run mode starts only from @claude review command',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official setup and costs documentation: Manual (@claude review) performs no review on open or push; the review starts only when the comment command requests it.',
        "sources": ['https://code.claude.com/docs/en/code-review-setup', 'https://code.claude.com/docs/en/code-review-costs'],
        "attributes": {'mode': 'Manual (@claude review)'},
    },
    {
        "id": 'review_tip_comment_toggle',
        "class": 'Capability',
        "label": 'Show tips toggle posts short no-review explanation comments when enabled',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official setup documentation: a tip comment explains why no review started and what to do next. Show tips on pull requests is on by default; disabling it stops Manual, fork, unauthorized-command, and unlinked-organization explanation comments.',
        "sources": ['https://code.claude.com/docs/en/code-review-setup'],
        "attributes": {'default_enabled': True, 'toggle': 'Show tips on pull requests'},
    },
    {
        "id": 'review_org_wide_coverage_eligibility',
        "class": 'CIIntegration',
        "label": 'Whole GitHub organization coverage requires owner, github.com, and spend limit',
        "license_status": 'official-public-docs-derived',
        "summary": "Official setup documentation: covering every repository in a GitHub organization requires the connected GitHub account to own that GitHub organization; the organization must be on github.com because GitHub Enterprise Server instances and personal GitHub accounts are ineligible; and a monthly spend limit for the Claude organization or Code Review must be set. Coverage applies from each repository's next pull request.",
        "sources": ['https://code.claude.com/docs/en/code-review-setup'],
        "attributes": {'host': 'github.com', 'required_limit': 'monthly spend limit'},
    },
    {
        "id": 'review_billing_organization_usage_credits',
        "class": 'PermissionBoundary',
        "label": 'Code Review billed to organization through usage credits, not the PR developer',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official costs documentation: Code Review has no flat per-review price and bills token usage through usage credits separately from plan included usage. Reviews are billed to the organization, not the developer who opened or requested the PR; costs appear on the Anthropic bill even for Bedrock, Agent Platform, or Foundry users of other Claude Code features.',
        "sources": ['https://code.claude.com/docs/en/code-review-costs'],
        "attributes": {'billed_to': 'organization', 'billing_unit': 'usage credits'},
    },
    {
        "id": 'review_spend_limit_skip_conditions',
        "class": 'PermissionBoundary',
        "label": 'Review skips when Code Review limit, organization limit, credits balance, or one-review cost remains insufficient',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official costs documentation: Code Review skips reviews when the Code Review monthly spend limit, the organization overall monthly usage-credit spend limit, or the usage-credit balance runs out; it also skips when what remains is less than the expected cost of one review.',
        "sources": ['https://code.claude.com/docs/en/code-review-costs'],
        "attributes": {'skip_conditions': ['Code Review spend limit', 'organization spend limit', 'usage credits balance', 'remaining balance below one expected review cost']},
    },
    {
        "id": 'review_analytics_usage_sections',
        "class": 'Capability',
        "label": 'Code Review analytics sections: PRs, cost, feedback, findings, repository breakdown',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official costs documentation: claude.ai/analytics/code-review shows PRs reviewed over the selected range, month-to-date Code Review cost, auto-resolved review comments, daily findings by severity, and a per-repository breakdown with PR counts, resolved comments, review runs, estimated cost, and per-PR view.',
        "sources": ['https://code.claude.com/docs/en/code-review-costs'],
        "attributes": {'sections': ['PRs reviewed', 'Code Review cost', 'Code Review feedback', 'Code Review findings', 'Repository breakdown']},
    },
    {
        "id": 'local_review_fix_edits_permission_mode',
        "class": 'PermissionBoundary',
        "label": 'Local --fix applies findings to working tree through permission mode',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official local review documentation: --fix asks Claude to apply findings to the working tree after the review; without --fix the review requests a report only. Either way, any edit goes through the local permission mode.',
        "sources": ['https://code.claude.com/docs/en/code-review-local'],
        "attributes": {'flag': '--fix', 'edit_target': 'working tree'},
    },
    {
        "id": 'local_review_comment_pr_mr_posting',
        "class": 'CIIntegration',
        "label": 'Local --comment posts findings to GitHub PR inline comments or GitLab MR note',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official local review documentation: --comment posts findings on a GitHub pull request as inline comments, or on a GitLab merge request as a single note.',
        "sources": ['https://code.claude.com/docs/en/code-review-local'],
        "attributes": {'flag': '--comment', 'github_target': 'pull request inline comments', 'gitlab_target': 'merge request single note'},
    },
    {
        "id": 'local_review_target_pr_branch_path_commit_range',
        "class": 'Capability',
        "label": 'Local review target accepts PR number, branch, path, or Git revision range',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official local review documentation: with no target, /code-review reviews branch commits ahead of upstream plus uncommitted changes; the target text can be a pull-request number, branch name, file or directory path, or Git revision range such as HEAD~15..HEAD, main...my-feature, or a commit hash range.',
        "sources": ['https://code.claude.com/docs/en/code-review-local'],
        "attributes": {'target_types': ['pull request number', 'branch name', 'file or directory path', 'Git revision range']},
    },
    {
        "id": 'local_review_report_channels_text_and_findings_list',
        "class": 'Capability',
        "label": 'Review findings reported in terminal/-p text or host-app ReportFindings list',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official local review documentation: findings appear as reply text in a terminal session, where /code-review runs as a forked subagent, and in a -p run with text or JSON output. A host application that requests the findings list, such as the desktop app, receives them through ReportFindings instead.',
        "sources": ['https://code.claude.com/docs/en/code-review-local'],
        "attributes": {'terminal_run': 'forked subagent', 'headless_output': '-p text or JSON output'},
    },
    {
        "id": 'local_review_effort_level_persistence_boundary',
        "class": 'Capability',
        "label": 'Non-interactive effort level does not update remembered local review level',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official local review documentation: when no level is typed, the review reuses the last low-through-max level from an earlier session and shows a reuse notice. A typed level changes what later runs reuse; a level passed in a non-interactive -p run does not update the remembered level; ultra has its own level behavior.',
        "sources": ['https://code.claude.com/docs/en/code-review-local'],
        "attributes": {'persisted': 'interactive typed level', 'non_interactive_not_persisted': True},
    },
    {
        "id": 'local_scheduled_task_no_cloud_ultrareview',
        "class": 'Capability',
        "label": 'Session-scoped scheduled /code-review never launches cloud UltraReview',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official local review documentation: a session-scoped scheduled task with /code-review as its prompt runs the review, but never launches the cloud review; schedule /code-review without the ultra argument.',
        "sources": ['https://code.claude.com/docs/en/code-review-local'],
        "attributes": {'scheduled_scope': 'session-scoped scheduled task', 'cloud_ultrareview_launched': False},
    },
    {
        "id": 'bundled_code_review_skill_no_disk_md',
        "class": 'Skill',
        "label": 'Bundled /code-review instructions are built in; no on-disk SKILL.md to edit',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official local review documentation: /code-review is a bundled skill whose instructions are built into Claude Code, so there is no SKILL.md file on disk to open or edit; project rules belong in CLAUDE.md. A project or personal skill named code-review can replace the bundled command, while /review keeps running the bundled review.',
        "sources": ['https://code.claude.com/docs/en/code-review-local'],
        "attributes": {'on_disk_skill_md': False},
    },
    {
        "id": 'managed_service_reads_both_instructions_local_claude_md_only',
        "class": 'MemoryFile',
        "label": 'Managed review reads REVIEW.md and CLAUDE.md; local review follows CLAUDE.md only and not REVIEW.md',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official local review documentation: the local review follows CLAUDE.md, including in a non-interactive -p run, and does not read REVIEW.md; REVIEW.md configures the managed Code Review service on GitHub pull requests. This separates managed-service review guidance from local session review input.',
        "sources": ['https://code.claude.com/docs/en/code-review-local'],
        "attributes": {'managed_reads': ['REVIEW.md', 'CLAUDE.md'], 'local_reads': ['CLAUDE.md'], 'local_does_not_read': 'REVIEW.md'},
    },
    {
        "id": 'review_plan_team_enterprise_eligibility',
        "class": 'Product',
        "label": 'Code Review availability requires Team or Enterprise plan',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official Code Review availability documentation: plans supported are Team and Enterprise; local /code-review remains available on other plans as a session review rather than the managed service.',
        "sources": ['https://code.claude.com/docs/en/code-review'],
        "attributes": {'plans': ['Team', 'Enterprise']},
    },
    {
        "id": 'review_zdr_hipaa_baa_unavailable_boundary',
        "class": 'SecurityBoundary',
        "label": 'Code Review unavailable with ZDR, HIPAA configuration, or outside BAA coverage',
        "license_status": 'official-public-docs-derived',
        "summary": "Official availability documentation: Code Review is unavailable to organizations with Zero Data Retention enabled or the HIPAA configuration applied, and is not covered under Anthropic's Business Associate Agreement (BAA).",
        "sources": ['https://code.claude.com/docs/en/code-review'],
        "attributes": {'unavailable_for': ['Zero Data Retention organization', 'HIPAA configuration applied'], 'outside_baa': True},
    },
    {
        "id": 'review_cmek_unavailable_boundary',
        "class": 'SecurityBoundary',
        "label": 'Code Review not yet available for organizations using customer-managed encryption keys',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official availability documentation: Code Review is not yet available for organizations that use customer-managed encryption keys (CMEK).',
        "sources": ['https://code.claude.com/docs/en/code-review'],
        "attributes": {'feature': 'customer-managed encryption keys', 'status': 'not yet available'},
    },
    {
        "id": 'review_third_party_provider_requires_claude_org',
        "class": 'ModelService',
        "label": 'Bedrock, Agent Platform, or Foundry use still requires a Claude organization on an eligible plan',
        "license_status": 'official-public-docs-derived',
        "summary": 'Official availability documentation: developers may use Claude Code through Amazon Bedrock, Google Cloud Agent Platform, or Microsoft Foundry, but the organization still needs a Claude organization on one of the eligible plans.',
        "sources": ['https://code.claude.com/docs/en/code-review'],
        "attributes": {'providers': ['Amazon Bedrock', 'Google Cloud Agent Platform', 'Microsoft Foundry'], 'requires': 'Claude organization on eligible plan'},
    },
    {
        "id": 'entry_2_1_323_review_cost_csv_download',
        "class": 'CIIntegration',
        "label": '2.1.323 Code Review admin settings Download CSV exports review costs by repository and period',
        "license_status": 'official-public-changelog-entry',
        "summary": 'Changelog 2.1.323: a Download CSV button was added to Code Review admin settings to export review costs per repository by month, week, or day, for one repository, one GitHub organization, or all.',
        "sources": ['https://code.claude.com/docs/en/changelog'],
        "attributes": {'release': '2.1.323', 'topic': 'review_cost_csv_download'},
    },
    {
        "id": 'entry_2_1_318_review_analytics_network_retry',
        "class": 'Capability',
        "label": '2.1.318 Code Review analytics retries once after server or network failure and shows Try again banner',
        "license_status": 'official-public-changelog-entry',
        "summary": 'Changelog 2.1.318: the Code Review analytics page retries once after a server or network failure, then shows a Try again banner instead of empty cards.',
        "sources": ['https://code.claude.com/docs/en/changelog'],
        "attributes": {'release': '2.1.318', 'topic': 'review_analytics_network_retry'},
    },
    {
        "id": 'entry_2_1_316_review_findings_severity_card',
        "class": 'Capability',
        "label": '2.1.316 Analytics findings-by-severity card totals findings, daily stacked chart, and per-severity counts',
        "license_status": 'official-public-changelog-entry',
        "summary": "Changelog 2.1.316: a findings-by-severity card was added to the Code Review analytics page, showing the period's total findings, a daily chart stacked by severity, and each severity count.",
        "sources": ['https://code.claude.com/docs/en/changelog'],
        "attributes": {'release': '2.1.316', 'topic': 'review_findings_by_severity'},
    },
    {
        "id": 'entry_2_1_312_review_late_push_current_commit',
        "class": 'CIIntegration',
        "label": '2.1.312 Late GitHub push event reviews the pull request current commit instead of stale commit',
        "license_status": 'official-public-changelog-entry',
        "summary": "Changelog 2.1.312: Code Review previously reviewed an outdated commit, or none at all, when GitHub delivered a push event late; it now reviews the pull request's current commit.",
        "sources": ['https://code.claude.com/docs/en/changelog'],
        "attributes": {'release': '2.1.312', 'topic': 'review_late_push_current_commit'},
    },
    {
        "id": 'entry_2_1_311_review_retry_exhausted_no_automatic_review',
        "class": 'CIIntegration',
        "label": '2.1.311 Check run states no further automatic review after automatic retry still cannot analyze change',
        "license_status": 'official-public-changelog-entry',
        "summary": "Changelog 2.1.311: Code Review's check run says no further automatic review will start when the model still cannot analyze a change on the automatic retry.",
        "sources": ['https://code.claude.com/docs/en/changelog'],
        "attributes": {'release': '2.1.311', 'topic': 'review_retry_exhausted_no_automatic_review'},
    },
    {
        "id": 'entry_2_1_311_review_session_start_transient_fault_retry',
        "class": 'CIIntegration',
        "label": '2.1.311 Review session start transient server fault retried once automatically and check run notes it',
        "license_status": 'official-public-changelog-entry',
        "summary": 'Changelog 2.1.311: a review whose session fails to start because of a transient server fault is retried once automatically, and its check run says so.',
        "sources": ['https://code.claude.com/docs/en/changelog'],
        "attributes": {'release': '2.1.311', 'topic': 'review_session_start_transient_fault_retry'},
    },
    {
        "id": 'entry_2_1_319_review_unlink_org_all_repositories_off',
        "class": 'CIIntegration',
        "label": '2.1.319 Unlinking GitHub organization turns off its All repositories Code Review setting',
        "license_status": 'official-public-changelog-entry',
        "summary": 'Changelog 2.1.319: unlinking a GitHub organization also turns off its All repositories setting in Code Review; it stays off after relinking until turned back on.',
        "sources": ['https://code.claude.com/docs/en/changelog'],
        "attributes": {'release': '2.1.319', 'topic': 'review_unlink_org_all_repositories_off'},
    },
]

LINKS = [
    ('review_severity_important', 'integrates_with', 'ci_review_levels', 'Important severity hangs on existing review-level anchor.'),
    ('review_severity_nit', 'integrates_with', 'ci_review_levels', 'Nit severity hangs on existing review-level anchor.'),
    ('review_severity_preexisting', 'integrates_with', 'ci_review_levels', 'Pre-existing severity hangs on existing review-level anchor.'),
    ('review_check_run_status_neutral_skipped', 'integrates_with', 'ci_code_review_service', 'Check-run status groups with existing managed review service anchor.'),
    ('review_severity_count_html_comment', 'integrates_with', 'ci_code_review_service', 'Omitted-finding count boundary groups with review service anchor.'),
    ('review_comment_command_gate', 'constrained_by', 'perm_manual', 'Comment command gate groups with existing permission-mode anchor.'),
    ('review_draft_fork_automatic_skip', 'integrates_with', 'wf_pull_request', 'Draft/fork skip boundary groups with pull-request workflow anchor.'),
    ('approvals_policy_consumes_review_result', 'integrates_with', 'doc_claude_approvals_check', 'Approvals consumption hangs on existing Approvals policy anchor.'),
    ('github_action_trigger_phrase_separation', 'integrates_with', 'claude_code_action', 'Action trigger separation hangs on existing GitHub Action anchor.'),
    ('review_md_at_included_files_rule', 'integrates_with', 'mem_review_md', '@ include rule extends existing REVIEW.md memory-file anchor.'),
    ('review_md_subdirectory_exclusion_limit', 'constrained_by', 'mem_review_md', 'Subdirectory exclusion boundary groups with REVIEW.md anchor.'),
    ('review_md_skill_source_copy_boundary', 'integrates_with', 'glossary_bundled_skills', 'Skill source-copy boundary groups with bundled-skills anchor.'),
    ('review_instructions_base_default_branch_boundary', 'constrained_by', 'mem_review_md', 'Branch-source boundary constrains existing REVIEW.md anchor.'),
    ('review_setup_owner_role_requirement', 'integrates_with', 'ci_code_review_service', 'Owner-role requirement groups with review service anchor.'),
    ('review_setup_github_org_owner_app_install', 'integrates_with', 'doc_github_app_shared_permissions', 'GitHub app installation requirement hangs on shared-permissions anchor.'),
    ('review_setup_repository_write_access', 'integrates_with', 'ci_trigger_write_access', 'Repository write-access requirement groups with existing write-access anchor.'),
    ('review_runs_once_after_pr_creation', 'integrates_with', 'ci_code_review_service', 'Once-per-PR run mode hangs on review service anchor.'),
    ('review_runs_after_every_push', 'integrates_with', 'ci_code_review_service', 'Every-push run mode hangs on review service anchor.'),
    ('review_runs_manual_comment_command', 'integrates_with', 'ci_code_review_service', 'Manual run mode hangs on review service anchor.'),
    ('review_tip_comment_toggle', 'integrates_with', 'ci_code_review_service', 'Tip-comment toggle groups with review service anchor.'),
    ('review_org_wide_coverage_eligibility', 'constrained_by', 'ci_code_review_service', 'Organization-wide coverage eligibility constrains review service anchor.'),
    ('review_billing_organization_usage_credits', 'integrates_with', 'doc_analytics_team_enterprise_dashboard', 'Billing ownership boundary groups with analytics dashboard anchor.'),
    ('review_spend_limit_skip_conditions', 'constrained_by', 'doc_analytics_team_enterprise_dashboard', 'Spend skip conditions constrain existing analytics dashboard anchor.'),
    ('review_analytics_usage_sections', 'integrates_with', 'doc_analytics_team_enterprise_dashboard', 'Review-specific analytics sections hang on existing dashboard anchor.'),
    ('local_review_fix_edits_permission_mode', 'constrained_by', 'perm_manual', 'Local fix-edit boundary constrains permission-mode anchor.'),
    ('local_review_comment_pr_mr_posting', 'integrates_with', 'ci_gitlab_pipeline', 'Comment posting boundary groups with GitLab pipeline anchor; GitHub PR side documents local GitHub posting.'),
    ('local_review_target_pr_branch_path_commit_range', 'integrates_with', 'bp_code_review_subagent', 'Review target options hang on existing review subagent anchor.'),
    ('local_review_report_channels_text_and_findings_list', 'integrates_with', 'tool_report_findings', 'Report channel grouping hangs on existing ReportFindings tool anchor.'),
    ('local_review_effort_level_persistence_boundary', 'constrained_by', 'cli_cmd_ultrareview', 'Effort persistence boundary constrains existing review command anchor.'),
    ('local_scheduled_task_no_cloud_ultrareview', 'constrained_by', 'cli_cmd_ultrareview', 'Scheduled-task cloud boundary constrains UltraReview command anchor.'),
    ('bundled_code_review_skill_no_disk_md', 'integrates_with', 'glossary_bundled_skills', 'Bundled review skill fact hangs on existing bundled-skills anchor.'),
    ('managed_service_reads_both_instructions_local_claude_md_only', 'integrates_with', 'mem_claude_md', 'Instruction-reading difference hangs on CLAUDE.md anchor.'),
    ('review_plan_team_enterprise_eligibility', 'integrates_with', 'doc_deployment_claude_for_teams', 'Plan eligibility hangs on Teams deployment anchor.'),
    ('review_zdr_hipaa_baa_unavailable_boundary', 'constrained_by', 'doc_legal_zdr_organization_configuration', 'Retention and HIPAA boundary groups with existing ZDR configuration anchor.'),
    ('review_cmek_unavailable_boundary', 'constrained_by', 'doc_legal_hipaa_baa_configuration', 'CMEK availability boundary groups with existing compliance configuration anchor.'),
    ('review_third_party_provider_requires_claude_org', 'constrained_by', 'feat_third_party_provider', 'Provider eligibility boundary constrains existing third-party provider anchor.'),
    ('entry_2_1_323_review_cost_csv_download', 'integrates_with', 'ci_code_review_service', 'Changelog 2.1.323 review entry groups with review service anchor.'),
    ('entry_2_1_318_review_analytics_network_retry', 'integrates_with', 'ci_code_review_service', 'Changelog 2.1.318 review entry groups with review service anchor.'),
    ('entry_2_1_316_review_findings_severity_card', 'integrates_with', 'ci_code_review_service', 'Changelog 2.1.316 review entry groups with review service anchor.'),
    ('entry_2_1_312_review_late_push_current_commit', 'integrates_with', 'ci_code_review_service', 'Changelog 2.1.312 review entry groups with review service anchor.'),
    ('entry_2_1_311_review_retry_exhausted_no_automatic_review', 'integrates_with', 'ci_code_review_service', 'Changelog 2.1.311 review entry groups with review service anchor.'),
    ('entry_2_1_311_review_session_start_transient_fault_retry', 'integrates_with', 'ci_code_review_service', 'Changelog 2.1.311 review entry groups with review service anchor.'),
    ('entry_2_1_319_review_unlink_org_all_repositories_off', 'integrates_with', 'ci_code_review_service', 'Changelog 2.1.319 review entry groups with review service anchor.'),
]

RELATION_LABELS = {
    "instance_of": "instance of",
    "depends_on": "依赖",
    "integrates_with": "集成关联",
    "constrained_by": "受边界约束",
    "exposes": "提供能力",
    "bundles": "捆绑",
    "connects_via": "经由协议连通",
    "delegates_to": "委派给",
}

def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    ids = {item["id"] for item in instances}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
    targets = set(ids)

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
        targets.add(item["id"])

    added_relations = 0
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
    print(f"added_instances={len(NEW)} added_relations={added_relations}")
    print(f"total_instances={len(instances)} total_relations={len(relations)}")

if __name__ == "__main__":
    main()
