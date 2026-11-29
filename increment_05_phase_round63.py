#!/usr/bin/env python3
"""05-phase round 63: merge verified official docs and changelog boundary entries.

Rule: write after re-reading the disk JSON; skip IDs, labels and triples already
present; every new instance is mounted on an existing anchor through a whitelist
relation. Sources are public Claude Code documentation and the public changelog.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

AUTH = "https://code.claude.com/docs/en/authentication.md"
FOUNDRY = "https://code.claude.com/docs/en/microsoft-foundry.md"
VERTEX = "https://code.claude.com/docs/en/google-vertex-ai.md"
BEDROCK = "https://code.claude.com/docs/en/amazon-bedrock.md"
APPROVALS = "https://code.claude.com/docs/en/approvals-pull-requests.md"
ADMIN = "https://code.claude.com/docs/en/admin-setup.md"
GHES = "https://code.claude.com/docs/en/github-enterprise-server.md"
ACTION_CLOUD = "https://code.claude.com/docs/en/github-actions-cloud-providers.md"
PLUGINS_INSTALL = "https://code.claude.com/docs/en/plugins/install.md"
PLUGINS_SECURITY = "https://code.claude.com/docs/en/plugins/security.md"
PLUGINS_MARKET = "https://code.claude.com/docs/en/plugins/marketplace-reference.md"
STEWARD = "https://code.claude.com/docs/en/pr-steward-setup.md"
SECURITY = "https://code.claude.com/docs/en/claude-security.md"
INTERACTIVE = "https://code.claude.com/docs/en/interactive-mode.md"
SETTINGS_EXAMPLE = "https://code.claude.com/docs/en/settings-example.md"
AGENTS = "https://code.claude.com/docs/en/agents.md"
HOOKS_GUIDE = "https://code.claude.com/docs/en/hooks-guide.md"
CHANGELOG = "https://code.claude.com/docs/en/changelog.md"

instances = [
    {
        "id": "doc_auth_credential_resolution_order",
        "class": "Capability",
        "label": "Authentication credential resolution order: provider, Bearer token, API key, helper, OAuth token, profile/federation, login OAuth",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public credential-order boundary; the order decides which stored or ambient credential the session uses, but does not weaken any provider-side access policy, token scope or login requirement.",
        "summary": "Official authentication reference: when multiple credentials are present, Claude Code resolves them in seven documented steps: cloud provider credentials (Bedrock/Vertex/Foundry flags), ANTHROPIC_AUTH_TOKEN as Authorization Bearer, ANTHROPIC_API_KEY as X-Api-Key, apiKeyHelper script output, CLAUDE_CODE_OAUTH_TOKEN, Anthropic profile and federation credentials, and finally /login subscription OAuth. A logged-in gateway session sits outside this chain and outranks ambient provider credentials. The entry records the documented order only; it does not model token lifetimes, encryption or provider-side RBAC.",
        "sources": [AUTH],
        "attributes": {"origin": "official-public-docs", "concept": "auth-credential-order", "page": "authentication"},
    },
    {
        "id": "doc_auth_api_key_helper_timing_boundary",
        "class": "SecurityBoundary",
        "label": "apiKeyHelper slow-helper 10-second notice and three-attempt failure boundary",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public helper-script execution boundary: the helper runs to produce a credential; slow or failing output cannot bypass provider authentication or expose other stored secrets.",
        "summary": "Official authentication reference: if apiKeyHelper takes longer than 10 seconds to return a key, Claude Code shows a warning notice in the prompt bar with the elapsed time. When the script exits with an error, times out, or prints nothing, requests fail with the helper-failing message within three attempts. The entry records this documented timing and retry boundary; helper credential contents and vault internals are not modeled.",
        "sources": [AUTH],
        "attributes": {"origin": "official-public-docs", "concept": "auth-helper-timing", "page": "authentication"},
    },
    {
        "id": "doc_foundry_bearer_token_third_auth_mode",
        "class": "ModelService",
        "label": "Microsoft Foundry third authentication mode: ANTHROPIC_FOUNDRY_AUTH_TOKEN Bearer token above API key and Azure default credential chain",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Foundry authentication boundary; the Bearer token still carries Entra access rights decided by Azure, and the entry does not model Entra group mappings or token exchange internals.",
        "summary": "Official Foundry reference: Foundry supports API key (ANTHROPIC_FOUNDRY_API_KEY), Entra ID through the Azure SDK default credential chain, and a Bearer token passed as ANTHROPIC_FOUNDRY_AUTH_TOKEN on every Authorization header. The Bearer token takes precedence over the API key and the default credential chain. Under Foundry, the /logout command is unavailable because authentication is handled through Azure credentials. The entry records the three documented modes and their precedence against the existing Foundry anchor.",
        "sources": [FOUNDRY],
        "attributes": {"origin": "official-public-docs", "concept": "foundry-auth-modes", "page": "microsoft-foundry"},
    },
    {
        "id": "doc_vertex_aiplatform_user_iam_role",
        "class": "ModelService",
        "label": "Google Cloud Agent Platform IAM role roles/aiplatform.user includes aiplatform.endpoints.predict for invocation and token counting",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public GCP IAM role boundary; the role grants invocation and token-counting permission documented by Anthropic; project-level organization policies, custom roles and data-access permissions are outside this entry.",
        "summary": "Official Vertex reference: assign the roles/aiplatform.user role to a caller; it includes aiplatform.endpoints.predict, the permission required for model invocation and token counting. Custom roles are permitted, and a dedicated GCP project is recommended. The entry records the documented standard role and required permission only; it does not model service-account impersonation or VPC-SC configuration.",
        "sources": [VERTEX],
        "attributes": {"origin": "official-public-docs", "concept": "vertex-iam-role", "page": "google-vertex-ai"},
    },
    {
        "id": "doc_bedrock_invoke_model_iam_policy",
        "class": "PermissionBoundary",
        "label": "Amazon Bedrock IAM policy: InvokeModel, InvokeModelWithResponseStream, ListInferenceProfiles, GetInferenceProfile and Marketplace subscription actions",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public AWS IAM policy boundary: listed permissions allow model invocation, inference-profile listing and resolution; scoped Resource ARNs and narrower bearer-token policies remain under the caller's AWS configuration.",
        "summary": "Official Bedrock reference: the documented IAM allow statement grants bedrock:InvokeModel, bedrock:InvokeModelWithResponseStream, bedrock:ListInferenceProfiles and bedrock:GetInferenceProfile over inference-profile, application-inference-profile and foundation-model ARNs, plus aws-marketplace:ViewSubscriptions and aws-marketplace:Subscribe conditioned on the Bedrock service. GetInferenceProfile resolves an application inference-profile ARN to its backing foundation model; if the permission is missing, Claude Code recovers once by retrying with an alternate request shape, adding an extra round-trip per new model. The entry records the documented actions and retry boundary only.",
        "sources": [BEDROCK],
        "attributes": {"origin": "official-public-docs", "concept": "bedrock-iam-policy", "page": "amazon-bedrock"},
    },
    {
        "id": "doc_approvals_check_title_status_classes",
        "class": "CIIntegration",
        "label": "Claude Approvals check title statuses: waiting on human, waiting on Code Review or classifier, rule or policy held, passed or nothing ran",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public check-status classification boundary; titles describe the evaluation state and next step, not an approval grant, seat count entitlement or merge permission.",
        "summary": "Official Approvals PR reference: the check title groups into four documented classes: Approvals waits for a person (human review or dismissing Claude's review); waits for Code Review, a repo/change-risk rule or a classifier result; a rule or policy file keeps the PR from passing (held by findings, held rule, uncovered file, broken policy file); or Approvals passed and nothing blocked (passed with no Claude approval, uncovered file not blocking, observe mode not evaluated yet). The entry records these title classes and their next-action semantics against the existing Approvals check anchor.",
        "sources": [APPROVALS],
        "attributes": {"origin": "official-public-docs", "concept": "approvals-status-titles", "page": "approvals-pull-requests"},
    },
    {
        "id": "doc_admin_github_account_owner_member_connection",
        "class": "IntegrationArtifact",
        "label": "Connected GitHub accounts: Owner connection installs the App on an org; Member connection links accounts the member owns where the App is installed",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public GitHub connection boundary: linking an account records the App installation relation; it does not grant Claude Code repository write access, merge rights or the member's cloud GitHub permissions.",
        "summary": "Official admin setup: an Owner connection clicks Connect or Add organization and installs the Claude GitHub App on a GitHub organization; this requires an Owner of the Claude organization who also owns the GitHub organization. A Member connection links the GitHub accounts that member owns where the App is already installed, including a personal account and owned organizations. Unlinking leaves the App installed on GitHub; unless account linking is restricted, the account links again on the next owner connection. Enterprise compliance activity types are github_app_installation_linked and github_app_installation_unlinked. The entry records the documented Owner/Member relation boundary only.",
        "sources": [ADMIN],
        "attributes": {"origin": "official-public-docs", "concept": "github-account-connection", "page": "admin-setup"},
    },
    {
        "id": "doc_ghes_feature_support_matrix",
        "class": "CIIntegration",
        "label": "GitHub Enterprise Server support: cloud sessions, Code Review, Claude Security, Teleport, marketplaces and Actions supported; contribution metrics and GitHub MCP server not supported",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public GHES feature-support boundary; a supported feature still follows its own surface permissions and credential rules, and an unsupported entry records a missing capability rather than a permission denial.",
        "summary": "Official GHES reference: supported on GitHub Enterprise Server are cloud sessions, automated Code Review, Claude Security (Enterprise public beta), Teleport sessions between cloud and terminal, plugin marketplaces hosted on the instance, and GitHub Actions (manual workflow setup; /install-github-app is github.com only). Contribution metrics require repositories hosted on github.com and are not supported; the GitHub MCP server does not work with GHES instances, where the gh CLI configured for the GHES host is the documented local alternative. The entry records the documented matrix rows and the MCP substitute boundary.",
        "sources": [GHES],
        "attributes": {"origin": "official-public-docs", "concept": "ghes-support-matrix", "page": "github-enterprise-server"},
    },
    {
        "id": "doc_ghes_github_app_permissions_events",
        "class": "CIIntegration",
        "label": "GHES GitHub App permissions and webhook events cover cloud sessions, Code Review, Claude Security and marketplaces; manifest fixed at app creation",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public GHES App permission boundary: the manifest-defined permissions and events authorize the listed surfaces; GitHub installation approval and owner-managed permission changes remain outside this ontology entry.",
        "summary": "Official GHES reference: the guided setup generates a GitHub App manifest; its configured permissions and subscribed webhook events together cover cloud sessions, Code Review, Claude Security and plugin marketplaces, including repository hooks read/write for marketplace webhooks when Sync automatically is on. GitHub applies a manifest only when the app is created: an app created from an earlier manifest keeps its permissions and events until a GitHub owner approves the new permissions on each installation. Missing permissions must be added in the app's settings on the GHES instance. The entry records this documented manifest lifetime and approval boundary.",
        "sources": [GHES],
        "attributes": {"origin": "official-public-docs", "concept": "ghes-app-permissions", "page": "github-enterprise-server"},
    },
    {
        "id": "doc_action_cloud_provider_oidc_inputs",
        "class": "CIIntegration",
        "label": "GitHub Action provider inputs use_bedrock / use_vertex / use_foundry; OIDC short-lived credentials, no long-lived cloud secret in the repository",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public CI credential boundary: the workflow exchanges the issued OIDC token for short-lived cloud credentials; repository secrets, cloud role trust policy and subject conditions are configured outside this entry.",
        "summary": "Official GitHub Actions cloud-provider reference: to route inference through the caller's cloud account, the Action provider input selects use_bedrock: true, use_vertex: true, or use_foundry: true. The workflow authenticates with the GitHub-issued OIDC token, so no long-lived cloud credential is stored in the repository. AWS trusts a GitHub OIDC provider at https://token.actions.githubusercontent.com with audience sts.amazonaws.com; GCP uses a Workload Identity Pool with a GitHub OIDC provider and a repository attribute condition; Azure uses an Entra application with a federated credential for the repository. The workflow needs the id-token: write permission to issue the OIDC token. The entry records the documented input and trust-federation boundary only.",
        "sources": [ACTION_CLOUD],
        "attributes": {"origin": "official-public-docs", "concept": "action-cloud-oidc", "page": "github-actions-cloud-providers"},
    },
    {
        "id": "doc_plugin_install_scope_user_project_local",
        "class": "Plugin",
        "label": "Plugin install scopes: user (~/.claude/settings.json), project (.claude/settings.json committed) and local (.claude/settings.local.json); local overrides project overrides user",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public plugin enablement scope boundary: scope decides where the enabledPlugins entry is written; it does not grant a collaborator the downloaded plugin files or relax installation trust.",
        "summary": "Official plugin install reference: User scope enables the plugin for the user across every project on the machine, recorded in enabledPlugins in ~/.claude/settings.json. Project scope enables it for everyone working in the repository, recorded in committed .claude/settings.json; committing the entry turns the plugin on for collaborators but does not download it to their machines, so each collaborator runs the project-scope install once per clone. Local scope enables it for the user in this repository only, in .claude/settings.local.json. Precedence runs local over project over user. A manifest defaultEnabled:false plugin installs but stays off until enabled. The entry records the documented three-scope enablement and download distinction.",
        "sources": [PLUGINS_INSTALL],
        "attributes": {"origin": "official-public-docs", "concept": "plugin-install-scope", "page": "plugins/install"},
    },
    {
        "id": "doc_plugin_dependency_install_disable_uninstall",
        "class": "Plugin",
        "label": "Plugin declared dependencies: installed and enabled at scope; enable activates installed disabled deps; disable refuses while another plugin needs it; uninstalled deps remain until prune",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public plugin dependency lifecycle boundary: dependency state follows the host plugin's enablement; the entry does not model package-manager resolution, supply-chain signatures or marketplace trust decisions.",
        "summary": "Official plugin dependency reference: enabling a plugin also enables its dependencies that are installed but disabled; if a declared dependency is not installed, enable fails and instructs the user to install it first. Disabling refuses while another plugin still needs the dependency. On uninstall, auto-installed dependencies remain until claude plugin prune removes them. The entry records the documented install, enable, disable and uninstall dependency transitions against the existing dependency version-range anchor; optionalDependencies semantics are covered by the separate optional-dependencies entry.",
        "sources": [PLUGINS_INSTALL],
        "attributes": {"origin": "official-public-docs", "concept": "plugin-dependency-lifecycle", "page": "plugins/install"},
    },
    {
        "id": "doc_steward_repository_start_option_modes",
        "class": "CodingAgent",
        "label": "PR Steward per-repository start options: Manual (@claude steward or watching label), On, On including drafts, Off",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Steward activation boundary: the repository switch decides when Steward may start on a PR; it does not itself approve the PR, grant review rights or waive the write-access requirement for the manual trigger.",
        "summary": "Official PR Steward setup: the repository Steward setting has four documented options. Manual (@claude steward) starts when a write-access person comments @claude steward or adds the claude-pr-steward-watching label. On starts Steward on eligible pull requests; On (including drafts) also works on drafts; Off stops new starts while Steward may finish PRs already carrying the watching label. The entry records the documented start modes and the manual write-access trigger boundary against the existing Steward agent anchor.",
        "sources": [STEWARD],
        "attributes": {"origin": "official-public-docs", "concept": "steward-start-options", "page": "pr-steward-setup"},
    },
    {
        "id": "doc_steward_excluded_users_author_filter",
        "class": "CodingAgent",
        "label": "PR Steward Excluded users: GitHub usernames skipped from Steward work under the Steward switch",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Steward author filter boundary: excluding a username skips Steward work under that author; it does not block the author from opening PRs or remove their existing review permissions.",
        "summary": "Official PR Steward setup: to skip an author, add their GitHub username to Excluded users under the Steward switch; the same option applies when turning Steward off for one author. The entry records the documented username filter and its scope under the repository Steward switch; it does not model identity-provider group mappings or GitHub team membership.",
        "sources": [STEWARD],
        "attributes": {"origin": "official-public-docs", "concept": "steward-excluded-users", "page": "pr-steward-setup"},
    },
    {
        "id": "doc_steward_spend_cap_and_monthly_limit_pause",
        "class": "CodingAgent",
        "label": "PR Steward limits: monthly organization or usage-credit limit pauses and resumes on next push or comment; repository spend cap stops the PR and a writer can restart with the full cap",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Steward quota boundary: limits pause or stop Steward work; they do not cancel an existing review, remove a PR comment, or authorize spending above a cloud-provider or organization quota.",
        "summary": "Official PR Steward setup: when Steward reaches its monthly limit or the organization usage-credit limit, it pauses and resumes at the next push or comment once usage credits can pay again. The repository spend cap stops Steward on that pull request; spend may pass the cap before it stops, and a person with write access can start it again with the full cap. When Steward works on a pull request for more than about a week, it can start a new cloud session and the full cap applies again. The entry records the documented pause, restart and fresh-session cap boundary only.",
        "sources": [STEWARD],
        "attributes": {"origin": "official-public-docs", "concept": "steward-spend-limit", "page": "pr-steward-setup"},
    },
    {
        "id": "doc_security_scan_effort_low_medium_high",
        "class": "Skill",
        "label": "claude-security scan effort low, medium, high: same independent verification; low skips the architecture map, high adds same-code vulnerability hunting",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public scan-depth boundary: effort controls agent depth and token cost; findings still pass the same independent verifier, and effort does not change scan scope permissions or repository file access.",
        "summary": "Official Claude Security plugin reference: findings go through the same independent verification at low, medium and high. Low is a quick first look and skips the architecture map when scanning a codebase; medium is the default; high does what medium does plus more hunting for vulnerabilities in the same code. A large-repository scan that finds less can use high, rescan, or both; each can surface findings a medium scan misses. The change scan accepts --change-scan-effort high, which uses more agents, takes longer and costs several times as much, and lists vulnerabilities older than the change. The entry records the documented tier semantics and cost boundary.",
        "sources": [SECURITY],
        "attributes": {"origin": "official-public-docs", "concept": "security-scan-effort", "page": "claude-security"},
    },
    {
        "id": "doc_security_threat_model_command",
        "class": "Skill",
        "label": "/claude-security:threat-model drafts .claude-security/threat-model.md; Claude reads code, connectors or pasted text after confirmation; a wrong draft can hide a later vulnerability",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public threat-model drafting boundary: the command drafts a document for later scans; accepting connector or pasted-text reading leaves search terms on the machine boundary noted in the public docs, and the entry does not model those connectors' own data access.",
        "summary": "Official Claude Security reference: /claude-security:threat-model starts Claude Code at the repository root and drafts a threat model that later scans can use. Claude reads code and any scan report, then asks about the system and what else it may read: folders, connectors, or pasted text. Before saving Yes the user checks the draft as .claude-security/threat-model.md, because a wrong statement can hide a vulnerability from a later scan; a scan report can also write CLAUDE-SECURITY-PRECONDITIONS.md recording whether each finding's preconditions are met, not met, or not shown. The entry records the documented command, output file and draft-trust warning.",
        "sources": [SECURITY],
        "attributes": {"origin": "official-public-docs", "concept": "security-threat-model", "page": "claude-security"},
    },
    {
        "id": "doc_security_attack_surface_analysis",
        "class": "Skill",
        "label": "/claude-security:attack-surface-analysis examines reachable default-config, pre-login-sensitive and security-feature-disabling combinations; separate from vulnerability scanning; findings untested until checked",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public attack-surface analysis boundary: the analysis proposes ways to shrink the reachable surface; it does not replace a vulnerability scan, and its findings and patches remain untested until the user checks them.",
        "summary": "Official Claude Security reference: run /claude-security:attack-surface-analysis at the repository root, in auto mode where available. An analysis may take a long time and use significant tokens; until it ends, leave Claude Code open and do not commit, switch branches, or edit files. The analysis does not replace a scan that looks for vulnerabilities; it examines attacker-reachable parts of the project and proposes changes to shrink the surface. Its report and any attack-surface-patches are treated as untested until checked personally. The entry records this documented purpose, non-interruption rule and verification boundary.",
        "sources": [SECURITY],
        "attributes": {"origin": "official-public-docs", "concept": "security-attack-surface", "page": "claude-security"},
    },
    {
        "id": "doc_security_patch_manual_apply_boundary",
        "class": "SecurityBoundary",
        "label": "Security plugin patches are never applied automatically: F<n>.patch in the report patches/ folder; an independent agent reviews; the user asks Claude to apply or applies from the shell",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public patch-apply boundary: applying a patch is the user's decision; the independent reviewer checks resolution, no new vulnerability and unchanged remaining behavior, but this review does not authorize an automatic write to the repository.",
        "summary": "Official Claude Security reference: patches are never applied automatically. Reviewed patches are written to the report's patches/ folder, one F<n>.patch per patched finding with an F<n>.md note explaining the change and the exact command such as git -C top-level apply CLAUDE-SECURITY-<timestamp>/patches/F1.patch. Before delivery, an agent independent of the patch author reviews it: it runs project tests when it can and reads the diff on its own terms for anything new it might introduce. The user asks Claude to apply one and open a pull request, or applies it from the shell at the repository root. The entry records this documented manual-apply and independent-review boundary.",
        "sources": [SECURITY],
        "attributes": {"origin": "official-public-docs", "concept": "security-patch-boundary", "page": "claude-security"},
    },
    {
        "id": "doc_background_bash_memory_pressure_reap",
        "class": "Session",
        "label": "Background Bash memory-pressure reap: critical pressure stops idle sessions at least 30 minutes idle with no running turn or subagent; CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1 disables it",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public background-task lifecycle boundary: memory pressure and idle conditions decide whether a background command is stopped; the stop does not alter the command's own filesystem permissions or sandbox rule.",
        "summary": "Official interactive-mode reference: on macOS and Linux, Claude Code stops running background tasks when the operating system reports critical memory pressure, provided the session has been idle for at least 30 minutes and no turn or subagent is running. Set CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP to 1 to turn off memory-pressure stops. Background tasks are also terminated automatically when output exceeds 5GB, and a background command started by a foreground subagent ends when that subagent's run ends, whether finished, failed, or interrupted. The entry records the documented reap conditions, disable switch, output cap and subagent-owned command boundary.",
        "sources": [INTERACTIVE],
        "attributes": {"origin": "official-public-docs", "concept": "background-bash-reap", "page": "interactive-mode"},
    },
    {
        "id": "doc_shell_mode_exclamation_prefix",
        "class": "Session",
        "label": "Shell mode with ! prefix: command and output enter context, real-time progress, Ctrl+B background, no Claude approval; outside strict sandbox the command runs outside the sandbox",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public shell-mode boundary: a ! command runs directly without Claude interpreting or approving it; outside a strict-sandbox session it runs outside the sandbox, so documented command risk and normal filesystem permissions still apply.",
        "summary": "Official interactive-mode reference: prefixing input with ! runs a shell command directly without going through Claude. Shell mode adds the command and its output to conversation context, shows real-time progress and output, supports the same Ctrl+B backgrounding for long-running commands, requires no Claude interpretation or approval, and supports history and live file-path Tab autocomplete. Exit with Escape, Backspace, or Ctrl+U on an empty prompt; pasting text starting with ! into an empty prompt enters shell mode automatically. Unless the session uses a strict sandbox mode, shell-mode commands run outside the sandbox even when sandboxing is enabled, because the sandbox applies to commands Claude runs. respondToBashCommands=false adds output to context without a response. The entry records these documented shell-mode rules and sandbox distinction.",
        "sources": [INTERACTIVE],
        "attributes": {"origin": "official-public-docs", "concept": "shell-mode-prefix", "page": "interactive-mode"},
    },
    {
        "id": "doc_queue_message_send_now_key_behavior",
        "class": "Session",
        "label": "Queued message send-now: Ctrl+Enter sends queued messages immediately (v2.1.275+); shell mode queues only; Ctrl+X Ctrl+S works in any terminal; Esc interrupts but keeps the queue",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public queued-input keybinding boundary: the keybinding delivers typed queued entries; it does not change approval state, permission mode or the order in which tool calls run.",
        "summary": "Official interactive-mode reference: Ctrl+Enter or Ctrl+X Ctrl+S sends queued messages and the current draft right away. In shell mode the key only queues the command. In terminals that do not report extended keys, Ctrl+Enter arrives as plain Enter; Ctrl+X Ctrl+S works in any terminal. The behavior requires Claude Code v2.1.275 or later. Messages queued while tool calls run pass to Claude as soon as those calls finish within the same turn; commands and shell commands are held until the turn ends, then run one at a time in queue order. Esc interrupts Claude but keeps queued entries. The entry records the documented keybinding variants, version gate, shell-mode restriction and queue ordering.",
        "sources": [INTERACTIVE],
        "attributes": {"origin": "official-public-docs", "concept": "queue-send-now", "page": "interactive-mode"},
    },
    {
        "id": "doc_settings_example_three_files_non_baseline",
        "class": "Plugin",
        "label": "Example settings files: developer ~/.claude/settings.json, team committed .claude/settings.json, organization managed-settings.json; plausible examples, not a recommended baseline; settings files accept no comments",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public documentation-example boundary: sample files illustrate key placement; they are not an approved managed baseline, and applying a sample entry still follows the normal settings precedence and permission rules.",
        "summary": "Official settings-example reference: the page holds three example settings.json files, one per saved-setting location: a developer's personal ~/.claude/settings.json, a team's committed .claude/settings.json, and an organization managed-settings.json. Each example has a copyable file tab and a commented what-each-key-does tab; Claude Code does not accept comments in a settings file, so the copy comes from the first tab. Key types and defaults follow the settings-reference rather than the example. The entry records the documented file roles, non-baseline status and no-comments boundary; it does not treat any sample value as a managed-policy requirement.",
        "sources": [SETTINGS_EXAMPLE],
        "attributes": {"origin": "official-public-docs", "concept": "settings-example-files", "page": "settings-example"},
    },
    {
        "id": "doc_parallel_agent_five_approach_comparison",
        "class": "Capability",
        "label": "Five parallel agent approaches: subagents, agent view, agent teams, Projects, dynamic workflows; compared by coordinator, worker communication and shared-file isolation",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public coordination-model comparison boundary: the entry distinguishes how work is dispatched and communicated; it does not grant cross-session messaging, shared workspace access or team permissions that the underlying surface does not configure.",
        "summary": "Official agents reference: Claude Code has five ways to work on several tasks at once: subagents, agent view, agent teams, dynamic workflows, and Projects. The right approach depends on three documented dimensions: who coordinates the work (Claude delegates inside one conversation; the user hands off independent tasks; Claude plans, assigns and supervises a team; a script holds the plan instead of turn-by-turn judgment), whether workers need to talk to each other (cross-session messaging between user-run sessions; subagents report back to the spawning conversation; agent view sessions report only to the user; teammates in an agent team message each other directly), and whether tasks touch the same files (worktree isolation for separate checkouts; agent teams do not isolate teammates in worktrees, so work must be partitioned). Worktrees, cross-session messaging and the /batch skill are supporting tools rather than separate coordination styles. View commands map to claude agents, /agents, /tasks and /workflows. The entry records this documented comparison boundary only.",
        "sources": [AGENTS],
        "attributes": {"origin": "official-public-docs", "concept": "parallel-agent-comparison", "page": "agents"},
    },
    {
        "id": "doc_marketplace_untrusted_source_archive_digest",
        "class": "SecurityBoundary",
        "label": "Plugin marketplace trust: untrusted source outside github.com/anthropics/ stops loading; archive source sha256 digest mismatch refuses install; digest pin separate from catalog commit SHA",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public marketplace trust boundary: source namespace and archive digest control whether a marketplace entry loads; this entry does not evaluate plugin code safety, license compliance or component correctness.",
        "summary": "Official marketplace reference: reserved official and community marketplace names are restricted unless the marketplace comes from a github or git source under github.com/anthropics/; a name impersonating an official Anthropic/Claude marketplace, or containing a control or bidirectional-formatting character, is refused, and a registered marketplace under such a name stops loading along with its plugins. An archive plugin source carries url and sha256; the digest is 64 hex characters, upper or lower case, and Claude Code refuses a download that does not match. The archive digest pin is independent of a community catalog commit SHA. The entry records the documented source-namespace and digest verification boundary; it does not infer source trust beyond what the public docs state.",
        "sources": [PLUGINS_MARKET],
        "attributes": {"origin": "official-public-docs", "concept": "marketplace-source-digest", "page": "plugins/marketplace-reference"},
    },
    {
        "id": "doc_plugin_bin_directory_path_sandbox_boundary",
        "class": "Plugin",
        "label": "Plugin bin/ directory added to the Bash tool shell PATH; PowerShell tool receives it outside the sandbox only, not inside; plugin hooks, monitors, MCP/LSP servers and mod processes run outside the sandbox",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public plugin-process boundary: listed plugin components run outside the sandbox with the user's full permissions; calls to a plugin MCP tool and to a bin/ executable are tool calls covered by permission rules.",
        "summary": "Official plugin security reference: Claude Code adds each enabled plugin's bin/ directory to the PATH of the Bash tool's shell, so Claude's Bash commands can run any executable there. A command run with the PowerShell tool gets those directories on PATH when it runs outside the sandbox, and not when it runs inside it. Permission rules and the sandbox cover the tool calls Claude makes, not the code a plugin runs by itself: hooks, monitors, MCP servers, LSP servers and mod processes run outside the sandbox with full user permissions; a call to one of the plugin's MCP tools and a Bash command running a bin/ executable are themselves tool calls, so permission rules apply. The entry records this documented PATH visibility and sandbox division.",
        "sources": [PLUGINS_SECURITY],
        "attributes": {"origin": "official-public-docs", "concept": "plugin-bin-path-sandbox", "page": "plugins/security"},
    },
    {
        "id": "doc_plugin_monitor_background_shell_lifecycle",
        "class": "Plugin",
        "label": "Plugin monitors: background shell commands Claude Code starts at session start, on plugin reload, or the first named-skill run; lifecycle distinct from hooks and MCP servers",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public plugin component lifecycle boundary: monitors run as background shell commands outside the sandbox; their start trigger is documented here, while any monitor-specific approval or output handling follows the plugin's own declared configuration.",
        "summary": "Official plugin security reference: a plugin's monitors run as background shell commands that Claude Code starts on its own when the session starts, when plugins are reloaded, or the first time a named skill runs. Monitors are distinct from command hooks, MCP servers, LSP servers and mod processes listed in the same component inventory. The entry records the documented monitor start triggers and component distinction; it does not model monitor process supervision, restart policy or output channels beyond the public description.",
        "sources": [PLUGINS_SECURITY],
        "attributes": {"origin": "official-public-docs", "concept": "plugin-monitor-lifecycle", "page": "plugins/security"},
    },
    {
        "id": "doc_agent_hook_timeout_turns_no_continue_on_block",
        "class": "HookEvent",
        "label": "Agent-based hook: 60-second default timeout, up to 50 tool-use turns; ok/reason format; no impossible field and no continueOnBlock; on ok:false PreToolUse/PostToolUse continue like continueOnBlock",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public agent-hook execution boundary: the spawned subagent verifies conditions with tool access; its decision returns through ok/reason, and the entry does not model subagent tool grants, model selection or sandbox policy beyond the hook's own approval context.",
        "summary": "Official hooks guide: type: agent hooks spawn a subagent that can read files, search code and use other tools to verify conditions before returning a decision; unlike prompt hooks, which make a single LLM call. Agent hooks use the ok/reason response format with a longer default timeout of 60 seconds and up to 50 tool-use turns. They do not support the prompt-hook impossible field. On ok:false, Claude Code handles an agent hook like a prompt hook with continueOnBlock: true on the same event, so on PreToolUse and PostToolUse the turn continues; agent hooks have no continueOnBlock field. The $ARGUMENTS placeholder is replaced with the hook's JSON input. The entry records this documented timeout, turn cap, missing-field and continuation boundary against the existing prompt/agent handler anchor.",
        "sources": [HOOKS_GUIDE],
        "attributes": {"origin": "official-public-docs", "concept": "agent-hook-boundary", "page": "hooks-guide"},
    },
    {
        "id": "entry_2_1_330_managed_marketplace_auto_update_optout",
        "class": "Plugin",
        "label": "2.1.330 managed extraKnownMarketplaces auto-update by default on or after November 30, 2026; opt out with autoUpdate: false on the entry",
        "license_status": "official-public-changelog-entry",
        "permissions": "Public changelog configuration boundary: the opt-out flag disables automatic update for that marketplace entry; it does not disable the marketplace, revoke trust or remove already-installed plugins.",
        "summary": "Official changelog 2.1.330 (November 20, 2026): on or after November 30, 2026, plugin marketplaces listed in managed extraKnownMarketplaces will auto-update by default. To opt one out, set \"autoUpdate\": false on its entry. The entry records the documented managed-source transition, date threshold and per-entry opt-out; marketplace installation trust and update verification are otherwise covered by the existing marketplace anchors.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-changelog", "version": "2.1.330", "concept": "managed-marketplace-auto-update-optout"},
    },
    {
        "id": "entry_2_1_330_simple_system_prompt_unknown_model",
        "class": "Capability",
        "label": "2.1.330 unrecognized sonnet/haiku names use the shorter system prompt; CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT=0 gives every model the full prompt",
        "license_status": "official-public-changelog-entry",
        "permissions": "Public system-prompt selection boundary: the setting and name rule choose which prompt body the session loads; it does not change model access, context window, tool list or permission mode.",
        "summary": "Official changelog 2.1.330: unrecognized model names containing sonnet or haiku use the shorter system prompt, like other unrecognized names; CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT=0 gives every model the full one. The entry records the documented unknown-name rule and environment override; model identifiers, custom deployment names and inference-profile ARNs themselves remain outside this entry.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-changelog", "version": "2.1.330", "concept": "simple-system-prompt-unknown-model"},
    },
    {
        "id": "entry_2_1_330_subagent_model_fallback_carryover",
        "class": "Capability",
        "label": "2.1.330 subagent model fallback carries over: no-model agents and their forks run on the fallback; nested agents use its Bedrock region",
        "license_status": "official-public-changelog-entry",
        "permissions": "Public model-fallback propagation boundary: fallback carries the model choice to spawned agents and forks; it does not override an agent's explicit model setting or expand the available-model allowlist.",
        "summary": "Official changelog 2.1.330: a subagent's model fallback carries over: agents with no model and forks it then starts run on the fallback, and the agents they start use its Bedrock region. Separately, skills that Claude runs with a model setting, other than context: fork skills, leave subagents, forks, compaction and /recap on the session's model. The entry records the documented fallback propagation and skill-model retention boundary; explicit per-agent model selection is covered by existing model anchors.",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-changelog", "version": "2.1.330", "concept": "subagent-model-fallback-carryover"},
    },
]

relations = [
    ("doc_auth_api_key_helper_timing_boundary", "integrates_with", "doc_auth_credential_resolution_order", "Helper timing and failure boundary sits inside the documented credential resolution order anchor."),
    ("doc_foundry_bearer_token_third_auth_mode", "integrates_with", "doc_deployment_microsoft_foundry_azure", "Foundry Bearer-token mode and /logout boundary are mounted on the existing Microsoft Foundry deployment anchor."),
    ("doc_vertex_aiplatform_user_iam_role", "integrates_with", "doc_deployment_gcp_agent_platform", "Agent Platform IAM role and prediction permission are mounted on the existing GCP deployment anchor."),
    ("doc_bedrock_invoke_model_iam_policy", "constrained_by", "doc_deployment_aws_bedrock_platform", "Bedrock invoke and inference-profile permissions are the documented AWS-side boundary on the existing Bedrock deployment anchor."),
    ("doc_approvals_check_title_status_classes", "integrates_with", "doc_claude_approvals_check", "Approvals title status classes extend the existing Claude Approvals check anchor."),
    ("doc_admin_github_account_owner_member_connection", "integrates_with", "claude_code_action", "Owner/Member GitHub account connection records the App installation relation beside the existing CI action anchor."),
    ("doc_ghes_feature_support_matrix", "integrates_with", "claude_code_action", "GHES supported and unsupported feature rows mount on the existing CI integration anchor."),
    ("doc_ghes_github_app_permissions_events", "integrates_with", "doc_ghes_feature_support_matrix", "App permissions and webhook events are the permission detail behind the existing GHES support matrix entry."),
    ("doc_action_cloud_provider_oidc_inputs", "integrates_with", "ci_action_params", "Provider OIDC inputs and short-lived credential boundary mount on the existing Action parameter anchor."),
    ("doc_plugin_install_scope_user_project_local", "integrates_with", "doc_setting_enabled_plugins", "User/project/local install scopes extend the existing enabledPlugins settings anchor."),
    ("doc_plugin_dependency_install_disable_uninstall", "integrates_with", "plugin_dependency_semver_range", "Dependency enable/disable/uninstall lifecycle mounts on the existing semver-range dependency anchor."),
    ("doc_plugin_dependency_install_disable_uninstall", "depends_on", "feat_plugin_optional_dependencies", "Declared dependency lifecycle sits alongside the documented optionalDependencies declaration."),
    ("doc_steward_repository_start_option_modes", "integrates_with", "doc_pr_steward_agent", "Steward start modes mount on the existing PR Steward agent anchor."),
    ("doc_steward_excluded_users_author_filter", "integrates_with", "doc_steward_repository_start_option_modes", "Excluded-users filter sits under the existing Steward start-option entry."),
    ("doc_steward_spend_cap_and_monthly_limit_pause", "integrates_with", "doc_steward_repository_start_option_modes", "Monthly limit pause and repository spend-cap restart boundary mount on the existing Steward start-option entry."),
    ("doc_security_scan_effort_low_medium_high", "integrates_with", "doc_security_review_end_turn_background_diff_review", "Scan effort tiers extend the existing security review boundary anchor."),
    ("doc_security_threat_model_command", "integrates_with", "doc_security_review_end_turn_background_diff_review", "Threat-model command and draft warning mount on the existing security review anchor."),
    ("doc_security_attack_surface_analysis", "integrates_with", "doc_security_review_end_turn_background_diff_review", "Attack-surface analysis mounts on the existing security review anchor."),
    ("doc_security_patch_manual_apply_boundary", "constrained_by", "doc_security_review_end_turn_background_diff_review", "Manual patch apply and independent review are the patch boundary on the existing security review anchor."),
    ("doc_background_bash_memory_pressure_reap", "integrates_with", "session_resume", "Background Bash reap conditions and subagent-owned command boundary mount on the existing session lifecycle anchor."),
    ("doc_shell_mode_exclamation_prefix", "integrates_with", "doc_background_bash_memory_pressure_reap", "Shell-mode ! rules and sandbox distinction sit alongside the existing background-task lifecycle entry."),
    ("doc_queue_message_send_now_key_behavior", "integrates_with", "doc_background_bash_memory_pressure_reap", "Queued-message send-now keybinding and ordering sit under the existing interactive session lifecycle entry."),
    ("doc_settings_example_three_files_non_baseline", "integrates_with", "doc_setting_enabled_plugins", "Example settings files and non-baseline status mount on the existing settings anchor."),
    ("doc_parallel_agent_five_approach_comparison", "integrates_with", "doc_workflow_large_run_advisory_warning", "Five-approach coordination comparison mounts on the existing workflow advisory capability anchor."),
    ("doc_marketplace_untrusted_source_archive_digest", "constrained_by", "plugin_tier", "Reserved-name source namespace and archive digest verification mount on the existing marketplace tier boundary."),
    ("doc_plugin_bin_directory_path_sandbox_boundary", "integrates_with", "plugin_bundle", "bin/ PATH visibility and sandbox division mount on the existing plugin bundle anchor."),
    ("doc_plugin_monitor_background_shell_lifecycle", "integrates_with", "plugin_bundle", "Monitor start-trigger lifecycle mounts on the existing plugin bundle anchor."),
    ("doc_agent_hook_timeout_turns_no_continue_on_block", "integrates_with", "doc_hook_prompt_agent_handler_fields", "Agent hook timeout, turn cap and missing-field boundary extend the existing prompt/agent handler fields anchor."),
    ("entry_2_1_330_managed_marketplace_auto_update_optout", "integrates_with", "entry_2_1_329_marketplace_auto_update_status_row", "Managed marketplace auto-update opt-out mounts on the existing auto-update changelog row anchor."),
    ("entry_2_1_330_simple_system_prompt_unknown_model", "integrates_with", "doc_model_automatic_content_based_fallback", "Unknown-model system-prompt selection sits on the existing model fallback capability anchor."),
    ("entry_2_1_330_subagent_model_fallback_carryover", "depends_on", "doc_model_automatic_content_based_fallback", "Subagent fallback carryover propagates from the existing model fallback capability anchor."),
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
