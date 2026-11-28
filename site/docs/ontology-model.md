# Claude Code 本体模型、关系图谱与边界说明

> 目的：把 Claude Code 官方产品、SDK、MCP 协议与 SDK、CI Action、模型服务和安全边界建模为可查询本体；明确“谁实现谁、谁依赖谁、通过什么协议连通、界限在哪里”。

## 1. 本体顶层结构

| 类 ID | 类名 | 定义 |
| --- | --- | --- |
| Product | 产品/运行形态 | 面向用户交付的 Claude Code 交互界面或执行载体。 |
| AgentSDK | 代理 SDK | 把 Claude Code 的代理循环、工具、权限、会话等能力嵌入应用的开发库。 |
| ClientSDK | 模型 Client SDK | 直接调用 Claude API 的开发库；不自带完整代理 harness。 |
| Protocol | 协议/标准 | 客户端、服务端和外部工具之间交互的规范。 |
| SDKImplementation | 协议 SDK 实现 | 按协议规范提供客户端或服务端能力的编程语言实现。 |
| CIIntegration | CI/自动化集成 | 在代码托管平台或流水线中触发 Claude Code 代理完成任务的集成组件。 |
| Capability | 核心能力 | Claude Code 可执行的功能模块或行为。 |
| SecurityBoundary | 安全与许可边界 | 组件之间在权限、网络、文件系统、许可证和商标上的隔离或约束。 |
| ModelService | 模型与托管服务 | Claude 模型及由 Anthropic 或云厂商提供的模型调用通道。 |
| RepositoryArtifact | 仓库/分发制品 | 公开仓库、npm/PyPI 包、二进制或示例配置等可追溯制品。 |

## 2. 实例清单（组件 / 制品 / 能力 / 边界）

| ID | 类 | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- | --- |
| claude_code_cli | 产品/运行形态 | Claude Code CLI | proprietary-all-rights-reserved | 官方命令行代理编码工具，读取代码库、编辑文件、执行命令并协作 Git 工作流。 |
| claude_code_ide_extensions | 产品/运行形态 | Claude Code IDE / Desktop / Web Surfaces | proprietary-all-rights-reserved | 同一 Claude Code 引擎在 IDE、桌面应用、Web 和移动端呈现的交互界面。 |
| agent_sdk_python | 代理 SDK | Claude Agent SDK (Python wrapper) | mixed-source-verify-license | Python 包装层可按 MIT 评估；仓库捆绑或调用的 Claude Code 二进制仍为专有。 |
| agent_sdk_typescript | 代理 SDK | Claude Agent SDK (TypeScript) | proprietary-all-rights-reserved | TypeScript Agent SDK 受 Anthropic Commercial Terms 约束，保留权利。 |
| client_sdk_python_typescript | 模型 Client SDK | Anthropic Client SDK (Python / TypeScript) | open-source-verify-license-file | 直接访问 Claude API 的客户端库；工具循环通常由调用方自行实现。 |
| mcp_protocol | 协议/标准 | Model Context Protocol (MCP) | open-standard-license-transition | 标准化 AI 客户端与外部资源、工具、提示模板之间连接的开放协议。 |
| mcp_typescript_sdk | 协议 SDK 实现 | MCP TypeScript SDK | mixed-mit-apache-transition | 构建 MCP Server / Client 的 TS 实现，支持 stdio 与 Streamable HTTP。 |
| mcp_python_sdk | 协议 SDK 实现 | MCP Python SDK | mit | Python MCP Server / Client 实现，要求 Python ≥ 3.10。 |
| claude_code_action | CI/自动化集成 | anthropics/claude-code-action | mit-verify-repo-license | GitHub Actions 集成：响应 @claude、Issue/PR 自动化、定时维护与代码审查辅助。 |
| model_service_claude | 模型与托管服务 | Claude Model / Managed Model Channel | proprietary-model-weights-not-published | Claude 模型及 API / Bedrock / Vertex / Foundry 等模型调用通道；权重不公开。 |
| cap_codebase_understanding | 核心能力 | 代码库理解与搜索 |  | 通过代理式搜索理解项目结构、依赖和跨文件关系。 |
| cap_multi_file_editing | 核心能力 | 跨文件修改 |  | 按任务在多个文件中协调编辑，并结合测试/构建命令验证。 |
| cap_git_workflow | 核心能力 | Git 分支、提交与 PR 协作 |  | 支持分支、提交信息、Issue/PR 协作和流水线集成。 |
| cap_subagents | 核心能力 | 子代理编排 |  | 主代理拆分专项子任务，生成子代理并汇总结果。 |
| cap_mcp_tools | 核心能力 | MCP 外部工具与上下文接入 |  | 通过 MCP 连接数据源、工单、聊天工具和自定义内部工具。 |
| cap_skills_hooks_memory | 核心能力 | Skills、Hooks、Memory 与插件 |  | 项目指令、自动记忆、可复用命令、生命周期钩子和插件打包。 |
| boundary_license | 安全与许可边界 | 许可证与商用条款边界 |  | 区分 CLI 专有、SDK 包装层开源、模型服务专有；商用前核对 Commercial/Consumer Terms。 |
| boundary_permission_sandbox | 安全与许可边界 | 权限与沙箱边界 |  | 权限模式、审批闸门、Bash 沙箱、文件系统与网络隔离、工作目录边界。 |
| boundary_network | 安全与许可边界 | 网络与外部服务边界 |  | 模型 API、云厂商通道、MCP Server、CI Runner 之间的网络调用与身份授权。 |
| boundary_trademark | 安全与许可边界 | 商标与品牌边界 |  | 自有产品不得命名为 Claude Code；使用官方允许的 Powered by Claude 表述。 |
| repo_claude_code | 仓库/分发制品 | anthropics/claude-code public repository | public-repo-proprietary-license | 公开仓库承载 README、更新记录、插件/示例、脚本、devcontainer 和 Issue Tracker；不是完整 CLI 源码分发。 |
| npm_claude_code | 仓库/分发制品 | @anthropic-ai/claude-code npm package | proprietary-package-license-file | 官方 npm 分发包；许可证指向仓库 LICENSE，非 MIT/Apache/GPL。 |

