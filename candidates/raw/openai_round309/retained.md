# OpenAI / ChatGPT ontology round309 retained candidates

## Baseline before write
- Instances 5488, raw relations 11199, boundaries 9, derived 583.
- TBox: 32 classes, 14 relation signatures, 14 standard terms, 6 alignment dimensions, 11 validation rules; unchanged this round.

## Admitted into ABox (evidence closed, official public source)
| Instance ID | Class | License | Source anchor | Note |
|---|---|---|---|---|
| repo_openai_apps_sdk_ui | RepositoryArtifact | MIT | github.com/openai/apps-sdk-ui, README, LICENSE, package.json | @openai/apps-sdk-ui React design system for ChatGPT Apps SDK; README links official Apps SDK docs. |
| repo_openai_swarm | RepositoryArtifact | MIT | github.com/openai/swarm, README, LICENSE | Experimental teaching prototype; README states superseded by OpenAI Agents SDK. Recorded as superseded historical artifact, not a production runtime; no new successor relation signature invented. |
| repo_openai_retrieval_plugin | RepositoryArtifact | MIT | github.com/openai/chatgpt-retrieval-plugin, README, LICENSE | Standalone retrieval backend for the deprecated plugins model; native file retrieval remains carried by the existing File Search node; no parallel retrieval semantic created. |
| repo_openai_codemod | RepositoryArtifact | Apache-2.0 | github.com/openai/openai-codemod, README, LICENSE, docs/DISTRIBUTION.md | Skills-only Codex plugin repository; no bundled MCP server, local workflow database or panel. |
| plugin_openai_codemod | Plugin | Apache-2.0 | github.com/openai/openai-codemod, README, docs/DISTRIBUTION.md | Plugin node paired with its repository node under the existing plugin/repo convention; documented_by edge to repo_openai_codemod. |

New relations: 5 instance_of class edges + 1 documented_by edge (plugin_openai_codemod -> repo_openai_codemod). No vendor offers->RepositoryArtifact edge was added: existing precedent in this ontology has no such edge, preserving domain/range signature.

## Remaining candidates (not admitted this round)
- openai/evals: TBox has no Benchmark / Dataset / Evaluation standard class; root directory LICENSE not closed; left for a future TBox alignment step.
- openai/openai-live-esp32, openai/plugins, openai/community-plugins, openai/openai-realtime-console, openai/openai-realtime-agents, openai/openai-quickstart-node: sample/console/community template repositories; evidence or classification not closed this round.
- workload-identity credential mechanism: cross-cutting authentication detail; TBox has no credential class, so no parallel concept was created at instance layer.

## Access limits recorded
- platform.openai.com/docs/models, platform.openai.com/docs/llms.txt and GitHub organization REST listing returned 403 (Cloudflare / anonymous rate limiting). Reachable official Agents SDK llms indexes (openai.github.io/openai-agents-python, openai.github.io/openai-agents-js) were checked link-by-link; unmatched links are Quickstart, Example Gallery, Streaming, Multi-agent patterns, MCP, Voice quickstart/pipeline, Results objects, Tool interfaces, Testing/Tracing APIs, Realtime/Voice APIs, Release notes and localized docs, already carried by existing family/capability nodes or belonging to sample/API-reference pages; no parallel leaf instance was created.

## Boundaries
- Only openai.com, platform.openai.com, developers.openai.com, official GitHub repositories and official documentation were considered. Community reverse engineering, undisclosed algorithms, secret constants and unreleased model codenames are excluded.
- Existing TBox classes, relation signatures and boundaries were not overwritten; historical reverse-edge debt (e.g. serves_backend_for) was not edited one edge at a time.

## Post-write measured scale
- Instances 5493, raw relations 11205, boundaries 9, derived 583.
- Validator: errors 0, duplicates 0, warnings 698 (historical missing-source warnings, non-blocking).
- Reasoner: errors 0, duplicates 0, derived 583, warnings 10674 (historical domain/range signature warnings, non-blocking).
