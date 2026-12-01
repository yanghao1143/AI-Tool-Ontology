# Qwen / 阿里生态本体 round313 — 候选留存说明

状态：未进入正式 ABox；仅作为证据缓存与下一轮复查依据。红线：社区逆向、未公开算法、密钥常量、未发布模型代号不收录。

## 本轮准入

无。正式 ABox 实例增量 0、业务关系增量 0；TBox 未改动（32 类 / 14 关系签名 / 14 标准术语 / 6 对齐维度 / 11 校验规则）。

## 复核范围与来源

- Model Studio 模型列表：https://help.aliyun.com/en/model-studio/getting-started/models （301 跟随，200）
- Model Studio llms.txt：200，1269 条 model-studio 链接
- GitHub 组织 HTML 仓库清单：QwenLM、agentscope-ai、dashscope（REST API 匿名 403 限流，沿用 HTML 清单口径）
- 既有 Qwen/阿里节点 102 实例、216 条关联关系，按实例 ID、label、来源 URL、摘要与三元组逐条查重，无重复、无新增挂载缺口。

## 未准入候选与裁决

### 1. Benchmark / 评测集 / 模拟世界仓库（TBox 缺规范类）
- QwenLM：BabelArena、BlenderWorld、D2K-Bench、E-CommerceBench、Omnilingua-Bench、Qwen-Image-Bench、RecreationWorld。
- agentscope-ai：HarnessJevBench、OpenJudge、PawBench、QwenPaw-Data。
- 裁决：TBox 32 类中无 Benchmark / Dataset / Evaluation 规范类；须先在 tbox_definition.json 补规范层，再提升为正式实例。根 LICENSE 即使可核验，分类规范闭合前不写业务边。

### 2. Robotics / VLA / 导航 / 自动驾驶（证据不足）
- Qwen-RobotManip、Qwen-RobotNav、Qwen-VLA、Qwen-Drive-1.0。
- 裁决：公开权重、许可证或闭合业务关系证据不足；保留缓存待官方文档/权重页补全。

### 3. Confident-Decoding（许可证未闭合）
- 推理时 logits 层选择方法 + vLLM fork；根目录 LICENSE / LICENSE.md / LICENSE.txt 均 404，许可证状态未闭合，不建许可证实例。

### 4. dashscope/dashscope-agenticx-experts（样本 App Bundle，许可证锚点未闭合）
- README：DashScope AgenticX 1.0 的版本化领域专家与 App Bundle（apps/<name>/ 下 app.toml + .agenticx/ profile + Skills），不是 AgenticX Runtime 副本。
- 裁决：根目录 LICENSE / LICENSE.md / LICENSE.txt 均 404；属应用配置与 Skills 样本制品，由既有 AgenticX 运行时节点（agent_sdk_dashscope_agenticx / repo_dashscope_agenticx_github）承载，不单列平行仓库节点。

### 5. 归档 / 被取代仓库与样本制品
- 归档：agentscope-bricks、agentscope-runtime、agentscope-runtime-java、agentscope-studio。
- 样本 / 文档 / 工具链：.github、docs、skills、agentscope-spark-design、qwen-code-docs、qwen-mm-plugins-hub；cookbook、examples、templates 类制品由既有聚合锚点承载。

### 6. 模型子变体（由既有家族代表节点承载）
- qwen3.5-omni-plus、qwen3.7-plus、qwen3.7-text-embedding(-flash)、qwen3.7-text-rerank、qwen3.8-flash、qwen3.8-omni-flash(-realtime)、qwen4-max、qwen-vl-embedding、qwen-audio-3.1-asr/tts/live/realtime 各变体、qwen-image-3.0-pro 等。
- 裁决：不另立平行叶子实例；开放权重模型与百炼/DashScope 托管 API、商业服务条款继续分开建模。

## 缓存文件

- models.html、llms.txt、QwenLM_org.html、agentscope-ai_org.html、dashscope_org.html（本目录）

## 复核条件

- 评测类：TBox 补 Benchmark / Dataset / Evaluation 类后，按 official repository + license + 用途关系重新评估。
- Robotics / VLA：官方权重页、许可证与服务条款闭合后再建模。
- Confident-Decoding、agenticx-experts：根目录 LICENSE 可访问并核验后再评估。
