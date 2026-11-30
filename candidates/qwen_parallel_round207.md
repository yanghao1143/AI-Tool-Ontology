# Qwen parallel round 207 — candidate backlog

Round: 2026-11-30 Qwen scheduled phase. These records remain outside the formal ABox.

## Held back from formal ABox

| Candidate | Official evidence | Reason held back |
| --- | --- | --- |
| QwenLM/Qwen-VLA | https://github.com/QwenLM/Qwen-VLA | README describes a vision-language-action embodied model but exposes no public weight download or model-card license entry in the fetched README; no closed agent/tool relation was available. |
| QwenLM/Qwen-Drive-1.0 | https://github.com/QwenLM/Qwen-Drive-1.0 ; https://huggingface.co/Qwen/Qwen-Drive-1.0-4B ; https://modelscope.cn/models/Qwen/Qwen-Drive-1.0-4B | Apache-2.0 autonomous-driving VLM weights are public, but this vertical domain model has no closed relation to the current agent/tool/SDK anchors; revisit if a TBox vertical-model class or backend relation is added. |
| QwenLM/Qwen-RobotManip | https://github.com/QwenLM/Qwen-RobotManip | README states there is currently no plan to release model weights; research-report repository only. |
| QwenLM/Qwen-RobotNav | https://github.com/QwenLM/Qwen-RobotNav | README states there is currently no plan to release model weights; research-report repository only. |
| AgentWorldBench dataset | https://huggingface.co/datasets/Qwen/AgentWorldBench ; https://modelscope.cn/collections/Qwen/Qwen-AgentWorld | Evaluation benchmark dataset; the current TBox has no Benchmark or Dataset class, so it cannot be formalized without a controlled TBox addition. |

## Boundary notes

- Open-weight model licenses are recorded separately from DashScope / Model Studio commercial API service terms.
- Benchmark names, scores, and rankings are not converted into ontology business relations.
- Only public QwenLM GitHub repositories, linked Hugging Face / ModelScope hubs, and official Qwen help pages were considered.
