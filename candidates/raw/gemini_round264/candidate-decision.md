# Gemini round264 candidate decision

## Included in ABox

- `product_gemini_api_cli`: official `gemini-api` CLI from `google-gemini/gemini-api-cli`.
- `repo_gemini_api_cli_github`: matching official source repository artifact.

Evidence: public README and root Apache-2.0 LICENSE fetched from the official `google-gemini` GitHub repository. The README documents a stateless per-invocation CLI for shell-access coding agents, scripts and CI jobs; it exposes Gemini models, media generation/analysis and managed-agent runs.

## Deferred to candidates only

The ADK sitemap contains many third-party service integrations (databases, observability, messaging, search, workflow and vendor-specific connectors). These were not entered as ABox instances because this round's controlled TBox focus remains Google-native models, products, agent runtimes, SDKs, protocols, core tools and boundaries; a third-party connector requires a separate verified integration record before it can receive a closed relation edge.

No unreleased model codenames, reverse-engineered behavior, secret constants or non-public algorithm detail were recorded.
