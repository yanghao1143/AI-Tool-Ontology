# OpenAI / ChatGPT round 307 retained candidates

## Formal ABox result

No new closed ABox instance, business relation, boundary, TBox class, relation
signature, or standard term was added this round. Existing OpenAI/ChatGPT nodes
were re-checked by instance ID, label, summary, source URL, source/target ID,
relation, and triple against the controlled TBox whitelist.

## Baseline measured on disk (final state this round)

- Instances: 5455; relations: 11153; boundaries: 9; derived relations: 583.
- Validator: errors 0, duplicates 0, warnings 698.
- Reasoner: errors 0, duplicates 0, derived 583, warnings 10608 (historical
  non-blocking domain/range and source-annotation warnings).
- TBox unchanged: 32 classes, 14 relation signatures, 14 standard terms,
  6 alignment dimensions, 11 validation rules.
- OpenAI-prefix formal nodes reviewed: 147 instances; 352 OpenAI-linked
  relations.

## Evidence reached this round

- Raw official README/license/package metadata on openai GitHub repositories
  reachable anonymously (openai-python, openai-node, openai-java, openai-dotnet,
  openai-ruby, tiktoken, codex, whisper, openai-cli, chatkit-python, chatkit-js,
  auth-javascript, agents-python, agents-js, cookbook, openai-go,
  guardrails-python, guardrails-js).
- openai.com developer announcement page reachable; platform/developer
  documentation returned 403 (Cloudflare) anonymously and the GitHub REST org
  listing was rate-limited, so no unreviewed repository or documentation item
  was promoted into the formal ABox.

## Existing formal OpenAI coverage reviewed

- Model services: GPT-5 family (gpt-5 / gpt-5-mini / gpt-5-nano), o1, o3,
  o4-mini, gpt-oss, Realtime voice models, Embedding service, DALL·E image
  generation, speech-to-text, text-to-speech, Sora 2 discontinued video service.
- API surfaces: Chat Completions, Responses, Assistants v2, Realtime, Files,
  Fine-tuning, Images, Audio, Moderations, Batch, Models, Vector Stores,
  Embeddings, Billing/Usage, ChatKit Sessions, discontinued Videos API.
- Product and surface: ChatGPT consumer Web/desktop/mobile, Business/Team,
  Enterprise, Pro, Custom GPTs, Codex surfaces, Codex Cloud, OpenAI CLI,
  Agent Builder, Codex Security, ChatKit surface.
- SDK and agent framework: Agents SDK Python/TypeScript, Python,
  TypeScript/JavaScript, Go, Java, .NET, Ruby, Guardrails Python/TypeScript,
  ChatKit Python/TypeScript, Auth JavaScript, Codex Security TypeScript SDK.
- Tools, sessions, boundaries: Web Search, File Search, Code Interpreter,
  Computer Use, Image Generation, Function Calling, Structured Outputs,
  Tool Search, Vector Stores, Responses conversation state, Assistants
  Thread/Run, Realtime session, API training-data boundary, Codex local
  execution boundary, Fence runner egress boundary.
- Repository artifacts: codex, agents-python, agents-js, openai-python,
  openai-node, cookbook, Go/Java/.NET/Ruby SDK repositories, OpenAPI
  specification, CLI, tiktoken, codex-action, codex-security, tunnel-client,
  whisper, Guardrails repositories, Terraform provider, ChatKit repositories,
  auth-javascript, fence, official developer/Codex plugin repositories.

## Retained outside the formal ABox

- `openai/evals`: evaluation framework. TBox still has no dedicated
  Benchmark/Dataset/Eval class; an Eval concept must be settled at the TBox
  layer before admission.
- `openai/openai-codemod`: skills-only Codex plugin workflow; retained until
  plugin packaging and documentation anchors map cleanly to an existing TBox
  subclass.
- `openai/openai-live-esp32`: experimental unsupported Realtime API ESP32 proof
  of concept; no stability or support commitment.
- `openai/plugins`, `openai/community-plugins`: plugin examples / public
  marketplace collection; retained until plugin manifest, skill, and MCP
  packaging boundaries map to existing classes.
- `openai/openai-realtime-console`, `openai/openai-realtime-agents`: Realtime
  reference application and Next.js voice-agent demonstration; retained as
  examples without a standalone SDK, API surface, or closed product anchor.
- `openai/apps-sdk-ui`: React design-system component kit for the ChatGPT Apps
  SDK; retained because the Apps SDK host product surface has no closed
  official documentation anchor this round, and a UI component kit requires a
  TBox-level subclass decision.
- `openai/chatgpt-retrieval-plugin`: standalone retrieval backend for the
  deprecated ChatGPT plugin model; native file retrieval is already carried by
  the File Search tool node; retained to avoid a parallel retrieval semantic.
- `openai/swarm`: experimental educational predecessor replaced by the Agents
  SDK; retained as superseded, not a production runtime.
- `openai/openai-quickstart-node`: Node.js SDK quickstart example collection;
  retained as examples without a closed SDK, API surface, or product anchor.
- Workload-identity authentication mechanisms surfaced inside SDK READMEs
  (service-account token, Azure / Google Cloud managed identity, custom subject
  token provider, X.509 mutual TLS) remain cross-cutting credential details;
  TBox has no dedicated credential/auth-mechanism class, so no instance-level
  parallel concept was created.

## Evidence boundary

Only openai.com, platform/developers OpenAI documentation, official OpenAI
GitHub repositories, and official README/LICENSE/manifest evidence are eligible.
Community reverse engineering, unpublished algorithms, secret constants, and
unreleased model codenames were not collected. Historical reverse-direction
relation debt was not edited single-record.
