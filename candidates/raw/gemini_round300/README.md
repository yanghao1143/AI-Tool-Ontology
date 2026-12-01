# Gemini round300 candidate note (not promoted to ABox)

Reachable official sources fetched this round:

- `gemini-cli-README.md` — https://raw.githubusercontent.com/google-gemini/gemini-cli/main/README.md
- `adk-index.html` — https://google.github.io/adk-docs/
- `antigravity-docs.html` — https://antigravity.google/docs/
- `antigravity-cli.html` — https://antigravity.google/docs/cli/

## Not promoted (evidence not closed)

- **Imagen** / **Veo**: README references media generation via an MCP experiment link
  (GoogleCloudPlatform/vertex-ai-creative-studio). No closed official model-card / license
  anchor was reachable this round, so the model services are not entered as ABox instances.
  Lyria music generation is already modeled (`model_gemini_lyria`).
- **antigravity-cli** (`google-antigravity/antigravity-cli`): docs shell exposes no root
  LICENSE or package manifest metadata; license status remains unverified. Kept as candidate.
- ADK evaluation subpages (`evaluate/environment_simulation`, `evaluate/user-sim`,
  `evaluate/custom_metrics`) are refinements of the existing ADK evaluation capability; no
  standalone class or closed product anchor was added. They remain review candidates for a
  future TBox/ABox cleanup pass.
- ai.google.dev model list and changelog were unreachable from this environment; unreachable
  model variants were not added on the basis of inference.

## Already covered in formal ABox

Gemini App, NotebookLM, Google AI Studio, Vertex AI / Agent Platform, Cloud Shell;
Gemini CLI, Code Assist agent mode, Antigravity App/CLI/IDE/SDK; ADK Python/TS/Go/Java/Kotlin;
GenAI SDK Python/TS/Go/Java/C#; MCP/ACP, built-in tools, GEMINI.md, checkpoint sessions,
headless, Trusted Folders, Telemetry; 2.5/3.x/4 model tiers, Nano Banana, Embedding,
Robotics ER, Live, TTS, Transcribe, Live Translate, Omni Flash, Deep Research, Lyria.
