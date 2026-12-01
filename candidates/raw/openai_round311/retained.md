# OpenAI 候选留存 · round311（不进正式 ABox）

## 官方可达性
- https://openai.com/ 200；公告页均可公开访问。
- https://platform.openai.com/docs/llms.txt 403；https://developers.openai.com/ 403；https://platform.openai.com/docs/models 403；api.github.com 组织仓库清单匿名 403 限流。上述来源本轮不据此补条目。

## 本轮入库（3 实例 / 10 关系）
- model_openai_gpt6_series（GPT-6 Astra / 6.1 Sol / 6.2 Astra·Sol）
- model_openai_gpt56_family（GPT-5.6 Sol / Terra / Luna）
- model_openai_images_2_6（GPT-Image-2.6 Flare / Sunburst，GIF）

## 候选未闭合（留在本目录，禁止实例层另立平行类名）
1. openai/evals：LICENSE raw main/master 404，许可证锚点未闭合；TBox 无 Benchmark / Dataset / Eval 规范类，须先补规范层。
2. openai/openai-live-esp32：README 明示 Experimental、Not officially supported、无稳定性承诺；嵌入式硬件 PoC，不提升为正式 SDK 或产品节点。
3. openai/community-plugins：社区维护插件市场集合；进入官方 Plugins Directory 需另行审核，无闭合官方产品锚点。
4. openai/openai-realtime-console：Realtime API + WebRTC 示例控制台应用；演示制品，能力由既有 Realtime API 节点承载。
5. openai/openai-realtime-agents：Realtime API + Agents SDK 语音代理演示；Chat-Supervisor / Sequential Handoff 模式由既有 handoff / multi-agent / realtime 节点承载。
6. openai/openai-quickstart-node：Node 快速上手模板样本；模板制品留候选。
7. openai/plugins：LICENSE 锚点 404，未闭合。
8. workload-identity 凭证机制：横切认证细节；TBox 无凭证/认证材料类，不另立平行概念。

## 红线排除
- 未发布模型代号、私有推理常量、密钥、社区逆向、未公开算法结构一律未收录。
- 定价档位历史、API token 价格细节不建模为独立能力节点。
- GPT-6 Sol / Luna 家族变体不单列平行叶子，归入 GPT-6 系列节点 attributes.tiers 记录。
