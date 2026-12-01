# OpenAI round 252 retained candidates

Retained outside the formal ABox after official GitHub README/license review:

- `openai/auth-javascript`: Sign in with ChatGPT auth packages; session verification and session management remain application-side. Retained until an existing TBox product/SDK boundary and official documentation anchor are mapped together.
- `openai/evals`: LLM/system evaluation framework; no dedicated Benchmark/Dataset/Eval TBox class exists in the controlled ontology, so the repository stays in the candidate layer.
- `openai/openai-codemod`: Skills-only Codex plugin workflow; retained until plugin packaging, marketplace, and official documentation anchors are mapped to an existing TBox subclass.
- `openai/openai-live-esp32`: Experimental, unsupported Live API ESP32 proof of concept; retained because OpenAI explicitly states there is no stability guarantee or support commitment.
- `openai/plugins` and `openai/community-plugins`: Codex plugin examples and public marketplace collection; retained until plugin manifest, skill, and MCP packaging boundaries are mapped to existing ontology classes.

Included formal entries this round: Whisper source/model repository, Guardrails Python and TypeScript client libraries with their repositories, and the OpenAI Terraform provider repository.
