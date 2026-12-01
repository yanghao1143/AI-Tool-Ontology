# OpenAI round 279 retained candidates

## Formal ABox result

No new closed ABox instance, business relation, boundary, or TBox definition was added in this round. Existing OpenAI/ChatGPT nodes were re-checked by instance ID, label, summary, source URL, source/target ID, relation, and triple against the controlled TBox whitelist.

## Existing formal OpenAI coverage reviewed

- Model services: GPT-5 series, o1 series, o3 series, o4-mini, gpt-oss, Realtime voice models, Embedding service, DALL·E image generation, speech-to-text, text-to-speech, and Sora 2 discontinued video generation.
- API surfaces: Chat Completions, Responses, Assistants v2, Realtime, Files, Fine-tuning, Images, Audio, Moderations, Batch, Models, Vector Stores, Embeddings, Billing/Usage, ChatKit Sessions, and discontinued Videos API.
- Product and surface: ChatGPT consumer Web/desktop/mobile, Business/Team, Enterprise, Pro, Custom GPTs, Codex surfaces, Codex Cloud, OpenAI CLI, Agent Builder, Codex Security, and ChatKit surface.
- SDK and agent framework: Agents SDK Python/TypeScript, Python, TypeScript/JavaScript, Go, Java, .NET, Ruby, Guardrails Python/TypeScript, ChatKit Python/TypeScript, Auth JavaScript, and Codex Security TypeScript SDK.
- Tools, sessions, and boundaries: Web Search, File Search, Code Interpreter, Computer Use, Image Generation, Function Calling, Structured Outputs, Vector Stores, Responses conversation state, Assistants Thread/Run, API training-data boundary, Codex local execution boundary, and Fence runner egress boundary.
- Repository artifacts: codex, agents-python, agents-js, openai-python, openai-node, cookbook, Go/Java/.NET/Ruby SDK repositories, OpenAPI specification, CLI, tiktoken, codex-action, codex-security, tunnel-client, whisper, Guardrails repositories, Terraform provider, ChatKit repositories, auth-javascript, fence, and the three official developer/Codex plugin repositories.

## Retained outside the formal ABox

- `openai/evals`: evaluation framework; the controlled TBox still has no dedicated Benchmark/Dataset/Eval class, so it remains in the candidate layer.
- `openai/openai-codemod`: skills-only Codex plugin workflow; retained until plugin packaging, marketplace, and official documentation anchors map cleanly to an existing TBox subclass.
- `openai/openai-live-esp32`: experimental and unsupported Live API ESP32 proof of concept; retained because OpenAI does not commit to stability or support.
- `openai/plugins` and `openai/community-plugins`: plugin examples and public marketplace collection; retained until plugin manifest, skill, and MCP packaging boundaries map to existing ontology classes.
- `openai/openai-realtime-console` and `openai/openai-realtime-agents`: official MIT Realtime API example/demonstration repositories; retained as reference examples without a standalone SDK, API surface, or closed product anchor.
- `openai/homebrew-tools`, `openai/orchard`, `openai/softnet`, `openai/snap-o`, `openai/math`, and `openai/git`: distribution tap, infrastructure/networking, inspection, research-manuscript, or helper artifacts; they do not form a closed AI coding-tool, agent-runtime, SDK, protocol, or permission-boundary relation under the existing TBox.

## Evidence boundary

Only openai.com, platform/developers OpenAI documentation, official OpenAI GitHub repositories, and official repository README/LICENSE/manifest evidence are eligible. Community reverse engineering, unpublished algorithms, secret constants, and unreleased model codenames were not collected. During this round the Platform documentation index was Cloudflare-blocked and the GitHub REST org listing was anonymous rate-limited; no unreviewed or unsupported item was promoted into the formal ABox.
