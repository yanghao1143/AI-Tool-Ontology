# OpenAI round 281 retained candidates

## Formal ABox result

No new closed ABox instance, business relation, boundary, or TBox definition was added this round. Existing OpenAI/ChatGPT nodes were re-checked by instance ID, label, summary, source URL, source/target ID, relation, and triple against the controlled TBox whitelist.

## Baseline measured on disk

- Instances: 5388; relations: 11041; boundaries: 9; derived relations: 571.
- Validator: errors 0, duplicates 0, warnings 698.
- Reasoner: errors 0, duplicates 0, derived 571, warnings 10455 (historical non-blocking domain/range and source-annotation warnings).
- TBox unchanged: 32 classes, 14 relation signatures, 14 standard terms, 6 alignment dimensions, 11 validation rules.
- OpenAI-prefix formal nodes: 92 instances; 266 OpenAI-linked relations.

## Existing formal OpenAI coverage reviewed

- Model services: GPT-5 series, o1, o3, o4-mini, gpt-oss, Realtime voice models, Embedding service, DALL·E image generation, speech-to-text, text-to-speech, Sora 2 discontinued video generation.
- API surfaces: Chat Completions, Responses, Assistants v2, Realtime, Files, Fine-tuning, Images, Audio, Moderations, Batch, Models, Vector Stores, Embeddings, Billing/Usage, ChatKit Sessions, discontinued Videos API.
- Product and surface: ChatGPT consumer Web/desktop/mobile, Business/Team, Enterprise, Pro, Custom GPTs, Codex surfaces, Codex Cloud, OpenAI CLI, Agent Builder, Codex Security, ChatKit surface.
- SDK and agent framework: Agents SDK Python/TypeScript, Python, TypeScript/JavaScript, Go, Java, .NET, Ruby, Guardrails Python/TypeScript, ChatKit Python/TypeScript, Auth JavaScript, Codex Security TypeScript SDK.
- Tools, sessions, boundaries: Web Search, File Search, Code Interpreter, Computer Use, Image Generation, Function Calling, Structured Outputs, Vector Stores, Responses conversation state, Assistants Thread/Run, API training-data boundary, Codex local execution boundary, Fence runner egress boundary.
- Repository artifacts: codex, agents-python, agents-js, openai-python, openai-node, cookbook, Go/Java/.NET/Ruby SDK repositories, OpenAPI specification, CLI, tiktoken, codex-action, codex-security, tunnel-client, whisper, Guardrails repositories, Terraform provider, ChatKit repositories, auth-javascript, fence, three official developer/Codex plugin repositories.

## Retained outside the formal ABox

- `openai/evals`: evaluation framework; TBox still has no dedicated Benchmark/Dataset/Eval class; no LICENSE file at main root; retained in candidate layer.
- `openai/openai-codemod`: skills-only Codex plugin workflow (Apache-2.0); retained until plugin packaging, marketplace, and documentation anchors map cleanly to an existing TBox subclass.
- `openai/openai-live-esp32`: experimental, unsupported Live API ESP32 proof of concept (Apache-2.0); retained because OpenAI does not commit to stability or support.
- `openai/plugins`: plugin examples; no LICENSE at main root; retained until plugin manifest, skill, and MCP packaging boundaries map to existing classes.
- `openai/community-plugins`: public marketplace collection (Apache-2.0); same mapping boundary as above.
- `openai/openai-realtime-console`: MIT Realtime API + WebRTC example application; retained as reference example without a standalone SDK, API surface, or closed product anchor.
- `openai/openai-realtime-agents`: MIT Next.js voice-agent demo built on Realtime API and Agents SDK; retained as demonstration without a standalone SDK or product anchor.
- Homebrew tap, Orchard, Softnet, Snap-O, math, git and similar helper/infrastructure artifacts do not form a closed coding-tool, agent-runtime, SDK, protocol, or permission-boundary relation under the existing TBox.

## Evidence boundary

Only openai.com, platform/developers OpenAI documentation, official OpenAI GitHub repositories, and official README/LICENSE/manifest evidence are eligible. Community reverse engineering, unpublished algorithms, secret constants, and unreleased model codenames were not collected. Platform model documentation returned 403 (Cloudflare) and the anonymous GitHub REST org listing was rate-limited this round; no unreviewed or unsupported item was promoted into the formal ABox.
