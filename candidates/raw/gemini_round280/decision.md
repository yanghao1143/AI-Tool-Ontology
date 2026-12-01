# Gemini round280 candidate decision log

## Formal ABox addition

- `model_gemini_31_flash_lite`: Gemini 3.1 Flash-Lite stable Flash-Lite tier, documented on the official Gemini API Models page and Interactions API supported-models table. Model weights/availability are not public open weights; the instance is recorded as a proprietary cloud model service.

## Dedup and TBox check

- Existing instance IDs, labels, source URLs and `(source, relation, target)` triples were checked before writing.
- No TBox class, relation signature, standard term, alignment dimension, validation rule or security boundary was added or modified.
- The existing Gemini model family, Live/TTS, embedding, robotics, Computer Use, Deep Research, Antigravity Agent, ADK, GenAI SDK, CLI, Code Assist, ACP/MCP, GEMINI.md, checkpoint, headless, Trusted Folders and telemetry entries already cover the requested Google/Gemini scope.

## Kept outside the formal ABox

- Cookbook, API examples, Live API examples, quickstart, workshop, template, demo and recipe repositories remain sample/template/demo artifacts; they were not promoted unless an existing formal product, SDK, tool or protocol instance already required the repository as a closed business dependency.
- `google-antigravity/antigravity-cli` remains a candidate because its license closure was unresolved in the prior audit.
- Other standalone Google tooling, evaluation, template and community repositories were not mapped as AI-tool ecosystem instances without a closed official product/SDK/tool/protocol anchor.
- Community reverse-engineering material, unpublished model codenames and secret/key constants were not recorded.
