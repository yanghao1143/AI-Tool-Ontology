# Gemini round286 candidate decision log

## Formal ABox addition

- `model_gemini_4_carbon`：Gemini 4 Carbon，2026-11-10 公开发布；长程软件工程、网络安全与科学推理前沿模型；官方来源为 blog.google 发布公告与开发者博客。
- `model_gemini_4_hydrogen`：Gemini 4 Hydrogen，2026-11-12 全球上线；日常编码与代理工作流快速执行模型；官方来源为 blog.google 公告与 deepmind.google 模型卡。
- `model_gemini_4_neon`：Gemini 4 Neon，2026-11-18 GA；在 Carbon 深度长程与 Hydrogen 快速日常之间取得平衡；Antigravity Pro/Ultra 默认模型；官方来源为 blog.google 公告与 Antigravity 官方博客。

## Dedup and TBox check

- 新增实例 ID、label、来源 URL 与 `(source, relation, target)` 三元组先与既有本体查重；未覆盖既有 TBox 类、关系签名、标准术语、对齐维度、校验规则或安全边界。
- 关系仅使用白名单签名：`instance_of`（归类边）、`offers`（Google 提供模型服务）、`depends_on`（归属 Gemini 模型服务家族）。
- 三者均按托管云模型服务建模（`proprietary-cloud-model-service`），开源权重与商业 API 条款分开记录。

## Kept outside the formal ABox

- `gemini-3.7-flash`：2026-08-13 发布、2026-10-08 弃用并自动路由至 `gemini-3.8-flash`；本轮保留为候选，待与既有 deprecated 历史条目统一处理后再决定是否入库。
- `google-antigravity/antigravity-cli`：根目录 LICENSE / 包元数据许可证仍未闭合（GitHub license API 404，raw LICENSE 404），继续留候选层。
- Cookbook、API examples、Live examples、managed-agent templates、recipes、quickstart、demo、workshop、starter app 等样本/模板制品，无闭合产品、SDK、工具或协议锚点，不提升为正式制品。
- 社区逆向材料、未公开算法、密钥常量与未发布模型代号不收录。

## Baseline after addition

- ABox：5388 实例、11041 关系、9 条边界；Reasoner 推导关系 571。
- Validator：errors 0、duplicates 0、warnings 698；Reasoner：errors 0、duplicates 0、warnings 10455（历史域/值域签名与来源标注告警，非阻断）。
- TBox 未改动：32 类、14 关系签名、14 标准术语、6 对齐维度、11 校验规则。
