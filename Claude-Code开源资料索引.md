# Claude Code 开源资料索引（截至 2026-11-28）

## 0. 一句话结论

**Claude Code 本体不是开源软件。** 官方 GitHub 仓库公开可见，主要用于文档、Issue、示例插件和 CI 配置；CLI 本体以编译产物/二进制方式分发，许可证保留全部权利，使用受 Anthropic 服务条款约束。

真正可纳入开源资产盘点的，是围绕 Claude Code 的 SDK、MCP 协议与 SDK、GitHub Action、官方 API SDK、插件/技能示例等周边组件；每个组件必须单独核对仓库 LICENSE。

## 1. 官方主体与许可证边界

| 对象 | 状态 | 许可证 / 权利边界 | 说明 |
| --- | --- | --- | --- |
| Claude Code CLI / 桌面 / IDE / Web 客户端 | 闭源专有 | 保留全部权利；受 Anthropic Commercial / Consumer Terms 约束 | 可安装使用、反馈问题；不能自由 Fork、修改、再分发 |
| 官方公开仓库 `anthropics/claude-code` | 公开仓库，不等于开源 | LICENSE 为 “© Anthropic PBC. All rights reserved.”；使用受 Commercial Terms | 存放 README、更新记录、插件/示例、脚本、devcontainer、Issue Tracker |
| npm 包 `@anthropic-ai/claude-code` | 官方分发包 | License 字段指向仓库 LICENSE；非 MIT/Apache/GPL | 包内通常为包装层加平台二进制，不是完整可读 TS 源码 |
| Claude 模型权重 | 闭源 | 未公开权重，托管 API 调用 | Claude Code 不能脱离模型服务完全自托管 |

### 容易误判的点

- **公开可见 ≠ 开源**：GitHub 页面、Stars、Fork 按钮不授予源码修改和再分发权利。
- **源码可见 ≠ 获得授权**：历史上曾有打包问题导致源码映射暴露；看到代码不代表可以复制、改造或并入自有项目。
- **SDK 分层判断**：Agent SDK、Client SDK、MCP SDK、Action 分别属于不同许可证，不能把 Claude Code 本体的专有状态套到所有周边组件上。
- **二进制约束**：即便 Python/TypeScript SDK 的包装层有开源许可，其调用或捆绑的 Claude Code 二进制仍受专有条款约束。

## 2. 官方文档入口

| 主题 | 资料价值 | 入口 |
| --- | --- | --- |
| 产品总览：代码库理解、多文件编辑、命令执行、Git 工作流、MCP、Skills、Hooks、子代理、Agent SDK、CLI 自动化 | 建立 Claude Code 能力地图 | https://code.claude.com/docs/en |
| Agent SDK 总览：Python/TypeScript 库、内置工具、权限、会话、Hooks、子代理、MCP、Skills/Commands/Memory、插件 | 判断能否把 Claude Code 能力嵌入自有应用 | https://code.claude.com/docs/en/agent-sdk |
| GitHub Actions：在 PR/Issue 评论中触发 Claude，自动改代码、提交、评论；支持 API Key、OAuth、Bedrock、Vertex、Foundry | CI/CD 集成与自动化盘点 | https://code.claude.com/docs/en/github-actions |
| npm 官方包：安装方式、版本、仓库链接、许可证字段 | 核对分发渠道和版本 | https://www.npmjs.com/package/@anthropic-ai/claude-code |
| Anthropic 产品页：支持平台、模型、安全权限、任务类型 | 产品定位与适用边界 | https://www.anthropic.com/claude-code |

## 3. 周边开源 / 公开组件盘点

> 下列条目按“组件—语言/运行时—许可证风险—用途—注意事项”整理。许可证以仓库根目录 LICENSE 为准；文档仓库、示例代码、依赖包可能另有单独许可。

### 3.1 Claude Agent SDK（原 Claude Code SDK）

| 子组件 | 开放状态 | 许可证要点 | 用途 | 边界 |
| --- | --- | --- | --- | --- |
| Python Agent SDK 包装层 | 仓库源码可按 MIT 评估（需核对当前 LICENSE） | MIT 覆盖 Python 包装代码；捆绑/调用的 Claude Code 二进制仍为专有 | 在 Python 应用中复用代理循环、工具、权限、会话、Hooks、子代理、MCP | 不能把 MIT 扩展到模型服务、CLI 二进制和 Anthropic 商标 |
| TypeScript Agent SDK | 非开源保留权利模式 | 与 Claude Code 同类的 All Rights Reserved + Commercial Terms | 在 Node/TS 应用中编排代理能力 | 商用前必须阅读官方 Commercial Terms 和品牌限制 |
| CLI 子进程调用方式 | 文档化集成方式 | 受 CLI 条款约束 | 非 Python/TS 语言通过 `claude -p --output-format json` 驱动无头任务 | 不是 REST 托管端点；需本机或受控环境运行 CLI |

官方 SDK 能力清单（来自 Agent SDK 文档）：内置文件读写/编辑、命令执行、Web 搜索；Hooks；子代理；MCP；权限控制；会话续接；Skills、Commands、Memory；插件。

### 3.2 Model Context Protocol（MCP）与官方 SDK

| 组件 | 许可证状态 | 用途 | 备注 |
| --- | --- | --- | --- |
| MCP 规范与协议生态 | 开源标准；许可从 MIT 向 Apache-2.0 过渡，新代码/规范贡献按 Apache-2.0；未取得再许可同意的旧代码仍为 MIT | 让 AI 客户端以标准方式连接外部资源、工具和提示模板 | 文档（规范除外）可按 CC-BY-4.0 核对 |
| TypeScript MCP SDK | v1.x npm 包标注 MIT；仓库 LICENSE 同时说明 Apache/MIT 过渡状态 | 构建 MCP Server / Client；支持 stdio、Streamable HTTP、兼容旧 SSE | v2 拆分为独立 server/client 包；老项目只维护 v1 安全修复 |
| Python MCP SDK | PyPI 标注 MIT，要求 Python ≥ 3.10 | 构建 MCP Server / Client；资源、工具、提示模板、采样、roots 等能力 | 生产部署前核对依赖传递许可 |

