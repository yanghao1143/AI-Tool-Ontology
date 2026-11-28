# AI Tool Ontology · AI 工具与代理生态本体概览

本本体覆盖 AI 编程工具、代理运行时、模型服务、协议、SDK、接入面、权限边界、记忆上下文、插件技能与工程集成制品。首个已建模工具域是 Claude Code；后续受控纳入了 OpenAI、Google Gemini、GitHub Copilot、Cursor、Cline、MCP、Agent SDK、Client SDK、模型服务与厂商关系。

## 当前建模范围

| 领域 | 覆盖内容 |
| --- | --- |
| 编程代理与产品形态 | CodingAgent、Product、Surface、APISurface、CLI/IDE/Web/移动端/流水线入口 |
| 模型服务与厂商 | Vendor、ModelService、后端服务关系、托管模型通道与厂商提供关系 |
| 协议与 SDK | Protocol、Channel、AgentSDK、ClientSDK、SDKImplementation、CIIntegration |
| 工具、能力与技能 | Tool、Capability、Skill、Plugin、HookEvent、PluginSkill |
| 记忆、上下文与会话 | Session、MemoryContext、MemoryFile、PermissionMode、PermissionBoundary |
| 安全与集成边界 | SecurityBoundary、RepositoryArtifact、IntegrationArtifact、许可证/权限/网络/商标边界 |

## 查询入口

- `assets/ontology-query.json`：实例、原始关系与规则推导关系合并后的静态图谱。
- `assets/reasoner_report.json`：纯 Python 规则推理报告，包含类层级闭包、域值域警告、重复/悬空检查与推导边。
- `assets/derived-relations.json`：规则推理生成的推导关系。
- 本体 HTML、CSV、Turtle 与形式化 RDF 导出见导出文件页。

## 建模边界

- 外部爬虫结果先进候选隔离层，映射到受控 TBox 并通过校验后才进入正式 ABox。
- “协议兼容”不等于官方认证、同许可证或同服务条款。
- Reasoner 是纯规则与图算法，不调用 LLM、模型 API、GPU 或向量服务。
- 文件名仍保留历史 `claude_code_ontology.*` 前缀，以避免打断既有脚本、CSV/Turtle 链接和历史引用；展示名与 IRI 已使用 AI Tool Ontology。
