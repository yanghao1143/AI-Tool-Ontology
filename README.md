# AI Tool Ontology · ai-tool-ontology · AI 工具与代理生态本体

English: An open-source, queryable ontology for AI coding tools, agent runtimes, MCP services, model services, permissions, memory, context, plugins, and engineering integrations. The first modeled tool domain is Claude Code; the repository keeps growing into a general AI-tool knowledge graph with JSON, CSV, Turtle, pyLODE HTML, and MkDocs Wiki exports.

中文：面向 AI 编程工具、代理运行时、MCP 服务、模型服务、权限、记忆、上下文、插件与工程集成的开源可查询本体。首个已建模工具域为 Claude Code；仓库持续扩展为通用 AI 工具知识图谱，并导出 JSON、CSV、Turtle、pyLODE HTML 与 MkDocs Wiki 静态站点。

## Current snapshot / 当前规模

| Metric / 指标 | Value / 数值 |
| --- | --- |
| Instances / 实例 | 881 |
| Relations / 关系 | 1315 |
| Boundary rules / 边界规则 | 9 |
| Registered classes / 登记类 | 26 |
| Registered relations / 登记关系 | 14 |
| Validation errors / 校验错误 | 0 |
| Export formats / 导出格式 | JSON, CSV, Turtle, pyLODE HTML, MkDocs Wiki |

## What this ontology models / 建模范围

### Agent runtime · 代理运行形态
CLI, IDE extension, headless runtime, subagent, remote agent, session, and task-level concepts.
CLI、IDE 扩展、Headless 运行时、子代理、远程代理、会话与任务级概念。

### Tools and capabilities · 工具与能力
Built-in tools, custom tools, file editing, search, browser access, terminal execution, planning, and reasoning capabilities.
内置工具、自定义工具、文件编辑、搜索、浏览器访问、终端执行、规划与推理能力。

### Protocols and SDKs · 协议与 SDK
MCP, Agent SDK, tool-calling formats, permission negotiation, context protocols, extension interfaces, and SDK implementations.
MCP、Agent SDK、工具调用格式、权限协商、上下文协议、扩展接口与 SDK 实现。

### Memory and context · 记忆与上下文
Memory files, indexes, retention rules, reload and re-injection, context windows, session branching, and task history.
记忆文件、索引、保留规则、重载与重注入、上下文窗口、会话分支与任务历史。

### Permissions and boundaries · 权限与边界
Approval modes, sandboxes, network access rules, license boundaries, trademarks, proprietary binaries, and model-service boundaries.
审批模式、沙箱、网络访问规则、许可证边界、商标、专有二进制与模型服务边界。

### Plugins, skills, and Hooks · 插件、技能与 Hooks
Plugin entries, skills, Hook events, command extensions, constrained plugin fields, and lifecycle interception concepts.
插件条目、技能、Hook 事件、命令扩展、受限插件字段与生命周期拦截概念。

## TBox and ABox layers / 本体分层

### TBox · 概念模式层
Class hierarchy, typed properties, relation signatures, domain/range, inverse relations, transitivity, disjoint classes, and axiom constraints.
类层级、类型化属性、关系签名、domain/range、逆关系、传递性、不相交类与公理约束。

### ABox · 实例数据层
Tool, agent, protocol, SDK, memory, permission, plugin, model-service, and integration instances, together with source traceability and typed relations.
工具、代理、协议、SDK、记忆、权限、插件、模型服务与集成实例，以及来源追溯和类型化关系。

## Repository contents / 仓库内容

| Path / 路径 | Description / 说明 |
| --- | --- |
| `tbox_definition.json` | Controlled TBox: classes, relation signatures, standard terms, validation rules / 受控 TBox：类、关系签名、标准术语与校验规则 |
| `claude_code_ontology.json` | Main ABox data: instances, relations, boundaries and synced TBox metadata / 正式 ABox 主数据：实例、关系、边界与同步后的 TBox 元数据 |
| `claude_code_relations.csv` | Instance relation table for spreadsheets or graph databases / 实例关系表，便于表格或图数据库导入 |
| `claude_code_boundaries.csv` | License, permission, network, and trademark boundary rules / 许可证、权限、网络与商标边界规则表 |
| `claude_code_ontology.ttl` | RDF/Turtle ontology serialization / RDF/Turtle 风格本体序列化 |
| `claude_code_formal_ontology.ttl` | Formal ontology Turtle export / 形式化本体 Turtle 导出 |
| `claude_code_ontology_pylode.ttl` | pyLODE documentation input / pyLODE 文档生成输入 |
| `validate_ontology.py` | TBox whitelist, relation endpoint, duplicate and source completeness validation / TBox 白名单、关系端点、重复关系与来源完整性校验 |
| `docs/ontology-governance.md` | TBox governance, naming rules, candidate lifecycle and anti-pollution rules / TBox 治理、命名规则、候选生命周期与防污染规则 |
| `candidates/` | Isolated external crawls, directories, aliases and unverified candidate records / 隔离的外部抓取、目录、别名与未核验候选记录 |
| `site/docs/` | MkDocs Wiki source documents and asset copies / MkDocs Wiki 源文档与资产副本 |
| `wiki-site/` | Built MkDocs Material static site / 已构建的 MkDocs Material 静态站点 |
| `screenshots/` | Acceptance screenshots for home, relation/boundary, and ontology documentation pages / 首页、关系边界页与本体文档页验收截图 |