## 3. 关系表：组件如何连通

| 源组件 | 关系 | 目标组件 | 连通通道 / 说明 |
| --- | --- | --- | --- |
| Claude Code CLI | 集成 | Claude Code IDE / Desktop / Web Surfaces | 同一引擎共享 CLAUDE.md、settings、MCP 配置 |
| Claude Code CLI | 依赖 | Claude Model / Managed Model Channel | 运行时调用 Claude 模型服务或云模型通道 |
| Claude Code CLI | 经由协议连通 | Model Context Protocol (MCP) | CLI 作为 MCP Client 连接外部工具/资源 |
| Claude Code CLI | 暴露能力 | 代码库理解与搜索 | 代码库结构与依赖理解 |
| Claude Code CLI | 暴露能力 | 跨文件修改 | 跨文件协调编辑 |
| Claude Code CLI | 暴露能力 | Git 分支、提交与 PR 协作 | Git/Issue/PR 协作 |
| Claude Code CLI | 暴露能力 | 子代理编排 | 子代理拆分与汇总 |
| Claude Code CLI | 暴露能力 | MCP 外部工具与上下文接入 | 外部上下文和工具接入 |
| Claude Code CLI | 暴露能力 | Skills、Hooks、Memory 与插件 | Skills/Hooks/Memory/插件 |
| Claude Code CLI | 受边界约束 | 权限与沙箱边界 | 权限审批、沙箱、目录与网络边界 |
| Claude Code CLI | 受边界约束 | 许可证与商用条款边界 | 专有 CLI，保留权利，受服务条款约束 |
| Claude Code CLI | 受边界约束 | 商标与品牌边界 | 产品命名与品牌限制 |
| Claude Code CLI | 捆绑 | anthropics/claude-code public repository | 公开仓库作为文档/Issue/示例载体；不等同源码开放 |
| @anthropic-ai/claude-code npm package | 捆绑 | Claude Code CLI | npm 包包装 CLI 或平台二进制 |
| Claude Agent SDK (Python wrapper) | 实现 | Claude Code CLI | SDK 复用 CLI 的代理循环、工具、权限和会话能力 |
| Claude Agent SDK (Python wrapper) | 捆绑 | Claude Code CLI | Python 包装层调用或捆绑专有 CLI 二进制 |
| Claude Agent SDK (Python wrapper) | 依赖 | Claude Model / Managed Model Channel | 代理执行需要模型服务 |
| Claude Agent SDK (Python wrapper) | 经由协议连通 | Model Context Protocol (MCP) | SDK 代理可通过 MCP 接入外部工具 |
| Claude Agent SDK (Python wrapper) | 受边界约束 | 许可证与商用条款边界 | MIT 仅限包装代码；二进制/模型/商标不在 MIT 范围内 |
| Claude Agent SDK (TypeScript) | 实现 | Claude Code CLI | TS SDK 提供同类代理编排能力 |
| Claude Agent SDK (TypeScript) | 捆绑 | Claude Code CLI | TS SDK 运行依赖专有 CLI 能力/二进制 |
| Claude Agent SDK (TypeScript) | 依赖 | Claude Model / Managed Model Channel | 代理执行需要模型服务 |
| Claude Agent SDK (TypeScript) | 经由协议连通 | Model Context Protocol (MCP) | SDK 代理可通过 MCP 接入外部工具 |
| Claude Agent SDK (TypeScript) | 受边界约束 | 许可证与商用条款边界 | 保留权利，受 Commercial Terms 约束 |
| Anthropic Client SDK (Python / TypeScript) | 依赖 | Claude Model / Managed Model Channel | Client SDK 直接调用 Claude API |
| Anthropic Client SDK (Python / TypeScript) | 经由协议连通 | Claude Model / Managed Model Channel | HTTP/API 调用模型端点 |
| Anthropic Client SDK (Python / TypeScript) | 受边界约束 | 许可证与商用条款边界 | 许可证以对应 Client SDK 仓库 LICENSE 为准 |
| MCP TypeScript SDK | 实现 | Model Context Protocol (MCP) | TypeScript 协议实现 |
| MCP Python SDK | 实现 | Model Context Protocol (MCP) | Python 协议实现 |
| Claude Code CLI | 集成 | MCP TypeScript SDK | TS 生态中通过 MCP SDK 对接工具服务 |
| Claude Code CLI | 集成 | MCP Python SDK | Python 生态中通过 MCP SDK 对接工具服务 |
| Claude Agent SDK (Python wrapper) | 集成 | MCP Python SDK | Python Agent SDK 与 Python MCP SDK 协同 |
| Claude Agent SDK (TypeScript) | 集成 | MCP TypeScript SDK | TS Agent SDK 与 TS MCP SDK 协同 |
| anthropics/claude-code-action | 委派 | Claude Code CLI | Action 在 Runner 上驱动 Claude Code CLI/代理执行任务 |
| anthropics/claude-code-action | 依赖 | Claude Model / Managed Model Channel | 流水线中调用 Anthropic 或云厂商模型通道 |
| anthropics/claude-code-action | 经由协议连通 | Model Context Protocol (MCP) | 代理任务可通过 MCP 接入外部工具 |
| anthropics/claude-code-action | 受边界约束 | 权限与沙箱边界 | GitHub 仓库权限、触发用户身份、机器人限制 |
| anthropics/claude-code-action | 受边界约束 | 网络与外部服务边界 | Runner 到 API / 云厂商端点的网络与身份联邦 |
| anthropics/claude-code-action | 集成 | anthropics/claude-code public repository | 官方仓库提供示例、文档和配置参考 |
| 许可证与商用条款边界 | 受边界约束 | 商标与品牌边界 | 许可证边界与品牌边界共同约束产品集成方式 |
| 权限与沙箱边界 | 受边界约束 | 网络与外部服务边界 | 本地/CI 权限闸门限制网络访问范围 |

