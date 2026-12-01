# Phase 05 round331 retained candidates (not entered ABox)

Changelog latest: 2.1.333 (2026-11-30); no 2.1.334. llms.txt returned 0 bytes this round, not used for slug matching.

## Already covered (dedupe hit)
- spend_limit_reached 429 code, PowerShell overlap env, plugin validate Runs list / --json names, prompt.submit consent and wait:false, state.set lasts:"transcript", session.append name/data rows read back via messages({name}), http.stream, http.fetch base64/timeoutMs/redirect:manual, register dispose(), messages({id}), Ask render site, session.load veto event, session.state event + $.session.info(), store CAS, session.usage() promptCache, waitUntil 30s, next.origin pluginId/isOfficial, toast place/key/priority, noun streaming generator async function* / {signal}, Used by row, PRINT_BG_WAIT ceiling env, mcp add-from-claude-desktop WSL skip, session.authorize() refresh, session.redact, ui.place, clock.sleep, fs.read, prompt.autocomplete matcher filter.

## Not entered: fix prose / sub-option refinement (no standalone public concept closed)
- --allowedTools / --tools multi-value launch parsing (existing cli_flag_allowed_tools / cli_flag_disallowed_tools cover the flags; parsing fix is implementation behavior).
- macOS find/grep/Glob skip ~/Library/Containers and ~/Library/Group Containers: search-scope path exclusion refinement; no separate TBox class.
- /radio, /stickers built-in plugin gating; spinner tips/verbs and example prompts: existing spinnerTip/verb settings nodes cover; UI gating prose not a standalone concept.
- vscode://anthropic.claude-code/open prompt >5000 char refusal: covered by existing VSCode deep-link surface entry.
- sandbox_apply Operation not permitted macOS error improvement: diagnostic wording refinement, existing sandbox boundary anchors cover.
- Bedrock invalid model identifier region prefix (eu.) error improvement: existing Bedrock error anchor; wording-only fix.
- remote-control background crash / status-online leak, terminal empty status, per-second status block logging: existing remote-control fix series; this round's three bullets are crash/telemetry refinements without a new public capability.
- GCE_METADATA_HOST server name on Google Cloud Agent Platform Desktop session: single changelog bullet, no env-vars reference section; left candidate pending family-level review.
- aws login awsAuthRefresh re-run after token refresh: Bedrock session refresh fix prose; existing credential renewal anchor covers.
- Self-hosted runner git fetch/push after session token refresh; wrapper must expose token file folder (not copy/single-file mount): existing runner token-file folder boundary nodes cover; fix prose not split.
- /nix/store large busy folder idle CPU fix: settings-link performance refinement.
- $BROWSER foreground close after 10 minutes / exit: browser lifecycle fix prose.
- Mod CodeBlock drawing lost to scrollback when reply has blocks after code fence: Mod render fix prose; no closed public API leaf.
- $.agent.spawn cwd ignored: subagent now runs in that folder or spawn refused with reason; spawn cwd option refinement under feat_agent_spawn; not split as parallel leaf.
- VSCode Bash(*) hand-written permission rule removal "rule not found" fix; @terminal background terminal mention no output in remote windows; @browser message lost when Chrome could not connect: VSCode editor fix prose, existing mention/permission anchors cover.

## Red-line exclusions
- No token/secret values, internal source structure, unreleased codenames, community reverse-engineering material recorded.
