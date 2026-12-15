# 候选证据：Google/Gemini 官方 AGI 能力边界（round 702）

- 状态：**证据不足，留 candidates/，不进入正式 ABox**
- 轮次：定时任务「Google Gemini 生态本体并行补全」（round 702）
- 核查时间：2026-12-15（UTC+8）
- 核查范围：仅 Google 官方公开文档（ai.google.dev、developers.google.cn、google.github.io/adk-docs、antigravity.google/docs、google-gemini.github.io/gemini-cli、cloud.google.com、deepmind.google、官方 GitHub 仓库）

## 结论

本轮在已核对的 Gemini CLI、Gemini API、ADK、Antigravity 与 Google DeepMind 公开文档中，**未发现 Google 官方发布的 AGI（通用人工智能）交付阈值、AGI 能力等级定义、"已实现 AGI"的正式声明或可验证的 AGI 评测口径**。官方文档对 Gemini CLI / ADK / Antigravity 的描述均落在**任务型代理（task-oriented agent）**机制上：工具调用、上下文压缩、会话/检查点、扩展与技能、检索与 grounding、权限与策略边界等，未把这些机制表述为通用智能或 AGI 达成证据。

因此本轮**不新建** `AGI` 类、能力等级类或"达到 AGI"关系，也不把厂商宣传性措辞映射为本体事实。若后续取得官方可核验的 AGI 定义、阈值或评测方法，应先在 TBox 规范层评估是否需要新类/关系，再按白名单写入 ABox。

## 已核对的官方来源（均为公开文档，非社区逆向）

- Gemini CLI 命令参考（含 `/compress`、`/extensions`）：
  https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/reference/commands.md
- Gemini CLI 扩展参考（安装/生命周期/`--consent`/作用域）：
  https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/extensions/reference.md
- Gemini CLI 扩展发布与画廊、更新检测、`migratedTo`：
  https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/extensions/releasing.md
- Gemini CLI 会话管理（检查点/历史保留）：
  https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/cli/session-management.md
- ADK 文档（上下文压缩/会话/工具等代理机制）：
  https://google.github.io/adk-docs/
- Google AI / Gemini API 文档：
  https://ai.google.dev/gemini-api/docs
- Google Cloud Vertex AI / Agent Platform：
  https://cloud.google.com/vertex-ai/docs

> 说明：以上来源用于确认"官方仅描述任务型代理机制"这一否定性结论；具体能力实例（`/compress`、扩展生命周期、画廊、更新检测）已在正式 ABox 建模，本文件只承载 AGI 边界的候选证据，不重复其三元组。

## 候选字段（按 candidates/README.md）

```yaml
instances: []   # 无满足 TBox 白名单且证据充分的 AGI 实例
relations: []   # 无官方 AGI 阈值/达成关系可登记
aliases:
  - AGI
  - 通用人工智能
  - Artificial General Intelligence
source_metadata:
  vendor: Google
  scope: AGI capability threshold / delivery claim
  evidence_status: not_found_in_checked_official_docs
  exclusion_reason: 未发现官方 AGI 交付阈值或正式达成声明；不据宣传措辞造类或关系
  promotion_requirements:
    - 官方可核验的 AGI 定义、能力阈值或评测方法
    - 先评估 TBox 是否需要新类/关系，再写 ABox
```

## 边界与禁止事项

- 不收录未公开算法、内部模型代号、密钥常量或未发布路线图。
- 不把"智能体/自主执行/多步规划"等营销表述等同为 AGI 达成。
- 不把协议兼容（MCP/ACP 等）写成官方认证、许可或同服务条款。
- 本候选文件不参与 Turtle、pyLODE、Wiki 与 SPARQL 导出。