## Documentation map / 文档入口

- [Ontology model · 本体模型与关系图谱](site/docs/ontology-model.md)
- [Instances, relations, and boundaries · 实例、关系与边界](site/docs/relations-boundaries.md)
- [Memory and context flow · 记忆与上下文流程](site/docs/memory-context.md)
- [Machine-readable exports · 机器可读导出文件](site/docs/exports.md)
- [Built Wiki site · 已构建 Wiki 站点](wiki-site/index.html)

## Technology stack / 技术栈

- **Ontology data / 本体数据**: JSON, CSV, Turtle with RDFLib
- **Ontology documentation / 本体文档**: pyLODE
- **Wiki site / Wiki 站点**: MkDocs Material
- **Planned validation / 规划中的校验**: Python rule closure, SPARQL queries, path/cycle detection, SHACL shape validation

## Contribution focus / 共建方向

Contributions can focus on:

1. Official public-document concepts for AI coding tools, agent runtimes, MCP services, and SDKs.
2. Missing or imprecise source-to-target relations between existing instances.
3. Boundary rules for licenses, permissions, network access, trademarks, and proprietary services.
4. Validation rules, SPARQL query examples, consistency checks, and source-URL completeness.
5. Documentation clarity, ecosystem directory entries, screenshots, Wiki polish, and reproducible build scripts.

中文共建方向：补充 AI 编程工具、代理运行时、MCP 服务与 SDK 的官方公开概念；补全实例间缺失或不精确的关系；完善许可证、权限、网络、商标与专有服务边界规则；补充校验规则、SPARQL 示例查询、一致性检查、来源 URL 完整性，以及文档和 Wiki 质量改进。

## Ecosystem expansion roadmap / 生态扩展路线

| Layer / 层级 | Current focus / 当前重点 | Next expansion / 下一步扩展 |
| --- | --- | --- |
| Agent runtime / 代理运行时 | Claude Code sessions, surfaces, permission modes | Other CLI/IDE agents, headless runtimes, subagents |
| Tool layer / 工具层 | Built-in tools, capabilities, channels | File, search, browser, terminal, database, API, review tools |
| Protocol layer / 协议层 | MCP, SDK, protocol entries | Tool-calling schemas, context protocols, permission negotiation |
| Memory layer / 记忆层 | Memory files, session context, reload concepts | Long-term memory, task history, context compaction and replay |
| Boundary layer / 边界层 | Permissions, security, license, trademark rules | Vendor-specific service terms, sandbox and network boundaries |
| Integration layer / 集成层 | CI integration, repository artifacts, Wiki exports | Query API, graph browsing, validation reports, contribution checks |

## Modeling boundaries / 建模边界

- Sources follow official public documentation and public changelog entries where available. Community reverse-engineering or third-party discussions record only the topic and credibility; internal source structure, unpublished algorithms, secret constants, and bypass steps are not included.
- 来源优先采用官方公开文档与公开 changelog；社区逆向或第三方讨论只记录主题与可信度，不收录内部源码结构、未公开算法、密钥常量或绕过步骤。
- Vendor CLI tools, bundled binaries, model weights, and model services remain proprietary. Public repositories and wrapper-layer SDK license status must be checked against their LICENSE; this repository does not imply the whole stack may be freely redistributed.
- 厂商 CLI 工具、捆绑二进制、模型权重与模型服务属于专有边界；公开仓库与包装层 SDK 的许可证状态需逐项核对 LICENSE，不能据此假定整个技术栈可自由再分发。
- Current exports contain factual instances and relations. Class hierarchy, property domain/range, inverse relations, transitivity, disjoint classes, and consistency checks are the formal constraint layer to be completed next.
- 当前导出包含事实实例与关系；类层级、属性 domain/range、逆关系、传递性、不相交类和一致性检查是后续需要补齐的形式化约束层。

## Sponsors and ecosystem partners / 赞助与生态合作

