# OpenAI / ChatGPT ontology round310 retained candidates

## Baseline before write
- Instances 5518, raw relations 11255, boundaries 9, derived 583.
- TBox: 32 classes, 14 relation signatures, 14 standard terms, 6 alignment dimensions, 11 validation rules; unchanged this round.
- Existing OpenAI-sourced formal nodes: 151 (model services, API surfaces, products, surfaces, sessions, capabilities, tools, boundaries, SDKs, repositories, plugins).

## Admitted into ABox this round
None. No closed-evidence new concept mapped to an existing TBox grouping was found; ABox increment 0 instances, 0 business relations, 0 boundaries.

## Dedupe mapping (cached official Agents SDK llms indexes)
Cached openai.github.io/openai-agents-python and openai-agents-js index sections were matched to existing nodes:
- Overview/Agents -> cap_openai_agents_agent_definition; Running agents -> cap_openai_agents_run_execution; Sessions -> cap_openai_sessions; Results -> cap_openai_agents_results; Streaming -> cap_openai_agents_streaming; REPL -> cap_openai_agents_repl; Context strategies -> cap_openai_agents_tool_context / memctx_openai_agents_context; Testing -> cap_openai_agents_testing.
- Handoffs -> cap_openai_handoffs; Multi-agent -> cap_openai_multi_agent_orchestration; Guardrails -> cap_openai_guardrails; Tools -> cap_openai_function_tools / cap_openai_agents_tool_context; MCP -> tool_openai_agents_mcp.
- Usage -> cap_openai_agents_usage_metrics; Configuration -> cap_openai_agents_configuration; Visualization -> cap_openai_agents_visualization; Tracing -> cap_openai_tracing.
- Voice quickstart/pipeline -> cap_openai_voice_pipeline; Realtime quickstart/transport/guide -> cap_openai_realtime_agents, cap_openai_realtime_approvals, proto_openai_realtime_transport.
- API reference highlights (lifecycle, runs/sessions, result objects, tool interfaces, testing APIs, tracing APIs, Realtime/Voice APIs, extensions) are reference-level detail carried by the family capability nodes; no parallel leaf instance created.
- Model catalog -> cap_openai_agents_model_provider; extensions/handoff filters -> cap_openai_agents_handoff_filters and existing SQLAlchemy session memory context nodes.

## Remaining candidates (not admitted)
| Repository | LICENSE status | Classification kept as candidate | Reason |
|---|---|---|---|
| openai/evals | LICENSE not found on main/master | Evaluation framework | TBox has no Benchmark / Dataset / Evaluation standard class; must be aligned at TBox layer before ABox admission. |
| openai/openai-live-esp32 | Apache-2.0 (main) | Experimental hardware proof-of-concept | README states experimental, not officially supported, no stability guarantee; embedded device sample, not a supported SDK/product. |
| openai/plugins | LICENSE not found on main/master | Legacy plugins directory | License anchor not closed; belongs to deprecated plugins ecosystem already represented by existing File Search / plugin nodes. |
| openai/community-plugins | Apache-2.0 (main) | Community Codex plugin marketplace collection | Third-party stewarded collection; no closed official product anchor; not promoted to an official plugin instance. |
| openai/openai-realtime-console | MIT (main), Copyright OpenAI | Example Realtime API + WebRTC console app | Demonstration application; sample/console classification, official docs anchor beyond README not reachable this round. |
| openai/openai-realtime-agents | MIT (main), Copyright OpenAI | Realtime API + Agents SDK voice-agent demo | Demonstration Next.js app with Chat-Supervisor / Sequential Handoff patterns; demo patterns carried by existing handoff / multi-agent / realtime nodes. |
| openai/openai-quickstart-node | MIT (master) | Node quickstart template | Template/onboarding sample; quickstart classification retained as candidate. |

## Access limits recorded
- api.github.com/orgs/openai/repos: anonymous 403 rate limit; repository enumeration beyond cached/known list not possible this round.
- platform.openai.com/docs/llms.txt: Cloudflare 403; model catalog and API reference pages not reachable; model sub-variants continue to be carried by existing family service nodes.
- workload-identity credential mechanism remains a cross-cutting authentication detail; TBox has no credential class, so no parallel concept was created at instance layer.

## Boundaries
Only openai.com, platform.openai.com, developers.openai.com, official GitHub repositories and official documentation were considered. Community reverse engineering, undisclosed algorithms, secret constants and unreleased model codenames are excluded. Existing TBox classes, relation signatures and boundaries were not overwritten; historical reverse-edge debt was not edited one edge at a time.

## Post-write measured scale
- Instances 5518, raw relations 11255, boundaries 9, derived 583.
- Validator: errors 0, duplicates 0, warnings 698 (historical missing-source warnings, non-blocking).
- Reasoner: errors 0, duplicates 0, derived 583, warnings 10723 (historical domain/range signature warnings, non-blocking).
