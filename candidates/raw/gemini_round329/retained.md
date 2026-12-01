# Gemini round329 retained candidates (not admitted to ABox)

Official-source evidence inspected this round; concepts below remain in candidates/ because the public reference page does not close an independent leaf, the license anchor is missing, or the fact refines an existing parent node.

## Held back
- antigravity-cli repository (https://github.com/google-antigravity/antigravity-cli): README closes the CLI surface (agy, shared agent engine, SSH/remote sessions, keyring/Google Sign-In auth), but root LICENSE / LICENSE.md / LICENSE.txt / COPYING all return 404 and the GitHub license API is rate-limited, so the open-source license status is not closed. No RepositoryArtifact instance this round; CLI surface remains represented by existing surface_antigravity_cli.
- Gemini 3.7 Flash: model card on ai.google.dev unreachable this round; carried by the Gemini Flash family node, no standalone instance.
- Imagen, Veo: missing public model card and license anchor; retained from prior rounds.
- Antigravity Orchestrator planner + executor pairing: already reflected in model_gemini_4_neon and agent_antigravity_managed; no independent ModelService leaf.
- Per-editor Antigravity IDE extensions (VS Code, Visual Studio, Eclipse, JetBrains, Android Studio, Zed, Xcode, other editors via ACP): summarized under surface_antigravity_ide; per-editor leaves lack a closed independent official anchor; ACP transport already modeled on protocol_acp.
- Antigravity SDK programmatic methods (run/chat/session/stream/tool/connect/initialize): refinements of sdk_impl_antigravity; public overview page does not close a standalone method leaf.
- CLI configuration layers / settings.json four-file merge, enterprise coreTools/excludeTools allowlist-denylist, MCP server merge: refinements of existing tool/MCP integration nodes.
- Remote Control over SSH, Remote Agents, Custom subagents, Sidecars, Marketplace, MCP Apps, Plugins, Rules, Skills, lifecycle hooks, Browser recordings, Chrome profile, artifact review, implementation plan walkthrough, visual screenshots, Jupyter notebooks, voice mode, plans/billing, Firebase Studio migration: navigation/overview concepts already covered by existing Antigravity/Claude Code nodes; no closed independent official anchor for a standalone leaf.
- Theme list, custom themes, tutorials, FAQ, troubleshooting entries: documentation refinements under existing product nodes.
- MCP OAuth / service-account impersonation, Docker/Podman sandbox image deployment: deployment and transport refinements; evidence anchor not closed as independent artifact.
- Cookbook/examples/templates/recipes/demo/workshop sample artifacts excluded; unreleased codenames, community reverse engineering, key constants excluded by governance red lines.

## Source enrichment applied (ABox only, no TBox change, no new instance or relation)
- repo_adk_python, repo_adk_js, repo_adk_go, repo_adk_java: appended raw README and LICENSE anchors (Apache-2.0 verified on the official google/adk-* repositories) to existing sources; license_status, summary and summaries unchanged.

## Admitted this round
- None: new instance 0, new business relation 0.
