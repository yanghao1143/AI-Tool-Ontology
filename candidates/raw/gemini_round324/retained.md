# Gemini round324 retained candidates (not admitted to ABox)

Official-source evidence inspected this round; concepts below remain in candidates/ because the public reference page does not close an independent leaf, the model card/license anchor is missing, or the fact refines an existing parent node.

## Held back
- Gemini 3.7 Flash: Antigravity models page lists it as leaving soon; ai.google.dev model card unreachable this round; carried by the Gemini Flash family node, no standalone instance.
- Antigravity Orchestrator planner + executor pairing: already reflected in model_gemini_4_neon and agent_antigravity_managed; no independent ModelService leaf.
- Antigravity per-editor IDE extensions (VS Code, Visual Studio, Eclipse, JetBrains, Android Studio, Zed, Xcode, other editors via ACP): editor list already summarized under surface_antigravity_ide; per-editor leaves lack a closed independent official anchor; ACP transport already modeled on protocol_acp.
- Antigravity SDK programmatic methods (run/chat/session/stream/tool/connect/initialize): refinements of sdk_impl_antigravity; public overview page does not close a standalone method leaf.
- CLI configuration layers / settings.json four-file merge, enterprise coreTools/excludeTools allowlist-denylist, MCP server merge: refinements of existing tool/MCP integration nodes.
- Theme list, custom themes, tutorials, FAQ, troubleshooting entries: documentation refinements under existing product nodes.
- MCP OAuth / service-account impersonation, Docker/Podman sandbox image deployment: deployment and transport refinements; evidence anchor not closed as independent artifact.
- Imagen, Veo: missing public model card and license anchor; retained from prior rounds.
- antigravity-cli root license not closed; cookbook/examples/templates/recipes/demo/workshop sample artifacts excluded; unreleased codenames, community reverse engineering, key constants excluded.

## Source enrichment applied (ABox only, no TBox change)
- repo_adk_js, repo_adk_go, repo_adk_java: appended official GitHub repository anchors (https://github.com/google/adk-js, /adk-go, /adk-java) to existing sources; existing summaries and license status unchanged.

## Admitted this round
- cap_gemini_cli_release_channels: Capability; Gemini CLI nightly/preview/stable release tags and weekly Promote Release pipeline; integrates_with product_gemini_cli; source https://google-gemini.github.io/gemini-cli/docs/releases.html.
