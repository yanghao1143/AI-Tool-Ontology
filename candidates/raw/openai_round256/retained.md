# OpenAI round 256 retained candidates

Retained outside the formal ABox after this round's official-document and repository review:

- `openai/auth-javascript` / `@openai/auth-react`: Sign-in-with-ChatGPT authentication packages; session verification and session management remain application-side, and the existing TBox product/SDK boundary anchor was not closed in this round.
- `openai/evals`: Evaluation framework; the controlled TBox still has no dedicated Benchmark/Dataset/Eval class, so the repository remains in the candidate layer.
- `openai/openai-codemod`: Skills-only Codex plugin workflow; retained until plugin packaging, marketplace, and official documentation anchors map to an existing TBox subclass.
- `openai/openai-live-esp32`: Experimental, unsupported Live API ESP32 proof of concept; retained because OpenAI does not commit to stability or support.
- `openai/plugins` and `openai/community-plugins`: Codex plugin examples and public marketplace collection; retained until plugin manifest, skill, and MCP packaging boundaries map to existing ontology classes.

Formal ABox entries this round: ChatKit Python backend SDK and its official repository, plus ChatKit JS/React frontend SDK and its official repository.