### 3.3 Claude Code GitHub Action

| 项目 | 许可证 | 用途 | 关键配置面 |
| --- | --- | --- | --- |
| `anthropics/claude-code-action` | 第三方索引标注 MIT；必须以仓库 LICENSE 文件复核 | 在 GitHub Actions 中响应 `@claude`、Issue/PR 自动化、定时维护任务、代码审查辅助 | API Key / OAuth Token；Bedrock / Vertex / Foundry；触发短语；`prompt`；`claude_args`；权限与机器人触发限制 |

Action 边界：运行在自己的 GitHub Runner；模型调用走所选 Anthropic 或云厂商通道；仓库权限需要 Contents、Issues、Pull Requests 等读写授权。

### 3.4 Anthropic 官方 API Client SDK

| SDK | 开放状态 | 用途 | 注意事项 |
| --- | --- | --- | --- |
| Python / TypeScript Client SDK | 官方 API SDK；不同资料对许可证标注为 MIT 或 Apache-2.0，必须以当前仓库 LICENSE 复核 | 直接调用 Claude API；自行实现工具循环或使用官方工具运行器 | Client SDK ≠ Agent SDK；不自带 Claude Code 的完整代理 harness |
| Bedrock / Vertex / Foundry / AWS 等集成 SDK | 平台适配包 | 在云厂商托管模型环境中接入 Claude | 分别核对各自仓库许可证和云服务条款 |

## 4. Claude Code 功能资料分类（用于后续二次整理）

### 4.1 安装与运行面

- 终端 CLI；VS Code 扩展；JetBrains IDE 插件；桌面应用；Web；移动端；CI/CD。
- 安装渠道：官方原生安装脚本、Homebrew/包管理器；npm 包为兼容/历史渠道。
- 运行平台：macOS、Linux、Windows。

### 4.2 核心代理能力

- 代码库搜索与结构理解；跨文件修改；测试与构建命令执行；Git 分支、提交、PR 协作。
- 子代理拆分专项任务；主代理协调并合并结果。
- MCP 接入外部数据源、工单、Slack、Google Drive、内部工具等。
- 项目指令 `CLAUDE.md`；自动记忆；Skills；自定义命令；Hooks；插件打包。

### 4.3 权限与安全模型

- 权限模式区分只读、编辑/命令/网络调用审批；自动模式由分类系统路由动作。
- Bash 沙箱、文件系统与网络隔离、工作目录边界。
- 仓库权限最小化；机器人触发、非写权限用户、定时任务需额外规则。
- 安全文档、信任中心和漏洞报告渠道应在正式商用前单独复核。

### 4.4 自动化集成

- CLI 无头模式：子进程、JSON 输出、CI 流水线串联。
- Agent SDK：把代理能力嵌入自有 Python/TS 应用。
- GitHub Action：PR/Issue 评论触发、定时维护、自动修复与文档同步。
- 云模型通道：Bedrock、Vertex AI、Foundry；OIDC 身份联邦可避免静态 API Key。

## 5. 商业 / 法务使用核查清单

1. 确认使用对象：CLI 本体、Agent SDK、Client SDK、MCP SDK、Action、插件示例。
2. 打开对应仓库根目录 LICENSE，区分源码许可、二进制许可、文档许可和第三方依赖许可。
3. 核对 Anthropic Commercial Terms（Team/Enterprise/API）或 Consumer Terms（Free/Pro/Max/Ultra）。
4. 商标检查：不得把自有产品命名为 “Claude Code”；可使用 “Powered by Claude” 等官方允许表述。
5. 嵌入面向终端用户的产品时，确认 CLI 二进制是否允许原样使用、是否要求每个用户独立登录或使用自身 API Key。
6. 引用示例代码前核对样例许可证；不要从历史泄露源码直接复制片段。
7. CI/CD、云厂商身份联邦、密钥保管和最小权限，单独纳入安全评审。

## 6. 建议下一步整理方向

- **仓库级清单**：逐项记录官方/周边仓库 URL、默认分支、主要语言、LICENSE 文件、包管理器、README 链接、最近发布版本。
- **许可矩阵**：按 CLI 二进制、Python SDK、TS SDK、Client SDK、MCP TS/Python、Action、插件示例拆分开源权利。
- **架构参考**：代理循环、工具调用、上下文管理、权限闸门、MCP 接入、子代理编排、Hooks/Skills/Commands。
- **替代方案对照**：若目标是 Rust/TS/React 技术栈中的自托管编码代理，可单独盘点模型无关的开源 CLI / IDE Agent，并与 Claude Code 的专有边界区分。

## 7. 本次资料来源

- Claude Code 官方文档总览：https://code.claude.com/docs/en
- Agent SDK 官方文档：https://code.claude.com/docs/en/agent-sdk
- Claude Code GitHub Actions 文档：https://code.claude.com/docs/en/github-actions
- npm `@anthropic-ai/claude-code`：https://www.npmjs.com/package/@anthropic-ai/claude-code
- Anthropic Claude Code 产品页：https://www.anthropic.com/claude-code
- MCP TypeScript SDK npm：https://www.npmjs.com/package/@modelcontextprotocol/sdk
- MCP Python SDK PyPI：https://pypi.org/project/mcp/1.7.0/
- Claude Code Action 索引：https://context7.com/anthropics/claude-code-action