## 4. 边界情况：隔离点、许可证与风险

| 边界 ID | 边界名称 | 左侧 | 右侧 | 规则 | 风险 |
| --- | --- | --- | --- | --- | --- |
| B01 | CLI 源码与二进制边界 | anthropics/claude-code 公开仓库、npm 包装层 | Claude Code CLI 编译二进制 / 专有运行逻辑 | 公开仓库可读、可提 Issue；不能假定获得 Fork、修改、再分发权利。 | 把公开仓库误判为开源源码；复制历史泄露片段到自有项目。 |
| B02 | Agent SDK 包装层与专有二进制边界 | Python/TypeScript Agent SDK 仓库包装代码 | Claude Code CLI 二进制、模型服务、Anthropic 商标 | SDK 包装层许可证不得自动扩展到捆绑二进制、模型服务和品牌元素。 | 将 MIT 包装层许可误认为整个 Agent 栈可自由商用和再分发。 |
| B03 | Agent SDK 与 Client SDK 边界 | Agent SDK：代理循环、工具、权限、会话、子代理、MCP | Client SDK：直接 Claude API 访问；工具循环由调用方实现 | 选择架构时不能用 Client SDK 替代完整 Agent harness。 | 低估代理编排、上下文管理和权限闸门的自研成本。 |
| B04 | MCP 客户端与外部工具边界 | Claude Code / Agent SDK 作为 MCP Client | MCP Server、外部数据源、内部工单或自定义工具 | 通过 Resources/Tools/Prompts 等标准对象交换上下文与动作；权限和敏感数据由双方策略控制。 | 过度授权 MCP Server 访问仓库密钥、用户隐私或生产系统。 |
| B05 | CI Runner 与模型服务边界 | GitHub Runner / 自托管 Runner、仓库权限、触发用户身份 | Anthropic API、Bedrock、Vertex AI、Foundry 模型端点 | 按最小权限授予仓库读写；API Key/OAuth/身份联邦按所选认证方式保管；限制机器人触发循环。 | 泄漏静态密钥；机器人循环触发；CI 任务越权改代码或评论。 |
| B06 | 模型权重与可自托管边界 | Claude Code CLI、SDK、Action、MCP 等应用层组件 | Claude 模型权重与托管模型服务 | 模型权重未公开；Claude Code 不能脱离模型 API 或合规模型通道完全自托管。 | 规划纯本地离线部署时忽略模型授权和网络依赖。 |
| B07 | 许可证过渡边界（MCP） | 历史 MIT 代码与旧 SDK 版本 | 新 Apache-2.0 代码、规范贡献、CC-BY-4.0 文档 | 未取得再许可同意的旧代码仍保留 MIT；新增贡献按项目 LICENSE 过渡规则处理。 | 混用许可证导致依赖审计错误或再分发不合规。 |

