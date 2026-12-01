# Gemini round269 candidate decision log

## Formal ABox additions

- `repo_agents_cli_github`: `google/agents-cli` source repository; Apache-2.0 recorded in `LICENSE` and Python package metadata.
- `repo_adk_web_github`: `google/adk-web` source repository; Apache-2.0 recorded in `LICENSE`.
- `skill_gemini_api_skills` / `repo_gemini_skills_github`: official `google-gemini/gemini-skills` skill pack collection and source repository; Apache-2.0 recorded in `LICENSE`.
- `repo_adk_docs_github`: `google/adk-docs` ADK documentation source repository; Apache-2.0 recorded in `LICENSE`.

## Kept outside the formal ABox

- `google-antigravity/antigravity-cli`: README fetched, but no root `LICENSE` or package license metadata was available on `main` or `master` during this audit. License closure is unresolved, so the CLI source repository remains a candidate rather than a formal repository artifact.
- `google-gemini/cookbook`, `google-gemini/api-examples`, `google-gemini/gemini-live-api-examples`, `google-gemini/gemini-managed-agents-templates`, and `google/adk-recipes`: sample, template, quickstart or recipe repositories. They were not promoted unless a formal product, SDK, tool or protocol instance already required the repository as a closed business dependency.
- Model variants not anchored by a closed official documentation and license/source record in this audit were left untouched; existing TBox classes, relation signatures and boundaries were not modified.

## Source-scope note

This audit used official repository READMEs/LICENSEs and the public Antigravity, ADK and Gemini CLI documentation captured under this directory. Community reverse-engineering material, unpublished model codenames and secret/key constants were not recorded.
