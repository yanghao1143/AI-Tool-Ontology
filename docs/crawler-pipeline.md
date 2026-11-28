# 公开资料抓取与本体入库流水线

## 1. 目标

把公开官方文档、协议规范、开源仓库说明和公开 Skills/Plugins/Hooks/MCP/Agent/SDK 资料先隔离到候选层；映射到受控 TBox、补齐公开来源并通过校验后，再进入正式 ABox 与 Pages 导出。

外部目录标签、宣传评价、榜单排名和“兼容某 API”说法不能直接写成本体关系；兼容不等于同许可证、同服务条款或官方认证。

## 2. 目录与文件

| 文件 / 目录 | 作用 |
| --- | --- |
| `fetchers/source_catalog.json` | 公开来源种子清单、主题范围、抓取策略、时间戳规则。 |
| `fetchers/fetch_public_sources.py` | 抓取公开页面，清洗摘录，保留来源历史与候选 Skills。 |
| `candidates/raw/source_fetch_manifest.json` | 原始抓取清单；不参与正式 Turtle、Wiki 或 SPARQL 导出。 |
| `ecosystem_registry.json` | 候选注册表；只允许实例、关系、别名和来源元数据。 |
| `merge_ecosystem_registry.py` | 受控合并候选注册表；拒绝 TBox 覆盖。 |
| `validate_ontology.py` | 类、关系、端点、重复三元组和来源警告校验。 |
| `.github/workflows/deploy-pages.yml` | main 推送后校验、重建导出并发布 GitHub Pages。 |

## 3. 时间戳与迭代历史

每条抓取记录统一使用：

- `fetched_at`：UTC ISO-8601，例如 `2026-11-28T04:28:19Z`。
- `fetched_at_epoch`：Unix epoch 秒，便于排序和去重。
- `source_history`：追加式历史；每次抓取追加 HTTP 状态、内容哈希、错误类型和对应时间戳，最多保留最近 50 条。
- `content_hash`：页面清洗文本的 SHA-256，用于识别资料是否变化。

正式候选实例的 `attributes.provenance_timestamp` 记录入库时间；来源 URL 单独保留，不把抓取时间当成资料发布时间。

## 4. 流水线阶段

```text
公开官方文档 / 协议规范 / 仓库 README / Skills / Plugins / Hooks
  → fetch_public_sources.py 抓取与摘录
  → candidates/raw/ 候选隔离，保留 UTC 时间戳和版本历史
  → 术语归一化，映射到 TBox 类与关系
  → ecosystem_registry.json 候选注册表
  → merge_ecosystem_registry.py 受控合并
  → validate_ontology.py 校验错误、悬空端点、重复关系
  → JSON / CSV / Turtle / formal / pyLODE / Wiki 导出
  → GitHub Actions 发布 Pages
```

## 5. 当前覆盖主题

MCP、Agent、Agent SDK、Client SDK、协议规范、Skill、Plugin、Hook、Tool、IntegrationArtifact、ModelService、CodingAgent、APISurface。

当前种子覆盖 Anthropic Claude Code / Agent SDK / Skills、OpenAI Codex / Agents SDK、Google Gemini CLI、Cursor、Cline、Continue、Devin、Amazon Q Developer、Mistral、xAI、Cohere、Meta Llama、Amazon Bedrock 与 Microsoft Copilot Studio MCP / A2A 公开文档。

## 6. 边界规则

- 候选层不能新增类、关系类型或边界规则。
- 缺少公开来源的新条目不能冒充已溯源事实。
- MCP 记录工具与上下文连接；A2A 记录代理间任务通信；二者分开建模。
- Skills 封装流程、脚本与领域知识；MCP 连接外部工具和数据源；二者不是替代关系。
- 抓取脚本失败只记录错误和时间戳，不补造资料内容。
