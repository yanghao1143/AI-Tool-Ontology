# Qwen / AgentScope round 260 candidate review

## Official sources checked
- Model Studio SDK installation: https://help.aliyun.com/en/model-studio/install-sdk
- Model Studio model catalog: https://help.aliyun.com/en/model-studio/models
- DashScope API reference: https://help.aliyun.com/en/model-studio/qwen-api-via-dashscope
- Qwen home and release notes: https://qwen.ai/ , https://qwen.ai/blog?id=qwen4-max , https://qwen.ai/blog?id=qwen3.8-livetranslate
- AgentScope samples repository: https://github.com/agentscope-ai/agentscope-samples
- AgentScope samples README: https://raw.githubusercontent.com/agentscope-ai/agentscope-samples/master/README.md
- AgentScope samples LICENSE: https://raw.githubusercontent.com/agentscope-ai/agentscope-samples/master/LICENSE

## Duplicate check
Existing ABox already covers Qwen hosted/open-weight model families, Qwen Chat, Model Studio, DashScope native/compatible APIs, Qwen-Agent, AgentScope framework, Function Calling, Python/Java/Node/C#/Go-realtime/mobile-embedded SDKs, Qwen Code channels and Bailian CLI.

## Closed candidate written to ABox
- `repo_agentscope_samples_github`: official AgentScope samples repository. README identifies ready-to-run Python AgentScope examples; LICENSE text confirms Apache-2.0 and Copyright 2025 Alibaba. Examples are documentation/sample artifacts, not an SDK, model weight release, or Model Studio commercial service term.

## Remaining candidates left outside ABox
- Qwen4-Max and Qwen3.8-LiveTranslate are closed hosted DashScope/Model Studio service entries; the existing hosted Qwen service family node already represents commercial API editions, so no separate per-SKU node was added this round.
- AgentScope runtime and other benchmark/tool repositories were not added because repository license and closed dependency/product anchor were not verified in this round.
- DashScope AgenticX, autonomous-driving, robot manipulation/navigation, VLA and benchmark/dataset repositories remain excluded under prior closure rules: missing public weight/license evidence, missing TBox benchmark/dataset class, or missing closed product/tool anchor.
