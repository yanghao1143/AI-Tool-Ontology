# Claude Code Ontology

English: A queryable ontology built from Claude Code's official public documentation and changelog. It models products, SDKs, protocols, tools, Hooks, memory mechanisms, sessions, permission boundaries, TBox classes/properties/constraints, and ABox instances/relations/boundaries, with CSV, Turtle, pyLODE HTML, and MkDocs Wiki exports.

中文：基于 Claude Code 官方公开文档与 changelog 构建的可查询本体。覆盖产品、SDK、协议、工具、Hooks、记忆机制、会话、权限边界，以及 TBox 类/属性/约束和 ABox 实例/关系/边界，并导出 CSV、Turtle、pyLODE HTML 与 MkDocs Wiki 静态站点。

## Authors / 署名

- `yanghao1143` — Repository owner and requester / 仓库所有者与需求提出者
- Xiaodou (Doubao AI assistant) — Ontology structure review, concept and relation modeling, export documentation, and build-script collaboration / 小豆（豆包 AI 助手）：参与本体结构梳理、概念与关系建模、导出文档和构建脚本协作

## Xiaodou capabilities represented in this repository / 本仓库体现的小豆能力

- Ontology concept extraction and TBox/ABox organization / 本体概念抽取与 TBox/ABox 分层整理
- Relation modeling, source traceability, and boundary classification / 关系建模、来源追溯与边界分类
- JSON, CSV, Turtle, pyLODE HTML, and MkDocs Wiki export / JSON、CSV、Turtle、pyLODE HTML 与 MkDocs Wiki 导出
- Documentation summarization, structured comparison, and report drafting / 文档摘要、结构化对比与报告撰写
- Coding assistance, review checklist preparation, and data-export validation / 编码辅助、审查清单准备与数据导出校验
- Scheduled incremental updates and query/coverage planning / 定时增量更新与查询覆盖规划

General assistant capabilities include writing and polishing, translation, document and webpage summarization, Q&A and reasoning, coding help, study/work planning, voice interaction, and multimodal image support.
通用助手能力包括写作润色、翻译、文档与网页摘要、问答推理、编码辅助、学习与工作规划、语音交互，以及多模态图片支持。

## Repository contents / 仓库内容

| Path / 路径 | Description / 说明 |
| --- | --- |
| `claude_code_ontology.json` | Main ontology data: class metadata, instances, relations, boundaries / 本体主数据：类元数据、实例、关系、边界 |
| `claude_code_relations.csv` | Instance relation table for spreadsheets or graph databases / 实例关系表，便于表格或图数据库导入 |
| `claude_code_boundaries.csv` | License, permission, network, and trademark boundary rules / 许可证、权限、网络与商标边界规则表 |
| `claude_code_ontology.ttl` | RDF/Turtle ontology serialization / RDF/Turtle 风格本体序列化 |
| `claude_code_formal_ontology.ttl` | Formal ontology Turtle export / 形式化本体 Turtle 导出 |
| `claude_code_ontology_pylode.ttl` | pyLODE documentation input / pyLODE 文档生成输入 |
| `build_claude_code_ontology.py` | Ontology merge, export, and static-documentation build script / 本体合并、导出与静态文档构建脚本 |
| `site/docs/` | MkDocs Wiki source documents and asset copies / MkDocs Wiki 源文档与资产副本 |
| `wiki-site/` | Built MkDocs Material static site / 已构建的 MkDocs Material 静态站点 |
| `screenshots/` | Acceptance screenshots for home, relation/boundary, and ontology documentation pages / 首页、关系边界页与本体文档页验收截图 |

## Modeling boundaries / 建模边界

- Sources follow Anthropic official public documentation and public changelog entries. Community reverse-engineering or third-party discussions record only the topic and credibility; internal source structure, unpublished algorithms, secret constants, and bypass steps are not included.
- 来源以 Anthropic 官方公开文档与公开 changelog 为准；社区逆向或第三方讨论只记录主题与可信度，不收录内部源码结构、未公开算法、密钥常量或绕过步骤。
- The Claude Code CLI, bundled binaries, and model services remain proprietary. Public repositories and wrapper-layer SDK license status must be checked against their LICENSE; this repository does not imply the whole stack may be freely redistributed.
- Claude Code CLI、捆绑二进制与模型服务属于专有边界；公开仓库与包装层 SDK 的许可证状态需逐项核对 LICENSE，不能据此假定整个技术栈可自由再分发。
- Current exports contain factual instances and relations. Class hierarchy, property domain/range, inverse relations, transitivity, disjoint classes, and consistency checks are the formal constraint layer to be completed next.
- 当前导出包含事实实例与关系；类层级、属性 domain/range、逆关系、传递性、不相交类和一致性检查是后续需要补齐的形式化约束层。

## Overseas Doubao / Dola download / 海外版豆包 Dola 下载

The overseas version of Doubao is **Dola**. Use official store or website links only; avoid third-party APK mirrors.
豆包海外版名为 **Dola**。请只使用官方商店或官网链接，不要使用第三方 APK 镜像。

- Website / 官网：https://www.dola.com/download/mobile
- Google Play / 安卓商店：https://play.google.com/store/apps/details?id=com.larus.wolf
- Apple App Store / 苹果商店：https://apps.apple.com/app/dola-smart-ai-assistant/id6451431247

Availability depends on the device region and storefront. The domestic Chinese Doubao app and overseas Dola are separate products.
上架可用性取决于设备地区与商店页面；国内豆包 App 与海外 Dola 是两个独立产品。

## Technology stack / 技术栈

- Ontology data: JSON / CSV / Turtle (RDFLib) / 本体数据：JSON / CSV / Turtle（RDFLib）
- Ontology documentation: pyLODE / 本体文档：pyLODE
- Wiki: MkDocs Material / Wiki：MkDocs Material
- Planned reasoning and validation: Python rule closure, SPARQL queries, path/cycle detection, and SHACL shape validation / 后续推理与校验：Python 规则闭包、SPARQL 查询、路径/环检测与 SHACL 形状校验

## License / 许可证

The ontology modeling code, data organization, and repository exports are released under MIT License. Anthropic trademarks, documentation, proprietary binaries, model weights, and service terms are not covered by this grant. See [LICENSE](LICENSE).
本仓库中的本体建模代码、数据整理结构与导出文件采用 MIT License；Anthropic 商标、文档、专有二进制、模型权重与服务条款不在该授权范围内。详见 [LICENSE](LICENSE)。
