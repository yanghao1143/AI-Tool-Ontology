# Gemini round320 retained candidates (not admitted to ABox)

Official-source evidence inspected; concepts below remain in candidates/ because the public reference page does not close an independent leaf, the model card/license anchor is missing, or the fact refines an existing parent node.

## Held back
- Gemini 3.7 Flash: listed on Antigravity models page as leaving soon; ai.google.dev model card unreachable this round; carried by the Gemini Flash family node, no standalone instance.
- Antigravity Orchestrator: planner + executor pairing mode; already reflected in model_gemini_4_neon summary and agent_antigravity_managed; no independent ModelService leaf admitted.
- CLI configuration layers and settings.json four-file merge, GEMINI_CLI_SYSTEM_DEFAULTS_PATH / GEMINI_CLI_SYSTEM_SETTINGS_PATH: covered by glossary_settings_layers Capability; no parallel settings-file leaf.
- Enterprise coreTools / excludeTools tool allowlist-denylist, MCP server merge: refinement of existing tool/MCP integration nodes; no standalone leaf.
- Theme list and custom themes, tutorials, FAQ, troubleshooting entries: documentation refinements under existing product nodes.
- MCP OAuth / service-account impersonation details, Docker/Podman sandbox image deployment, nightly/preview/stable release channels: deployment and transport refinements; evidence anchor not closed as independent artifact.
- Imagen, Veo: missing public model card and license anchor; retained from prior rounds.
- antigravity-cli root license not closed; cookbook/examples/templates/recipes/demo/workshop sample artifacts excluded; unreleased codenames, community reverse engineering, key constants excluded.

## Admitted this round
- npm_gemini_cli: @google/gemini-cli npm distribution package (Apache-2.0 per registry metadata; monorepo packages/cli).
- npm_gemini_cli_core: @google/gemini-cli-core npm distribution package (Apache-2.0 per registry metadata; monorepo packages/core).