## 5. 核心连通链路（可读路径）

- Claude Code CLI → 调用 → Claude 模型服务 / Bedrock / Vertex / Foundry
- CLI / Agent SDK → 经由 → MCP 协议 → 连接 MCP Server、外部数据源和内部工具
- Agent SDK → 复用 → CLI 代理循环、工具、权限、会话、子代理、MCP、Skills/Hooks/Memory/插件
- GitHub Action → 在 Runner 上委派 → CLI 代理 → 处理 Issue/PR 评论、定时维护、代码审查辅助
- Client SDK → 直接访问 → Claude API → 不自带完整 Agent harness，工具循环需自研

## 6. 许可证核查口径（必须逐项落到仓库 LICENSE）

1. **Claude Code CLI / 客户端界面**：专有、保留全部权利；公开仓库不等于开源源码。
2. **Agent SDK Python**：包装源码可按 MIT 评估；捆绑/调用的 CLI 二进制和模型服务仍专有。
3. **Agent SDK TypeScript**：保留权利，受 Anthropic Commercial Terms 约束。
4. **Client SDK**：直接访问 Claude API；许可证以各自官方仓库 LICENSE 为准，不要与 Agent SDK 混同。
5. **MCP 协议与 SDK**：开放标准；许可证处于 MIT → Apache-2.0 过渡，旧代码、新代码、文档分别核对。
6. **GitHub Action**：第三方索引标注 MIT；落地前必须打开仓库 LICENSE 复核，并检查 Action 捆绑的 CLI 条款。

## 7. 导出文件

| 文件 | 用途 |
| --- | --- |
| `claude_code_ontology.json` | 机器可读本体：类、实例、属性、关系、边界 |
| `claude_code_relations.csv` | 组件关系表，可导入表格 / 图数据库 |
| `claude_code_boundaries.csv` | 边界规则、左右两侧与风险清单 |
| `claude_code_ontology.ttl` | Turtle/RDF 风格本体序列化，可供知识图谱工具读取 |

## 8. 可继续扩展的本体维度

- **版本维度**：CLI、Agent SDK、MCP SDK、Action 的版本号、发布日期、变更日志、兼容性。
- **工具调用维度**：Read/Write/Edit/Bash/Web Search、Hooks、Subagent、MCP Tool、权限闸门。
- **部署维度**：本地终端、IDE、桌面、Web、CI Runner、云模型通道；网络入站/出站与身份认证。
- **Rust/TS/React 对标维度**：若用于自研平台，可增加“模型无关开源编码代理”对照类，与 Claude Code 专有边界分开建模。