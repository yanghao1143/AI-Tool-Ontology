# Qwen / 阿里生态本体 round312 — 候选留存说明

状态：未进入正式 ABox；仅作为证据缓存与下一轮复查依据。红线：社区逆向、未公开算法、密钥常量、未发布模型代号不收录。

## 本轮准入（已写入正式 ABox，非本文件候选）

| 实例 ID | 类 | 许可证 | 官方来源锚点 |
| --- | --- | --- | --- |
| repo_agentscope_dojozero_github | RepositoryArtifact | MIT（根 LICENSE 直读核验） | github.com/agentscope-ai/DojoZero；PyPI dojozero / dojozero-client |
| repo_agentscope_trinity_rft_github | RepositoryArtifact | Apache-2.0（根 LICENSE 直读核验） | github.com/agentscope-ai/Trinity-RFT；PyPI trinity-rft |
| repo_agentscope_tuft_github | RepositoryArtifact | MIT（根 LICENSE 直读核验） | github.com/agentscope-ai/TuFT；PyPI tuft |

## 未准入候选与裁决

### 1. Benchmark / 评测集 / 模拟世界仓库（TBox 缺规范类）
- OpenJudge、PawBench、Qwen-Image-Bench、BabelArena、D2K-Bench、E-CommerceBench、Omnilingua-Bench、BlenderWorld、RecreationWorld、HarnessJevBench、QwenPaw-Data。
- 裁决：TBox 32 类中无 Benchmark / Dataset / Evaluation 规范类；须先在 tbox_definition.json 补规范层，再提升为正式实例。OpenJudge / PawBench / Qwen-Image-Bench 根 LICENSE 为 Apache-2.0，但分类规范未闭合前不写业务边。

### 2. Robotics / VLA / 导航 / 自动驾驶（证据不足）
- Qwen-RobotManip、Qwen-RobotNav、Qwen-VLA、Qwen-Drive-1.0。
- 裁决：权重或许可证、闭合业务关系证据不足；Qwen-VLA 根 LICENSE 404，HF Qwen/Qwen-VLA 返回 401。保留缓存待官方文档/权重页补全。

### 3. Confident-Decoding
- 推理时 logits 层选择方法 + vLLM fork；根目录 LICENSE / LICENSE.md / LICENSE.txt 均 404，许可证未闭合，暂不建许可证状态节点。

### 4. agentscope-ai/agent-identity
- 身份协议框架；根 LICENSE 404，许可证与服务条款边界未闭合。

### 5. 归档 / 被取代仓库与样本制品
- 归档：agentscope-bricks、agentscope-runtime、agentscope-runtime-java、agentscope-studio。
- 样本 / 文档 / 工具链：cookbook、examples、templates、docs、skills、packages、.github、spark-design；qwen-code-docs 文档翻译工具链。
- 裁决：不构成可独立建模的本体概念；由既有聚合锚点承载。

### 6. 模型子变体（由既有家族代表节点承载）
- qwen-audio-3.1-*、qwen-image-3.0-pro、qwen3.7-text-embedding / rerank、qwen3.8-omni-flash、qwen4-max、qwen3.7-plus 等。
- 裁决：不另立平行叶子实例；官方模型列表与 llms.txt 其余未直连 URL 多为管理、计费、接入导航、公告与示例页面，离散概念由既有聚合节点承载。

## 缓存文件

- llms.txt（Model Studio llms.txt，跟随 302，200）
- models.html（Model Studio 模型列表页，200）
- qwenlm_org.html（QwenLM GitHub 组织仓库列表，HTML；REST API 匿名 403 限流）
- agentscope_org.html（agentscope-ai 组织仓库列表，HTML）
- openjudge.html / pawbench.html / qwen_image_bench.html（评测仓库候选缓存）

## 复核条件

- 评测类：TBox 补 Benchmark / Dataset / Evaluation 类后，按 official repository + license + 模型/用途关系重新评估。
- Robotics / VLA：官方权重页、许可证与服务条款闭合后再建模。
- Confident-Decoding、agent-identity：根目录许可证文件可访问并核验后再评估。
