# OpenAI 候选留存 · round312（不进正式 ABox）

## 官方可达性
- https://openai.com/ 200；openai.com/index 公告页公开可达。
- platform.openai.com/docs/llms.txt 403；developers.openai.com 各文档路径 403；api.github.com 组织仓库清单匿名 403 限流。上述来源本轮不据此补条目。

## 本轮查重结论（正式增量 0）
- 既有 155 个 OpenAI/ChatGPT 前缀节点、365 条关联关系，按实例 ID、label、来源 URL、摘要与三元组逐条复核，集合与 HEAD 一致；无重复 ID、无悬空 source/target。
- openai.com/news 索引公告逐条核对：GPT-6 Astra、GPT-6.1 Sol、GPT-6.2 Astra·Sol、GPT-5.6、Images 2.6 已由既有家族模型节点承载；MedChemBench、Shirudo（Cisco 合作）、蛋白质设计、性能工厂、行星搜索等属评测基准、合作产品或研究叙述，TBox 无 Benchmark/Dataset/Eval/ResearchReport 规范类，证据不足不拆平行 ABox 叶子。

## 候选未闭合（禁止实例层另立平行类名）
1. openai/evals：LICENSE raw main/master 404，许可证锚点未闭合；TBox 缺 Benchmark/Dataset/Eval 规范类。
2. openai/openai-live-esp32：README 明示 Experimental、Not officially supported、无稳定性承诺；嵌入式硬件 PoC，能力由既有 Realtime API / Realtime 模型节点承载。
3. openai/community-plugins：社区维护的 Codex 插件市场集合；进入官方 Plugins Directory 需另行审核，无闭合官方产品锚点。
4. openai/openai-realtime-console：Realtime API + WebRTC 示例控制台应用；演示制品。
5. openai/openai-realtime-agents：Realtime API + Agents SDK 语音代理演示；Chat-Supervisor / Sequential Handoff 由既有 handoff / multi-agent / realtime 节点承载。
6. openai/openai-quickstart-node：Node 快速上手模板样本；模板制品。
7. openai/plugins：LICENSE 锚点 404，未闭合。
8. workload-identity 凭证机制：横切认证细节；TBox 无凭证/认证材料类，不另立平行概念。

## 红线排除
- 未发布模型代号、私有推理常量、密钥、社区逆向、未公开算法结构一律未收录。
- 定价档位历史、API token 价格细节不建模为独立能力节点。
- GPT-6 Sol / Luna 家族变体不单列平行叶子，归入 GPT-6 系列节点 attributes.tiers 记录。