Independent sponsorship or ecosystem display slots can appear in the README, Wiki home, or ecosystem directory. Sponsorship does not control ontology entries, relation ranking, class definitions, or objective certification. Fact entries remain traceable to official sources and validation rules; sponsored placements must be clearly labeled.

独立赞助或生态展示位可放在 README、Wiki 首页或生态目录。赞助不控制本体条目、关系排序、类定义或客观认证；事实条目仍须来自可追溯官方来源并通过校验规则；赞助展示必须明确标注。

## Authors / 署名

- `yanghao1143` — Repository owner and requester / 仓库所有者与需求提出者
- Xiaodou (Doubao AI assistant) — Ontology structure review, concept and relation modeling, export documentation, and build-script collaboration / 小豆（豆包 AI 助手）：参与本体结构梳理、概念与关系建模、导出文档和构建脚本协作

## License / 许可证

The ontology modeling code, data organization, and repository exports are released under MIT License. Anthropic trademarks, documentation, proprietary binaries, model weights, and service terms are not covered by this grant. See [LICENSE](LICENSE).

本仓库中的本体建模代码、数据整理结构与导出文件采用 MIT License；Anthropic 商标、文档、专有二进制、模型权重与服务条款不在该授权范围内。详见 [LICENSE](LICENSE)。

## Appendix: Overseas Doubao / Dola download / 附录：海外版豆包 Dola 下载

The overseas version of Doubao is **Dola**. Use official store or website links only; avoid third-party APK mirrors.
豆包海外版名为 **Dola**。请只使用官方商店或官网链接，不要使用第三方 APK 镜像。

- Website / 官网：https://www.dola.com/download/mobile
- Google Play / 安卓商店：https://play.google.com/store/apps/details?id=com.larus.wolf
- Apple App Store / 苹果商店：https://apps.apple.com/app/dola-smart-ai-assistant/id6451431247

Availability depends on the device region and storefront. The domestic Chinese Doubao app and overseas Dola are separate products.
上架可用性取决于设备地区与商店页面；国内豆包 App 与海外 Dola 是两个独立产品。


## 零服务器查询部署方案

当前本体规模为千级实例与千级关系，优先采用 **静态 JSON + 浏览器/客户端查询**，不租用常驻后端、不部署模型、不需要 GPU。

### 公共渠道分工

| 渠道 | 可承担能力 | 边界 |
| --- | --- | --- |
| GitHub/GitLab 仓库 | 保存 TBox、ABox、规则、Reasoner 脚本、导出产物与版本历史 | 仓库本身不执行在线查询 |
| GitHub Pages / GitLab Pages | 托管 HTML、JSON、Turtle、CSV 和客户端 JS 查询界面 | 不支持服务端后端、常驻 SPARQL 服务或持久图数据库 |
| GitHub Actions / GitLab CI Runner | 短时运行校验、规则推理闭包、导出静态查询资产 | Runner VM 作业结束后销毁，不能保留常驻进程或公网入站服务 |
| Render 免费 Web Service | 原型演示用常驻 API；可从 Git 仓库部署 | 空闲休眠重启、无持久盘，不适合关键生产后端 |
| Cloudflare Workers 免费额度 | 轻量边缘 API，读取静态 JSON 做过滤和关系展开 | 每请求 10ms CPU、每日 10 万请求；不适合 Fuseki/JVM 常驻三元组服务 |
| Wikidata Query Service | 公开 SPARQL 查询 Wikimedia 自有数据集 | 不接受上传或托管本项目本体 |
| Zenodo | 版本快照、RDF/TTL/JSON 归档与 DOI 引用 | 提供静态归档，不提供实时在线查询服务 |

### 当前落地产物
- `reasoner/ontology_reasoner.py`：纯 Python 规则推理；类层级闭包、域值域检查、重复/悬空检查、规则推导关系、一致性报告。
- `reasoner_report.json`、`reasoner_derived_relations.json`：推理报告与推导边。
- `wiki-site/assets/ontology-query.json`：供客户端或后续轻量 API 读取的合并图谱。
- `deploy/static-api/README.md`：零常驻服务器查询方案说明。
- `deploy/fuseki/`：未来需要标准 SPARQL 常驻端点时的备用 Fuseki 配置；当前不在 Pages 或 CI Runner 内启动。

### 查询接口演进
1. **现阶段**：Pages 静态 JSON + 客户端 JS 按实体、类、关系过滤；后续程序可直接拉取 `ontology-query.json`。
2. **轻量后端原型**：若需要 HTTP API，可把同一 JSON 放到 Render 免费服务或 Cloudflare Worker；查询仍只读静态图谱，不接模型。
3. **标准 SPARQL 服务**：只有在线三元组查询成为刚需时，再部署 Fuseki；届时再选择 VM、容器平台或付费托管。
