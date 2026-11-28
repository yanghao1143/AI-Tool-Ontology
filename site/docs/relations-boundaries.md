# 实例、关系与边界

本体当前规模：**26** 个类、**2426** 个实例、**4372** 条关系、**9** 条边界规则。

> TBox：类层次、对象属性、数据属性与公理；ABox：实例类型、实例间关系与边界条目。关系可沿 source → relation → target 查询，instance_of 边用于从类检索全部实例。社区逆向来源条目以 unverified-community-source 标记，仅记主题与可信度，不收录内部实现细节。

## 产品/运行形态

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| claude_code_cli | Claude Code CLI | proprietary-all-rights-reserved | 官方命令行代理编码工具，读取代码库、编辑文件、执行命令并协作 Git 工作流。 |
| claude_code_ide_extensions | Claude Code IDE / Desktop / Web Surfaces | proprietary-all-rights-reserved | 同一 Claude Code 引擎在 IDE、桌面应用、Web 和移动端呈现的交互界面。 |
| chan_remote_control | Remote Control 跨设备会话遥控 | proprietary-all-rights-reserved | 手机或浏览器连接会话，跟随分支切换；会话不绑定单一运行形态 |
| chan_dispatch | Dispatch 任务派发通道 | proprietary-all-rights-reserved | 从手机派发任务并在桌面应用打开对应会话 |
| chan_channels | Channels 事件接入通道 | proprietary-all-rights-reserved | Telegram/Discord/iMessage/Webhook 等外部事件推入会话 |
| managed_agents | Managed Agents 托管代理 | proprietary-model-weights-not-published | Anthropic 托管的代理 harness，运行代理循环；会话位于 Anthropic 托管云沙箱或自托管沙箱；可经语言 SDK、ant CLI 或 REST API 调用。 |
| community_reimpl | 社区第三方重实现项目（非 Anthropic 官方） | third-party-open-source | 泄露事件后出现的第三方 Python/Rust 复刻与逆向工具；与官方 CLI/SDK 无授权关系；许可证以各项目仓库为准 |
| team_split_pane_mode | Agent Teams 分屏面板模式（tmux / iTerm2） | official-public-document-entry | 队友可在独立分屏面板展示；分屏模式需要 tmux 或 iTerm2 CLI/Python API 环境，默认 in-process 模式不依赖分屏终端。 |
| sdk_comparison_cli_client_managed | Agent SDK / CLI / Client SDK / Managed Agents 选型比较 | official-document-derived-entry | 官方概览按运行者、内置能力与接入方式区分 Agent SDK、CLI、Client SDK 与 Managed Agents；Agent SDK 在自有进程内运行 Claude Code 二进制；其他语言驱动同一 agent loop 可经 CLI 子进程 -p 与 JSON 输出衔接。 |
| doc_team_teammate_early_stop_recovery | 队友遇错提前停止的恢复与替换边界 | proprietary-all-rights-reserved | 队友遇到错误后可能停止而不是自动恢复；可在代理面板查看输出后追加指令，或派生替换队友继续工作；进程内等待重试的队友收到消息会立即重试。 |
| doc_desktop_platform_installers | Claude Desktop 平台安装包：macOS / Windows / Linux beta | proprietary-all-rights-reserved | 官方 Desktop 下载条目覆盖 macOS Universal（Intel 与 Apple Silicon）、Windows x64、Windows ARM64 安装器，以及 Linux beta 的 apt/.deb 包；安装包分发条款不等同于开源许可。 |
| entry_2_1_321_remote_control_settings_file_argument | claude remote-control --settings：为启动的每个会话应用设置文件 | official-document-derived-entry | claude remote-control 支持 --settings <file>；该设置文件应用到其启动的每个会话。文件变更后，在重启 remote-control 之前不会启动新会话。 |
| doc_managed_agents_runner_ownership_boundary | Managed Agents 运行主体与内置能力选型边界 | official-public-docs-derived | Agent SDK、CLI、Client SDK 与 Managed Agents 的区别在于谁运行代理、内置哪些能力以及接入方式；Managed Agents 表示由托管侧运行代理，与进程内嵌入应用的 SDK 形态区分。 |
| doc_deployment_claude_for_teams | Claude for Teams: self-service team deployment with collaboration, SSO, billing and server-managed settings | official-public-docs-derived | Official deployment option: Claude for Teams is self-service and targets smaller teams that start quickly. Members share one subscription for Claude Code and Claude on the web, centralized billing and no infrastructure setup; the option includes collaboration features, admin tools, SSO, billing management and server-managed settings for organization-wide Claude Code configuration. This records the public product deployment boundary; it does not expose internal account provisioning, billing internals or SSO implementation. |
| doc_deployment_claude_for_enterprise | Claude for Enterprise: domain capture, role-based permissions and compliance API access | official-public-docs-derived | Official deployment option: Claude for Enterprise targets larger organizations and extends the Teams-style organization offering with domain capture, role-based permissions and compliance API access. The entry records these public administrative and compliance boundaries; permission enforcement, directory sync and API internals are not modeled beyond what the public deployment comparison states. |
| doc_deployment_anthropic_console | Anthropic Console deployment: individual-developer PAYG option with Console sign-in or API key | official-public-docs-derived | Official deployment comparison row: Anthropic Console is the individual-developer pay-as-you-go option. Authentication can use an API key or a Console sign-in without an API key; cost tracking uses the usage dashboard. This entry separates Console access from Teams/Enterprise organization administration and cloud-provider deployment rows; it does not infer SSO or enterprise policy management for this option. |

## 代理 SDK

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| agent_sdk_python | Claude Agent SDK (Python wrapper) | mixed-source-verify-license | Python 包装层可按 MIT 评估；仓库捆绑或调用的 Claude Code 二进制仍为专有。 |
| agent_sdk_typescript | Claude Agent SDK (TypeScript) | proprietary-all-rights-reserved | TypeScript Agent SDK 受 Anthropic Commercial Terms 约束，保留权利。 |
| sdk_cap_builtin_tools | SDK 内置工具能力 | mixed-source-verify-license | Agent SDK 向嵌入应用暴露 Read/Write/Edit/Bash/Web 等内置工具；与 CLI 同一套工具集 |
| sdk_cap_hooks | SDK Hooks 生命周期钩子 | mixed-source-verify-license | 应用可在代理生命周期关键节点挂载自定义代码；SDK 内 Hooks 配置与 CLI 同源 |
| sdk_cap_subagents | SDK 子代理派生能力 | mixed-source-verify-license | SDK 内可派生专用子代理处理聚焦子任务；子代理定义与作用域规则同 CLI |
| sdk_cap_permissions | SDK 权限控制能力 | mixed-source-verify-license | SDK 控制哪些工具自动运行、哪些需审批；权限规则可在嵌入应用中配置 |
| sdk_cap_sessions | SDK 会话持久与恢复能力 | mixed-source-verify-license | SDK 会话可跨多次调用保持上下文，支持后续 resume 或 fork；会话存储可外接 |
| sdk_cap_skills_memory | SDK 技能/命令/记忆自动加载 | mixed-source-verify-license | Skills、commands、memory 从项目 .claude/ 与用户 ~/.claude/ 自动加载，行为与 CLI 一致 |
| sdk_cap_plugins | SDK 插件打包加载能力 | mixed-source-verify-license | 插件打包 skills、agents、hooks、MCP server；可按本地路径在 SDK 中加载 |
| sdk_stream_response | SDK 实时流式响应接口 | capability-derived | 应用可实时接收代理消息流；对应 SDK Input/Output 章节的 stream responses |
| sdk_structured_output | SDK 结构化输出接口 | capability-derived | 代理结果以结构化形式返回应用；对应 Get structured output from agents 章节 |
| sdk_external_tools_mcp | SDK 外接 MCP 工具能力 | mixed-source-verify-license | 应用经 MCP 连接外部工具与数据源；工具搜索可扩展到大量工具场景 |
| sdk_cost_usage_track | SDK 成本与用量追踪 | capability-derived | SDK 提供 token 用量与成本跟踪接口；对应 Track cost and usage 章节 |
| sdk_todos_track | SDK 待办跟踪能力 | capability-derived | 代理任务待办在 SDK 中可被跟踪；对应 Track todos 章节 |
| fix_desktop_subagent_memory_mcp_tools | Desktop Code 子代理缺失 memory MCP Server 工具修复 | changelog-derived | Claude Desktop Code 标签页子代理不再拿不到用户配置的名为 memory 的 MCP Server 工具。 |
| improve_sdk_priority_now_background_fetch | SDK 优先消息不再取消运行中的 WebFetch 或 WebSearch | changelog-derived | 2.1.289 改进：SDK 会话中以 now 优先级发送的消息不再取消正在运行的网页抓取或搜索；原任务继续在后台加载。边界：调整消息排队与后台任务衔接，不改变 WebFetch/WebSearch 的网络访问审批。 |
| fix_subagent_handback_task_id_name | 子代理回交消息优先显示代理名称而非原始 task id | changelog-derived | changelog 修复：子代理未注册名称时，回交消息不再展示原始任务 ID；结果回交界面按可用代理名称或标识呈现。边界：只影响消息标签可读性，不改变子代理结果结构、委派链或权限。 |
| fix_mcp_serve_agent_registry | `claude mcp serve` Agent 工具子代理注册表修复 | official-public-docs-derived | 在 `claude mcp serve` 模式下，Agent 工具原先报告没有可用代理，并拒绝所有 subagent_type；修复后托管服务面可识别已注册的子代理类型。 |
| product_openai_agents_sdk | OpenAI Agents SDK | organization-public-ecosystem-entry | OpenAI Agents SDK 提供代理编排、工具、会话、追踪与 MCP 接入能力。 |
| entry_2_1_289_agent_spawn_teammate_shared_id | agent.spawn teammate shared agent id across plugin hook events | official-public-document-entry | 队友派生使用 agent.spawn；同一 agent id 贯穿插件钩子事件，$.agent.list() 暴露 idle 与 waiting 状态。 |
| doc_sdk_agent_loop_message_types | SDK agent loop message types（System/Assistant/User/Stream/Result） | official-public-documentation-entry | 官方 Agent SDK agent-loop 文档：循环按 SystemMessage、AssistantMessage、UserMessage、StreamEvent 与 ResultMessage 输出；ResultMessage 标记循环结束并携带最终结果、用量、成本与会话标识。 |
| doc_sdk_max_turns_limit | SDK max_turns / maxTurns 循环回合上限 | official-public-documentation-entry | 官方文档：max_turns（Python）或 maxTurns（TypeScript）限制代理循环；带工具调用的每个回合加最终纯文本响应一回合，超限后循环以结果或限制状态结束。 |
| doc_sdk_stream_event_partial_messages | StreamEvent 与 include_partial_messages / includePartialMessages | official-public-documentation-entry | 官方文档：开启部分消息后 SDK 输出 StreamEvent，承载原始 API 流式事件与文本/工具输入片段；未开启时不输出该实时流事件。 |
| doc_sdk_result_message_limit_subtype | ResultMessage subtype：成功、限额与任务结束状态 | official-public-documentation-entry | 官方文档：ResultMessage 的 subtype 区分任务成功、命中回合/预算限制或其他结束状态；调用方应检查 ResultMessage 获取输出、成本与是否触限，而不是只读取最后一条 AssistantMessage。 |
| doc_sdk_cost_subagent_scope_split | 成本/用量字段对子代理开销的统计口径 | official-public-documentation-entry | 官方成本追踪文档：顶层 usage 只统计主代理循环，不含子代理；total_cost_usd 与 modelUsage/model_usage 计入子代理请求并按模型拆分；该口径属于 SDK 客户端估算，不是权威账单。 |
| doc_sdk_cost_budget_call_scope | maxBudgetUsd / max_budget_usd 仅统计当前 query 调用 | official-public-documentation-entry | 官方文档：预算上限只计入当前 query 调用自身花费；恢复会话时带回的历史累计花费不计入该上限，/clear 后预算按重置后的新会话计数。 |
| improve_sdk_priority_now_does_not_cancel_background_fetch | SDK 优先级 now 消息不取消后台 WebFetch 或 WebSearch，任务保持后台加载 | changelog-derived | SDK 会话中以 priority now 发送的消息原先可能取消运行中的网页抓取或搜索；改进后该任务继续在后台加载，不再被取消。 |
| improve_sdk_liveness_ping_every_30_seconds | 非流式回退请求期间部分消息开启时，每 30 秒发送 ping 流事件保活 | changelog-derived | 在 Anthropic API、AWS 上的 Claude Platform 与网关上，非流式回退请求期间若开启部分消息，改进后每 30 秒发送一次 ping 流事件以维持 SDK 活跃状态。 |
| improve_sdk_headless_first_turn_skip_claude_md_lookup | SDK 与无头 -p 会话首轮不再等待逐目录 CLAUDE.md 查找 | changelog-derived | SDK 与无头（-p）使用的会话启动改进：首轮不再等待逐目录 CLAUDE.md 查找，缩短首轮启动路径。 |
| doc_sdk_hosting_deployment | Agent SDK Hosting：宿主应用部署位置 | official-public-docs-derived | 官方 Agent SDK Deployment 分组下的 Hosting 条目：描述把 SDK 代理应用部署到宿主环境的位置与部署主题；SDK 库许可边界不覆盖模型服务与 Claude Code 二进制。 |
| doc_sdk_sessionstore_external_adapter | SessionStore external transcript adapter interface | official-document-derived-entry | Official Agent SDK session-storage reference: SessionStore mirrors JSONL transcripts to an external object store, key-value store, or database so a session from one host can be resumed on another matching the original working directory. This records the adapter interface and durability/multi-host use case, not a hosted database or a persistence guarantee provided by the SDK alone. |
| doc_sdk_structured_output_schema_runtime | Structured output JSON Schema, Zod and Pydantic schema boundary | official-document-derived-entry | Official structured-outputs reference: define JSON Schema for the required output shape; Zod on the TypeScript side or Pydantic on the Python side provides type-safe schema/object handling. This records schema definition and validation support, distinct from the existing SDK structured-output call interface. |
| doc_sdk_session_key_identity | SessionKey projectKey, sessionId and optional subpath transcript address | official-doc-derived | Official session-storage reference: a SessionKey identifies one transcript with a filesystem-safe projectKey for the working directory, a session UUID, and an optional subpath. It is an adapter address/key concept, not a hosted session store. |
| doc_sdk_session_store_entry_transcript_record | SessionStoreEntry transcript entry passed to append and load | official-doc-derived | Official session-storage reference: SessionStoreEntry objects are the transcript records the SDK forwards in append batches and reads back through load. The adapter preserves entry uuid-based dedupe metadata; this records the public record boundary, not an internal transcript format beyond that reference. |
| doc_sdk_session_summary_entry | SessionSummaryEntry session metadata with sessionId, mtime and data | official-doc-derived | Official session-storage reference: SessionSummaryEntry exposes a session identifier, modification time, and arbitrary summary data for listing session summaries. It supplements the transcript entry rather than storing full history. |
| doc_sdk_structured_output_schema_retry_error | Structured output validation re-prompts and returns error after retry limit | official-doc-derived | Official structured-outputs reference: the SDK validates agent output against the chosen schema and re-prompts on mismatch; if validation does not succeed within the retry limit, the result is an error rather than structured JSON. Schema complexity or task mismatch are documented failure causes. |
| doc_otel_per_call_env_options | Agent SDK per-call env options: process-environment inheritance versus per-query telemetry configuration | official-public-docs-derived | Official Agent SDK observability docs: telemetry configuration passes through the CLI child process environment. Process environment applies to every query; ClaudeAgentOptions.env in Python or options.env in TypeScript apply per call. Python env merges over inherited environment; TypeScript env replaces inherited environment, so pass ...process.env first. |
| sdk_quickstart_runtime_prerequisites | Agent SDK quickstart prerequisites: Node.js 18.14+ or Python 3.10+ and language package install | official-doc-derived | Official quickstart documentation: the Python or TypeScript Agent SDK project requires Node.js 18.14+ or Python 3.10+; TypeScript installs @anthropic-ai/claude-agent-sdk with tsx, Python uses uv or pip with claude-agent-sdk. This entry records public runtime prerequisites, not internal SDK implementation. |
| doc_workflow_structured_schema_contradiction_and_retries | Workflow agent schema: self-contradiction checked before start; validation retries before failure | official-public-docs-derived | Official workflows documentation: when an `agent()` call supplies a schema, Claude Code checks the schema before starting the subagent; a provable contradiction, such as a `required` key ruled out by `additionalProperties: false`, fails without starting the agent. If returned output still fails validation after five attempts, the call fails with the last validation failure; the retry count can be changed through `MAX_STRUCTURED_OUTPUT_RETRIES`. |
| doc_sdk_custom_tool_in_process_server | SDK in-process MCP server wraps custom tools inside the host application | official-document-derived-entry | Agent SDK custom-tools documentation: createSdkMcpServer / create_sdk_mcp_server bundles listed tools into a server that runs in-process with the host application rather than as a separate MCP process; the server is supplied through query options under mcpServers / mcp_servers. |
| doc_sdk_session_store_conformance_suite | SessionStore adapter conformance suite checks append, load and optional method contract | official-document-derived-entry | Session-storage documentation: both SDKs ship a conformance suite asserting the append, load and optional SessionStore method contract; optional-method tests skip when unimplemented. Python exposes run_session_store_conformance for a zero-argument factory returning a fresh isolated store; TypeScript copies the shared conformance test into the application suite. |
| doc_sdk_session_store_in_memory_development_adapter | InMemorySessionStore development and testing transcript mirror | official-document-derived-entry | Session-storage documentation: the SDK includes InMemorySessionStore for development and testing. A first query captures the session ID from its result message; a second query passes the same store with resume so the transcript loads from memory instead of the local filesystem. |
| doc_sdk_structured_output_draft07_typed_parse | Structured output draft-07 schema validation and Zod/Pydantic typed parse | official-document-derived-entry | Structured-outputs documentation: the SDK validates with JSON Schema draft-07; newer schema drafts are rejected. Zod output must target draft-7; Pydantic generates JSON Schema from the model. After structured_output arrives, TypeScript safeParse and Python model_validate produce the typed application object for UI, database or business logic. |
| doc_sdk_sessionstore_multi_host_durability | SessionStore 多主机部署、持久化与合规审计理由 | official-public-documentation | 外部 SessionStore 适用于 Serverless、自动扩缩 Worker、CI Runner 等不共享文件系统的部署；用于跨副本恢复会话、容器重启后保留转录，以及按自有保留策略、加密和访问控制审计会话记录。 |
| doc_sdk_session_store_list_sessions_method | SessionStore.listSessions optional project-session listing method | official-doc-derived | Optional listSessions(projectKey) returns sessionId and mtime entries; without listSessionSummaries, listing may fall back to loading each session. |
| doc_sdk_session_store_list_summaries_method | SessionStore.listSessionSummaries optional metadata listing method | official-doc-derived | Optional listSessionSummaries(projectKey) returns SessionSummaryEntry metadata in one call; implementations maintain summaries inside append. |
| doc_sdk_session_store_list_subkeys_method | SessionStore.listSubkeys optional subagent transcript discovery method | official-doc-derived | Optional listSubkeys(projectKey, sessionId) returns transcript subkeys during resume; if omitted, only the main transcript is restored. |
| doc_sdk_session_store_append_required_method | SessionStore.append required method: ordered transcript-entry batch write | official-public-docs-derived | Official SessionStore contract: append is a required method that receives SessionKey and an ordered batch of SessionStoreEntry records during a query. Entries are opaque JSON-safe values; the adapter must persist them in order and return them in the same order from load. This records the public adapter method boundary, not backend storage internals. |
| doc_sdk_session_store_load_required_method | SessionStore.load required method: read transcript entries back for resume | official-public-docs-derived | Official SessionStore contract: load is a required method that reads transcript entries for a stored session and returns them, or null when the store has no transcript for the key. The SDK uses load during resume; entry order must match the order supplied to append. |
| doc_sdk_session_store_conformance_optional_method_skip | SessionStore conformance suite skips optional-method tests when an adapter omits them | official-public-docs-derived | Official adapter validation: the conformance suite asserts append, load and optional methods satisfy the behavioral contract; tests for optional methods skip automatically when the adapter does not implement them. This records the public test-contract boundary, not the TypeScript or Python test implementation details. |
| doc_sdk_structured_output_output_format_option | Structured output outputFormat / output_format option: json_schema type and schema object | official-public-docs-derived | Official structured-output configuration: TypeScript passes outputFormat and Python passes output_format to query(); the option object uses type json_schema and a schema field holding the JSON Schema describing the required output structure. This entry records the public option surface; model request internals are not inferred. |
| doc_sdk_task_notification_message_stream_type | Task notification message: SDKTaskNotificationMessage / TaskNotificationMessage task-system stream type | official-public-docs-derived | Official SDK stream type: task system messages are surfaced as SDKTaskNotificationMessage in TypeScript or TaskNotificationMessage in Python. This entry records the public message-type boundary for task notifications; message routing and internal notification queue implementation are not modeled. |
| doc_session_store_required_optional_method_contract | SessionStore method contract: append and load required; four methods optional | official-public-docs-derived | Official session-storage documentation: append writes ordered transcript-entry batches during a query and load reads entries back for resume; listSessions, listSessionSummaries, delete and listSubkeys are optional adapter methods. The conformance contract separates required resume methods from optional discovery or lifecycle methods. |
| doc_headless_subagent_stream_parent_tool_use_id | Streamed subagent and forked-skill messages carry parent_tool_use_id for run ownership | official-public-docs-derived | Official headless/streaming documentation: assistant and user messages emitted for subagents or subagent-running skills appear in the stream; parent_tool_use_id identifies the run that owns the message, while main-conversation messages carry null. The first forked-skill or foreground subagent message is a user message holding the driving prompt or skill content. |
| doc_headless_api_retry_system_event | system/api_retry retry event exposes attempt, max_retries, delay and reason for a retryable API failure | official-public-docs-derived | Official headless documentation: when an API request fails with a retryable error, Claude Code emits system/api_retry before retrying. The event carries attempt, max_retries, retry_delay_ms and reason; on 401/403 apiKeyHelper credential rejection, the first two retries are quiet on v2.1.246+ and the event starts on the third consecutive retry, while quiet attempts still count toward attempt. |
| doc_sessionstore_ts_sdk_methods_accept_store_option | TypeScript SDK session methods accepting sessionStore route to the external adapter when supplied | official-public-docs-derived | Official session-storage documentation: query, startup, listSessions, getSessionInfo, getSessionMessages, renameSession, tagSession, deleteSession and forkSession accept the sessionStore option and operate against that store instead of the local filesystem when it is provided. This defines the SDK entry-point surface that an adapter must serve; it does not by itself describe adapter deletion semantics. |
| doc_sdk_session_store_conformance_factory_empty_storage | SessionStore conformance factory must provide fresh empty storage per contract | official-public-documentation | Conformance tests reuse the same session keys, so each store must start empty; use an in-memory fake, unique key prefix, or fresh test database per factory call. |
| doc_sdk_structured_output_error_subtype_result_check | Structured-output failure subtype and is_error/absent structured_output result checks | official-public-documentation | error_max_structured_output_retries covers validation retries or a fallback retraction with no successful retry; success subtype alone does not prove an answer exists. |
| doc_headless_init_plugins_and_plugin_errors_fields | system/init plugins array and plugin_errors array record loaded plugins versus load failures | official-doc-derived | Official headless documentation: system/init exposes a plugins array for successfully loaded plugins with name and path; plugin_errors lists load-time failures with plugin, type and message, including unsatisfied dependency versions and --plugin-dir archive or missing-path failures. A failed plugin is absent from plugins; the errors key is omitted when there are none. |
| doc_headless_plugin_install_event_statuses | system/plugin_install stream event reports started, installed, failed and completed marketplace install states | official-doc-derived | Official headless documentation: when CLAUDE_CODE_SYNC_PLUGIN_INSTALL is set, Claude Code emits system/plugin_install events before the first turn. started and completed bracket the overall install; installed and failed report individual marketplaces. The event stream supports external UI progress, not internal marketplace resolution. |
| doc_headless_init_metadata_precedence | system/init reports model, tools, MCP servers and loaded plugins; install or hook events may precede it | official-doc-derived | Official headless documentation: system/init carries session metadata such as model, tools, MCP servers and loaded plugins. It is normally the first stream event, but plugin_install events can appear when synchronization is enabled, and hook_started, hook_progress and hook_response events can stream while SessionStart or Setup hooks run. |
| doc_sdk_session_store_subagent_list_subkeys_fallback | SessionStore subagent transcript discovery falls back to fixed subpath when listSubkeys is absent | official-doc-derived | Official session-storage documentation: listSubagents requires the adapter to implement listSubkeys. getSubagentMessages uses listSubkeys when available, but falls back to the documented subagents/agent-<id> subpath when it is undefined. Resume likewise calls listSubkeys to restore subagent files; without that method, only the main transcript is materialized. |
| doc_sdk_summary_entry_data_opaque_mtime_clock_boundary | SessionSummaryEntry data is opaque SDK-owned state; mtime must share the listSessions clock source | official-doc-derived | Official session-storage documentation: in a SessionSummaryEntry, mtime is the sidecar storage write time and must share a clock source with the mtime values listSessions returns. data is opaque SDK-owned state: persist it verbatim without interpreting it. The fold helper never sets mtime; it is stamped at persist time through the TypeScript options.mtime argument or by overwriting the field on the returned Python entry. |

## 模型 Client SDK

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| client_sdk_python_typescript | Anthropic Client SDK (Python / TypeScript) | open-source-verify-license-file | 直接访问 Claude API 的客户端库；工具循环通常由调用方自行实现。 |

## 协议/标准

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| mcp_protocol | Model Context Protocol (MCP) | open-standard-license-transition | 标准化 AI 客户端与外部资源、工具、提示模板之间连接的开放协议。 |
| mcp_transport_stdio | MCP stdio 本地进程传输 | open-standard-license-transition | 本地进程 Server，经 stdin/stdout 通信；适合需要直接系统访问或自定义脚本的工具；进程环境注入 CLAUDE_PROJECT_DIR 稳定项目根 |
| mcp_transport_http_sse_ws | MCP HTTP / SSE / WebSocket 远程传输 | open-standard-license-transition | 远程端点传输：http 端点、SSE、ws(wss)；http/sse/ws 条目共享 url/headers/headersHelper/timeout/alwaysLoad 字段；ws 仅 header 认证 |
| mcp_roots_list | MCP roots/list 工作目录边界请求 | open-standard-license-transition | Server 经 roots/list 查询允许文件目录；Claude Code 回启动目录与 --add-dir/additionalDirectories 授予的附加目录；集合变化时发 notifications/roots/list_changed |
| mcp_type_sdk_host | type: sdk 进程内 Server（仅 SDK 宿主应用可注册） | configuration-documentation | .mcp.json / ~/.claude.json / 设置中的 sdk 类型条目仅 Agent SDK 或桌面等宿主应用可注册；CLI 读取时跳过并报告跳过原因 |
| mcp_connection_status | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | configuration-documentation | mcp list 状态覆盖：已连接、工具拉取失败、需认证、连接失败/错误、待项目审批、项目内禁用、组织托管策略阻止；每种状态对应不同排查入口 |
| mcp_server_scope | MCP Server 注册作用域（local/project/user）与配置文件 | configuration-documentation | mcp add 默认 local 配置（当前项目当前用户）；user 作用域一次注册供全部项目；项目级 .mcp.json 随仓库提交，首次见到需用户审批；审批选择可经 mcp reset-project-choices 重置 |
| mcp_oauth_signin | MCP OAuth 浏览器登录流程与静态 Token Header 备选 | configuration-documentation | 托管服务经 /mcp 面板 Authenticate 触发浏览器 OAuth 授权；静态 Token 认证在 add 时以 --header Authorization Bearer 传入；登录失败或浏览器未打开走排查流程 |
| mcp_discovery_cache | MCP 服务器发现缓存（cached 状态） | configuration-documentation | 工具列表来自前序会话发现缓存而非启动连接；cached 状态标注缓存时长与工具数；MCP_DISCOVERY_CACHE=1/0 开关；禁用或清除认证、重连会丢弃缓存条目；需 v2.1.221+ |
| mcp_list_changed | MCP list_changed 动态工具更新通知 | capability-derived | 服务器连接中变更工具/提示/资源并发送 list_changed；交互终端拉取更新列表；-p 非交互与 Agent SDK 仅刷新工具列表；刷新失败保留先前发现的条目直至下次成功 |
| mcp_app_ui_resource | MCP Apps UI 资源（ui:// URI / HTML profile） | capability-derived | 供宿主应用渲染的页面资源，非供 Claude 阅读的内容；不出现在 @ 建议与资源列表工具结果；仅提供 UI 资源的服务器资源列表为空；按 URI 读取仍可用 |
| mcp_protocol_generation | MCP SDK 代际与协议协商变量 MCP_SDK_GENERATION / MCP_PROTOCOL_NEGOTIATION | configuration-documentation | MCP_SDK_GENERATION 选 v1/v2 运行时代际；MCP_PROTOCOL_NEGOTIATION 控制是否向服务器询问新协议修订（auto/legacy）；未设置时 stdio 可跳过询问 |
| feat_mcp_protocol_elicit_20260728 | MCP 2026-07-28 协议 URL-mode 引导 | capability-derived | 2.1.287 新增该协议连接上的服务器浏览器流程引导；服务器无法确认完成时不残留等待对话框；与 2025-11-25 协议 URL 提示并列 |
| fix_mcp_list_escape | MCP 列表输出转义字符与换行清理修复 | capability-derived | mcp list/get 与 remove/login/logout 未命中报错不再打印服务器名称与值中的换行和终端转义序列 |
| fix_mcp_auth_reminder_discovery_cache | 发现缓存开启时重新授权后不再重复提示 MCP 需要认证 | changelog-derived | changelog 修复：无头会话在 MCP 发现缓存开启且成功重新授权后，不再重复显示服务器需要认证的提醒。边界：记录连接状态与缓存衔接行为，不收录 OAuth 令牌存储或会话内部状态字段。 |
| fix_mcp_dropped_handshake_tools_gap | MCP 旧握手断连后工具列表延迟恢复修复 | changelog-derived | changelog 修复：MCP 连接器在服务器丢弃旧协议握手后，工具列表可能长达一天不出现；修复后连接状态与工具枚举随握手恢复同步更新。边界：描述公开 MCP 连接状态行为，不推断协议协商内部消息顺序。 |
| fix_mcp_sdk_entry_skipped_warning | type: sdk MCP 条目跳过并告警规则 | open-standard-reference | .mcp.json、设置、插件和代理文件中的 "type": "sdk" MCP 条目会被跳过并告警；只有 SDK 宿主应用能注册进程内服务器。 |
| bedrock_gateway_assume_role | Claude 应用网关 Bedrock 上游 `assume_role`：经 STS 假设 IAM 角色；可跨 AWS 账号，可选每开发者一个会话 | changelog-derived | 官方 changelog：Claude 应用网关在 Bedrock 上游支持 `assume_role`；网关通过 STS 假设 IAM 角色调用 Bedrock，可位于另一 AWS 账号，并可选为每个开发者使用独立会话。 |
| gateway_hint_headers | LLM 网关提示头：`x-claude-code-request-class`、`agent-type`、`prev-tool-durations`、`compaction`、`context-compacted`；`CLAUDE_CODE_GATEWAY_HINT_HEADERS=1` 开启 | changelog-derived | 官方 changelog：LLM 网关可接收 `x-claude-code-request-class`、`x-claude-code-agent-type`、`x-claude-code-prev-tool-durations`、`x-claude-code-compaction` 与 `x-claude-code-context-compacted` 请求头；通过 `CLAUDE_CODE_GATEWAY_HINT_HEADERS=1` 开启。 |
| proto_a2a | Agent2Agent (A2A) Protocol | public-protocol-reference-entry | Agent2Agent 代理间通信协议参考条目；用于区分代理间任务通道与 MCP 工具上下文通道。 |
| feat_gateway_oidc_groups_jsonpath | Claude 网关 OIDC groups JSONPath 配置 | official-public-documentation | Claude apps 网关支持 oidc.groups_jsonpath，从对象列表匹配条目读取组；使用小范围 RFC 9535 JSONPath 子集。 |
| feat_gateway_idp_connect_by_hostname | 网关 OIDC 代理按 IdP 主机名连接开关 | official-public-documentation | CLAUDE_GATEWAY_IDP_CONNECT_BY_HOSTNAME=1 配合 oidc.use_proxy: true 时，即使设置 NO_PROXY，登录请求也把代理交给 https IdP 主机名。 |
| doc_mcp_remote_http_server | MCP remote HTTP server installation option | official-public-documentation-entry | MCP 安装流程提供远程 HTTP 服务器选项；公开文档记录服务器 URL 与认证配置入口，不暴露或推断服务端内部实现。 |
| doc_mcp_remote_sse_server | MCP remote SSE server installation option | official-public-documentation-entry | 远程 SSE 是 MCP 服务器的另一种长事件流接入选项；配置记录 URL 与认证头规则，不收录内部服务器算法、密钥或未公开实现。 |
| doc_mcp_list_changed_notification_reconnect | MCP v2 list_changed 通知流与重连限制 | configuration-documentation | v2 MCP 运行时通过保持打开的通知流接收服务器 list_changed；流关闭后重连：10 秒内反复关闭最多重连三次；超过 10 秒后关闭的连接按各自重连规则处理。 |
| doc_mcp_channel_push_message_capability | MCP claude/channel 推送消息能力 | configuration-documentation | MCP Server 声明 claude/channel 能力并由启动 --channels 选项启用后，可直接向会话推送 CI 结果、监控告警或聊天消息等外部事件，供 Claude 响应。 |
| doc_mcp_cached_tool_list_status | MCP 服务器缓存工具列表状态（cached） | configuration-documentation | /mcp 与插件管理器中，历史使用过的远程 HTTP/SSE 服务器可显示 cached 状态；工具列表来自上次会话发现缓存而非启动时连接，首次使用时再连接。 |
| doc_monitor_websocket_message_rules | Monitor WebSocket 事件消息规则 | official-public-documentation | WebSocket 监听把文本消息转为事件；二进制消息仅返回占位帧；超过 1 MiB 或 socket 关闭则结束监听；ws 输入使用 URL 与可选子协议字段。 |
| cli_flag_channels | --channels | proprietary-cli-flag-documented-publicly | 会话订阅 MCP 服务器的频道通知；值为空格分隔的 plugin:<name>@<marketplace> 条目。 |
| cli_flag_no_browser | --no-browser | proprietary-cli-flag-documented-publicly | MCP 授权流程不打开交互 /mcp 面板；SSH 场景下输出授权 URL，由用户粘贴回提示。 |
| cli_flag_strict_mcp_config | --strict-mcp-config | proprietary-cli-flag-documented-publicly | 跳过 .mcp.json、~/.claude.json 或插件中的 MCP 服务器，只加载 --mcp-config 传入的配置。 |
| doc_subagent_mcpserver_lifecycle_reference | mcpServers inline lifecycle and string reference sharing | proprietary-all-rights-reserved | 子代理 mcpServers 内联服务器启动时连接、最后使用者结束后断开；字符串引用共享父会话连接；主会话 --agent 场景同样适用。 |
| change_mcp_alwaysload_false_meta_deferred_independently | 工具自身 _meta anthropic/alwaysLoad=false 时，即使服务器 alwaysLoad 开启也保持延迟加载 | changelog-derived | MCP 工具若在自身 _meta['anthropic/alwaysLoad'] 中设置 false，当 --mcp-config、Agent SDK 或插件服务器配置为 alwaysLoad 时，改进后仍保持延迟加载。 |
| fix_mcp_add_config_write_failure_not_reported_success | claude mcp add/add-json/remove 在本地配置文件无法写入时不再报成功 | changelog-derived | 在沙箱等环境中无法写入用户或本地配置文件时，claude mcp add、add-json 与 remove 原先报告成功；修复后如实反映写入失败。 |
| fix_mid_session_plugin_tools_deferred_definitions_no_toolsearch | 无 ToolSearch 会话中新增的中途 MCP/插件工具以延迟定义交付，保护提示缓存 | changelog-derived | 在没有 ToolSearch 的会话中，会话中途加入的 MCP 与插件工具原先会进入工具列表并破坏提示缓存；修复后受支持模型接收这些工具的延迟定义。 |
| doc_routine_connected_connectors | 定时任务使用的已连接 claude.ai 连接器 | official-public-docs-derived | 任务运行时可调用纳入配置的已连接 MCP/连接器，从外部服务读取或写入数据；本地 CLI 添加的 MCP 服务器与账号连接器需区分。 |
| entry_2_1_329_mcp_remote_server_message_error_row | /mcp 服务器页：远程 HTTP MCP 拒绝连接时的 Server message JSON-RPC 错误行 | official-document-derived-entry | 远程 HTTP MCP Server 拒绝连接时，/mcp 服务器页面显示 Server message 行，展示 JSON-RPC 错误消息；用于区分连接失败与服务器未提供工具。 |
| doc_mcp_client_runtime_v1_v2_selection | MCP client runtime v1 and v2 selection by SDK generation and protocol revision | official-public-documentation-entry | Claude Code connects through one of two client runtimes: v1 on MCP TypeScript SDK 1.x, v2 on SDK 2.0 with protocol revision 2026-07-28. Runtime is selected at startup and retained until exit; flag-fetching and platform rules determine v2 availability. |
| doc_mcp_task_author_capability_negotiation | MCP server author task capability negotiation in _meta clientCapabilities | official-public-documentation-entry | On a 2026-07-28 connection, each tools/call request carries Claude Code client capabilities at params._meta io.modelcontextprotocol/clientCapabilities, with io.modelcontextprotocol/tasks under extensions. A call that cannot become a task omits that extension. |
| glossary_account_connector | Connector: claude.ai-account MCP server shown beside locally configured servers | official-doc-derived | Official glossary: a connector is an MCP server added to the claude.ai account rather than configured in Claude Code; after account sign-in it appears in /mcp alongside local servers. Organizations can provision connectors and apply per-tool controls. |
| cli_flag_mcp_config | --mcp-config MCP 配置输入标志 | official-public-documentation | 从 JSON 文件或字符串加载 MCP 服务器；首轮前等待待连接服务器，最长为 MCP_TIMEOUT，缓存工具列表的服务器可跳过等待。 |
| ch_mcp_protocol_version_change_reconnect_duplicate_call_fix | Changelog fix: MCP connector server protocol-version change reconnects without duplicate or failed calls | capability-derived | 官方 changelog 修复：MCP 连接器工具调用偶发重复执行，或服务器改变所支持的 MCP 协议版本后调用直到重启才失败；修复按协议版本切换后的重连与调用衔接处理。 |

## 协议 SDK 实现

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| mcp_typescript_sdk | MCP TypeScript SDK | mixed-mit-apache-transition | 构建 MCP Server / Client 的 TS 实现，支持 stdio 与 Streamable HTTP。 |
| mcp_python_sdk | MCP Python SDK | mit | Python MCP Server / Client 实现，要求 Python ≥ 3.10。 |

## CI/自动化集成

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| claude_code_action | anthropics/claude-code-action | mit-verify-repo-license | GitHub Actions 集成：响应 @claude、Issue/PR 自动化、定时维护与代码审查辅助。 |
| ci_gitlab_pipeline | GitLab CI/CD 流水线集成 | proprietary-all-rights-reserved | GitLab Pipeline 中委派 CLI 代理完成审查、Issue 分流与定时维护；与 GitHub Action 为并列 CI 通道 |
| ci_mode_interactive | Action 交互模式（@claude 触发短语） | proprietary-all-rights-reserved | 工作流未提供 prompt 输入时，Claude 等待 issue/PR 评论、PR review 或 issue 标题正文中的触发短语（默认 @claude）后响应；结果以评论发布 |
| ci_mode_automation | Action 自动化模式（prompt 输入直跑） | proprietary-all-rights-reserved | 工作流提供 prompt 输入时不等提及直接运行；结果默认进 workflow run 日志，提示要求且具备发布工具时可评论到 issue/PR |
| ci_trigger_write_access | 触发者写权限检查 | configuration-documentation | issue/PR 事件中触发用户须有仓库写权限；无写权限者可列入 allowed_non_write_users 并自带 github_token；无作者事件（如 schedule）跳过该检查 |
| ci_trigger_human_actor | 触发者人类身份检查（防机器人循环） | configuration-documentation | 除列入 allowed_bots 的机器人外拒绝 bot actor 触发；计划任务归属的仓库用户若为 bot 也需列入白名单，防止机器人循环触发 Claude |
| ci_action_params | Action 常用输入参数集 | configuration-documentation | prompt、claude_args、anthropic_api_key、claude_code_oauth_token、github_token、plugin_marketplaces、plugins、settings、trigger_phrase、use_bedrock/use_vertex/use_foundry |
| ci_schedule_run | 定时计划工作流运行（cron schedule） | configuration-documentation | 自动化模式可由 GitHub cron schedule 触发；计划工作流只在默认分支运行，公开仓库 60 天无活动后 schedule 被禁用 |
| feat_cloud_runner_stop_queued_cancel | 自托管 Runner 启动期间停止取消排队消息 | changelog-derived | 2.1.288 云会话修复：Runner 仍在启动时按 Stop，排队消息应被取消；修复前 Runner 启动后仍可能执行该消息。边界：只修正停止信号与队列生命周期，不改变 Runner 权限。 |
| ci_code_review_service | Code Review 托管自动 PR 评审服务（无需维护工作流文件） | configuration-documentation | 在 Anthropic 基础设施上运行的自动代码评审；多代理并行查找候选问题，验证步骤过滤误报，按严重度排序后在 PR 行内评论并给出 check run。评审只读仓库、不推送提交；面向 Team/Enterprise 的 GitHub 仓库，与 GitHub Action 工作流、会话内 /code-review 和 Ultrareview 相互区分。 |
| fix_self_hosted_runner_git_hooks_policy | 自托管 Runner Git LFS pre-push、hooksPath 与提交签名策略 | proprietary-all-rights-reserved | 自托管 Runner 生命周期 Hook 的 Git 跳过仓库 LFS pre-push Hook、忽略可写系统 core.hooksPath，且不签署提交。 |
| entry_2_1_289_code_review_pr_fetch_retry | Code Review PR fetch failure single retry and explanatory comment | official-public-document-entry | GitHub 获取 PR 失败导致 @claude review 静默时，请求重试一次；仍失败则在评论中说明原因。 |
| fix_self_hosted_runner_git_includeif_clone | 自托管 runner 规避 git includeIf 配置导致首次克隆失败 | proprietary-all-rights-reserved | Anthropic 托管 Git 下机器 git 配置含 includeIf gitdir 或 2.44–2.46 onbranch 条件时，自托管 runner 首次克隆失败；该配置边界已修复。 |
| doc_claude_approvals_check | Claude Approvals PR 检查与审批策略评估 | official-public-documentation-entry | Claude Approvals 在 GitHub PR 上增加检查，读取默认分支策略、匹配适用路径规则并统计审批；观察模式只展示策略判断，要阻塞合并还须在 GitHub 将该检查设为必需检查。 |
| doc_github_app_shared_permissions | GitHub App 共享权限集（Action / Code Review / 云端自动修复共用） | proprietary-all-rights-reserved | Claude GitHub App 为 Action、Code Review 与云端 PR 自动修复共用；权限集统一覆盖这些特性，不能把 Action 所需权限推断为每个特性单独申请。 |
| fix_runner_resume_preserves_task_list | 自托管 Runner 恢复会话保留任务清单 | official-public-docs-derived | 自托管 Runner 在新的 Claude 配置目录恢复会话时，不再丢失任务清单；任务清单属于会话恢复状态的一部分。 |
| entry_runner_registration_lifecycle_metrics | Runner 工单到注册与首会话生命周期指标 | official-public-docs-derived | 自托管 Runner /metrics 记录工单发出到注册接受的时长，以及工单发出到首个会话交付的时长；指标仅描述运行阶段，不代表模型能力排名。 |
| doc_action_mode_detection_boundary | GitHub Action 自动识别交互模式与自动化模式 | official-public-docs-derived | Action 根据 workflow 配置判断模式：无 prompt 输入时等待 @claude 触发短语；提供 prompt 输入时直接运行，不等待提及，并受触发者检查约束。 |
| doc_action_beta_to_v1_upgrade | GitHub Action beta 到 v1 升级：移除 mode 输入 | official-public-docs-derived | 旧 workflow 引用 anthropics/claude-code-action@beta 时应更新到 v1；uses 行将 @beta 改为 @v1，并移除由 Action 自动检测的 mode 输入。 |
| doc_routine_api_trigger | 定时任务 API trigger：外部程序调用触发运行 | official-public-docs-derived | 官方 scheduled tasks 文档的 API trigger 配置：外部程序可通过 API 触发定时任务运行；触发方式与 schedule、GitHub trigger 分开建模。 |
| doc_routine_github_trigger | 定时任务 GitHub trigger：仓库事件触发运行 | official-public-docs-derived | 官方 scheduled tasks 文档的 GitHub trigger：按支持的仓库事件与 PR 过滤条件触发任务；区别于 API 调用和定时 schedule。 |
| doc_gitlab_agent_platform_workload_identity | GitLab CI/CD Google Cloud Agent Platform 使用 Workload Identity Federation | official-doc-derived | GitLab CI/CD 作业可对接 Google Cloud Agent Platform；该配置示例采用 Workload Identity Federation 身份联邦方式认证。条目只记录公开部署身份边界，不推断内部令牌流程。 |
| doc_gitlab_mr_issue_project_aware_behavior | GitLab MR 创建、Issue 转代码与项目感知行为 | official-doc-derived | GitLab 集成可在描述需求后生成完整 MR 及变更说明；通过命令或提及把 Issue 转为工作代码；项目感知使 Claude 遵循 CLAUDE.md 规范和既有代码模式。 |
| approvals_custom_classifier | Approvals classifier: named question, defined outputs, rule condition and per-run usage billing | official-doc-derived | Official Approvals classifiers documentation: claude/code_review and claude/diff are built in; a custom classifier lives at .claude/classifiers/<name>/def.yml with prompt, model and outputs. Its answer feeds a rule condition; each model-calling run bills to the organization usage credits. |
| cmd_install_github_app | `/install-github-app`: install Claude GitHub App and optional Actions workflow setup | official-public-docs-derived | Official commands documentation: /install-github-app installs the Claude GitHub App for a repository, with an optional step to set up GitHub Actions workflows and secrets. It walks through selecting a repository and configuring integration; it works only with github.com repositories. GitLab or Bitbucket remotes print a notice and exit instead of starting setup. |
| doc_worktree_pr_mr_head_branch_input | Worktree from PR/MR: issue number, GitHub PR URL or GitLab MR URL selects fetched head commit | official-public-docs-derived | Official worktree input boundary: a worktree can start from a pull/merge request using #<number>, a GitHub PR URL, or a GitLab MR URL. Claude Code fetches that change head from origin and places the worktree under .claude/worktrees/pr-<number>; URL host/repository selection follows origin and the documented GitHub/GitLab fetch paths. This records the supported input contract, not Git ref implementation. |
| doc_action_organization_rollout_secret_scope | Claude Action organization rollout: organization-level GitHub App, shared Actions secret and reusable or per-repo workflow | official-public-docs-derived | Official organization setup: install the Claude GitHub App once at organization level for all or selected repositories; store the authentication secret as an organization-level Actions secret so each repository does not need its own copy; add the workflow file to each eligible repository or define one reusable workflow that repositories call. A shared repository secret uses a Console API key rather than an OAuth token. |
| cli_flag_ultrareview_no_post | --no-post UltraReview 不回写 PR 标志 | official-public-documentation | UltraReview 默认 --no-post，不把评审结果发到拉取请求；--post 才以 GitHub 账号发布一条普通评论。 |

## 核心能力

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| cap_codebase_understanding | 代码库理解与搜索 | capability-derived | 通过代理式搜索理解项目结构、依赖和跨文件关系。 |
| cap_multi_file_editing | 跨文件修改 | capability-derived | 按任务在多个文件中协调编辑，并结合测试/构建命令验证。 |
| cap_git_workflow | Git 分支、提交与 PR 协作 | capability-derived | 支持分支、提交信息、Issue/PR 协作和流水线集成。 |
| cap_subagents | 子代理编排 | capability-derived | 主代理拆分专项子任务，生成子代理并汇总结果。 |
| cap_mcp_tools | MCP 外部工具与上下文接入 | capability-derived | 通过 MCP 连接数据源、工单、聊天工具和自定义内部工具。 |
| cap_skills_hooks_memory | Skills、Hooks、Memory 与插件 | capability-derived | 项目指令、自动记忆、可复用命令、生命周期钩子和插件打包。 |
| mem_claude_md | CLAUDE.md / AGENTS.md 项目指令记忆 | configuration-documentation | 用户写入的持久化指令；会话启动时按目录层级加载到上下文；可用 AGENTS.md 替代。 |
| mem_auto_memory | Auto Memory 自动记忆 | local-markdown-files | Claude 按 user/feedback/project/reference 四类自动记录偏好、反馈、项目决策和外部参考位置；存储在项目 memory 目录。 |
| ctx_session_transcript | 会话记录与上下文衔接 | local-transcript-files | 会话消息、工具调用和结果持续写入本地 transcript；resume/continue 可恢复历史、权限模式、模型和中断状态；fork/branch 复制对话。 |
| ctx_compact_clear | 压缩、清理与上下文窗口管理 | session-context-management | /compact 将历史替换为摘要；/clear 清空上下文；/context 查看占用；根目录 CLAUDE.md 在压缩后会重新读入。 |
| tool_file_read | 文件读取工具 Read | built-in-tool | 读取文件内容；工作目录外路径会触发读取权限检查。 |
| tool_file_edit | 文件编辑工具 Edit / Write / NotebookEdit | built-in-tool | 定向修改文件、写入文件、编辑 Jupyter Notebook 单元格；写操作通常需要权限审批。 |
| tool_shell | Shell 执行 Bash / PowerShell / Monitor | built-in-tool | 执行命令；Monitor 后台跟踪命令输出、日志或 WebSocket 事件；PowerShell 按平台可用。 |
| tool_search_files | 文件搜索 Glob / Grep | built-in-tool-optional-default | Glob 按模式找文件；Grep 按内容搜索；macOS/Linux/WSL 默认可能由 Bash 内 find/grep 替代。 |
| tool_web | WebFetch / WebSearch | built-in-tool | 抓取指定 URL 内容；执行网页搜索。 |
| tool_agent_message | Agent / SendMessage / ListAgents | built-in-agent-tool | 生成子代理或队友；跨代理/跨会话发消息；列出可通信代理。 |
| tool_mcp_resources | MCP 资源与工具调用 | mcp-integration-tool | ListMcpResourcesTool / ReadMcpResourceTool / WaitForMcpServers 管理已连接 MCP Server 的资源和连接状态。 |
| tool_plan_worktree | 计划模式与 Worktree 工具 | built-in-tool | EnterPlanMode/ExitPlanMode 先设计后编码；EnterWorktree/ExitWorktree 创建隔离 git worktree。 |
| tool_plugin_skill | Skill / Plugin 检索与执行 | extension-tool | Skill 执行可复用工作流；ListSkills/SearchSkills/ListPlugins/SearchPlugins 检索技能和插件。 |
| tool_schedule_notify | 定时、通知与反馈工具 | session-cloud-tool | CronCreate/CronDelete/CronList 管理会话定时任务；PushNotification、SendUserFile、SendFeedback 处理通知、文件交付和反馈草稿。 |
| hook_lifecycle | Hooks 生命周期钩子 | configuration-hooks | PreToolUse 在工具参数生成后、执行前拦截；PostToolUse 在成功后运行；PermissionRequest/PermissionDenied/FileChanged 等覆盖权限拒绝和文件变更事件。 |
| sched_cloud | 云端定时任务 Cloud Scheduled Tasks | proprietary-all-rights-reserved | 云端运行，本机关机仍持续；可由 API 调用或 GitHub 事件触发；Web/桌面应用或 CLI /schedule 创建 |
| sched_desktop | 桌面本地定时任务 Desktop Scheduled Tasks | proprietary-all-rights-reserved | 本机运行，直接访问本地文件与工具；与云端定时任务并列 |
| sched_loop | CLI 会话内 /loop 轮询 | capability-derived | 在单个 CLI 会话内重复提示词做快速轮询；区别于云端与桌面定时任务 |
| action_interactive | GitHub Action 交互模式 | capability-derived | 无 prompt 输入时等待触发短语（默认 @claude），在 Issue/PR 评论、评审或新建 Issue 中响应 |
| action_automation | GitHub Action 自动化模式 | capability-derived | 提供 prompt 输入后不等提及直接运行；结果默认进 workflow 日志，可按提示发布到 Issue/PR |
| settings_user | 用户级用户设置文件 ~/.claude/settings.json | configuration-documentation | 个人偏好、主题、编辑器模式、默认模型与个人权限规则；在本机所有项目生效 |
| settings_project_shared | 共享项目设置 .claude/settings.json | configuration-documentation | 团队权限、hooks、插件与项目所需环境变量；仓库中提交供队友使用 |
| settings_project_local | 项目本地设置 .claude/settings.local.json | configuration-documentation | 单项目个人覆盖；Claude Code 写入时不纳入 git；allow 规则免工作区信任步骤生效 |
| settings_managed | 托管设置 managed-settings.json / MDM / 控制台 | configuration-documentation | 组织下发的安全策略与合规要求；自有设置与 --settings 不能覆盖托管键 |
| settings_precedence | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | configuration-documentation | 同名键取最高层级设置；列表类规则跨层级合并而非整体覆盖；环境变量与设置键按成对规则判定 |
| mem_retention_sweep | 记忆保留与 transcript 清理扫描 | session-context-management | cleanupPeriodDays 到期删除旧 transcript；记忆目录中的 MEMORY.md 与主题文件排除在保留扫描之外，留存到人工或 Claude 编辑删除 |
| mem_compaction_reinject | 压缩后指令重读重注入机制 | session-context-management | /compact 后根目录 CLAUDE.md 从磁盘重读并重注入会话；子目录嵌套指令与路径规则按需再次加载 |
| mem_on_demand_recall | 按需记忆回读（文件工具触发） | session-context-management | 主题记忆文件启动不加载；会话中需要相关信息时由标准文件工具按需读取，对应界面 Saved/Recalled memories 提示 |
| mem_scope_user_project | 记忆作用域：用户级 / 项目级 / 仓库 worktree 共享 | configuration-documentation | CLAUDE.md 分用户/项目/组织作用域；同一 git 仓库所有 worktree 与子目录共享一个 auto memory 目录；机器本地不跨机器云同步 |
| sa_explore | Explore 只读探索子代理 | capability-derived | 快速只读代理，代码库搜索与分析；Write/Edit 被拒；彻底度 quick/medium/very thorough |
| sa_plan | Plan 计划研究子代理 | capability-derived | 计划模式下收集上下文的只读研究代理；探索输出留在独立上下文，主会话保持只读 |
| sa_general | General-purpose 通用子代理 | capability-derived | 复杂多步任务，兼具探索与修改；可用全部子代理工具；模型继承主会话或按 CLAUDE_CODE_SUBAGENT_MODEL 指定 |
| sa_agent_definition | 子代理定义（prompt/frontmatter 字段集） | configuration-documentation | 文件或 --agents JSON 定义子代理；字段 prompt/description/tools/disallowedTools/model/permissionMode/mcpServers/hooks/maxTurns/memory/isolation 等 |
| sa_scope | 子代理作用域：用户/项目/托管/插件/CLI 临时 | configuration-documentation | 用户级跨项目复用；项目级 .claude/agents；托管同名优先；插件自动加载；--agents 仅当次会话不落盘 |
| sa_delegation | 委派模式：自然语言 / @-mention / 会话级 --agent | configuration-documentation | 自然语言由 Claude 决定；@-mention 保证单次运行；--agent 让整会话以该子代理运行 |
| sa_context | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | configuration-documentation | 启动注入各级 CLAUDE.md、Git 状态快照、skills 预载；名册列 main 与命名代理作为 SendMessage 目标 |
| sa_fork_mode | Fork 模式与子代理等待开关 | configuration-documentation | fork 模式允许 Claude 自行启动 fork；可经 permissions.deny Agent(fork) 或 CLAUDE_CODE_FORK_SUBAGENT=0 关闭 |
| feat_mods | Claude Mods 插件深度行为修改机制 | capability-derived | 2.1.287 起插件可修改更深层行为；Mod 为插件组件，含界面区域与故障隔离 |
| feat_you_should_know | You should know 内置监督侧代理 | capability-derived | 内置 Mod：侧代理后台观察，标记用户或主代理可能遗漏事项；首方会话开启遥测时经 /plugin enable 启用 |
| feat_agent_spawn | agent.spawn 队友派生与代理状态查询 | capability-derived | 2.1.289 新增 agent.spawn；钩子事件携带统一 agent id；$.agent.list() 含 idle/waiting 状态 |
| feat_gateway_headers | LLM 网关提示头（类/类型/时长/压缩标记） | capability-derived | 2.1.273 新增 request-class/agent-type/prev-tool-durations/compaction/context-compacted 请求头；CLAUDE_CODE_GATEWAY_HINT_HEADERS=1 opt-in |
| feat_otel_prompt_text | OpenTelemetry user_prompt prompt_text 字段 | capability-derived | 2.1.287 新增 prompt_text，供嵌套点键后端；与 prompt 同级丢弃或脱敏 |
| feat_mcp_disconnect | MCP 断线通知与自动重连放弃提示 | capability-derived | 会话中 MCP 断开且重连放弃时通知，指向 /mcp |
| feat_autocompact_model | 按模型保存自动压缩窗口 | capability-derived | /autocompact 压缩窗口按模型分别保存；切模型时各自保留设置 |
| feat_perm_stack_count | 堆叠权限请求计数提示（如 2 of 5） | capability-derived | 多权限请求堆叠时提示显示序号计数 |
| internal_undocumented | 未公开内部特性（社区传闻，官方文档未列） | unverified-community-source | 社区讨论的内部代号/后台守护/隐藏功能；官方未记载，状态不可核实；仅作闭源边界观察对象，不作可用能力引用 |
| internal_prompt_builder | 系统提示词分段构建与缓存分界（社区逆向观察） | unverified-community-source | 社区观察：提示词由分段 builder 运行时组装，静态/动态段间存在缓存分界；内部函数名与 token 数值不入库 |
| internal_classifier | 两段式自动审批分类器（社区逆向观察） | unverified-community-source | 社区观察：自动权限模式存在快慢两段分类；官方文档仅描述权限模式与审批规则，内部实现细节不收录 |
| perm_rule_eval_order | 权限规则求值顺序：deny → ask → allow | configuration-documentation | 规则按固定顺序求值，首个匹配决定结果；规则特异性不改变顺序；宽 deny 可拦截同时匹配窄 allow 的调用 |
| perm_param_match | 工具输入参数匹配规则 Tool(param:value) | configuration-documentation | deny/ask 规则可按工具顶层标量参数匹配（如 Agent(model:opus)、Bash(run_in_background:true)）；嵌套对象/数组字段不可匹配；值支持 * 通配；主内容字段（command/file_path/path/url）不按此方式匹配 |
| perm_wildcard_pattern | 权限规则通配符模式（* 与 :* 后缀） | configuration-documentation | * 匹配任意字符序列；尾随带空格的 * 也匹配裸命令；:* 后缀等价尾随通配；空格位置影响匹配；规则由 Claude Code 强制执行，模型提示或 CLAUDE.md 不改变授权 |
| perm_additional_dirs | 附加工作目录权限范围 | configuration-documentation | 只读工具在工作目录与附加目录范围内免提示；additionalDirectories 规则需在文件夹受信任后生效 |
| settings_cli_override | 命令行 --settings 会话级覆盖 | configuration-documentation | 启动时以 JSON 内联或文件路径传入 --settings；层级位于用户/项目/本地文件之上、托管设置之下；不能设置 Managed 或 Global config 键；仅当次会话生效 |
| settings_env_var_pair | 环境变量与设置键配对覆盖 | configuration-documentation | 环境变量不属于设置层级栈；某行为同时有 shell 变量与设置键时按配对关系决定先后（如 ANTHROPIC_MODEL 覆盖文件 model 键，ANTHROPIC_DEFAULT_MODEL 仅在文件未设置时生效） |
| settings_list_merge | 列表型设置键合并而非覆盖 | configuration-documentation | 列表类权限/插件键在多来源间合并；共享仓库文件中部分敏感键按 Scope 不生效；allow 规则、附加目录、市场与多数 env 值需文件夹受信任后才应用，deny/ask 立即生效 |
| settings_cloud_session_scope | 云会话设置可达范围 | configuration-documentation | 云会话运行于仓库新克隆；用户与项目本地设置不读取；托管 managed-settings.json/MDM 不到达云会话，仅服务器托管设置可达；项目线程内共享项目文件的权限规则、hooks、env 不应用 |
| team_lead | Team lead 团队主会话（协调者） | capability-derived | Agent team 中负责派生 teammates、分配任务、综合结果的主 Claude Code 会话；成员记录在团队 config 的 members 数组，agent type 为 team-lead |
| team_teammate | Teammate 独立队友会话 | capability-derived | 独立 Claude Code 实例，各自拥有独立上下文窗口与分配任务；可被直接消息沟通；模型与 fast mode 在派生时固定 |
| team_task_list | 共享任务列表（pending/in-progress/completed/依赖阻塞） | configuration-documentation | 团队协作的共享工作项清单；任务有 pending、in progress、completed 三态，依赖未完成时显示 blocked；无 Task 工具的代理改走消息协调 |
| team_mailbox | Agent mailbox 消息邮箱（JSON 收件箱文件） | configuration-documentation | 代理间消息系统；每个代理邮箱为 ~/.claude/teams/{team}/inboxes/{agent}.json；写入收件箱文件成功才标记已发送；格式不符条目读取时报错并剔除 |
| team_file_lock | 任务认领文件锁（防并发竞态） | configuration-documentation | 多队友同时认领同一任务时用文件锁防止竞态；lead 可显式分配，队友完成任务后可自认领下一个未分配且未阻塞任务 |
| team_context_scope | 队友上下文加载：项目上下文与派生提示，不带主会话历史 | configuration-documentation | 派生时队友加载同常规会话的 CLAUDE.md、MCP、skills 与 lead 的派生提示；lead 对话历史不继承；--setting-sources 受限列表同样作用于队友 |
| team_roles_reuse | 队友角色复用子代理定义 | configuration-documentation | 可复用队友角色通过子代理定义声明；团队 config 含 members 名称与 agent id；项目目录下 .claude/teams/teams.json 不被识别为配置文件 |
| settings_managed_model_lock | 托管模型约束：availableModels / deniedModels 锁定（model 默认值非锁） | configuration-documentation | 托管 model 仅为起始默认值；可用模型与拒绝模型分别由 availableModels、deniedModels 锁定；--model 只能在组织允许的模型范围内选择 |
| settings_cloud_repo_keys | 多云仓库云会话仅读取 enabledPlugins 与 extraKnownMarketplaces | configuration-documentation | Anthropic 托管环境多仓库会话启动于克隆目录之上，仅读取各仓库 settings.json 的 enabledPlugins 与 extraKnownMarketplaces；权限规则、hooks、env 及其他键不生效；声明的市场与插件在云会话仍不加载 |
| cfg_user_settings | 用户级设置 ~/.claude/settings.json | configuration-documentation | 个人偏好：主题、编辑器模式、默认模型、个人权限规则；作用于本机所有项目，优先级最低 |
| cfg_project_shared | 共享项目设置 .claude/settings.json | configuration-documentation | 团队提交到仓库的权限规则、Hooks、插件与项目所需环境变量；对克隆仓库的全体成员生效；部分作用域键被忽略且需工作区信任 |
| cfg_project_local | 项目本地设置 .claude/settings.local.json | configuration-documentation | 本人在单一项目的个人覆盖与测试；不进 git；未跟踪时其 allow 规则跳过信任步骤；常驻审批保存到此处 |
| cfg_precedence_stack | 设置优先级栈：托管 > 命令行 > 项目本地 > 共享项目 > 用户 | configuration-documentation | 同名键取最高层级值；托管设置不可被本地文件或 --settings 覆盖；环境变量不在栈内，按变量-键配对规则单独判定 |
| cfg_list_merge | 列表型设置键合并而非整体覆盖 | configuration-documentation | 数组/列表类配置在层级间合并保留；env 块内遥测导出变量等少数键不适用共享文件 |
| set_config_menu | /config 配置菜单（主题/编辑器模式/verbose 等个人选项） | configuration-documentation | 终端内 /config 打开 Config 标签；多数选项写入 ~/.claude/settings.json，输出样式写 settings.local.json，全局配置写 ~/.claude.json；VS Code 面板与桌面应用不打开该菜单 |
| set_fallback_model | fallbackModel 有序回退模型链 | configuration-documentation | 有序模型回退链，位置即优先级；不跨文件合并，整体取最高优先级文件定义的值 |
| set_model_picker | modelPicker 模型选择器列表与替换标志 | configuration-documentation | 选择器行列表加 replace 标志；不合并两行来源，整体取托管/--settings/用户设置中最高定义者，项目与本地设置忽略 |
| set_model_settings | modelSettings 分模型设置（与 effortLevel 联合解析） | configuration-documentation | 按单个模型解析的设置条目；与 effortLevel 一起确定某模型适用的文件值 |
| set_managed_restrictive | 托管设置优先级例外：限制性键可覆盖托管默认 | configuration-documentation | 少量限制类键（禁连接器、禁制品、隔离机器、读写目录限制、denyInsteadOfPrompting、远程控制开关、跨会话入站、effort 上限等）从非托管范围取更严值，覆盖托管的宽松默认 |
| set_env_pairing | 环境变量与设置键配对覆盖规则（非层级栈） | configuration-documentation | 环境变量不占设置层级；行为同时有 shell 变量与设置键时按配对规则决定：如 ANTHROPIC_MODEL 覆盖任意文件 model，ANTHROPIC_DEFAULT_MODEL 仅在文件未设 model 时生效 |
| mcp_cli_add | claude mcp add / add-json 配置命令 | configuration-documentation | CLI 注册 MCP Server：--transport、--env、--scope、--header；add-json 接收 mcpServers 内部对象；-- 分隔 Claude 自身选项与 Server 命令参数 |
| mcp_server_shutdown | stdio Server 断开时的进程信号收尾顺序 | configuration-documentation | 断连时先发终止信号等待退出再强制停止：macOS/Linux 依次 SIGINT→SIGTERM(100ms)→SIGKILL(再 400ms)；Windows 先关 stdin，300ms 后结束进程树 |
| mcp_plugin_naming | 插件捆绑 MCP 的工具名与作用域命名规则 | configuration-documentation | 插件 Server 工具全名 mcp__plugin_<plugin>_<server>__<tool>；Server 作用域名 plugin:<plugin>:<server>；权限规则/技能 allowed-tools/子代理 tools/钩子匹配须用全名 |
| mcp_code_as_server | claude mcp serve 将 Claude Code 自身作为 MCP Server | configuration-documentation | claude mcp serve 以 stdio MCP 服务对外暴露，供其他应用（如 Claude Desktop）连接；启动后静默等待客户端连接 |
| cli_add_dir | --add-dir 附加工作目录授权 | configuration-documentation | 为会话添加可读可编辑的附加目录；校验路径为存在目录；不继承这些目录下多数 .claude/ 配置；持久化用 permissions.additionalDirectories 设置 |
| cli_advisor | --advisor 服务端 advisor 工具模型指定 | configuration-documentation | 会话启用服务端 advisor 工具并指定模型别名 fable/opus/sonnet 或完整 ID；优先级高于 advisorModel 设置；fable 需 Fable 访问权限 |
| cli_safe_mode | --safe-mode 全自定义禁用排障模式 | configuration-documentation | 禁用 CLAUDE.md、技能、插件、钩子、MCP、自定义命令/代理、输出样式、工作流、主题、键位、状态栏、LSP、auto memory；认证、模型选择、内置工具与权限正常；与 --bare 区别：托管策略钩子/状态栏等仍按策略生效 |
| cli_teammate_mode | --teammate-mode 队友显示模式（in-process/auto/tmux/iterm2） | configuration-documentation | 指定 agent team 队友展示方式：in-process 默认、auto、tmux、iterm2；覆盖 teammateMode 设置 |
| cli_system_prompt_flags | --system-prompt / --system-prompt-file / --system-prompt-snapshot | configuration-documentation | 自定义系统提示词：整体替换文本、从文件加载、或 snapshot off 让每次请求重建提示词而非复用首条请求记录；跨 --continue 迭代追加提示词时使用 |
| cli_tools_allowlist | --tools 内置工具允许清单限制 | configuration-documentation | 限制会话可用内置工具："" 全禁、default 默认集、具名工具列表；不影响 MCP 工具，拒绝 MCP 用 --disallowedTools；命名任务跟踪工具即开启对应会话能力 |
| cli_session_persistence | --no-session-persistence 关闭会话落盘 | configuration-documentation | 打印模式下禁用会话持久化，会话不存盘不可恢复；等价环境变量 CLAUDE_CODE_SKIP_PROMPT_HISTORY 在任意模式生效 |
| hook_matcher_group | Hook matcher 匹配组过滤层 | configuration-documentation | Hook 配置三层嵌套：事件 → matcher 匹配组（按工具名等过滤）→ handler 处理器；匹配组决定事件何时下发到处理器 |
| hook_handler_types | Hook 处理器类型：命令 / HTTP 端点 / MCP 工具 / 提示 / 代理 | configuration-documentation | 命中匹配组后运行的处理器形态；命令经 stdin 收 JSON 输入，HTTP 经 POST 请求体；处理器可检查输入、采取动作并返回决策 |
| hook_decision_precedence | Hook 决策优先级 deny > defer > ask > allow | configuration-documentation | 多个 PreToolUse Hook 返回不同决策时按 deny 优先；退出码 2 等同 deny，stderr 作为拒绝原因；ask 提示标注来源 [settings]/[plugin:name]/[skill] |
| skill_frontmatter_fields | Skill YAML frontmatter 字段集（name/description/shell/allowed-tools/disallowed-tools/agent 等） | configuration-documentation | SKILL.md 顶部 --- 分隔的 YAML 配置；shell 选 bash/powershell；allowed-tools 当轮预授权；disallowed-tools 当轮移除；agent 指定运行子代理；disable-model-invocation 禁止模型自行调用 |
| skill_compaction_budget | 压缩后技能保留预算（每技能前 5000 tokens / 合计 25000） | capability-derived | Auto-compaction 后重新挂载最近调用技能；每技能保留前 5000 tokens，合计共享 25000 tokens 预算，按最近调用优先填充，旧技能可能被整体丢弃 |
| skill_arg_placeholder | 技能参数占位符 $ARGUMENTS | configuration-documentation | 调用技能时技能名之后的实参经 $ARGUMENTS 占位符替换进技能指令；人与模型均可传参 |
| skill_disable_setting | disableBundledSkills 内置技能关闭设置 | configuration-documentation | 设置项用于关闭随附的 bundled skills；个别技能依赖动态工作流等特定功能才可用 |
| mcp_scope_project_file | 项目级 MCP 配置 .mcp.json（团队共享与审批） | configuration-documentation | 项目根目录 .mcp.json 提交版本控制共享 MCP 配置；交互会话使用前需审批；-p、SDK、云会话与 bypassPermissions 场景跳过提示；claude mcp reset-project-choices 重置审批选择 |
| mcp_provenance_source | MCP Server 来源 provenance（plugin/sdk/user/project 等） | capability-derived | PreToolUse 输入 mcp_server.source 标注服务器定义来源；信任决策基于 source 而非名称或 mcp__server__ 前缀；未识别来源按 McpServerProvenance 保守处理 |
| mcp_managed_config | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | configuration-documentation | 组织集中下发固定服务器集：managedMcpServers 提供服务器，allowedMcpServers 与 deniedMcpServers 限制可连范围；被阻断服务器有对应可见提示 |
| cli_cmd_update | claude update 版本更新命令 | configuration-documentation | 把 CLI 更新到最新版本；独立于会话内运行，属于 CLI 自维护命令族 |
| cli_cmd_install | claude install [version] 原生二进制安装/重装 | configuration-documentation | 安装或重装原生二进制；可指定版本号、stable 或 latest |
| cli_cmd_auth_login | claude auth login 登录命令（--email/--sso/--console） | configuration-documentation | 登录 Anthropic 账户；--email 预填邮箱，--sso 强制 SSO，--console 以 Console API 用量计费而非订阅 |
| cli_cmd_auth_logout | claude auth logout 登出命令 | configuration-documentation | 从当前 Anthropic 账户登出；与 auth status 同属认证命令族 |
| cli_cmd_auth_status | claude auth status 认证状态 JSON 查询 | configuration-documentation | 输出认证状态 JSON；--text 人类可读；已登录退出码 0，否则 1；authMethod 取值 none/claude.ai/oauth_token/api_key/api_key_helper/third_party |
| cli_cmd_agents_view | claude agents 代理视图（后台会话监控与派发） | configuration-documentation | 打开 agent view 监控并派发并行后台会话；--cwd 过滤目录，--json 输出脚本可读数组，--all 含已完成会话；可传权限模式/模型/effort/agent 默认值 |
| cli_cmd_attach | claude attach 附加到后台会话 | configuration-documentation | 在当前终端接入指定后台会话；可按会话 ID 或部分名称匹配 |
| cli_cmd_auto_mode_defaults | claude auto-mode defaults 内置分类规则导出 | configuration-documentation | 打印 auto mode 内置分类器规则 JSON；--label 按前缀过滤；auto-mode config 查看叠加设置后的有效配置 |
| cli_cmd_auto_mode_reset | claude auto-mode reset 分类配置重置 | configuration-documentation | 从用户设置文件移除 autoMode 段恢复默认；需确认，-y 跳过；托管设置与 --settings 规则仍生效 |
| cli_cmd_daemon_logs | claude daemon logs 后台监督进程日志跟随 | configuration-documentation | 跟踪 ~/.claude/daemon.log 后台会话监督进程日志，新行实时输出，Ctrl+C 停止 |
| cli_cmd_daemon_run | claude daemon run 前台运行监督进程 | configuration-documentation | 在当前终端前台运行后台会话监督进程并打印日志 |
| cli_cmd_daemon_status | claude daemon status 监督进程状态诊断 | configuration-documentation | 输出监督进程状态、版本、socket 目录与 worker 数量；未运行退出码 1 |
| cli_cmd_daemon_stop | claude daemon stop 停止监督进程 | configuration-documentation | 停止监督进程及其托管会话；--keep-workers 保留后台会话供下一监督进程重连；--any 确认停止按需监督进程 |
| cli_cmd_doctor | claude doctor 安装与设置只读诊断 | configuration-documentation | 不启动会话即打印安装健康、设置文件校验错误、Remote Control 资格；会话内可修复的检查对应 /doctor |
| cli_cmd_import | claude import 跨代理配置导入 | configuration-documentation | 启动交互会话运行 /import，把其他编码代理的配置迁入；支持 --dry-run 与 --yes；部分云平台与关闭特性拉取时不可用 |
| cli_cmd_logs | claude logs 后台会话近期输出查询 | configuration-documentation | 打印指定后台会话的近期输出；可按 ID 或部分名称定位 |
| cli_cmd_mcp_login | claude mcp login MCP Server OAuth 登录 | configuration-documentation | 不打开交互 /mcp 面板运行指定 Server 的 OAuth 流程；覆盖 HTTP/SSE/claude.ai 连接器；--no-browser 在 SSH 下输出授权 URL |
| cli_cmd_mcp_logout | claude mcp logout 清除 MCP Server OAuth 凭证 | configuration-documentation | 清除指定 MCP Server 已存储的 OAuth 凭证 |
| cli_cmd_respawn | claude respawn 重启后台会话 | configuration-documentation | 重启运行中或已停止的后台会话并保留对话；--all 重启全部运行中会话，用于加载更新后的二进制 |
| cli_cmd_stop | claude stop / kill 停止后台会话 | configuration-documentation | 停止指定后台会话；kill 为别名 |
| cli_cmd_self_hosted_runner | claude self-hosted-runner 自托管环境注册进程 | configuration-documentation | 注册本机或容器到自托管环境并托管云会话；setup 引导操作、doctor 诊断部署、orchestrator 派生下按需 runner |
| cli_cmd_setup_token | claude setup-token CI/脚本长生命周期令牌生成 | configuration-documentation | 生成供 CI 与脚本使用的长生命周期 OAuth 令牌；令牌打印到终端不落盘；需 Claude 订阅 |
| cli_cmd_ultrareview | claude ultrareview 非交互代码审查 | configuration-documentation | 非交互运行 ultrareview；发现打印到 stdout，成功退出 0 失败 1；--json 原始载荷，--timeout 覆盖默认 45 分钟，--post 把结论发到 PR |
| cli_cmd_gateway | claude gateway 自托管 Claude apps 网关服务 | configuration-documentation | 启动自托管网关服务器，供管理员在 Bedrock/Vertex/Foundry 前部署 SSO 与策略；需 --config 指定 gateway.yaml |
| wf_find_relevant_code | 定位相关代码（探索式窄化提问流程） | configuration-documentation | 先宽后窄的探索流程：概览问题切入，再针对架构模式、数据模型、认证等具体区域深挖；请求项目术语表 |
| wf_notes_noncode_folder | 笔记与非代码目录工作流 | configuration-documentation | Claude Code 可在笔记库、文档目录或 Markdown 集合中搜索、编辑、重组；.claude/ 目录与其他工具配置目录并存无冲突；文件每次工具调用时新鲜读取 |
| wf_schedule_options | 定时任务四类落点选择（云端/桌面/CI/会话内 loop） | configuration-documentation | 按运行位置选择：Cloud scheduled tasks 设备关机仍运行；Desktop scheduled tasks 访问本地文件；GitHub Actions 绑定仓库事件；/loop 在当前 CLI 会话内轮询，--resume/--continue 恢复未过期固定间隔循环 |
| cfg_managed_restrictive_exceptions | 托管优先级例外：限制性值覆盖托管设置 | configuration-documentation | 少数限制类键允许更低作用域的限制性值覆盖托管设置，如禁用连接器、关闭 Artifact、隔离对等机器、阻断工作目录外读写、denyInsteadOfPrompting；版本要求按各键记录 |
| team_experimental_flag | Agent Teams 实验开关 CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS | configuration-documentation | 团队协作默认关闭；settings.json env 或环境变量置 1 启用；启用后 Claude 自行命名的子代理可能以 teammate 形式启动；teammate 派生须交互会话，-p 非交互与 Agent SDK 不派生队友 |
| team_panel_ui | 代理面板：队友选择/消息/空闲折叠显示 | configuration-documentation | 主会话终端代理面板列出队友；上下箭头选择、Enter 打开 transcript 并直接发消息、Esc 清除选择或中断当前回合；空闲队友超过三个折叠为计数行；全部空闲 30 秒后隐藏 |
| team_task_claim_mode | 任务分派模式：Lead 指派与队友自认领 | configuration-documentation | Lead 显式指派任务；队友完成后可自行认领下一个未分配、未阻塞任务；无 Task 工具的代理改用消息协调；依赖任务在前置完成后自动解除阻塞 |
| team_mailbox_validation | Mailbox 条目格式校验与写失败语义 | configuration-documentation | 邮箱为 JSON 文件；读取时校验条目格式，不符条目报错并剔除、有效消息照常投递；收件邮箱文件写成功才记为已发送，写失败（磁盘满/目录不可写）发件代理收到错误且消息未送达 |
| team_storage_layout | 团队本地存储布局：config.json 与 tasks 目录 | configuration-documentation | 团队配置 ~/.claude/teams/{team-name}/config.json（会话结束移除，含成员名称与 agent id，Lead 类型为 team-lead）；任务列表 ~/.claude/tasks/{team-name}/ 会话结束后留盘，保留期受 cleanupPeriodDays 控制；无项目级团队配置文件 |
| wf_pr_session_link | 会话与 PR 关联及 --from-pr 恢复 | configuration-documentation | gh pr create / glab mr create 或处理已有 PR 时会话链接到 PR；claude --from-pr <number> 打开筛选到该 PR 关联会话的选择器，也可在 /resume 选择器粘贴 PR URL |
| wf_file_mention | @ 文件/目录/MCP 资源引用语法与限制 | configuration-documentation | @ 前缀把文件内容纳入对话（Read 默认 25000 token，大于 256KB 文本不纳入）；目录引用仅列文件清单；同时带上文件目录及父目录 CLAUDE.md；CLAUDE_CODE_DISABLE_FILE_MENTIONS=1 可关闭内容注入；@ 引用不触发 PreToolUse Hook |
| wf_spawn_model_choice | 队友模型选择优先级（派生提示指定优先） | configuration-documentation | 队友模型按派生提示中为该队友指定的模型最先适用；其余按子代理模型解析顺序；可在派生指令中直接指定每个队友使用的模型 |
| feat_commit_attribution_off | settings attribution:false 隐藏提交与 PR 署名 | configuration-documentation | settings.json 中 attribution 置 false 隐藏所有提交和 PR 署名；旧版 CLI 会跳过含该对象的设置文件，跨版本共享文件时保留对象形式 |
| feat_fast_mode_remote | Remote 会话 Fast mode（host 设置或 /fast） | capability-derived | 云端与自托管 runner 的远程会话支持快速模式；主机 fast-mode 设置或会话内 /fast 在组织允许时生效；关闭与组织禁用状态有独立反馈路径 |
| feat_plugin_eval | claude plugin eval 插件评测套件运行 | configuration-documentation | 运行插件 eval 测试套件并得到可复现的评分结果，输出 JSON 与 HTML 报告 |
| feat_output_style | /output-style 输出风格列表与切换 | configuration-documentation | 列出并切换输出风格；支持 Remote Control 以及云端和其他无头会话 |
| feat_bash_edit_diff | Bash 工具结果附带文件改动 diff（bashEditDiffEnabled） | configuration-documentation | Bash 命令处理文件编辑时，工具结果附带该命令改动文件的 diff；受 bashEditDiffEnabled 设置控制 |
| feat_otel_repo_attributes | OTel 指标事件仓库属性标记 OTEL_METRICS_INCLUDE_REPOSITORY | configuration-documentation | 环境变量为 OpenTelemetry 指标与事件打上 vcs.* 仓库属性；提交事件在 OTEL_LOG_TOOL_DETAILS 下带 vcs.ref.head.* 属性 |
| feat_max_effort_level | maxEffortLevel 设置限制努力级别上限 | configuration-documentation | 顶层或 modelSettings 内分模型设置；对所有提供商（含 Bedrock/Vertex/Foundry）限制 effort level 上限；用户仍可选更低级别 |
| feat_system_prompt_snapshot | --system-prompt-snapshot off 每请求新鲜渲染提示词 | configuration-documentation | 关闭后每个请求重新渲染系统提示词，不复用会话记录的提示词；用于提示词文本迭代调试 |
| feat_subagent_omit_claude_md | 子代理 omitClaudeMd 跳过用户/项目/本地 CLAUDE.md | configuration-documentation | agent frontmatter 与 --agents JSON 支持 omitClaudeMd；自定义与插件子代理运行时不加载用户、项目、本地 CLAUDE.md；托管策略文件仍加载 |
| feat_third_party_provider | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | configuration-documentation | Terminal CLI、VS Code、JetBrains 支持第三方提供商；模型通道经 ANTHROPIC_BASE_URL 或云厂商网关配置 |
| chan_allowlist | 频道插件白名单与托管开关（channelsEnabled / allowedChannelPlugins） | configuration-documentation | channelsEnabled 为总开关；allowedChannelPlugins 可替换官方白名单，限定插件与 marketplace；Team/Enterprise 需 Owner 启用 |
| chan_permission_relay | 频道权限提示远程转发（permission relay） | configuration-documentation | 声明该能力的频道可把离线期间的权限审批提示转发给远端，由白名单发送者批准或拒绝；未声明则会话暂停等待本地响应 |
| wf_cli_pipe | CLI 管道非交互批处理（-p 输入流串联） | configuration-documentation | 日志/git diff 经管道喂给 claude -p 做摘要、翻译、安全审查；用于 CI、pre-commit 与批量处理；支持输出格式与 fan-out 模式 |
| wf_disable_file_mentions | @ 文件引用关闭开关（CLAUDE_CODE_DISABLE_FILE_MENTIONS） | configuration-documentation | 置 1 后 @ 文件/目录引用不再带入内容与目录清单，仅传路径由文件工具读取；v2.1.299+；配合 Read deny 规则控制读取范围 |
| wf_self_capability_qa | 基于文档的自身能力问答（/powerup 交互课程） | capability-derived | Claude 可依据当前官方文档回答自身功能与限制；/powerup 提供带动画演示的交互式课程 |
| mcp_status_tools_fetch | MCP 状态：已连接但工具列表获取失败 | capability-derived | 服务器连通但无法列出工具；经 claude mcp get <name> 查看错误详情 |
| mcp_status_disabled | MCP 状态：项目内禁用（disabledMcpServers） | capability-derived | 服务器被项目 disabledMcpServers 列表关闭；可经 /mcp 重新启用，无需移除配置 |
| mcp_status_blocked_policy | MCP 状态：被企业托管策略阻止 | capability-derived | 组织策略封禁该服务器时不发起连接；需管理员确认策略来源 |
| mcp_config_fields | MCP 配置条目字段：HTTP url / stdio command+args | configuration-documentation | .mcp.json 与 CLI 配置按类型区分字段：HTTP 服务器用 url 端点；stdio 服务器用 command 与 args 启动程序 |
| bp_claude_md_scope | CLAUDE.md 写入范围原则：只记录代码读不到的信息 | configuration-documentation | 可从仓库代码找到且模型会主动查找的内容不写入；只保留会议决策、部署流程、测试环境变量、反复纠正过的规则等仓库外或难挖掘信息 |
| bp_prompt_specificity | 具体提示词写法：文件、症状、验收标准前置 | configuration-documentation | 提示词命名文件、描述症状、写明修复验收标准；偏好的方案选择也需前置说明；已有素材用 @ 文件、截图或管道输入直接交给模型 |
| bp_effort_control | 推理强度由 effort level 控制，普通措辞不提升档位 | configuration-documentation | think step by step / be thorough 属普通提示文本，只在当前 effort 设定内微调；推理深度由 effort level 控制；ultrathink 可单轮请求更深推理而不改 effort 设定 |
| bp_worktree_include | .worktreeinclude 工作tree复制文件清单 | configuration-documentation | 仓库根目录 .worktreeinclude（语法同 .gitignore）列出需复制到每个新建 worktree 的 gitignore 文件，如 .env；仅适合小文件，目录复制改用 worktree.symlinkDirectories 设置 |
| bp_batch_migrate | /batch 大规模机械改动拆分工作流 | capability-derived | 跨多文件的大型机械改动由 /batch 拆为 5–30 个单元并先展示计划；批准后每个单元独立 worktree，分别开 PR 或汇报结果 |
| plugin_load_layers | 插件加载三层：设置清单 / 磁盘缓存 / 会话加载 | configuration-documentation | 设置记录已添加市场与启用插件；~/.claude/plugins/ 存放拉取安装内容；会话启动时加载或经重载生效；各层有优先级规则 |
| plugin_install_scope | 插件安装作用域：用户 / 项目 / 本地 | configuration-documentation | 用户级本机全部项目启用；项目级经提交的 .claude/settings.json 对仓库协作者启用，各自本机安装；本地级仅当前仓库对当前用户启用；云会话不加载本地设置中的插件 |
| plugin_footprint_context | 插件上下文占用与用量计费 | capability-derived | 启用插件的每个可自主调用 skill/agent/command，其名称与描述每轮进入上下文；对应 token 计入用量并压缩上下文空间；可在市场页或安装后查看占用，闲置插件可禁用 |
| bp_determinism_split | 指令确定性分层：模型决策 vs harness 强制 | configuration-documentation | 非确定性指令（prompt/CLAUDE.md/skill）由模型理解并遵循，无强制保证；确定性配置（Hook、deny 规则、托管设置）由 harness 每次强制执行 |
| bp_goal_condition | /goal 目标条件检查（独立模型逐轮校验完成条件） | configuration-documentation | /goal 设定完成条件，独立模型在每轮后对照会话校验；未满足则继续运行，主要用于后台长任务防止带进度摘要提前结束 |
| bp_stop_hook_enforce | Stop Hook 强制收尾检查（退出码 2 送回继续） | configuration-documentation | Claude 试图结束回合时运行 Stop Hook 脚本；脚本退出码 2 把 Claude 送回继续工作；由 harness 强制执行，直到检查通过或达到阻塞上限 |
| bp_code_review_subagent | /code-review 独立子代理评审（未见对话历史） | configuration-documentation | 在全新子代理中评审 diff，未见过产生代码的推理过程，不受既有思路影响；属于独立审查而非任务委派 |
| bp_unattended_precheck | 无人值守运行五项前置检查 | configuration-documentation | 放开任务前确认：完成标准明确、可自检、可触范围受限、有停止上限（max-turns/max-budget）、结果去向与人工审批人；对应后台长任务风险控制 |
| bp_turn_budget | 回合数与花费上限（--max-turns / --max-budget-usd / spend limit） | configuration-documentation | 非交互运行可设置回合上限与美元预算上限，配合托管花费限额；作为无人值守任务的停止边界 |
| bp_ultrathink_turn | ultrathink 单回合深度推理提示词 | configuration-documentation | 仅作用于当前单回合的深度推理，不改变全局 effort 设置；与 /effort 级别控制区分 |
| bp_self_check_passfail | 可运行的 pass/fail 自检闭环（测试/构建退出码/lint/截图比对） | configuration-documentation | 给 Claude 可读取结果的可执行检查（测试、构建退出码、linter、fixture diff、截图比对）；Claude 自行修复后复跑，无需人工盯守 |
| chan_webhook_receiver | 频道 Webhook 接收：CI/错误追踪/部署流水线事件推入会话 | capability-derived | 外部服务 webhook 到达已打开本地文件与调试记忆的运行中会话；区别于普通 MCP Server 的按需查询，频道主动推送事件 |
| wf_powerup_lesson | /powerup 交互式功能演示课程 | configuration-documentation | 运行 /powerup 打开带动画演示的交互教学，展示 Claude Code 功能用法；区别于基于文档的自身能力问答 |
| wf_monorepo_overview | Monorepo / 大型仓库概览流程 | configuration-documentation | 大型代码库先取高层概览，再按子目录窄化提问；项目词汇表与编码约定单独询问；大型仓库配置见官方 monorepos 子页（本轮不可达未入库细节） |
| wf_bug_repro_trace | 错误复现与堆栈追踪工作流 | configuration-documentation | 修复 Bug 时先提供复现命令与堆栈、复现步骤、间歇性或稳定特征；再由 Claude 给修复建议并落盘验证 |
| wf_refactor_incremental | 小步可测重构工作流 | configuration-documentation | 识别旧 API → 给现代模式建议 → 保持行为兼容地改动 → 跑测试验证；重构以小而可测的增量推进 |
| wf_test_edge_cases | 边界条件测试补全工作流 | configuration-documentation | 定位未覆盖函数 → 生成测试脚手架 → 补错误条件、边界值、异常输入等边界用例；测试风格沿用项目既有框架与断言模式 |
| wf_pr_glab_mr | GitLab MR 创建（glab mr create） | configuration-documentation | 除 gh pr create 外，Claude 也可经 glab mr create 创建 GitLab MR；会话与 PR/MR 关联后可凭编号或 URL 在选择器中恢复 |
| wf_attach_image_modes | 图片上下文三种附加方式 | configuration-documentation | 拖拽到窗口、CLI 粘贴（Ctrl+V；Windows/WSL 为 Alt+V）、直接给图片路径；会话内可附多张图片作为视觉上下文 |
| wf_docs_style | 文档补全风格指定工作流 | configuration-documentation | 补文档时指定风格（JSDoc/docstrings 等）、要求示例、优先覆盖公开 API、接口与复杂逻辑；先识别未文档化代码再生成并核对 |
| set_env_block | 设置文件 env 块（普通键，走优先级栈） | configuration-documentation | settings 文件内 env 块是普通设置键，按托管 > 命令行 > 项目本地 > 共享项目 > 用户的优先级栈处理；与独立环境变量配对规则不同 |
| set_env_var_pair | 环境变量与设置键配对覆盖规则 | configuration-documentation | 环境变量不在优先级栈层级内；成对存在时按配对规则判定：如 ANTHROPIC_MODEL 覆盖任何文件的 model 键，ANTHROPIC_DEFAULT_MODEL 仅在文件未设置 model 时生效 |
| set_except_disable_connectors | 托管优先级例外：disableClaudeAiConnectors | configuration-documentation | 安全敏感例外键：任意作用域 true 可覆盖托管 false；同类例外含 isolatePeerMachines、读写目录阻断、denyInsteadOfPrompting、autoMode.classifyAllShell、maxEffortLevel 最低上限等 |
| set_managed_model_lock | 托管模型锁定 availableModels / deniedModels | configuration-documentation | 托管 model 只是起始默认值，锁定由 availableModels 与 deniedModels 承担；托管清单生效时用户/项目/本地追加条目被忽略，非托管作用域数组照常合并 |
| set_provider_host_override | 宿主嵌入应用模型配置覆盖（PROVIDER_MANAGED_BY_HOST） | configuration-documentation | 嵌入 Claude Code 的应用设置 CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST 后，其模型配置覆盖各托管来源的 model/fallbackModel/modelPicker/modelOverrides 及托管 env 块内模型选择变量 |
| set_config_global_file | ~/.claude.json 全局自持状态文件 | configuration-documentation | Claude Code 自行写入的第五个文件，不需用户编辑；存放账户信息、MCP 配置、项目级信任决策等状态与 /config 写入的全局配置键 |
| set_key_isolate_peer_machines | isolatePeerMachines 跨机器会话隔离提示 | configuration-documentation | 另一台机器上的会话向本机发消息前先询问；作用域 Any file；属代理/会话/worktree 分组 |
| set_key_language | language 响应语言设置键 | configuration-documentation | 让 Claude 以非英语语言回复；作用域 Any file；模型与响应分组 |
| set_key_theme | theme 界面颜色主题键 | configuration-documentation | auto/dark/light/色盲友好/ANSI/自定义主题；自定义主题来自 ~/.claude/themes 或插件；作用域 Any file |
| set_key_time_format | timeFormat 界面时间格式键 | configuration-documentation | 12/24 小时制、UTC 或 strftime 模式；作用域 Any file；界面与终端分组 |
| set_key_verbose | verbose 完整工具输出键 | configuration-documentation | true 时内联显示每次工具调用完整输入输出；默认折叠为摘要；viewMode 优先；可由 --verbose 单会话覆盖 |
| set_key_view_mode | viewMode 会话视图模式键 | configuration-documentation | default/verbose/focus 三种启动视图；粘性 /focus 选择与该键优先于 verbose |
| set_key_editor_mode | editorMode 输入键绑定模式 | configuration-documentation | normal 标准绑定或 vim 模式（NORMAL/INSERT/VISUAL）；/config 中 Editor mode 写入用户设置 |
| set_key_skill_overrides | skillOverrides 技能可见性覆盖键 | configuration-documentation | 按技能名映射 on/name-only/user-invocable-only/off；不编辑 SKILL.md 即可隐藏或折叠技能；/skills 菜单写入项目本地设置 |
| set_key_sync_skills | syncClaudeAiSkills 账号技能同步开关 | configuration-documentation | false 停止下载 claude.ai 账号启用的同步技能并停止加载已同步副本；仅 honor false；作用域 User/local/managed |
| set_key_allowed_channel_plugins | allowedChannelPlugins 频道插件白名单键 | configuration-documentation | 托管作用域；按 marketplace+plugin 限定可向会话推消息的频道插件；空数组阻断全部频道插件，开发频道除外 |
| set_key_blocked_marketplaces | blockedMarketplaces 插件市场屏蔽名单 | configuration-documentation | 组织层面屏蔽插件市场来源；Claude Code 加载时检查该屏蔽列表 |
| set_key_model_settings_entry | modelSettings 分模型条目字段（effortLevel/maxEffortLevel/autoCompactWindow） | configuration-documentation | 按模型规范名映射 effortLevel、maxEffortLevel、autoCompactWindow；模型级条目优先于同文件顶层同名键；别名/日期后缀/[1m] 匹配同一条目 |
| wf_pr_review_refine | PR 描述完善与风险提示流程 | configuration-documentation | 生成 PR 后可要求补充上下文与安全改进说明；提交前应人工评审并请 Claude 标出潜在风险与注意事项 |
| wf_image_drag_paste | 图片拖放/粘贴/路径三种附加方式细节 | configuration-documentation | 拖放入窗口、Ctrl+V（Windows/WSL Alt+V）粘贴、或提供图片路径；支持多图；引用链接 Cmd/Ctrl+Click 在查看器打开 |
| wf_mention_context_budget | @ 引用 token 预算与大小上限 | configuration-documentation | 单文件在 Read 工具默认 25000 token 限额内纳入；大于 256KB 文本文件不纳入；目录引用只列文件清单不含内容；@ 引用附带目录及父目录 CLAUDE.md |
| wf_mention_hook_gap | @ 引用不触发 PreToolUse Hook 的边界 | configuration-documentation | @ 直接纳入文件时不产生工具调用，PreToolUse Hook 不运行；需管控读取路径时用 Read deny 规则或关闭文件引用 |
| wf_plan_mode_toggle | 计划模式会话内切换（Shift+Tab） | configuration-documentation | 除 --permission-mode plan 外，会话内按 Shift+Tab 循环到状态栏显示 plan mode on；批准前不写盘 |
| setting_cross_session_inbound | crossSessionInbound 跨会话入站接收档位 | configuration-documentation | accept < hold < refuse 从严档位；项目/本地文件中更严的值覆盖托管、--settings 与用户值；非更严值被忽略 |
| setting_sync_ai_plugins | syncClaudeAiPlugins 与 claude.ai 插件同步开关 | configuration-documentation | false 可来自托管/--settings/用户/项目本地任一来源，覆盖托管 true；项目文件中的 false 被忽略 |
| setting_artifact_tool | enableArtifact / disableArtifact Artifact 工具开关 | configuration-documentation | false 或 disableArtifact:true 来自任一来源即关闭，且托管 true 无法重新打开；v2.1.242 起 |
| setting_auto_classify_all_shell | autoMode.classifyAllShell 全部 shell 命令分类开关 | configuration-documentation | true 来自用户设置或 --settings 覆盖托管 false |
| setting_remote_control_startup | remoteControlAtStartup 启动时遥控连接开关 | configuration-documentation | false 来自项目/本地设置覆盖托管 true；项目或本地的 true 被忽略 |
| setting_use_auto_mode_plan | useAutoModeDuringPlan 计划模式内自动模式开关 | configuration-documentation | false 来自托管/--settings/用户/项目本地覆盖托管 true；项目文件中的 false 被忽略 |
| setting_advisor_model | advisorModel 服务端顾问模型配置 | configuration-documentation | --advisor 标志按会话覆盖该设置；取值可为别名 fable/opus/sonnet 或完整模型 ID；fable 需对应访问权限 |
| cloud_settings_scope | 云会话设置可达范围规则 | configuration-documentation | 项目内云线程不读取仓库 settings.json 的权限规则/hooks/env；多仓库托管环境只读 enabledPlugins 与 extraKnownMarketplaces；用户与项目本地设置不读；设备托管文件不达云会话，服务端托管设置可达 |
| cap_code_mode | Code Mode 代码模式（实验特性，JS 批量工具调用） | capability-derived | 实验特性：Claude 编写一段 JavaScript 在会话内一次发起多个工具调用；默认关闭；REPL 工具仅在 Code Mode 开启时可用；会话只能在 Code Mode 开启状态下恢复 |
| code_mode_limits | Code Mode 限制：恢复条件、长代码十分钟上限、Hooks 默认拒绝 | capability-derived | Code Mode 会话仅可在开启状态恢复；非后台代码最长运行十分钟；PreToolUse hook 不匹配时默认拒绝工具调用；仅终端交互会话可用，VS Code 面板/桌面应用/云会话不支持 |
| env_code_mode | CLAUDE_CODE_EXPERIMENTAL_CODE_MODE 环境变量开关 | configuration-documentation | Code Mode 开启开关：shell 导出或用户设置置 1；任一位置置 0 即关闭；恢复旧 Code Mode 会话时须保持变量为 1 |
| setting_disable_connectors | disableClaudeAiConnectors 托管例外键 | configuration-documentation | 任意作用域 true 即生效，即使托管源设为 false；限制 claude.ai 连接器接入 |
| setting_artifact_toggle | enableArtifact / disableArtifact Artifact 工具开关例外键 | configuration-documentation | 任意作用域 false 或 disableArtifact:true 生效，即使托管源设 true；一旦关闭无法再由其他设置重新打开；需 v2.1.242+ |
| setting_isolate_peer | isolatePeerMachines 对等机器隔离例外键 | configuration-documentation | 任意作用域 true 生效，覆盖托管 false；隔离本机其他对等 Claude Code 机器 |
| setting_block_reads | blockReadsOutsideWorkingDirectories 工作区外读阻断例外键 | configuration-documentation | 任意作用域 true 生效，覆盖托管 false；需 v2.1.257+ |
| setting_deny_instead_prompt | denyInsteadOfPrompting 例外键（用户/命令行作用域） | configuration-documentation | ~/.claude/settings.json 或 --settings 中 true 生效，覆盖托管 false；需 v2.1.319+ |
| setting_classify_all_shell | autoMode.classifyAllShell 全 Shell 分类例外键 | configuration-documentation | 用户设置或 --settings 中 true 生效，覆盖托管 false；auto 模式对全部 Shell 命令走分类器 |
| setting_remote_startup | remoteControlAtStartup 启动遥控例外键（项目/本地作用域） | configuration-documentation | .claude/settings.json 或本地文件 false 生效，覆盖托管 true；项目/本地 true 被忽略 |
| setting_cross_inbound | crossSessionInbound 跨会话入站严格值例外键 | configuration-documentation | accept < hold < refuse 严格度阶梯；项目/本地更严格值覆盖托管、--settings 与用户值；非更严格值被忽略 |
| setting_autocompact_plan | useAutoModeDuringPlan 计划模式 auto 例外键 | configuration-documentation | 托管/--settings/用户/本地任一 false 生效，覆盖获胜托管源 true；项目 settings.json 的 false 被忽略 |
| setting_sync_skills | syncClaudeAiSkills 技能同步例外键 | configuration-documentation | 任一来源 false 生效，覆盖获胜托管源 true；项目 settings.json 的 false 被忽略 |
| setting_sync_plugins | syncClaudeAiPlugins 插件同步例外键 | configuration-documentation | 任一来源 false 生效，覆盖获胜托管源 true；项目 settings.json 的 false 被忽略 |
| setting_max_effort | maxEffortLevel 推理强度上限最低值例外键 | configuration-documentation | 任意作用域（含 --settings）更低上限生效，覆盖托管更高上限；取最低上限；需 v2.1.267+ |
| setting_host_provider_managed | 宿主嵌入应用模型配置覆盖（CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST） | configuration-documentation | 嵌入 Claude Code 的宿主应用置该标志后，其模型配置覆盖各托管源的 model/fallbackModel/modelPicker/modelOverrides 及托管 env 中的模型选择变量 |
| mcp_tool_search_threshold | MCP 工具搜索阈值模式 ENABLE_TOOL_SEARCH=auto / auto:N | configuration-documentation | auto 阈值模式：工具定义合计低于上下文窗口 10% 时前置加载，达到 10% 以上启用工具搜索；auto:N 自定义百分比 0-100；false 全部前置加载；旧模型与部分云部署不支持工具搜索 |
| wf_overview_broad_to_narrow | 代码库概览：宽泛提问到窄化组件的探索顺序 | configuration-documentation | 先求高层概览，再逐层下钻架构模式、数据模型、认证流程；先宽后窄，可索取项目术语表 |
| wf_pr_summary_review | PR 创建：变更摘要 → 生成 PR → 评审完善描述与风险提示 | configuration-documentation | 先汇总模块变更，再生成 PR；提交前评审生成内容并要求高亮潜在风险；会话经 gh pr create / glab mr create 或既有 PR 工作关联 |
| wf_delegate_research | 委派研究给子代理：只回传结论以保持主上下文清洁 | configuration-documentation | 大型代码库探索在子代理独立上下文读文件，仅汇报摘要；衔接子代理委派模式 |
| cfg_config_menu_save_targets | /config 选项落盘位置分流（用户设置 / 项目本地 / 全局状态文件） | configuration-documentation | /config 多数选项写入 ~/.claude/settings.json；输出风格写入 .claude/settings.local.json；全局配置选项写入 ~/.claude.json；菜单仅列个人常用项，不覆盖全部设置键 |
| cfg_model_picker_unsaved | /model 选择器 s 键切换不保存为用户默认 | configuration-documentation | /model 选择器中按 s 仅切换当前会话模型，不写入用户默认；/model 正常保存的值作为新会话默认；effort 同理区分会话级与默认保存 |
| env_nonstreaming_timeout_retries | CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES 超时重发上限 | configuration-documentation | 环境变量：限制非流式兜底请求超时后的重复重发次数，防止超时请求无限重试。 |
| feat_set_model_mid_session | 会话中途切模型 set_model / Agent SDK setModel 窗口沿用修复 | changelog-derived | SDK setModel 等 set_model 请求切换模型后，新模型应正确应用输出 token 上限与自动压缩窗口，而非沿用内置默认值。 |
| feat_otel_resource_attributes | telemetry.resource_attributes 固定标签（网关/Desktop/登录会话） | changelog-derived | Claude apps gateway 配置项，为 Claude Desktop 与 /login 会话的遥测打上固定标签。 |
| feat_insights_auto_mode | /insights 自动模式权限提示估算建议 | changelog-derived | 分析近期会话，估算自动模式可代为处理多少权限提示，给出 auto mode 建议。 |
| feat_artifact_watch_limit | Artifact 同时可监听发布数量上限（5 → 10） | changelog-derived | 一个会话可同时监听最多 10 个已发布 Artifact 的外部重发布，此前上限为 5。 |
| settings_strict_json | 设置文件严格 JSON 语法与 Settings Error 报告 | configuration-documentation | 设置文件不允许 // 注释或尾逗号；语法错误在下次启动报告为 Settings Error |
| settings_managed_sources_combine | 托管来源合并规则（availableModels 等列表不跨托管源合并） | configuration-documentation | 托管设置间列表不合并，按来源优先级取其一；非托管作用域数组照常合并；嵌入宿主提供模型列表时另有例外 |
| settings_repo_file_scope | 仓库共享设置文件的作用域键限制 | configuration-documentation | 标记 User/local/managed 等作用域的键不从 .claude/settings.json 生效；Global config 键仅来自 ~/.claude.json；env 块内遥测导出变量同样受限 |
| settings_cowork_policy | Cowork 桌面会话策略读取规则 | configuration-documentation | 桌面应用内 Cowork 会话不从 claude.ai 控制台拉取服务器托管设置；读取部署到设备的策略，除非组织配置 requireCoworkFullVmSandbox |
| settings_cloud_thread_scope | 云会话线程设置可达范围 | configuration-documentation | 项目云线程中仓库 .claude/settings.json 的权限规则、hooks、env 均不生效；云会话配置改环境变量；CLAUDE.md、skills、MCP、插件、凭证随设置携带 |
| settings_config_dir | CLAUDE_CONFIG_DIR 自定义配置目录 | configuration-documentation | 设置、会话历史、插件存储到指定目录；Windows 下 ~/.claude 对应 %USERPROFILE%\.claude |
| wf_bug_repro_stacktrace | 错误修复流程：复现命令与堆栈追踪输入 | configuration-documentation | 向代理提供复现命令、堆栈、复现步骤与是否间歇性；先给修复建议再应用改动 |
| wf_refactor_small_steps | 小步可测重构流程与向后兼容要求 | configuration-documentation | 识别遗留 API → 建议重构方案 → 保持行为不变应用改动 → 跑测试验证；按小步可测增量推进，必要时保持向后兼容 |
| wf_test_style_match | 测试生成匹配项目既有模式与边界用例 | configuration-documentation | 代理参照现有测试文件的框架、断言风格生成用例；可要求补充错误条件、边界值、异常输入等易遗漏场景 |
| wf_notes_vault | 笔记与非代码目录工作流 | configuration-documentation | 可在笔记库、文档目录或 Markdown 集合中运行，搜索编辑重组内容；.claude/ 与 CLAUDE.md 与其他工具配置目录共存；文件每次工具调用时新鲜读取 |
| env_web_fetch_disable | CLAUDE_CODE_DISABLE_WEB_FETCH 关闭 WebFetch 工具开关 | configuration-documentation | 环境变量置位后禁用 WebFetch 工具；2.1.287 changelog 新增 |
| flag_desktop_open | claude --desktop 在当前目录或指定会话打开桌面应用 | configuration-documentation | --desktop 启动桌面应用；可配合 --continue / --resume <id> 打开既有会话；2.1.287 新增 |
| setting_max_prose_width | maxProseWidth 宽终端正文宽度上限 | configuration-documentation | 限制 Claude 散文在宽终端中的排版宽度；表格与代码块保持全宽；2.1.282 新增 |
| setting_max_mcp_desc_len | CLAUDE_CODE_MAX_MCP_DESCRIPTION_LENGTH MCP 描述长度上限 | configuration-documentation | 调整会话内所有 MCP 服务器工具描述与服务器指令的 2048 字符上限；2.1.282 新增 |
| setting_load_test_mode | load_test_mode 网关配置块（请求构造签名但不发上游） | configuration-documentation | Claude apps 网关 opt-in 配置：请求被构造与签名但不发送上游，客户端收到 canned 回复，用于部署压测；2.1.283 新增 |
| gateway_readiness_grace | store.readiness_grace_seconds 网关就绪宽限时长 | configuration-documentation | Claude apps 网关配置：/readyz 在 Postgres 短故障（如故障切换）期间保持就绪的宽限秒数；2.1.282 新增 |
| gateway_prompt_id_header | x-claude-code-prompt-id 网关提示头（按用户提示分组请求） | capability-derived | 2.1.283 新增网关提示头，供 LLM 网关将服务同一用户提示的请求分组；随 CLAUDE_CODE_GATEWAY_HINT_HEADERS=1 opt-in |
| otel_tool_output_span | tool.output OTel span 事件纳入 MCP/WebFetch/WebSearch 输出 | capability-derived | OTEL_LOG_TOOL_CONTENT=1 时，MCP 工具、WebFetch、WebSearch 输出进入 tool.output span 事件；2.1.283 新增 |
| otel_hook_exec_size | hook_execution_complete 事件记录 Hook 输出体积与超限落盘数 | capability-derived | Hook 执行完成 OTel 事件新增输出大小与超大输出保存到文件的数量；2.1.282 新增 |
| cmd_doctor_prompt_audit | /doctor prompt-audit（别名 /checkup prompt-audit）提示词审计 | configuration-documentation | 审计 CLAUDE.md 文件、技能、代理与命令中为旧模型编写的提示模式；2.1.283 新增 |
| cmd_status_telemetry_notice | 启动通知与 /status、doctor 中被忽略的遥测变量清单 | capability-derived | 启动通知及 /status、claude doctor 条目列出项目设置文件中被忽略或关闭遥测的变量；2.1.282 新增 |
| guide_troubleshooting | Troubleshooting 常见问题排障指南 | documentation-public | 官方文档排障章节，汇集安装、登录、会话、工具等常见问题的解决方案；文档导航条目 |
| setting_host_managed_settings | 宿主嵌入 managedSettings 策略选项（SDK 传入） | configuration-documentation | 嵌入宿主应用经 SDK managedSettings 选项下发策略；与 claude.ai 控制台、MDM/managed-settings.json 同属托管设置来源层 |
| setting_cowork_sandbox_policy | Cowork 桌面会话策略读取与 requireCoworkFullVmSandbox | configuration-documentation | 桌面 Cowork 会话默认读取部署到本机的策略；若组织桌面配置设置 requireCoworkFullVmSandbox，则改取服务器托管设置 |
| setting_repo_key_trust_gate | 仓库共享设置键的信任门禁（allow/additionalDirectories/marketplace/env） | configuration-documentation | permissions.allow、additionalDirectories、extraKnownMarketplaces 及多数 env 值在队友信任目录前不生效；deny 与 ask 规则即时生效 |
| mcp_bare_elicitation_capability | MCP bareElicitationCapability 配置项（URL 提示兼容） | configuration-documentation | 2025-11-25 协议 MCP 服务器 URL 提示（如登录）；升级后服务器无法连接时，在其 MCP 配置条目加 bareElicitationCapability: true |
| feat_plugin_live_reload | 插件安装/启停菜单关闭即生效，无需 /reload-plugins | capability-derived | 2.1.269 改进：/plugin 内安装、启用或禁用在关闭菜单时生效；/reload-plugins 命令此后不再需要 |
| setting_gateway_discovery_timeout | CLAUDE_CODE_GATEWAY_MODEL_DISCOVERY_TIMEOUT_MS 网关模型发现超时 | configuration-documentation | 扩展 LLM 网关 /v1/models 发现超时（默认 3 秒）；网关模型列表拉取慢时调大该毫秒值 |
| feat_agents_view_n_filter | 代理视图 n:<text> 名称与任务过滤（Enter 最佳匹配） | capability-derived | 2.1.287 新增 agents 视图 n: 过滤器，匹配会话名与任务；折叠分组内显示匹配项，Enter 打开最佳匹配会话；Ctrl+F 搜索同规则 |
| feat_bg_limit_unattended_only | 后台命令时限仅无人值守会话（-p/SDK/CI/云）适用 | capability-derived | 2.1.289 变更：后台命令时间限制只施加于无人值守会话；终端、桌面应用与 VS Code 会话无该时限 |
| feat_interrupted_hint_queue | 中断行提示：ctrl+enter 排队消息后的替代操作提示 | capability-derived | 2.1.289 修复：ctrl+enter 发送排队消息后，Interrupted 行不再显示错误的 “What should Claude do instead?” 提示 |
| mcp_always_load_false | MCP alwaysLoad:false 服务器首回合不阻塞等待 | configuration-documentation | 云会话改进：新会话首回合不再等待配置 alwaysLoad: false 的 stdio MCP 服务器；按需连接的服务器不阻塞首轮 |
| settings_disable_doctor_env | DISABLE_DOCTOR_COMMAND 关闭 /doctor 命令 | configuration-documentation | disableBundledSkills 开启后 /doctor 仍可键入；用该环境变量或 skillOverrides 中 "doctor":"off" 隐藏 |
| settings_managed_model_default | 托管 model 为起始默认而非锁定；锁定键 availableModels/deniedModels | configuration-documentation | 组织下发的 managed model 只是起始默认；模型锁定由 availableModels 与 deniedModels 两个键承担，--model 只能选组织允许的模型 |
| settings_env_block_ordinary | 设置文件 env 块为普通键、走优先级栈 | configuration-documentation | settings 文件内 env 块是普通设置键，遵循托管>命令行>项目本地>共享项目>用户的层级；环境变量本身不属于该层级，变量与设置键配对时按逐键规则决定先后 |
| feat_memory_cgroup | 进程内存上限分类排除（CLAUDE_CODE_TOOL_MEMORY_CGROUP_EXCLUDE） | configuration-documentation | 按进程种类（mcp/lsp/hooks/plugin/helper/agent）纳入或排除内存上限；未识别名称忽略；未设置时分类集由服务端配置下发；可阻断动作的权限门禁 Hook 及其调用的 MCP Server 始终排除在杀进程范围外 |
| feat_glob_gitignore | Glob 对 .gitignore 的忽略开关（CLAUDE_CODE_GLOB_NO_IGNORE） | configuration-documentation | Glob 默认不遵循 .gitignore，会列出被忽略文件；Grep 默认跳过 gitignored 文件；设置 CLAUDE_CODE_GLOB_NO_IGNORE=false 可让 Glob 遵循忽略规则；结果按修改时间排序并上限 100 个文件 |
| feat_task_tool_availability | Task 跟踪工具模型可用性与 TodoWrite 回退开关 | configuration-documentation | TaskCreate/Get/List/Update 默认仅在指定模型上提供，其他模型需 opt-in；TodoWrite 默认禁用以让位 Task 系列工具；CLAUDE_CODE_ENABLE_TASKS=0 可在具备任务跟踪工具的会话中重新启用 TodoWrite |
| feat_mcp_apps_ui_resource | MCP Apps UI 资源（宿主应用渲染页面，不列入资源枚举） | capability-derived | MCP Apps UI 资源是供宿主应用渲染的页面；ListMcpResourcesTool 枚举连接 Server 的普通资源时排除该类资源 |
| setting_managed_source | 托管设置来源：managed-settings.json / MDM / 服务端控制台 / 宿主 SDK | configuration-documentation | 托管策略四类来源：设备 managed-settings.json、MDM 或系统级策略、claude.ai 管理控制台或自托管网关下发、嵌入宿主经 SDK managedSettings 选项；托管键不被本地文件或 --settings 覆盖 |
| setting_env_pair_rule | 环境变量与设置键配对覆盖规则（非优先级层级） | configuration-documentation | 环境变量不属于设置优先级栈；成对存在时按配对规则决定先后：如 ANTHROPIC_MODEL 覆盖任意文件中的 model 键，ANTHROPIC_DEFAULT_MODEL 仅在文件未设置 model 时生效；env 块作为普通键走优先级栈 |
| setting_cloud_thread_settings | 云会话设置可达范围（项目线程 / 多仓库 / 用户本地排除） | configuration-documentation | 项目内云线程不读取仓库 .claude/settings.json 的权限规则、hooks、env；多仓库托管环境仅读各仓库 enabledPlugins 与 extraKnownMarketplaces；用户设置与项目本地设置不上云；设备托管文件不可达，服务端托管设置可达；自托管环境另读 runner 镜像内托管文件 |
| setting_list_merge | 列表型设置键跨作用域合并规则 | configuration-documentation | 列表型设置键在不同作用域之间合并而非整体覆盖；与标量键“高优先级覆盖低优先级”的取值方式不同；合并结果受托管例外规则约束 |
| tool_task_availability | 任务跟踪工具模型可用性与 opt-in 开关 | configuration-documentation | TaskCreate/Get/List/Update 与 TodoWrite 默认仅在指定模型族提供；其他模型可经 CLAUDE_CODE_ENABLE_TODO_TOOLS=1、--allowedTools 或 --tools 开启；后台/云会话对所有模型提供；CLAUDE_CODE_ENABLE_TASKS=0 回退 TodoWrite |
| cfg_enforce_avail | enforceAvailableModels 默认选择受允许列表约束 | configuration-documentation | 使 /model 的 Default 选项也落在 availableModels 允许名单内；默认前缀匹配不约束 Default，需配合此键 |
| cfg_fast_mode | fastMode 快速模式开关设置键 | configuration-documentation | true 在可用会话开启 fast mode；Fable 5.2 还需会话内 /fast；false 保持关闭；CLAUDE_CODE_DISABLE_FAST_MODE 可单会话关闭且此键无法重新打开 |
| cfg_model_overrides | modelOverrides 模型 ID 到提供商 ID 映射 | configuration-documentation | 把模型 ID 映射到第三方提供商 ID（如 Bedrock inference profile ARN）；按版本号路由调用 |
| env_powershell_tool | CLAUDE_CODE_USE_POWERSHELL_TOOL PowerShell 工具开关 | configuration-documentation | 有 Git Bash 的 Windows 会话中控制 PowerShell 工具启用（1）或关闭（0）；也可在 env 块设置；供 Bash deny 规则与 PowerShell 并列保留时使用 |
| env_enable_todo_tools | CLAUDE_CODE_ENABLE_TODO_TOOLS 任务工具跨模型开启变量 | configuration-documentation | 启动前导出可在所有模型与提供商上提供任务跟踪工具；后台/云会话不受此 opt-in 限制；与 CLAUDE_CODE_ENABLE_TASKS（回退 TodoWrite）分工不同 |
| tool_bash_output_limits | Bash/PowerShell 输出流式落盘与读回限额 | capability-derived | 命令输出流式写入工作文件，超 5 GB 被杀；成功结果内联约 30000 字符、失败约 10000 字符，超出后读回会话目录文件并截断；exit 1 仅特定 grep/find/diff/test/git 命令视为良性结果 |
| feat_mod_ui_selection | Mods $.ui.selection() 全屏选中文本读取 | capability-derived | 2.1.288：Mod 调用 $.ui.selection() 返回全屏模式下最近选中的文本；若选区位于单个 transcript 行内，同时返回该行 |
| feat_gh_api_builtin | 云会话内置 gh api（无 GitHub CLI 镜像） | capability-derived | 2.1.288：镜像内无 GitHub CLI 的云会话提供内置 gh api；修复文件名、jq 过滤或 GitHub 错误中的控制字符发到终端的问题 |
| feat_mcp_oauth_reauth | 工具调用中 MCP 追加 OAuth 作用域的重新授权提示 | capability-derived | 2.1.288：MCP Server 在工具调用期间要求更多 OAuth scope 时，弹出重新认证提示 |
| feat_code_review_max_findings | /code-review --max-findings 发现条数上限参数 | capability-derived | 2.1.288：--max-findings <n>\|all 调整评审发现条数；选择被复用，传 --max-findings default 恢复默认 |
| feat_agents_view_keybind | 代理视图会话查找与分组跳转快捷键（可重绑定） | capability-derived | 2.1.288：Ctrl+F 按名查找会话，Alt+↑/↓ 在分组间跳转；查找、跳转与重命名可在 keybindings.json 重绑定 |
| feat_runner_drain_marker | self-hosted-runner --drain-marker-file 排空标记文件 | capability-derived | 2.1.271：SIGTERM 排空时若标记文件存在，runner 向服务器上报退出为宿主排空（仅遥测） |
| feat_model_pricing_multiplier | modelPricing / 网关 pricing 倍率（multiplier ≤10） | capability-derived | 2.1.271：托管 modelPricing 与 Claude apps 网关 pricing 块支持大于 1、最高 10 的倍率，用于内部加价计费 |
| feat_report_findings_category | ReportFindings 发现条目分类 slug（correctness / test-coverage） | capability-derived | 评审发现可携带可选 category slug（如 correctness、test-coverage），在渲染列表中显示于文件位置旁 |
| feat_send_message_summary | SendMessage 可选 summary 一行预览（≤200 字符截断） | capability-derived | 跨代理消息可带 5–10 词 summary 作为一行预览；纯文本省略时取首行；超过 200 字符以省略号截断 |
| feat_send_user_file_display | SendUserFile display 呈现模式（render / attach / 默认按类型） | capability-derived | display=render 在客户端内联打开文件；attach 仅显示下载卡片；未设置时客户端按文件类型决定；远程控制客户端连接或云会话可用 |
| feat_webfetch_deadline | WebFetch 超时截止与 CLAUDE_CODE_WEBFETCH_DEADLINE_MS | capability-derived | 2.1.268：服务器保持响应不结束时 WebFetch 300 秒后失败；变量可覆盖截止毫秒数，0 关闭超时 |
| feat_runner_remove_session_state | self-hosted-runner --remove-session-state 会话目录清理 | configuration-documentation | 2.1.268：会话结束时删除 <base-dir>/_sessions/ 下各会话目录；默认关闭 |
| feat_auth_config_directory | auth status --json 输出 configDirectory 字段 | configuration-documentation | 2.1.268：claude auth status --json 返回配置目录路径字段 |
| feat_plugin_json_flags | 插件命令 --json 输出与 errorDetails/noteDetails 行字段 | configuration-documentation | 2.1.268：plugin install/uninstall/update/enable/disable 支持 --json；plugin list --json 每行带 errorDetails 与 noteDetails |
| feat_artifact_tab_icons | 已发布 Artifact 浏览器标签页图标由 Claude 按页面选择 | capability-derived | 2.1.268：发布到浏览器的 Artifact 页面按内容匹配标签页图标 |
| feat_mcp_validate_checks | plugin validate 的 MCP 服务器检查（静默丢弃/未声明引用/不安全 URL） | configuration-documentation | 2.1.281：claude plugin validate 报告 .mcp.json 中会被静默丢弃的条目、未声明的 ${user_config.*} 引用与不安全 URL |
| feat_list_scrollbar | /skills /mcp /plugin 已安装列表全屏滚动条 | capability-derived | 2.1.281：全屏模式下鼠标悬停列表时出现可点击拖拽的滚动条，与 /workflows 一致 |
| feat_oauth_callback_port | MCP OAuth 本地回调端口绑定失败处理 | capability-derived | 2.1.268：本地回调端口范围无法绑定时 MCP OAuth 登录不再报 No available ports for OAuth redirect |
| feat_compact_dollar_text | /compact 与自动压缩对 $ 序列文本的摘要修复 | capability-derived | 2.1.268：压缩摘要不再破坏含 $ 序列的文本；恢复已压缩会话时文件备注按固定顺序加载 |
| feat_server_classifier_default | 服务端分类器默认自动模式（auto mode server-side classifier） | configuration-documentation | Claude API/Enterprise 及 Bedrock/Vertex/Foundry/网关默认走服务端分类器，不计分类器开销；CLAUDE_CODE_AUTO_MODE_SERVER=0 在这些通道退出；计费回退时告警 |
| feat_vscode_plan_command | VS Code /plan 计划模式命令 | configuration-documentation | /plan 切换计划模式、发送首条规划提示，或展示当前会话计划 |
| feat_slack_thread_status | Slack 线程原生状态指示与停止按钮 | configuration-documentation | Claude Tag 在 Slack 线程展示 Working 指示、停止按钮与线程标题；指示持续到 Claude 完成，停止按钮中断任务 |
| plugin_reserved_marketplace_guard | 保留名称插件市场注册守卫 | configuration-documentation | 名称模仿保留市场名的插件市场在添加时被拒绝；已添加的同类市场停止加载 |
| feat_redacted_thinking_retry | redacted_thinking 块无效时丢弃并重试一次 | configuration-documentation | 会话历史含无法解密的 Web 搜索结果或无效 thinking 块导致 400 时，丢弃 thinking 块并重试一次 |
| feat_compaction_fallback_model | 压缩摘要被拒时回退模型重试 | configuration-documentation | 压缩请求被模型拒绝时，改用回退模型重试压缩，避免压缩失败中断会话 |
| feat_bare_session_login_guard | --bare 会话登录凭据保护 | configuration-documentation | --bare 会话中 /login 不再执行会话未读取的登录覆盖已保存凭据；改为提示哪些凭据可用 |
| feat_mcp_url_done_prompt | MCP URL 提示等待“完成后继续”确认 | configuration-documentation | 无法上报完成状态的 MCP 服务器 URL 提示，等待用户确认“我完成了，继续”后工具调用才继续，便于先在浏览器完成操作 |
| runner_git_protocol_allowlist | 自托管 runner 生命周期钩子 Git 协议白名单 | configuration-documentation | runner 共享 Git 文件中忽略指定钩子目录与程序；local-path 与 git:// 远程需 GIT_ALLOW_PROTOCOL 放行 |
| feat_remote_credential_recovery | Remote Control 过期服务端凭据自动恢复 | configuration-documentation | 服务端凭据过期续期期间会话保持连接；服务器中断后恢复失败时会话保留而非断开 |
| feat_bash_permission_short_reason | Bash 权限提示简短原因 | configuration-documentation | 命令部分无法在运行前检查时，Bash 权限提示给出更短的原因说明 |
| feat_otel_managed_settings_resolved | managed_settings_resolved OTel 事件（托管设置来源与策略状态） | capability-derived | 2.1.274 新增遥测事件：记录托管设置来源与策略 helper 状态；脱敏摘要与 digest 经 OTEL_LOG_MANAGED_SETTINGS=1 输出 |
| feat_gateway_store_timeout | 网关 Postgres 连接超时 store.connect_timeout_seconds | configuration-documentation | Claude apps 网关配置项：延长 Postgres 连接超时，默认 5 秒；数据库不可达时启动错误指向 store.postgres_url 与已配置超时 |
| feat_otel_enduser_sub | 遥测 enduser.sub IdP 主体标识 | capability-derived | 2.1.274 新增：Claude Desktop 与 Cowork 经网关发送的遥测携带 IdP subject（enduser.sub） |
| feat_mcp_startup_wait_ms | CLAUDE_CODE_MCP_STARTUP_WAIT_MS 首轮 MCP 等待上限 | configuration-documentation | 2.1.274 环境变量：限制首个非交互回合等待 MCP 服务器连接的时长；0 表示不等待 |
| feat_mcp_403_scope | MCP 403 insufficient_scope 错误命名缺失权限 | capability-derived | 2.1.274 修复：工具调用因 403 权限不足被拒时，错误指明缺失权限并指向 /mcp 重新授权，不再误报为登录过期 |
| feat_teammate_expand | 全屏队友/代理消息点击展开（click-to-expand） | capability-derived | 2.1.274 新增：全屏模式下折叠的 teammate 与 agent 消息可点击展开 |
| feat_vscode_lock_editor_groups | claudeCode.lockEditorGroups 编辑器组锁定开关 | capability-derived | VS Code 设置：阻止 Claude 锁定其打开的编辑器组；关闭后新标签页可与其他文件共享组 |
| feat_cloud_routine_retry | 云端 Routine 连接缺失时跳过并 72 小时重试 | capability-derived | Web 云端会话定时任务：GitHub 连接缺失时跳过本次运行并在 72 小时内重试，不在首次检查失败时直接停用；订阅暂停时提示用户手动重启 |
| feat_cloud_compare_branch | 云会话 diff 视图“Compare against”分支选择器 | capability-derived | Web 云端会话变更对比可选择任意分支作为对照基线，而非仅基础分支 |
| feat_slack_guest_scope | Claude Tag Guests 访客作用域设置（Inherit/Allow/Channel only/Restrict） | configuration-documentation | 管理员在添加频道/工作区表单中预先选择访客作用域；控制其他工作区成员以访客身份接入频道的权限 |
| feat_slack_progress_cap | Slack 实时进度清单字符上限与重发节流 | capability-derived | 进度清单上限 2000 字符；繁忙线程最多每 15 分钟重发一次，旧“Latest task list”链接随之更新 |
| feat_review_finding_wording | 代码审查发现条目措辞规范（受影响方/问题位置/修复前置） | capability-derived | Code Review 发布的 finding 用简短平实句子，先说明受影响对象、出错位置与修复方案 |
| feat_review_limit_card | 组织限额跳过审查的检查运行卡片与 PR 评论说明 | capability-derived | 审查因组织限额被跳过时，check-run 卡片与 PR 评论标注原因并链接到对应管理员配置页 |
| feat_review_transient_retry | 代码审查启动期瞬时失败等待重试 | capability-derived | GitHub 或内部服务启动期瞬时故障不再直接报“Code review encountered an error”，改为等待并重试 |
| feat_sdk_deferred_tool_recovery | SDK 会话早退时延迟工具调用与已完成结果保留修复 | capability-derived | Agent SDK 会话在回合提前结束时不再丢失延迟工具调用或已完成工具结果；worker 重启后挂起的审批提示保留；非流式回退保留 result.usage |
| feat_mcp_progress_background | 长时工具调用转后台后保留最新 MCP 进度通知 | capability-derived | MCP 进度通知在工具调用转入后台后不再被丢弃；后台任务显示最新进度 |
| feat_mcp_404_recover | 无状态远程 MCP Server 瞬时 404 后的可用性恢复 | capability-derived | 代理重新部署等场景下的单次 HTTP 404 不再让该 Server 会话内持续不可用；修复后可继续连接，界面不再误显示已连接 |
| feat_model_picker_haiku_pin | 模型选择器跟随 ANTHROPIC_DEFAULT_HAIKU_MODEL 固定版本 | capability-derived | /model 选择器在 Haiku 默认模型被环境变量固定时，不再显示硬编码 Haiku 版本与价格 |
| feat_workflow_fallback_model | 模型回退期间动态工作流各代理模型一致性修复 | capability-derived | 模型回退触发期间启动的动态工作流不再把每个代理强制跑到默认模型；保持回退链路下的模型指派 |
| feat_plugin_dir_error_path | --plugin-dir 加载失败条目携带目录路径 | capability-derived | stream-json system/init 的 plugin_errors 条目新增 path 字段，标注未能加载的插件目录 |
| feat_mcp_serve_agent_list | claude mcp serve 下 Agent 工具可用子代理类型修复 | capability-derived | 修复：MCP Server 模式（claude mcp serve）中 Agent 工具不再始终报告无可用代理、拒绝所有 subagent_type |
| feat_cloud_session_first_turn_mcp | 云会话首轮不等待 alwaysLoad:false 的 stdio MCP Server | capability-derived | 新会话首轮不再阻塞等待配置 alwaysLoad:false 的 stdio Server；该 Server 工具延迟到工具搜索阶段加载 |
| feat_should_know_note_attribution | You should know 备注按决策归属切换人称 | capability-derived | 备注根据决策由谁负责，分别使用 we / the main agent / you 表述，不再统一口吻 |
| feat_artifact_db_limit_error | Artifact 数据库写入超限错误提示容量与释放方式 | capability-derived | 数据库写入被大小上限拒绝时，错误信息说明当前上限以及哪些内容可释放空间 |
| feat_runner_gh_api_fallback | 自托管 runner 内置 gh api 拒绝命令的等价命令打印与分页跟随 | capability-derived | 被拒绝的 gh 命令打印等价 gh api 调用；--paginate 跟随仓库列表全部页面；嵌套 claude 不再移除该内置能力 |
| feat_remote_control_credential_renewal | Remote Control 服务端凭据过期期间会话保持连接 | capability-derived | 凭据续期过程中会话不断开；服务端故障导致续期放弃后会话仍被保留 |
| feat_bg_command_limit_unattended | 后台命令时限仅适用于无人值守会话 | capability-derived | 后台命令时间限制只作用于 -p、Agent SDK、CI、云端会话；终端、桌面应用与 VS Code 会话不设该时限 |
| feat_usage_credits_org_off | 组织关闭用量额度请求时 /usage-credits 提示适配 | capability-derived | Team/Enterprise 成员所在组织关闭用量额度请求后，/usage-credits 消息不再引导申请额度 |
| feat_keybindings_effort | effortSlider 快捷键动作（decrease/increase/toggleUltracode） | capability-derived | keybindings.json 可绑定 effortSlider:decreaseEffort、increaseEffort、toggleUltracode 动作，对应 /effort 滑杆箭头与 Tab 键 |
| feat_rate_limit_options | /rate-limit-options 用量限制命令入口 | capability-derived | claude.ai 订阅者可在 /help 与命令菜单找到；用量限制提示据此指向可访问命令 |
| feat_mcp_reconnect_all | /mcp reconnect all 交互式终端批量重连命令 | capability-derived | 交互终端内一键重连全部 MCP 服务器；对应断线后恢复连接流程 |
| feat_spend_limit_usd_fields | 网关花费限额美元字段（used_usd/limit_usd/period） | capability-derived | Claude apps gateway 在 /usage 与状态栏展示已花/限额/周期；rate_limits.spend_limit 携带 used_usd、limit_usd、period 字段 |
| fix_remote_control_file_retry | Remote Control 附件下载失败重试（最多两次） | capability-derived | 消息附带文件在单次下载失败（网络错误/超时/服务端错误）后重试最多两次；修复此前附件被丢弃 |
| fix_mcp_tools_after_off | 会话中途关闭 MCP 服务器后工具残留修复 | capability-derived | SDK 与 -p 会话中关闭中途加入的 MCP Server 后，其工具不再残留可用；修复此前工具列表未同步移除 |
| perm_hook_mod_rule_precedence | 权限规则、Hook 与 Mod 审批优先级 | configuration-documentation | 权限规则优先于 Hook 放行；Mod tool.check 位于 PreToolUse Hooks 之后。托管设置或 Team/Enterprise 登录状态下，Mod 不能覆盖被拒绝或被阻塞的调用；缺少这些托管/登录条件时，Mod 可批准部分被拒绝调用。 |
| feat_workflow_max_concurrent_agents | Workflow 并发代理上限环境变量 | capability-derived | CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS 取值 1–256，用于提高 Workflow 工具单次运行的并发代理上限，适配推理密集型扇出任务。 |
| feat_mcp_large_result_memory | 大型 MCP 工具结果内存与会话文件处理 | capability-derived | 超大 MCP 工具结果采用更低内存占用与更小会话文件的处理方式；远超限额的结果不再额外上传以统计 token。 |
| feat_remote_file_streaming_transfer | 远程会话文件流式传输与失败重试 | capability-derived | 远程会话发送大文件时从磁盘流式读取而非整体载入内存；超过服务端限额的文件被拒绝并标明限额。超时、网络错误或 502/503/504 的上传失败重试一次。 |
| bp_goal_retry_backoff | /goal API 错误、断网与限额退避重试 | capability-derived | /goal 运行遇到 API 错误、网络中断或 token 限额时按退避策略重试；无法继续时暂停并说明原因，包括等待用量限额重置。 |
| gateway_google_otlp_auth | 网关遥测 Google Cloud OTLP 导出认证 | configuration-documentation | Claude apps 网关 telemetry.forward_to 目的地支持 auth: { google: {} }，使用网关的 Google Cloud 凭证直接导出到 Google Cloud OTLP 端点。 |
| feat_structured_outputs_disable_env | CLAUDE_CODE_DISABLE_STRUCTURED_OUTPUTS 结构化输出关闭开关 | changelog-derived | 网关拒绝结构化输出时，可用环境变量关闭会话标题与提示钩子等结构化输出；用于兼容 Bedrock/Mantle 或自定义网关，不关闭模型推理本身。 |
| fix_plugin_defined_agent_custom_config | 插件定义代理按名称派生时保留自定义 prompt、工具与限制配置 | changelog-derived | 2.1.288 修复 Agent Teams：按名称派生的插件定义代理使用自身 prompt、tools、disallowedTools 与 effort，而不是默认配置。 |
| feat_plugin_code_pane_large_file_layout | 插件代码面板大文件一次性最终宽度布局性能优化 | changelog-derived | 2.1.289 改进：插件代码面板打开大文件时，按最终宽度只排列一次高亮视图，减少重复布局；边界：UI 渲染性能优化，不改变插件代码内容或权限。 |
| fix_plugin_local_marketplace_stale_copy_reload | 本地文件夹市场插件陈旧副本与符号链接 --plugin-dir 热重载修复 | changelog-derived | 2.1.289 修复：plugin list/eval/update 不再显示本地文件夹市场安装插件的陈旧副本；符号链接 --plugin-dir 的热重载恢复正常。 |
| fix_installed_mods_upgrade_first_session_load | 升级后首个会话已安装 Mod 未加载修复 | changelog-derived | 2.1.289 修复：安装的 Mod 不再在版本升级后的第一个会话缺失；边界：加载时序修复，不扩大 Mod 可修改行为的授权范围。 |
| fix_plugin_validate_marketplace_manifest_skip | plugin validate 同目录市场清单导致插件被跳过与误报修复 | changelog-derived | 2.1.289 修复：插件目录同时包含 marketplace 清单时，claude plugin validate 不再跳过该插件；同时修正 Anthropic 市场自有插件误判，以及 --json 中干净 plugin.json 的误报。 |
| fix_auto_mode_bedrock_mantle_classifier_fallback | Bedrock/Mantle 自动模式旧模型请求后本地分类器切换修复 | changelog-derived | Bedrock/Mantle 上自动模式在旧模型请求（如 WebFetch 摘要或 sonnet 子代理）之后，不再切换到本地分类器并保持整段会话。 |
| fix_otel_blocked_user_span_source_decision | tool.blocked_on_user OTel span 来源与决策 unknown 修复 | changelog-derived | -p、SDK 会话及 PreToolUse Hook 审批的 claude_code.tool.blocked_on_user span 不再把来源或决策记为 unknown。 |
| fix_mcp_result_double_call_large_unparseable | 大型或不可解析 MCP 结果导致工具重复调用修复 | changelog-derived | 远程 MCP Server 结果超过 16 MB 或无法解析时，工具调用偶发重复执行的问题修复。 |
| fix_subagent_many_agent_entries_stall | 大量 Agent(...) 工具条目导致代理启动卡顿修复 | changelog-derived | Agent 的 tools 列表包含大量 Agent(...) 条目时，启动代理不再卡顿。 |
| fix_cloud_admin_toggle_unrelated_setting_lock | 云会话管理开关被无关安全设置加载失败连带锁定修复 | changelog-derived | 2.1.289 修复：Cloud sessions 管理开关不再因无关安全设置正在加载或加载失败而保持锁定关闭。边界：修正管理设置之间的加载状态依赖，不降低安全设置自身的默认策略。 |
| env_subagent_model_force | CLAUDE_CODE_SUBAGENT_MODEL_FORCE 强制统一子代理模型 | configuration-documentation | CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1 与 CLAUDE_CODE_SUBAGENT_MODEL 配合，把同一模型默认施加到子代理、队友与 Workflow 代理；force 开启时子代理定义内 model 字段和调用方传入模型均被忽略。边界：只约束模型选择，不改变工具权限、上下文隔离或模型可用性限制。 |
| env_disable_explore_plan_agents | CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS 关闭内置 Explore/Plan 代理 | configuration-documentation | CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS=1 移除内置 Explore 与 Plan 子代理；对应探索或规划请求改由主会话复用自身提示处理。边界：仅屏蔽内置代理类型，不影响用户级、项目级或自定义子代理定义。 |
| cap_subagent_tool_pool_filter | 子代理工具池两层过滤与 fork 豁免 | configuration-documentation | 子代理继承主会话内置工具与 MCP 工具后，先经第一层固定工具移除过滤；后台运行的子代理再经第二层内置工具范围过滤；fork 跳过两层过滤并保留主会话完整工具池。边界：过滤结果不改变主会话工具池，也不绕过工具自身审批规则。 |
| env_disable_background_tasks | CLAUDE_CODE_DISABLE_BACKGROUND_TASKS 关闭后台任务等待开关 | configuration-documentation | CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1 关闭后台任务：子代理需等待完成，后台命令也不可用，Ctrl+B 不再把任务移到后台。边界：只改变等待与后台调度语义，不改变子代理可用工具或权限范围。 |
| cap_subagent_addressable_name | Agent name 参数与可寻址子代理/队友名称 | configuration-documentation | Agent 工具的 name 参数让子代理获得可寻址名称，任务结束后仍可按名称发消息或恢复；Agent Teams 开启时通常成为 teammate，fork 或调用自身携带 isolation 的情形除外。边界：名称用于消息与恢复寻址，不等同于独立持久账号或跨设备身份。 |
| session_project_dir_name_config | CLAUDE_CODE_PROJECT_DIR_NAME 配置目录内项目会话与记忆分目录名 | configuration-documentation | 官方 Sessions 文档：在 CLAUDE_CONFIG_DIR 下命名项目目录；仅允许 1–64 个字母、数字、连字符或下划线，Windows 设备名等无效值被忽略。该变量由启动 shell 环境读取一次，设置文件 env 块不能设置它。 |
| hook_windows_path_separator_normalization | Hook 文件路径在 Windows 反斜杠与 POSIX 分隔符之间的归一化 | configuration-documentation | 官方 Hooks 文档：Write、Edit、Read 的 tool_input.file_path 始终为绝对路径；Windows 下使用反斜杠分隔符。Hook 规则比较路径前必须归一化分隔符，否则正斜杠规则无法匹配，工具调用会在规则未命中的情况下继续执行。 |
| sa_auto_compact_window_field | 子代理 autoCompactWindow 前置字段（100k–1M tokens） | configuration-documentation | 官方子代理文档：autoCompactWindow 在子代理 frontmatter 中单独降低该代理的自动压缩窗口，取值范围为 100000 到 1000000 tokens；该字段要求 Claude Code v2.1.296 或更高版本。它只作用于子代理自身，不替代会话级 modelSettings.autoCompactWindow。 |
| sa_initial_prompt_field | 子代理 prompt / initialPrompt 定义输入字段 | configuration-documentation | 官方子代理文档：Markdown 正文对应 CLI JSON 定义中的 prompt；frontmatter 字段清单另列 initialPrompt。CLI 临时定义的 prompt 可为空；空 prompt 且无 memory 的 --agent 主会话不改写系统提示。空 prompt 支持要求 v2.1.281 或更高版本。 |
| sa_description_startup_token_warning | 子代理 description 合并超 15k tokens 启动警告 | configuration-documentation | 官方子代理文档：除内置代理外，各子代理 description 合并超过 15,000 tokens 时，Claude Code 在启动时展示包含总 token 数的警告。处理方式是缩短 description，把细节移入仅在该子代理运行时加载的系统提示。 |
| cli_agents_json_file_definition | --agents 非交互 JSON 文件路径与空 prompt 定义 | configuration-documentation | 官方子代理文档：非交互模式 --agents 除内联 JSON 外还接受 JSON 文件路径，用于承载过大的代理定义；交互式会话拒绝文件路径，文件形式要求 v2.1.281 或更高版本。CLI 定义只存在于当前会话，不会写入磁盘。 |
| perm_network_share_add_dir_mapping | 网络共享目录需先映射为本地路径：Windows 盘符或 macOS/Linux 挂载点 | official-public-docs-derived | 读取网络共享目录前需要给共享一个本地路径：Windows 映射驱动器后用 --add-dir 传入盘符；macOS/Linux 先挂载到 /mnt 或 /Volumes，再读取本地挂载路径。 |
| settings_reload_timing_configchange_managed_schedule | 设置重载时机：直接编辑触发 ConfigChange；托管策略按计划到达；部分键启动时只读一次 | official-public-docs-derived | 直接编辑用户/项目/本地设置文件会触发 ConfigChange Hook；MDM 或控制台托管设置按计划到达运行会话；少数敏感配置键只在会话启动时读取，运行中修改不会立即生效。 |
| settings_invalid_entry_warning_strict_fallback | 设置错误分级：Settings Error 阻断/可修复；Warning 跳过单项；托管非法项回退更严格值 | official-public-docs-derived | 无效 JSON 或被 schema 拒绝的值形成 Settings Error；单项规则或未知 Hook 事件只产生 Warning，跳过该项并保留其余设置；托管文档中的非法条目回退到更严格的默认值。 |
| feat_agents_view_queued_reply_deferred_slash | claude agents 回复排队到达；回合运行中除 /stop 外斜杠命令延迟到回合结束执行 | changelog-derived | 代理视图回复以排队消息形式到达；回合正在运行时发送的斜杠命令，除 /stop 外都会等到当前回合结束后再执行。 |
| feat_code_review_inline_prompts_uncustomized_models | /code-review 为无定制调参模型使用精简内联评审提示，不再派生多个评审子代理 | changelog-derived | 对没有专属调参配置的模型，/code-review 使用更精简的内联评审提示，替代派生多个评审子代理的做法。 |
| fix_headless_mcp_transient_connect_retry_without_slowest_wait | 无头模式 MCP 远程服务器瞬时首连失败可重试，不必等待最慢服务器完成连接 | changelog-derived | 无头模式下，远程 MCP 服务器首次连接瞬时失败时会重试；该重试不需要等待最慢的其他服务器先完成连接。 |
| feat_stream_json_startup_deferred_mcp_arrive_later | stream-json 首轮不再等待尚未连接的延迟加载 MCP；工具在后续回合到达 | changelog-derived | 使用 --input-format stream-json 的会话首轮不再等待仍在连接、且由工具搜索延迟加载的 MCP 服务器；其工具列表在后续回合到达。 |
| feat_worktree_submodule_removal_safety_check | 删除含子模块检出的代理 worktree 前执行安全检查 | changelog-derived | 移除代理使用的 Git worktree 前，会检查其中是否包含子模块检出；存在子模块时先经过安全检查再删除。 |
| feat_local_session_artifact_watch_no_automatic_turn | 本地会话监听 Artifact 外部重发布不再自动开启新回合，改由后续 Artifact 工具结果获知 | changelog-derived | 本地会话中，已监听 Artifact 在别处发布新版本时不再自动触发新回合；Claude 在后续 Artifact 工具结果中获知版本变化。 |
| feat_background_workflow_status_row | 后台 Workflow 状态行展示名称、进度条、宽屏代理数、耗时、token 与大工作流警告 | changelog-derived | 提示下方的后台 Workflow 状态行显示名称、进度条；宽屏终端显示代理数量，并展示已用时间、总 token 数以及大工作流警告。 |
| feat_mcp_managed_config_parse_failure_exclusive_warn | managed-mcp.json 不可读或解析失败时保留 MCP 独占控制并在启动时告警 | changelog-derived | 企业托管 managed-mcp.json 无法读取或解析时，仍保持独占 MCP 控制：用户、项目与插件服务器不加载，并在启动时给出告警。 |
| feat_api_retry_budget_shared_whole_model_call | API 请求重试预算按整个模型调用共享；流式与非流式兜底、中途断连不再另起预算 | changelog-derived | 失败 API 请求的重试预算覆盖整个模型调用；默认重试设置下一次失败调用最多发送 14 个请求，流式与非流式兜底、中途断连共享同一预算。 |
| feat_system_prompt_dynamic_boundary_global_cache | 含 __SYSTEM_PROMPT_DYNAMIC_BOUNDARY__ 的 --system-prompt：分隔线上方文本全局缓存 | changelog-derived | --system-prompt 中包含 __SYSTEM_PROMPT_DYNAMIC_BOUNDARY__ 行时，该行上方文本按全局方式缓存；行为与 SDK 的数组形式一致。 |
| ci_review_levels | Code Review 评审深度等级（Quick / Standard / Deep） | capability-derived | Quick 轻量快速低成本；Standard 为深度、速度与成本的默认平衡；Deep 最彻底、耗时最长且成本最高。组织可选默认等级，单个仓库可覆盖为不同等级。 |
| plugin_mod_hooks_module | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | public-docs-derived | Mod 是带 JavaScript 钩子模块的插件组件；钩子函数可以绘制插件面板并添加命令，部分 Mod 内置于 Claude Code。 |
| feat_agents_view_n_filter_match | Agents 视图 `n:<text>` 筛选与回车最佳匹配会话 | official-public-docs-derived | Agents 视图的 `n:<text>` 筛选匹配会话名称与任务；折叠分区内也显示匹配项，按 Enter 打开最佳匹配的后台会话。 |
| fix_screen_reader_permissions_announcements | 屏幕阅读器权限规则选择与播报保留 | official-public-docs-derived | 屏幕阅读器模式下，在 `/permissions` 输入规则编号会选中对应规则，而不是打开搜索框；短播报保留到下次按键或上方内容变化，已回答的问题对话框会播报 answered。 |
| fix_bare_session_login_credential_hint | `--bare` 会话 `/login` 凭证适用范围提示修复 | official-public-docs-derived | 全新 `--bare` 会话中的 `/login` 原先可能执行会话从不读取的登录流程，并覆盖已保存登录；修复后明确提示哪些凭证可用于当前会话。 |
| feat_permission_prompt_stack_count | 堆叠权限请求的 “2 of 5” 数量提示 | official-public-docs-derived | 当多个权限请求排队叠加时，权限提示显示 “2 of 5” 这类计数，帮助用户识别当前请求在整批待审批请求中的位置。 |
| feat_list_mouse_support | 全屏列表 “N more” 行鼠标跳转与悬停按压状态 | official-public-docs-derived | 全屏模式下列表的 “N more” 行支持鼠标点击跳转到列表对应末端，并提供 hover 与 pressed 状态反馈。 |
| fix_cloud_credentials_expiry_refresh | GCP/AWS 刷新凭证过期时避免重复打开登录浏览器 | official-public-docs-derived | gcpAuthRefresh 或 awsAuthRefresh 凭证过期时，多个 Claude Code 进程与 IDE 扩展原先可能各自打开登录浏览器；修复后避免重复唤起登录窗口。 |
| fix_explore_subagent_model_inheritance | Explore 子代理继承未知代理模型 ID | official-public-docs-derived | 当会话运行代理无法识别的模型 ID（例如代理后的自定义模型）时，Explore 子代理原先切换到 Claude API 的 Opus；修复后继承当前会话模型。 |
| fix_loop_visible_status_updates | 自节奏 /loop 状态更新与停止结果可见输出 | official-public-docs-derived | 自节奏模式下 /loop 的状态更新原先只写在推理中，界面不可见；修复后每次更新以及循环停止时的结果都作为可见文本输出。 |
| setting_mcp_connection_timeout_env | MCP 连接阻塞模式与连接超时环境变量 | official-public-docs-derived | MCP_CONNECTION_NONBLOCKING=0 控制非阻塞连接行为；MCP_CONNECT_TIMEOUT_MS 控制 MCP 服务器连接等待超时，替代旧的固定 1 秒放弃行为。 |
| fix_hook_matcher_input_serialization_block | PreToolUse / PermissionRequest 钩子匹配失败或工具输入无法序列化时阻断调用 | changelog-derived | 当钩子匹配失败，或工具输入不能序列化为 JSON 时，PreToolUse 与 PermissionRequest 钩子原先会被跳过；修复后该工具调用被阻断，避免绕过钩子决策。 |
| fix_fresh_session_model_switch_builtin_limit_window | 新环境或模型切换后首个请求使用服务端输出上限与自动压缩窗口 | changelog-derived | 全新环境或模型切换后的首个请求原先使用客户端内置输出上限与自动压缩窗口，而不是服务端配置；修复后采用服务端配置，该请求最多可能等待 1.5 秒。 |
| fix_screen_reader_short_announcement_persistence | 屏幕阅读器短播报保留到下次按键或上方界面变化 | changelog-derived | 删除单词等短屏幕阅读器播报原先可能立即消失；改进后播报保留到下一次按键，或屏幕上方其他内容发生变化为止。 |
| fix_screen_reader_answered_dialog_label | 屏幕阅读器问题对话框答复后播报 answered 标记 | changelog-derived | 问题对话框中的问题被答复后，屏幕阅读器现在会在输入框旁播报 answered，标识该问答已经完成。 |
| fix_fullscreen_transcript_cursor_search_follow | 全屏转录查看器搜索与 /theme 自定义颜色搜索中光标跟随已输入文本 | changelog-derived | 全屏转录查看器的搜索框，以及 /theme 的自定义颜色搜索框，原先终端光标可能不跟随输入文本；修复后光标随已输入内容移动。 |
| fix_cloud_admin_session_switch_security_setting_lock | 云会话管理开关不再被无关安全设置加载或失败状态锁定关闭 | changelog-derived | Claude Code 管理设置中的 Cloud sessions 开关，原先可能在无关安全设置加载中或加载失败时保持锁定关闭；修复后不再受该无关状态影响。 |
| bg_subagent | Background subagent 后台子代理 | public-product-runtime-concept | 在主会话继续工作时并发执行的子代理；使用较小内置工具集，完成后把结果返回主对话。 |
| fg_subagent | Foreground subagent 前台子代理 | public-product-runtime-concept | 主对话等待其完成的子代理模式；任务结束后结果回到主会话，适用于需要先取得结论的步骤。 |
| managed_subagent | Managed subagent 组织托管子代理定义 | administrator-managed-configuration | 组织级托管的子代理配置条目，沿用 frontmatter 格式；属于配置管理边界，不暴露模型权重或内部实现。 |
| sibling_roster | Sibling roster 兄弟代理名册 | public-runtime-state | 列出 main 与会话中已命名代理及其 SendMessage to 地址的运行时清单；用于定位可通信的兄弟代理。 |
| statusline_setup_agent | statusline-setup 内置状态行配置代理 | built-in-help-agent | 内置 helper agent 之一，专门服务状态行配置场景；通常自动调用，无需用户直接派生。 |
| feat_skills_from_mcp_beta | MCP 服务器提供的技能（beta，/ 菜单显示为 server:skill） | changelog-derived | MCP 服务器暴露的技能在 / 菜单以 `server:skill` 形式展示；其余技能保留原名。 |
| feat_held_message_always_deliver | 其他会话挂起消息提示新增 “Always deliver” 送达选项 | changelog-derived | 来自其他会话、暂时挂起的消息在提示中提供 Always deliver 选项，控制后续送达行为。 |
| feat_otel_assistant_response_event | OpenTelemetry assistant_response 事件记录 SendUserMessage / Cowork 消息工具发出的文本 | changelog-derived | 开启响应日志后，OTel `assistant_response` 事件记录经 SendUserMessage 或 Cowork 消息工具发出的文本。 |
| feat_session_save_partial_warning | 会话部分内容未能保存时 VS Code / Desktop Code 标签页警告，提示用 /compact 保存 | changelog-derived | 当会话一部分未能保存时，VS Code 与 Desktop Code 标签页给出警告，并说明可用 `/compact` 保存。 |
| feat_resume_messages_not_loaded_notice | 恢复会话时早期消息未加载的提示（VS Code / Desktop Code 标签页） | changelog-derived | 恢复会话若早期消息未被加载，界面给出提示；终端已有同类提示。 |
| feat_cloud_scheduled_task_rename | 定时任务文案由 routine / cloud schedule 更名为 cloud scheduled task；/routines 仍可用 | changelog-derived | `/schedule`、权限提示与 `/loop` 的云端邀请改称“cloud scheduled task”；`/routines` 命令保持兼容。 |
| feat_model_switch_keep_effort | 移动端或 claude.ai 切换模型时保留上一模型已保存的 effort 级别 | changelog-derived | 从移动端应用或 claude.ai 切换模型时，若新模型未单独保存 effort，沿用上一模型保存的 effort 级别。 |
| feat_feedback_draft_not_now | 终端 /feedback 草稿默认打开 Not now，上方单独列出仅发送报告或附带 transcript 的行 | changelog-derived | 终端反馈草稿默认停在 Not now；单独行可只发送报告，或同时附带会话 transcript。 |
| feat_oat02_runner_token_prefix | 自托管 runner CLAUDE_CODE_OAUTH_TOKEN 前缀可结束于 oat02-（原有 oat01-） | changelog-derived | runner 令牌前缀除 `oat01-` 外新增 `oat02-`；代理规则与日志脱敏需匹配完整令牌值。 |
| feat_subagent_auto_mode_handback | 自动模式子代理回报专用 hand-back 调用 | proprietary-all-rights-reserved | 自动模式下子代理通过专用 hand-back 调用向主代理回报；安全分类器审阅该调用，而不是事后审阅最后一条消息。 |
| fix_remote_session_image_scale_timeout | 远端会话图片发送缩放副本与上传超时修复 | proprietary-all-rights-reserved | 远端会话中边长超过 8000 像素的 PNG、JPEG、WebP 改发缩放副本；上传在 30 秒超时后延至 35 秒等待完成。 |
| fix_rewind_diff_list_keybinding_alignment | /rewind 与 /diff 列表快捷键统一规则 | proprietary-all-rights-reserved | /rewind 与 /diff 列表移动到与其他列表相同的 select:* 键绑定动作；旧 messageSelector:* 与 diff:* 重绑定仍可用。 |
| fix_workflow_list_inline_terminal_size | /workflows 运行列表内联终端尺寸规则 | proprietary-all-rights-reserved | /workflows 运行列表与其他列表一样按终端内联尺寸显示；提示行在下方出现时标题保持可见。 |
| fix_artifact_watch_idle_timeout | 自动武装 Artifact 监听空闲 3.5 小时结束规则 | proprietary-all-rights-reserved | 非用户主动请求而自动武装的 Artifact 监听，在无活动 3.5 小时后结束；再次发布或监听 Artifact 会重新武装。 |
| fix_system_prompt_text_and_file_combined | --system-prompt 文本与文件形式组合规则 | proprietary-all-rights-reserved | --system-prompt 与 --append-system-prompt 同时接受文本和 -file 形式；文件文本先进入提示。 |
| fix_telemetry_variable_startup_notice | 设置文件忽略或关闭遥测变量启动提示 | proprietary-all-rights-reserved | 启动通知、/status 与 claude doctor 列出项目设置文件中被忽略或关闭遥测的变量；用于发现未生效的遥测配置。 |
| fix_subagent_foreground_task_tools | 前台子代理任务跟踪工具缺失修复 | proprietary-all-rights-reserved | 已启用任务跟踪工具的会话中，前台子代理不再缺少 TaskCreate/Get/Update/List 与 TodoWrite 工具。 |
| fix_subagent_reloaded_mcp_tool_definitions_cache | 恢复子代理与队友重载 MCP 工具定义缓存修复 | open-standard-reference | 恢复后的子代理和队友不再重新渲染已加载的 MCP 工具定义，避免破坏提示缓存。 |
| agent_spawn_teammates | `agent.spawn` 队友派生：跨插件钩子事件的统一代理 ID，`$.agent.list()` 含 idle/waiting 状态 | changelog-derived | 官方 changelog：队友代理可经 `agent.spawn` 派生；同一代理 ID 贯穿插件钩子事件；`$.agent.list()` 返回 idle 与 waiting 等运行状态。 |
| ui_selection_mods | Mod `$.ui.selection()`：返回全屏模式最近选中文本；选择位于单条 transcript 行时返回该行 | changelog-derived | 官方 changelog：Mod 可调用 `$.ui.selection()` 获取全屏模式下最近选中的文本；当选择落在同一条 transcript 行内时，同时返回该行。 |
| prompt_draft_recovery_ctrlc_up | Ctrl+C 清空提示词后按 Up 恢复草稿，含粘贴文本与图片 | changelog-derived | 官方 changelog：提示词被 Ctrl+C 清空后，在空提示行按 Up 可恢复草稿；草稿包含此前粘贴的文本与图片。 |
| code_review_max_findings_cli | /code-review `--max-findings <n>\|all`：覆盖常规发现条数上限；选择沿用至传入 `--max-findings default` | changelog-derived | 官方 changelog：`/code-review` 支持 `--max-findings <n>\|all` 调整评审发现条数；该选择被后续复用，直到再次传入 `--max-findings default`。 |
| agents_view_ctrlf_group_jump_keybindings | Agents 视图 Ctrl+F 按名称查找会话，Alt+↑/↓ 跳转分组；查找、跳转与重命名可在 keybindings.json 重绑 | changelog-derived | 官方 changelog：Agents 视图支持 Ctrl+F 按名称查找会话，Alt+↑/↓ 在分组间跳转；查找、分组跳转与重命名均可在 keybindings.json 中重新绑定。 |
| managed_settings_resolved_otel_event | `claude_code.managed_settings_resolved` OTel 事件：托管设置来源与策略辅助状态；`OTEL_LOG_MANAGED_SETTINGS=1` 记录脱敏设置与摘要 | changelog-derived | 官方 changelog：OpenTelemetry 事件 `claude_code.managed_settings_resolved` 记录托管设置来源与策略辅助状态；设置 `OTEL_LOG_MANAGED_SETTINGS=1` 后可记录脱敏后的设置与摘要。 |
| workflow_max_concurrent_agents_setting | `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`（1–256）：调高 Workflow 工具单次运行的并发代理上限 | changelog-derived | 官方 changelog：环境变量 `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` 取值 1–256，用于调高 Workflow 工具单次运行的并发代理数量，面向推理受限的扇出场景。 |
| max_effort_level_setting | `maxEffortLevel` 设置（顶层或 `modelSettings` 下按模型）：在所有提供方限制 effort 等级；用户仍可选更低等级 | changelog-derived | 官方 changelog：`maxEffortLevel` 可置于顶层或 `modelSettings` 下按模型配置；它在所有提供方（含 Bedrock、Vertex、Foundry）限制 effort 等级，用户仍可选择更低等级。 |
| monitor_watch_deadline_30_min | Monitor 监听始终带截止时间：最长 30 分钟；单提示 `-p` 运行中为 10 分钟；到期通知 Claude 重新武装 | changelog-derived | 官方 changelog：Monitor 监听不再使用无超时的 persistent 选项；监听始终带截止时间，常规上限 30 分钟，单提示 `-p` 运行中为 10 分钟；到期后通知 Claude 重新武装监听。 |
| host_config_snapshot_option | `--host-config-snapshot disk\|memory`：主机配置目录超 64 MiB 时避免静默丢失设置、技能、插件与 MCP 服务器 | changelog-derived | 官方 changelog：自托管运行器在主机配置目录超过 64 MiB 时曾静默丢失设置、技能、插件与 MCP 服务器；`--host-config-snapshot disk\|memory` 选择配置快照保存方式，规避该丢失。 |
| mcp_disconnect_reconnect_giveup_notification | MCP 会话中断且自动重连放弃后通知用户，并指向 `/mcp` | changelog-derived | 官方 changelog：MCP 服务器在会话中途断开且自动重连放弃后，客户端发出通知并指向 `/mcp`；该状态区别于服务器尚未连接的初始 Pending 状态。 |
| feat_plugin_options_form | 插件选项表单（Manage plugins 安装配置与后续修改） | proprietary-all-rights-reserved | Manage plugins 中的插件选项表单：带选项的插件安装时提示未填项；行内齿轮可后续修改配置。 |
| fix_plugin_marketplace_manifest_validate | plugin validate 同目录市场清单误判修复 | proprietary-all-rights-reserved | `claude plugin validate` 在目录同时含市场清单时跳过插件的问题已修复；`plugin.json` 校验结果与 `--json` 输出对齐。 |
| fix_mcp_sdk_entry_skip_warning | `.mcp.json` 中 sdk 类型 MCP 条目跳过并告警 | proprietary-all-rights-reserved | `.mcp.json`、设置、插件与代理文件里 `"type": "sdk"` 的 MCP 条目会被跳过并告警；只有 SDK 宿主应用能注册进程内服务器。 |
| feat_artifact_large_page_compressed_upload | Artifact 大页面慢连接压缩上传 | proprietary-all-rights-reserved | 慢连接下 Artifact 大页面上传采用压缩传输，降低发布耗时；不改变制品内容与来源记录。 |
| feat_resumed_session_file_read_cache | 会话恢复已读文件缓存匹配 | proprietary-all-rights-reserved | 恢复读取大量文件的长会话时，已读文件缓存按当时读取状态匹配，缩短恢复耗时；缓存只服务会话恢复，不记录文件内容来源。 |
| feat_memory_critical_usage_warning | 内存占用临界警告与安全重启提示 | proprietary-all-rights-reserved | 内存用量临界时显示可见警告，给出释放内存或安全重启的步骤；属运行时资源提示，不替代系统内存管理。 |
| fix_compound_shell_nested_rule_approval_mod_managed | 复合 Shell 命令嵌套片段 deny/ask 规则与托管机器 Mod 审批修复 | official-public-changelog | 规则覆盖复合命令嵌套片段；用户安装 Mod 的审批在托管机器上不放宽权限边界。 |
| fix_terminal_freeze_unclosed_script_dollar_subst | 短代码块未闭合 script 标签与深层 ${} 替换终端冻结修复 | official-public-changelog | 修复短代码块含大量未闭合 script 标签或深层 ${} 替换时终端冻结；属渲染稳定性，不改变代码语义。 |
| fix_read_deny_symlink_ide_atmention | Read 拒绝规则对 IDE @提及/改动/符号链接选择文件生效修复 | official-public-changelog | Read deny 规则覆盖 IDE 中 @提及、改动或经符号链接选择的文件；符号链接路径纳入文件访问规则判定。 |
| fix_large_file_plugin_code_pane_layout | 插件代码面板大文件单次最终宽度布局优化 | official-public-changelog | 插件代码面板打开大文件时按最终宽度只布局一次，减少重复绘制；不改变插件权限或插件能力。 |
| fix_plugin_local_folder_marketplace_stale_hotreload | 本地文件夹市场插件陈旧副本与符号链接热重载修复 | official-public-changelog | 修复本地文件夹市场安装插件在 plugin list/eval/update 显示陈旧副本，以及符号链接 --plugin-dir 热重载问题。 |
| fix_mods_load_first_session_after_upgrade | 升级后首个会话 Mod 未加载修复 | official-public-changelog | 修复升级后首个会话已安装 Mod 未被加载；Mod 属于插件打包单元内的钩子界面模块。 |
| fix_plugin_row_stale_background_tasks_fullscreen | 后台任务对话框全屏时插件提示行陈旧显示修复 | official-public-changelog | 后台任务对话框全屏打开时，插件提示行不再显示陈旧行；属界面状态同步修复。 |
| fix_plugin_pane_localhost_at_file_uri_link | 插件面板 localhost/@/大写主机/file: 链接绘制修复 | official-public-changelog | 修复插件面板链接为 localhost、路径含 @、大写主机或 file: 路径时不绘制；链接渲染边界不扩展文件访问权限。 |
| fix_plugin_box_border_unknown_terminal_launch_freeze | 插件未知边框 Box 导致启动冻结强退修复 | official-public-changelog | 插件绘制终端不认识边框样式的 Box 时不再导致启动冻结或强制退出；不新增插件系统权限。 |
| fix_supervised_background_session_mod_async_handler | Mod 屏幕处理器异步抛错导致监督/后台会话结束修复 | official-public-changelog | 插件屏幕处理器异步抛错时不再终结监督会话或后台会话；错误隔离在 Mod 绘制层。 |
| fix_plugin_region_zero_height_growing_interface_error | 无高度插件区域持续增长接口错误修复 | official-public-changelog | 无高度插件区域持续增长时不再以接口错误结束会话；区域尺寸异常被限制在插件界面层。 |
| fix_mod_ui_render_row_draw_engine_fallback | Mod ui.render 钩子行绘制抛错引擎自绘兜底 | official-public-changelog | Mod 的 ui.render 钩子写入值导致行绘制抛错时，引擎改为自绘行；失败行由宿主引擎兜底。 |
| fix_mod_client_region_failure_isolated | 失败 Mod Client 区域隔离并抛出 ui.fault | official-public-changelog | 绘制失败的 Mod Client 区域单独失败并抛出 ui.fault，不再拖垮周围 Mod 绘制；故障隔离到单个区域。 |
| fix_mod_band_failure_cards_step_aside | Mod 面板带绘制失败卡片避让修复 | official-public-changelog | Mod 面板带绘制失败时短暂让下方卡片避让，避免重叠；属界面布局容错。 |
| fix_failed_plugin_component_error_message | 失败插件组件无消息时 Error/空白原因修复 | official-public-changelog | 失败插件组件在失败原因无消息时不再显示 Error 或空白原因；错误信息回退为可诊断文本。 |
| fix_mod_band_pane_failure_author_line_names_mod | Mod 面板/带失败提示命名 Mod 且说明未绘制 | official-public-changelog | Mod 面板或带绘制失败时，作者可见提示行命名对应 Mod，并说明未绘制；便于定位失败插件。 |
| fix_published_artifact_short_code_block_browser_freeze | 已发布 Artifact 短代码块浏览器标签冻结修复 | official-public-changelog | 已发布 Artifact 页面短代码块含大量未闭合 script 标签时，不再冻结或崩溃阅读端浏览器标签。 |
| fix_mcp_403_insufficient_scope_error_naming_permission | MCP 403 权限不足错误命名缺失权限并指向重认证 | official-public-changelog | MCP 工具调用返回 403 insufficient_scope 时，错误信息命名缺失权限并指向 /mcp 重认证，不再误报登录过期。 |
| fix_feedback_zip_transcript_invalid_json_redaction | /feedback zip 转录脱敏后无效 JSON 行修复 | official-public-changelog | /feedback 保存到磁盘的 zip 中转录在密钥脱敏后出现无效 JSON 行的问题修复；导出转录保持可解析。 |
| fix_mcp_connectors_no_tools_after_old_handshake_drop | 旧握手丢弃后 MCP 连接器不列工具修复 | official-public-changelog | 服务器丢弃旧 MCP 握手后，连接器最长一天不列工具的问题修复；工具清单随连接协议状态恢复刷新。 |
| fix_repeat_mcp_signin_link_replaced | 重复 MCP 登录请求替换待处理链接修复 | official-public-changelog | 重复 MCP 登录请求不再替换待处理登录链接，避免链接失效；登录链接状态由单次认证流程持有。 |
| fix_usage_mcp_server_tool_call_crediting_connecting | /usage 连接中 MCP 工具调用记账修复 | official-public-changelog | MCP 服务器仍在连接或刚连接时发生的工具调用，在 /usage 中正确归属到对应服务器；连接阶段调用不再漏记。 |
| fix_plugins_claude_ai_missing_transient_server_error | claude.ai 插件瞬时服务器错误后丢失修复 | official-public-changelog | claude.ai 启用插件在瞬时服务器错误后不再从 Claude Code 会话中丢失；插件状态以同步结果为准恢复。 |
| fix_subagent_message_typed_twice_transcript | 运行中子代理消息转录重复显示修复 | official-public-changelog | 消息键入运行中子代理后，不再在子代理转录中显示两次；转录消息按单次接收记录。 |
| fix_subagent_handback_raw_task_id_name | 子代理 hand-back 原始任务 ID 显示名称修复 | official-public-changelog | 子代理无注册名称时，hand-back 消息不再显示原始任务 ID，而显示代理名称；名称缺失时保持稳定回退。 |
| fix_remote_control_file_not_arrived_notification | Remote Control 文件未到达通知与下载重试修复 | official-public-changelog | Remote Control 消息附带文件未到达时告知 Claude；单次下载失败后网络错误、超时或服务器错误最多重试两次。 |
| fix_remote_control_exit_message_queued_next_run | 退出时到达的 Remote Control 消息留待下次运行排队 | official-public-changelog | Claude Code 退出时到达的 Remote Control 消息不再标记已投递，保持排队等待会话下次运行处理。 |
| fix_auth_status_console_api_key_label | auth status Console API Key 标签识别修复 | official-public-changelog | claude auth status 不再把 Console 登录存储的 API Key 误报为 claude.ai，现标记为 api_key；VS Code 扩展据此识别 API Key 会话。 |
| fix_status_profile_api_key_both_in_use | /status 不再显示配置文件与 API Key 同时生效 | official-public-changelog | /status 不再把 API Key 旁的 Anthropic 配置文件显示为同时生效；未使用配置文件明确标记。 |
| fix_mid_session_model_switch_output_limit_compact | 会话内切换模型输出上限与压缩窗口保留修复 | official-public-changelog | Agent SDK setModel 等 set_model 请求切换模型后，新模型不再在重启前保留内置输出上限与自动压缩窗口；模型配置与上下文边界对齐。 |
| fix_mcp_server_disabled_mid_session_sdk_p_tools | SDK/-p 会话中途关闭 MCP 服务器工具残留修复 | official-public-changelog | SDK 与 -p 会话中途关闭 MCP 服务器后，其工具不再继续可用；服务器停用同步到工具清单。 |
| fix_mcp_list_get_escape_sequences_names_values | MCP 命令输出服务器名称值换行转义序列修复 | official-public-changelog | claude mcp list/get 以及 remove/login/logout 的未找到错误，不再打印 MCP 服务器名称和值中的换行与终端转义序列。 |
| fix_remote_control_chrome_flag_help_default | Remote Control chrome 标志帮助说明与默认值修复 | official-public-changelog | remote-control --help 修正 --[no-]chrome 默认说明；派生会话默认关闭 Claude in Chrome，除非显式传 --chrome。 |
| fix_background_subagent_auto_mode_redundant_reply | 自动模式后台子代理冗余回复修复 | official-public-changelog | 自动模式后台子代理每次报告后不再触发第二次冗余回复；报告完成即结束当前后台子代理回合。 |
| fix_subagent_auto_mode_end_after_handback | 自动模式子代理交还报告后立即结束 | official-public-changelog | 自动模式子代理交还报告给调用方后立即结束，不再多走无人接收的额外回合。 |
| fix_mcp_meta_alwaysload_false_deferred | 工具 _meta alwaysLoad false 保持延迟加载 | official-public-changelog | 工具自设 _meta anthropic/alwaysLoad 为 false 时，即使父服务器在 --mcp-config、Agent SDK 或插件配置中设为 alwaysLoad，该工具仍保持延迟加载。 |
| fix_vscode_extension_autosave_stall_read_write_edit | VS Code 自动保存无响应导致工具停滞跳过修复 | official-public-changelog | 编辑器停止响应扩展自动保存时，VS Code Read/Write/Edit 不再停滞十分钟后被跳过；工具等待与编辑器保存状态解耦。 |
| fix_vscode_agent_map_subagent_model_label | VS Code 代理地图子代理模型标注修复 | official-public-changelog | VS Code 代理地图不再用会话模型标注子代理；标签显示子代理实际运行模型，包括强制模型或子代理自身模型。 |
| fix_vscode_plugin_uninstall_wrong_installation | Manage plugins 对话框卸载插件错误安装修复 | official-public-changelog | Manage plugins 对话框卸载插件时，不再移除错误安装，也不再失败于项目级安装插件；卸载定位到对应安装范围。 |
| fix_vscode_signin_auth_code_step_back_same_method | VS Code 返回重选同登录方式停留在授权码步骤修复 | official-public-changelog | 登录流程返回并重选同一登录方式后，不再停留在授权码步骤；认证回退重新进入对应登录路径。 |
| fix_mcp_prompts_resources_list_changed_notification | MCP 提示与资源 list-changed 通知刷新修复 | official-public-changelog | 服务器发送 list-changed 通知但未声明 listChanged 时，MCP 提示和资源仍能刷新；通知事件驱动资源清单更新。 |
| fix_streamable_http_mcp_per_server_timeout | Streamable HTTP MCP 工具调用遵循服务器超时 | official-public-changelog | Streamable HTTP MCP 工具调用不再在约五分钟固定超时，遵循每个服务器配置的更长 timeout。 |
| fix_corrupted_transcript_unexpected_tool_use_id_self_heal | 损坏转录 unexpected tool_use_id 400 自愈修复 | official-public-changelog | 损坏转录导致 unexpected tool_use_id 400 死循环时，可自愈处自动修复；否则给出清晰错误并附 /rewind 提示，终止循环。 |
| fix_mcp_http_legacy_sse_4xx_connect | 旧版 HTTP+SSE MCP 服务器首请求 4xx 连接修复 | official-public-changelog | 仅说旧版 HTTP+SSE 的 http MCP 服务器在首个请求返回 422 或其他 4xx 错误时，连接不再失败；兼容旧传输握手。 |
| fix_goal_compaction_overflow_hook_session | 钩子驱动会话上下文溢出压缩而非结束 | official-public-changelog | 活动 /goal 等钩子驱动会话在上下文再次溢出时执行压缩，不再以 Prompt is too long 结束；响应式压缩后继续钩子流程。 |
| fix_active_goal_lost_after_resume_compaction | 恢复已压缩会话活动 /goal 丢失修复 | official-public-changelog | --continue 或 --resume 恢复已压缩会话时，活动 /goal 不再丢失；目标状态纳入会话恢复上下文。 |
| fix_claude_agents_flags_after_auto_update_relaunch | claude agents 自动更新重启保留命令行标志修复 | official-public-changelog | claude agents 自动更新重启后保留 --model、--effort、--permission-mode、--allow-dangerously-skip-permissions 和 --agent；重启不丢失启动配置。 |
| fix_language_server_project_wide_diagnostics_slowdown | 语言服务器项目级诊断导致单回合变慢修复 | official-public-changelog | 语言服务器为数千文件发布项目级诊断时，不再造成单回合延迟；诊断结果与代理回合调度解耦。 |
| fix_bedrock_vertex_foundry_opus_model_family | 托管平台 opus 子代理模型家族识别修复 | official-public-changelog | Bedrock、Vertex 或 Foundry 上模型 ID 无可识别模型家族的 opus 子代理，不再离开会话模型；除非显式设置默认 opus 模型环境变量。 |
| fix_self_hosted_runner_401_token_refresh_retry | 自托管 Runner 401 后令牌刷新重试修复 | official-public-changelog | 自托管 Runner 在几次令牌刷新失败后不再每回合 401；保持重试，并在收到 401 后重新获取令牌。 |
| fix_local_file_path_links_vscode_file_uri | 本地文件链接 VS Code file:// URI 修复 | official-public-changelog | VS Code 及其他需要 file:// URI 的终端中，本地文件路径链接可点击；链接协议形式与宿主要求对齐。 |
| fix_transcript_ordered_list_renumbering | 转录有序列表编号不再重排修复 | official-public-changelog | 转录不再重排用户消息中的有序列表编号；数字和 N) 标记按原样显示，列表编号保留用户输入形式。 |
| fix_ask_user_question_preview_note_option | AskUserQuestion 预览备注附着选项修复 | official-public-changelog | AskUserQuestion 预览备注不再附着到先前选择选项，而对应当前高亮选项；备注与选项选择状态同步。 |
| fix_ask_user_question_preview_mode_highlight_drop | AskUserQuestion 预览模式提交备注高亮选项丢失修复 | official-public-changelog | AskUserQuestion 预览模式下提交备注按 Enter 时，不再丢失高亮选项；提交动作保留当前选项与备注。 |
| fix_resumed_background_agent_interrupted_tool_batch | 恢复后台代理中断工具批次保留修复 | official-public-changelog | 恢复后台代理时，某个工具调用被带消息批准打断后的剩余工具批次不再丢失；中断批次由恢复流程续接。 |
| fix_resume_interrupted_turn_background_tasks_report | 恢复中断回合时报告遗留后台任务 | official-public-changelog | 以 CLAUDE_CODE_RESUME_INTERRUPTED_TURN 启动的本地 -p --resume，会报告前一进程遗留的后台任务；中断会话恢复不漏后台工作。 |
| fix_cloud_session_first_turn_sdk_mcp_tools_connecting | 云会话首回合缺少连接中 SDK MCP 工具修复 | official-public-changelog | 云会话首回合不再缺少仍在连接的 SDK 托管 MCP 服务器工具；连接中工具在后续到达时补齐到会话清单。 |
| fix_sdk_session_early_turn_deferred_tool_approval | SDK 会话早退回合保留延迟工具调用、完成工具结果与重启后审批提示 | official-public-docs-derived | SDK 会话在回合提前结束、worker 重启后持有审批提示，以及非流式兜底 result.usage 场景下，原先可能丢失延迟工具调用或已完成工具结果；修复后这些状态被保留。 |
| fix_mcp_stdio_server_shutdown_starting_session | 会话结束时仍在启动的 stdio MCP 服务器不再残留运行 | official-public-docs-derived | 会话结束时，仍处于启动阶段的 stdio MCP 服务器原先可能被遗留为运行进程；修复后随会话收尾停止。 |
| fix_mcp_signin_server_without_valid_url | 无有效 URL 的 MCP 服务器登录不再给出不透明 SDK 错误 | official-public-docs-derived | 缺少有效 URL 的 MCP 服务器原先登录失败并返回不透明 SDK 错误；/mcp 不再为这类服务器提供 Authenticate 入口。 |
| fix_usage_weekly_fable_limit_telemetry_off | 遥测关闭时每周 Fable 用量限制在 /usage 与 VS Code 计量器显示 | official-public-docs-derived | 遥测禁用时，每周 Fable 限制原先不出现在 /usage 与 VS Code 用量计量器；修复后限制信息正常显示。 |
| fix_model_picker_suffix_version_sonnet | /model 接受带日期或 -v1:0 后缀的 Sonnet 4.6 / Sonnet 5 ID | official-public-docs-derived | 当模型 ID 携带日期或 -v1:0 后缀时，/model 原先在纯 ID 被拒绝的情况下也拒绝 Sonnet 4.6 或 Sonnet 5；修复后可接受这类后缀形式。 |
| fix_disable_prompt_caching_haiku_main_model | DISABLE_PROMPT_CACHING_HAIKU 在 Haiku 为主模型时生效 | official-public-docs-derived | 当 Haiku 是会话主模型时，DISABLE_PROMPT_CACHING_HAIKU 原先不产生作用；修复后该提示缓存禁用开关按预期生效。 |
| fix_plugin_validate_missing_asset_paths | plugin validate 校验 outputStyles、themes、monitors、lspServers 缺失或越界路径 | official-public-docs-derived | 插件清单中的 outputStyles、themes、monitors、lspServers 路径缺失，或指向插件目录之外时，原先可通过校验；修复后 plugin validate 报告这些问题。 |
| fix_plugin_details_declared_mcp_servers_plugin_json | plugin details 展示 plugin.json 声明的 MCP 服务器数量 | official-public-docs-derived | 在 plugin.json 中声明 MCP 服务器的插件，原先 plugin details 显示 0 个 MCP 服务器；修复后正确列出声明条目。 |
| fix_marketplace_remove_uninstalled_plugins_listed | marketplace remove 列出随市场卸载的已安装插件 | official-public-docs-derived | 移除插件市场时，原先未说明哪些已安装插件会被一并卸载；修复后 plugin marketplace remove 列出这些插件。 |
| fix_windows_wsl_invalid_managed_policy_blocking_user_policy | Windows/WSL 无效或不可读托管策略不阻断用户可写策略应用 | official-public-docs-derived | Windows/WSL 下 HKLM 或 managed-settings.json 中的管理员策略存在但无效、不可读时，原先会阻止 HKCU 与 WSL /etc/claude-code 用户可写策略；修复后无效托管策略不再覆盖用户策略。 |
| fix_skill_namespace_rules_claude_ai_anthropic_skills | anthropic-skills / claude-ai 命名空间规则只覆盖 claude.ai 同步技能 | official-public-docs-derived | Skill(anthropic-skills:*) 与 Skill(claude-ai:*) 允许规则原先可能覆盖同名插件或其他技能；修复后只匹配从 claude.ai 同步的技能；对应命名空间文件夹、命令与 MCP 服务器的旧加载行为同步收敛。 |
| improve_batch_worktree_create_hook_worktrees | /batch 在 WorktreeCreate Hook 提供代理工作树时也可运行 | official-public-docs-derived | /batch 原先只在 Git 仓库内部运行；改进后当 WorktreeCreate Hook 提供代理工作树时，批量改动流程也可在这些工作树中执行。 |
| improve_plugin_hook_shell_quoting_validation | plugin validate 警告 shell 形式 Hook 未给 ${CLAUDE_PLUGIN_ROOT} 加引号 | official-public-docs-derived | shell 形式 Hook 中 ${CLAUDE_PLUGIN_ROOT} 未加引号时，含空格的插件路径会断裂；plugin validate 现在对此给出警告，插件 Hook 失败错误也会指明出错插件。 |
| improve_synced_skill_short_name_menu_display | claude.ai 同步技能在菜单中按短名显示 | official-public-docs-derived | 当没有其他命令占用短名时，/、/skills、/context 与 /plugin 已安装列表原先显示 anthropic-skills:<name> 前缀；改进后按 claude.ai 同步技能的短名展示。 |
| improve_hook_detail_screen_kind_location | Hook 详情页说明 Hook 类型与修改位置，而非固定指向 settings.json | official-public-docs-derived | /hooks 详情页原先总是指向 settings.json；改进后说明 Hook 属于哪一类以及应在何处修改；hooks-disabled、safe mode 与 managed-hooks-only 提示也改为一句平实说明。 |
| fix_plugin_uninstall_data_kept_shared_folder | 插件文件夹被其他插件共用或安装记录不可读时卸载保留数据并说明 | official-public-docs-derived | plugin uninstall --json 与 /plugin 对话框原先未说明数据保留条件；当文件夹被另一已安装插件使用，或安装记录无法读取时，插件数据被保留并明确标注。 |
| fix_mods_load_after_upgrade_first_session | 升级后首个会话已安装 Mod 正常加载 | official-public-docs-derived | 升级后的第一个会话中，已安装 Mod 原先可能不加载；修复后 Mod 在首次升级会话正常载入。 |
| cap_you_should_know_mod | You Should Know 内置 Mod：侧代理观察并提示遗漏事项 | official-public-document-entry | Built-in mod where a side agent watches the session and flags items the user or Claude might miss; first-party telemetry-gated entry. |
| cap_nonstreaming_timeout_retries | CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES：非流式超时重发上限 | official-public-document-entry | Environment variable caps resends of a timed-out non-streaming fallback request. |
| cap_mid_session_model_output_limit_preserved | 会话中途切换模型后保留输出上限与自动压缩窗口 | official-public-document-entry | Fix: a set_model request no longer leaves the new model on the built-in output-token limit and auto-compact window until restart. |
| cap_remote_control_attachment_retry | Remote Control 附件下载失败重试 | official-public-document-entry | Message attachment over Remote Control retries up to twice after network error, timeout or server error. |
| cap_mid_session_mcp_server_tools_removed | 会话中途关闭 MCP 服务器后移除其工具 | official-public-document-entry | Fix: switching off an MCP server added mid-session in SDK and -p sessions no longer leaves its tools available. |
| cap_managed_mcp_plugin_restriction_refusal | 托管设置限制 MCP 服务器为插件时拒绝手动添加 | official-public-document-entry | claude mcp add refuses and explains when managed settings restrict MCP servers to plugins. |
| cap_otel_settings_variables_ignored | 项目与本地设置忽略 OpenTelemetry 导出变量 | official-public-document-entry | Project and local settings ignore OTEL export, endpoint and content-capture variables such as telemetry enablement and OTEL_LOG_*. |
| cap_worktree_session_project_skills_load | Worktree 会话加载主仓库项目技能 | official-public-document-entry | Project skills from the main repository load in --worktree sessions when .claude/skills is untracked. |
| cap_resumed_subagent_mcp_definitions_not_rerendered | 恢复后的子代理不重复渲染 MCP 工具定义 | official-public-document-entry | Resumed subagents and teammates keep loaded MCP tool definitions to preserve prompt caching. |
| cap_plugin_install_newer_version_update_hint | 已安装插件提示市场新版本与更新命令 | official-public-document-entry | claude plugin install on an installed plugin reports a newer marketplace version and names claude plugin update. |
| cap_agent_panel_keyboard_cursor_follow | 代理面板行点击后键盘光标跟随选中行 | official-public-document-entry | Mouse click on an agent-panel row leaves the keyboard cursor on the selected row. |
| cap_agent_panel_escape_deselects_row | Esc 在代理面板取消选中行而非中断运行回合 | official-public-document-entry | Esc deselects the selected agent-panel row instead of interrupting the running turn. |
| cap_dialog_list_fullscreen_paging_keys | 全屏对话框列表支持 PgUp/PgDn 翻页 | official-public-document-entry | Dialog list such as /skills responds to PgUp and PgDn in fullscreen mode. |
| cap_heapdump_native_js_classification | /heapdump 摘要区分 JS 堆快照与原生内存 | official-public-document-entry | Heapdump summary no longer reports native memory when memory resides in the JS heap snapshot. |
| cap_bash_edit_diff_snapshot_cleanup | Bash edit-diff 临时快照目录自动清理 | official-public-document-entry | Abandoned snapshot directories delete immediately; remaining directories delete on Claude Code exit. |
| cap_workflow_list_run_pointer_and_stop_fix | /workflows 列表新运行时指针与停止动作跟随目标 | official-public-document-entry | A new run while the list open no longer moves the pointer or stops another run. |
| cap_tabbed_dialog_no_color_tab_focus_highlight | 无颜色模式下标签对话框保留标签焦点高亮 | official-public-document-entry | Selected tab in /config, /plugin, /permissions shows focus highlight while the tab bar has focus with NO_COLOR. |
| cap_plugin_installed_list_mouse_wheel_scope | /plugin 已安装列表鼠标滚轮作用于列表本身 | official-public-document-entry | Mouse wheel over the Installed list scrolls the list rather than the pane behind it. |
| cap_list_hover_highlight_after_filter | 列表悬停高亮在滚动或过滤后清除 | official-public-document-entry | Hover highlight no longer lingers on a row after scroll or filter moves the mouse away. |
| cap_narrow_list_row_ellipsis_wrap | 窄终端长列表行截断为省略号而非换行 | official-public-document-entry | Long rows such as the /remote-control menu wrap onto one line with ellipsis in narrow terminals. |
| cap_hook_mcp_detail_narrow_value_wrap | /hooks 与 /mcp 详情窄终端长值不覆盖下一行 | official-public-document-entry | Detail views keep a long value on its row instead of printing over the next row in narrow terminals. |
| cap_list_screen_reader_number_selection | 列表状态选项支持屏幕阅读器数字选择 | official-public-document-entry | Skill state options in /plugin are answerable by typing a number in screen-reader mode. |
| cap_windows_tmpdir_bash_permission | Windows Bash 写入 TMPDIR 不再权限拒绝 | official-public-document-entry | Windows Bash commands writing to $TMPDIR succeed without Permission denied. |
| cap_windows_session_backup_exe_race | Windows 并发会话不互删 claude.exe 备份 | official-public-document-entry | A race between simultaneous session updates no longer deletes another session claude.exe backup. |
| cap_startup_policy_fetch_no_retry | 托管设置与策略获取不对注定失败请求重试 | official-public-document-entry | Managed settings and policy fetches skip requests that can never succeed. |
| cap_startup_nonblocking_git_telemetry_model_checks | 启动首帧前不阻塞读取 Git、遥测与模型升级检查 | official-public-document-entry | Git reads, startup telemetry and Bedrock/Vertex model-upgrade checks do not run before the first frame. |
| cap_resumed_file_cache_matches_read_state | 长会话恢复文件缓存匹配读取时状态 | official-public-document-entry | Restored file cache matches files as they were read to improve resume time. |
| cap_compacted_long_session_resume_speed | 压缩超长会话恢复速度改善 | official-public-document-entry | Compacted very long sessions resume faster, especially through Agent SDK and Claude Desktop. |
| cap_large_first_prompt_summary_recovery | 超大首提示词单独摘要以恢复超长提示会话 | official-public-document-entry | A very large first prompt is summarized on its own instead of omitted from the summary. |
| cap_auto_mode_prompt_cache_reused_after_resume | 新进程恢复会话后自动模式复用提示缓存 | official-public-document-entry | The permission classifier reuses its earlier prompt cache after a session resume in a new process. |
| cap_auto_mode_denial_outcome_scope | 自动模式拒绝覆盖结果而非仅原命令 | official-public-document-entry | Denial message treats the denial as covering the outcome, not only the exact command. |
| cap_dangerous_rm_variable_target_check | 危险 rm 检查覆盖变量派生目录与反斜杠目标 | official-public-document-entry | Dangerous-rm flags a shell variable followed by a top-level directory, cwd-derived variable, or backslash-only target. |
| cap_macos_local_binding_sandbox_guidance | macOS 本地开发服务器端口绑定失败指向沙箱网络配置 | official-public-document-entry | Sandbox guidance points to sandbox.network.allowLocalBinding when a local dev server cannot bind a port. |
| cap_agents_json_file_and_empty_prompt | --agents 接受 JSON 文件路径并允许空 prompt | official-public-document-entry | --agents accepts a JSON file path with -p and allows an empty prompt. |
| cap_batch_worktree_hook_support | /batch 在 WorktreeCreate Hook 提供工作树时运行 | official-public-document-entry | /batch runs where a WorktreeCreate hook provides agent worktrees, not only inside a git repository. |
| cap_plugin_hook_root_quote_validation_warning | 插件 Hook 未引用 CLAUDE_PLUGIN_ROOT 时校验告警 | official-public-document-entry | plugin validate warns when a shell-form hook leaves CLAUDE_PLUGIN_ROOT unquoted for paths with spaces. |
| cap_deep_research_scope_required_fields | /deep-research 长研究简报移除未用必填字段 | official-public-document-entry | The scope step output removes unused required fields to improve long-research reliability. |
| cap_artifact_design_plain_prose_skill | 制品页面设计技能要求平实直接文字 | official-public-document-entry | The bundled artifact-design skill asks Claude for plain, direct prose in published artifact pages. |
| cap_large_artifact_compressed_upload | 慢连接下大页面制品压缩上传 | official-public-document-entry | Large artifact page uploads are sent compressed on slow connections. |
| cap_claude_md_startup_notice_instruction_file_count | CLAUDE.md 启动通知合并统计指令文件与 @-imports | official-public-document-entry | The large CLAUDE.md notice counts instruction files together to catch many mid-sized files and imports. |
| cap_debug_env_variable_ignored_source_naming | 调试日志标注被启动环境覆盖忽略的设置 env 变量 | official-public-document-entry | Debug logs name settings env variables ignored because the launch environment already sets them. |
| cap_tabbed_dialog_keyboard_focus_transfer | 标签对话框键盘焦点在标签行与内容间转移 | official-public-document-entry | Up/down move focus between the tab row and content; a list responds only while focused. |
| cap_help_sandbox_tab_list_key_navigation | /help 与 /sandbox 标签列表内方向键切换 | official-public-document-entry | Left/right and Tab switch tabs from inside a list; an empty custom commands tab does not trap keys. |
| cap_standard_dialog_frame_prompts | 安装/桌面/权限/插件提示使用标准对话框框架 | official-public-document-entry | Install-github-app, desktop, auto-mode prompts and plugin marketplace/command prompts use the standard dialog frame with key hints; Ctrl+C/D cancels on the second press. |
| cap_workflow_mcp_list_paging_and_mouse | /workflows 与 /mcp 列表支持翻页、j/k、鼠标与停止动作 | official-public-document-entry | Lists page with PgUp/PgDn, Home/End, j/k and mouse; arrows follow select rebinds; x stops a workflow run. |
| cap_plugin_detail_menu_home_end_click | 插件详情与远程控制菜单支持 Home/End 与点击 | official-public-document-entry | Plugin/marketplace details and the connected remote-control menu support Home/End and row click. |
| cap_background_workflow_row_progress_fields | 后台工作流行展示名称、进度、代理数、耗时与 token | official-public-document-entry | The background workflow row shows name, progress bar, agent count on wide terminals, elapsed time, total tokens and large-workflow warning. |
| cap_plugin_installed_list_column_alignment | /plugin 已安装列表按状态、名称、类型、详情对齐 | official-public-document-entry | Installed list rows line up in columns across every section. |
| cap_skills_list_name_onoff_single_line | /skills 列表名称在前、开关单列、窄终端单行 | official-public-document-entry | Each row leads with the skill name; check/circle shows on/off; it stays one line in narrow terminals. |
| team_idle_row_collapse | 空闲队友行折叠：超过三个空闲代理合并为 N idle agents 行 | official-public-document-entry | 空闲队友面板在超过三个空闲代理时，将多余行折叠为一条 N idle agents 汇总行；选中可展开，Esc 可折叠；工作中、失败中或正在查看的队友保留独立行。 |
| feat_compaction_spinner_token_timer | 压缩进度条：压缩开始计时并流式统计摘要 token | official-document-derived | 压缩（compaction）进度提示在压缩开始时启动计时，并随摘要 token 流式计数；替代旧的百分比进度条。 |
| feat_artifact_db_ordered_page_view_level | Artifact 数据库有序分页查询与查看层级（as_level view） | official-document-derived | Artifact 数据库有序查询返回完整页时标明分页状态及后续读取方式；写入结果区分查看者私有 data/users/ 子树访问，并补充 view 层级。 |
| fix_subagent_resume_mcp_definition_prompt_cache | 已恢复子代理/队友不再重复渲染 MCP 工具定义以保护提示缓存 | official-public-changelog-entry | 恢复后的子代理与队友不再重新渲染此前已加载的 MCP 工具定义，避免重复定义打断对应代理的提示缓存。 |
| fix_headless_resume_cost_usage_totals | 无头恢复会话退出时保存成本与用量累计 | official-public-changelog-entry | 无头恢复（claude -p --resume、SDK、VS Code 扩展窗口重载）不再把成本和用量清零；会话退出时保存累计总量。 |
| fix_cloud_remote_env_only_newest_20 | 云会话 /remote-env 读取账号环境数量限制修复 | official-public-changelog-entry | 修复云会话创建和 /remote-env 只读取账号最新 20 个环境的问题。 |
| fix_interrupted_reply_duplicate_message | 新消息打断回复时避免重复发送同一条回复 | official-public-changelog-entry | 修复 Claude 在回复中途被新消息打断后，偶尔重复发送同一条回复的问题。 |
| cap_workflow_per_run_concurrent_agent_limit | Workflow 工具单次运行并发代理上限配置 CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS | official-public-changelog-entry | CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS（1–256）用于提高 Workflow 工具单次运行的并发代理数量上限，适配推理密集型扇出。 |
| feat_worktree_hard_link_checkout_refuse | Worktree 拒绝符号链接目录或硬链接 Git 布局检出 | official-public-changelog-entry | 新建 worktree 时拒绝 .git 目录为链接、或包含硬链接的 Git 目录布局，例如 git-new-workdir 与 cp -al 复制；普通 clone 作为替代。 |
| fix_ide_model_picker_selection_apply | IDE 模型选择器或启动后 applyFlagSettings 模型选择生效修复 | official-public-changelog-entry | 修复 IDE 模型选择器改动、或启动后经 applyFlagSettings 改变模型时，模型选择未实际应用的问题。 |
| fix_nested_teammate_via_agent_name_param | Agent 工具 name 参数误派生嵌套队友修复 | official-public-changelog-entry | 修复队友会话通过 Agent 工具 name 参数意外再派生嵌套队友的问题；与仅主会话可派生队友的团队边界一致。 |
| fix_workflow_background_shell_mcp_cleanup | Workflow 回交后后台 Shell 与 MCP 服务器清理 | official-public-documentation | Workflow 代理回交报告后，后台 Shell 和 MCP 服务器有时仍继续运行；该修复覆盖报告交接后的资源清理。 |
| fix_code_mode_background_command_empty_output_notice | 后台慢命令空输出与时限通知 | official-public-documentation | 慢命令转入后台后，脚本输出为空时代理未收到提示；claude -p 与 Agent SDK 后台命令时限通知也在修复范围内。 |
| feat_disable_response_compression_setting | CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION 响应压缩开关 | official-public-documentation | 代理截断压缩响应的网关后，可设置该变量请求未压缩模型响应；当前不建议用于自托管 Runner 或 Remote Control。 |
| feat_send_now_key | Send-Now 快捷键：打断当前回合并发送排队消息 | official-public-changelog-entry | ctrl+enter 或 ctrl+x ctrl+s 中断当前回合并一次性发送全部排队消息；已发送与排队消息在模型接收前以灰色展示。 |
| settings_precedence_stack | 设置优先级栈：托管 > CLI/环境 > 项目本地 > 共享项目 > 用户设置 | official-public-document-entry | 记录 Claude Code 设置来源的覆盖顺序：托管设置、命令行/环境覆盖、项目本地、共享项目与用户设置；有序列表类配置整体取自最高优先级来源，不跨来源合并。 |
| team_task_dependency | 团队任务依赖：完成任务自动解除下游阻塞 | official-public-document-entry | 记录共享任务列表中的依赖关系与自动解锁规则；任务状态包括 pending、in progress、completed，认领使用文件锁避免并发竞争。 |
| checkpoint_snapshot_retention_30d | 检查点文件快照默认约 30 天保留期；过期快照缺失可导致还原失败 | official-public-document-entry | 记录检查点快照的保留边界：最近 100 个检查点保留文件快照，旧快照随会话最后保存时间默认约 30 天清理；缺失快照的检查点只能还原对话或提示失败。 |
| fix_auth_login_save_failure_exit_code | auth login 保存失败退出码与诊断 | official-public-documentation-entry | claude auth login 在 claude.ai 登录无法保存时退出码为 1，并提示检查残留锁文件或磁盘已满；不把成功误报为 Login successful。 |
| feat_context_fullscreen_shorter_output | /context 全屏输出精简与单位图例 | official-public-documentation-entry | /context 在全屏模式缩短输出，减少短窗口滚动；图例只标注一次单位。 |
| improvement_usage_memory_many_sessions | /usage 在多历史会话场景的峰值内存与速度改进 | official-public-documentation-entry | 针对近期会话较多的机器，优化 /usage 峰值内存占用和速度；属于性能改进条目，不记录内部算法实现。 |
| cap_voice_dictation | 语音口述输入 Tap-mode Voice Dictation | official-public-documentation-entry | 终端/IDE 语音口述输入；麦克风空闲超时、发送提示词停止、面板遮挡或音频中断时停止。官方 changelog 记录行为边界，不收录内部识别模型。 |
| entry_2_1_289_gateway_telemetry_google_oauth | Gateway telemetry Google Cloud OTLP export destination | official-public-document-entry | Claude apps gateway telemetry.forward_to 支持 auth: { google: {} }，使用 Google Cloud 凭证直接导出到 Google Cloud OTLP 端点；仅记录公开网关配置形态。 |
| entry_2_1_289_mcp_alwaysload_defer_tool_search | MCP alwaysLoad false defers tool definitions behind tool search | official-public-document-entry | MCP 服务器或工具设置 _meta anthropic/alwaysLoad 为 false 时，工具定义推迟到工具搜索阶段加载；用于降低启动上下文占用。 |
| entry_2_1_332_vscode_diff_close_unapplied_notification | VS Code proposed diff close leaves edit unapplied notification | official-document-derived-entry | 关闭提议 diff 且编辑未应用时，VS Code 增加更多场景通知；已答复 diff 的拆分副本不再重复推送 diff 通知。 |
| entry_2_1_332_vscode_panel_open_long_session_and_diagnostics_speed | VS Code panel open, long session stream and large-workspace diagnostics speed | official-document-derived-entry | VS Code 改进 Claude 面板打开速度、长会话流式回复性能，以及超大工作区诊断读取速度。 |
| fix_vscode_diff_notification_split_copy_stale | VS Code：关闭建议差异导致编辑未应用时补提示；已应答差异的分屏副本不再重复差异通知 | changelog-derived | 官方 changelog 2.1.332：关闭建议 diff 留下未应用编辑时给出通知；已应答 diff 的分屏副本上停止重复 diff 通知。 |
| improvement_computer_use_setup_screen_recording_resume | computer use 安装：屏幕录制权限提示可重启 Claude Code 并恢复对话 | changelog-derived | 官方 changelog 2.1.332：computer use 设置流程中，屏幕录制权限提示可重启 Claude Code，并在重启后恢复聊天对话。 |
| improvement_compressed_proxy_zlib_plain_error | 代理/网关截断压缩响应时：回合以普通文案结束，不再暴露原始 ZlibError | changelog-derived | 官方 changelog 2.1.332：代理或网关切断、损坏压缩响应时，回合以普通文字错误结束，不再输出原始 “ZlibError fetching” 文本。 |
| fix_local_mcp_server_stdout_freeze_ctrlc | 本地 stdio MCP 服务器泛滥标准输出导致终端冻结：Ctrl+C 可忽略响应的冻结修复 | changelog-derived | 官方 changelog 2.1.332：本地 MCP 服务器向标准输出大量刷屏时，终端冻结且忽略 Ctrl+C；该问题修复为不再出现此冻结。 |
| fix_prompt_at_long_unbroken_string_hang | 提示词或管道输入中 @ 后超长无分隔字符串（如内嵌字体的压缩 CSS）导致挂起修复 | changelog-derived | 官方 changelog 2.1.332：提示词或管道输入中 @ 跟随超长无空白字符串（例如内嵌字体的 minified CSS）曾造成长时间挂起；该解析问题已修复。 |
| fix_mcp_sse_stream_reconnect_tool_hang | SSE MCP 服务器事件流断开后重连端点异常：未手动重连前工具调用挂起或拒绝修复 | changelog-derived | 官方 changelog 2.1.332：SSE MCP 服务器事件流被切断、换用新端点或未恢复后，曾挂起或拒绝所有工具调用，直到手动重连；该连接恢复问题已修复。 |
| fix_remote_control_usage_limit_reset_report | Remote Control：用量限额重置后仍被报为已达上限的状态修复 | changelog-derived | 官方 changelog 2.1.332：用量限额已经重置后，Remote Control、IDE 与 SDK 客户端仍可能报告达到上限；该状态同步问题已修复。 |
| improvement_windows_company_pc_startup_stability | Windows 部分公司 PC：启动后无输出退出的稳定性修复 | changelog-derived | 官方 changelog 2.1.332：在部分公司配发 Windows PC 上，Claude Code 启动后不久可能无输出退出；该稳定性问题已改善。 |
| improvement_computer_use_reduced_context_until_needed | computer use：在 Claude 使用前尽量少占上下文 | changelog-derived | 官方 changelog 2.1.332：computer use 改进为在实际使用前减少上下文占用，避免早期视觉信息过度进入会话上下文。 |
| entry_2_1_332_otel_tool_input_text_length | OpenTelemetry tool_input text length recording boundary | proprietary-all-rights-reserved | OpenTelemetry tool_input records only the length of text sent through SendUserMessage or the Cowork message tool unless OTEL_LOG_ASSISTANT_RESPONSES enables response logging. |
| entry_2_1_332_voice_dictation_idle_timeout_extended | Tap-mode voice dictation extended idle timeout | proprietary-all-rights-reserved | Tap-mode voice dictation keeps the microphone open until 60 seconds without new words or 10 minutes; unsent draft text is retained and the next tap appends to it. |
| entry_2_1_332_plugin_marketplace_windows_file_lock_retry | Windows plugin marketplace file-lock retry | proprietary-all-rights-reserved | On Windows, claude plugin marketplace add waits and retries when another program, such as a virus scanner, briefly holds downloaded plugin files. |
| fix_keybinding_chord_meta_alt_unbind | 键位和弦解绑 meta/alt 别名残留首键等待修复 | proprietary-all-rights-reserved | keybindings.json 中解除和弦绑定时，若按键拼写为 meta 而绑定为 alt（或反向），首个按键仍等待第二键；该残留状态已修复。 |
| fix_mcp_builtin_connection_telemetry_unused | 未启用内置 MCP 服务器不再上报连接失败事件 | proprietary-all-rights-reserved | 账户未开启的内置服务器在每次启动时被上报为失败 mcp_server_connection 事件；修复后遥测只反映实际启用的连接。 |
| feat_model_footer_different_model_flag | 模型切换状态页脚提示 | proprietary-all-rights-reserved | 模型切换状态页脚提示：会话处于另一模型时保留页脚，直到用 /model 选择模型 |
| fix_stats_local_timezone_day_boundary | /stats 活动按本地时区日期统计，而非 UTC 日期日界 | proprietary-all-rights-reserved | /stats 活动按本地时区日期统计，而非 UTC 日期日界 |
| fix_macos_keychain_readable_not_save_signout_repeat | macOS 钥匙串可读但不可写时，会话到期停止并说明原因，其他会话保持登录 | proprietary-all-rights-reserved | macOS 钥匙串可读但不可写时，会话到期停止并说明原因，其他会话保持登录 |
| fix_autocompact_pct_override_runtime_stale | CLAUDE_AUTOCOMPACT_PCT_OVERRIDE 从 settings.json | proprietary-all-rights-reserved | CLAUDE_AUTOCOMPACT_PCT_OVERRIDE 从 settings.json 移除后，运行中会话不再继续沿用 |
| fix_terminal_setup_keybindings_block_comment_corruption | /terminal-setup 不再破坏 VS Code settings 或 keybindi | proprietary-all-rights-reserved | /terminal-setup 不再破坏 VS Code settings 或 keybindings 块注释；未闭合字符串下保留 Shift+Enter 绑定 |
| fix_remote_control_off_explanation_missing_list | 云会话或其他电脑未列出时，跨会话消息说明 Remote Control 已关闭 | proprietary-all-rights-reserved | 云会话或其他电脑未列出时，跨会话消息说明 Remote Control 已关闭 |
| fix_stream_idle_timeout_gateway_custom_base_url | CLAUDE_STREAM_IDLE_TIMEOUT_MS 在网关、自定义 base URL 和 | proprietary-all-rights-reserved | CLAUDE_STREAM_IDLE_TIMEOUT_MS 在网关、自定义 base URL 和云提供商上延长 5 分钟连接限制 |
| fix_oauth_refresh_lock_temp_files_pileup | 配置目录不再堆积 .oauth_refresh.lock.owner.tmp.* 残留临时文件 | proprietary-all-rights-reserved | 配置目录不再堆积 .oauth_refresh.lock.owner.tmp.* 残留临时文件 |
| fix_aws_gcp_credentials_without_home_env | 无 HOME 环境变量启动时，AWS credential_process 辅助与 Google | proprietary-all-rights-reserved | 无 HOME 环境变量启动时，AWS credential_process 辅助与 Google Cloud 默认凭证仍可读取 |
| fix_transcript_local_gc_concurrent_rewrite_message_loss | 另一进程重写转录文件期间裁剪本地转录 GC，不再丢失已保存消息 | proprietary-all-rights-reserved | 另一进程重写转录文件期间裁剪本地转录 GC，不再丢失已保存消息 |
| fix_attach_agents_move_to_background_key | claude attach 与 claude agents 会话中，移到后台按键生效；Ctrl+ | proprietary-all-rights-reserved | claude attach 与 claude agents 会话中，移到后台按键生效；Ctrl+B d 需在 800 ms 内按下 d |
| doc_subagent_mcp_servers_field | Subagent `mcpServers` frontmatter field | official-public-documentation-entry | 子代理 frontmatter 的 mcpServers 字段可引用已配置服务器或内联 MCP 定义；内联服务器在子代理启动时连接，最后一个使用代理结束后断开；插件子代理忽略该字段。边界：只记录配置作用域，不收录内部 MCP 实现。 |
| doc_subagent_concurrent_limit | Concurrent subagent limit and `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | official-public-documentation-entry | 默认会话同时运行 20 个子代理；达到上限后新的 Agent 派生失败并报 Concurrent subagent limit reached，数量回落到阈值以下才可再派生；环境变量可设为正整数；ultracode 会话豁免该限制。 |
| doc_workflow_capability_self_query | 能力：查询自身功能与文档限制 | proprietary-all-rights-reserved | 代理可回答自身特性与限制；答案查阅当前 Claude Code 公开文档，不局限于本机运行版本。 |
| doc_team_subagent_definition_teammate | Agent Teams：复用子代理定义作为队友角色 | proprietary-all-rights-reserved | 启动队友时可引用项目、用户、托管或插件作用域的子代理类型；同一角色定义可同时作为委派子代理和 Agent Teams 队友复用。 |
| doc_team_size_token_coordination_boundary | Agent Teams：团队规模受 token 成本与协调开销约束 | proprietary-all-rights-reserved | 队友数量无硬性上限，但每个队友有独立上下文窗口并独立消耗 token；队友越多，任务通信与协调开销越高，需按任务粒度选择规模。 |
| doc_agent_team_compare_subagents | Agent Teams 与 Subagents 并行模型适用边界比较 | official-public-documentation-entry | 两者都可并行工作：Subagents 由主代理派生并回报结果；Agent Teams 通过共享任务列表协调队友。无团队的分离会话消息协作应走跨会话消息机制。 |
| doc_agent_team_context_communication | Agent Teams 队友独立上下文窗口与项目上下文通信范围 | official-public-documentation-entry | 每个队友拥有独立上下文窗口；派生时加载普通会话同等的 CLAUDE.md、MCP 服务器与技能，并接收 Lead 派生提示；Lead 会话历史不自动带入队友上下文。 |
| doc_agent_team_token_usage_boundary | Agent Teams token 用量随活跃队友增长与成本权衡边界 | official-public-documentation-entry | 团队 token 用量随活跃队友数和各自上下文窗口增长；研究、评审与新功能通常值得额外成本，例程任务使用单会话更经济；进程内队友请求另有上下文计量边界。 |
| doc_subagent_scope_config | 子代理定义文件作用域与优先级位置配置 | official-public-documentation-entry | 子代理定义按托管设置、`--agents` CLI 标志、项目 `.claude/agents/` 等位置确定作用域；同名定义按更高优先级位置覆盖。 |
| doc_subagent_preload_skills | 子代理启动时 skills 字段预加载技能内容 | official-public-documentation-entry | `skills` 字段在子代理启动时把指定技能内容注入上下文，使子代理无需执行期自行发现和加载技能；完整技能内容注入占用子代理上下文。 |
| doc_permission_prompt_comment | 权限提示单条批准/拒绝答复附加评论字段 | official-public-documentation-entry | 多数 Bash、PowerShell、文件与 MCP 权限提示可在 Yes/No 上按 Tab 打开评论字段；WebFetch 与浏览器提示不提供该字段，会话永久允许或保存规则选项也不接收评论。 |
| doc_subagent_extended_thinking_inheritance | 子代理继承主会话 Extended thinking 配置 | configuration-documentation | 官方子代理文档：子代理继承主对话的 extended thinking 配置；没有按单个子代理单独设置 thinking 的字段。 |
| doc_subagent_api_error_partial_output | 子代理 API 错误与部分输出回交 | configuration-documentation | 子代理因限流、过载或服务器错误结束时，把失败报告回交主会话；前台子代理若已产出文本，Agent 工具返回截断部分输出并说明任务未完成。 |
| doc_subagent_nested_model_inheritance | 嵌套子代理模型默认继承父级 | configuration-documentation | 嵌套子代理默认运行在派生它的父级子代理模型上；要切换模型，需在子代理 model 字段或调用参数中显式指定。 |
| doc_team_task_assign_claim_dependency | 团队任务清单：分配、领取与依赖阻塞 | configuration-documentation | 共享任务列表含 pending、in progress、completed 状态；任务可依赖其他任务，依赖未完成时显示 blocked；队友不自行领取阻塞任务，但主会话或 team lead 仍可分配。 |
| doc_settings_scope_files_comparison | 设置文件作用域比较（机器/队友/云会话/项目） | configuration-documentation | 不同设置文件按当前机器、队友机器、云会话与项目目录确定可达范围；从对应目录启动 Claude Code 时，用户、项目共享、项目本地与托管文件分别作用于不同文件夹集合。 |
| doc_settings_broken_headless_run_skip | 无头 -p 运行损坏设置跳过与 stderr 报告 | configuration-documentation | -p 运行无对话框；除托管设置文档无法解析外，损坏的用户、项目或本地设置文件或其损坏值会被跳过，其余配置继续加载；默认 text 输出在 stderr 列出未加载内容。 |
| doc_settings_list_keys_merge_not_override | 同类列表键合并而非整体覆盖 | configuration-documentation | permissions.allow 等列表键在多个设置文件中出现时合并条目，各文件可追加规则而不移除其他文件条目；fallbackModel 等模型列表或模型条目按各自有序链或合并规则处理。 |
| doc_notebook_replace_cell_output_cleared | NotebookEdit 替换代码单元清除保存输出 | official-public-documentation | NotebookEdit 替换代码单元源码后，执行计数与已保存输出被清除；需要重新运行该单元及其依赖函数或变量所在单元。 |
| cli_replay_user_messages | --replay-user-messages 用户输入回执重放开关 | configuration-documentation | 要求 stdin 与 stdout 均为 stream-json；把来自 stdin 的用户消息重新发到 stdout 作为接收确认；需配合 --input-format/--output-format stream-json，不改变权限或模型调用。 |
| doc_session_script_structured_interfaces | 脚本读取会话结构化结果、transcript 路径与事件流接口 | official-public-documentation-entry | 非交互 -p 配合 JSON/stream-json 获取结果、会话 ID、用量与成本；可 --resume 现有会话发送后续提示；Hook 与状态行命令接收 transcript_path；Agent SDK 按消息流嵌入应用。 |
| doc_subagent_model_allowlist_fallback | 子代理模型被 availableModels 允许列表阻止时的回退顺序 | official-public-documentation-entry | 被阻止的非 web-fetch 子代理模型依次回退：家族别名下最新允许版本（支持替换的提供商）、CLAUDE_CODE_SUBAGENT_MODEL、主会话或派生父级模型；交互顶层子代理会提示请求模型与替换结果。 |
| doc_tool_glob_grep_platform_availability | Glob/Grep 在平台默认工具集中的可用性条件 | official-public-documentation-entry | Windows 默认包含 Glob；macOS/Linux/WSL 默认由 Bash 内 bfs/ugrep 替代；可由 --tools/--allowedTools、移除 Bash 的 deny/限制、子代理 tools 字段或其他条件恢复对应 Glob/Grep 工具。 |
| doc_tool_grep_ripgrep_modes | Grep 基于 ripgrep 语法与三种输出模式 | official-public-documentation-entry | Grep 使用 ripgrep 正则语法而非 POSIX grep；非法正则返回 ripgrep 诊断；files_with_matches 仅返回路径（默认），content 返回匹配行与行号，count 返回每文件与总匹配数。 |
| doc_tool_background_command_time_limit | 无人值守会话后台命令时限与超时提升环境变量 | official-public-documentation-entry | -p、SDK、CI 或云会话等无人值守会话后台 Bash/PowerShell 有时限：后台启动默认 30 分钟且上限 2 小时，前台转入后台从转入起 30 分钟；文本提示 -p 默认 10 分钟；BASH_DEFAULT_TIMEOUT_MS 与 BASH_MAX_TIMEOUT_MS 只提高不缩短限制。 |
| doc_tool_foreground_auto_background_directory_cwd | 前台命令超时自动转后台与目录变更不继承规则 | official-public-documentation-entry | 前台命令超时未完成时转入后台（sleep 开头除外）；禁用后台任务或 bare mode 可改为直接停止；转入后台命令内的 cd、pushd、popd、chdir 不影响后续命令的会话工作目录。 |
| doc_mcp_oauth_preconfigured_client | MCP OAuth pre-configured client credentials (`clientId` / `clientSecret`) | proprietary-all-rights-reserved | 部分 MCP Server 不支持动态客户端注册，需要预先在服务端注册 OAuth 应用；Claude Code 通过 `oauth.clientId`、`callbackPort` 与 `--client-secret` 配置预注册凭证。 |
| doc_mcp_oauth_metadata_override | MCP OAuth authorization server metadata override (`authServerMetadataUrl`) | proprietary-all-rights-reserved | 当标准 OAuth 元数据端点报错或需要路由到指定授权服务器时，可在 MCP Server 的 `oauth` 配置中设置 `authServerMetadataUrl`，绕过默认发现链。 |
| doc_session_websearch_call_limit | 会话 WebSearch 调用限额与子代理共享计数 | proprietary-all-rights-reserved | 交互式终端会话限制 200 次 WebSearch 调用；主对话与子代理（含并行研究 fan-out）搜索计入同一限额，超限搜索在对话中显示为空调用。 |
| doc_tool_availability_check_runtime | 运行会话工具集查看方式：对话摘要与 /mcp 精确名称 | proprietary-all-rights-reserved | 运行中会话可直接询问已加载工具获得对话式摘要；需要精确 MCP 工具名称时运行 /mcp；服务器侧工具与本地 Claude Code 工具分开建模。 |
| team_config_file_runtime_state | Team config runtime state file（config.json 成员、session ID、tmux pane ID） | official-public-documentation | 团队配置文件保存运行态成员与会话/面板标识；官方说明该文件不应手工编辑，状态更新会覆盖改动。 |
| team_task_list_disk_directory | Team task list on-disk directory（~/.claude/tasks/{team-name}/） | official-public-documentation | 任务列表本地目录在会话结束后仍保留；与会话派生的团队配置目录分开持久化。 |
| team_task_dependency_auto_unblock | Team task dependency automatic downstream unblock | official-public-documentation | 队友完成被依赖任务后，依赖任务自动解除阻塞，无需 Lead 手工干预。 |
| settings_scope_user_machine_only | User settings machine-only scope（~/.claude/settings.json） | official-public-documentation | 用户级设置只作用于当前机器上的项目，不进入队友机器或云会话。 |
| settings_shared_project_version_control_scope | Shared project settings version-control reachability | official-public-documentation | 共享项目设置文件提交到版本控制后才到达队友克隆与云会话；未提交时仅限本机当前项目。 |
| settings_local_personal_repository_exclusion | Project local settings personal file git exclusion | official-public-documentation | 项目本地设置文件只服务本项目当前用户；首次写入时被加入全局 Git 排除，避免个人配置进入提交。 |
| team_teammate_task_and_cron_tool_retention | Agent-team teammate retained task and cron tools | official-public-documentation | 队友在团队协作中额外保留任务工具与定时工具；任务工具继承边界区分普通子代理与队友。 |
| cli_flag_append_system_prompt | --append-system-prompt | proprietary-cli-flag-documented-publicly | 在默认系统提示末尾追加自定义文本。 |
| cli_flag_append_system_prompt_file | --append-system-prompt-file | proprietary-cli-flag-documented-publicly | 从文件加载额外系统提示文本并追加到默认系统提示。 |
| cli_flag_correlation_id | --correlation-id | proprietary-cli-flag-documented-publicly | 配合 --environment 把 ID 传给 spawn-runner Hook，作为 CLAUDE_RUNNER_CORRELATION_ID。 |
| cli_flag_include_partial_messages | --include-partial-messages | proprietary-cli-flag-documented-publicly | 在输出中包含部分流式事件；需要 --print 与 --output-format stream-json。 |
| cli_flag_replay_user_messages | --replay-user-messages | proprietary-cli-flag-documented-publicly | 把 stdin 用户消息重新发到 stdout 作为确认；要求输入与输出格式均为 stream-json。 |
| cli_flag_setting_sources | --setting-sources | proprietary-cli-flag-documented-publicly | 逗号分隔的设置来源加载过滤清单，可选 user、project、local；派生子会话继承该列表。 |
| cli_flag_system_prompt | --system-prompt | proprietary-cli-flag-documented-publicly | 用自定义提示替换默认系统提示。 |
| cli_flag_system_prompt_file | --system-prompt-file | proprietary-cli-flag-documented-publicly | 从文件读取系统提示并替换默认系统提示。 |
| cli_flag_system_prompt_snapshot | --system-prompt-snapshot | proprietary-cli-flag-documented-publicly | 关闭快照复用后，按每次请求重建系统提示；适用于迭代 --append-system-prompt 等场景。 |
| cli_flag_ref | --ref | proprietary-cli-flag-documented-publicly | 配合 --environment，为新会话检出指定命名 ref。 |
| cli_flag_metadata | --metadata | proprietary-cli-flag-documented-publicly | 配合 --environment 重复标记新会话标签；标签不得放入秘密值。 |
| cli_flag_input_format | --input-format | proprietary-cli-flag-documented-publicly | 指定 print 模式输入格式，选项为 text 或 stream-json。 |
| cli_flag_dry_run | --dry-run | proprietary-cli-flag-documented-publicly | 导入其他编码代理配置前预览变更；导入命令也接受 --yes 跳过确认。 |
| cli_flag_agents | --agents | proprietary-cli-flag-documented-publicly | 通过 JSON 动态定义自定义子代理；print 模式可读取 JSON 文件并在启动时校验。 |
| cli_flag_append_subagent_prompt | --append-subagent-system-prompt | proprietary-cli-flag-documented-publicly | 向每个嵌套子代理系统提示末尾追加自定义文本；fork 子代理复用会话自身提示。 |
| cli_flag_append_subagent_prompt_file | --append-subagent-system-prompt-file | proprietary-cli-flag-documented-publicly | 从文件加载子代理系统提示追加文本；与 --append-subagent-system-prompt 互为长文本替代。 |
| cli_flag_autocompact | --autocompact | proprietary-cli-flag-documented-publicly | 不改变已保存设置，覆盖本会话自动压缩窗口；取值与 /autocompact 的值形式一致。 |
| cli_flag_exclude_dynamic_prompt_sections | --exclude-dynamic-system-prompt-sections | proprietary-cli-flag-documented-publicly | 把自动记忆位置等按用户上下文从系统提示移到首条用户消息，改善跨用户与机器的提示缓存复用。 |
| cli_flag_hook_label | --hook-label | proprietary-cli-flag-documented-publicly | 配合 --environment，为编排器的 Hook 重复添加标签；标签不得包含秘密。 |
| doc_self_hosted_runner_idle_release_policy | Runner 空闲会话释放与待机退出策略 | official-public-documentation-entry | 官方自托管参考：release-idle-session-min 在回合结束或会话等待用户后释放空闲槽位；exit-if-unused-min 让未接到任务的待机 Runner 退出；kill-session-after-min 作为卡死会话的最长墙钟上限。 |
| doc_self_hosted_mcp_first_turn_wait | 自托管会话首轮等待 MCP Server 就绪配置 | official-public-documentation-entry | 官方自托管配置文档：会话可配置在首个回合前等待 MCP 服务器完成连接；与默认不阻塞 alwaysLoad:false 服务器的云会话行为分开建模。 |
| entry_2_1_331_doctor_api_connectivity_section | doctor API connectivity section: reachability, HTTP status or error | changelog-derived | 官方 changelog 2.1.331：claude doctor 增加 API 连通性分区；报告 API 是否可达，给出 HTTP 状态、错误原因，或说明为何未测试。条目只记录诊断可见性，不记录凭证或内部网络拓扑。 |
| entry_2_1_332_startup_mcp_many_tools_memory_improvement | Startup memory improvement for MCP servers listing many tools | changelog-derived | 官方 changelog 2.1.332：启动阶段面对列出大量工具的 MCP 服务器时内存占用得到改进；与首轮等待 MCP 就绪的配置分开建模。 |
| mcp_resource_uri_mention | MCP 资源 @ 提及格式：@server:protocol://resource/path | mcp-integration-tool | 连接的 MCP Server 资源可在提示中用 @ 提及；具体资源格式为 @server:protocol://resource/path，例如 @github:issue://123；claude -p 运行时资源提及保持纯文本。 |
| mcp_resource_multiple_references | 单条提示引用多个 MCP 资源 | mcp-integration-tool | 一条提示可以同时引用多个 MCP 资源，例如比较 @postgres:schema://users 与 @docs:file://database/user-model；资源列表与读取仍由既有 MCP 资源工具处理。 |
| mcp_prompt_command_entry | MCP Prompt 暴露为 /servername:promptname 命令 | mcp-integration-tool | MCP Server 暴露的 Prompt 在命令列表中显示为 /servername:promptname (MCP)；也可输入 /mcp__servername__promptname 执行；保留服务器名 anthropic-skills 的 Prompt 不显示。 |
| doc_subagent_frontmatter_skip_rules | Subagent files skipped for invalid frontmatter | proprietary-all-rights-reserved | agents 目录文件缺 name、首行非 ---、name 非法或超长、缺 description 或 YAML 解析失败时跳过并写调试日志；插件子代理同类规则。 |
| doc_subagent_effort_missing_field_fallback | Subagent effort fallback when no effort field or parameter | proprietary-all-rights-reserved | 无 effort 字段或参数时依次取环境变量、派生子代理或当前回合级别、子代理环境变量；主会话模型再取会话级别，其他模型不沿用该级别。 |
| doc_bash_cwd_env_persistence | Bash cwd carry-over and non-persistent environment variables | proprietary-all-rights-reserved | 前台退出 0 且结束于项目或附加目录时 cwd 可延续；环境变量不跨命令保留；子代理会话不继承工作目录变更。 |
| doc_bash_foreground_timeout_env | BASH_DEFAULT_TIMEOUT_MS and BASH_MAX_TIMEOUT_MS foreground ceiling | proprietary-all-rights-reserved | 前台命令默认超时与上限由两个环境变量控制；Claude 按需传 timeout，用户不设置单命令超时；后台命令另有独立时限。 |
| doc_bash_output_valid_failure_windows | Bash output valid and failure read-back windows | proprietary-all-rights-reserved | 有效结果内联约 30,000 字符，失败结果约 10,000 字符；输出超过 5 GB 被杀；落盘文件读回窗口 64 MiB，预览前 2,000 字符。 |
| doc_agent_view_row_summary | Agent view 行摘要（Row summaries） | official-public-docs-derived | 代理视图每一行以摘要展示会话当前任务、状态和是否需要用户输入；摘要来自会话运行状态。 |
| doc_agent_view_pr_status | Agent view PR 状态列（Pull request status） | official-public-docs-derived | 代理视图可展示关联 GitHub PR 状态，便于在多任务面板中区分等待评审、合并或失败的会话。 |
| doc_agent_view_peek_reply | Agent view 查看与回复（Peek and reply） | official-public-docs-derived | 代理视图支持查看会话局部内容并向后台会话发送回复；不要求先附着进入完整会话。 |
| doc_agent_view_filter_sessions | Agent view 会话筛选（Filter sessions） | official-public-docs-derived | 代理视图按任务、状态或其他会话属性过滤面板行；筛选只改变展示集合，不改变后台会话。 |
| doc_agent_view_shell_dispatch | 从 Shell 派发代理会话（Dispatch from shell） | official-public-docs-derived | 官方支持从 shell 命令派发新的后台代理会话；派发后的会话进入代理视图或后台会话列表管理。 |
| doc_workflow_input_parameters | 工作流输入参数（Pass input to a saved workflow） | official-public-docs-derived | 保存后的工作流可接收输入参数，把任务对象、范围或文件集合传递给扇出的子代理。 |
| doc_workflow_fanout_cache | 工作流扇出提示缓存（Prompt caching in a fan-out） | official-public-docs-derived | 动态工作流向多个子代理扇出时，公共前缀尽量复用提示缓存；模型切换、上下文压缩等事件可使缓存失效。 |
| doc_chrome_prerequisites | Chrome 集成前置条件（Prerequisites） | official-public-docs-derived | Claude in Chrome 启动浏览器集成前需满足官方列出的账号、组织或扩展安装前提；不满足时浏览器工具不可用。 |
| doc_computer_use_downscaled_screenshots | 截图自动降分辨率（Screenshots are downscaled automatically） | official-public-docs-derived | computer-use 采集的屏幕截图会自动降分辨率；降尺度降低视觉上下文体积，但不等同于关闭屏幕可见性权限。 |
| doc_prompt_cache_layer_ordering | 提示缓存层顺序（How the cache is organized） | official-public-docs-derived | 请求按少变内容优先排序：系统提示、核心指令、工具定义等前缀先于会话变化内容，以提升前缀匹配命中率。 |
| doc_cache_invalidate_model_switch | 模型切换使缓存失效（Switching models） | official-public-docs-derived | 切换模型会使提示缓存重算；即使对话内容相同，不同模型各自维护缓存条目。 |
| doc_cache_invalidate_effort | 推理强度切换使缓存失效（Changing effort level） | official-public-docs-derived | 多数模型的不同 effort 级别拥有各自缓存；会话中途改变强度会导致整轮请求重新计算。 |
| doc_cache_invalidate_mcp | MCP 服务器连接/移除使缓存失效 | official-public-docs-derived | 连接或移除 MCP 服务器会改变工具定义集合，从而使相关提示缓存失效。 |
| doc_cache_invalidate_plugin | 插件启用/停用使缓存失效 | official-public-docs-derived | 在会话中启用或停用插件会改变可用组件与工具集合，触发提示缓存失效。 |
| doc_cache_invalidate_compaction | 上下文压缩使缓存失效（Compacting the conversation） | official-public-docs-derived | 对话压缩会重排或替换上下文内容，原有提示前缀缓存不再直接命中。 |
| doc_cache_preserve_repo_edits | 仓库文件编辑保持缓存（Editing files in your repository） | official-public-docs-derived | 编辑仓库文件通常属于稳定上下文变化，官方列为保持提示缓存的动作；缓存保持不代表文件变更被忽略。 |
| doc_cache_ttl_request_lifetime | 缓存 TTL 与请求生命周期（Which TTL each request gets） | official-public-docs-derived | 每条请求按模型与平台规则获得缓存 TTL；TTL 到期后缓存条目需重新写入，查询命中状态不持久保存为事实。 |
| fix_mid_session_repository_skills_plugins_loading | 会话中途加入仓库后加载 Skills、插件与迟到的 CLAUDE.md | changelog-derived | 云会话与 SDK 会话中会话中途加入的仓库原先可能不加载技能、插件，或在切换目录后才迟到读取 CLAUDE.md；修复后仓库技能、插件与记忆文件随仓库加载流程正确衔接。 |
| improve_remote_session_large_files_stream_disk | 远程会话大文件从磁盘流式发送，超限文件按服务端上限拒绝 | changelog-derived | 云会话与 Remote Control 发送的大文件原先整文件读入内存；改进后从磁盘流式读取，超过大小上限的文件被拒绝并标明服务端限制。 |
| improve_large_mcp_tool_results_memory_session_files | 大型 MCP 工具结果降低内存与会话文件体积，超限结果不额外计 token 上传 | changelog-derived | 针对远超结果上限的 MCP 工具结果，改进后占用更少内存、生成更小会话文件，且不再为结果 token 计数额外上传。 |
| improve_slash_command_prefix_word_match_suggestions | 技能或插件命令很多时，斜杠命令按词前缀匹配提升建议响应 | changelog-derived | 安装大量技能或插件命令时，斜杠命令建议输入响应原先变慢；改进后命令描述按词前缀匹配，保持输入时建议响应。 |
| improve_settings_schema_parts_only_for_configured_files | 设置 Schema 只按实际使用的设置文件按需构建部分结构，降低启动时间与内存 | changelog-derived | 设置 Schema 原先可能整体校验与构建；改进后只构建实际设置文件使用到的部分，改善启动时间和内存占用。 |
| fix_settings_local_hold_back_git_trace2_output | Git trace2 输出配置下 settings.local.json allow 规则不再被留在仓库外 | changelog-derived | 当 Git trace2 输出被配置时，项目本地设置文件中的 allow 规则原先可能被挡在 Git 仓库之外；修复后规则按本地设置作用域正确保留。 |
| improve_mcp_serve_progress_update_every_30_seconds | claude mcp serve 运行中的工具调用每 30 秒发送进度更新，避免空闲超时中止长命令 | changelog-derived | claude mcp serve 下正在运行的工具调用改进后每 30 秒发送一次进度更新；客户端可见命令仍在运行，空闲超时不会中止长时间无输出的命令。 |
| doc_context_subagent_final_summary_context_saving | 子代理仅回传最终摘要与少量元数据，主体读取留在子代理上下文 | official-doc-derived | 子代理可读取所需全部文件；其读取内容不进入主代理上下文，只有最终文本响应连同少量 token 数与时长元数据回传，以此体现上下文节省。 |
| doc_team_task_claim_file_lock | 团队任务领取的文件锁与竞态防护 | configuration-documentation | 共享任务清单中，无 Task 工具的代理通过消息协调领取；队友自行领取下一个未分配且未阻塞任务，领取由文件锁保护，避免多名队友同时领取同一任务产生竞态。 |
| entry_2_1_332_headless_claude_p_memory_use | claude -p / headless 运行内存占用改进 | official-public-documentation-entry | 官方 changelog 2.1.332：非交互 claude -p 运行的内存使用得到改进；条目只记录公开运行路径的内存口径，不推断内部缓存或进程实现。 |
| entry_2_1_332_mcp_tool_description_whole_in_tool_search | 工具搜索中完整展示可容纳的长 MCP 工具描述 | official-public-documentation-entry | 官方 changelog 2.1.332：Code Mode 工具搜索在描述可完整容纳时展示长 MCP 工具描述；截断描述曾可能导致错误调用。边界：只记录展示规则，不改变 MCP 工具定义或权限。 |
| doc_hook_session_start_reload_skills | SessionStart Hook 返回 reloadSkills 后重扫技能目录 | official-doc-derived | SessionStart 钩子可返回 reloadSkills，使同一会话内安装到 ~/.claude/skills/ 或 .claude/skills/ 的技能在首轮提示前被重新扫描；普通技能发现先于 SessionStart 钩子完成，缺少该返回会导致钩子写入的技能暂不可见。 |
| doc_hook_session_start_persist_env_file | SessionStart Hook 通过 CLAUDE_ENV_FILE 持久化会话环境变量 | official-doc-derived | SessionStart 钩子可访问 CLAUDE_ENV_FILE 文件路径，把后续会话 shell 命令所需环境变量写入 export 语句；应使用追加方式保留其他钩子设置的变量。该条目只记录公开环境文件边界，不推断内部进程实现。 |
| doc_team_task_size_unit_deliverable | 团队任务粒度：自包含交付单元、每名队友约五到六个任务 | official-doc-derived | 团队任务过大导致队友长时间无检查点、浪费成本；过小则协调开销超过收益。合适任务是产生函数、测试文件或评审等清晰交付物的自包含单元；Lead 拆出足够任务时，每名队友保留五到六个任务，便于卡住后重新分派。 |
| chan_notification_payload | 频道通知载荷：content 事件体与 meta 路由属性 | configuration-documentation | notifications/claude/channel 的 content 成为 <channel> 标签正文；meta 记录字符串键值并映射为标签属性，用于聊天 ID、发送者或告警级别等路由上下文。 |
| chan_permission_relay_request_fields | 频道权限转发请求字段：request_id、tool_name、description、input_preview | configuration-documentation | notifications/claude/channel/permission_request 携带请求 ID、工具名、人类可读说明和参数预览；远端答复必须回传匹配的 request_id，Claude Code 只接受对应开放请求的裁决。 |
| chan_permission_relay_capability_flag | claude/channel/permission 权限转发能力声明 | configuration-documentation | MCP Server 在 capabilities.experimental 下声明 claude/channel/permission 后，可接收工具审批提示的远程转发；省略或 false 表示不参与转发。该能力只应在发送者已认证的频道上声明。 |
| fix_policy_helper_timer_values_clamped | 策略助手超时与刷新间隔定时器上限钳制 | official-public-docs-derived | policyHelper 的 timeoutMs 与 refreshIntervalMs 超过定时器最大值时被钳制到合法范围，避免定时器失败或每毫秒重复运行。 |
| fix_keybinding_chord_unbind_timeout_notice | 键位和弦解绑等待与超时提示 | official-public-docs-derived | 解绑 keybindings.json 中的两键和弦时，第二键延迟超过一秒仍会等待三秒并在超时给出提示，避免两个键事件被静默取消。 |
| feat_vscode_workflows_agent_map_command | /workflows 打开运行中工作流代理地图 | official-public-docs-derived | VS Code 命令 /workflows 打开代理地图，展示正在运行的工作流；它是界面导航入口，不新增工作流执行协议。 |
| feat_vscode_escape_stops_claude_setting | claudeCode.escapeStopsClaude Escape 停止开关 | official-public-docs-derived | claudeCode.escapeStopsClaude 关闭后，Escape 不再停止 Claude；该设置只控制编辑器快捷键行为，不改变权限规则或工具审批。 |
| feat_vscode_pin_prompt_setting | claudeCode.pinPrompt 消息输入框固定开关 | official-public-docs-derived | claudeCode.pinPrompt 控制消息输入框是否随内容滚走而保持固定；该开关只影响界面滚动布局，不改变会话持久化或上下文容量。 |
| feat_vscode_context_usage_threshold_setting | claudeCode.contextUsageThreshold 上下文指标阈值 | official-public-docs-derived | claudeCode.contextUsageThreshold 控制上下文用量指示何时显示；阈值属于界面提示配置，不执行压缩、模型切换或权限决策。 |
| doc_subagent_code_reviewer_example | 示例子代理：code-reviewer 代码评审代理 | official-public-docs-derived | 官方 sub-agents 文档示例定义的 code-reviewer：聚焦代码质量、安全与最佳实践，通常限定 Read、Grep、Glob、Bash 等评审所需工具。 |
| doc_subagent_debugger_example | 示例子代理：debugger 调试排错代理 | official-public-docs-derived | 官方示例中的 debugger：分析错误、测试失败与异常行为，定位根因；与 code-reviewer 不同，排错代理可包含 Edit 以便修改代码。 |
| doc_subagent_data_scientist_example | 示例子代理：data scientist 数据分析代理 | official-public-docs-derived | 官方示例中的领域专用 data scientist 子代理，面向 SQL 与 BigQuery 等数据分析工作；工具边界按文档示例限定。 |
| doc_subagent_db_query_validator_example | 示例子代理：database query validator 只读 SQL 校验代理 | official-public-docs-derived | 官方示例允许 Bash 访问、但校验命令只放行只读 SQL 查询的数据库查询校验子代理；写操作与非查询命令不纳入该代理边界。 |
| doc_workflow_audit_many_files | 动态工作流：逐文件审计同类问题并交叉验证 | official-public-docs-derived | 官方 workflows 示例：每个文件派发一个代理，收集发现并在上报前对抗性核验；用于审查路由处理器缺鉴权等同类问题。 |
| doc_workflow_fix_until_check_passes | 动态工作流：循环修复直到检查通过或无进展 | official-public-docs-derived | 官方 workflows 示例：运行检查器、修复失败项并重复，直到类型检查等检查通过，或连续两轮没有进展。 |
| doc_workflow_parallel_file_migration | 动态工作流：隔离副本并行迁移多文件 | official-public-docs-derived | 官方 workflows 示例：发现待迁移文件，在隔离副本中逐个转换以避免编辑冲突，并验证每个结果；如 JS 组件迁移到 TypeScript。 |
| doc_workflow_review_changed_files_one_summary | 动态工作流：逐文件评审并汇总去重排名 | official-public-docs-derived | 官方 workflows 示例：每个文件一名评审代理，再把全部发现交给一名代理排序、去重并写成统一总结。 |
| doc_workflow_research_topic_parallel_sources | 动态工作流：跨公开来源并行调研同一主题 | official-public-docs-derived | 官方 workflows 示例：并行读取公开文档与最近 changelog，再比较不同来源对同一议题（如限流策略）的处理方式。 |
| doc_workflow_find_issues_until_list_stops | 动态工作流：轮次搜索直到问题清单不再增长 | official-public-docs-derived | 官方 workflows 示例：分多轮继续搜索，当新一轮没有出现新问题时停止；避免在清单仍增长时过早结束。 |
| doc_workflow_size_guideline | 工作流代理规模指引（size guideline） | official-public-docs-derived | size guideline 告诉 Claude 在编写动态工作流时目标使用多少代理；自定义规模会替代默认 25 代理阈值。 |
| doc_workflow_disable_scope | 动态工作流关闭范围：个人 / 托管组织设置 | official-public-docs-derived | 工作流可在 /config 个人关闭；组织级关闭通过托管设置 disableWorkflows: true 或管理后台开关；CLI、Desktop、IDE、claude -p 与 Agent SDK 均属可用表面。 |
| doc_ultrareview_diff_size_limit | UltraReview diff size limit and empty-diff fallback | proprietary-all-rights-reserved | 审查前检查 diff；默认 500 个变更文件与 8000 行上限；空 diff 拒绝并命名比较基准；超限拒绝时给出规模与热点文件。 |
| doc_advisor_model_pairing | Advisor common main/advisor model pairings | proprietary-all-rights-reserved | Sonnet+Opus、Sonnet+Fable、Haiku+Opus、Opus+Opus 等组合在成本、规划能力与独立复核强度间取舍。 |
| doc_advisor_toggle_prompt_cache | Advisor toggle preserves main-model prompt cache prefix | proprietary-all-rights-reserved | 会话中开启或关闭 advisor 不使主模型 prompt cache 失效；缓存前缀保留，advisor 指引进入后续 transcript。 |
| doc_mod_event_matcher_filter | Mod event matcher filter narrows on() hook event handling | mixed-source-verify-license | Hook 通过 on 的第二个参数 matcher 只处理匹配事件；字段可为单值、允许值数组或正则；所有字段匹配后才运行。 |
| doc_mod_tool_check_readonly_flag | Mod tool.check e.isReadOnly read-only tool-call report | mixed-source-verify-license | e.isReadOnly 为工具报告的只读标志；Read/Grep/Glob/WebSearch 报告只读，Bash 与 MCP 工具按命令检查或 readOnlyHint 标注。 |
| doc_mod_middleware_chain_order | Mod hook middleware chain execution order and outer mod | mixed-source-verify-license | 同一事件的 Hook 组成中间件链；每个 mod 的 next 调用下一个 mod，最后到达 Claude Code 自身行为；首个 mod 在最外层，先看到事件并决定其他 mod 是否运行。 |
| doc_mod_background_timer_jobs | Mod background timer jobs via $.clock.every and $.clock.after | mixed-source-verify-license | 跨事件存活的工作使用 session.start 启动定时器；$.clock.every 与 $.clock.after 替代 setInterval/setTimeout，延迟单位毫秒，返回可 cancel 的定时器。 |
| doc_mod_background_prompt_submit | Mod background job $.prompt.submit starts a new idle session turn | mixed-source-verify-license | 后台任务发现需要 Claude 关注的事项时，可用 $.prompt.submit 提交文本；会话空闲后开启新回合；默认发送者句子标明 mod。 |
| doc_mod_dialog_hold_toasts | Mod dialog holdToasts delays notifications while decision pane shows | mixed-source-verify-license | $.ui.open 对对话框传 holdToasts:true 时，toast 在用户决策期间不显示；终端中保持条件为该 pane 正在显示，等待结束后再展示。 |
| doc_mod_theme_backdrop_render | Mod theme backdrop and Backdrop render site | mixed-source-verify-license | $.theme.set 设置 backdrop 后需在 Backdrop render site 绘制背景；$.theme.clear 移除任一 mod 的背景；终端不绘制背景。 |
| doc_mod_theme_sound_lifecycle | Mod theme sound layers and session cue lifecycle | mixed-source-verify-license | sound 由桌面端合成；ambience 在窗口聚焦时播放，10 分钟无输入暂停并在下次输入恢复；cues 对应发送消息、工具调用、压缩与回合完成等时刻。 |
| doc_mod_pane_keyboard_focus_hotkey | Mod pane keyboard focus, autoFocus and control hotkey rules | mixed-source-verify-license | Pane 可经 focus:true、Ctrl+X 然后 Tab 或点击获得焦点；hotkey 为一位数字或小写字母；控件焦点与热键规则按官方界面接口处理。 |
| doc_powershell_shell_selection_scope | settings `defaultShell`、Hook `shell` 与 Skill frontmatter `shell` 选择 PowerShell 的作用域边界 | official-public-doc | 官方 tools-reference：defaultShell 路由交互命令；Hook shell 直接派生 PowerShell；Skill frontmatter shell 需启用 PowerShell 工具。 |
| doc_subagent_resume_slot_limit_boundary | 已结束子代理恢复时占用新槽位且不先检查并发上限，可能使运行数量越过限制 | official-public-doc | 官方 subagents：/subtask 会话内派生运行期间占槽且不受上限阻塞；恢复已完成子代理取新槽位并跳过上限检查。 |
| doc_team_todo_tools_environment_inheritance | 队友任务跟踪工具默认跟随模型；shell 导出的 todo 开关不会自动传入队友，需通过会话 settings env 显式配置 | official-public-doc | 官方 tools-reference：未列 --tools/deny 且未设置 CLAUDE_CODE_ENABLE_TODO_TOOLS 时队友保留模型自带任务工具；导出变量不会自动传给队友。 |
| doc_setup_system_requirements | Claude Code 操作系统、内存/处理器、网络与 Shell 系统要求 | official-doc-derived | 公开安装要求覆盖 macOS 13.0+、Windows 10 1809+/Windows Server 2019+、Ubuntu 20.04+、Debian 10+、Alpine 3.19+；硬件为 4 GB+ RAM、x64 或 ARM64；需要网络连接，Shell 支持 Bash、Zsh、PowerShell 或 CMD。 |
| doc_setup_uninstall_and_config_removal_paths | 原生安装、包管理器与 npm 卸载及配置文件移除路径 | official-doc-derived | 卸载覆盖原生安装、Homebrew、WinGet、apt/dnf/apk 与 npm 路径；文档另列移除配置文件步骤。条目只记录公开安装卸载渠道，不记录内部文件权限实现。 |
| doc_troubleshooting_disk_full_error_class | 磁盘满、配额耗尽、inode 不足与命令未启动错误类别 | official-doc-derived | 排障参考列出 Disk full、Disk quota used up、Nearly out of inodes、命令未启动、磁盘配额已满、ENOSPC 或命令输出丢失等命令执行失败情形；这些是环境资源错误提示，不等同于本体关系错误。 |
| entry_2_1_327_status_broken_configuration_files | /status：损坏代理、技能、命令、输出样式文件与按键/沙箱/规则/钩子匹配清单 | official-document-derived-entry | /status 列出损坏的 agent、skill、command、output style 文件，按键绑定错误、不可用沙箱、被忽略的权限设置，以及永不匹配的 Hook matcher；用于诊断配置加载问题。 |
| entry_2_1_326_managed_mcp_mid_session_addition_stop_message | 会话中途新增 managed-mcp.json：MCP 服务器停止加载并说明原因 | official-document-derived-entry | 管理员在会话运行期间添加 managed-mcp.json 时，MCP 服务器会停止加载并给出原因；完整生效需重启打开中的会话。 |
| doc_setting_prompt_cache_ttl | promptCacheTtl：主对话提示缓存保留时长设置 | official-public-docs-derived | promptCacheTtl 允许 API-key 与云提供商用户把主对话提示缓存保持在 1 小时；默认短 TTL 场景下主对话与子代理分别按配置口径统计缓存保留边界。 |
| doc_setting_subagent_prompt_cache_ttl | subagentPromptCacheTtl：子代理提示缓存保留时长设置 | official-public-docs-derived | 子代理提示缓存默认按较短时长保留；subagentPromptCacheTtl 可设为 1h 延长保留，1 小时缓存写入在 API 侧按更高费率计费，本体只记录设置边界不固化账单金额。 |
| entry_2_1_332_macos_computer_use_safety_rules_update | macOS computer-use updated safety rules | official-document-derived-entry | Computer use on macOS follows newer safety rules, so some actions are refused and typing may be slower; safety-rule gating affects action approval, not a claim of full automation. |
| entry_2_1_332_model_switch_preserves_saved_effort | Model switch preserves previous model saved effort when new model has none | official-document-derived-entry | Model switches from the mobile app or claude.ai keep the effort level saved for the previous model when none is saved for the new one; effort preference carry-over boundary between per-model saved settings. |
| entry_2_1_332_aws_credential_export_ten_minute_timeout | awsCredentialExport times out after 10 minutes instead of waiting forever | official-document-derived-entry | awsCredentialExport now times out after 10 minutes rather than waiting indefinitely; external credential export operation deadline boundary, not credential content or scope. |
| entry_2_1_332_proxy_compressed_response_plain_error | Proxy/gateway compressed-response failure ends turn in plain error instead of ZlibError text | official-document-derived-entry | When a proxy or gateway cuts or damages a compressed response, the turn now ends in plain words instead of raw “ZlibError fetching” text; transport error presentation boundary, not a protocol fix. |
| entry_2_1_332_usage_command_peak_memory_many_sessions | /usage peak memory and speed improved with many recent sessions | official-document-derived-entry | /usage peak memory use and speed improve on machines with many recent sessions; performance optimization over session-history reading, not usage-accounting rule change. |
| entry_2_1_332_proxy_413_long_conversation_recovery | Proxy/gateway request-size-limit long conversation recovery after 413 | official-document-derived-entry | Improved recovery for long conversations behind a proxy or gateway with a request size limit where every message and /compact failed with 413; session-size recovery boundary for gateway payload limits. |
| entry_2_1_332_windows_glob_parallel_folder_walk | Glob walks folders in parallel on Windows machines with 6+ CPUs and lists partial results on time limit | official-document-derived-entry | Glob speed improves in large local Windows folders with 6 or more CPUs: folders are walked in parallel, and a stopped search lists what it found; file-search performance boundary, not new search semantics. |
| doc_fork_vs_subagent_cache_and_isolation | Fork 与普通子代理差异：完整历史、同源提示工具模型、共享提示缓存与独立工具调用 | official-public-documentation-entry | 官方对比表记录 fork 与非 fork 子代理在上下文、系统提示/工具、模型和提示缓存上的差异；fork 首请求复用父会话提示缓存，因此在需要同一上下文的任务上比全新子代理成本更低。Agent 工具可传 isolation:"worktree" 使 fork 文件编辑进入独立 git worktree；fork 不能继续派生更多 fork。边界：缓存成本与 worktree 隔离是公开行为描述，不代表缓存内部实现开放。 |
| entry_2_1_332_bg_subagent_lsp_plugin_active | Background subagent may use the LSP tool when an LSP plugin is active | official-document-derived-entry | Official changelog: background subagents previously could not use the LSP tool while an LSP plugin was active; the fixed behavior preserves the background-agent/tool boundary and separates this availability issue from plugin LSP server installation. |
| entry_2_1_332_tasks_system_tasks_folded_row | /tasks folds Claude Code self-run background work under one System tasks row | official-document-derived-entry | Official changelog: /tasks groups work Claude Code runs for itself under a single “System tasks” row; Enter opens those tasks. This records a panel grouping/surface behavior, not a new agent runtime. |
| entry_2_1_332_artifact_classifier_deferred_until_first_use | Classifier rules and the Artifact tool load lazily on first use rather than at startup | official-document-derived-entry | Official changelog startup improvement: classifier rules and the Artifact tool are loaded on first use rather than eagerly at startup. This records deferred loading behavior; it is not evidence that Artifact publishing or classifier checks are skipped. |
| doc_sdk_tool_search_deferral_optimization_limit | Tool search on-demand deferral, discovery optimization and deployment limits | official-document-derived-entry | Official tool-search reference: tool search scales to many tools by discovering and loading definitions on demand, reducing context consumption and preserving selection accuracy for large tool catalogs. This records deferral behavior, optimization rationale, and deployment/model limits rather than an implementation of the search API. |
| doc_sdk_otel_trace_link_enduser_and_export_control | Agent SDK OpenTelemetry trace linking, end-user attribution and sensitive-data export control | official-document-derived-entry | Official observability reference: Agent SDK telemetry reaches an OTLP backend through CLI spans, metrics, and log events. This entry records trace-to-application linking, end-user attribution, tagging, and export-sensitive-data controls, complementing existing OpenTelemetry CLI events rather than duplicating event fields. |
| doc_mcp_add_server_from_remote_url | MCP server added from a remote URL endpoint | official-public-documentation-entry | A remote https endpoint is registered with --transport http; a wss endpoint uses the WebSocket option. The URL is the server's remote launch target; credentials headers are passed separately. |
| doc_mcp_add_server_from_local_launch_command | MCP server added from an npx, uvx, or binary launch command | official-public-documentation-entry | A launch command starts a local stdio process; the whole command follows -- so flags such as -y reach the server command instead of being parsed as CLI options. |
| doc_mcp_add_server_from_mcpservers_json | MCP server imported from an mcpServers JSON block | official-public-documentation-entry | claude mcp add-json receives the object inside another client's mcpServers block. A url entry without type must be repaired to http, sse, or ws; server keys may use only letters, numbers, hyphens, and underscores. |
| doc_mcp_config_hidden_whitespace_warning | MCP configuration warning: hidden leading or trailing whitespace | official-public-documentation-entry | Claude Code warns when command, url, args, env, or header values carry hidden leading or trailing whitespace. It names affected fields without echoing values and does not trim the configuration. |
| doc_mcp_config_scope_name_conflict_warning | MCP configuration warning: same server name in more than one scope | official-public-documentation-entry | When one server name has different endpoints across scopes, Claude Code warns about the conflict. OAuth sign-in is stored per endpoint, so a definition loaded in another project still requires separate sign-in. |
| doc_mcp_reserved_builtin_server_name_warning | MCP reserved built-in server names and rename warning | official-public-documentation-entry | Built-in server names such as workspace, claude-in-chrome, computer-use, Claude Preview, and Claude Browser are reserved. A configured reserved name is skipped at load with a rename warning; add rejects the reserved name. |
| doc_mcp_missing_env_var_warning | MCP configuration warning: missing referenced environment variable | official-public-documentation-entry | A ${VAR} reference without a set variable and no :-default produces a warning naming the variable; the server still loads with the unexpanded text. Some remote url and header credential variables read as empty instead. |
| doc_mcp_task_call_requirements | Requirements for a plain tool call to become an MCP task | official-public-documentation-entry | A call becomes an MCP task only when the server supports tasks, connects on protocol revision 2026-07-28 over an allowed transport, the session type has tasks enabled, feature-flag and session-format conditions hold, and the call originates from an allowed main conversation or non-fork subagent context. |
| doc_sdk_tool_search_five_result_default | Tool search returns up to five most relevant tools per search by default | official-doc-derived | Official tool-search reference: when discovery runs, the catalog search returns up to the five most relevant tools by default; those definitions remain available for subsequent turns until the messages that discovered them are compacted. |
| doc_team_teammate_model_selection | Agent Teams 队友模型选择（per-teammate model selection） | official-public-document-entry | 官方 Agent Teams 文档支持为不同队友选择不同模型；该能力记录模型分配粒度，不记录内部模型路由、未发布模型代号或性能排名。 |
| doc_team_task_assignment_claim_workflow | Agent Teams 任务分派与自认领工作流（assignment and claim） | official-public-document-entry | 官方任务清单同时支持 lead 直接指派队友，以及队友认领 pending 任务；条目记录分派/认领模式与依赖阻塞关系，文件锁已由既有团队任务认领边界建模。 |
| doc_setting_named_agent_main_thread | `agent` setting: run the main thread as a named subagent | official-public-docs-derived | Official settings reference: the agent key names a built-in or custom agent whose system prompt, tool restrictions, and model apply to the main session; `--agent` overrides this key for one session and also sets the default agent for `claude agents` dispatch. |
| doc_setting_teammate_mode_values | `teammateMode`: in-process, auto, tmux and iTerm2 teammate display values | official-public-docs-derived | Official settings reference: teammateMode chooses whether teammates appear in the main terminal pane or split panes. Values are `in-process`, `auto`, `tmux`, and `iterm2`; `--teammate-mode` overrides the setting for one session. |
| doc_setting_worktree_base_ref | `worktree.baseRef`: fresh remote default branch or local HEAD branch source | official-public-docs-derived | Official worktree settings: `fresh` branches from the remote default branch for a clean tree; `head` branches from the current local HEAD and carries unpushed commits and feature-branch state. Inside a linked worktree, `head` resolves to that worktree's HEAD rather than the main checkout's HEAD. |
| doc_otel_signal_exporters | OpenTelemetry metrics, log events and traces: independent exporter switches and signals | official-public-docs-derived | Official Agent SDK observability docs: the CLI exports three independent OTel signals. Metrics cover token/cost/session/LOC/tool-decision counters; log events record prompts, API requests/errors, and tool results; traces record interaction, model request, tool and hook spans. Each signal has its own exporter switch; traces also require CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1. |
| doc_otel_flush_short_lived | OTel short-lived call flush: batched export intervals, bounded exit flush and killed-process loss | official-public-docs-derived | Official Agent SDK observability docs: the CLI batches telemetry and exports on an interval; clean exit attempts a bounded flush, so slow collectors can still drop spans, and a process killed before shutdown loses buffered data. Metrics default to a 60-second export interval; traces and logs default to 5 seconds; OTEL_METRIC/LOGS/TRACES_EXPORT_INTERVAL can shorten them. |
| doc_otel_exporter_diagnostics_stderr | OTel exporter diagnostics: silent default drop, CLAUDE_CODE_OTEL_DIAG_STDERR and SDK stderr callback | official-public-docs-derived | Official Agent SDK observability docs: unreachable or rejecting exporters fail silently by default and the agent continues while telemetry is dropped. CLAUDE_CODE_OTEL_DIAG_STDERR=1 surfaces exporter diagnostics; read them through the Python stderr callback or TypeScript stderr option. Requires Claude Code v2.1.179 or later. |
| doc_headless_bare_mode | --bare non-interactive mode: skip hooks, skills, commands, subagents, plugins, MCP, memory and CLAUDE.md discovery | official-public-docs-derived | Official headless docs: --bare reduces startup by skipping auto-discovery of hooks, skills, custom commands, subagents, installed plugins, MCP servers, auto memory and CLAUDE.md. It still reads settings files and permission rules; hooks and project MCP servers do not run. In bare mode the CLI never reads OAuth credentials or the system keychain; provider credentials for non-Anthropic providers still apply. It also limits system reminders and background tasks. |
| doc_env_settings_file_application | Settings-file env block: shell versus settings precedence, in-place running-session application and startup-only exceptions | official-public-docs-derived | Official env-vars docs: shell variables last for the terminal session while a settings-file env block applies each claude launch. In most sessions the settings env value replaces the inherited shell value; between settings files, env follows settings precedence, and managed settings override user/project/local values. A running session reapplies changed settings env values, but features that read variables once at startup keep startup values until relaunch; removing a file entry does not unset a variable in the running session. |
| entry_2_1_332_vertex_region_env_sonnet | VERTEX_REGION_CLAUDE_5_5_SONNET region selection for Vertex Sonnet and background requests | official-document-derived-entry | Changelog 2.1.332: sonnet and background requests on Google Cloud Agent Platform read VERTEX_REGION_CLAUDE_5_5_SONNET; with only the 4_5 variable set they fall back to CLOUD_ML_REGION or us-east5. This records routing behavior, not credentials. |
| doc_output_style_role_tone_format | Output style: session-wide role, tone and response format | official-document-derived-entry | Overview documentation: an output style sets Claude's role, tone and response format for every response in a session; one active style can be switched at a time. It concerns response presentation rather than project facts stored in CLAUDE.md. |
| doc_extension_source_precedence_and_hook_merge | Extension name precedence by source scope; hooks merge across registered sources | official-document-derived-entry | Overview documentation: skills/subagents and MCP servers override by name across managed, user, project, plugin and local/project scope; hooks instead merge so all registered matching-source hooks fire for their events. Records source layering, not a permission grant. |
| doc_feature_context_cost_tradeoff | Extension context-window cost versus retained signal tradeoff | official-document-derived-entry | Overview documentation: every added extension consumes context; too much context adds noise, can prevent correct skill triggers and weaken retained conventions. Records the documented cost/benefit tradeoff, not a tuning threshold. |
| doc_dynamic_workflow_script_background_subagents | Dynamic workflow: script-written background run of many subagents returning one result | official-document-derived-entry | Overview documentation: a dynamic workflow is a script Claude writes that runs many subagents in the background and returns one result; it suits work that outgrows a handful of subagents or findings needing cross-checking. |
| doc_goal_evaluator_verdicts | /goal evaluator verdicts: not yet met, met, impossible | official-documentation-visible-source | 独立评估模型每轮返回三种判定：未满足则继续工作，满足则清除目标并记录完成，不可满足则清除目标并记录失败原因；评估器不调用工具，只能依据会话已呈现内容判断。 |
| doc_goal_condition_writing_boundary | Goal condition: measurable end state, stated check, constraints and 4,000-character limit | official-documentation-visible-source | 有效目标条件应包含可度量终态、明确校验方式和必要约束；条件最长 4,000 字符，可加入轮次或时间上限；评估条件必须能由 Claude 输出或 transcript 结果证明。 |
| doc_goal_retry_pause_error_boundary | Goal retry versus pause: transient retry, rate-limit or usage-limit pause | official-documentation-visible-source | 其他失败默认保留目标；可自愈的服务器过载或断连自动重试，三次后暂停；限流、用量上限或结束回合的 Hook 类失败进入暂停，等待条件恢复后继续；CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0 关闭检查与自动重试。 |
| doc_output_style_four_builtin_styles_keep_base_instructions | Built-in output styles: four styles besides Default keep base instructions and add their own changes | official-document-derived-entry | Official output-style documentation: Claude Code starts in the Default style; the four other built-in styles retain those base instructions and add their own role, tone, or response-format changes. This distinguishes presentation output styles from project facts stored in CLAUDE.md and from hooks that enforce recurring actions. |
| doc_code_mode_experimental_javascript_tool_calls_one_step | Code Mode experimental JavaScript runs several tool calls in one step inside the session | official-document-derived-entry | Official Code Mode documentation: Code Mode is an experimental feature in which Claude writes JavaScript that makes several tool calls in one step; Claude Code runs that code in the session. It differs from direct Bash, Read, or Edit calls that wait for each result before the next decision. Experimental status means the feature may change or be removed in a release. |
| doc_team_teammate_definition_skills_not_inherited | 队友定义 skills 字段不应用于队友；技能从项目与用户设置加载 | official-document-derived-entry | Agent Teams 文档：子代理定义中的 `skills` 不会应用到队友；队友从项目和用户设置加载技能。该边界区分角色定义字段与运行时技能加载来源。 |
| doc_team_config_members_name_agent_id_lead_type | 团队 config members 记录成员名称、agent ID；Lead 类型固定 team-lead | official-document-derived-entry | 团队配置 `members` 数组保存每名成员名称与 agent ID；Lead 条目 agent type 为 `team-lead`，队友条目使用派生时命名的类型；配置文件为运行态，不应手工编辑。 |
| doc_cloud_thread_repo_permission_hooks_env_absent | 项目云线程不应用仓库 settings.json 的权限规则、Hook 与 env | official-document-derived-entry | 云会话项目线程中，仓库 `.claude/settings.json` 的权限规则、hooks 与 env 不生效；云端配置应通过环境变量或对应云端设置边界处理。CLAUDE.md、skills、MCP、插件与凭证的携带范围由既有云会话设置条目记录。 |
| glossary_agentic_harness | Agentic harness: tools, context management and execution environment around the model | official-doc-derived | Official glossary: the harness supplies file access, shell execution, permission gating, memory loading and the loop that chains actions. Claude Code is the harness; Claude is the model inside it. This records the public boundary between model and harness, not internal source structure. |
| glossary_agentic_loop | Agentic loop: gather context, act, verify, repeat until done | official-doc-derived | Official glossary: every task follows the context-gather, action, verify cycle; each tool result informs the next step. Hooks, skills and MCP plug into specific loop phases. The loop is observable public workflow, not a disclosed scheduler or algorithm. |
| glossary_system_prompt | System prompt: pre-request instructions for tools, safety and response format | official-doc-derived | Official glossary: system prompt precedes every request and explains tool use, safe behavior and response formatting. CLAUDE.md and output-style instructions are delivered as conversation system reminders rather than included in the system prompt. |
| glossary_system_reminder | System reminder: harness-injected conversation context beyond the system prompt | official-doc-derived | Official glossary: the harness inserts reminders during a session, including CLAUDE.md files, output-style instructions, Hook additionalContext, available skills, on-disk change notes and attribution lines. Users do not send reminders themselves. |
| glossary_verification_loop | Verification loop: iterate until a supplied check passes instead of trusting a plausible result | official-doc-derived | Official glossary: a supplied check such as a test suite, build or screenshot comparison lets the session keep iterating until it passes. A verification loop is the prerequisite for /goal, unattended runs and dynamic workflows; without one, the agent alone decides it is finished. |
| glossary_settings_layers | Settings layers: managed policy, --settings, local, shared project and user precedence | official-doc-derived | Official glossary: configuration is read as a hierarchy; most lists such as permissions.allow merge across files rather than overriding wholesale. This entry records the public layer order and merge boundary, not a hidden settings parser. |
| glossary_mcp_tool_search | MCP Tool Search: defer full MCP tool schemas until a tool is needed | official-doc-derived | Official glossary: startup loads only tool names and server instructions; Claude fetches the full schema on demand when it decides to use a specific tool, keeping idle MCP servers from consuming context. This public deferral boundary complements the existing on-demand tool-search optimization record. |
| entry_2_1_332_dictated_text_10000_characters_preserved | Dictated text past 10,000 characters no longer lost | official-doc-derived | Official changelog 2.1.332 bug fix: dictated text past 10,000 characters was previously lost; this entry records the public character-length preservation boundary only, not audio processing internals. |
| plugin_cost_usage_measurement | Plugin cost and usage measurement: plugin details reports always-on and on-invoke token estimates | official-doc-derived | Official measure documentation: claude plugin details inventories skills, agents, hooks, MCP servers and LSP servers, then separates always-on names and descriptions from per-invoke body cost. Token counts are estimates; hooks and MCP tool schemas do not receive the same per-component cost row. |
| plugin_cli_hint_tag | CLI plugin hint: claude-code-hint tag on stderr gates official-marketplace install prompt | official-doc-derived | Official CLI hints documentation: a CLI or SDK running inside Claude Code may emit a one-line stderr <claude-code-hint /> tag; Claude removes the line before model context and shows a one-time install prompt. The mechanism applies to official-marketplace plugins only; CLAUDECODE and CLAUDE_CODE_CHILD_SESSION gate the emitter. |
| mods_api_command_tool_registration | Mods API: session.start registers user commands and Claude-callable tools with input schema | official-doc-derived | Official Mods API documentation: a mod registers a command for the user or a tool for Claude in session.start; tool calls arrive through tool.call filtered by the full mcp__plugin__name identifier. The API exposes namespaces such as $.ui and $.fs; this entry records the public registration surface only. |
| mod_test_kit_no_session_network | Mod test kit: fire events and stub answers with no session, sign-in, or network | official-doc-derived | Official Mod test documentation: claude plugin test loads the mod, sends events through hooks and checks behavior; tests import claude-code/testing, use *.test.ts files, and the command exits 1 on failure for CI. No live session, login, or network connection is required. |
| mod_render_site_interface_layout | Mod render sites: pane, prompt band, spinner and other UI locations supplied through ui.render | official-doc-derived | Official Mod interface documentation: each drawable location is a render site; Claude Code fires ui.render before drawing it and the hook returns the element to draw. A pane sits beside the transcript in a wide terminal or above the prompt in a narrow one; state can persist across redraws and sessions. |
| doc_workflow_runtime_isolated_script_environment | Workflow runtime isolated script environment and retained script file | official-public-docs-derived | Official workflows documentation: the workflow runtime runs its script in an isolated environment separate from the conversation; intermediate results remain in script variables instead of entering Claude's context. Unless started from an existing script path, Claude Code writes the run script under the current session's directory in ~/.claude/projects, and the script can only be started from a file the session is already allowed to read. |
| doc_workflow_script_resource_caps | Workflow script caps: agent count, concurrent agents and list-item length | official-public-docs-derived | Official workflows documentation: the script body may not use module loading through `import()`; it has no direct filesystem or shell access, and the agents perform reads, writes and commands. By default up to 16 agents run concurrently (fewer on constrained CPUs; configurable through the existing maximum-concurrent-agent setting), one `parallel()` or `pipeline()` call accepts at most 4,096 items, and a single run contains at most 1,000 agents to bound runaway work. |
| doc_workflow_stall_restart_attempts_and_null_result | Workflow stalled-agent restart: six attempts, transcript gap and null pipeline result | official-public-docs-derived | Official workflows documentation: an agent whose output stops arriving restarts from the same prompt; the new attempt omits the stalled transcript, files already changed remain changed, and spent tokens remain in the run total. The agent restarts at most five manual or automatic restarts; a sixth stalled or lost-reply attempt fails the `agent()` call. Inside `parallel()` or `pipeline()`, the run continues with `null` for that result; a directly awaited agent() failure ends the run. Per-agent `stallMs` or `CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS` widens the stall window; waiting on an own tool call or usage-limit reset does not count toward it. |
| doc_workflow_large_run_advisory_warning | Workflow large-run advisory warning: agent count and projected token threshold | official-public-docs-derived | Official workflows documentation: a run that schedules more than 25 agents, or whose projected token total passes 1.5 million, shows a `Large workflow` warning in the task panel and `/workflows` view. The warning is advisory only: it does not pause or limit the run. A user-selected size guideline replaces the 25-agent threshold; sessions with ultracode enabled do not show the warning because large runs are already opted into. |
| doc_settings_list_keys_merge_across_scopes | Settings list keys merge across non-managed scopes | official-public-documentation | permissions.allow 等列表键在非托管设置层级合并数组，各层级可追加条目而不是整体覆盖；模型列表等特殊键另有独立合并规则。 |
| doc_extension_skill_overrides_description_context | skillOverrides suppresses skill description context without editing the file | official-public-documentation | disable-model-invocation 可在技能 frontmatter 中移除模型调用描述；skillOverrides 在设置中对未编写的技能做同样处理，以节省会话上下文。 |
| doc_sdk_custom_tool_optional_schema_required_default | Optional schema parameter omitted from required; handler applies fallback default | official-document-derived-entry | Agent SDK custom-tools documentation: a parameter is optional when the schema omits it from required; TypeScript marks the Zod field optional, while Python JSON Schema leaves the key out of required and reads it with args.get(). The handler itself applies the fallback default; absence in the schema does not create the runtime value. |
| entry_2_1_332_model_footer_held_flagged_message | Flagged message on a different model keeps footer until `/model` selection | official-changelog-derived-entry | Changelog 2.1.332: when a flagged message leaves the session on another model, a footer line remains while that condition persists until the user picks a model with /model. This records the persistent UI state and selection boundary; it does not record message contents. |
| entry_2_1_332_otel_tool_input_text_length_boundary | OTel tool_input records SendUserMessage/Cowork message text length unless response logging is enabled | official-changelog-derived-entry | Changelog 2.1.332: OpenTelemetry tool_input normally shows only the length of text sent through SendUserMessage or the Cowork message tool; full response logging is controlled by OTEL_LOG_ASSISTANT_RESPONSES=1. This records a telemetry text-content boundary, not a request for credential handling. |
| doc_otel_telemetry_enable_and_exporter_selection | Telemetry remains disabled until CLAUDE_CODE_ENABLE_TELEMETRY=1 and an exporter is selected | official-document-derived-entry | Official observability documentation: telemetry is off until CLAUDE_CODE_ENABLE_TELEMETRY=1 is set and at least one exporter is configured. The common configuration sends traces, metrics and events over OTLP HTTP to a collector; SDK per-call env options can pass the exporter configuration to the CLI child process. This records the enablement boundary, not collector credentials or internal telemetry payloads. |
| doc_otel_service_name_and_resource_attributes | OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES tag every emitted span, metric and event | official-document-derived-entry | Official observability documentation: the CLI defaults service.name to claude-code. Several agents or SDK services sharing one collector can override the service name and attach deployment metadata through OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES; these values are applied as OpenTelemetry resource attributes on every span, metric and event the agent emits. |
| doc_tool_search_model_support_and_platform_defaults | Tool search defaults on except unsupported models; Agent Platform generation and beta-header limits override ENABLE_TOOL_SEARCH | official-document-derived-entry | Official tool-search documentation: tool search is on by default. Models on the SDK unsupported-model list load definitions upfront and no ENABLE_TOOL_SEARCH value overrides that. On Google Cloud Agent Platform, Opus 4.5, Sonnet 4.5, Haiku 4.5 and later default to tool search; earlier platform models load definitions upfront because their serving stack rejects the required beta header, and ENABLE_TOOL_SEARCH cannot override this. |
| env_custom_request_headers | ANTHROPIC_CUSTOM_HEADERS 自定义请求头 | proprietary-all-rights-reserved | 请求头以 Name: Value 形式配置；多行用换行分隔；非法字符会定位到对应请求头配对；凭证、组织、租户、路由或 API 行为头属于需审批的服务托管设置。 |
| env_foundry_credential_endpoint | Microsoft Foundry 认证与端点环境变量 | proprietary-all-rights-reserved | ANTHROPIC_FOUNDRY_API_KEY、FOUNDRY_AUTH_TOKEN、FOUNDRY_BASE_URL 或 FOUNDRY_RESOURCE 配置 Foundry 认证和资源；Bearer token 优先于 API key 与 Azure 默认凭证链。 |
| env_aws_workspace_endpoint | AWS Claude Platform 工作区与端点环境变量 | proprietary-all-rights-reserved | ANTHROPIC_AWS_API_KEY、AWS_BASE_URL、AWS_WORKSPACE_ID 配置 Claude Platform on AWS；工作区 ID 随每个请求发送，AWS API key 优先于 AWS SigV4。 |
| env_google_cloud_workspace | Google Cloud Anthropic Managed 工作区环境变量 | proprietary-all-rights-reserved | ANTHROPIC_GOOGLE_CLOUD_BASE_URL、LOCATION、PROJECT、WORKSPACE_ID 配置 Google Cloud 托管 Claude Models 的端点、区域、项目和工作区；无独立 base URL 时工作区 ID 为必需。 |
| env_bedrock_region_tier | Bedrock 区域前缀与服务等级环境变量 | proprietary-all-rights-reserved | ANTHROPIC_BEDROCK_REGION_PREFIX 指定优先尝试的跨区域推理 profile 前缀；ANTHROPIC_BEDROCK_SERVICE_TIER 选择 default、flex 或 priority 服务等级。 |
| env_model_alias_picker_option | 模型别名与自定义 /model 选择器环境变量 | proprietary-all-rights-reserved | ANTHROPIC_DEFAULT_OPUS/SONNET/HAIKU/FABLE_MODEL 及对应描述、名称、能力变量固定别名模型；CUSTOM_MODEL_OPTION 系列把非标准或网关模型加入 /model 选择器。 |
| env_claude_profile | ANTHROPIC_PROFILE 认证配置文件 | proprietary-all-rights-reserved | 按 ant auth login 或无 API key 控制台登录创建的 Anthropic profile 名称选择认证身份；用于认证优先级解析。 |
| doc_agent_view_pr_mr_label_format | PR/MR 会话行编号标签（#1234 / !1234） | official-public-documentation | Agent view 会话行按 GitHub PR 与 GitLab MR 输出编号标签：PR 为 `#1234`，MR 为 `!1234`；标签用于终端状态行识别版本控制条目。 |
| doc_cross_message_delivered_state | 跨会话消息 Delivered 已送达状态 | official-public-documentation | Delivered 表示消息已传给接收侧 Claude；送达后按一次提示计入用量，接收方可通过 SendMessage 回复，除非跨机器或限制规则适用。 |
| tool_artifact_recent_reopen_ctrl_bracket | 最近 Artifact 快捷键重开（Ctrl+]） | official-public-documentation | 会话内按 `Ctrl+]` 可重新打开当前会话最近发布的 Artifact；该快捷键只恢复最近制品，不等同于列出全部历史制品。 |
| doc_tool_search_catalog_context_budget | Tool Search 工具目录上下文预算与按需加载 | official-public-documentation | 工具搜索面对数百到数千个工具目录；工具定义不全量进入上下文，只在任务需要能力时检索相关工具，以降低上下文占用并改善多工具选择准确率。 |
| doc_large_codebase_per_subdirectory_claude_md | Monorepo 子目录 CLAUDE.md 分层指令 | official-public-documentation | 大型仓库按根目录、包或子系统放置 `CLAUDE.md`；根目录约定全局适用，子目录文件只描述该区域技术栈与约定，评审时应把该类指令改动作为文档变更跟踪。 |
| cmd_list_agents_peers | `/list-agents` (`/peers`): list messageable subagents, teammates and sessions | official-public-docs-derived | Official commands documentation: /list-agents, also available as /peers, lists subagents, agent-team teammates and other Claude Code sessions that Claude can message, with the name to use for each. It applies only where cross-session messaging is enabled; teammate rows and the local session's own name require v2.1.239 or later. |
| cmd_reload_skills | `/reload-skills`: rescan on-disk skill and command directories without restart | official-public-docs-derived | Official commands documentation: /reload-skills re-scans skill and command directories so skills added or changed on disk during the session become available without restarting. It reports how many skills are available and how many were added or removed; this runtime rescanning is distinct from a SessionStart hook returning reloadSkills. |
| cmd_skill_doctor | `/skill-doctor`: skill context cost and usage-frequency diagnostics | official-public-docs-derived | Official commands documentation: /skill-doctor shows the context cost of each installed skill and how often it is used, supporting identification of skills to turn off. It requires Claude Code v2.1.252 or later and feature-flag fetching. |
| otel_metrics_exporter_var | `OTEL_METRICS_EXPORTER`: OpenTelemetry metrics signal exporter selector | official-public-docs-derived | Official observability documentation: OTEL_METRICS_EXPORTER selects the exporter for token, cost, session, line-of-code and tool-decision counters. Metrics are one of the three independent OTel signals; this entry records exporter selection, not exporter implementation or a hosted backend. |
| otel_logs_exporter_var | `OTEL_LOGS_EXPORTER`: OpenTelemetry log-event exporter selector | official-public-docs-derived | Official observability documentation: OTEL_LOGS_EXPORTER selects the exporter for structured prompt, API request, API error and tool-result log events. It applies to the log-event signal separately from traces and metrics. |
| otel_traces_exporter_var | `OTEL_TRACES_EXPORTER`: OpenTelemetry trace-span exporter selector | official-public-docs-derived | Official observability documentation: OTEL_TRACES_EXPORTER selects the exporter for interaction, model-request, tool-call and hook spans. Enhanced trace spans also require CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1; this entry does not model beta span internals beyond the public documentation boundary. |
| otel_exporter_otlp_endpoint_var | `OTEL_EXPORTER_OTLP_ENDPOINT`: OTLP collector endpoint for telemetry export | official-public-docs-derived | Official environment-vars documentation: OTEL_EXPORTER_OTLP_ENDPOINT sets the collector address contacted by the standard OpenTelemetry exporter configuration. It records the public endpoint-configuration variable, not network credentials or backend deployment details. |
| otel_exporter_otlp_protocol_var | `OTEL_EXPORTER_OTLP_PROTOCOL`: OTLP exporter protocol configuration | official-public-docs-derived | Official observability documentation example: OTEL_EXPORTER_OTLP_PROTOCOL configures the standard OTLP transport protocol; the documented example uses http/protobuf. This entry records the configuration surface, not the serializer implementation. |
| otel_metrics_include_session_id_var | `OTEL_METRICS_INCLUDE_SESSION_ID`: session ID inclusion in metric and event attributes | official-public-docs-derived | Official observability and environment-vars documentation: set OTEL_METRICS_INCLUDE_SESSION_ID to false to omit the session ID from metric and event attributes; the session ID is included by default. This controls attribution metadata, not prompt or tool content. |
| otel_metrics_include_resource_attributes_var | `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES`: resource-attribute labels on metric datapoints | official-public-docs-derived | Official environment-vars documentation: since v2.1.161 Claude Code attaches OTEL_RESOURCE_ATTRIBUTES keys to metric datapoint labels; set OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES to false to exclude them. Default inclusion applies to metric labels only. |
| setting_always_thinking_enabled | alwaysThinkingEnabled: per-session extended-thinking on/off setting and model/provider limit | official-document-derived-entry | Official settings-reference: alwaysThinkingEnabled=false turns extended thinking off for every session; true has no effect because thinking is on by default. On models that always think, false has no effect; third-party providers omit the thinking parameter instead of disabling adaptive reasoning. MAX_THINKING_TOKENS overrides this key for one session. |
| setting_fast_mode_per_session_opt_in | fastModePerSessionOptIn: require each session to opt in to saved fast mode | official-document-derived-entry | Official settings-reference: when fastModePerSessionOptIn is true, a saved fastMode=true no longer enables fast mode at session start; each session must run /fast if desired. A fastMode value passed through --settings still counts unless managed settings set this key. Team or Enterprise owners can deploy it through server-managed settings; managed setting refuses /fast on in non-interactive, VS Code extension and cloud sessions. |
| doc_cache_mcp_server_dropout_kept_definitions | Prompt cache kept when an MCP server drops out without deliberate removal | official-public-docs-derived | When a stdio MCP server process exits on its own or a remote server reconnects automatically, the cache is kept and existing server definitions remain unchanged; deliberate removal, deny rules or disabled servers invalidate the cache. |
| doc_cache_plugin_toggle_invalidation | Prompt cache invalidated by enabling or disabling a plugin | official-public-docs-derived | Enabling or disabling a plugin changes loaded plugin-provided context and invalidates the prompt cache; this is distinct from retaining the cache during ordinary permission-mode or output-style changes. |
| doc_cache_denied_tool_invalidation | Prompt cache invalidated when an entire tool is denied | official-public-docs-derived | Denying an entire tool removes its definition from the loaded tool set and invalidates the prompt cache; the removed definition is absent from the next request. |
| doc_cache_accumulated_images_invalidation | Prompt cache invalidated by accumulating many images in conversation | official-public-docs-derived | Accumulating many images changes the conversation prefix and invalidates the prompt cache; this is listed as a cache-invalidation action rather than a retained-cache action. |
| doc_cache_cli_upgrade_invalidation | Prompt cache invalidated by upgrading Claude Code | official-public-docs-derived | Upgrading Claude Code can change bundled tool definitions or runtime context and invalidates the prompt cache; the next request should not assume a warm prefix. |
| doc_cache_permission_mode_retained | Prompt cache retained when changing permission mode | official-public-docs-derived | Changing permission mode appends to or does not touch the request prefix, so the prompt cache is retained; it does not invalidate the conversation prefix the way model, MCP removal, plugin toggle, tool denial or compaction do. |
| doc_cache_output_style_retained | Prompt cache retained when changing output style | official-public-docs-derived | Changing output style leaves the cached prefix intact; output-style changes are retained-cache actions alongside permission-mode changes, skill/command invocation and /recap. |
| doc_cache_recap_retained | Prompt cache retained by running /recap | official-public-docs-derived | Running /recap does not invalidate the cached prefix; it is one of the retained-cache actions listed for conversation and context management. |
| doc_tool_search_auto_threshold_context_ratio | Tool search auto threshold: deferred-definition share of context window and auto:N override | official-public-docs-derived | auto loads definitions upfront until deferrable tool definitions reach 10% of the model context window, then activates; auto:N sets a custom percentage such as auto:5 at 5%. Once activated in a conversation, tool search can stay on even if definitions later drop below the threshold. |
| entry_2_1_332_local_mcp_server_stdout_flood_terminal_freeze | Local MCP server flooded standard output: terminal freeze and ignored Ctrl+C fixed | official-public-docs-derived | Official changelog fix: a local MCP server flooding its standard output could freeze the terminal and ignore Ctrl+C. This records the public local MCP transport failure boundary; server process internals and protocol packet layout are not inferred. |
| entry_2_1_332_nonstreaming_retry_broken_response_api_error | Broken or interrupted non-streaming retry no longer surfaces raw JSON Parse error or aborted-operation API text | official-public-docs-derived | Official changelog fix: a broken response or interruption during the non-streaming retry produced raw "JSON Parse error" and "The operation was aborted." API errors. The entry records API retry failure-presentation boundary; retry policy internals are not modeled. |
| entry_2_1_332_effort_flag_environment_same_level_ignored | --effort ignored at interactive session start with --environment when CLAUDE_CODE_EFFORT_LEVEL already sets the same level | official-public-docs-derived | Official changelog fix: --effort was ignored when starting an interactive session with --environment while CLAUDE_CODE_EFFORT_LEVEL was set to the same level. This records CLI flag versus environment-variable effort resolution boundary. |
| doc_sdk_todo_creation_trigger_conditions | Todo creation conditions: multi-step work, provided lists, longer operations and explicit organization requests | official-public-docs-derived | Official todo-tracking behavior: in a session with task-tracking tools, Claude creates todos for most multi-step work, user-provided lists with multiple items, longer operations that benefit from progress tracking, and explicit requests to organize todos; very short or single-step requests may skip todos. This records when the tracker is used, not a guaranteed todo for every turn. |
| doc_tool_search_registered_tool_scope_mcp_and_custom | Tool search applies to every registered tool, including remote MCP servers and custom SDK MCP servers | official-public-docs-derived | Official tool-search scope: search applies to all registered tools, whether they come from remote MCP servers or custom SDK MCP servers. The auto threshold counts every deferrable tool definition that tool search can withhold. This records the public coverage boundary; tool discovery scoring internals are not inferred. |
| doc_env_settings_removed_variable_next_launch | Settings env variable removal: running session retains value; unset applies only at next launch | official-public-docs-derived | Official settings environment-variable boundary: new or changed env block values apply to a running session when saved, but deleting a variable from settings.json does not unset it in that session. Removal takes effect on the next Claude Code launch; startup-once features such as telemetry export keep their startup values until relaunch. This records configuration lifecycle, not process environment internals. |
| doc_action_skill_prompt_invocation_boundary | Action prompt can invoke a repository skill or namespaced plugin skill after checkout and plugin install | official-public-docs-derived | Official Action use case: the prompt input accepts a skill invocation as well as plain text. Repository .claude/skills/ files are available after actions/checkout; a packaged plugin skill requires the plugin to be installed through plugin_marketplaces and plugins, then called as the namespaced /plugin-name:skill-name prompt. This entry records the public skill/tool-availability boundary, not plugin marketplace internals. |
| setting_spinner_verbs | `spinnerVerbs`: customize turn-progress spinner verbs and append/replace mode | official-public-docs-derived | Official settings reference: spinnerVerbs supplies an optional verbs array and mode. Append adds verbs to the built-in rotation; replace shows only configured verbs, but an empty verbs array keeps the built-in list. This setting controls only progress wording, not turn state, hooks, model selection or tool approval. |
| fix_vscode_spinner_verbs_user_managed_settings | VS Code spinnerVerbs loaded from user and managed settings | official-public-docs-derived | Official 2.1.332 changelog: spinnerVerbs entries supplied through Claude Code user and managed settings were previously ignored in VS Code; the fix applies those configured progress verbs. Managed settings remain a separate policy source, while the key itself controls spinner wording only. |
| doc_artifact_specific_view_anchor_link | Artifact direct-view anchor link for tabs or sections | official-public-docs-derived | Official Artifacts documentation: when a page exposes several views such as tabs or sections, Claude can produce direct links that append a view anchor (for example #overview) to the artifact link. This records the link-level navigation surface, not the page's rendered UI implementation. |
| doc_agent_view_supervisor_process_hosts | Supervisor process hosts each background session as its own Claude Code process | official-public-docs-derived | Official agent-view documentation: a supervisor background service starts the first time a session is backgrounded or agent view opens; every listed background session runs as its own Claude Code process under it. Working, paused-on-dialog or attached processes keep running; an unattached session that has finished its turn is stopped after about an hour to free resources, while the saved conversation remains on disk. The entry records this public process lifecycle boundary, not supervisor internals. |
| doc_agent_view_dispatch_prefixes | Dispatch prompt prefixes select subagent, repository, command, shell job or existing PR row | official-public-docs-derived | Official agent-view documentation: prompt prefixes control how a dispatch starts. A leading <agent-name> or @<agent-name> selects a custom subagent as the main agent; @<repo> targets a repository; /<command> suggests skills and commands; ! <command> starts a shell background job instead of a Claude session; #<number> or a pull/merge-request URL selects the existing session already working on that PR or MR. When the same @name matches a subagent and a sibling repository, the subagent wins. |
| doc_agent_view_json_session_state_array | claude agents --json session array: state, busy/waiting/idle status, waitingFor, pid and sessionId fields | official-public-docs-derived | Official agent-view documentation: claude agents --json prints active sessions as a JSON array and exits; --all also includes completed background sessions, and --cwd limits the list to sessions started under a directory. Every entry has cwd, kind and startedAt; background sessions add id, state and sessionId/name where set; while a process is alive it has pid and one of busy, waiting or idle status; waitingFor names the permission prompt, input needed, sandbox request, worker request or open dialog when status is waiting. State values are working, blocked, done, failed or stopped; state.json files are not a stable interface. |
| doc_agent_view_supervisor_reconnect_restart | Supervisor reconnect within about one minute after stop, restart after auto-update, and restart stalled or exited session processes | official-public-docs-derived | Official agent-view documentation: session state persists on disk through auto-updates and supervisor restarts, and sessions also survive machine sleep; processes resume on wake and the supervisor reconnects instead of treating the gap as idle. If the supervisor itself stops, macOS and Linux sessions stop unless a new supervisor connects within about a minute; running sessions that exited unexpectedly can be restarted by the supervisor. After an auto-update, the supervisor restarts onto the new version and moves idle sessions over in the background; working, waiting-on-you or attached sessions are not interrupted. |
| entry_2_1_300_prompt_change_mod_hook | prompt.change Mod hook fires when prompt text changes without a typed edit | changelog-derived | Official changelog 2.1.300: the prompt.change Mod hook is raised when the prompt box text changes without a typed edit, including a recalled history entry, a clear, an undo, or a plugin fill. This records the public Mod hook trigger boundary; it does not expose internal Mod dispatch internals or claim an undocumented official plugin runtime contract. |
| doc_goal_evaluator_small_fast_model_no_tools | /goal evaluator: session-configured provider, small fast model and tool-free verdict | official-doc-derived | Official goal documentation: each finished turn sends the condition and conversation to the configured small fast model; the evaluator runs on the session provider and does not call tools, so it judges only available conversation evidence. This entry records the public evaluation boundary, not an internal model route or ranking. |
| doc_goal_haiku_model_global_background_use | ANTHROPIC_DEFAULT_HAIKU_MODEL also resolves haiku alias, title generation and other small-model tasks | official-doc-derived | Official goal documentation warns that ANTHROPIC_DEFAULT_HAIKU_MODEL is not scoped only to /goal evaluation: Claude Code reads it everywhere the small fast model is used, including the haiku alias resolution, session title generation and other background tasks. |
| doc_otel_agent_resource_metadata_filter | Telemetry service name and resource attributes filter multiple agents or SDK-backed services in one collector | official-doc-derived | Official observability documentation: with several agents or an SDK beside other services exporting to the same collector, override service.name and attach resource metadata; each emitted span, metric and event carries those resource attributes for backend filtering. The entry records public telemetry labeling, not sensitive payload contents. |
| setting_bash_output_max_chars | bashOutputMaxChars: inline Bash/PowerShell output character limit before file fallback | official-doc-derived | Official settings-reference: this positive integer controls how many characters of successful Bash or PowerShell output Claude receives inline. Above the limit, output is saved to a file and Claude receives a short preview plus path. Values clamp to 4000 through 128000; when set, Claude Code ignores the BASH_MAX_OUTPUT_LENGTH environment variable. |
| env_api_timeout_ms | API_TIMEOUT_MS：单次 API 请求响应头等待上限 | official-doc-derived | Each API request attempt receives a response-header timeout; streaming runtime after headers is not bounded by this variable. Default 600000 ms; positive value applies per non-streaming attempt. |
| env_checkpoint_disable_file_checkpointing | CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING：关闭文件检查点 | official-doc-derived | Set to 1 to disable file checkpointing; /rewind cannot restore code changes, and the variable overrides the fileCheckpointingEnabled setting. |
| env_plugin_cache_dir | CLAUDE_CODE_PLUGIN_CACHE_DIR：插件根目录覆盖 | official-doc-derived | Overrides the parent directory under which marketplaces and the plugin cache live; despite the name it sets the root, not the cache itself. Default root is ~/.claude/plugins. |
| env_plugin_dirs_session_load | CLAUDE_CODE_PLUGIN_DIRS：会话级插件目录加载 | official-doc-derived | Loads plugin directories for one session with the same semantics as --plugin-dir; multiple paths are colon-separated on Unix and semicolon-separated on Windows; relative paths are skipped and absolute or ~-prefixed paths are required. |
| env_plugin_seed_dir_container | CLAUDE_CODE_PLUGIN_SEED_DIR：容器只读插件种子目录 | official-doc-derived | Registers marketplaces from read-only seed directories at startup and reuses cached plugins without re-cloning; intended for bundling a pre-populated plugins directory into a container image. |
| env_warn_disk_free_gib | CLAUDE_CODE_WARN_DISK_FREE_GIB：工作目录文件系统剩余空间告警 | official-doc-derived | Whole-GiB threshold warns Claude through a system reminder when free space on the working directory filesystem falls below it; unset, 0, or non-plain-digits disables the reminder. Read from the launching process environment, not a settings env copy. |
| env_warn_memory_free_gib | CLAUDE_CODE_WARN_MEMORY_FREE_GIB：Linux/WSL 可用内存告警 | official-doc-derived | On Linux and WSL, a whole-GiB threshold warns through a system reminder when available memory falls below it; unset, 0, or non-plain digits disables the reminder. Read from the launching process environment rather than a settings env copy. |
| env_idle_compact_min_tokens | CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS：空闲压缩触发上下文阈值 | official-doc-derived | Token context size at which idle compaction applies to a conversation; default 200000, positive whole-number input only, sub-100000 values are raised to 100000. Idle compaction remains controllable through the idleCompaction setting. |
| env_otel_resource_include_host | OTEL_RESOURCE_INCLUDE_HOST：主机名称与 ID 资源属性 | official-doc-derived | Set to 1 to add machine name and ID to OpenTelemetry resource attributes as host.name and host.id; excluded by default. Accepted from shell, user or managed settings; ignored in project and local settings. |
| env_disable_workflows | CLAUDE_CODE_DISABLE_WORKFLOWS：关闭动态工作流环境变量 | official-doc-derived | Set to 1 to disable workflows; equivalent to the disableWorkflows setting. |
| env_disable_bundled_skills | CLAUDE_CODE_DISABLE_BUNDLED_SKILLS：关闭内置技能与工作流环境变量 | official-doc-derived | Set to 1 to remove bundled skills and workflows entirely; built-in commands such as /init remain typable but hidden from the model. Plugin skills and .claude/skills or .claude/commands sources are unaffected; equivalent to disableBundledSkills. |
| entry_feedback_drafts_setting_toggle | feedbackDrafts 设置：关闭 SendFeedback 反馈草稿 | official-doc-derived | Official changelog records SendFeedback drafting a reviewable feedback report from /feedback; the feedbackDrafts setting turns that feedback draft behavior off. Existing SendFeedback tool record anchors this setting boundary. |
| doc_sdk_session_store_delete_method | SessionStore.delete optional method: main-key deletion cascades subkeys and summary | official-doc-derived | Official SessionStore interface: delete is optional. Removing the main key, which has no subpath, must cascade to every subkey for that session and also remove its summary entry; otherwise a deleted session still appears in listSessionSummaries. Omitting the method makes deletion a no-op, suitable for append-only backends. |
| doc_sdk_session_store_fold_summary_helper | foldSessionSummary helper derives main-session summary entries from append batches | official-doc-derived | Official SessionStore behavior: exported foldSessionSummary (fold_session_summary in Python) builds a SessionSummaryEntry from each append batch. Batches with a subpath must be skipped because subagent transcripts do not contribute to the main session summary; the fold itself is pure, while mtime is stamped at persist time and concurrent append calls must serialize the read-fold-write step. |
| doc_sdk_custom_tool_resource_uri_field | Custom-tool resource block uri field identifies the referenced resource | official-doc-derived | Official custom-tools result contract: resource blocks carry a URI-identified resource reference. The URI names the resource; inline content is supplied separately through text or blob fields, and the block remains distinct from a resource_link result block. |
| doc_sdk_custom_tool_resource_text_field | Custom-tool resource block text field carries inline plaintext resource content | official-doc-derived | Official custom-tools result contract: a resource block may place plaintext resource content in its text field alongside the resource URI. This field carries readable inline content; binary payload belongs in the blob field instead. |
| doc_sdk_custom_tool_resource_blob_field | Custom-tool resource block blob field carries inline binary resource payload | official-doc-derived | Official custom-tools result contract: a resource block may place binary payload in its blob field, paired with a URI and mimeType. The blob carries the resource bytes; it does not replace the text field used for plaintext content. |
| doc_sdk_custom_tool_resource_mime_type_field | Custom-tool resource block mimeType field declares the inline resource media type | official-doc-derived | Official custom-tools result contract: resource blocks declare their media type through mimeType, matching the image-block metadata boundary. The field identifies the inline text or blob resource format; unsupported resource formats follow the tool-result handling documented for non-supported content. |
| doc_sdk_custom_tool_resource_link_block | Custom-tool resource_link result block associates a referenced resource with linked content | official-doc-derived | Official custom-tools result contract: the content array accepts resource_link as a separate block type from resource. A resource_link references a resource together with associated linked content; this entry records the block-type boundary only, not an internal MCP implementation detail. |
| doc_sdk_custom_tool_toolsearch_deferred_schema | ToolSearch defers SDK MCP tool full schemas; name list loads before schema on demand | official-doc-derived | Official custom-tools note: ToolSearch is on by default and defers SDK MCP tools. Claude first sees each tool name in a compact list and loads the full schema on demand; with tool search disabled, every registered tool's schema consumes context window space on every turn. TypeScript can pass alwaysLoad in extras or server options to keep a schema in the initial prompt. |
| doc_setting_output_style_key | outputStyle setting selects a built-in or custom output style by name | official-doc-derived | Official settings-reference: outputStyle names a saved output style that changes Claude's role, tone and response format. An unset value uses the default style; changing the key during a session applies the new style from the next message, and prompt-cache behavior follows the documented output-style change boundary. |
| doc_setting_show_thinking_summaries | showThinkingSummaries exposes full extended-thinking summaries when expanded | official-doc-derived | Official settings-reference: showThinkingSummaries controls whether interactive sessions show full extended-thinking summaries after Ctrl+O expansion. When unset or false, the Anthropic API redacts thinking blocks and Claude Code displays a collapsed stub; this records the display/redaction boundary, not model internals. |
| doc_setting_ultracode_session_start | ultracode starts sessions with workflow-first planning when supported | official-doc-derived | Official settings-reference: ultracode turns on workflow-first planning for a substantive task instead of waiting for a request. Planning occurs only when dynamic workflows are enabled and the model supports xhigh effort; the setting does not change session effort level, and Claude Code reads but never writes this key. Per-session /effort ultracode or --effort ultracode overrides it for one session. |
| doc_setting_agent_push_notification_enabled | agentPushNotifEnabled permits Claude to send phone push notifications when it decides one matters | official-doc-derived | Official settings-reference: true allows Claude to send a phone push notification when it decides one is worth sending, such as a long task finishing; false suppresses those notifications. A local session may send one while Remote Control is connected; the setting appears in /config as Push when Claude decides and falls back to the account-saved value or false. |
| setting_plans_directory | `plansDirectory`: plan-mode plan files directory, relative to project root | official-doc-derived | Official settings-reference: plansDirectory chooses where Claude Code writes plan-mode plan files. The path resolves relative to the project root; unset means ~/.claude/plans. Paths outside the root or containing a backslash on macOS, Linux and WSL fall back to the default directory. |
| setting_workflow_size_guideline_key | `workflowSizeGuideline`: advisory agent-count guideline for generated dynamic workflows | official-doc-derived | Official settings-reference: workflowSizeGuideline sends an advisory agent-count target to the model when Claude writes a dynamic workflow; it is not an enforced cap. Values are unrestricted, small (fewer than 5 agents), medium (fewer than 10) or large (fewer than 50); medium is the default, with small for signed-in Pro sessions on v2.1.271 or later. |
| setting_skill_listing_budget_fraction | `skillListingBudgetFraction`: context-window share reserved for the per-turn skill listing | official-doc-derived | Official settings-reference: each turn Claude sees the skill listing with descriptions, and skillListingBudgetFraction caps that listing at a share of the context window. The value must be greater than 0 and at most 1; the default is 0.01, reserving one percent of the context window. |
| setting_skill_listing_max_desc_chars | `skillListingMaxDescChars`: character cap on each listed skill description | official-doc-derived | Official settings-reference: skillListingMaxDescChars caps the description and when_to_use text shown for each skill in the per-turn listing. It is a positive-character count; the default is 1536. Raising the value preserves longer descriptions at the cost of more context per turn; lowering it fits more skills under the budget fraction. |
| setting_include_git_instructions | `includeGitInstructions`: built-in commit/PR instructions and git status snapshot inclusion gate | official-doc-derived | Official settings-reference: includeGitInstructions controls two git-related context pieces: built-in commit and pull-request writing instructions in the Bash tool description, and a repository git status snapshot. True includes both; false leaves both out. Cloud sessions never include the snapshot; CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS overrides the key for one session. |
| setting_mcp_managed_servers | managedMcpServers distributes remote MCP servers from managed settings | official-doc-derived | Official settings reference: managedMcpServers provides remote MCP servers to every user from managed settings. Users keep servers they added themselves and cannot edit or remove the managed entries. Entries follow the .mcp.json http or sse shape, with a required https URL and optional headers, oauth, and other transport options; invalid entries are dropped. |
| setting_workflow_keyword_trigger | workflowKeywordTriggerEnabled controls the ultracode dynamic-workflow keyword | official-doc-derived | Official workflows/settings reference: this Boolean chooses whether typing the keyword ultracode in a prompt triggers a dynamic workflow. True triggers a workflow; false lets the word be typed without triggering one. It appears in /config as Ultracode keyword trigger and applies to any settings file scope. |
| setting_feedback_survey_rate | feedbackSurveyRate controls session quality survey appearance probability | official-doc-derived | Official settings reference: this number between 0 and 1 sets the probability an eligible session quality survey appears; zero keeps the survey from appearing. Unset uses Anthropic's remote rate, or the built-in 0.005 on Bedrock, Agent Platform, and Foundry, which do not receive remote configuration. CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY=1 turns the survey off for one session regardless of the rate. |
| setting_auto_scroll_enabled | autoScrollEnabled 全屏渲染跟随新输出到底部 | public-documentation-setting-no-source-code | Boolean; controls whether the conversation follows new output to the bottom in fullscreen rendering; applies to terminal interface behavior. |
| setting_auto_updates_channel | autoUpdatesChannel 后台自动更新与 claude update 跟随的发布通道 | public-documentation-setting-no-source-code | Selects stable or latest release channel for background auto-updates and `claude update`; stable skips recent major-regression releases. |
| setting_aws_auth_refresh | awsAuthRefresh 自定义命令刷新 Amazon Bedrock 过期凭证 | public-documentation-setting-no-source-code | Runs a user command such as `aws sso login` to refresh credentials in `.aws` when Bedrock credentials stop working; checks ambient credentials against STS first. |
| setting_company_announcements | companyAnnouncements 启动时展示组织公告数组 | public-documentation-setting-no-source-code | Shows organization announcements at startup; multiple entries are picked at random per session, first entry shown on first launch; array of strings. |
| setting_diff_tool | diffTool 选择 IDE diff 查看器或终端展示变更 | public-documentation-setting-no-source-code | Chooses whether proposed Edit/Write changes open in the connected VS Code or JetBrains diff viewer, or remain in the terminal; auto/terminal values documented. |
| setting_emoji_completion_enabled | emojiCompletionEnabled 输入框短码表情建议与替换开关 | public-documentation-setting-no-source-code | Shows `:` shortcode suggestions in prompt input and replaces completed shortcodes such as `:heart:`; false disables both suggestions and replacement. |
| setting_footer_links_regexes | footerLinksRegexes 输出 ID 匹配正则生成可点击页脚链接 | public-documentation-setting-no-source-code | Renders extra clickable badges below the input box when a regex matches turn output, including tool results and Claude responses; maps project CLI IDs such as review or issue trackers to session links. |
| setting_gcp_auth_refresh | gcpAuthRefresh 自定义命令刷新 Google Cloud 应用默认凭证 | public-documentation-setting-no-source-code | Runs a user command to refresh Google Cloud Application Default Credentials when expired or unloadable so Google Cloud Agent Platform requests keep working without manual re-authentication. |
| setting_parent_settings_behavior | parentSettingsBehavior 嵌入宿主与托管设置的合并或覆盖策略 | public-documentation-setting-no-source-code | Chooses whether managed settings supplied by an embedding host process such as Agent SDK or IDE extension apply when an admin-deployed managed tier is also present; `merge` lets a host pass its own restrictions to launched sessions. |
| setting_prefers_reduced_motion | prefersReducedMotion 减少或关闭界面动画 | public-documentation-setting-no-source-code | Reduces or turns off interface animations such as spinner, shimmer, and flash effects; appears in `/config` as Reduce motion. |
| setting_respect_gitignore | respectGitignore @ 文件选择器排除 gitignore 匹配文件 | public-documentation-setting-no-source-code | Controls whether the `@` file picker leaves out files matching `.gitignore` patterns; falls back to `~/.claude.json` when no settings file sets it; shown in `/config` as Respect .gitignore in file picker. |
| setting_show_clear_context_on_plan_accept | showClearContextOnPlanAccept 计划批准菜单显示清除上下文选项 | public-documentation-setting-no-source-code | When a plan finishes in plan mode, this key adds the first approval-menu option `Yes, clear context and …`, approving the plan and clearing conversation context after plan-heavy usage. |
| setting_show_turn_duration | showTurnDuration 回合结束时长消息显示开关 | public-documentation-setting-no-source-code | Shows or hides the turn-duration message after each response, such as elapsed time and completion clock; `timeFormat` and `timeZone` control format and zone. |
| setting_spellcheck | spellcheck 输入框已安装拼写检查器下划线标记错词 | public-documentation-setting-no-source-code | Underlines misspelled words in the prompt input using an installed spell checker; checks only input-box text; aspell, hunspell, or ispell installation documented. |
| setting_spinner_tips_enabled | spinnerTipsEnabled 工作时旋转功能提示开关 | public-documentation-setting-no-source-code | When Claude works, the spinner line rotates through short feature tips; false hides them; appears in `/config` as Show tips. |
| setting_spinner_tips_override | spinnerTipsOverride 追加或替换自定义 spinner 提示 | public-documentation-setting-no-source-code | Adds user tips to the spinner rotation or replaces built-in tips; supplied tips enter the same rotation; disabled when `spinnerTipsEnabled` is false. |
| setting_syntax_highlighting_disabled | syntaxHighlightingDisabled 关闭 diff、代码块与文件预览语法着色 | public-documentation-setting-no-source-code | Built-in highlighter colors code in diffs, code blocks, and terminal file previews; true shows plain text instead, for terminal-theme clash or screen-reader compatibility. |
| setting_terminal_progress_bar_enabled | terminalProgressBarEnabled 终端标签或任务栏忙碌进度指示开关 | public-documentation-setting-no-source-code | Supported terminals can show a progress indicator on the tab or taskbar; Claude Code reports an in-progress state while working; indicator remains after the session according to terminal support. |
| setting_time_zone | timeZone 界面时间显示时区覆盖 | public-documentation-setting-no-source-code | Shows interface times in an IANA time zone other than the system zone, such as `UTC` or `Europe/Dublin`; times controlled by `timeFormat` render in this zone; special `24-hour-utc` behavior documented. |
| setting_voice_enabled | voiceEnabled 旧版布尔语音口述开关 | public-documentation-setting-no-source-code | Deprecated since the `voice` object replaced it; Claude Code still reads the older single-boolean form so legacy settings files keep working; new configuration should use `voice.enabled`. |
| setting_wheel_scroll_acceleration_enabled | wheelScrollAccelerationEnabled 全屏鼠标滚轮滚动加速度开关 | public-documentation-setting-no-source-code | Controls mouse-wheel scroll-speed acceleration during fast scrolls in fullscreen rendering; false keeps a constant scroll rate per wheel notch. |
| doc_agent_view_state_icon_running_exited_sleeping_shape | Agent-view row icon shape: running process, exited restorable process, sleeping /loop session | official-doc-derived | Official agent-view documentation: beside the state color and animation, the icon shape has its own meaning. The animated or spinning mark means the session process is running or needs input; a bullet means the process has exited, but the row can still be peeked and a reply or Enter restarts it from the saved conversation; a separate mark means a /loop session sleeping between iterations, with run count and countdown on the row. |
| setting_enable_workflows | enableWorkflows: per-user dynamic workflow on/off setting versus managed disableWorkflows scope | official-doc-derived | Official settings reference: enableWorkflows turns dynamic workflows on or off for yourself when your plan default is not what you want; the /config Dynamic workflows toggle writes this key to user settings and removes it when switching back to the plan default. To turn workflows off for everyone from managed settings, use disableWorkflows instead. CLAUDE_CODE_DISABLE_WORKFLOWS turns workflows off for one session; whichever key disables it first, the other cannot turn it back on. |
| setting_preferred_notif_channel | preferredNotifChannel: terminal bell, desktop app or disabled notification channel selection | official-doc-derived | Official settings reference: preferredNotifChannel chooses how Claude Code notifies you when a task completes or a permission prompt is waiting; mod notifications use the same setting. Documented values are auto, terminal_bell, iterm2, iterm2_with_bell, kitty, ghostty, and notifications_disabled; the default is auto. The key also reads a value left in ~/.claude.json by older versions. |
| setting_copy_full_response | copyFullResponse: /copy skips the picker and copies the full response every time | official-doc-derived | Official settings reference: copyFullResponse makes /copy copy the full response every time without showing the picker. Selecting Always copy full response in that picker sets the key to true; false shows the picker when the response contains code blocks or blockquotes. This is a global config key in ~/.claude.json, and Claude Code ignores the key in settings.json. |
| setting_external_editor_context | externalEditorContext: previous response as commented context in the Ctrl+G external editor buffer | official-doc-derived | Official settings reference: with externalEditorContext on, Ctrl+G opens the prompt in the external editor and the buffer starts with Claude's previous response as # comment lines, which Claude Code strips when saving. false opens the external editor with only the prompt. The buffer keeps the last 50 lines of the response and marks the cut with the earlier-output-truncated comment. The key is a global config setting ignored in settings.json. |
| setting_left_arrow_opens_agents | leftArrowOpensAgents: empty-prompt arrow shortcut backgrounds the session and opens agent view | official-doc-derived | Official settings reference: leftArrowOpensAgents controls pressing ← on an empty prompt to background the session and open agent view. true backgrounds a terminal-started session and opens agent view; false turns the shortcut off. In a session attached from agent view, ← on an empty prompt still detaches even when the key is false. The default is true, and this global config key is ignored in settings.json. |
| doc_cache_fast_mode_separate_prefix | Prompt cache invalidated by fast-mode speed toggle; standard and fast caches do not share prefix | official-doc-derived | Official prompt-caching reference: standard speed and fast mode keep separate caches; turning fast mode on or off means the next request cannot reuse the other speed cached prefix, and the first toggle in a conversation reads the current conversation uncached. Boundary: this records cache reuse behavior only, not model availability or rate-limit fallback. |
| doc_cache_mcp_server_change_tool_definition_invalidation | Prompt cache invalidation boundary for mid-session MCP server connect, disconnect, reconnect or intentional tool removal | official-doc-derived | Official prompt-caching reference: tool definitions sit in the system-prompt layer; with upfront-loaded tools, adding or intentionally removing an MCP tool definition invalidates the cache. Deferred tool search can retain the first-request tool list, and an automatic reconnect generally keeps definitions unchanged except when a reconnect request adds WaitForMcpServers. |
| doc_cache_claude_mid_session_edit_retained | Editing project-root or user CLAUDE.md mid-session keeps the cached prefix | official-doc-derived | Official prompt-caching reference: CLAUDE.md files are read at session start and held in memory; a mid-session edit to project-root or user-level CLAUDE.md does not change the earlier conversation and leaves the cached prefix intact. Reloading requires /clear, /compact, or a restart; later nested or path-scoped files are on-demand loaded separately. |
| doc_cache_skill_command_invocation_retained | Invoking skills or commands injects a user message and retains the earlier cached prefix | official-doc-derived | Official prompt-caching reference: skills and commands inject their instructions as user messages at invocation point; earlier conversation contents are unchanged, so the cached prefix survives. A skill or command with an applicable model frontmatter can still be a model switch for that turn, which would start a fresh cache. |
| doc_cache_ttl_control_resolution_order | Prompt-cache TTL bucket controls resolved by force flag, environment variable, setting and subagent frontmatter order | official-doc-derived | Official prompt-caching reference: main-conversation and auxiliary request buckets each accept 5m or 1h; control precedence runs FORCE_PROMPT_CACHING_5M, bucket env var, bucket setting, subagent experimental.cacheTtl, ENABLE_PROMPT_CACHING_1H, then the bucket default. Entry records public settings/env precedence; provider-specific one-hour TTL availability remains outside this boundary. |
| setting_file_suggestion | fileSuggestion: custom command supplies @ path autocomplete instead of built-in traversal | official-doc-derived | Official settings-reference: fileSuggestion lets a user command supply @ file-path autocomplete; the built-in suggestion uses fast filesystem traversal, while large monorepos may prefer project-specific indexing such as a pre-built file index. Suggestion-gate managed-value and disable boundaries follow the official settings page. |
| setting_attribution_commit | attribution.commit: commit attribution text or empty-string hiding boundary | official-doc-derived | Official settings-reference: attribution.commit sets the attribution text added to Git commits including trailers; an empty string hides commit attribution. Default Co-Authored-By behavior and subagent commit attribution remain documented in the official reference. |
| setting_attribution_pr | attribution.pr: pull-request description attribution text or empty-string hiding boundary | official-doc-derived | Official settings-reference: attribution.pr sets attribution text added to pull-request descriptions; an empty string hides PR attribution. The default PR generator text and cloud/remote session link behavior are separate official boundaries. |
| setting_keybinding_flavor | keybindingFlavor 已废弃按键风味兼容键 | official-doc-derived | 官方 settings-reference：keybindingFlavor 自 v2.1.261 起废弃且不再生效；输入框词编辑键始终遵循 readline/Bash 约定。旧设置文件仍可读取该键以保持兼容，新配置不应依赖它。 |
| setting_prompt_suggestion_enabled | promptSuggestionEnabled 输入框灰色提示预测开关 | official-doc-derived | 官方 settings-reference：promptSuggestionEnabled 控制提示输入框中的灰色预测建议；false 隐藏建议。CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION 环境变量可对单会话覆盖该键。 |
| setting_respond_to_bash_commands | respondToBashCommands Shell 命令输出是否触发回复 | official-doc-derived | 官方 settings-reference：使用 ! 前缀运行 Shell 命令时，默认命令输出进入对话并由 Claude 回复；false 仅把输出加入上下文而不回复，便于连续执行多条命令后再统一提问。 |
| setting_terminal_title_from_rename | terminalTitleFromRename 会话重命名后的终端标签标题开关 | official-doc-derived | 官方 settings-reference：默认终端标签使用对话生成标题；用 /rename 或 --name 命名会话后标签显示该名称。false 保持生成标题，会话名本身仍保留并可被 /resume 与会话选择器使用。 |
| setting_vim_insert_mode_remaps | vimInsertModeRemaps Vim 插入模式两键序列映射 | official-doc-derived | 官方 settings-reference：vimInsertModeRemaps 把 Vim 编辑器模式中的两字符插入序列映射为 Escape；每个按键序列必须是两个可打印字符，唯一支持目标为 <Esc>，其他条目被忽略。作用域为用户或托管设置，仓库不能重映射个人按键。 |
| setting_include_co_authored_by | includeCoAuthoredBy 旧版 Git/PR 署名兼容键 | official-doc-derived | 官方 settings-reference：includeCoAuthoredBy 自 v2.0.62 起被 attribution 替代；旧文件中 false 仍被读取。一旦设置 attribution.commit 或 attribution.pr，规则以 attribution 为准。 |
| setting_teammate_default_model | teammateDefaultModel 已移除队友默认模型键 | official-doc-derived | 官方 settings-reference：teammateDefaultModel 自 v2.1.234 随 /config 的 Default teammate model 行移除；当前版本设置无效。旧版用于为提示未指定模型的 Agent Teams 队友选择模型别名、完整模型 ID 或 null 跟随主模型。 |
| doc_execution_environment_local_cloud_remote | Execution environments: Local, Cloud and Remote Control | capability-derived | 官方把代码执行环境区分为本机 Local、Anthropic 管理或组织自托管 Cloud，以及浏览器控制而文件与执行留在本机的 Remote Control；同一代理循环跨环境复用，差异在执行位置与文件可达性。 |
| doc_claude_access_git_state | Project, terminal, Git state, instructions, memory and configured extensions access set | capability-derived | 在目录中启动后，Claude Code 可访问项目目录及获授权的其他位置、终端命令环境、当前 Git 状态、CLAUDE.md/AGENTS.md、Auto Memory 与已配置扩展；访问仍受权限规则和沙箱约束。 |
| doc_interrupt_and_queued_steering | Interrupt and steer: Esc cancellation versus queued correction | capability-derived | Esc 立即停止运行中的工具调用并等待下一条指令；未停止时直接输入并回车的修正消息进入队列，当前工具调用结束后在同一回合内被读取并调整下一步。 |
| doc_delegate_context_direction_not_dictated_steps | Delegation guidance: provide context and direction, do not dictate file-by-file steps | capability-derived | 官方有效协作建议是给出问题、相关位置与方向，由 Claude 决定读取哪些文件和执行哪些命令；该条目只记录使用指导，不等同于子代理委派机制。 |
| ch_remote_image_over_8000_pixels_scaled_copy_fix | Changelog fix: remote session sends scaled-down copy of PNG, JPEG or WebP over 8,000 pixels per side | capability-derived | 官方 changelog 修复：远程会话发送边长超过 8,000 像素的 PNG、JPEG、WebP 图片会失败；修复后发送缩小副本。 |
| ch_headless_mcp_auth_after_refused_call_fix | Changelog fix: headless session no longer reports MCP server needing authentication after one refused successful later call | capability-derived | 官方 changelog 修复：headless 会话在一次调用被拒绝后即把 MCP 服务器标为需要认证，即使后续调用成功；修复后认证状态按后续成功调用校正。 |
| ch_headless_mcp_transient_connect_retry_without_slowest_server | Changelog improvement: headless MCP startup retries transient remote connect failure without waiting for slowest server | capability-derived | 官方 changelog 改进：headless 模式下首个连接瞬时失败的远程 MCP 服务器会重试，不再等待连接最慢的服务器完成。 |
| ch_workflow_subagent_stalled_connection_restart_fix | Changelog fix: Workflow tool subagent restarted from original prompt after a mid-response stalled connection | capability-derived | 官方 changelog 修复：Workflow 工具派生的子代理在响应过程中连接停滞数分钟后，会从原始提示重启；修复按停滞连接后的恢复衔接处理。 |
| doc_scheduled_task_loop_md_default_prompt | loop.md customizes the bare /loop default maintenance prompt | capability-derived | A project loop.md file replaces the built-in /loop maintenance prompt for bare /loop; it supplies one default prompt and does not become a list of separate scheduled tasks, while an explicit command-line prompt overrides it. |
| doc_model_surface_coverage_available_models | availableModels allowlist coverage differs by delivery mechanism across CLI, IDE, desktop, web, mobile, cloud and SDK surfaces | capability-derived | Each surface enforces the allowlist it receives; the delivery mechanism that reaches terminal/IDE, local desktop, web/mobile/cloud, Agent SDK, non-interactive mode and Cowork differs. This documents surface propagation, not a guarantee that every policy reaches every surface. |
| doc_model_automatic_content_based_fallback | Automatic content-based fallback for classifier-flagged requests | capability-derived | Documented automatic fallback applies to content flagged by safety classifiers for the listed Fable, Opus 5.5, Sonnet 5.5 and Opus 5 model families; availability-based overloaded/unavailable-model fallback is a separate fallbackModel chain topic. |
| doc_model_effort_subagents_teammates_inheritance | Subagent and teammate effort level follows explicit setting, otherwise the main conversation model level | capability-derived | When a subagent or teammate has no separate effort level configured, it runs at the level selected for the main conversation model; explicit subagent/teammate configuration takes precedence. This documents inheritance only, not model or tool access. |
| doc_model_adaptive_reasoning_fixed_thinking_budget | Adaptive reasoning chooses thinking per step; fixed thinking budgets are a separate configuration mode | capability-derived | Adaptive reasoning makes thinking optional on each step, reserving deeper thinking for steps that benefit from it. Prompt or CLAUDE.md guidance can adjust frequency, while fixed thinking budgets remain a separate budget boundary rather than the adaptive behavior itself. |

## 安全与许可边界

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| boundary_license | 许可证与商用条款边界 | boundary-or-capability-derived | 区分 CLI 专有、SDK 包装层开源、模型服务专有；商用前核对 Commercial/Consumer Terms。 |
| boundary_permission_sandbox | 权限与沙箱边界 | boundary-or-capability-derived | 权限模式、审批闸门、Bash 沙箱、文件系统与网络隔离、工作目录边界。 |
| boundary_network | 网络与外部服务边界 | boundary-or-capability-derived | 模型 API、云厂商通道、MCP Server、CI Runner 之间的网络调用与身份授权。 |
| boundary_trademark | 商标与品牌边界 | boundary-or-capability-derived | 自有产品不得命名为 Claude Code；使用官方允许的 Powered by Claude 表述。 |
| community_leak_event | 社区泄露源码事件背景（2026-03 npm source map） | unverified-community-source | 社区报道：npm source map 曾暴露未混淆 TS 源码；本体仅记录事件与公开主题，不收录内部源码文件、密钥或未公开算法；来源未经官方确认 |
| closed_attestation | 第三方客户端限制与请求校验（社区逆向观察） | unverified-community-source | 社区报道：官方对非官方客户端存在连接限制与完整性校验；本体只登记边界主题，不收录签名算法、常量、绕过方法 |
| checkpoint_limits | 检查点追踪边界：Bash/子代理/外部改动不完整还原 | capability-derived | 仅追踪当前会话文件编辑工具改动；Bash 单独改动的文件、多数子代理编辑、会话外手动改动、并发会话改动、符号/硬链接路径不被检查点回滚；检查点不能替代版本控制 |
| ci_secrets_boundary | CI 凭证保密边界（GitHub Secrets） | proprietary-all-rights-reserved | API key/OAuth token 不得提交仓库代码，一律存 GitHub Secrets 由 workflow 引用；工作流仅授予所需权限，合并前复核 Claude 改动 |
| perm_protected_paths | 受保护路径（.git / .claude 目录）写入限制 | capability-derived | bypassPermissions 模式跳过审批提示，但受保护路径仍属隔离范围；规则由客户端强制而非模型指令，CLAUDE.md 提示不能改变允许范围 |
| plugin_tier | 市场分层：官方 / 社区 / 第三方 | configuration-documentation | 官方与社区名称仅限 github.com/anthropics/ 仓库来源；其余均为第三方；插件以用户权限运行，安装前需审查信任与安全 |
| feat_gateway_allow_cidrs | 网关访问控制 allow_cidrs 与公网地址告警 | configuration-documentation | 2.1.268：网关 access_control.allow_cidrs 为空时启动告警；首个来自公网地址的请求一次性告警 |
| feat_gateway_internal_networks | gatewayInternalNetworks 托管设置放行组织公网 IPv4 段 | configuration-documentation | 2.1.268：管理员经该托管设置允许 /login 接入组织自有公网 IPv4 地址段的 Claude apps 网关 |
| feat_workload_identity_federation | 工作负载身份联邦 profile 共享 jti 复用 401 修复 | configuration-documentation | 2.1.268：共享同一 profile 的进程不再因 jti reused 在运行中途失败 401（GitHub Action 工作负载身份联邦场景） |
| feat_managed_hook_urls_default_deny | 托管 Hook URL / 环境变量 / 渠道插件不可读时默认拒绝 | configuration-documentation | 2.1.267 修复：allowedHttpHookUrls、httpHookAllowedEnvVars、allowedChannelPlugins 在不可读时准入为空集而非全部放行 |
| fix_plugin_managed_mcp_signin_description_guard | 用户插件不得改写组织托管 MCP 服务器登录工具描述守卫 | changelog-derived | 2.1.289 修复：阻止用户安装插件改写组织托管 MCP 服务器 sign-in 工具的描述；边界：托管配置与第三方插件内容隔离，修复不披露或复制任何凭证。 |
| fix_oauth_revoked_login_401_message | 已撤销 claude.ai 登录返回 OAuth 令牌撤销而非通用 401 提示 | changelog-derived | 2.1.289 修复：被撤销的 claude.ai 登录不再显示通用 API Error: 401；非交互 -p 模式错误以 Failed to authenticate 开头并指明 OAuth token revoked。边界：改善认证失败诊断，不绕过令牌校验或恢复已撤销会话。 |
| fix_skip_auth_custom_authorization_header | 跳过鉴权可用性检查保持自定义 Authorization 头部一致 | changelog-derived | changelog 修复：Bedrock、Vertex、Mantle 等第三方提供商在跳过鉴权的可用性检查中，不再因 ANTHROPIC_CUSTOM_HEADERS 重复设置 Authorization 而发送与真实请求不同的头部。边界：属于请求头部一致性与鉴权边界事实，不收录凭证值、令牌格式或认证算法。 |
| fix_mcp_tool_proto_permission_ceiling | __proto__ 命名 MCP 工具：组织级每工具权限上限不再被静默丢弃 | changelog-derived | 修复名为 __proto__ 的 MCP 工具导致组织托管的每工具权限上限被静默丢弃的问题；该边界作用于 MCP 工具规则与托管权限策略。 |
| fix_managed_settings_unreadable_start_warning | 托管设置文件不可读时告警并启动边界 | proprietary-all-rights-reserved | 操作系统拒绝读取托管设置文件时，启动告警并跳过该文件策略；其他读取错误或不可解析文件仍会阻断每个会话。 |
| fix_mcp_connector_oauth_registration | MCP OAuth 客户端注册并发与同意边界修复 | open-standard-reference | 修复 MCP OAuth 客户端注册：拒绝同意不再强制重新注册；不混用其他 redirect URI 的注册；并发写入不删除有效注册或保留错配注册。 |
| fix_plugin_org_managed_mcp_signin_tools | 用户插件改写组织托管 MCP 登录工具描述边界 | proprietary-all-rights-reserved | 用户安装的插件不得改写组织托管 MCP 服务器登录工具的描述；该边界限制插件对托管 MCP 工具元数据的修改。 |
| fix_plugin_preapproved_tools_managed_rule_boundary | 托管 allowManagedPermissionRulesOnly 下插件预批准工具边界 | proprietary-all-rights-reserved | 托管 allowManagedPermissionRulesOnly 时，市场、claude.ai 和 npm 插件不得经 allowed-tools 自行预批准工具；仅官方 Anthropic 来源或托管设置担保来源保留预批准。 |
| fix_gateway_missing_available_models_policy | 应用网关 availableModels 空或遗漏启动模型告警边界 | proprietary-all-rights-reserved | 托管策略 availableModels 为空，或未包含 Claude Code 启动模型且未设置 model/enforceAvailableModels 时，网关启动给出警告。 |
| fix_mcp_add_managed_plugin_only_refusal | 托管仅插件 MCP 策略下 claude mcp add 拒绝规则 | proprietary-all-rights-reserved | 托管设置将 MCP 服务器限制为插件来源时，claude mcp add 不再报成功；它拒绝保存并说明应改用插件注册路径。 |
| fix_external_rules_symlink_approval | 外部符号链接规则目录的导入审批边界 | proprietary-all-rights-reserved | `.claude/rules` 外部符号链接规则与外部 `.claude` 目录符号链接需经过外部导入审批；未审批不得静默跳过加载。 |
| fix_user_plugin_rewrite_managed_mcp_signin_desc | 用户插件改写组织托管 MCP 登录工具描述边界修复 | official-public-changelog | 防止用户插件改写组织托管 MCP 服务器登录工具的描述；托管 MCP 元数据受组织策略保护。 |
| fix_mcp_error_credential_value_bearer_basic | MCP 错误信息不泄露 Bearer/Basic 凭证值 | official-public-changelog | MCP 错误信息中 Bearer 或 Basic 前缀后的凭证值不再被显示；错误通道保持凭证脱敏。 |
| fix_percent_encoded_bearer_token_partial_mask | 百分号编码 Bearer 令牌部分掩码修复 | official-public-changelog | 百分号编码 Bearer 令牌在错误与日志中不再只被部分掩码；编码形式同样纳入脱敏规则。 |
| fix_secret_zero_width_space_key_redaction | 键名含不可见字符的密钥日志转录泄露修复 | official-public-changelog | 键名含零宽空格等不可见字符的密钥在日志和转录中不再泄露；密钥脱敏按规范化键名处理。 |
| fix_url_password_punctuation_redaction | URL 密码标点/括号/方括号主机泄露修复 | official-public-changelog | URL 密码含标点、括号、引号、第二 @ 或方括号主机时，不再部分泄露密码；URL 凭据完整脱敏。 |
| fix_remote_control_policy_disconnect_notice | Remote Control 策略关闭后会话断开提示修复 | official-public-changelog | 组织策略关闭 Remote Control 后，相关会话断开并给出提示；策略关闭覆盖已建立连接。 |
| fix_ssh_passphrase_new_host_prompt_worktree_teleport | worktree/teleport SSH 口令新主机提示快速失败 | official-public-changelog | worktree 与 /teleport 抓取中的 SSH 口令或新主机提示不再抢占终端；缺少交互时快速失败，不等待人工输入。 |
| team_no_nested_teams_boundary | 团队层级边界：仅主会话可派生队友，禁止嵌套团队 | official-public-document-entry | 一个会话只对应一个团队，团队不可跨会话共享；队友不能嵌套派生团队；Lead 固定为主会话，不能转交领导权。 |
| checkpoint_symlink_hardlink_skip | 检查点还原跳过符号链接与硬链接路径 | official-public-document-entry | /rewind 还原代码或代码与对话时，跳过符号链接和硬链接跟踪路径；被跳过文件保留当前内容，需通过反向编辑或版本控制处理。 |
| checkpoint_version_control_boundary | 检查点是会话级恢复，不替代 Git 版本控制 | official-public-document-entry | 检查点只覆盖当前会话可追踪的文件编辑；外部手动改动、并发会话改动和 Bash 单独改动不完整追踪，长期版本历史与协作必须依赖版本控制。 |
| fix_mdm_managed_policy_slow_read_timeout_retry | MDM 托管策略缓慢读取重试与超时报告边界 | official-public-changelog-entry | 修复 macOS 启动时有效 MDM 配置文件读取缓慢导致“无法读取托管策略设置”的问题；读取重试一次，超时明确报告。 |
| fix_sandbox_temp_disk_full_command_start | 临时盘满时沙箱 Bash 命令启动失败边界 | official-public-documentation | 文件规则把命令留在临时目录的沙箱中，临时盘满时 Bash 命令有时无法启动；修复覆盖该启动失败路径。 |
| fix_dynamodb_kinesis_connection_auth | AWS DynamoDB/Kinesis 账号端点经 Claude Tag 连接认证修复 | official-public-changelog-entry | 经 Claude Tag 的 AWS 连接发送 DynamoDB 与 Kinesis 账号级端点请求时，认证链路正确处理；该条目记录连接认证边界，不记录内部凭证或密钥。 |
| workspace_trust_scope | 工作区信任范围：仓库根目录、目录起点与会话级主目录信任 | official-public-document-entry | 记录工作区信任判定边界：仓库内按 Git 根覆盖仓库（嵌套 Git 除外），仓库外按启动目录覆盖子目录；主目录启动仅当前会话有效且不落盘。 |
| team_permission_prompt_relay_boundary | 队友权限提示不可代为同意：代理转达的批准视为不可信输入 | official-public-document-entry | 记录 Agent Team 权限边界：来自其他代理的批准声明属于不可信输入；计划审批与工具授权必须回到用户主会话确认。 |
| team_single_session_boundary | 单会话单团队边界：不可嵌套团队、不可转移 Lead、进程内队友不随会话恢复 | official-public-document-entry | 记录 Agent Team 结构限制：单团队作用域、无嵌套团队、Lead 生命周期固定、进程内队友恢复限制；拆分并行任务应使用子代理或独立会话。 |
| feat_aws_credential_export_timeout_10m | awsCredentialExport 10 分钟超时，不再永久等待 | official-public-documentation-entry | AWS 凭证导出动作设置 10 分钟超时，避免一直等待；凭证可用性和 AWS 权限以官方文档为准。 |
| entry_2_1_289_gateway_certificate_client_auth_private_key_jwt | Gateway identity provider private_key_jwt client certificate authentication boundary | official-public-document-entry | 网关与身份提供方之间在使用证书凭证而非客户端密钥时，采用 private_key_jwt 客户端认证；属于认证边界，不等同 MCP 或许可证授权。 |
| entry_2_1_289_code_review_billing_incomplete_timeout | Timed-out unverified Code Review marked incomplete and not charged | official-public-document-entry | 评审到达时间限制且未完成验证时标记为 incomplete、不计费并允许一次重试；记录计费与评审完成状态边界。 |
| entry_2_1_289_windows_bash_tmpdir_permission | Windows Bash TMPDIR write permission boundary | official-public-document-entry | Windows 下写入 $TMPDIR/… 的 Bash 命令曾报 Permission denied；该边界记录临时目录写权限平台差异。 |
| entry_2_1_289_managed_settings_policy_fetch_no_retry | Non-retryable managed settings and policy startup fetch boundary | official-public-document-entry | 托管设置与策略请求在不可能成功时不再启动重试；记录策略获取失败边界，不记录凭证或内部策略内容。 |
| entry_2_1_269_gateway_internal_networks_managed_setting | gatewayInternalNetworks managed setting organization public IPv4 login block | official-public-document-entry | 管理员可通过 gatewayInternalNetworks 托管设置允许组织自有公共 IPv4 网段访问 Claude apps 网关 /login；属于网络访问边界。 |
| doc_pr_steward_security_boundary | PR Steward 不批准、不合并 PR 的权限边界 | official-public-documentation-entry | PR Steward 可在受关注 PR 上推送提交并回复评论；审批与合并必须由 GitHub 分支保护、人工审批和组织规则控制，不能由 Steward 代理代替完成。 |
| doc_monitor_websocket_host_deny_boundary | Monitor WebSocket 私有/链路本地/云元数据地址与被拒主机访问边界 | official-public-documentation-entry | WebSocket 监听拒绝指向私有、链路本地或云元数据地址的 URL，包括本机解析到这些地址的主机名；代理后的地址由代理侧阻断，Claude Code 不检查代理解析结果；被拒绝域名还包括 `sandbox.network.deniedDomains` 及托管策略主机范围。 |
| sdk_third_party_login_terms_boundary | Agent SDK 第三方 claude.ai 登录与商用条款边界 | official-document-derived-entry | 未经预先批准，第三方开发者不得在其产品（含 Agent SDK 构建的代理）中提供 claude.ai 登录或速率限制；应使用 Quickstart 的 API key 认证；SDK 受 Anthropic Commercial Terms 约束，特定组件另有 LICENSE 时以组件许可证为准。 |
| sdk_third_party_claude_login_terms_boundary | Agent SDK 第三方产品不得默认提供 claude.ai 登录或速率限制条款 | official-public-documentation-entry | 官方 Agent SDK 概览：除非先前获批，第三方开发者不得在自己产品（包括基于 Claude Agent SDK 构建的代理）中提供 claude.ai 登录或速率限制；应使用 Quickstart 描述的 API key 认证方式。该条目记录商用条款边界，不记录未公开认证实现。 |
| sdk_claude_branding_allowed_terms | Agent SDK 集成方 Claude 品牌用语允许范围与禁用 Claude Code 标识 | official-public-documentation-entry | 官方 Agent SDK 品牌指南：下拉菜单优先用 Claude Agent；菜单已标 Agents 时可用 Claude；可使用 {YourAgentName} Powered by Claude。禁止使用 Claude Code、Claude Code Agent，以及模仿 Claude Code 的 ASCII 艺术或视觉元素；产品须保留自有品牌，不得呈现为 Claude Code 或 Anthropic 产品。 |
| doc_lsp_plugin_server_install_boundary | LSP 语言服务器插件与二进制安装边界 | official-public-documentation | LSP 工具从插件读取语言服务器配置；服务器二进制由使用者自行安装；云端会话不启动插件语言服务器，无法启动服务器的 LSP 调用返回错误。 |
| doc_perm_bash_rule_command_text_not_program_boundary | Bash 规则只匹配生成命令文本，不构成程序级安全边界 | official-public-documentation-entry | 同一程序用绝对路径、shell -c 或 git -C 等不同形式调用时，文本规则不会自动覆盖；跨形式的文件系统与网络强制需依赖沙箱，PreToolUse Hook 可检查完整命令文本。 |
| doc_tool_memory_limit_linux_wsl | Linux/WSL 工具命令内存上限 cgroup 与共享配额边界 | official-public-documentation-entry | CLAUDE_CODE_TOOL_MEMORY_LIMIT 限制 Bash、PowerShell、Monitor 命令内存；同一会话这些命令计入同一配额，不按进程单独计；通过 cgroup 生效，设置失败则无限制；首次开启/关闭后需重启会话生效，内核杀进程结果不点名配额。 |
| doc_mcp_proxy_auth_header_boundary | MCP OAuth behind authenticating proxy: required header and Authorization separation | proprietary-all-rights-reserved | 当 MCP Server 位于检查自定义头的代理或网关之后，缺少代理头会导致 OAuth 登录失败；Claude Code 区分静态 `headers` 凭证、helper 输出凭证与 OAuth 流程，不把三者自动互相回退。 |
| doc_cloud_session_settings_application | 云端会话项目线程设置应用边界 | proprietary-all-rights-reserved | 云端会话运行在仓库新鲜克隆的云环境中，设置可达来源改变；项目线程不等同本地项目设置文件自动继承，权限规则、Hook 与环境变量需按云端会话边界核对。 |
| doc_network_egress_default_deny | 自托管部署默认拒绝出站网络访问 | official-public-documentation-entry | 官方部署文档：加固后的自托管环境采用 default-deny egress，只放行显式允许的域名、代理或服务；未列入规则的外部连接不能假设可访问。 |
| doc_network_proxy_authorization_source | 出站代理授权来源：命令或文件，禁止持久化明文凭证 | official-public-documentation-entry | 官方部署文档：Runner 通过 proxy-authorization-command 或 proxy-authorization-file 获取代理授权；凭证由部署环境提供，条目只记录授权来源边界，不收录令牌值。 |
| tool_monitor_ws_binary_frame_boundary | Monitor WebSocket：二进制帧不透传，仅占位提示 | capability-derived | WebSocket 文本消息逐行成为事件；二进制消息不透传，Claude 收到类似 [binary frame, 512 bytes] 的占位行；超过 1 MiB 的消息结束监控，socket 关闭时监控结束并收到关闭码。 |
| doc_non_utf8_edit_write_encoding_guard | Non-UTF-8 Edit/Write encoding refusal and U+FFFD guard | proprietary-all-rights-reserved | Edit/NotebookEdit 拒绝非 UTF-8 文件（UTF-16 BOM 除外）；Write 可替换文件但新内容不得含 U+FFFD；保留原编码需走 Shell 命令。 |
| doc_computer_use_hidden_apps | 工作期间隐藏应用边界（Apps are hidden while Claude works） | official-public-docs-derived | computer use 操作期间其他应用界面被隐藏，以减少无关屏幕内容进入代理可见范围。 |
| doc_local_app_data_cleanup | 本地应用数据清理边界（Local application data cleanup） | official-public-docs-derived | 官方目录文档区分自动清理、保留至删除和明文存储的数据；清理边界约束 transcript、凭据、后台状态与记忆目录的保留策略。 |
| fix_sandbox_excluded_commands_each_part_must_match | sandbox.excludedCommands 复合 Bash 命令必须每一部分匹配才能整体豁免 | changelog-derived | sandbox.excludedCommands 的 glob 原先可能让整个复合 Bash 命令在仅一部分匹配时退出沙箱；修复后复合命令的每个部分都必须匹配才能豁免。 |
| doc_legal_hipaa_baa_configuration | HIPAA 配置：BAA 覆盖的 Claude Code CLI / Desktop Code 本地模式边界 | official-doc-derived | 组织与 Anthropic 签署 BAA 且启用 HIPAA 后，Claude Code CLI 或 Claude Desktop Code 标签页在本地模式下适用 HIPAA 配置；云会话、Remote Control、移动端及第三方云提供商或网关路由不在该覆盖范围内。 |
| doc_legal_zdr_organization_configuration | Zero Data Retention (ZDR) 组织级配置覆盖边界 | official-doc-derived | 为相关组织启用 ZDR 的 Claude Code 会话适用零数据保留配置；ZDR 并非对所有组织开放，覆盖范围与未覆盖路由需按官方实施指南逐项核对。 |
| doc_legal_authentication_oauth_api_key_purpose | OAuth 令牌与 API Key 认证用途区分边界 | official-doc-derived | Claude Code 通过 OAuth 令牌或 API Key 向 Anthropic 服务器认证；OAuth 面向 Free、Pro、Max、Ultra、Team、Enterprise 订阅购买者及普通原生应用使用，API Key 用于另一类凭证用途，二者不得混同。 |
| chan_inbound_sender_gate | 频道入站发送者白名单门禁（sender allowlist gate） | configuration-documentation | 未门禁的频道是提示注入入口；频道应在发出通知前按发送者身份而非房间身份校验白名单，阻止外部端点把文本直接注入会话。 |
| doc_remote_trusted_devices | Remote Control Trusted Devices 受信设备登记边界 | official-public-docs-derived | Remote Control 的 Trusted Devices 机制管理已登记设备；团队或组织可启用该策略，成员可见范围与设备登记管理按官方文档边界执行。 |
| doc_sdk_secure_deployment | Agent SDK Securely deploying AI agents 部署安全边界 | official-public-docs-derived | 官方 Agent SDK Deployment 分组下的安全部署条目：面向生产 AI 代理应用的部署安全约束；权限、Hook、会话与工具边界仍需在宿主应用内按 SDK 能力配置。 |
| doc_mod_interrupt_queue_drop_boundary | Mod post-interruption queued prompt/command drop boundary | mixed-source-verify-license | Esc 或 Stop 中断运行回合后，新会话工作在下次用户输入前被拒绝；排队中的 prompt 返回 drop 原因，排队命令被拒绝并报错；例外接口按版本规则处理。 |
| doc_checkpoint_symlink_hardlink_skipped_on_restore | 检查点恢复：符号链接与硬链接路径跳过 | official-public-docs-derived | 官方 checkpointing 文档：/rewind 恢复代码时，检查点跳过符号链接或硬链接路径，并显示跳过文件数警告；这些文件保留当前内容。边界：链接目标本身的外部改动不受检查点管理。 |
| doc_checkpoint_not_replacement_for_version_control | 检查点不是版本控制替代品 | official-public-docs-derived | 官方 checkpointing 文档：检查点面向会话内快速恢复；永久版本历史、协作、提交、分支与长期历史仍应使用 Git 等版本控制。条目区分会话恢复状态与仓库版本历史。 |
| entry_2_1_328_deferred_tool_resume_disable_env | CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME：阻止宿主恢复 Hook 延迟的工具调用 | official-document-derived-entry | 该环境变量允许宿主停止 claude -p --resume 与 --continue 继续执行被 Hook 延迟的工具调用；用于控制恢复会话中挂起工具动作的续跑边界。 |
| doc_hook_disable_all_hooks_managed_hierarchy | disableAllHooks 与托管 Hook 层级：用户设置不能关闭组织托管 Hook | official-public-docs-derived | disableAllHooks 开关受托管设置层级约束；非托管用户设置不能禁用组织策略下发的托管 Hook。该边界区分个人 Hook 关闭权限与组织策略强制 Hook。 |
| doc_mcp_remove_server_local_oauth_boundary | MCP remove deletes local OAuth tokens and client registration; server-side revocation is separate | official-public-documentation-entry | Removing a remote server deletes locally stored OAuth tokens and client registration, but does not revoke tokens at the issuing authorization server. Server-side revocation requires logout before remove when supported. |
| doc_sdk_session_store_mirror_best_effort | SessionStore mirror append retry, timeout and mirror_error failure boundary | official-doc-derived | Official session-storage reference: rejected append batches retry up to two more times, three attempts total; timeouts are not retried because the original call may still land. Failed batches are logged as mirror_error and dropped without stopping the query; adapter implementations should dedupe by entry uuid. |
| doc_sdk_session_store_adapter_retention_boundary | SessionStore retention is adapter-managed; SDK does not delete external transcripts | official-doc-derived | Official session-storage reference: the SDK never deletes records from an external store on its own; expiry, lifecycle, access controls and compliance retention belong to the adapter/backend. Local transcripts under CLAUDE_CONFIG_DIR are independently swept by cleanupPeriodDays. |
| entry_2_1_332_selfhosted_oauth_prefix_oat02 | Self-hosted runner OAuth token accepts oat02- prefix alongside oat01- | official-doc-derived | Changelog 2.1.332: CLAUDE_CODE_OAUTH_TOKEN may now use a prefix ending oat02- in addition to oat01-; proxy rules and log scrubbers matching oat01- should be updated and the full value masked. Entry records public token-format boundary only, not token contents or validation internals. |
| doc_setting_disable_agent_view | `disableAgentView`: background agents and agent-view availability boundary | official-public-docs-derived | Official settings reference: disabling this key turns off `claude agents`, `--bg`, `/background`, and the on-demand supervisor; managed settings can enforce it organization-wide. The environment variable and setting cannot re-enable each other after either disables the view. |
| doc_setting_worktree_background_isolation | `worktree.bgIsolation`: background session worktree or direct working-copy edit mode | official-public-docs-derived | Official worktree settings: `worktree` blocks Edit and Write in the main checkout until a background session calls EnterWorktree; `none` lets background jobs edit the working copy directly. A session moved to the background with `←` or `/background` edits in place regardless of this key. |
| doc_sandbox_filesystem_isolation | Sandbox filesystem isolation: write/read paths and per-user temp directory | official-public-docs-derived | Official sandboxing docs: sandboxed Bash/PowerShell/Monitor commands write to the working directory, added directories, and the per-user temp directory; default reads are broad except denied paths, while permissions.blockReadsOutsideWorkingDirectories narrows reads. filesystem.disabled turns the filesystem layer off but network isolation can remain. |
| doc_sandbox_protected_paths | Sandbox protected paths: settings, hooks, MCP config, Git metadata and credential store | official-public-docs-derived | Official sandboxing docs: within writable directories, the sandbox denies writes to loaded configuration/code paths such as .claude settings/skills/agents/commands/hooks, .mcp.json, workflows, scheduled tasks, shell startup files, .git hooks/config, bare-repository HEAD/objects/refs, and ~/.claude credential store. Permission rules protect before execution; this list applies to a running command. |
| doc_sandbox_network_isolation | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | official-public-docs-derived | Official sandboxing docs: sandboxed commands have no direct network route; Linux/WSL2 use a separate network namespace and macOS Seatbelt allows only the local sandbox proxy. The proxy checks requested hosts against allowed and denied domains; tools that ignore proxy variables, UDP/QUIC/HTTP3, and ICMP such as ping cannot leave the sandbox. |
| doc_sandbox_os_enforcement | Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | official-public-docs-derived | Official sandboxing docs: enforcement uses operating-system security primitives: macOS Seatbelt; Linux and WSL2 bubblewrap. The same boundary applies to Bash, PowerShell, Monitor commands and child processes; it complements permission rules rather than replacing them. |
| doc_sandbox_mask_credentials | Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | official-public-docs-derived | Official sandboxing docs: mask entries expose a per-session sentinel to the command; the sandbox proxy substitutes the real credential on approved outbound requests. Masking requires TLS termination, an allowed destination/injectHosts, and trusted user/managed/--settings scope; deny takes precedence over mask, and file masking behavior differs on macOS versus Linux/WSL2. |
| doc_env_subprocess_scrub | CLAUDE_CODE_SUBPROCESS_ENV_SCRUB: credential removal, retained GitHub tokens/proxy settings and Linux PID namespace | official-public-docs-derived | Official env-vars docs: the scrub removes recognized credential variables/values from Bash, hook and stdio MCP subprocess environments to reduce prompt-injection exposure; the Claude Code process retains credentials for its own API calls. It removes ANTHROPIC_API_KEY/AWS secret, name-shaped secrets such as NPM_TOKEN/DB_PASSWORD, and password-shaped DATABASE_URL; retains GitHub tokens and HTTP(S)_PROXY settings. On Linux it also runs Bash subprocesses in an isolated PID namespace so /proc cannot read host process environments. |
| entry_2_1_332_env_empty_string_unset_boundary | Settings env empty string treated as unset; subprocess still inherits empty value | official-document-derived-entry | Env-vars documentation: an empty settings-file env value is treated as unset for provider selection; subprocesses still inherit the empty value. Distinguishes selection-time unset semantics from process-environment inheritance. |
| entry_env_settings_absolute_path_shorthand_boundary | Settings env values copied as written; shell shorthand remains literal, paths need absolute form | official-document-derived-entry | Env-vars documentation: settings-file env values are copied into the process environment as written and are not shell-processed; shorthand such as ~ or $HOME stays typed, so path variables must use an absolute path. |
| doc_voice_dictation_audio_server_transcription_boundary | Voice dictation audio streams to Anthropic servers for transcription; audio is not processed locally | official-document-derived-entry | Official voice dictation documentation: recorded audio is streamed to Anthropic servers for transcription and is not processed locally. Eligibility also depends on a Claude.ai account and supported local session/platform conditions; this entry records the public data-handling boundary only and excludes any speech model or internal recognition implementation. |
| doc_perm_workspace_trust_home_session_only_no_disk | 主目录启动的工作区信任仅当前会话有效且不落盘 | official-document-derived-entry | 工作区信任范围：仓库内按 Git 根覆盖仓库（嵌套 Git 除外），仓库外按启动目录覆盖子目录；从主目录启动时信任只保持当前会话，不写入磁盘。非交互 `-p` 与 SDK 会话不弹信任对话框。 |
| glossary_project_trust | Project trust: directory approval before repository configuration loads | official-doc-derived | Official glossary: a directory is accepted before Claude Code loads its configuration; acceptance is saved per project directory except the home directory, where trust lasts only the current session. Untrusted project allow rules and marketplaces are withheld. |
| glossary_prompt_injection | Prompt injection: hostile instructions embedded in files, web pages or tool results | official-doc-derived | Official glossary: injected instructions attempt to redirect Claude toward actions not requested by the user. Defenses documented publicly include the permission system, command-injection detection, trust verification and, in auto mode, a server-side probe/classifier over tool results. |
| glossary_sandboxing | Sandboxing: OS-level filesystem and network isolation for the Bash tool | official-doc-derived | Official glossary: commands run inside an upfront-defined boundary; sandboxing is a separate layer from permission rules. Existing sandbox records break out filesystem isolation, protected paths, network isolation, OS enforcement, credential masking, excluded commands and unavailable-fail behavior. |
| doc_workflow_deterministic_timestamps_randomness_boundary | Workflow deterministic replay: Date.now, Math.random and no-arg Date throw | official-public-docs-derived | Official workflows documentation: `Date.now()`, `Math.random()`, and a no-argument `new Date()` throw inside the workflow script so a relaunched run repeats the same `agent()` calls. Pass any required timestamp or random value through `args` instead of reading nondeterministic runtime APIs in the script. |
| doc_workflow_save_symlink_guard | Workflow save symlink guard for project and personal locations | official-public-docs-derived | Official workflows documentation: before writing a saved workflow, Claude Code checks symlinks and shows an error rather than writing through one. In the project location it refuses if `.claude`, `.claude/workflows`, or the target file is a symlink; in the personal home location it refuses only when the target file itself is a symlink, leaving a dotfiles-managed `~/.claude` directory usable. |
| doc_sdk_custom_tool_error_is_error_raw_exception | Custom tool error: caught isError result versus uncaught raw exception continuation | official-document-derived-entry | Agent SDK custom-tools documentation: the in-process MCP server catches an uncaught handler exception and returns the raw exception message as an error result; the agent loop continues. A handler that catches the failure and returns isError: true composes the message Claude reads, allowing added context. The error report determines wording, not whether the query fails. |
| doc_sdk_session_store_optional_delete_cascade | SessionStore delete: main-key cascade to subkeys and summary; omission is append-only no-op | official-document-derived-entry | Session-storage documentation: the optional delete method removes the main key, all subkeys for that session, and the summary entry so a deleted session disappears from listSessionSummaries. If delete is omitted, deletion is a no-op, which suits append-only backends; retention remains adapter-managed. |
| entry_2_1_332_retired_model_step_down_warning | Retired Foundry models stop step-downs above them; pinned retired model warns | official-changelog-derived-entry | Changelog 2.1.332: Microsoft Foundry treats Claude Sonnet 4, Opus 4 and Opus 4.1 as retired, so model step-downs stop above those versions and a pin to a retired model warns. The entry records retirement status and selection boundary; it does not expose deployment credentials or internal model identifiers beyond public release names. |
| env_workload_identity_federation | Workload Identity Federation 联邦身份环境变量 | proprietary-all-rights-reserved | ANTHROPIC_FEDERATION_RULE_ID 与 ANTHROPIC_ORGANIZATION_ID 配对用于 Workload Identity Federation；ANTHROPIC_WORKSPACE_ID 在联邦规则覆盖多个工作区时指定目标工作区。 |
| setting_sandbox_enabled | sandbox.enabled Bash 命令沙箱总开关 | official-public-docs-derived | 开启后 Claude Code 对 Bash 命令执行沙箱隔离；/sandbox 面板选择模式时会把该键写入项目本地设置，用户级设置可覆盖所有项目。 |
| setting_sandbox_auto_allow_bash | sandbox.autoAllowBashIfSandboxed 沙箱内 Bash 免提示 | official-public-docs-derived | 沙箱内 Bash 命令可跳过权限提示；无法在沙箱内运行的命令仍走常规权限流，deny 规则与内容范围 ask 规则继续适用。 |
| setting_sandbox_allow_unsandboxed_retry | sandbox.allowUnsandboxedCommands 沙箱外重试开关 | official-public-docs-derived | 为 true 时被沙箱阻断的命令可携带 dangerouslyDisableSandbox 参数在沙箱外重试；false 时忽略该参数，形成严格沙箱模式。 |
| setting_sandbox_fs_allow_write | sandbox.filesystem.allowWrite 沙箱允许写路径 | official-public-docs-derived | 在工作目录、用户临时目录与已添加目录之外，追加沙箱命令可写路径，用于构建工具或 kubectl 等子进程写项目外位置。 |
| setting_sandbox_fs_deny_write | sandbox.filesystem.denyWrite 沙箱禁止写路径 | official-public-docs-derived | 阻断沙箱命令对指定路径的写入，包括可写目录内部的路径；常用于保护系统配置或安装二进制位置。 |
| setting_sandbox_fs_deny_read | sandbox.filesystem.denyRead 沙箱禁止读路径 | official-public-docs-derived | 阻断沙箱命令读取默认读取策略可能暴露的指定路径；凭据类文件且需要经代理使用时应优先查看 sandbox.credentials 边界。 |
| setting_sandbox_fs_allow_read | sandbox.filesystem.allowRead 受限区域内允许读路径 | official-public-docs-derived | 在 denyRead 阻断的区域内重新开放特定路径读取，用于构建仅限工作区的读取访问；精确或通配 denyRead 仍优先于更宽 allowRead。 |
| setting_sandbox_fs_disabled | sandbox.filesystem.disabled 仅保留网络隔离的文件系统豁免 | official-public-docs-derived | 开启后跳过文件系统隔离、保留网络隔离；沙箱命令可 unrestricted 读写主机文件系统，出站网络仍受允许域约束。 |
| setting_sandbox_network_strict_allowlist | sandbox.network.strictAllowlist 网络严格白名单 | official-public-docs-derived | 白名单之外主机直接拒绝，而不是按权限模式提示；白名单由 allowedDomains 与 WebFetch domain allow 规则组成，托管模式下仅采用托管条目。 |
| setting_sandbox_network_allowed_domains | sandbox.network.allowedDomains 预允许出站域名 | official-public-docs-derived | 预允许沙箱命令出站访问的域名、通配符、IP 字面量与可选端口后缀；未配置时新主机由权限模式决定。 |
| setting_sandbox_network_denied_domains | sandbox.network.deniedDomains 阻断出站域名 | official-public-docs-derived | 使用与 allowedDomains 相同的通配符、端口和 IPv6 语法阻断域名；即使同时匹配允许条目，被拒绝域名仍保持阻断。 |
| setting_sandbox_ignore_violations | sandbox.ignoreViolations: suppress expected denied-path violation reports without removing the block | official-document-derived-entry | Official settings-reference: ignoreViolations maps command substrings to violation substrings, usually paths, so expected probes such as a tool checking /etc/hosts do not appear as violations. The sandbox still blocks the access; only the report is suppressed. Project and local settings have limits under an admin-required sandbox. |
| setting_sandbox_weaker_nested_sandbox | sandbox.enableWeakerNestedSandbox: reuse container /proc instead of mounting a fresh one | official-document-derived-entry | Official settings-reference: inside an unprivileged Docker container, bubblewrap cannot mount a fresh /proc. enableWeakerNestedSandbox=true bind-mounts the container's existing /proc, exposing process information a fresh mount would hide. The official boundary states this reduces security and should be used only when the outer container already provides isolation; Linux and WSL2 only. |
| setting_sandbox_weaker_network_isolation | sandbox.enableWeakerNetworkIsolation: macOS trustd access for Go CLI TLS verification behind a MITM proxy | official-document-derived-entry | Official settings-reference: enableWeakerNetworkIsolation lets macOS sandboxed commands reach com.apple.trustd.agent so Go tools such as gh, gcloud and terraform can verify TLS when network.httpProxyPort is used with a MITM proxy and custom CA. The documentation states this opens a potential data-exfiltration path through the trust service; without a MITM proxy, excludedCommands is the recommended alternative. |
| setting_sandbox_allow_apple_events | sandbox.allowAppleEvents: permit macOS Apple Events from sandboxed commands | official-document-derived-entry | Official settings-reference: allowAppleEvents lets open, osascript and URL-opening tools send Apple Events on macOS; without it they fail with error -600. The documentation states this removes code-execution isolation: sandboxed commands can launch other unsandboxed applications and send AppleScript to running apps, subject to macOS TCC automation consent. Use excludedCommands for a single trusted tool when isolation must be kept. |
| setting_sandbox_allow_nested_user_namespaces | sandbox.allowNestedUserNamespaces: permit Linux/WSL2 user-namespace creation with explicit loss of boundary reliance | official-document-derived-entry | Official settings-reference: allowNestedUserNamespaces lets Chromium/Electron sandboxes, nested bubblewrap and unshare create namespaces on Linux and WSL2. Enabling it turns off a security boundary: sandboxed code can end up outside the sandbox, and protected paths or credential-files entries must not be relied on to stop a malicious command. Project/local true values are ignored; a subprocess env-scrub setting also ignores true from every source. |
| setting_sandbox_credentials_plaintext_inject | sandbox.credentials.allowPlaintextInject: allow masked-credential injection on plain HTTP | official-document-derived-entry | Official settings-reference: allowPlaintextInject permits mask substitution on plain HTTP as well as TLS-terminated HTTPS. On plain HTTP the upstream identity is unverified and the credential travels in cleartext, so the official guidance leaves it off outside trusted test networks. The setting honors only user, managed and --settings sources for mask behavior. |
| setting_sandbox_credentials_aws_pairs | sandbox.credentials.awsPairs: group custom-named masked variables into one AWS SigV4 credential | official-document-derived-entry | Official settings-reference: awsPairs links accessKeyIdVar, secretAccessKeyVar and optional sessionTokenVar entries for non-standard AWS variable names; the conventional AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY and AWS_SESSION_TOKEN trio pairs automatically. Each named variable must be a whole-value mask envVars entry without extract or decode, and fills one slot across all pairs. The proxy re-signs only on hosts named in the access key entry's injectHosts. |
| setting_sandbox_credentials_sigv4 | sandbox.credentials.sigv4: deny or passthrough policy for non-resignable AWS request forms | official-document-derived-entry | Official settings-reference: sigv4 chooses what the proxy does with streaming aws-chunked uploads, presigned URLs and SigV4A asymmetric signatures that it cannot re-sign. Each form can be deny, which fails the request, or passthrough, which forwards the request signed with the masked placeholder so AWS rejects it. This applies only to requests signed with a masked pair's placeholder access key ID; unset defaults to deny for every form. |
| setting_sandbox_network_all_unix_sockets | sandbox.network.allowAllUnixSockets: allow every sandboxed Unix/VM socket connection | official-document-derived-entry | Official settings-reference: allowAllUnixSockets=true permits sandboxed commands to connect to every Unix socket; on Linux and WSL2 it also permits AF_VSOCK VM sockets. The Linux/WSL2 seccomp filter otherwise blocks AF_UNIX calls when present; on macOS only paths listed in allowUnixSockets are permitted. On WSL2, true also reopens the interop socket used to launch Windows binaries such as cmd.exe and powershell.exe. |
| setting_sandbox_network_allow_local_binding | sandbox.network.allowLocalBinding: macOS sandboxed port listening and localhost connections | official-document-derived-entry | Official settings-reference: allowLocalBinding lets macOS sandboxed commands listen on network ports, for example to start a dev server, and connect to any localhost port. A command listening on a non-loopback address can accept connections from other machines. The key has no effect on Linux and WSL2, where each sandboxed command has its own loopback interface. |
| setting_sandbox_network_allow_mach_lookup | sandbox.network.allowMachLookup: list permitted macOS XPC/Mach service names | official-document-derived-entry | Official settings-reference: allowMachLookup lists additional XPC and Mach service names the macOS sandbox may look up, such as services used by the iOS Simulator or Playwright. A trailing single wildcard matches a prefix; a standalone wildcard matches every service. Listed services reachable from the sandbox are not confined by the sandbox as to what those services do for the command. |
| setting_sandbox_network_allow_managed_domains_only | sandbox.network.allowManagedDomainsOnly: lock domain allowlist to managed settings | official-document-derived-entry | Official settings-reference: when allowManagedDomainsOnly is true, the sandbox honors only allowedDomains and WebFetch(domain:...) rules from managed settings, ignores domains from user, project, local and --settings files, and blocks non-allowed domains automatically instead of prompting. Denied domains still merge from every loaded source. While true, the sandbox is admin-required and only managed settings can set a proxy port. |
| setting_sandbox_network_tls_terminate | sandbox.network.tlsTerminate: sandbox proxy TLS termination for HTTPS inspection and masked credentials | official-document-derived-entry | Official settings-reference: tlsTerminate makes the sandbox proxy terminate TLS so it can read HTTPS request contents. The feature is experimental; mask credential substitution requires it. An empty object generates an ephemeral session certificate authority, or caCertPath and caKeyPath select an own CA. A repository cannot enable it or supply a CA; among honored sources the highest-precedence value wins: managed settings, --settings, then user settings. |
| doc_cross_session_inbox_token_boundary | Cross-session inbox socket token and per-user socket ownership boundary | official-public-docs-derived | Each messaging-enabled session exports CLAUDE_CODE_MESSAGING_SOCKET and a per-session CLAUDE_CODE_MESSAGING_TOKEN. macOS/Linux restrict the socket to the OS user; native Windows requires connection authentication with a user-readable key; unsafe directories are rejected in favor of a private per-user directory. |
| entry_2_1_332_helper_command_timeout_hang | Helper command such as an API key helper running past its time limit no longer causes a rare hang | official-public-docs-derived | Official changelog fix: a rare hang occurred when a helper command, such as an API key helper, ran past its time limit. The entry records helper subprocess timeout boundary; credential values, helper script source and key material are excluded. |
| doc_sdk_structured_output_format_annotation_not_enforced | JSON Schema format keyword accepted as annotation and not enforced by the SDK validator | official-public-docs-derived | Official schema boundary: standard JSON Schema basic types, enum, const, required, nested objects and $ref definitions are supported; the format keyword such as email is accepted as an annotation and the SDK validator does not enforce it. This records validation scope, not the validator's internal schema parser. |
| doc_tool_search_catalog_size_limit | Tool search catalog maximum: 10,000 tools; default search returns up to five relevant results | official-public-docs-derived | Official tool-search limits: the tool catalog supports a maximum of 10,000 tools, and each search returns up to the five most relevant tools by default. This entry records public catalog-size and result-count boundaries, not ranking model internals. |
| doc_team_one_team_per_session_boundary | Agent Teams one-team-per-session boundary: no extra named teams and no cross-session sharing | official-public-docs-derived | Official Agent Teams limitation: a session contains exactly one team, scoped to that session. A teammate definition cannot create additional named teams, and an existing team cannot be shared across sessions. This entry records the public session scope only; internal team-state storage is not modeled. |
| doc_team_no_nested_teammates_boundary | Agent Teams no nested teammates: only the lead manages teammates and teammates cannot spawn teammates | official-public-docs-derived | Official Agent Teams architecture limitation: teammates cannot spawn their own teammates; only the lead manages the team. This prevents nested team hierarchies. The entry records the public delegation boundary and does not expose internal spawn state. |
| doc_team_lead_fixed_boundary | Agent Teams fixed lead: main session remains lead for its lifetime; no teammate promotion or leadership transfer | official-public-docs-derived | Official Agent Teams limitation: the main session is the lead for its lifetime. A teammate cannot be promoted to lead, and leadership cannot be transferred to another session. This entry records the public role-stability boundary. |
| doc_team_inprocess_subagents_foreground_boundary | In-process teammate subagents run in foreground: teammate background work cannot outlive the lead process | official-public-docs-derived | Official Agent Teams limitation: an in-process teammate's own subagents run in the foreground because a teammate's background work cannot outlive the lead process. The boundary separates in-process teammates from ordinary main-conversation background subagent defaults. |
| doc_action_oidc_id_token_write_permission | Claude Action OIDC federation requires workflow id-token: write permission | official-public-docs-derived | Official GitHub Actions documentation: Workload Identity Federation exchanges the workflow GitHub OIDC token for Claude API access through a Claude Console service account. The workflow must grant id-token: write for the federation exchange, even when a custom github_token input is passed. This entry records the documented permission boundary only. |
| doc_action_scheduled_workflow_default_branch_activity_boundary | Scheduled Action workflow runs from the default branch; public schedules stop after 60 days without repository activity | official-public-docs-derived | Official GitHub Actions scheduling boundary: GitHub runs scheduled workflows only from the default branch. In public repositories, GitHub disables the schedule after 60 days without repository activity. This entry records the documented platform availability rule for scheduled Action runs. |
| doc_artifact_compliance_activity_feed_boundary | Enterprise Artifact activity audit via Compliance API Activity Feed | official-public-docs-derived | Official Artifacts documentation: Enterprise plans can query the Compliance API Activity Feed for who published, shared or deleted an artifact; activity types containing artifact in the Activity Feed reference identify the relevant filters. This records the audit boundary, not credentials, API payloads or retained artifact contents. |
| doc_artifact_viewer_allowlist_sandbox_origin | Artifact viewer sandboxed claudeusercontent.com origin allowlist boundary | official-public-docs-derived | Official Artifacts documentation: the claude.ai viewer loads each artifact from a sandboxed *.claudeusercontent.com origin; organizations restricting outbound network access must allowlist that domain alongside claude.ai. External typefaces and viewer-side dependencies may impose additional network requirements. |
| doc_worktree_agent_git_lock_lifecycle | Agent-created git worktree lock protects the first run; sweep releases process-exited locks but never manual locks | official-public-docs-derived | Official worktree documentation: Claude Code takes git worktree lock on a worktree created for an agent so concurrent cleanup cannot remove it before resume; a backgrounded-session worktree keeps the same lock while the session runs. The sweep releases locks set for exited sessions, preventing a killed background session from leaving a permanent lock, but never releases a lock the user set manually. Cleanup may require git worktree unlock before --force removal. |
| doc_agent_view_state_storage_files | Supervisor roster, daemon log, session state.json, scratch tmp directory and CLAUDE_JOB_DIR storage boundary | official-public-docs-derived | Official agent-view documentation: session state lives under the Claude Code config directory. daemon.log records the supervisor log; daemon/roster.json lists running background sessions for reconnect after restart; jobs/<id>/state.json holds the per-session state shown in agent view; jobs/<id>/tmp is the per-session scratch directory and is removed when the session is deleted. Each session exports CLAUDE_JOB_DIR to its jobs/<id> directory. These files are not a stable external interface; programmatic readers should use claude agents --json. |
| doc_agent_view_launch_flags_carryover | MCP, settings, setting sources, add-dir, plugin dir, fallback model and session-added directories carried into background | official-public-docs-derived | Official agent-view documentation: original launch configuration flags carry through to the backgrounded session, so its MCP servers, settings and fallback model remain in effect. Carried flags include --mcp-config, --strict-mcp-config, --settings, --setting-sources, --add-dir, --plugin-dir, --fallback-model and --allow-dangerously-skip-permissions; directories added during the session with /add-dir also carry through. Keeping --allow-dangerously-skip-permissions only preserves bypassPermissions reachability; it does not grant a new permission mode, and bypass disclaimer acceptance still has to be on record. |
| setting_sandbox_fs_allow_managed_read_only | sandbox.filesystem.allowManagedReadPathsOnly: honor managed allowRead entries only | official-doc-derived | Official settings-reference: when true, only allowRead entries from managed settings reopen paths; denyRead entries still merge across every settings scope. This managed-only lock prevents developers from widening read access that an organization blocked. |
| setting_sandbox_credentials_files | sandbox.credentials.files: deny or mask credential files for sandboxed commands | official-doc-derived | Official settings-reference: each entry names a file or directory path with deny or mask. deny blocks sandboxed reads like filesystem.denyRead; mask gives Linux/WSL2 commands a sentinel copy and the proxy substitutes the real value only on requests to the entry's injectHosts, while macOS exposes the file as unreadable. Project and local settings drop mask entries. |
| setting_sandbox_credentials_env_vars | sandbox.credentials.envVars: remove or mask credential environment variables | official-doc-derived | Official settings-reference: deny removes the variable from the sandboxed command environment; mask exposes a per-session sentinel, and the sandbox proxy substitutes the real value on outbound requests to the entry's injectHosts so tools such as gh and npm can authenticate without holding the real credential. Project and local settings drop mask entries; variable names must match the documented letter, underscore, digit grammar. |
| setting_sandbox_network_allowed_unix_sockets | sandbox.network.allowUnixSockets: listed macOS Unix socket paths for sandboxed commands | official-doc-derived | Official settings-reference: this array names Unix socket paths sandboxed commands may connect to on macOS. Claude Code ignores the list on Linux and WSL2, where the seccomp filter cannot inspect socket paths; allowAllUnixSockets is the platform-wide alternative there. |
| env_api_force_idle_timeout | API_FORCE_IDLE_TIMEOUT：流式响应空闲体超时覆盖 | official-doc-derived | Override the five-minute body idle timeout that aborts a streaming model response when no bytes arrive; 0 disables it, 1 keeps it active for every provider, unset leaves the default provider-specific behavior. |
| env_process_wrapper_corporate_launcher | CLAUDE_CODE_PROCESS_WRAPPER：子进程企业启动器前缀 | official-doc-derived | Launches Claude Code-spawned processes, including the background service hosting agent-view sessions, through a corporate argv-prefix launcher. Set in user or managed settings env; project/local settings cannot set it and detached background services must inherit it. |
| env_tmpdir_internal_temp_override | CLAUDE_CODE_TMPDIR：内部临时目录覆盖与沙箱短路径边界 | official-doc-derived | Overrides the temp directory used for internal files; Claude Code appends /claude-{uid}/ on Unix or /claude/ on Windows. Sandboxed macOS/Linux Bash subprocesses receive a short fallback TMPDIR under the system default when the override path is too long. |
| doc_setting_api_key_helper_command | apiKeyHelper runs a shell command to produce rotating model-request credentials | official-doc-derived | Official settings-reference: apiKeyHelper names a command run through the system shell (/bin/sh on macOS/Linux, cmd on Windows); its output is sent as both X-Api-Key and Authorization: Bearer for model requests. It targets dynamic or rotating credentials such as short-lived vault tokens. Credential values themselves are not stored as ontology facts. |
| doc_setting_otel_headers_helper_command | otelHeadersHelper generates rotating OpenTelemetry export headers from a command | official-doc-derived | Official settings-reference: otelHeadersHelper names an executable path or shell command that supplies headers for OpenTelemetry exports, intended for backends whose tokens rotate. Claude Code runs it at startup and periodically afterward; stdout must be a JSON object of string header values. The helper is separate from the model API key helper. |
| setting_strict_plugin_only_customization | `strictPluginOnlyCustomization`: lock skills, agents, hooks and MCP servers to non-user/project sources | official-doc-derived | Official settings-reference: strictPluginOnlyCustomization blocks skills, agents, hooks and MCP servers supplied by user and project sources. The value is true to lock all surfaces, or an array naming skills, agents, hooks or mcp to lock. Any locked surface also stops loading skills-directory plugins that users keep locally; combine it with strictKnownMarketplaces to restrict install marketplaces. |
| setting_http_hook_allowed_env_vars | httpHookAllowedEnvVars lists environment variables an HTTP hook may expose | official-doc-derived | Official settings reference: an HTTP hook can place an environment variable value in a request header only when both the hook's own allowedEnvVars and this setting's merged list name it. Arrays merge across settings files; managed settings can cover organization-deployed hooks. This records the credential/header exposure boundary, not hook internals. |
| setting_http_hook_allowed_urls | allowedHttpHookUrls restricts HTTP hook target URL patterns | official-doc-derived | Official settings reference: this setting limits which URLs HTTP hooks can target. A covered hook runs only when its URL matches a wildcard pattern in the list merged across settings files; unset means no URL restriction. It constrains outbound hook destinations rather than hook script execution details. |
| setting_webfetch_skip_preflight | skipWebFetchPreflight skips the per-hostname WebFetch domain safety check | official-doc-derived | Official settings reference: the WebFetch domain safety check normally sends each requested hostname to api.anthropic.com before fetching. This Boolean skips that check in environments that block traffic to Anthropic, such as restrictive-egress Bedrock, Agent Platform, or Foundry deployments. False or unset runs the check before the first fetch to each hostname in a session, and again after a blocked or failed earlier check. |
| setting_deep_link_registration_disabled | disableDeepLinkRegistration suppresses the claude-cli:// OS protocol handler | official-doc-derived | Official settings reference: this string value stops Claude Code from registering the claude-cli:// protocol handler with the operating system. Deep links let external tools open a Claude Code session with a pre-filled prompt; the setting suits environments where handler registration is restricted or managed separately. Unset means Claude Code registers the handler. |
| setting_desktop_remote_preview_scripts_disabled | disableRemotePreviewScripts keeps SSH/WSL HTML preview scripts from running | official-doc-derived | Official settings reference: this Managed Boolean keeps scripts from running when people preview an HTML file in the desktop Browser pane from an SSH or WSL session. External browsing in that pane is unaffected. The desktop app does not read the key from the remote machine or WSL distribution; earlier Desktop versions ignore it, and there disableBrowserExternalNavigation also disables external browsing. |
| doc_sdk_session_store_adapter_retention_lifecycle_boundary | SessionStore external retention is adapter- or backend-managed, not SDK-deleted | official-doc-derived | Official session-storage documentation: the SDK never deletes transcripts from an external store on its own. Retention belongs to the adapter and its backend through expiry, lifecycle rules, or scheduled cleanup chosen for compliance. Local transcripts under CLAUDE_CONFIG_DIR are swept independently by cleanupPeriodDays; a store-resumed run leaves no local transcript, so its store retention is the only retention on that path. |
| doc_sdk_custom_tool_python_binary_resource_drop_boundary | Custom-tool binary resource blob: TypeScript supports blob; Python drops it with a warning | official-doc-derived | Official custom-tools documentation: a resource block identifies content by URI and carries either inline text or binary blob content, not both. TypeScript SDK can pass the base64 binary resource blob; the Python SDK drops binary resources from the tool result and logs a warning. Text resources remain the portable cross-language path when binary payload support differs. |
| doc_worktree_partial_clone_object_fetch_boundary | Worktree creation in a partial clone requires the starting commit objects to be available | official-doc-derived | Official worktrees documentation: an error naming a partial clone means Claude Code could not fetch every Git object needed for the worktree's starting commit. Follow the repository fetch step named in the message, then retry claude --worktree or start Claude in that worktree. This is a Git object-availability boundary, not a permission grant for an existing checkout. |
| doc_large_codebase_settings_not_inherited_from_parent | Monorepo project settings do not inherit from parent directories unlike CLAUDE.md loading | official-doc-derived | Official large-codebase documentation: where Claude is launched determines which files it can read or edit without an extra grant, which CLAUDE.md files load at startup, and which project settings apply. Project settings in .claude/settings.json are not inherited from parent directories the way CLAUDE.md files are. Each package .claude/settings.json in the monorepo layout must therefore be self-contained rather than layered on a root file. |
| doc_artifact_source_type_location_rendered_size_constraint | Artifact source file type, source location and 16 MiB rendered-size publish constraints | official-doc-derived | Official artifacts page constraints: the published source file must be .html, .htm, or .md and decode as UTF-8, or little-endian UTF-16 with its byte-order mark; a file containing the replacement character U+FFFD is refused with the line and column to fix. A source path naming a network host is refused without being read, with the mapped Windows drive exception documented separately. The rendered page must be 16 MiB or smaller; large embedded images are the usual size-cause on publish failure. |
| doc_artifact_csp_public_cdn_fonts_boundary | Artifact CSP: Google Fonts and five public script CDN hosts; other external images, scripts, stylesheets and fonts blocked | proprietary-all-rights-reserved | 制品页面被封装在 HTML shell 中并受严格 CSP：可加载 Google Fonts 以及 cdnjs、unpkg、Tailwind CDN、jQuery CDN、jsDelivr 选定路径；其他外部图片、脚本、样式表与字体被阻断，页面内其他 CSS/JS 需内联，图片以 data URI 嵌入。 |
| doc_artifact_viewer_sandbox_origin_allowlist | Artifact viewer sandboxed *.claudeusercontent.com origin and outbound allowlist boundary | proprietary-all-rights-reserved | 查看器在沙箱化 *.claudeusercontent.com 来源加载制品；组织出站网络限制时需将该域名加入允许清单，字体请求可选访问 fonts.googleapis.com 与 fonts.gstatic.com。 |
| doc_artifact_download_capability_declaration_boundary | Artifact file download requires declared downloads capability; page scripts cannot self-start data: or blob: downloads | proprietary-all-rights-reserved | 制品生成的 CSV、PNG 等文件下载是 claude.ai 按账号启用的运行时能力；发布时随制品声明下载能力。查看器阻断页面自行启动的普通下载链接与脚本下载，包括 data: 或 blob: URL。 |

## 模型与托管服务

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| model_service_claude | Claude Model / Managed Model Channel | proprietary-model-weights-not-published | Claude 模型及 API / Bedrock / Vertex / Foundry 等模型调用通道；权重不公开。 |
| feat_gateway_bedrock_role | 网关 Bedrock assume_role 跨账号 IAM 角色 | capability-derived | Claude apps gateway Bedrock 上游经 STS 假定 IAM 角色调用 Bedrock，可跨 AWS 账号；可选每开发者一个会话 |
| feat_gateway_guardrail | 网关 Bedrock 上游 guardrail {id,version} 绑定 | capability-derived | 对每条经上游发出的请求套用 Amazon Bedrock guardrail；须对所有 Bedrock 上游统一设置或全部不设 |
| provider_mantle | Mantle 上游提供商（Amazon Bedrock Mantle 端点） | proprietary-model-weights-not-published | Claude apps 网关新增的 mantle 上游提供商，对应 Amazon Bedrock 的 Mantle 端点；2.1.283 新增 |
| provider_opus55 | Claude Opus 5.5（claude-opus-5-5，默认 Opus 模型） | proprietary-model-weights-not-published | 2.1.282 新增并成为默认 Opus 模型；1M 上下文；模型权重未公开，经 API 或合规模型通道调用 |
| feat_sonnet_5_5_model | Claude Sonnet 5.5（claude-sonnet-5-5）默认模型条目 | proprietary-model-weights-not-published | 2.1.285 起成为 Anthropic API 默认 Sonnet 模型；1M 上下文；模型权重未公开，属专有模型服务 |
| fix_mid_session_model_limits | 会话中途切换模型后输出限额与压缩窗口沿用修复 | capability-derived | set_model/setModel 切换模型后，新模型此前沿用内置输出 token 限额与自动压缩窗口直到重启；修复为按新模型服务端配置生效 |
| model_1m_context_default | 默认 1M 上下文窗口与关闭开关 | proprietary-model-weights-not-published | Opus 4.7+ 与 Fable 在 Bedrock、Vertex、Foundry 和 Claude apps 网关默认使用 1M 上下文窗口，不带 [1m] 后缀；CLAUDE_CODE_DISABLE_1M_CONTEXT=1 可保留 200K。 |
| feat_classifier_model_pin_ignore | 自动模式分类器忽略 5.5 模型钉选并回退 Sonnet 5 | changelog-derived | 2.1.288 变更：客户端自动模式分类器忽略 ANTHROPIC_DEFAULT_SONNET_MODEL 中名为 Claude Sonnet 5.5 或 Opus 5.5 的钉选，改用 Claude Sonnet 5。边界：仅影响分类器辅助模型选择，不改变主会话模型授权。 |
| fix_gateway_bedrock_rejected_model_id_message | 网关拒绝 Bedrock 模型 ID 时错误信息命名不可用模型修复 | changelog-derived | 2.1.289 改进：Amazon Bedrock 拒绝模型 ID 时，开发者可见哪个模型不可用；网关日志同时记录实际发送的模型 ID。边界：改善模型选择诊断，不改变 Bedrock 权限、区域可用性或模型授权。 |
| improve_model_switch_preserve_effort | 标记消息后的自动模型切换保留当前 effort 级别 | changelog-derived | 2.1.289 改进：消息被标记后自动切换模型时，沿用当前 effort level，而不是采用新模型的默认档位。边界：保留推理强度偏好，不绕过模型可用性、托管模型锁定或用量限制。 |
| fix_fallback_model_standard_speed | 回退模型无法快速运行时采用标准速度并给出一次性提示 | changelog-derived | changelog 修复：被拒绝后重试或 --fallback-model 回退到的模型不能运行快速模式时，按标准速度运行；交互式会话给出一次性提示。边界：回退仍受模型可用性、托管锁定和额度限制约束，不绕过提供商策略。 |
| model_openai_gpt_codex | OpenAI GPT / Codex Model Service | proprietary-cloud-model-service | OpenAI 模型服务为 ChatGPT、Codex 和开发者 API 提供推理后端；公开材料覆盖代理循环中的 prompt、inference、工具调用、工具结果回灌和最终 assistant message。 |
| model_gemini_series | Google Gemini Model Service | proprietary-cloud-model-service | Gemini 模型服务支持提示词、应用与代理构建、复杂编程和多步任务、长上下文、结构化输出、函数调用、Live API、语音/视频及生成能力；CLI 与 Code Assist 可调用 Gemini 模型。 |
| model_kimi_series | Kimi Model Service | proprietary-cloud-model-service | Kimi 模型服务面向编程代理、知识工作和深度推理；公开文档列出旗舰长上下文、视觉理解、对话补全、Responses、Anthropic Messages 兼容、工具调用、联网搜索与网页抓取入口。 |
| model_qwen_series | Qwen Model Service on DashScope / Model Studio | mixed-open-or-commercial-model-service-verify-source | Qwen 模型系列经 DashScope / Model Studio 调用；公开覆盖语言模型、Qwen-VL、Qwen-Coder、Qwen-Audio、数学模型、深度思考、长上下文与深度研究模型及对应消息格式。 |
| model_deepseek_series | DeepSeek Model Service | proprietary-cloud-model-service | DeepSeek API 提供 V4-Pro、Flash 等模型接入；支持 OpenAI 与 Anthropic 兼容格式、思考/非思考模式、JSON 输出、工具调用、Responses API 和前缀补全，并可作为编程代理后端模型。 |
| model_glm_series | GLM Model Service on Zhipu Open Platform | proprietary-cloud-model-service | GLM 模型系列通过智谱开放平台提供对话补全、思考模式、流式响应、Agent 对话、托管 Agent、工具、Skills、Subagent 和外部工具/MCP 接入能力。 |
| model_hunyuan_series | Tencent Hunyuan Model Service | proprietary-cloud-model-service | 混元模型服务提供中文创作、语境推理和任务执行能力；公开文档列出现行 Hy3/Hy4 系列的 Agent、代码、长程任务、视觉理解、上下文规模，以及 OpenAI / Responses / Anthropic Messages 兼容说明。 |
| model_minimax_series | MiniMax M-Series Model Service | proprietary-cloud-model-service | MiniMax M 系列模型面向 Agent 推理、工具调用、代码和长上下文任务；可通过 HTTP、Anthropic SDK 或 OpenAI SDK 接入，并对接主流编程工具与 Mini Agent。 |
| model_doubao_series | Doubao Model Service on Volcengine Ark | proprietary-cloud-model-service | 豆包模型经火山方舟 Ark 平台调用；公开文档覆盖 Responses API、Chat API、深度思考、工具调用、文件/视频/文档理解、多语言 SDK 与 OpenAI SDK 兼容入口。 |
| model_meta_llama | Meta Llama Model Service | organization-public-ecosystem-entry | Meta Llama 公开模型服务与开发者通道；候选事实仅记录公开模型服务形态，不推断未公开训练数据或内部实现。 |
| model_mistral | Mistral AI Model Service | organization-public-ecosystem-entry | Mistral AI 公开模型推理服务与开发者接入通道。 |
| model_xai_grok | xAI Grok Model Service | organization-public-ecosystem-entry | xAI Grok 公开模型推理服务与 API 接入通道。 |
| model_cohere | Cohere Model Service | organization-public-ecosystem-entry | Cohere 公开模型推理服务与开发者接入通道。 |
| model_aws_bedrock_nova | Amazon Bedrock / Nova Model Service | organization-public-ecosystem-entry | Amazon Bedrock 托管基础模型推理服务，包含 Amazon Nova 模型及第三方提供商模型；本体只记录公开托管模型服务形态、推理通道与边界，不推断未公开训练数据或内部实现。 |
| entry_2_1_332_foundry_vertex_model_alias_region_mapping | Foundry and Vertex Sonnet/Opus alias and region model mapping | official-document-derived-entry | Microsoft Foundry 与 Google Cloud Agent Platform 的 Sonnet/Opus 别名、默认模型和 Vertex 区域环境变量映射在该版本调整；Bedrock Sonnet 别名保持原有版本。 |
| entry_2_1_332_retired_platform_models_step_down_boundary | Retired Foundry platform models excluded from step-down | official-document-derived-entry | Microsoft Foundry 的 Sonnet 4、Opus 4、Opus 4.1 标记为退役；模型回退停止在这些版本之上，固定到退役模型时给出警告。 |
| entry_2_1_332_unavailable_default_model_fallback_older | 默认模型不可用时回退到旧模型 | official-public-changelog-entry | Claude Code 2.1.332：--model default 与 Default 选择在目标模型不可用时改为回退到旧模型，而不是停止并报错；auto 模式仅回退到自动模式接受的模型。边界：回退不绕过提供商策略或模型访问限制。 |
| entry_2_1_332_gateway_builtin_model_list_sonnet_55 | 网关内置模型列表 Sonnet 5.5 替换 Sonnet 4.5 | official-public-changelog-entry | Claude Code 2.1.332：Claude apps 网关内置模型列表中 Sonnet 5.5 取代 Sonnet 4.5 成为第二模型；在策略允许且无 Opus 4.6 可用时，Claude Desktop 从该模型启动。边界：该条目描述列表与默认选择行为，不公开模型权重或服务端实现。 |
| doc_subagent_model_alias_family_resolution | Subagent model alias family and unknown-family resolution | proprietary-all-rights-reserved | 家族别名在同家族或无法识别父模型家族时跟随父会话模型；其他提供商需显式完整模型 ID 或环境变量选择版本。 |
| doc_prompt_cache_location | 提示缓存位置（Where the cache lives） | official-public-docs-derived | 缓存位置随部署通道而定：API/订阅在 Anthropic 基础设施，Bedrock/Google Cloud 在供应商服务基础设施，网关则位于请求转发处。 |
| change_api_request_retry_budget_per_model_call | 模型调用共享一次重试预算，默认最多发出 14 个请求 | changelog-derived | 失败 API 请求的重试原先可能在流式与非流式回退之间重复获得预算；改动后整个模型调用共享同一预算，默认重试设置下失败调用最多发送 14 个请求。 |
| improve_bedrock_vertex_switch_older_available_model_same_tier | Bedrock 与 Vertex 在默认模型被管理员移除时回退到同档可用旧模型 | changelog-derived | 管理员移除默认模型访问权限时，Bedrock 与 Vertex AI 会话原先会失败；改进后切换到同档位仍可用的旧模型，会话标题与摘要随该回退一起回退。 |
| improve_gateway_available_models_empty_or_missing_warning | 托管策略 availableModels 为空或漏掉启动模型且未设置 model/enforce 时给出网关启动警告 | changelog-derived | 当托管策略的 availableModels 为空，或遗漏 Claude Code 启动所用模型，且未设置 model 或 enforceAvailableModels 时，Claude 应用网关在启动时给出警告。 |
| entry_2_1_332_model_default_stepdown_unavailable | Default model selection steps to an available older model instead of stopping on error | official-doc-derived | Changelog 2.1.332: --model default and a Default pick move to an older model when the requested model is unavailable; in auto mode, step-downs are limited to models auto mode accepts. This records public selection fallback behavior, not an unlisted model route. |
| doc_workflow_agent_model_selection_and_allowlist_substitution | Workflow agent model selection order and allowlist substitution | official-public-docs-derived | Official workflows documentation: a workflow agent chooses its model in the same order as subagents; a model named by the script stage counts as the per-invocation model, and otherwise the agent runs on the session model. When an `availableModels` allowlist blocks the requested script-stage model, the agent runs on a substituted model following the same substitution rules as subagents. |
| entry_2_1_332_unavailable_model_fallback_selection_rule | Unavailable requested model falls back to an older available model; auto mode accepts only accepted models | official-changelog-derived-entry | Changelog 2.1.332: `--model default` and a Default pick move to an older model when the requested model is unavailable instead of stopping with an error. In auto mode the fallback must remain within the model set auto mode accepts; the rule concerns selection, not authentication or deployment inventory. |
| doc_deployment_aws_bedrock_platform | Claude Platform on AWS / Amazon Bedrock: AWS-native deployment with AWS credentials, Cost Explorer and IAM/CloudTrail controls | official-public-docs-derived | Official deployment comparison row: the AWS-native deployment runs on Amazon Bedrock / Claude Platform on AWS and can be billed through AWS. Public authentication uses an API key or AWS credentials; cost tracking uses AWS Cost Explorer. The recorded enterprise controls are IAM policies, CloudTrail, IAM policies and CloudTrail IAM roles. This entry keeps AWS provider management separate from the model-service channel and does not claim AWS-native audit details beyond the documented comparison row. |
| doc_deployment_gcp_agent_platform | Google Cloud Agent Platform (formerly Vertex AI): GCP-native deployment with GCP credentials, GCP Billing and Cloud Audit Logs | official-public-docs-derived | Official deployment comparison row: Google Cloud's Agent Platform, formerly Vertex AI, is the GCP-native deployment option. Public authentication uses GCP credentials; cost tracking uses GCP Billing. The recorded enterprise control for this row is Cloud Audit Logs alongside IAM policies. This entry distinguishes the GCP Agent Platform deployment channel from Anthropic-managed Google Cloud model offerings already tracked elsewhere; it does not add unverified audit-log retention or policy details. |
| doc_deployment_microsoft_foundry_azure | Microsoft Foundry: Azure-native deployment with Microsoft Entra ID, Azure Cost Management, RBAC and Azure Monitor | official-public-docs-derived | Official deployment comparison row: Microsoft Foundry is the Azure-native deployment option. Public authentication uses an API key or Microsoft Entra ID; cost tracking uses Azure Cost Management. Documented enterprise controls are RBAC policies and Azure Monitor. The entry records this Azure deployment boundary against the existing Foundry provider anchor; it does not model Entra group mappings, RBAC role internals or Monitor retention settings that the public comparison does not disclose. |
| cmd_setup_bedrock_wizard | `/setup-bedrock`: interactive Amazon Bedrock authentication, region and model-pin wizard | official-public-docs-derived | Official commands documentation: /setup-bedrock configures Amazon Bedrock authentication, region and model pins through an interactive wizard. The command is hidden from the command menu until CLAUDE_CODE_USE_BEDROCK=1 is set and must be typed in full; first-time Bedrock users can also open the wizard from the login screen. |
| cmd_setup_vertex_wizard | `/setup-vertex`: interactive Google Cloud Agent Platform auth, project, region and model-pin wizard | official-public-docs-derived | Official commands documentation: /setup-vertex configures Google Cloud's Agent Platform authentication, project, region and model pins through an interactive wizard. It is hidden from the command menu until CLAUDE_CODE_USE_VERTEX=1 is set and typed in full; first-time users can also reach it from the login screen. |
| entry_2_1_332_fallback_model_family_name_dropped_available_list | Family name in --fallback-model retained when availableModels allows only an older version | official-public-docs-derived | Official changelog fix: a family name such as sonnet in --fallback-model was dropped when availableModels allowed only an older version of that family. This records fallback model alias and allow-list resolution boundary; hosted deployment topology remains outside the entry. |
| entry_2_1_332_enforced_older_model_list_platform_step_down | Enforced older-model list on Agent Platform and Foundry steps down to next listed family model when first is refused | official-public-docs-derived | Official changelog fix: an enforced list of older models failed on Google Cloud Agent Platform and Foundry when the first model was refused; it now steps down to the next model in that family when listed newest first. This records provider-side allow-list step-down order boundary. |
| entry_2_1_332_upgrade_offer_omitted_model_admin_available_list | Bedrock and Vertex startup model upgrade offer no longer names a model omitted by the availableModels list | official-public-docs-derived | Official changelog fix: the start-up model upgrade offer on Bedrock and Google Cloud Agent Platform named a model left out by the account's availableModels list. This records advertised-model availability boundary against the administrator list. |
| entry_2_1_332_bedrock_subagent_model_profile_parent_region | Bedrock sub-agents use the model's own profile outside the parent region when account lists no parent-region profile | official-public-docs-derived | Official changelog fix: Bedrock sub-agents failed when the account listed no profile for their model in the parent's region; they now use the model's own profile, which can be outside that region. The entry records sub-agent credential/region profile fallback boundary, not AWS IAM internals. |
| entry_2_1_332_foundry_blocked_alias_version_newest_allowed | Foundry session uses newest allowed version under built-in or mapped name when admin list blocks the version sonnet, opus or haiku points to | official-public-docs-derived | Official changelog fix: Foundry sessions could leave a model family when an administrator's list blocked the version to which the sonnet, opus or haiku alias points; they now use its newest allowed version under a built-in or mapped name. This records alias-to-allowed-version resolution boundary. |
| entry_2_1_332_bedrock_mantle_sonnet_alias_not_haiku | Bedrock Mantle sonnet alias resolves to Sonnet 5, not Haiku 4.5; account without Sonnet 5 gets an explicit enablement error | official-public-docs-derived | Official changelog fix: the sonnet alias on Bedrock Mantle resolved to Haiku 4.5; it now means Sonnet 5 rather than Sonnet 5.5, and an account without Sonnet 5 receives an error so the model can be enabled first. This records provider alias mapping and missing-model error boundary. |

## 仓库/分发制品

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| repo_claude_code | anthropics/claude-code public repository | public-repo-proprietary-license | 公开仓库承载 README、更新记录、插件/示例、脚本、devcontainer 和 Issue Tracker；不是完整 CLI 源码分发。 |
| npm_claude_code | @anthropic-ai/claude-code npm package | proprietary-package-license-file | 官方 npm 分发包；许可证指向仓库 LICENSE，非 MIT/Apache/GPL。 |
| install_native_script | 原生安装脚本（install.sh / install.ps1 / install.cmd） | proprietary-all-rights-reserved | 官方推荐安装渠道；macOS/Linux/WSL 用 curl 脚本，Windows PowerShell 与 CMD 分别提供脚本；安装完成后 claude --version 校验 |
| install_homebrew | Homebrew 安装渠道（claude-code / claude-code@latest cask） | third-party-package-manager | macOS 包管理器渠道；Homebrew 安装不自动更新，需 brew upgrade 手动升级；两个 cask 分别跟踪稳定与最新通道 |
| install_winget | WinGet 安装渠道（Anthropic.ClaudeCode） | third-party-package-manager | Windows 包管理器渠道；WinGet 安装不自动更新，需 winget upgrade 定期获取功能与安全修复 |
| fix_npm_updater_native_binary_placeholder_stub | npm 自动更新器原生二进制下载失败占位桩误报成功修复 | changelog-derived | 2.1.288 修复：平台原生二进制下载失败、仅安装占位 claude stub 时，npm 自动更新器不再报告成功；区分包装脚本与可执行二进制。 |
| fix_git_subdir_plugin_old_git_cache | 旧 Git 版本 git-subdir 插件安装与缓存不完整修复 | changelog-derived | Git 早于 2.39（如 Ubuntu 22.04 的 2.34）上 git-subdir 插件安装失败或缓存不完整的问题修复。 |
| install_linux_pkg_manager | Linux 包管理器安装渠道（apt / dnf / apk 签名仓库） | third-party-package-manager | Debian/Ubuntu 用 apt、Fedora/RHEL 用 dnf、Alpine 用 apk 接入官方签名仓库；stable 与 latest 两个通道；包管理器安装不自动更新，升级需走系统包管理器流程。 |
| fix_plugin_ssh_git_ssh_command | 插件市场安装更新遵循 GIT_SSH 与 core.sshCommand | proprietary-all-rights-reserved | 插件和市场经 SSH 安装、更新时使用 GIT_SSH 环境变量或 Git 配置 core.sshCommand 指定的 SSH 程序。 |
| team_inbox_file | 队友收件箱 ~/.claude/teams/{team-name}/inboxes/{agent-name}.json | official-public-document-entry | Agent Team 队友间消息与任务状态的本地收件箱文件；团队配置目录在会话结束后自动清理。 |
| doc_claude_approvals_policy_file | `.claude/approvals.yml` 审批策略文件 | official-public-documentation-entry | 仓库内 `.claude/approvals.yml` 按路径规则定义审批座位数、Claude 可否审批以及是否咨询 Code Review；策略文件是 Approvals 检查读取的可追溯配置制品。 |
| doc_claude_dir_file_reference | .claude 目录文件参考（File reference） | official-public-docs-derived | 官方 .claude 目录参考列明 CLAUDE.md、settings、hooks、skills、commands、subagents、workflows 与记忆文件的位置和职责。 |
| doc_sandbox_runtime_package | @anthropic-ai/sandbox-runtime standalone package used to wrap the Claude Code process | official-public-docs-derived | Official sandboxing docs: Claude Code builds the built-in sandbox on the open-source @anthropic-ai/sandbox-runtime package; the package can also run on its own to wrap the Claude Code process. Public reference does not establish that Claude Code CLI source or model weights are open. |
| doc_sdk_session_store_object_store_adapter | SessionStore object-store reference adapter model | official-public-docs-derived | Object-store reference adapters store one part file per append(); load lists, sorts and concatenates parts; SDK examples cover S3 in TypeScript and Python. |
| doc_sdk_session_store_key_value_adapter | SessionStore key-value store reference adapter model | official-public-docs-derived | Key-value reference adapters keep one transcript list per session plus a sorted session index; append pushes entries and load reads a range; Redis examples are provided. |
| doc_sdk_session_store_relational_document_adapter | SessionStore relational/document database reference adapter model | official-public-docs-derived | Relational or document-store reference adapters persist one JSON entry per row or document, ordered by an insert-assigned key; Postgres examples are provided. |
| doc_sdk_session_store_reference_example_locations | SessionStore reference adapters live in TypeScript and Python SDK examples/session-stores directories | official-public-docs-derived | Official SessionStore reference boundary: runnable adapters are checked in the SDK repositories under TypeScript examples/session-stores and Python examples/session_stores. Each storage-type adapter shows how append and load map onto that backend; the examples are not published as standalone packages, and consumers copy the closest adapter, install the backend client, and adapt it. This records source-artifact location and reuse boundary only. |

## Channel

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| chan_teleport | --teleport 会话迁移（云端/移动端拉回终端） | proprietary-all-rights-reserved | 在 Web 或移动 App 启动长任务后，用 claude --teleport 拉回终端继续；需要 claude.ai 订阅 |
| chan_desktop_handoff | /desktop 终端会话移交桌面应用 | proprietary-all-rights-reserved | /desktop 将当前终端会话移交桌面应用做可视化 diff 评审；需要 claude.ai 订阅；macOS 与 x64 Windows 可用 |
| chan_telegram | Telegram 频道插件 | proprietary-all-rights-reserved | 官方研究预览频道插件；DM 按发送者白名单准入，配对码完成 bootstrap；经 --channels 启用 |
| chan_discord | Discord 频道插件 | proprietary-all-rights-reserved | 官方研究预览频道插件；DM 白名单配对；启动命令 claude --channels plugin:discord@claude-plugins-official |
| chan_imessage | iMessage 频道插件 | proprietary-all-rights-reserved | 官方研究预览频道插件；给自己发消息自动绕过准入，其他联系人经 /imessage:access allow 添加 |
| chan_fakechat | Fakechat 本地演示频道 | proprietary-all-rights-reserved | 官方演示频道，本地 localhost:8787 聊天 UI；无需认证与外部服务；用于频道机制联调 |
| chan_claude_slack | Claude in Slack：频道/线程 @Claude 触发云会话 | capability-derived | 在团队频道或线程中 @Claude 提及，由云端会话派生任务；与本地 Channels 推送、Remote Control、普通 MCP Server 场景区分 |
| chan_permission_relay_gate | Channel 权限转发受发送者白名单门禁约束 | configuration-documentation | 声明权限转发能力的频道，可代批/代拒工具调用；仅白名单内可信发送者拥有该权限；白名单由配对码审批或 handle 授权建立 |
| chan_managed_enable | Channels 托管开关与允许插件清单（channelsEnabled / allowedChannelPlugins） | configuration-documentation | Team/Enterprise 与托管组织可经 channelsEnabled 控制可用性；allowedChannelPlugins 替换默认官方白名单，限定插件与市场来源 |
| chan_dev_flag | 开发频道加载标志 --dangerously-load-development-channels | configuration-documentation | 研究预览期用于测试自建频道；接受 plugin:<name>@<marketplace> 或 server:<name> 形式；预览期 --channels 与该标志不显示在 claude --help |
| chan_pairing_code | 频道配对码流程（Telegram/Discord 私信配对后加入白名单） | configuration-documentation | 先给 bot 发消息获得配对码，会话内审批通过后发送者 ID 进入白名单；iMessage 自发消息绕过门禁，其他联系人按 handle 授权 |
| feat_slack_related_channel_watch | Slack 主动关注相关公开频道 | changelog-derived | Claude Tag 变更：Claude 会主动开始关注对话依赖的相关公开频道（例如事故频道），而不只在被要求时关注。边界：频道关注属于 Slack 上下文衔接行为，不扩大频道内工具权限。 |
| fix_slack_thread_other_channel_follow | 跨频道相关 Slack 线程跟随修复 | changelog-derived | Claude 会跟随另一频道中仅被读取过的相关 Slack 线程，使依赖该线程的对话收到后续更新。 |
| fix_slack_configure_save_error_clarity | Slack 频道配置页保存错误提示区分过长指令与失去访问权限 | changelog-derived | 2.1.289 修复：Slack Configure 页保存失败时，频道指令过长提示应缩短指令；失去访问权限导致的保存被拒不再提示重试。边界：提示文案改进，不改变频道权限、连接器或仓库授权。 |
| fix_slack_auto_channel_remove_scope_guard | 自动创建频道设置不再提供无效移除范围选项修复 | changelog-derived | 2.1.289 修复：对于自动创建设置的 Claude Tag 频道，管理员界面不再提供始终失败的 Remove this scope 选项。边界：仅移除无效管理入口，不改变频道加入范围或成员可见性。 |
| fix_remote_control_mac_idle_sleep | macOS 空闲睡眠期间 Remote Control 会话不再中途停止 | changelog-derived | changelog 修复：macOS 上由 claude remote-control 启动的 Remote Control 会话，不再因机器进入空闲睡眠而在回合中途停止。边界：记录操作系统电源状态对遥控通道的公开影响，不收录睡眠唤醒内部进程机制。 |
| fix_remote_control_queued_message_resume | Remote Control 退出时排队消息保留并在下次恢复到达 | official-public-changelog-entry | Remote Control 不再在消息刚到达时即标记已读；终端退出时仍排队的消息会在下次恢复时送达。 |
| cap_slack_searchable_channels_admin_scope | Claude Tag 可搜索 Slack 频道管理员设置（组织/工作区/频道级） | official-public-changelog-entry | 管理员设置“Channels Claude can search”按组织、工作区或频道限制 Slack 搜索范围。 |
| fix_slack_access_bundle_rule_plugins_list | 规则附着访问包的 Slack 频道展示连接器与插件 | official-public-changelog-entry | 频道通过 attach rule 获得访问包时，配置页不再遗漏连接器或插件列表；规则附着的访问包会正常显示。 |
| fix_remote_control_idle_during_compact | Remote Control 压缩期间空闲状态误报修复 | official-public-documentation | 桌面应用或 VS Code 托管的 Remote Control 会话在 /compact 运行时曾显示为空闲；修复覆盖压缩期间状态展示。 |
| tool_monitor_ws_subprotocols | Monitor WebSocket：protocols 子协议握手字段 | capability-derived | Monitor 的 WebSocket 源使用 ws 输入替代 command；protocols 字段列出握手期间提供的 WebSocket 子协议名，每项必须是合法子协议 token，且列表不得重复。 |
| add_remote_control_fork_background_session_from_app | 从 Claude 应用分叉 claude --remote-control 或 /remote-control 会话，分叉以后台会话在本机运行 | changelog-derived | 新增能力：可从 Claude 应用启动 Remote Control 会话的分叉；分叉会话作为后台会话在用户计算机上运行。 |
| doc_mobile_dispatch_message_task_boundary | 移动端 Dispatch 是在应用内发送消息的任务通道 | official-doc-derived | Claude Code 没有独立移动应用；云会话和 Remote Control 都位于 Claude 应用的 Code 标签页，Dispatch 是在应用内以消息方式触达的任务。 |
| entry_2_1_332_synthetic_midturn_relayed_message_flag | SDK and `claude -p` relayed mid-turn messages mark synthetic text with isSynthetic | official-changelog-derived-entry | Changelog 2.1.332: where feature flags are not fetched (for example clouds or telemetry off), SDK and `claude -p` mid-turn messages count as the user's from Opus 4.8 onward; relayed text is marked `isSynthetic: true`. This distinguishes relayed application messages from ordinary user input in the message stream. |
| doc_otel_w3c_trace_context_propagation | SDK propagates W3C TRACEPARENT and TRACESTATE into the CLI subprocess | official-document-derived-entry | Official observability documentation: when query() runs inside an active application OpenTelemetry span, the SDK injects TRACEPARENT and TRACESTATE into the child process environment. The CLI reads them so claude_code.interaction becomes a child of the application span; OTLP event records emitted during the run carry matching trace_id and span_id for joining events to spans. |
| cmd_install_slack_app | `/install-slack-app`: install Claude Slack app through browser OAuth flow | official-public-docs-derived | Official commands documentation: /install-slack-app installs the Claude Slack app and opens a browser to complete the OAuth flow. It records the Slack application installation entry point; OAuth consent and workspace access remain outside this local ontology instance. |
| doc_cross_session_machine_transport | Cross-session machine transport: local socket/pipe, Remote Control relay or cloud server channel | official-public-docs-derived | Same-machine messages use a per-session Unix socket or Windows named pipe and never Anthropic servers; another-machine sessions relay through Anthropic servers over Remote Control; cloud sessions receive messages directly through Anthropic servers. |
| setting_preferred_notification_channel | preferredNotifChannel 任务完成或权限等待的通知渠道选择 | public-documentation-setting-no-source-code | Chooses how Claude Code notifies when a task completes or a permission prompt waits; Mod notifications use the same setting; appears in `/config` as Local notifications. |
| doc_cross_session_cloud_machine_one_way_reply_boundary | Cross-machine and cloud messages are one-way; cloud session replies cannot use SendMessage | official-doc-derived | Official cross-session messaging documentation: a cloud session, including a self-hosted runner, cannot use SendMessage to answer a message from another machine even when the message carries a reply address; the message still arrives, and the cloud response is read in its transcript at claude.ai/code. To receive a reply from a session on another machine, the local session must be connected to Remote Control before Claude sends; otherwise the message carries no reply address and the receiving Claude cannot answer. |
| ch_cloud_remote_upload_timeout_30_to_35_seconds_fix | Changelog fix: cloud and Remote Control file upload waits 35 seconds after prior 30-second timeout | capability-derived | 官方 changelog 修复：云端与 Remote Control 会话发送文件时，上传在 30 秒超时刚结束即失败；修复后等待窗口为 35 秒。边界：只记录公开超时调整，不记录传输分片或内部重试算法。 |

## HookEvent

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| hook_session_start | SessionStart / Setup | capability-derived | 会话开始或恢复时触发；Setup 对应 --init-only/--init/--maintenance 的一次性准备 |
| hook_user_prompt | UserPromptSubmit / UserPromptExpansion | capability-derived | 提示提交后、模型处理前触发；命令展开前可阻断扩展 |
| hook_pre_tool_use | PreToolUse | capability-derived | 工具参数生成后、执行前；可 allow/deny/ask/defer，可修改工具输入与附加上下文 |
| hook_post_tool_use | PostToolUse / PostToolUseFailure / PostToolBatch | capability-derived | 工具成功/失败后运行；批量并行工具调用解析完成后触发 PostToolBatch |
| hook_permission | PermissionRequest / PermissionDenied | capability-derived | 权限决策节点；PermissionDenied 可返回 retry:true 允许模型重试被拒工具 |
| hook_file_changed | FileChanged | capability-derived | 文件变更后触发；无决策控制，不能阻断写入 |
| hook_pre_skill_shell | PreSkillShellCommand | capability-derived | 技能注入 Shell 命令运行前拦截；可阻断命令，不能批准或修改命令 |
| hook_session_end | SessionEnd 会话结束事件 | official-public-documentation | 会话结束时触发的每会话级 Hook；可衔接 transcript 归档与结束原因分类；不属于可阻断已发生动作的事件。 |
| hook_stop | capability-derived | Stop 停止事件 | per-turn 事件；Claude 准备停止时触发；exit 2 可阻止停止并继续对话 |
| hook_stop_failure | capability-derived | StopFailure 停止失败事件 | per-turn 事件；停止失败时触发，按错误类型匹配（rate_limit/auth/billing/model_not_found 等）；决策输出被忽略 |
| hook_notification | capability-derived | Notification 通知事件 | Claude Code 发送通知时触发；按通知类型匹配；exit 2 与 stderr 被忽略，无决策控制 |
| hook_message_display | MessageDisplay 消息展示事件 | official-public-documentation | 助手消息文本展示期间触发；无 matcher 支持，消息每次出现都会触发。 |
| hook_subagent_start | capability-derived | SubagentStart 子代理启动事件 | 按代理类型匹配（general-purpose/Explore/Plan/自定义或插件代理名）；无阻断能力 |
| hook_subagent_stop | capability-derived | SubagentStop 子代理停止事件 | 按代理类型匹配；exit 2 可阻止子代理停止 |
| hook_pre_compact | capability-derived | PreCompact 压缩前事件 | 按压缩触发原因匹配 manual/auto；上下文压缩前触发 |
| hook_post_compact | capability-derived | PostCompact 压缩后事件 | 按压缩触发原因匹配 manual/auto；上下文压缩后触发 |
| hook_config_change | capability-derived | ConfigChange 配置变更事件 | 按配置来源匹配 user/project/local/policy_settings/skills；exit 2 可阻止配置生效（policy_settings 除外） |
| hook_teammate_idle | capability-derived | TeammateIdle 队友空闲事件 | 队友代理进入空闲时触发；exit 2 可阻止其空闲、继续工作；无 matcher |
| hook_task_created | capability-derived | TaskCreated 任务创建事件 | 任务创建时触发；exit 2 可回滚任务创建；无 matcher |
| hook_task_completed | capability-derived | TaskCompleted 任务完成事件 | 任务完成标记时触发；exit 2 可阻止标记完成；无 matcher |
| hook_pre_model_switch | PreModelSwitch 模型切换前事件 | official-public-documentation | 按切换目标模型规范名匹配；在模型切换发生前触发。 |
| hook_post_model_switch | PostModelSwitch 模型切换后事件 | official-public-documentation | 按切换后的模型规范名匹配；在模型切换发生后触发。 |
| hook_instructions_loaded | InstructionsLoaded 指令文件加载事件 | 能力派生 | CLAUDE.md 或 .claude/rules/*.md 加载进上下文时触发；会话开始及会话中惰性加载时均触发，无决策控制 |
| hook_cwd_changed | CwdChanged 工作目录变更事件 | 能力派生 | 工作目录变化（如执行 cd）时触发；无 matcher 支持，每次发生都触发；可配合 direnv 等做环境反应式管理 |
| hook_directory_added | DirectoryAdded 工作目录添加事件 | 能力派生 | 会话中途经 /add-dir 或 SDK register_repo_root 控制请求添加工作目录时触发；按 slash_command 或 register_repo_root 匹配 |
| hook_worktree_create | WorktreeCreate 工作树创建事件 | 能力派生 | 经 --worktree、isolation: worktree 或后台会话创建 git worktree 时触发；替代默认 git 行为 |
| hook_worktree_remove | WorktreeRemove 工作树移除事件 | 能力派生 | 移除由 WorktreeCreate 钩子创建的 worktree 时触发 |
| hook_elicitation | Elicitation MCP 用户输入请求事件 | 能力派生 | MCP Server 在工具调用期间请求用户输入时触发；按 MCP 服务器名匹配 |
| hook_elicitation_result | ElicitationResult MCP 输入结果事件 | 能力派生 | 用户响应 MCP elicitation 之后、响应发回服务器之前触发；按 MCP 服务器名匹配 |
| hook_cadence_session | Hook 事件节奏：每会话级（SessionStart / SessionEnd） | configuration-documentation | Hook 事件按触发节奏分组；每会话级在会话开始或结束时触发一次 |
| hook_cadence_turn | Hook 事件节奏：每回合级（UserPromptSubmit / Stop / StopFailure） | configuration-documentation | 每回合级事件在一次用户或自主回合前后触发 |
| hook_cadence_toolcall | Hook 事件节奏：每次工具调用级（PreToolUse / PostToolUse） | configuration-documentation | 工具调用级事件在代理循环内每个工具调用前后触发；EndConversation 调用跳过两者 |
| hook_event_user_prompt_expansion | UserPromptExpansion 提示词展开事件 | capability-derived | 用户命令展开为提示词、到达模型之前触发；可阻止展开 |
| hook_event_permission_request | PermissionRequest 权限请求事件 | capability-derived | 工具调用需要权限决策时触发 |
| hook_event_permission_denied | PermissionDenied 自动模式拒绝事件 | capability-derived | auto 模式拒绝工具调用时触发；hookSpecificOutput.retry=true 告知模型可重试被拒调用；分类器无裁决时 retry 被忽略 |
| hook_event_post_tool_use_failure | PostToolUseFailure 工具失败事件 | capability-derived | 工具调用执行失败后触发；与成功后的 PostToolUse 并列。 |
| hook_event_post_tool_batch | PostToolUseFailure 后批量并行工具回调事件 | capability-derived | 一批并行工具调用全部解析完成、下一次模型调用之前触发 |
| hook_user_prompt_submit | UserPromptSubmit 提示词提交事件 | capability-derived | 提示词提交后、Claude 处理前触发；Claude Code 自主启动的回合同样触发；无 matcher 支持，每次发生都触发 |
| hook_matcher_field | Hook matcher 按事件类型匹配不同字段 | configuration-documentation | 工具事件匹配 tool_name；SessionStart 匹配启动方式；Notification 匹配通知类型；ConfigChange 匹配配置来源；无 matcher 支持的事件忽略该字段 |
| hook_matcher_regex | matcher 字面匹配与正则路径规则 | configuration-documentation | \| 分隔多值为字面匹配；其余字符走 JS 正则未锚定；FileChanged/StopFailure 仅允许字母数字下划线与 \|；整串匹配需 ^...$ 锚定 |
| hook_if_field | Hook 处理器 if 字段按权限规则语法过滤工具参数 | configuration-documentation | 工具事件可在单个处理器上设 if，用权限规则语法同时匹配工具名与参数，如 Bash(git *)、Edit(*.ts) |
| hook_exit2_block_matrix | Exit code 2 阻塞能力矩阵（按事件区分） | configuration-documentation | PreToolUse/UserPromptSubmit/Stop/SubagentStop/TaskCreated 等可阻断；PostToolUse/Notification/SessionEnd 等已发生或不可阻止，退出码仅回显 stderr；PermissionDenied 用 JSON retry 控制重试 |
| hook_session_start_async | SessionStart 后台运行与等待语义 | configuration-documentation | 交互启动/resume/clear 时 SessionStart 在后台运行，用户可先输入；首条回复等待钩子完成；会话内 /resume 切换等待钩子结束；Esc 可收回提示不发送 |
| hook_subagent_stop_input | SubagentStop 输入字段（agent_id/agent_type/transcript/last message） | capability-derived | 子代理停止钩子除公共输入外接收 stop_hook_active、agent_id、agent_type、agent_transcript_path（嵌套 subagents/ 目录）与 last_assistant_message；主会话 transcript_path 与子代理 transcript 分离 |
| hook_permission_agent_type_exclusion | PermissionRequest 钩子排除 agent 类型处理器 | configuration-documentation | PermissionRequest 钩子中 agent 类型处理器不再运行（其回答无法允许或拒绝请求）；改为报错指向 command 或 http 钩子 |
| hook_pretooluse_serialize_block | PreToolUse/PermissionRequest 钩子输入序列化失败时阻塞调用 | configuration-documentation | 钩子匹配失败或工具输入无法序列化为 JSON 时，PreToolUse 与 PermissionRequest 不再被跳过；调用被阻塞 |
| feat_idle_prompt_hook_background | idle_prompt 通知钩子在后台代理运行期间不再触发 | capability-derived | 修复：后台代理仍在运行时 idle_prompt 通知钩子不再误触发 |
| feat_instructions_loaded_agent_fields | InstructionsLoaded 钩子补全 agent_id / agent_type 与 effort 字段 | capability-derived | 子代理文件访问加载规则或嵌套 CLAUDE.md 时，InstructionsLoaded 事件携带代理标识；文件访问加载的规则与嵌套指令同时上报 effort |
| fix_plugin_toolcall_hook_worktree_subagent | 插件 tool.call Hook 影响 worktree 子代理 Bash 与文件搜索修复 | changelog-derived | 插件 tool.call Hook 不再导致 worktree 子代理中 Bash 失败，或文件搜索进入错误目录。 |
| fix_unanswered_permission_tool_decision_event | 未答复权限请求遗漏 tool_decision 事件修复 | changelog-derived | -p 或中断回合中未获答复的权限请求不再遗漏 tool_decision 事件。 |
| fix_synced_plugin_sessionstart_hook_cloud | 同步插件的 SessionStart Hook 在新云会话未运行修复 | changelog-derived | 2.1.289 修复：来自已同步插件的 SessionStart hooks 不再在新建云会话中遗漏。边界：恢复 Hook 执行链路；Hook 处理器自身仍受托管策略、命令权限与敏感数据边界约束。 |
| fix_hook_summary_internal_callback_count | Hook 摘要与调试日志误计内部回调数量修复 | changelog-derived | 2.1.289 修复：transcript 的 N hooks ran 摘要与 verbose debug matched-hooks 计数不再纳入 Claude Code 内部回调，一个配置 Hook 不再显示为两个。边界：仅修正计数展示，不改变 Hook 匹配、阻塞或审批优先级。 |
| fix_tool_hook_nontext_object_api_400 | 工具或钩子返回非文本对象不再触发 API 400 | changelog-derived | changelog 修复：工具或 Hook 返回对象、数字、布尔值而非文本时，连同已恢复会话在内不再导致后续 API 请求 400；非文本结果按允许的结果类型处理。边界：记录公开结果类型约束，不解析 Hook 内部回调调用结构。 |
| hook_notification_matcher_type_values | Notification 事件 matcher 通知类型枚举 | configuration-documentation | 官方 Hooks 文档：Notification 的 matcher 按通知类型过滤，文档列出 permission_prompt、idle_prompt、auth_success、auth_storage_failure、elicitation_dialog/url_dialog/complete/response、agent_needs_input、agent_completed、quota_auto_resume_fired/stale/disabled 与 plugin_notification 等类型。边界：只记录公开 matcher 标签，不收录通知内部载荷。 |
| hook_event_handler_type_support_matrix | Hook 事件与处理器类型支持矩阵（command/http/mcp_tool/prompt/agent） | configuration-documentation | 官方 Hooks 文档：PreToolUse、PostToolUse、PostToolUseFailure、PostToolBatch、Stop、SubagentStop、TaskCreated/Completed、TeammateIdle、UserPromptSubmit/Expansion、PermissionDenied 等支持命令、HTTP、MCP 工具、提示与代理处理器；PermissionRequest 不支持 agent；ConfigChange、CwdChanged、DirectoryAdded、Elicitation、FileChanged、InstructionsLoaded、MessageDisplay、Notification、压缩/模型切换、PreSkillShellCommand、SessionEnd、StopFailure、SubagentStart 与 Worktree 事件仅支持命令、HTTP 与 MCP 工具处理器。 |
| hook_setup_lifecycle_matcher | Setup 生命周期事件与 init/maintenance 启动标志匹配 | configuration-documentation | 官方 Hooks 文档：Setup 在使用 --init-only，或以 -p 模式使用 --init/--maintenance 时触发；matcher 可区分 init 与 maintenance。该事件面向 CI 或脚本中的一次性准备动作。 |
| hook_decision_output_format_compat | PreToolUse 旧版 decision/reason 字段与 hookSpecificOutput 决策格式兼容 | configuration-documentation | 官方 Hooks 文档：PreToolUse 早期使用顶层 decision 与 reason 字段；现已弃用，应使用 hookSpecificOutput.permissionDecision 与 permissionDecisionReason；旧值 approve/block 映射为 allow/deny。PostToolUse、Stop 等其他事件继续使用顶层 decision/reason 格式。 |
| subagent_stop_parent_scoped_task_arrays | SubagentStop 的 background_tasks 与 session_crons 按父会话作用域传入 | configuration-documentation | 官方 Hooks 文档：SubagentStop 接收 background_tasks 与 session_crons 数组；两个数组都按父会话作用域组织，而不是子代理自身的后台任务或定时任务。 |
| builtin_web_fetch_subagent_hook_scope | 内置 web-fetch 子代理 SubagentStop 钩子仅托管设置生效 | configuration-documentation | 官方 Hooks 文档：对于内置 web-fetch 子代理，SubagentStop 钩子只运行托管设置中的配置；其他设置来源如需拦截该代理，应改为在 PostToolUse 中匹配 WebFetch。 |
| fix_elicitation_block_decision_declined | Elicitation/ElicitationResult block 决策拒绝规则 | open-standard-reference | Elicitation 与 ElicitationResult Hook 返回 {"decision":"block"} 不再被忽略；其语义等同退出码 2，拒绝 MCP 引导请求。 |
| mcp_tool_hooks_wait_connecting | 阻塞事件上的 `mcp_tool` 钩子等待 MCP 服务器连接，最长到 MCP 连接超时 | changelog-derived | 官方 changelog：PreToolUse 等阻塞事件上的 `mcp_tool` 钩子原先在 MCP 服务器仍连接时被跳过；修复后等待服务器连接，等待上限为 MCP 连接超时。 |
| hook_pre_skill_shell_refusal | PreSkillShellCommand 加载期内联 Shell 命令拒绝钩子事件 | official-document-feature-entry | Skill 或命令加载时触发，可拒绝其内联 Shell 命令；旧版本命名该钩子的设置文件会在启动时弹出对话框。 |
| fix_prompt_hint_selected_text_fullscreen_label | PromptHint hook 全屏页脚右侧标签存在时省略选中文本提示 | official-public-documentation-entry | Mod 的 PromptHint hook 收到的 hint 在全屏页脚右侧已有标签时，不再包含选中文本片段。 |
| improvement_hook_overflow_large_log_truncation | Hook 阻塞/失败或压缩后超大日志：约 50,000 字符以上文本截断，避免冻结与上下文溢出 | changelog-derived | 官方 changelog 2.1.332：Hook 在回合中阻塞或失败，或在 /compact 后附带超大日志时，约 50,000 字符以上的文本被缩短，防止冻结和上下文溢出。 |
| fix_subagent_compaction_hook_missing_agent_fields | 子代理压缩时，PreCompact、PostCompact 与压缩后 SessionStart | proprietary-all-rights-reserved | 子代理压缩时，PreCompact、PostCompact 与压缩后 SessionStart 钩子收到 agent_id 与 agent_type |
| doc_team_hooks_quality_gates | Agent Teams quality-gate hooks（TeammateIdle / TaskCreated / TaskCompleted） | proprietary-all-rights-reserved | 队友空闲、任务创建、任务完成三个团队质量门 Hook；TeammateIdle 阻止空闲，TaskCreated/TaskCompleted 阻止对应状态流转。 |
| doc_subagent_project_hooks | 项目级 SubagentStart/SubagentStop 生命周期钩子与类型匹配器 | official-public-documentation-entry | settings.json 可配置响应子代理生命周期事件的项目级钩子；`SubagentStart` 在子代理开始时触发，`SubagentStop` 在完成时触发，匹配器按代理类型 frontmatter 名称或插件作用域标识定位。 |
| cli_flag_include_hook_events | --include-hook-events | proprietary-cli-flag-documented-publicly | 在输出流中包含 Hook 生命周期事件；SessionStart 与 Setup 始终包含，无需该开关。 |
| doc_self_hosted_checkout_lifecycle_hook | 自托管 Runner checkout 生命周期钩子 | official-public-documentation-entry | 官方自托管配置文档：checkout 钩子在会话取得仓库检出时运行，可处理检出目录、Git 凭证与失败状态；钩子失败会影响会话启动流程。 |
| doc_self_hosted_post_session_lifecycle_hook | 自托管 Runner post-session 生命周期钩子 | official-public-documentation-entry | 官方自托管配置文档：post-session 钩子在会话结束后运行，用于收尾、状态推送或清理；Runner 为该钩子提供独立超时预算，钩子与会话进程隔离。 |
| entry_2_1_331_permissiondenied_retry_only_requested_call | PermissionDenied retry:true resends only the originally requested call | changelog-derived | 官方 changelog 2.1.331：PermissionDenied 钩子的 retry: true 语义被限定为：仅当调用方最初请求该被拒绝调用时才重试；它不授权自动重试其他派生或后续调用。 |
| entry_2_1_332_hook_output_infinite_memory_freeze_fix | Hook unbounded output freeze and runaway memory fix | changelog-derived | 官方 changelog 2.1.332：多数情况下修复钩子持续输出导致的冻结与内存失控；条目记录钩子输出边界风险，不收录钩子脚本内容或内部进程实现。 |
| change_hooks_menu_grouped_by_event_single_list | /hooks 打开按事件分组的单一 Hook 列表，查看只需一次回车 | changelog-derived | /hooks 菜单原先需要多层回车才能查看配置 Hook；改动后打开一个按事件分组的 Hook 列表，查看某条 Hook 只需一次回车。 |
| improve_hook_feedback_spinner_elapsed_time_esc_cancel | SessionStart、UserPromptSubmit、PreToolUse、SessionEnd Hook 运行时 Spinner 显示耗时，Esc 可取消等待 SessionStart Hook 的提示 | changelog-derived | Hook 反馈改进：SessionStart、UserPromptSubmit、PreToolUse 与 SessionEnd 运行期间，加载指示器显示已用时间；等待 SessionStart Hook 的提示可用 Esc 取消。 |
| entry_2_1_328_mcp_tool_hook_on_failure_block | mcp_tool Hook：onFailure=block 在调用失败时阻断动作 | official-document-derived-entry | mcp_tool Hook 与 command、HTTP Hook 一样支持 onFailure: block；Hook 调用失败时阻断对应动作，避免在失败未处理时继续执行。 |
| doc_http_hook_endpoint | HTTP Hook 远端端点处理器（HTTP hooks） | official-public-docs-derived | Hook 处理器可指向 HTTP 端点；该通道与命令、MCP 工具、提示或子代理处理器并列，由 Hook 生命周期事件触发，请求与响应按 Hook 输入输出格式处理。 |
| doc_hook_common_handler_fields | Hook 处理器公共字段（Common fields） | official-public-docs-derived | 各类 Hook 处理器共享配置字段，与命令、HTTP、MCP 工具、提示/代理等特定字段分开；公共字段描述事件匹配、处理器位置与执行控制等通用配置。 |
| doc_hook_prompt_agent_handler_fields | Prompt / Agent Hook 处理器字段 | official-public-docs-derived | 提示型与代理型 Hook 的专用字段分组，用于描述提示或子代理处理器如何参与 Hook 事件；其专用字段与命令/HTTP/MCP 工具字段区分。 |
| doc_hook_io_exit_code_contract | Hook 输入输出与退出码契约（JSON input/output、Exit code output） | official-public-docs-derived | Hook 通过 JSON 输入接收事件上下文，并以退出码与 JSON 输出表达结果；退出码 0、2 及其他退出码分别对应继续、阻塞决策与其他处理路径。 |
| doc_hook_updated_input_validation | Hook updatedInput 输入校验：未知键丢弃、工具拒绝时阻断调用 | official-public-docs-derived | PreToolUse 与 PermissionRequest Hook 返回的 updatedInput 按 Claude 自身输入规则校验；未知键被移除，工具拒绝的输入会导致调用被拒绝；该字段用于改写工具参数，不替代权限审批。 |
| doc_subagent_frontmatter_and_settings_hooks | 子代理生命周期钩子：frontmatter 私有钩子与 settings 会话级钩子 | official-public-documentation-entry | 官方文档区分两种子代理钩子配置：代理 Markdown frontmatter 中的私有钩子，以及 settings.json 中覆盖主会话与子代理的会话级钩子；PreToolUse/PostToolUse 对子代理工具调用按主会话相同方式触发。边界：frontmatter 钩子通过 Agent 工具或 @-mention 派生为子代理，或经 --agent/agent 设置作为主会话运行时触发；主会话运行场景与 settings 钩子并存。 |
| doc_mcp_task_elicitation_question_dialog | MCP task elicitation question dialog and deferred answer | official-public-documentation-entry | A running task can open an elicitation dialog for input. With /tasks open the dialog stays hidden; declining answers the server, which decides whether the task continues. Outside interactive terminal sessions, some session types cancel the task instead of running elicitation hooks or SDK callbacks. |
| doc_worktree_non_git_vcs_hook_boundary | Non-git VCS: WorktreeCreate/WorktreeRemove hooks replace default git worktree logic | official-public-docs-derived | Official worktree boundary: for SVN, Perforce, Mercurial, or other non-git systems, WorktreeCreate and WorktreeRemove hooks provide custom creation and cleanup. Because the hook replaces default git behavior, `.worktreeinclude` is not processed under `--worktree`; local configuration files must be copied inside the hook script. |
| doc_hook_determinism_vs_skill_interpretation | Hook deterministic lifecycle execution versus skill instruction interpretation | official-document-derived-entry | Overview documentation: a hook fires on its lifecycle event without Claude deciding; a skill loads instructions that Claude interprets, so outcome can vary. Hooks are enforcement points; skills supply reasoning and reference material. |
| mod_event_middleware_observe_rewrite_answer | Mod event handler: observe unchanged, rewrite event copy, or answer in place via next middleware chain | official-doc-derived | Official Mod events documentation: an on() handler receives the $ API, event e and next; it observes by returning next(e), rewrites by passing a modified event copy, or answers itself. Handlers form a middleware chain before Claude Code native behavior runs. |
| doc_large_codebase_sessionstart_hook_plugin_recommendation | SessionStart hook maps launch directory to a repository-owned plugin recommendation | official-document-derived-entry | Official large-codebase documentation: after conventions live in plugins, a teammate in an unfamiliar tree may lack a signal for the area plugin. A SessionStart hook can read the launch directory from hook input, look it up in a committed path-to-plugin map, and print plain recommendation text to stdout; Claude Code adds that text to context before the first prompt. |
| doc_feature_hook_mcp_composition | Hook + MCP composition: event trigger invokes external action through MCP | official-public-docs-derived | A hook runs on a matching lifecycle event and can trigger external actions through MCP; the hook supplies event timing, while MCP supplies the external service connection. |
| entry_2_1_332_hook_wildcard_pattern_long_command_freeze | Permission rule or hook condition with several wildcards checked against a long command: freeze fixed | official-public-docs-derived | Official changelog fix: a freeze occurred when a permission rule or hook condition containing several wildcards was matched against a long command. The entry records the public matching-condition boundary and observed regression fix; it does not expose internal matcher implementation. |
| entry_2_1_332_hook_block_failure_turn_large_log_truncation | Hook block or failure with large log: turn/after-compaction log text shortened around 50,000 characters | official-public-docs-derived | Official changelog fix: a hook blocking or failing during a turn, or after /compact, could freeze and overflow context with a very large log; text over about 50,000 characters is now shortened. The boundary concerns retained hook failure diagnostic size, not hook command internals. |
| entry_2_1_332_fullscreen_footer_selected_text_hint_label | PromptHint hook hint omits selected-text hint when fullscreen footer has a right-hand label | official-public-docs-derived | Official changelog change: the hint received by a mod's PromptHint hook leaves out the hint for selected text when the fullscreen footer has a label on its right. This records hook input-content visibility boundary; mod rendering internals are not modeled. |
| entry_2_1_332_pretooluse_ask_reason_terminal_file_tools | PreToolUse hook ask reason now shown on terminal Read, Grep, Glob, Edit and Write permission prompts | official-public-docs-derived | Official changelog fix: a PreToolUse hook's reason for asking was not shown on terminal Read, Grep, Glob, Edit and Write prompts. The entry records hook decision-reason visibility on those file-tool permission prompts. |
| hook_exit_code_stdout_stderr | Hook 退出码、stdout 与 stderr 决策通道 | official-public-documentation | 命令钩子经 stdin 接收 JSON；退出码与 stdout/stderr 表达阻塞或非阻塞决策，事件专用 JSON 字段定义各事件支持的决策，stderr 可展示给 Claude。 |
| hook_specific_output_worktree_path | hookSpecificOutput.worktreePath 钩子返回工作树路径 | official-public-documentation | 事件专用钩子输出可提供 worktreePath；支持事件与字段范围以官方钩子参考为准，不从其他输出字段推断。 |
| hook_specific_output_additional_context | hookSpecificOutput.additionalContext 非错误对话上下文 | official-public-documentation | additionalContext 附加非错误反馈并延续对话；它补充阻塞决策理由，不替代拒绝原因或决策结果。 |
| doc_agent_view_notification_hook_agent_input_completed | Agent-view Notification hook: agent_needs_input and agent_completed background-session types | official-doc-derived | Official agent-view documentation: while agent view is open, a local background session needing input, finishing, or failing sends a notification through the configured terminal notification channel. The same Notification hook fires with the agent_needs_input or agent_completed type. Scheduled /loop sessions notify only when they need input. This entry records the documented hook type boundary, not an internal hook implementation. |

## MemoryFile

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| mem_agents_md | AGENTS.md 指令文件 | capability-derived | 供其他编码代理使用的指令文件；无 CLAUDE.md 时由 Claude Code 读取，可与 CLAUDE.md 同时加载 |
| mem_local_md | CLAUDE.local.md 本地私有指令 | capability-derived | 不纳入版本控制的项目私有偏好；与 CLAUDE.md 同级加载，建议加入 .gitignore |
| mem_topic_file | Auto Memory 主题文件 | capability-derived | 按主题拆分的记忆条目（user/feedback/project/reference）；启动不加载，按需由文件工具读取 |
| session_transcript_storage | Transcript 存储位置与保留配置 | configuration-documentation | 默认 ~/.claude/projects/<project>/<session-id>.jsonl；存储位置、项目目录名、保留天数与本地 GC 可经环境变量或 settings 配置；条目格式为内部实现，不建议脚本直接解析 |
| mem_memory_md_index | MEMORY.md 记忆索引文件 | local-markdown-files | 记忆目录索引，每条记忆一行；会话启动加载前 200 行或 25KB；详细笔记拆进主题文件，索引保持精简 |
| mem_frontmatter_timestamp | 记忆文件 frontmatter 与 modified 时间戳 | local-markdown-files | YAML frontmatter 记录记忆类型与 modified ISO8601 时间戳；时间戳标明事实新旧，供回读时判断时效性 |
| mem_subagent_memory | 子代理独立 Auto Memory 目录 | local-markdown-files | 主会话 auto memory 默认不载入子代理；fork 例外继承父对话与 system prompt；子代理自身记忆由 memory 字段开启，独立目录 |
| settings_state_dotclaude | ~/.claude.json 客户端自持状态文件（账号/MCP/项目信任/全局配置键） | configuration-documentation | 客户端自行写入，用户无需编辑；保存账号详情、MCP 服务器配置、每项目信任决策与 /config 写入的全局配置键 |
| mem_custom_directory | autoMemoryDirectory 自定义记忆目录设置 | configuration-documentation | settings.json 经 autoMemoryDirectory 指定记忆目录，取值须绝对路径或 ~/ 开头；项目级设置在工作区信任规则下生效；blockReadsOutsideWorkingDirectories 开启时不加载仓库设置所选目录 |
| mem_toggle_scope | Auto Memory 开关作用域与限制（/memory 切换 / autoMemoryEnabled / 环境变量） | configuration-documentation | 本地会话默认开启；自托管环境默认关闭；后台会话与被 Claude 会话派生的子会话内无法重新开启；/memory 切换写入用户设置，也可按项目关闭或经 CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 禁用 |
| mem_project_instructions_mode | 项目指令来源模式（claude-md / claude-md-and-agents-md / managed-only） | configuration-documentation | /config 中 Project instructions 决定优先读取 CLAUDE.md 还是 AGENTS.md；模式为 claude-md 或 managed-only 时不加载 AGENTS.md；版本与受限环境影响可用范围 |
| mem_symlink_import | CLAUDE.md 引用 AGENTS.md：@ 导入与符号链接约束 | configuration-documentation | CLAUDE.md 内 @AGENTS.md 先读导入文件再读其余指令；符号链接方案下 Edit/Write 拒绝穿链接写入；Windows 克隆场景建议使用导入而非链接 |
| setting_global_config_file | 全局配置键载体 ~/.claude.json（账号/MCP/项目状态/全局键） | configuration-documentation | ~/.claude.json 由 Claude Code 自持写入：账号详情、MCP 配置、每项目信任状态与 /config 全局配置键；全局配置键只能从此文件生效 |
| feat_memory_critical_warn | 内存临界占用告警与安全释放步骤 | capability-derived | 2.1.274 新增：内存使用进入临界时显示可见告警，给出释放内存或安全重启的步骤 |
| fix_path_scoped_rules_load_on_edit | Write/Edit 触发路径作用域规则与嵌套 CLAUDE.md 加载 | changelog-derived | 2.1.288 修复：Write 或 Edit 在路径作用域内创建或修改文件时，.claude/rules 与嵌套 CLAUDE.md 文件随之加载；此前仅 Read 触发。 |
| mem_review_md | REVIEW.md 代码评审指导文件 | configuration-documentation | 供 Code Review 遵循的仓库指导文件；只读取基准分支或默认分支上的 REVIEW.md，不采用 PR 自身改动带来的版本；与 CLAUDE.md 一起细化评审关注点。 |
| fix_feedback_transcript_redacted_json_lines | /feedback 导出 transcript 脱敏后 JSON 行有效性修复 | proprietary-all-rights-reserved | /feedback 保存到磁盘的 zip 中，会话 transcript 在密钥脱敏后不再包含无效 JSON 行。 |
| fix_plan_file_fork_rewind_copy_warning | Fork/Rewind 计划文件复制失败警告边界 | official-public-documentation | Fork 对话曾覆盖原对话计划文件；无法复制计划的 fork 或 rewind 现在显示警告，避免静默覆盖。 |
| fix_concurrent_claude_json_save_corrupt_report | 并发会话保存 ~/.claude.json 时不再误报损坏 | proprietary-all-rights-reserved | 另一个会话正在保存 ~/.claude.json 时，读取方曾报告配置损坏；修复避免并发保存期间的错误损坏判定。 |
| doc_subagent_memory_scope_field | Subagent `memory` persistent scope field (`user` / `project` / `local`) | official-public-documentation-entry | 子代理 memory 字段选择 user/project/local 持久记忆作用域并开启跨会话学习；该作用域与主会话 Auto Memory 目录分开建模。 |
| mem_rules_directory | .claude/rules/ 模块化规则文件目录 | official-document-derived-entry | 项目指令按主题拆分为 Markdown 规则文件；目录递归发现子目录；无 paths frontmatter 的规则启动时随 CLAUDE.md 同等优先级加载；任务专属指令应改用 Skill 以避免常驻上下文噪声。 |
| mem_path_scoped_rules | paths frontmatter 路径作用域规则 | official-document-derived-entry | 规则用 YAML frontmatter paths 字段限定匹配文件；Read/Write/Edit 或等价 Bash 读取触发；glob 模式相对规则基础目录解析；paths 是规则唯一读取字段；超出 1000 模式与 4 MiB 预算时按未展开字面量处理。 |
| mem_rules_symlink_share | 规则目录跨项目符号链接共享 | official-document-derived-entry | .claude/rules/ 目录支持符号链接以复用共享规则集；循环符号链接被检测并优雅处理；外部链接目录首次导入受项目信任与审批边界约束，用户级规则在非 Cowork 会话按个人配置信任加载。 |
| mem_additional_dir_claude_md | 附加目录 CLAUDE.md 加载开关 | official-document-derived-entry | --add-dir 默认不加载附加目录指令；CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1 时加载附加目录 CLAUDE.md、.claude/CLAUDE.md、CLAUDE.local.md 与 rules；paths 作用域规则除外；local 来源被 --setting-sources 排除时跳过 CLAUDE.local.md。 |
| mem_policy_scope_file | 托管策略 CLAUDE.md（macOS/Linux/Windows 系统路径） | configuration-documentation | 组织 IT/DevOps 管理的最宽作用域指令，按平台位于 macOS /Library/Application Support/ClaudeCode、Linux/WSL /etc/claude-code、Windows Program Files 路径；与用户级、项目级、本地级指令分层加载。 |
| mem_managed_claude_md_content_key | 托管 CLAUDE.md：managed-settings.json 的 claudeMd 内容键 | configuration-documentation | managed-settings.json 的 claudeMd 键可直接写入组织级指令，无需单独部署系统路径 CLAUDE.md；该内容只在托管/策略设置中生效，用户、项目或本地设置中的同名键无效。 |
| mem_claude_md_excludes_globs | claudeMdExcludes：按绝对路径 glob 跳过祖先 CLAUDE.md | official-document-derived-entry | claudeMdExcludes 以路径或 glob 模式跳过大型 monorepo 中无关的祖先 CLAUDE.md；模式按绝对路径匹配，可在用户、项目、本地或托管层配置，数组跨层合并；不能排除托管 CLAUDE.md。 |
| mem_at_path_import_depth | @path 导入语法：递归引用最多四跳 | official-document-derived-entry | CLAUDE.md 用 @path/to/import 导入附加文件；相对路径按引用文件解析而非工作目录，导入文件可递归引用，最大深度为四跳；含空格路径需反斜杠转义，引号包裹路径不会被导入。 |
| change_automemory_off_background_or_tool_spawned_session | Auto-memory 不能从后台会话或 Claude Code 自有工具启动的会话开启；关闭仍允许 | changelog-derived | /memory 的自动记忆开关改动：后台会话以及由 Claude Code 自有工具启动的会话不能开启 Auto-memory；在这些环境中关闭开关仍然有效。 |
| doc_context_agents_md_loads_in_place_of_claude_md | AGENTS.md 可在项目指令上下文中等位替代 CLAUDE.md 加载 | official-doc-derived | 会话启动时 CLAUDE.md、自动记忆、MCP 工具名与技能描述进入上下文；AGENTS.md 文件可在该项目指令位置替代 CLAUDE.md 加载，额外输出风格或 --append-system-prompt 文本仍按自身规则加入。 |
| doc_memory_import_at_path_recursive_depth | CLAUDE.md @path 导入支持递归路径与四跳深度 | official-doc-derived | CLAUDE.md 使用 @path/to/import 语法导入文件；相对路径相对当前导入文件解析，导入文件可递归继续导入，最大深度为四跳；含空格路径需反斜杠转义，引号包裹的路径不会被导入。 |
| doc_memory_project_instructions_file_selector | Project instructions 配置选择 CLAUDE.md、AGENTS.md 或二者共同加载 | official-doc-derived | 会话内 /config 的 Project instructions 可选择只读 CLAUDE.md、CLAUDE.md 与 AGENTS.md 共同加载、仅 AGENTS.md 或托管受限模式；默认在缺少 CLAUDE.md 及 CLAUDE.local.md 时读取 AGENTS.md。重复加载的 AGENTS.md 会被跳过。 |
| doc_memory_agents_md_hook_import_add_dir_difference | 设置读取的 AGENTS.md 与 CLAUDE.md 在 Hook、附加目录和外部导入审批上的差异 | official-doc-derived | 通过 Project instructions 读取的 AGENTS.md 不触发 InstructionsLoaded Hook；--add-dir 附加目录下其 AGENTS.md 不随 CLAUDE.md 加载；工作目录外 @path 导入需要项目已批准外部导入。CLAUDE.md 导入或符号链接到的 AGENTS.md 仍按普通导入规则触发对应行为。 |
| doc_memory_shared_file_cross_tool_migration | 跨编码工具共享 AGENTS.md 与 /init、/import 指令迁移边界 | official-doc-derived | 项目同时存在 CLAUDE.md 或项目指令设为 claude-md 时，可用 CLAUDE.md 内 @AGENTS.md 导入保持共享；符号链接也是可选方式。/init 读取 Cursor、Copilot 等规则并生成 CLAUDE.md，启用新版初始化标志后可纳入 AGENTS.md、Devin、Windsurf、Cline 规则；/import 复制指令并携带 MCP server、命令、子代理与技能。 |
| doc_memory_memory_command_file_view_edit | /memory 命令列出用户与项目记忆文件并支持打开新建和切换自动记忆 | official-doc-derived | /memory 列出 CLAUDE.md、CLAUDE.local.md 及其他用户/项目作用域记忆文件，包含尚未创建的文件；可切换自动记忆、打开自动记忆目录，选择不存在的文件先创建；GUI 编辑器可与会话并行使用，终端编辑器会接管终端直到退出。 |
| doc_rules_paths_frontmatter_file_scope | .claude/rules files with paths frontmatter scoped to matching files | official-document-derived-entry | Overview documentation: rules files under .claude/rules can use paths frontmatter so language- or directory-specific guidance loads only when Claude works with matching files; this keeps CLAUDE.md focused on core conventions. |
| doc_feature_claude_md_skill_composition | CLAUDE.md + Skills composition: always-on rules versus on-demand reference material | official-public-docs-derived | CLAUDE.md holds always-on project conventions; skills retain reference material loaded on demand when relevant, separating persistent rules from reusable specialized procedures. |
| entry_2_1_332_worktree_resume_rules_files_not_resent | CLAUDE.md and rules files sent only once after EnterWorktree or resume under .claude/worktrees | official-public-docs-derived | Official changelog fix: CLAUDE.md and rules files were sent to the model a second time in most cases after a session moved into a worktree under .claude/worktrees with EnterWorktree, or resumed there. The entry records memory/rules-file injection dedup boundary across worktree transitions. |
| mem_env_additional_dirs_claude_md | CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD 附加目录记忆加载 | official-public-documentation | 开启后加载 --add-dir 目录中的 CLAUDE.md、.claude/CLAUDE.md、CLAUDE.local.md 与匹配规则；带 paths 字段的路径作用域规则仍排除。 |
| mem_env_new_init | CLAUDE_CODE_NEW_INIT /init 交互式初始化流程 | official-public-documentation | 启用后 /init 询问要创建的 CLAUDE.md 文件、技能和钩子，经子代理探索并在写文件前呈现可审阅提案；变量只改变 /init 流程。 |
| setting_copy_on_select | copyOnSelect 关闭鼠标选择文本自动复制 | public-documentation-setting-no-source-code | Global config key in `~/.claude.json`; turns off automatic copying of mouse-selected text in fullscreen rendering and agent view. |
| setting_pr_status_footer_enabled | prStatusFooterEnabled 关闭页脚 PR 评审状态徽章与检查请求 | public-documentation-setting-no-source-code | Global config key; turns off the prompt footer PR review-status badge and the pull-request check behind it. |
| doc_large_codebase_rules_versus_per_directory_claude_md | Per-directory rules files versus layered CLAUDE.md: path-scoped rules complement directory conventions | official-doc-derived | Official large-codebase and rules documentation: per-subdirectory CLAUDE.md files carry directory conventions on demand, while .claude/rules files with paths frontmatter scope a rule to matching source files. The rules directory memory anchor already records paths frontmatter; this entry records the large-codebase distinction that rules attach to file-match paths instead of inheriting across directories the way layered CLAUDE.md memory does. |

## PermissionMode

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| perm_manual | 手动审批模式 Manual | capability-derived | 工作目录内工具调用按规则逐条提示审批；文件读取类工具对目录外路径仍提示 |
| perm_auto | 自动分类模式 Auto | capability-derived | 分类器替代用户决定多数权限提示；PermissionDenied 可经 retry 标记允许重试 |
| perm_plan | 计划模式 Plan | capability-derived | 先设计方案再编码；ExitPlanMode 提交计划待批准；恢复时满足条件可回到计划模式 |
| perm_bypass | 绕过权限 BypassPermissions | capability-derived | 跳过权限审批；由启动标志或 permissions.defaultMode 配置；恢复路径受规则约束 |
| perm_rule_allow | Allow 权限规则（免手动审批） | configuration-documentation | 规则命中后指定工具无需手动审批即可使用；规则按 deny→ask→allow 顺序求值，allow 不能从 deny 中切出例外 |
| perm_rule_ask | Ask 权限规则（每次确认） | configuration-documentation | 命中规则时每次调用都提示确认；与 allow 同优先级时，命中 ask 仍会提示，更具体的 allow 不能覆盖 |
| perm_rule_deny | Deny 权限规则（阻止调用） | configuration-documentation | 命中规则阻止工具调用；裸工具名会把工具从模型上下文中移除，作用域规则保留工具但拦截匹配调用；EndConversation 不可被 deny 移除 |
| perm_default | default 手动权限模式（Manual 别名） | configuration-documentation | 每个工具首次使用时提示审批；CLI/IDE/桌面称 Manual，manual 为接受的别名；与 auto（分类器审批）、plan、bypassPermissions 并列 |
| cli_restricted | --restricted 受限评测模式 | capability-derived | 共享机器评测 harness 驱动时使用：移除运行命令/代码的内置工具与 WebFetch（除非 --tools 单独命名）；文件工具限制在工作目录；仅加载托管与 --settings；拒绝 bypassPermissions 与云会话创建 |
| perm_bare_tool_removal | 裸工具名 Deny：整工具移出上下文 | capability-derived | 裸工具名如 Bash 的 Deny 规则把工具从模型上下文整体移除；会话中途加入则下一工具调用即不可用；作用域规则 Bash(rm *) 保留工具仅拦截匹配调用；EndConversation 例外不能被移除 |
| perm_workspace_trust | 工作区信任对话框与 allow 规则生效前提 | capability-derived | 项目 .claude/settings.json 的 allow 规则与 additionalDirectories 须先接受工作区信任；deny/ask 不受信任影响；仓库内信任按 git 根键定，worktree 用主检出根；非交互 -p 与 SDK 会话不弹对话框 |
| perm_hook_block_overrides | 阻塞型 Hook 优先于 Allow 规则 | configuration-documentation | PreToolUse Hook 退出码 2 在权限规则求值前阻止工具调用；即使存在 allow 规则，阻塞 Hook 仍生效；可配合 Bash allow 清单与 Hook 拒绝特定命令 |
| perm_rule_no_match_warning | 未匹配已知工具的规则启动告警 | configuration-documentation | Deny/Ask 规则工具名匹配不到已知工具时启动告警以捕捉拼写错误；含 _ 或 * 的工具名以及已被移除的工具名豁免检查 |
| feat_per_command_allowed_domains | 自动模式沙箱命令级 allowed_domains | configuration-documentation | Bash/PowerShell/Monitor 在带沙箱的自动模式下可按命令配置允许域名；命令所需主机单独评审并仅对该命令开放，其他主机拒绝 |
| setting_block_reads_outside | permissions.blockReadsOutsideWorkingDirectories 工作区外读阻断 | configuration-documentation | true 来自任一来源覆盖托管 false；v2.1.257 起 |
| setting_block_writes_outside | permissions.blockWritesOutsideWorkingDirectories 工作区外写阻断 | configuration-documentation | true 来自任一来源覆盖托管 false；v2.1.314 起 |
| setting_deny_instead_prompting | permissions.denyInsteadOfPrompting 拒绝替代提示 | configuration-documentation | true 来自用户设置或 --settings 覆盖托管 false；v2.1.319 起 |
| code_mode_perm_review | Code Mode 权限审查：分类器审查代码而非逐个工具调用 | capability-derived | auto/bypass 模式下分类器审查整段代码；运行时计算出的值（如搜索得到的路径）不可见；PreToolUse hook 可匹配 REPL 并从 tool_input.code 读取 JS；ask 规则可要求逐段代码审批 |
| perm_mode_tool_table | 各工具类型 Manual 模式审批行为表 | capability-derived | 只读文件/Grep 在工作区与附加目录内免审批；Bash 除内置只读命令外需确认；文件修改需确认；WebFetch 除预批准文档域名外需确认；WebSearch 需确认 |
| perm_pattern_depth | 规则模式匹配深度：锚定与 gitignore 语义 | configuration-documentation | 裸文件名按 gitignore 语义任意深度匹配；单段目录模式在 Allow 下只匹配 cwd 锚定位置，Deny/Ask 下任意深度匹配；绝对路径与 **/ 形状在各规则类型下深度一致 |
| perm_mcp_rule_pattern | MCP 工具规则命名：mcp__server__tool 与通配符 | configuration-documentation | 整服务器 mcp__<server>__*；单工具 mcp__<server>__<tool>；特殊字符转下划线；插件服务器用插件作用域形式；服务器名含 __ 或结尾 _ 时用通配符整名 |
| perm_plan_hook_approval | 计划模式 Hook/Mod 审批受限：只读外调用不被 allow 放行 | capability-derived | plan 模式下除 ExitPlanMode 外，PreToolUse 的 allow 对文件编辑等非只读调用无效；updatedInput 仍生效；Mod 的 tool.check 同样只能阻断不能放行 |
| perm_trust_key_scope | 工作区信任键定范围：仓库根 / 启动目录 / 主检出 | configuration-documentation | 仓库内信任绑定 git 根（子模块除外）；worktree 用主检出根；仓库外绑定启动目录及其子目录；家目录启动仅当会话有效不落盘；后台会话启动前同样检查信任 |
| perm_approval_save_scope | 永久审批规则落盘位置与有效期 | configuration-documentation | Bash 命令与 WebFetch 域名等永久审批写入仓库根 .claude/settings.local.json，worktree 解析到主检出；文件修改审批只持续到会话结束，不落盘 |
| perm_end_conversation_exempt | EndConversation 工具豁免裸名移除 | capability-derived | 除 EndConversation 外裸工具名 Deny 会把工具从上下文整体移除；Deny 规则不能移除 EndConversation，Ask 规则也不会对它提示 |
| perm_rule_specificity | 规则特异性不改变求值顺序：deny > ask > allow | configuration-documentation | 首个按顺序匹配的规则决定结果；宽 Deny 可覆盖窄 Allow，Allow 不能在 Deny 内开例外；Ask 与 Allow 之间同理 |
| set_allowed_providers | allowedProviders 托管设置：限定可用 API 提供商 | configuration-documentation | 托管设置键，限制机器可使用的 API 提供商：Anthropic API、自定义端点、Bedrock、Mantle、Vertex AI、Foundry、Claude Platform on AWS、Cloud gateway。 |
| feat_desktop_policy_blocks | desktop 策略块键（blockReadsOutsideWorkingDirectories / disableBypassPermissionsMode） | changelog-derived | Claude apps gateway Desktop 策略块支持的较新策略键：工作区外读阻断、禁用 bypassPermissions 模式。 |
| feat_auto_mode_default_start | 未配置权限模式时终端/VS Code 默认进入 auto mode | changelog-derived | 交互终端与 VS Code 会话在未配置权限模式时，各计划与提供商下默认以 auto mode 启动；permissions.defaultMode 仍可覆盖该默认。 |
| setting_available_models_match | availableModelsMatch 托管模型版本精确匹配规则 | configuration-documentation | 值为 exact 时 availableModels 条目仅允许所命名的模型版本；新版本在列入前保持阻断；2.1.283 新增 |
| setting_chrome_mcp_allow | allowClaudeInChromeWithManagedMcp 托管 MCP 下允许 Chrome 运行 | configuration-documentation | 托管设置：允许 claude --chrome 与独占 managed-mcp.json 并存；Chrome 被阻断时错误信息命名该设置；2.1.282 新增 |
| feat_permission_read_ask_again | 工作区外读取“本次允许、下次再问”审批选项 | capability-derived | 自动模式提示中新增 Yes, but ask again next time：允许单次工作区外读取，后续同类读取仍需审批 |
| fix_inline_script_sandbox | 内联脚本沙箱自动放行不再因等号重复审批 | capability-derived | 修复沙箱自动放行对 python3 -c、node -e 等内联脚本仅因包含 = 而每次请求审批的问题 |
| perm_accept_edits | acceptEdits 自动接受编辑模式 | capability-derived | acceptEdits 模式自动接受文件编辑，以及 mkdir、touch、mv、cp 等常见文件系统命令；适用路径限于工作目录和 additionalDirectories。 |
| perm_dont_ask | dontAsk 自动拒绝待审批调用模式 | capability-derived | dontAsk 自动拒绝所有否则需要提示的调用；AskUserQuestion、标记 requiresUserInteraction 的 MCP 工具、网络路径读取和组织设为 ask 的连接器，即使存在 allow 规则也会被拒绝。 |
| perm_compound_command | 复合命令子命令权限拆分规则 | configuration-documentation | 复合命令按 shell 操作符拆分为子命令；整条命令免提示要求每个子命令都被允许。审批复合命令时会为需要批准的子命令分别保存规则，单次最多保存 5 条。 |
| perm_symlink_path_matching | 符号链接请求路径与解析目标匹配规则 | configuration-documentation | 经符号链接访问文件时，权限规则分别匹配请求路径与解析目标；允许规则只在两者都匹配时生效，拒绝规则在任一匹配时生效。macOS/Linux 上经符号链接目录的 //、~/、/ 模式也作用于真实位置。 |
| fix_dangerous_rm_shell_wrapper_permission_bypass | bash -c / sh -c 包装脚本内危险 rm 权限检查绕过修复 | changelog-derived | 2.1.288 修复：bypassPermissions 模式或 shell allow 规则下，bash -c/sh -c 脚本内的危险 rm（如根目录或家目录）不再绕过审批；包装层不免除命令风险检查。 |
| fix_compound_command_mod_approval_managed | 复合命令嵌套权限规则与用户安装 Mod 审批在托管机上的保持修复 | changelog-derived | 2.1.289 修复：deny/ask 规则作用于复合 shell 命令嵌套片段时，不再被用户安装 Mod 在受管机器上的审批覆盖；边界：只修复规则与 Mod 审批优先级，不改变命令沙箱隔离。 |
| fix_read_deny_symlink_ide_mention | Read 拒绝规则覆盖 @提及与 IDE 符号链接选中文件 | changelog-derived | 2.1.289 修复：Read deny 规则现适用于消息 @ 提及、IDE 中修改或选择的符号链接文件，避免经由链接路径绕过读取审批。 |
| fix_bash_env_prefix_permission_rule | Bash 环境变量前缀与裸赋值命令的权限规则匹配修复 | changelog-derived | 2.1.289 修复：沙箱自动允许命令时，Bash deny/ask 规则不再漏掉环境变量前缀带展开值（如 TZ="$HOME" rm -rf build）或命令前裸变量赋值所包裹的命令；边界：只修正命令前缀匹配，不改变自动允许策略本身。 |
| feat_auto_mode_long_history_compact | 超长会话自动模式分类器容量不足时压缩兜底 | changelog-derived | 2.1.288 改进：会话长到客户端安全分类器无法逐条审查时，先压缩上下文，而不是对每次工具调用提示或失败。边界：属于 auto mode 兜底策略，不授予工具权限。 |
| fix_auto_mode_nonbash_permission_rule_mismatch | 自动模式拒绝非 Bash 工具时权限规则指向修复 | changelog-derived | 2.1.288 修复：自动模式拒绝非 Bash 工具时，不再把提示指向 Bash 权限规则；按实际被拒工具定位对应规则。 |
| fix_sandbox_heredoc_auto_allow_repeat_prompt | 沙箱自动允许下 heredoc 重复审批提示修复 | changelog-derived | 沙箱自动允许下，未加引号分隔符的 heredoc（如 python3 <<EOF）主体仅含纯文本和简单 $VAR 引用时，不再每次运行都要求审批。 |
| fix_bash_bashpid_arithmetic_permission_prompt | BASHPID 算术赋值 Bash 权限静默放行修复 | changelog-derived | Bash 权限检查在 BASHPID 赋值且值会被 shell 当作算术求值前提示，不再静默放行。 |
| fix_chrome_allowed_site_screenshot_read_prompt | Chrome 已允许站点截图与页面读取重复询问修复 | changelog-derived | 自动模式不可用（disableAutoMode 或旧模型）时，已允许站点的 Claude in Chrome 截图和页面读取不再每次询问；输入、导航与 JavaScript 仍需询问。 |
| improve_permission_prompt_oldest_first | 等待中的权限提示按最早优先展示，倒计时提示仍置顶 | changelog-derived | 2.1.289 改进：等待中的权限提示按最早请求优先排列，新提示不再覆盖正在阅读的旧提示；带倒计时的提示仍保持打开在顶部。边界：仅调整提示队列展示顺序，不改变 allow/ask/deny 规则求值或审批结果。 |
| cap_subagent_permission_inheritance | 子代理 permissionMode 随主会话模式继承与覆盖规则 | configuration-documentation | 子代理未设置权限模式时继承主会话模式；bypassPermissions、auto、plan 等主会话模式会覆盖子代理定义中的部分 permissionMode 值，dontAsk 仅拒绝会触发提示的调用。边界：继承只处理模式选择，allow/ask/deny 规则仍按主会话规则栈求值。 |
| feat_bare_session_minimal_semantics | --bare 最小会话语义：仅命令行 MCP、无后台任务与系统提醒 | configuration-documentation | --bare 会话只连接命令行显式命名的 MCP 服务器，不加载系统提醒与后台任务；shell 超时停止而不是转入后台运行。边界：最小会话仍遵守工具权限、网络与模型提供商边界，不成为无审批隔离模式。 |
| fork_mode | Fork mode 子代理分叉模式（CLAUDE_CODE_FORK_SUBAGENT） | public-configuration-flag | 控制子代理是否以后台分叉方式启动；默认为开启，关闭后 Claude 可等待子代理完成。 |
| agent_type_allowlist | Agent(agent_type) 子代理类型白名单 | public-permission-configuration | 限制可派生子代理类型的工具配置语法；未列入白名单的类型请求会失败。 |
| perm_rule_tool_name_glob | 工具名通配规则：全工具名匹配；`*` 匹配全部工具，`mcp__*` 匹配全部 MCP 工具 | configuration-documentation | Deny/Ask 规则的工具名位置接受 glob：模式必须匹配完整工具名；`*` 匹配每个工具，`mcp__*` 匹配所有服务器上的 MCP 工具。裸名 glob Deny 与裸工具名一样把工具移出上下文；EndConversation 在仍有其他工具时不能被移除。 |
| feat_vscode_permission_rules_dialog | VS Code Permission rules 规则对话框 | proprietary-all-rights-reserved | VS Code 权限规则对话框列出规则并可在 user、project、local 设置中增删；启动选项、会话临时规则与托管规则保持只读。 |
| fix_bash_permission_variable_prefix_sandbox | Bash 权限规则环境变量前缀与自动沙箱匹配修复 | proprietary-all-rights-reserved | 修复沙箱自动允许命令时，Bash deny/ask 规则漏掉环境变量前缀后展开命令；裸变量赋值出现在命令前的规则跳过问题也一并修复。 |
| mcp_oauth_scope_reauth_prompt | 工具调用期间 MCP 服务器请求更多 OAuth scope 时触发重新认证提示 | changelog-derived | 官方 changelog：MCP 服务器在工具调用过程中要求追加 OAuth 授权范围时，客户端给出重新认证提示；该边界作用于 MCP 授权范围与工具调用之间。 |
| permission_mode_plan_shift_tab_announcement | 批准计划时播报新权限模式；Shift+Tab 切换同样播报 | changelog-derived | 官方 changelog：批准计划后，屏幕阅读器会播报当前新权限模式；使用 Shift+Tab 切换权限模式时也触发该播报。 |
| allowed_providers_managed_setting | 托管设置 `allowedProviders`：限制机器可用 API 提供方（Anthropic、自定义端点、Bedrock、Mantle、Vertex、Foundry、AWS Claude Platform、Cloud 网关） | configuration-documentation | 官方 changelog：`allowedProviders` 托管设置限定机器可使用的 API 提供方；枚举覆盖 Anthropic API、自定义端点、Bedrock、Mantle、Vertex AI、Foundry、AWS 上的 Claude Platform 与 Cloud 网关。 |
| per_command_allowed_domains_auto_mode | 自动模式沙箱下 Bash/PowerShell/Monitor 按命令配置 `allowed_domains`：仅为该命令评审并开放所需主机 | changelog-derived | 官方 changelog：自动模式带沙箱时，Bash、PowerShell 与 Monitor 可按命令设置 `allowed_domains`；命令所需主机随命令一起评审并单独开放，其他主机被拒绝。 |
| fix_bash_rule_env_var_prefix_expanded_value | 环境变量前缀展开值命令的 Bash deny/ask 规则缺失修复 | official-public-changelog | 沙箱自动允许下，命令带环境变量前缀且变量值被展开时，Bash deny/ask 规则不再缺失；变量前缀不绕过命令规则。 |
| fix_bash_rule_bare_variable_assignment_before_command | 命令前裸变量赋值跳过 Bash 规则修复 | official-public-changelog | 沙箱自动允许下，命令前裸变量赋值不再导致 Bash deny/ask 规则被跳过；赋值前缀不改变命令主体判定。 |
| fix_fork_subagent_keeps_plan_dontask_mode | Fork 子代理继承父会话计划/dontAsk 权限模式 | official-public-changelog | Fork 子代理继承父会话计划模式与 dontAsk 模式，且不能自行退出计划模式；权限模式沿委派链路传递。 |
| fix_background_subagent_permission_prompt_tool | 后台子代理权限请求走提示工具修复 | official-public-changelog | claude -p --permission-prompt-tool 场景下，后台子代理权限请求进入提示工具，不再被自动拒绝。 |
| fix_sandbox_inline_script_equals_approval | 内联脚本含等号不再触发重复沙箱批准 | official-public-changelog | 沙箱自动允许下，python3 -c、node -e 等内联脚本不再仅因包含 = 就每次请求批准；批准判定基于命令实际风险。 |
| agent_team_experimental_flag | Agent Teams 实验开关 `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` | official-document-feature-entry | Agent Teams 默认关闭，可通过环境变量或 settings.json 开启；用于多会话任务共享、代理间消息和集中管理。 |
| feat_permission_refuse_skipped_rule_reason | /permissions 拒绝启动即跳过的规则并说明原因 | official-public-documentation-entry | 权限规则若下次启动会被跳过（例如未指定工具名的 rm -rf），/permissions 拒绝该规则并展示原因。 |
| entry_2_1_332_plan_mode_unjudgeable_command_approval | Plan mode asks approval instead of refusing unjudgeable command | official-document-derived-entry | 桌面应用 Code 标签页与 VS Code 的计划模式中，当自动模式安全检查无法判断命令时，改为请求批准而不是直接拒绝。 |
| entry_2_1_332_destructive_question_pgup_home_no_selection | PgUp and Home choose No on destructive questions from agent view | official-document-derived-entry | 在代理视图的 /clear 等破坏性问题中，PgUp 与 Home 键选择 No。 |
| perm_rule_hook_deny_ask_precedence | 权限规则优先：PreToolUse Hook 不能绕过 deny/ask 规则 | proprietary-all-rights-reserved | PreToolUse Hook 决策不绕过权限规则；匹配的 deny 规则仍阻断调用，匹配的 ask 规则仍提示审批，即使 Hook 返回 allow 或 ask。 |
| doc_subagent_disable_definition | Agent(subagent-name) deny 规则禁用指定子代理 | official-public-documentation-entry | 在 permissions.deny 中使用 `Agent(subagent-name)` 可禁用内置或自定义子代理；也可用 `--disallowedTools`；要阻止任何子代理，需拒绝 Agent 工具本身。 |
| doc_powershell_bash_deny_rule_link | Windows Git Bash 下 Bash deny 规则同时关闭 PowerShell 工具的联动边界 | official-public-documentation-entry | Windows 安装 Git Bash 时，拒绝 Bash 也会在会话内关闭 PowerShell 工具；裸 `Bash` 或 `Bash(git push *)` 等作用域规则、设置文件与 `--disallowedTools` 均适用；Bash 规则本身不限制 PowerShell，PowerShell 有独立权限规则。 |
| doc_perm_compound_command_separators | Bash 复合命令分隔符与逐条放行规则 | configuration-documentation | Bash 规则识别 &&、\|\|、;、\|、\|&、& 与换行等命令分隔符；复合命令要无提示运行，每个子命令都需匹配允许规则或属于只读命令，单条前缀规则不会放行整条复合命令。 |
| doc_perm_agent_subagent_rule | Agent(AgentName) 子代理权限规则 | configuration-documentation | Agent(Explore)、Agent(Plan) 或 Agent(自定义名称) 规则控制可用子代理；可加入 deny 数组，或通过 --disallowedTools CLI 标志禁用指定代理。 |
| doc_perm_cd_directory_rule | Cd 目录切换规则边界 | configuration-documentation | Cd 规则约束用户执行的 /cd 命令目标目录；Cd 不是模型可调用工具；裸 Cd deny 关闭整个 /cd，Cd(<path>) deny 拦截匹配目标，符号链接跳转路径也纳入检查。 |
| doc_perm_read_only_bash_commands | 内置只读 Bash 命令免提示集合与例外 | official-public-documentation-entry | ls、cat、echo、pwd、head、tail、grep、find、wc、which、diff、stat、du、cd 及只读 git 形式为内置只读命令；集合不可配置，可由 ask/deny 规则要求提示；写能力标志、未引用 glob 或其他守护进程场景仍可能提示。 |
| doc_perm_powershell_alias_ast_compound_rule | PowerShell 规则别名规范化、AST 解析与复合命令逐子命令检查 | official-public-documentation-entry | PowerShell 规则形态与 Bash 相同；常见别名先规范化为 cmdlet，匹配大小写不敏感；AST 解析管道、分号与 PowerShell 7+ 的 &&/\|\|，复合命令中每个子命令都需允许。 |
| doc_settings_list_merge_ordered_special_keys | 列表型设置合并规则与 fallbackModel/modelPicker 等特殊有序键例外 | official-doc-derived | 同一列表键（如 permissions.allow）在多个设置文件中会合并而非择一；fallbackModel 作为有序链路取最高优先级文件整体值，modelPicker 携带 replace 标志且不合并行。条目记录公开设置优先级与合并口径。 |
| doc_fork_mode_deny_agent_fork_boundary | Fork 模式关闭边界：Agent(fork) deny 规则与 CLAUDE_CODE_FORK_SUBAGENT=0 | official-public-documentation-entry | 官方文档记录两种关闭 Claude 自行启动 fork 的路径：拒绝 Agent(fork) 只阻止自动 fork 派生，环境变量关闭 fork 模式；fork 模式自 v2.1.302 默认开启，交互式终端场景自 v2.1.232 默认开启。边界：本条目记录公开开关与等待行为约束，不记录未公开内部派生策略。 |
| doc_perm_compound_unparseable_trailing_operator | 复合命令尾部空操作数不可解析时不拆分匹配 | official-document-derived-entry | 官方权限文档：当 `&&` 或 `\|\|` 后没有命令（如 `npm test &&`），命令视为不可解析；不会拆成子命令做 allow 规则匹配，因此前缀规则不能放行该命令。 |
| glossary_permission_rule | Permission rule: allow/ask/deny entry matched by tool name and argument pattern | official-doc-derived | Official glossary: rules evaluate deny→ask→allow with first match winning; permission rules are fine-grained controls layered above the broader permission mode. Existing rule records cover name wildcards and input-parameter matching. |
| entry_2_1_332_auto_mode_missing_mode_managed_platforms | Bedrock Mantle, Agent Platform and Foundry sessions start in auto mode without a set mode | official-changelog-derived-entry | Changelog 2.1.332: terminal and VS Code sessions moved to Sonnet 5 or 5.5 on Bedrock Mantle, Google Cloud Agent Platform and Foundry start in auto mode when no mode is set; disableAutoMode set to disable stops this behavior. Records platform permission-mode default, not model weights or account credentials. |
| setting_skip_dangerous_mode_permission_prompt | skipDangerousModePermissionPrompt: suppress confirmation before entering bypassPermissions | official-document-derived-entry | Official settings-reference: skipDangerousModePermissionPrompt=true skips the confirmation dialog before a session enters bypassPermissions, whether via --dangerously-skip-permissions or defaultMode. The dialog normally appears; an untrusted repository cannot skip it. Background sessions count only user and managed settings. This records the confirmation-skip boundary, not a bypass mechanism. |
| entry_2_1_332_managed_platform_auto_mode_disable_setting | disableAutoMode: stop Bedrock Mantle, Agent Platform and Foundry sessions starting in auto mode | official-public-docs-derived | Official changelog boundary: terminal and VS Code sessions moved to Sonnet 5 or 5.5 on Bedrock Mantle, Agent Platform and Foundry start in auto mode when no mode is set; set disableAutoMode to "disable" to stop that default. This records the managed-platform mode configuration and does not change local permission-rule semantics. |
| doc_agent_view_dispatch_default_flags | Agent-view dispatch defaults for permission mode, model, effort, agent, restricted and skip-permissions flags | official-public-docs-derived | Official agent-view documentation: opening claude agents with --permission-mode, --model, --effort or --agent sets defaults for every dispatched session; --effort accepts the top-level flag values including ultracode. --agent selects the subagent used when the dispatch prompt does not name one; it defaults to the agent setting or the built-in catch-all claude agent, and a subagent named in the prompt overrides both. --dangerously-skip-permissions is shorthand for bypassPermissions; --allow-dangerously-skip-permissions keeps bypassPermissions available in each Shift+Tab cycle without starting in that mode; --restricted starts every dispatched session in restricted mode. |
| doc_setting_switch_models_on_flag | switchModelsOnFlag chooses automatic fallback versus pausing after a flagged request | official-doc-derived | Official settings-reference: when a safety classifier flags a request, true switches to the fallback model and continues; false pauses an interactive session so the user can switch or edit the prompt. In a context without a dialog, such as a -p run, the flagged request ends as an error. |

## Plugin

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| plugin_bundle | 插件打包单元 | capability-derived | 聚合 Skills、代理、Hooks、MCP Server；可按本地路径加载，账号级插件可经 ListPlugins/SearchPlugins 检索 |
| plugin_manifest | 插件清单 .claude-plugin/plugin.json | configuration-documentation | JSON 清单定义插件名称、版本、描述等元数据；插件目录聚合 skills、agents、hooks、hooks module、MCP servers 等组件为一体 |
| plugin_marketplace | 插件市场 marketplace.json 目录仓库 | configuration-documentation | 市场是带 .claude-plugin/marketplace.json 的目录仓库，列出插件及获取地址；属目录而非托管商店；按名称安装如 commit-commands@claude-plugins-official |
| feat_plugin_configure | claude plugin configure 插件选项查看与 stdin 写入 | changelog-derived | 命令展示插件选项及未设置项；--values-stdin 从标准输入读取并保存新值。 |
| feat_plugin_install_config | plugin install --config 安装期配置捆绑 MCP 服务器 | changelog-derived | <server>.<key>=<value> 语法在安装时设置 .mcpb 捆绑 MCP 服务器自身配置，无需进入 /plugin → Configure。 |
| plugin_install_registry_only | 插件安装来源限制：拒绝 git/文件夹 npm 源，依赖仅取 registry 包 | configuration-documentation | 2.1.287 起插件安装拒绝 npm 来源中的 git 仓库或本地文件夹；插件依赖只从 registry 包安装 |
| feat_plugin_test_stale_mod_setting | plugin test 远程 Mod 开关陈旧保存设置误报修复 | changelog-derived | 2.1.288 修复：claude plugin test 只读到过期保存设置时，不再把 Mod 报告为远程关闭。边界：测试命令读取状态修正，不改变 Mod 安装或授权。 |
| fix_mod_stale_view_button_action | Mod 旧视图按钮偶发执行其他按钮动作修复 | changelog-derived | Mod 按钮在 Claude Code 重启前绘制的视图上偶发执行其他按钮动作；修复旧视图按钮动作绑定。 |
| fix_plugin_pane_unparsable_diff_plain_code | 插件面板不可解析 diff 降级为普通代码绘制修复 | changelog-derived | 插件面板中一个 Code 元素持有无法解析的 diff 时不再空白；该元素降级为普通代码绘制。 |
| fix_plugin_dir_configure_options_missing | --plugin-dir 插件 /plugin 配置选项入口缺失修复 | changelog-derived | 通过 --plugin-dir 加载的插件在 /plugin 中不再缺失 Configure options 配置入口。 |
| fix_plugin_install_github_https_fallback | 无 SSH Key 机器 GitHub 源插件安装 HTTPS 回退修复 | changelog-derived | 无 GitHub SSH Key 的 macOS/Linux 机器上，GitHub 源插件安装不再失败；克隆回退 HTTPS 并打印提示。 |
| fix_marketplace_ssh_https_both_errors | 插件市场 SSH 与 HTTPS 失败错误同时展示修复 | changelog-derived | owner/repo 插件市场 SSH 与 HTTPS 都失败时，不再只显示第二次尝试错误；两种错误都展示，并优先展示传输层错误。 |
| fix_plugin_async_handler_session_end | 插件界面处理器异步抛错结束监督/后台会话修复 | changelog-derived | 2.1.289 修复：插件 on-screen handler 异步抛错时，不再结束监督会话与后台会话。边界：隔离插件界面异常，不授予插件中断会话生命周期的权限。 |
| fix_plugin_pane_invalid_url_render | 插件面板 localhost、@路径、大写主机与 file: 路径空白渲染修复 | changelog-derived | 2.1.289 修复：链接使用 localhost、路径中的 @、大写主机名或 file: 路径时，插件面板不再绘制空白。边界：只修正链接渲染识别；不安全文件或网络访问仍受既有插件与权限策略约束。 |
| fix_mod_client_fault_isolation | Mod Client 绘制失败独立隔离并触发 ui.fault | changelog-derived | 2.1.289 修复：Mod Client 在绘制期间失败时只隔离自身，不再拖垮周围 Mod 绘制；失败以 ui.fault 形式暴露。边界：故障隔离作用于界面组件，不改变 Mod 的后台逻辑或数据访问范围。 |
| fix_mod_region_growth_interface_error | 无高度 Mod 区域持续增长导致接口错误结束会话修复 | changelog-derived | 2.1.289 修复：未保留高度的插件区域持续增长时，不再引发 unrecoverable interface error 并结束会话。边界：修正布局尺寸边界处理，不扩展插件可写入的界面区域。 |
| fix_plugin_background_task_stale_row | 后台任务对话框全屏时插件提示行陈旧副本修复 | changelog-derived | 2.1.289 修复：Background tasks 对话框处于全屏状态时，插件在提示行上方显示的行不再保留陈旧副本。边界：属于插件界面刷新问题，不改变后台任务生命周期、通知或审批顺序。 |
| fix_plugin_box_border_style_launch_crash | 插件 Box 使用终端未知边框样式导致启动冻结或强退修复 | changelog-derived | 2.1.289 修复：插件绘制 Box 且边框样式不被终端识别时，不再在启动阶段冻结或强制退出。边界：处理终端渲染兼容，不扩展插件可调用的安全权限或外部工具范围。 |
| fix_plugin_text_control_row_overdraw | 制表符、转义与 C1 控制字符文本覆盖下方行修复 | changelog-derived | 2.1.289 修复：含制表符、孤立转义序列、C1 控制字符，或短文本同时含制表符与 CRLF 行尾时，不再绘制覆盖相邻行。边界：修正终端文本布局，不改变插件内容语义或权限规则。 |
| fix_plugin_right_aligned_pane_close_mark | Mod 面板或带区右对齐内容与关闭标记重叠修复 | changelog-derived | 2.1.289 修复：Mod pane 或 band 中的右对齐内容不再绘制到关闭标记或 [-] 下方；关闭标记与终端边缘保留一列间距。边界：仅调整界面边距，不改变 Mod 加载、卸载或工具授权。 |
| fix_mod_band_failure_reason_layout | Mod 带区绘制失败原因提示与相邻卡片避让修复 | changelog-derived | 2.1.289 修复：Mod band 绘制失败时，作者可见的失败行命名对应 Mod 且说明未绘制内容；失败带区不再短暂要求下方卡片避让。边界：失败隔离与诊断提示，不代表插件功能获得额外授权。 |
| improve_plugin_marketplace_error_clarity | 插件市场被忽略或拒绝原因与处理建议的清晰提示改进 | changelog-derived | 2.1.289 改进：插件市场错误信息用直白语言说明市场为何被忽略或拒绝，以及下一步应如何处理。边界：错误提示改进，不自动放宽市场来源、依赖安装或托管策略限制。 |
| improve_plugin_dependency_install_retry | 插件依赖未安装状态标注与未完成安装重试改进 | changelog-derived | 2.1.289 改进：插件列表标注哪些依赖尚未安装；更新插件时会重试此前未完成的安装。边界：依赖仍只按注册表包安装，不接受 git 仓库或本地文件夹作为 npm 依赖来源。 |
| fix_mod_render_row_throw_engine_fallback | Mod ui.render 行抛错时引擎回退绘制自有行 | changelog-derived | changelog 修复：Mod 的 ui.render 钩子写出使行绘制抛错的值时，引擎不再结束会话，改为由自身绘制该行并隔离失败区域。边界：记录渲染失败隔离行为，不收录 Mod 内部绘制实现或未公开接口细节。 |
| fix_plugin_validate_clean_plugin_json | plugin validate 不再误判官方市场插件并列出干净 plugin.json | changelog-derived | changelog 修复：claude plugin validate 在官方市场自身插件场景下不再跳过或误报；--json 输出可列出解析干净的 plugin.json 条目。边界：仅描述清单校验命令的公开行为，不推断插件市场内部审核流程。 |
| fix_plugin_component_failure_message | 插件失败组件展示携带的失败原因而非空 Error | changelog-derived | changelog 修复：插件界面组件失败且错误未携带消息时，不再只显示 Error 或空白；界面保留可追溯的失败来源与原因提示。边界：只记录用户可见失败提示口径，不收录插件运行时内部异常结构。 |
| fix_mod_client_region_persistent_failure | Mod Client 区域单次绘制抛错后不再整会话持续失败 | changelog-derived | changelog 修复：Mod Client 在终端绘制过程中抛错后，对应区域不再整段会话保持失败；后续绘制可恢复并隔离已失败的客户端区域。边界：属于前端区域故障恢复行为，不暴露 Mod Client 内部状态模型。 |
| plugin_subagent_ignored_config_fields | 插件子代理忽略 hooks / mcpServers / permissionMode | configuration-documentation | 官方子代理文档：出于安全原因，插件子代理不支持 hooks、mcpServers 与 permissionMode，加载时这些字段被忽略。需要这些能力时，应把代理文件复制到 .claude/agents 或 ~/.claude/agents；插件级能力则应放入插件 hooks/hooks.json 与 .mcp.json。 |
| feat_plugin_npm_pack_ignore_scripts_integrity | 插件 npm 源安装：npm pack --ignore-scripts 抓取并校验完整性，安装脚本不执行 | changelog-derived | 来自 npm 源的插件包以 npm pack --ignore-scripts 方式抓取并做完整性校验；包安装脚本不再随安装流程执行。 |
| fix_plugin_install_id_collision_refused | 插件安装 ID 近似冲突拒绝规则 | proprietary-all-rights-reserved | 插件 ID 仅以点、连字符、@ 或大小写区分时，安装不得落入另一插件缓存或数据目录；检测到冲突后拒绝安装。 |
| fix_plugin_missing_version_restores_installed | 无版本插件缓存缺失时保留已安装版本规则 | proprietary-all-rights-reserved | 未声明版本的插件在缓存文件缺失时，不再静默恢复来源最新提交，而是保留已安装版本。 |
| fix_plugin_cache_miss_config_directory_move | 插件与市场配置目录迁移后的 cache-miss 修复 | proprietary-all-rights-reserved | home 或配置目录移动后（如绑定挂载 devcontainer），用户插件和市场不再因 cache-miss 加载失败。 |
| fix_plugin_eval_git_minimum_version | plugin eval 要求 Git 2.31 或更高版本规则 | proprietary-all-rights-reserved | 已安装 Git 时，claude plugin eval 要求 Git 2.31 或更高；旧版本 Git 运行会被拒绝并提示所需版本。 |
| fix_plugin_local_marketplace_reload | 本地文件夹市场插件 stale 副本与符号链接热重载修复 | proprietary-all-rights-reserved | plugin list、plugin eval、plugin update 不再展示本地文件夹市场安装插件的陈旧副本；符号链接 --plugin-dir 支持热重载。 |
| fix_plugin_pane_url_render | 插件面板 localhost、@、大写主机与 file: 链接渲染修复 | proprietary-all-rights-reserved | 插件面板链接使用 localhost、路径含 @、大写主机名或 file: 路径时不再空白绘制。 |
| fix_plugin_mod_unsupported_border_fault | Mod 不支持边框样式启动冻结与故障隔离修复 | proprietary-all-rights-reserved | Mod 绘制终端不认识的 Box 边框样式时不再冻结或强制退出；故障组件单独失败并给出可读原因。 |
| fix_plugin_async_handler_region_height_end | 插件异步处理器与无高度区域导致会话结束修复 | proprietary-all-rights-reserved | 插件屏幕处理器异步抛错时，监督与会话代理不再结束；无高度且持续增长的插件区域不再造成接口错误结束会话。 |
| fix_plugin_uninstall_case_id_collision | 插件卸载大小写 ID 碰撞移除其他插件修复 | proprietary-all-rights-reserved | 两个插件 ID 仅大小写不同且被卸载插件缺少 enabledPlugins 条目时，不再移除另一个插件及其选项和密钥。 |
| plugin_manage_installed_version_row | Manage plugins 插件管理行显示已安装版本 | official-document-feature-entry | VS Code 的 Manage plugins 管理列表行展示插件已安装版本，便于区分本地与市场版本状态。 |
| feat_plugin_optional_dependencies | 插件清单 optionalDependencies 可选依赖声明 | official-public-documentation | 插件清单可声明 optionalDependencies；被列出的插件可作为依赖安装，也可单独禁用或卸载。 |
| fix_plugin_partial_folder_missing_components | 插件更新中断残留目录与技能/组件缺失修复 | official-public-documentation | 中断或失败的插件更新曾留下部分目录，后续加载时技能等组件缺失；修复目标是避免残留目录导致组件不全。 |
| fix_plugin_temp_cache_folders_cleanup | 插件缓存 temp_* 临时目录堆积清理规则 | official-public-documentation | 下载插件未能复制到位时，~/.claude/plugins/cache 下 temp_* 文件夹会堆积；该修复覆盖临时缓存目录清理。 |
| entry_2_1_289_plugin_marketplace_sparse_git_subdir_http_fix | plugin marketplace sparse and git-subdir plain http transport install fix | official-public-document-entry | 修复 marketplace add --sparse 与 git-subdir 插件安装在仓库经 plain http 提供时被“http 传输不允许”阻断的问题；仅记录安装来源边界修复。 |
| entry_2_1_332_plugin_manage_installed_version_row | Manage plugins row shows installed plugin version | official-document-derived-entry | 插件管理列表行展示已安装插件版本，便于识别当前安装版本。 |
| doc_workflow_plugin_distribution | 经插件分发工作流（Distribute a workflow in a plugin） | official-public-docs-derived | 工作流可打包进插件进行分发；插件清单与安装渠道负责交付，工作流脚本本身仍运行于代理编排环境。 |
| fix_plugin_marketplace_plain_error_reason_and_action | 插件市场被忽略或拒绝时用普通语言说明原因与处理方式 | changelog-derived | 插件市场加载失败或被拒绝时，错误提示原先不够明确；改进后直接说明市场为何被忽略或拒绝，以及下一步应如何处理。 |
| change_plugin_install_npm_git_folder_refuse_registry_deps | 插件安装拒绝 npm 源中的 Git 仓库或文件夹，依赖仅取注册表包 | changelog-derived | 插件安装规则改动：npm 来源如果是 Git 仓库或文件夹会被拒绝；插件依赖只从注册表包安装。 |
| entry_2_1_329_marketplace_auto_update_status_row | /status：Marketplace auto-update 行列出托管市场及其不自动更新原因 | official-document-derived-entry | /status 的 Marketplace auto-update 行命名受托管且不自动更新的插件市场，并说明原因；该状态用于市场更新策略诊断。 |
| entry_2_1_323_plugin_engines_claude_code_version_range | plugin.json engines["claude-code"]：版本范围外插件不安装、更新或加载 | official-document-derived-entry | 插件清单 engines["claude-code"] 声明兼容版本范围；范围外插件不会被安装、更新或加载，安装与更新选择最适合的最新版本。 |
| plugin_publish_distribution | Plugin publish distribution: marketplace listing, folder/zip share and per-marketplace auto-update | official-doc-derived | Official publish documentation: a plugin reaches users through a marketplace catalog, a sent folder, or a .zip; the plugin name and version are permanent release boundaries. Auto-update is a per-marketplace user-side background setting. This entry records public distribution routes only, not marketplace ranking, license, or compatibility claims. |
| plugin_dependency_semver_range | Plugin dependency version range: semver constraint, marketplace resolution and cross-marketplace allowlist | official-doc-derived | Official dependencies documentation: a bare dependency string follows the version supplied by its marketplace; an object pins name, semver range such as ^2.0 or ~2.1.0, and optional marketplace. Pre-release ranges require an explicit pre-release suffix; cross-marketplace resolution follows an allowlist. |
| doc_plugin_workflow_namespaced_command | Plugin workflow namespaced command: `<plugin-name>:<workflow-name>` | official-public-docs-derived | Official workflows documentation: plugin workflows are placed in the plugin-root `workflows/` directory or referenced by the plugin manifest `workflows` field. Plugin workflows are namespaced by plugin name: a plugin named `acme-tools` whose script `meta.name` is `release-audit` runs as `/acme-tools:release-audit`. |
| doc_large_codebase_on_demand_skills_plugins_central_conventions | Centralize stale layered conventions in on-demand skills and centrally owned plugins | official-document-derived-entry | Official large-codebase documentation: as per-directory CLAUDE.md files drift, conventions and reference material should move out of always-loaded instructions into mechanisms that load on demand. Skills hold reference material relevant to a task; plugins are versioned bundles of skills, hooks and commands owned centrally by the team maintaining the repository setup. |
| doc_large_codebase_lsp_code_intelligence_plugin | Large-codebase LSP code-intelligence plugin lookup boundary | official-public-docs-derived | Code-intelligence plugins connect Claude to a language server so symbol definitions and callers are found through LSP navigation instead of broad file scans; each developer machine still needs the language-server binary for that language. |
| entry_2_1_332_plugin_cache_temp_folders_copied_into_place | temp_* folders no longer pile up in ~/.claude/plugins/cache after a downloaded plugin cannot be copied into place | official-public-docs-derived | Official changelog fix: temporary folders prefixed temp_* accumulated in ~/.claude/plugins/cache when a downloaded plugin could not be copied into place. The entry records plugin installation cache cleanup boundary; filesystem copy internals are not modeled. |
| doc_setting_enabled_plugins | enabledPlugins maps plugin@marketplace names to per-scope on/off booleans | official-doc-derived | Official settings-reference: enabledPlugins turns individual plugins on or off, keyed by plugin-name@marketplace-name. A plugin with no entry at any scope follows its manifest defaultEnabled value; the /plugin or claude plugin enable command writes this key when a user changes the setting. |
| doc_setting_extra_known_marketplaces | extraKnownMarketplaces pre-registers additional marketplace sources by name | official-doc-derived | Official settings-reference: this object registers additional marketplaces so repository users or every managed-settings recipient receive the marketplace without manually adding it. Claude Code registers unknown marketplaces; whether an enabledPlugins-named plugin installs still depends on the plugin source and settings file. Repository entries are honored only after workspace trust acceptance. |
| doc_setting_prepend_plugins | prependPlugins orders managed-plugin mods before every user-installed mod | official-doc-derived | Official settings-reference: prependPlugins lists managed plugins whose mods run before every mod installed by the user, in the listed order. In managed settings, an id whose plugin does not count as the organization's plugin is skipped; an id present in both prependPlugins and appendPlugins is prepended. Project, local and --settings files are ignored for this key. |
| doc_setting_append_plugins | appendPlugins orders managed-plugin mods after every user-installed mod | official-doc-derived | Official settings-reference: appendPlugins lists managed plugins whose mods run after every mod installed by the user, in listed order. A plugin id listed in both prependPlugins and appendPlugins is prepended; managed settings skip plugins that do not count as the organization's plugin. The key ignores project, local and --settings files. |
| setting_plugin_trust_message | `pluginTrustMessage`: organization text appended to the pre-install plugin trust warning | official-doc-derived | Official settings-reference: pluginTrustMessage adds an organization-owned message to the trust warning Claude Code shows before plugin installation, for example to confirm plugins from an internal marketplace have been vetted. The key is managed-scope; unset means Claude Code shows the standard warning alone. |
| setting_plugin_configs | `pluginConfigs`: stored non-sensitive userConfig answers keyed by plugin ID | official-doc-derived | Official settings-reference: pluginConfigs stores non-sensitive answers to a plugin's userConfig dialog, keyed by plugin ID. Each entry has an options field mapping option names to strings, numbers, Booleans or string arrays, and an optional mcpServers field holding per-server user configuration. Claude Code writes this key to the user settings file. |
| setting_plugin_suggestion_marketplaces | pluginSuggestionMarketplaces names sources for contextual plugin install suggestions | official-doc-derived | Official settings reference: this array names marketplaces whose plugins can appear as contextual install suggestions, spinner tips, and pinned entries at the top of the /plugin Discover tab. The built-in first-party frontend-design tip is unaffected; suggestions follow each marketplace entry's relevance declaration. The setting is Managed scope. |
| setting_disable_command_plugin_sources | disableCommandPluginSources: block marketplace-declared command plugin installation source | official-doc-derived | Official settings-reference: when true, Claude Code never runs the command plugin source, does not install or update command-sourced plugins, and stops loading installed ones; false explicitly allows them. This records the source-switch boundary, not an installed plugin or marketplace catalog. |
| ch_plugin_marketplace_error_plain_words_and_dependency_listing | Changelog improvement: plain-word marketplace ignore/refusal reason, missing-dependency listing and unfinished install retry | capability-derived | 官方 changelog 改进：插件市场被忽略或拒绝时用普通语言说明原因与处理方式；插件列表标注依赖未安装；更新插件时重试此前未完成的安装。 |

## Session

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| session_transcript | 本地 transcript 会话记录 | proprietary-all-rights-reserved | 消息、工具调用与结果持续写入本地 .jsonl transcript，支撑 resume/continue/branch/fork |
| session_resume | 会话恢复 Resume/Continue | capability-derived | --continue 重开最近会话；--resume 打开选择器或按名称/ID/transcript 路径恢复 |
| session_branch | 会话分支 Branch / Fork | capability-derived | /branch 或 --fork-session 复制对话历史；原会话保持不变，新分支独立会话 ID |
| session_compact | 上下文压缩 Compact | capability-derived | /compact 用摘要替换历史；根目录 CLAUDE.md 压缩后重读注入；嵌套指令按需重载 |
| session_clear | 上下文清理 Clear | capability-derived | /clear 开启空上下文；前一会话保存，可 /resume 或回退菜单恢复 |
| session_picker | 会话选择器 Session Picker | capability-derived | --resume 打开的会话选择界面；可按名称/ID/transcript 路径或 PR 过滤恢复会话 |
| session_naming | 会话命名与生成标题 | capability-derived | 启动 -n、会话内 /rename、选择器 Ctrl+R 或 Remote Control 改名；未命名会话由后台小模型生成标题，默认目录名不是恢复句柄 |
| session_checkpoint | 检查点回溯 Checkpointing | capability-derived | 单会话内基于检查点的回退机制；区别于 --fork-session 的跨进程分支复制 |
| session_script_export | 脚本结构化会话接口（JSON / transcript 路径 / 事件流） | capability-derived | -p --output-format json/stream-json 输出结果、会话 ID、用量与成本；Hook 与状态栏命令接收 transcript_path；Agent SDK 按消息接收 |
| session_script_json | 脚本结构化会话接口 -p JSON / stream-json | 能力派生 | 非交互运行 claude -p 以 --output-format json 或 stream-json 获取结果、会话 ID、用量与成本等结构化数据；可经 --resume 按会话 ID 追问 |
| session_export | /export 会话导出 | 能力派生 | 把当前会话复制到剪贴板或存为纯文本文件；消息与工具输出渲染为可读文本；区别于脚本解析用的 transcript 路径与 JSON 输出 |
| session_resume_state | 恢复状态还原：历史/中断工具/模型/后台任务 | capability-derived | 恢复 transcript 还原消息与工具结果；中断工具不重跑；模型沿用原会话；后台子代理/Bash/workflow 以未完成备注出现 |
| session_perm_resume | 恢复时权限模式还原规则 | capability-derived | 终端还原原权限模式；非交互 -p 按新运行默认；计划模式满足条件恢复；--permission-mode 等标志可覆盖 |
| session_title_gen | 标题生成：后台小模型摘要首条提示 | capability-derived | 未命名会话由后台小/快模型生成标题；计划接受后替换为计划标题；目录名+后缀的默认显示名不能作为 resume 句柄 |
| session_purge | 会话清理：claude purge / claude rm | capability-derived | purge 提前删除项目 transcript 与状态；rm 删后台会话后 transcript 仍留盘，可 --resume 找回 |
| checkpoint_snapshot_100 | 检查点快照保留：最近 100 个检查点文件快照 | capability-derived | 每个启动一轮的提示生成新检查点；会话内保留最近 100 个检查点文件快照；淘汰旧检查点时删除无剩余引用的快照，每文件首份快照作为 VS Code 会话 diff 基线保留 |
| checkpoint_rewind_actions | /rewind 菜单操作：还原代码/对话/单向/总结 | capability-derived | 还原代码与对话、仅还原对话、仅还原代码、从此点向前总结、总结到此点、取消；代码还原选项仅在该检查点追踪到文件改动时出现 |
| checkpoint_resume_persist | 检查点随会话持久化，恢复后仍可 /rewind | capability-derived | 检查点与会话一并保存，resume 后可继续回退；快照按保留扫描默认约 30 天清理，快照缺失时回退可能报 No files were restored；cleanupPeriodDays 可调 |
| feat_prompt_draft_recovery | Ctrl+C 清空提示后草稿恢复（Up 键） | capability-derived | 2.1.288：被 Ctrl+C 清空的提示，在空提示行按 Up 可恢复草稿，含粘贴文本与图片 |
| feat_transcript_self_heal | 损坏 transcript 自愈与 tool_use_id 400 终止循环 | capability-derived | 2.1.274 修复：损坏记录尽量自愈；否则给出清晰错误并附 /rewind 提示，避免无限重试 unexpected tool_use_id 400 |
| fix_fork_plan_mode_keep | fork 子代理保留父会话计划模式 / dontAsk 模式 | capability-derived | fork 子代理运行在父代理权限模式下且不能退出计划模式；修复此前 fork 丢失 plan/dontAsk 模式的问题 |
| fix_noninteractive_partial_response_retry | 非交互会话与子代理部分响应续跑重试 | changelog-derived | 2.1.288 修复：响应中途 API 超时时，非交互会话与子代理从部分响应继续；仅思考内容的响应会重试。边界：不改变工具结果语义，只处理流响应中断。 |
| fix_resume_pre286_thinking_dropped | 恢复 2.1.286 及更早会话时早期思考内容丢失修复 | changelog-derived | 2.1.288 修复：恢复在 2.1.286 或更早版本开始的对话时，模型早期 thinking 不再被丢弃。 |
| fix_fresh_env_model_limit_window | 新环境或模型切换后首轮输出限额与压缩窗口沿用修复 | changelog-derived | 2.1.288 修复：全新环境或模型切换后的首个请求使用内置输出限额与自动压缩窗口；该请求最多等待 1.5 秒。边界：不改变模型服务授权，只修正首轮会话窗口沿用。 |
| fix_cloud_session_refused_model_reply | 云会话服务器拒绝模型后仍用被拒模型回复修复 | changelog-derived | 云会话重启并选中新模型后，即使服务器拒绝该模型，也不再用被拒模型回复；应回到可用模型通道。 |
| fix_cowork_webfetch_prompt_unanswered_wait | Cowork 云会话 WebFetch 权限提示超时后等待输入状态修复 | changelog-derived | Cowork 云会话中 WebFetch 权限提示五分钟未获答复后，不再一直标记等待输入，避免会话卡在待提示状态。 |
| fix_background_session_plugin_reload_timers | 插件重载禁用时后台会话定时器与读取被结束修复 | changelog-derived | 插件重载或禁用时，其后台定时器或读取仍在运行的后台会话不再被结束。 |
| fix_claude3_pdf_entire_conversation_turn_failure | 整份 PDF 进入对话后 Claude 3 会话每回合失败修复 | changelog-derived | 整份 PDF 进入对话后，Claude 3 Opus/Sonnet 会话不再每回合失败。 |
| fix_cloud_compaction_restart_history_loss | 压缩过程中重启的云会话丢失早期对话修复 | changelog-derived | 2.1.289 修复：云会话在压缩进行中重启时，不再丢失此前对话历史。边界：恢复会话记录衔接，不改变压缩策略、上下文窗口大小或模型选择。 |
| fix_mid_session_repo_skills_plugins_late_load | 会话中途添加仓库的技能、插件与 CLAUDE.md 延迟加载修复 | changelog-derived | 2.1.289 修复：云会话与 SDK 会话中途添加仓库后，其 skills、plugins 不再漏加载；CLAUDE.md 不再晚于 Claude 切换目录后才读取。边界：修正会话内仓库上下文装载顺序，不改变技能、插件或指令文件的授权来源。 |
| feat_agent_reply_queued_delivery | 代理回复排队送达与运行中斜杠命令延后执行 | changelog-derived | changelog 变更：Claude 代理回复以排队消息形式送达；回合运行期间发送的斜杠命令，除 /stop 外，在当前回合结束后再执行。边界：描述消息队列与命令调度顺序，不改变命令自身权限审批。 |
| fix_resume_parallel_tool_call_history_loss | 恢复崩溃会话时并行工具调用后的回合记录不再丢失 | changelog-derived | changelog 修复：使用 --resume 或 --continue 恢复此前崩溃或被杀掉的会话时，批量并行工具调用之后的历史回合不再丢失。边界：只处理会话记录恢复，不保证外部文件、仓库状态或后台进程自动还原。 |
| fix_cloud_large_history_container_wake | 超大历史云会话在 transcript 加载期间容器停止后仍可唤醒 | changelog-derived | changelog 修复：历史非常庞大的云会话在 transcript 加载期间容器停止后，不再永久无法唤醒；会话恢复路径纳入历史加载完成后的容器调度。边界：属于云会话生命周期公开行为，不收录容器编排或磁盘快照内部实现。 |
| session_resume_active_goal_restore | 恢复会话时活跃目标（goal）及其状态基线还原 | configuration-documentation | 官方 Sessions 文档：恢复会话会带入结束时仍活跃的 goal；其回合计数、计时器与 token 花费基线在恢复时重置。边界：只记录目标状态的恢复规则，不收录目标判定算法或内部提示构造。 |
| session_resume_restorable_scheduled_tasks | 恢复时还原未到期会话定时任务；后台 Bash/Monitor 任务不还原 | configuration-documentation | 官方 Sessions 文档：会话作用域、尚未到期的定时任务在恢复会话时还原；后台 Bash 命令与 Monitor 后台任务不在恢复范围内。边界：记录可恢复与不可恢复对象，不推断后台任务内部队列状态。 |
| session_resume_unrestored_launch_flags | 恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型） | configuration-documentation | 官方 Sessions 文档：仍在运行的后台会话保留其启动标志；其余 --continue/--resume 路径不会自动还原 --mcp-config、--plugin-dir、--add-dir、--settings 与 --fallback-model，需要调用方再次传入。 |
| session_picker_worktree_project_scope | 会话选择器工作树、全项目范围展开与分支过滤快捷键 | configuration-documentation | 官方 Sessions 文档：会话选择器默认显示当前工作树（含后台会话）；Ctrl+W 展开到仓库全部工作树，Ctrl+A 展开到本机全部项目，Ctrl+B 按当前 Git 分支过滤。 |
| session_branch_state_inheritance | 会话分支继承：进程内授权随分支；独立进程不继承；后台任务与 Remote Control 跟随分支 | configuration-documentation | 官方 Sessions 文档：/branch 复制对话历史；同一进程内的会话授权随分支保留，--fork-session 派生到独立进程则重新审批。后台子代理与 Bash 继续运行，输出进入新分支；已连接的 Remote Control 客户端跟随进入分支。 |
| session_concurrent_resume_transcript_fork_guard | 同一会话并发恢复共写 transcript；需 --fork-session 保留两份对话 | configuration-documentation | 官方 Sessions 文档：两个终端或两条 claude -p 命令同时恢复同一会话时都会写入同一 transcript；后续恢复可能丢失消息。为保留两份对话，每条命令都应添加 --fork-session。 |
| bg_session | Background session 后台会话 | public-product-runtime-concept | 独立于当前前台会话运行的 Claude Code 会话；可并行处理任务，恢复时可通过 attach 进入运行中的后台会话。 |
| subagent_resume | Resumed subagent 可恢复子代理 | public-product-runtime-concept | 通过 agent ID 或名称使用 SendMessage 继续先前子代理工作；Explore/Plan 一次性代理不返回 agent ID，不可恢复。 |
| fix_resume_large_session_parallel_tool_hooks | 大会话恢复保留并行工具调用与 Hook 输出 | proprietary-all-rights-reserved | 恢复 transcript 超过 5 MB 的大会话时，并行工具调用及其 Hook 输出不再从重载对话中丢失。 |
| fix_cloud_session_persisted_folder_one_day | 云会话持久化项目文件夹一天保留修复 | proprietary-all-rights-reserved | Web 云会话运行约六小时后，保存到持久会话文件夹的文件不再静默丢失；保存内容可保留至一天。 |
| fix_session_remote_env_newest_twenty | 云会话与 /remote-env 环境列表最新二十项规则 | proprietary-all-rights-reserved | 云会话创建和 /remote-env 原先只读取账号最新 20 个环境；修复保留该环境列表行为边界，避免遗漏更早环境。 |
| session_held_message_always_deliver | 跨会话挂起消息的 “Always deliver” 投递提示 | official-document-feature-entry | 来自其他会话的挂起消息在提示中提供 “Always deliver” 选项，用于控制后续消息投递提示。 |
| session_flagged_model_footer | 被标记消息处于不同模型时的页脚模型提示 | official-document-feature-entry | 当被标记消息所在会话处于另一模型时，页脚保留提示，直到用户通过 `/model` 选择模型。 |
| session_save_partial_warning_compact | 会话部分内容未保存时的 `/compact` 补救警告 | official-document-feature-entry | VS Code 与 Desktop Code 标签页提示部分会话无法保存，并说明可通过 `/compact` 保存相关内容。 |
| session_resumed_missing_prior_notice | 恢复会话早期消息未加载的提示通知 | official-document-feature-entry | 恢复会话时若早期消息未加载，VS Code 与 Desktop Code 标签页显示通知；终端已有同类提示。 |
| checkpoint_midturn_message_no_snapshot | 回合进行中发送的消息无独立检查点快照 | official-public-document-entry | Claude 工作期间输入的消息在检查点菜单中标记为 No code restore；该消息没有自己的文件快照，整回合文件改动通过启动提示对应的代码还原处理。 |
| fix_code_mode_typed_message_esc_unanswered | Code Mode 命令运行中输入消息与 Esc 未答复边界 | official-public-documentation | Code Mode 中命令运行时输入的消息，若在回复前按 Esc，曾留下未答复消息；修复后消息进入新回合，第二次 Esc 可停止。 |
| fix_code_mode_resume_last_reply_after_script_stop | Code Mode 脚本停止后恢复丢失最后回复修复 | official-public-documentation | Agent SDK 与 claude -p 的 Code Mode 会话在脚本运行中停止后恢复，有时丢失 Claude 最后回复；该修复覆盖恢复路径。 |
| fix_needs_input_status_after_background_report | 后台任务报告后 needs-input 状态保留修复 | official-public-documentation | Claude Desktop 中后台任务报告后，会话有时丢失“需要输入”状态；修复覆盖报告后的状态衔接。 |
| improvement_proxy_413_compact_recovery | 代理/网关请求体积限制下长会话与 /compact 恢复改进 | official-public-documentation-entry | 在代理或网关限制请求大小、每条消息和 /compact 返回 413 的场景下，改善长会话恢复能力。 |
| entry_2_1_289_remote_env_cloud_session_limit | Cloud session remote-env account environment count limit | official-public-document-entry | 云会话创建与 /remote-env 读取账号环境数量存在上限；该条目记录环境清单作用域与会话边界，不保存环境变量值。 |
| entry_2_1_332_vscode_rewind_stops_self_paced_loop_warning | VS Code /rewind restore stops self-paced /loop warning | official-document-derived-entry | 侧边栏 /rewind 恢复对话时若停止了自节奏 /loop，VS Code 给出警告说明。 |
| entry_2_1_332_synthetic_relayed_midturn_message_flag | SDK and claude -p relayed mid-turn message marked isSynthetic | official-document-derived-entry | 在未获取功能标志的云端或遥测关闭场景，SDK 与 claude -p 回合中消息按用户消息计数；转发文本标记 isSynthetic: true。 |
| entry_2_1_332_code_mode_resume_script_variables_gone_notice | Code Mode resume warns earlier script variables are unavailable | official-document-derived-entry | 恢复 Code Mode 会话时，代理预先获知早期脚本变量已不存在，避免把旧变量当作当前上下文。 |
| entry_2_1_332_code_mode_worktree_changes_discard_confirmation | Code Mode confirms before discarding worktree changes | official-document-derived-entry | Code Mode 在丢弃 worktree 改动前先请求确认，避免未提交变更被直接清除。 |
| fix_idle_compaction_subscriber_weekly_limit | 空闲压缩保留未达周限额的订阅会话 | proprietary-all-rights-reserved | 此前未达到每周额度的订阅会话会被跳过空闲压缩；修复后空闲压缩按订阅者周限额正常工作。 |
| entry_2_1_332_resumed_session_early_messages_notice | 恢复会话早期消息未加载提示 | official-public-changelog-entry | Claude Code 2.1.332：VS Code 与桌面 Code 标签页恢复会话时，若早期消息未加载会显示提示。边界：该提示只展示恢复状态，不补取、重建或改写缺失历史。 |
| entry_2_1_332_partial_session_save_compact_warning | 会话部分内容未保存与 /compact 恢复提示 | official-public-changelog-entry | Claude Code 2.1.332：VS Code 与桌面 Code 标签页在会话部分内容无法保存时给出警告，并说明可用 /compact 保存。边界：提示不保证历史完整，压缩仍受上下文窗口和权限规则约束。 |
| doc_team_in_process_resumption_limit | Agent Teams in-process teammate resumption limitation（进程内队友不可随 /resume 或 /rewind 恢复） | configuration-documentation | 官方 Agent Teams 限制：in-process 队友不随 /resume 或 /rewind 恢复；恢复后 lead 可能向已不存在的队友发消息，需要重新派生队友。 |
| doc_team_shutdown_flow | Teammate graceful shutdown flow（命名请求、批准退出或拒绝说明） | proprietary-all-rights-reserved | 队友优雅关闭流程：主会话发起关闭请求，队友完成当前请求或工具调用后响应；拒绝时附带原因，不强制终止。 |
| doc_team_task_status_lag_limit | Agent Teams task-status lag limitation（任务完成状态滞后阻塞下游） | proprietary-all-rights-reserved | 实验性团队限制：队友有时未把任务标记为完成，导致依赖任务保持阻塞；属于已知协调滞后，不是任务依赖规则失效。 |
| checkpoint_subagent_edits_not_restored | 检查点边界：子代理编辑通常不随会话检查点恢复 | proprietary-all-rights-reserved | 子代理使用文件编辑工具产生的改动一般不进入主会话检查点；是否可恢复取决于子代理运行方式，/rewind 不保证还原其文件改动。 |
| checkpoint_external_changes_not_tracked | 检查点边界：会话外部与并发会话改动不被跟踪 | proprietary-all-rights-reserved | 检查点只跟踪当前会话内编辑过的文件；手动外部改动或其他并发会话的编辑通常不捕获，除非恰好修改同一文件。 |
| doc_session_delete_data | 会话 transcript 与相关状态删除命令及保留期清理边界 | official-public-documentation-entry | transcript 按保留扫描规则过期；`claude purge` 可更早删除项目 transcript 与相关状态；后台会话用 `claude rm <id>` 删除后，其 transcript 仍按既有保留规则留在磁盘。 |
| checkpoint_recent_snapshot_retention | 检查点保留最近 100 个快照；旧快照引用解除后清理 | official-public-documentation-entry | 官方 Checkpointing：每次启动一轮提示产生新检查点；会话内保留最近 100 个检查点的文件快照。旧检查点被丢弃且不再有剩余检查点引用时，对应快照文件删除，但每个文件的首个快照除外。快照随会话保存，恢复会话后仍可 /rewind。 |
| checkpoint_snapshot_retention_days_cleanup | 会话快照默认约 30 天清理；cleanupPeriodDays 可调保留期 | official-public-documentation-entry | 官方 Checkpointing：文件快照由保留清扫按默认约 30 天删除；快照缺失后回滚到对应检查点可能失败并提示 No files were restored。可通过 cleanupPeriodDays 设置延长保留期。 |
| session_resume_interrupted_tool_call_not_rerun | 恢复会话时中断的工具调用不自动重跑 | official-public-documentation-entry | 官方会话恢复：从前次进程结束（例如崩溃）时仍在运行的工具不会在恢复后自动重新执行；transcript 中的历史消息、工具调用与结果按记录恢复，工具调用需要由后续提示再次触发。 |
| doc_mcp_long_call_backgrounding | 长时间 MCP 工具调用自动转入后台任务 | configuration-documentation | 主会话中仍在运行超过两分钟的 MCP 工具调用转入后台任务，避免阻塞会话；Claude 立即收到任务 ID 并继续工作；可由环境变量关闭自动后台化。 |
| doc_session_naming_methods | 会话命名方式与按名称恢复 | official-public-documentation-entry | 会话可在启动时用 -n、会话内 /rename、选择器 Ctrl+R、计划接受生成标题、claude.ai/桌面应用重命名；命名后可用 --resume <name> 或 /resume <name> 恢复，跨工作树按精确名称与歧义选择器处理。 |
| doc_session_resume_id_lookup_order | 按会话 ID 恢复的查找顺序与唯一匹配边界 | official-public-documentation-entry | --resume <session-id> 先查当前项目目录及其 Git 工作树，再查本机其他项目；跨项目 ID 仅当另一个项目唯一持有含消息的 transcript 时解析，重复副本不会任意恢复。 |
| doc_session_resume_worktree_project_behavior | 其他工作树与无关项目的恢复位置规则 | official-public-documentation-entry | 同一仓库其他工作树就地恢复；工作树已删除时回到当前目录恢复；无关项目不会跨目录打开，而是复制 cd 与恢复命令到剪贴板，项目目录不存在时再落到当前目录。 |
| doc_session_purge_background_transcript_retention | claude purge 删除本地状态与后台会话 transcript 保留边界 | official-public-documentation-entry | purge 可提前清理项目 transcript 与相关本地状态；用 claude rm <id> 删除后台会话时，transcript 仍留在磁盘并可通过 --resume 访问，后台会话删除不等于 transcript 删除。 |
| doc_tool_end_conversation_lock_noninteractive_exit | EndConversation 后会话锁定与非交互退出码边界 | official-public-documentation-entry | 交互会话被结束后锁定，仅 /clear、/resume、/help、/exit、/feedback 可运行；结束记录写入 transcript，历史不删除；-p 非交互恢复已结束会话报错并以退出码 1 退出，避免脚本误读成功。 |
| doc_tool_background_command_lifecycle | 后台命令生命周期：父级会话/子代理运行结束规则 | official-public-documentation-entry | 前台子代理启动的命令随该子代理结束；主会话或后台子代理启动的命令在最终响应后继续运行，直到退出、被停止或达到时限；非交互 -p 主会话在后台命令退出或超时前保持打开，后台子代理命令随运行退出停止。 |
| doc_team_orphaned_tmux_session | Agent Teams 遗留 tmux 会话清理边界 | proprietary-all-rights-reserved | Claude Code 会话结束后若 tmux 会话仍残留，说明团队会话未完全清理；官方排查方式是列出 tmux 会话并结束团队创建的对应会话。 |
| doc_session_resume_running_background | 恢复仍在运行的后台会话边界 | proprietary-all-rights-reserved | 用 --resume 或 /resume 恢复属于后台会话且仍在运行的对话时，Claude Code 打开该运行会话；命令带 --bg 时恢复动作属于后台派发。 |
| doc_session_picker_keyboard_navigation | 交互式会话选择器键盘导航与预览规则 | proprietary-all-rights-reserved | /resume 或无参数 claude --resume 打开交互式选择器；支持上下方向键或 k/j 导航、Enter 恢复、Space 预览、Ctrl+R 重命名，可输入字符搜索会话。 |
| doc_session_resumed_restored_state | 会话恢复可还原的对话与保存状态边界 | proprietary-all-rights-reserved | 会话从 transcript 加载后恢复历史消息、工具调用与结果；压缩会话从最后压缩摘要、未摘要消息及之后消息继续；其他可还原状态以会话保存内容为准。 |
| doc_session_picker_project_worktree_scope | 会话选择器默认项目目录与工作树范围 | proprietary-all-rights-reserved | 会话按项目目录存储；选择器默认显示当前工作树会话（含 bg 标记后台会话）以及通过 /add-dir 加入当前目录的其他项目会话，快捷键可扩大范围。 |
| doc_worktree_parallel_isolated_sessions | Git worktree 并行隔离会话工作流 | proprietary-all-rights-reserved | 不同终端可分别用 claude --worktree <name> 创建独立并行会话，在各自 Git worktree 上处理功能或修复，避免编辑相互冲突。 |
| cli_flag_session_id | --session-id | proprietary-cli-flag-documented-publicly | 为会话指定明确的 UUID 标识；标识必须是有效 UUID。 |
| cli_flag_all | --all | proprietary-cli-flag-documented-publicly | 配合 --json 列出已完成的后台会话；默认只列活动会话。 |
| cli_flag_cwd | --cwd | proprietary-cli-flag-documented-publicly | 在 agent 视图中只显示指定目录下启动的会话。 |
| cli_flag_from_pr | --from-pr | proprietary-cli-flag-documented-publicly | 按 PR 号、GitHub/GitLab/Bitbucket URL 过滤会话选择器中的关联会话。 |
| cli_flag_remote_control_name_prefix | --remote-control-session-name-prefix | proprietary-cli-flag-documented-publicly | 未显式命名时，为自动生成的 Remote Control 会话名设置前缀；默认使用主机名。 |
| cli_flag_keep_workers | --keep-workers | proprietary-cli-flag-documented-publicly | 停止后台会话 supervisor 时保留后台会话，供下一个 supervisor 重新连接。 |
| doc_worktree_transcript_follows_checkout | Worktree 会话 transcript 随检出目录迁移 | official-public-documentation-entry | 官方 worktree 文档：Claude 进入或退出由 Git 创建的 worktree 时，会话记录跟随新的工作目录；恢复隔离在 worktree 的会话前，Runner/客户端会核验其仍是独立检出。 |
| entry_2_1_332_long_session_resume_memory_improvement | Long conversation resume peak memory improvement | changelog-derived | 官方 changelog 2.1.332：恢复长对话时的内存占用得到改进；条目记录会话恢复路径的内存口径，不推断具体内部缓存实现。 |
| entry_2_1_332_rewind_point_large_tracked_file_freeze_fix | Rewind point freeze after large tracked file rewrite fix | changelog-derived | 官方 changelog 2.1.332：大型被跟踪文件被重写后打开检查点回退点曾出现长时间冻结；修复后回退点打开路径与文件改写状态衔接。 |
| entry_2_1_332_history_picker_shared_timestamp_stale_rows | Fullscreen Ctrl+R history picker stale repeated rows on shared timestamp | changelog-derived | 官方 changelog 2.1.332：提示共享时间戳时，全屏 Ctrl+R 历史选择器曾出现陈旧或重复行；修复后历史条目按时间戳与提示内容区分展示。 |
| doc_session_resume_dialog_usage_estimate | Resume dialog usage-limit estimate | proprietary-all-rights-reserved | 会话恢复对话框按已保存对话估算 5 小时用量份额；估算不计已用额度，首次发送消息后才计入。 |
| doc_session_picker_hidden_loop_p_sdk_bg | Picker hides /loop, -p, Agent SDK and background sessions | proprietary-all-rights-reserved | 会话选择器不显示 /loop 首轮、-p、Agent SDK 及后台会话；后续在会话内运行 /loop 不会隐藏该会话。 |
| doc_agent_view_attach_session | Agent view 附着到会话（Attach to a session） | official-public-docs-derived | 用户可从代理视图附着到既有会话继续交互；附着关系依托会话 transcript 与恢复状态。 |
| fix_worktree_subagent_claude_md_second_load | worktree 隔离子代理首次读文件时不重复加载项目 CLAUDE.md 及其导入 | changelog-derived | 带 worktree 隔离启动的子代理原先在首次读取文件时，会从 worktree 副本第二次加载项目 CLAUDE.md 及其导入；修复后避免重复上下文加载。 |
| fix_background_compact_clear_rewind_target_dialog | 后台代理或队友转录中执行 /compact、/clear、/rewind 前先弹窗确认目标 | changelog-derived | 在查看后台代理或队友转录时输入 /compact、/clear 或 /rewind，原先会静默作用于主对话；修复后对话框先命名目标并请求确认。 |
| feat_resume_background_session_open_and_accept_prompt | /resume 或 --resume 可打开运行中后台会话，并把提示作为下一回合发送 | changelog-derived | 恢复正在后台运行的会话原先可能被拒绝；改进后 /resume 与 claude --resume 打开该后台会话，claude --resume <id> "prompt" 给出的提示作为下一回合发送。 |
| fix_resume_stop_hook_summary_without_hook_list_crash | 恢复转录含无良好 Hook 列表的 stop hook 摘要时不再崩溃 | changelog-derived | 恢复会话保存转录中若存在 stop hook 摘要，却缺少格式良好的 Hook 列表，原先会触发不可恢复接口错误；修复后恢复路径可处理该残缺记录。 |
| fix_messages_typed_while_claude_working_not_ignored | Claude 仍在工作时输入的消息不被模型忽略 | changelog-derived | Claude 仍在处理任务期间，用户输入的消息有时会被模型忽略；修复后工作期间键入消息进入后续会话处理，不再被丢弃。 |
| entry_2_1_332_proxy_gateway_long_conversation_size_limit_recovery | 代理/网关请求体积限制下长会话压缩恢复改进 | official-public-documentation-entry | 官方 changelog 2.1.332：代理或网关存在请求体积限制时，长对话在消息与 /compact 路径下的恢复得到改进；条目记录网络体积限制与会话压缩边界，不推断内部重试算法。 |
| doc_checkpoint_external_changes_not_tracked | 检查点边界：外部与并发会话改动不被跟踪 | official-public-docs-derived | 官方 Checkpointing 限制：会话外部修改以及其他并发会话造成的改动不纳入 Claude 文件编辑检查点；恢复时不能依赖检查点还原这些外部改动。 |
| doc_ultrareview_running_review_task | UltraReview background running review tracked by /tasks | proprietary-all-rights-reserved | 审查通常 5–15 分钟，作为后台任务运行；保留会话到完成才能向 PR 发布结果；可在 /tasks 查看、打开详情或停止。 |
| doc_checkpoint_bash_only_changes_not_tracked | 检查点：仅 Bash 命令改动的文件不被跟踪 | official-public-docs-derived | 官方 checkpointing 文档：文件若先由文件编辑工具改过，/rewind 可撤销其后 Bash 造成的改动；只被 Bash 修改的文件不进入会话跟踪，需用 Git 等版本控制恢复。条目只记录跟踪边界，不推断内部 diff 存储。 |
| doc_checkpoint_subagent_edits_restore_depends_on_mode | 检查点：子代理编辑是否恢复取决于运行模式 | official-public-docs-derived | 官方 checkpointing 文档：子代理使用文件编辑工具的改动通常不被父会话检查点捕获；能否在 /rewind 时恢复取决于子代理运行模式，例如前台 fork 技能在本回合编辑工作树时按常规恢复。边界：不记录未公开的子代理 transcript 内部结构。 |
| doc_checkpoint_mid_turn_message_no_own_checkpoint | 检查点：回合进行中输入的消息没有独立检查点 | official-public-docs-derived | 官方 checkpointing 文档：Claude 仍在工作时输入的消息在 /rewind 菜单可标记为 No code restore；该消息自身没有检查点。要撤销消息之后产生的文件编辑，需选择启动本回合的 prompt 并恢复整回合代码改动。 |
| doc_troubleshooting_compact_too_few_messages | Not enough messages to compact：会话轮次过少导致无法压缩 | official-doc-derived | 性能排障中，/compact 返回 Not enough messages to compact 表示会话轮次太少无法摘要；即使上下文已满，单次大段粘贴占满上下文时也可能出现该情形。 |
| doc_context_window_timeline_simulation | Context window 交互时间线模拟：自动加载内容、读取成本与规则/钩子触发 | official-doc-derived | 官方上下文窗口页面提供会话从启动到压缩的交互模拟，展示哪些内容自动加载、每次文件读取消耗多少上下文，以及规则和钩子何时触发；模拟用于理解上下文占用，不提供后端常驻查询服务。 |
| entry_2_1_330_vscode_fork_after_last_reply | VS Code /fork：在最后一条回复之后分叉会话 | official-document-derived-entry | VS Code 提供 /fork 命令，在会话最后一条回复之后创建分叉；分叉会话保留既有对话上下文，并从分叉点继续尝试另一路线。 |
| doc_session_resume_agent_definition_restriction | 恢复会话保留 --agent/agent 设置的代理工具限制与模型；定义按原目录与恢复目录查找 | configuration-documentation | 官方 Sessions 恢复状态：以 --agent 或 agent 设置启动的会话恢复后继续作为该代理，保留其工具限制和模型；Claude Code 先在会话原始目录、再在恢复所在目录查找代理定义；两处都找不到时回退默认工具并给出代理缺失警告。边界：记录恢复查找顺序与限制继承，不收录代理定义内部提示。 |
| entry_2_1_332_resumed_session_missing_messages_notice | Notice that resumed session earlier messages were not loaded | official-document-derived-entry | VS Code and Desktop Code tab show a notice when earlier messages of a resumed session were not loaded, matching the terminal notice; resume records loaded-history availability, not missing content. |
| doc_subagent_startup_isolated_context | 非 fork 子代理启动上下文：隔离窗口、任务消息与继承资料 | official-public-documentation-entry | 官方文档说明每个普通子代理启动于全新隔离上下文，看不到父对话历史、已调用技能或已读文件；Claude 撰写委派消息承载任务。初始上下文按文档列出系统提示、任务消息、CLAUDE.md 文件、git 状态、预加载技能和仅在具备 SendMessage 及至少一个具名代理时出现的兄弟名册。边界：omitClaudeMd、worktree 快照与内置 Explore/Plan/web-fetch 的跳过规则属于各自专项边界。 |
| doc_subagent_autocompact_transcript_boundary | 子代理自动压缩：上下文压缩触发、transcript compact_boundary 与 autoCompactWindow | official-public-documentation-entry | 官方文档记录子代理自动压缩事件在 transcript 文件中以 system/compact_boundary 条目落盘，compactMetadata 包含 trigger 与 preTokens；frontmatter autoCompactWindow 以 token 数设置单个子代理更早压缩，要求 v2.1.296 或更高版本。边界：本条目只记录公开压缩窗口与日志边界，不推断内部压缩算法或上下文替换实现。 |
| doc_fork_inherits_parent_conversation | Fork 子代理继承整段父会话上下文、提示、工具与模型 | official-public-documentation-entry | 官方文档定义 fork 为继承当前完整对话而非全新启动的子代理；适用于其他子代理需要过多背景、或需从同一出发点并行尝试多种方案的场景。可由 Claude 在 fork 模式开启时自行启动，也可通过 /subtask 加任务手动启动；fork 名称取自任务首词。边界：fork 的 worktree 隔离、权限模式继承与缓存复用由对应专项边界记录。 |
| doc_fork_panel_observe_and_steer | 运行中 fork 面板：行列导航、转录查看、后续消息、停止与关闭 | official-public-documentation-entry | 官方文档列出面板交互：上下箭头在行间移动，Enter 打开所选 fork 转录并发送后续消息，x 停止运行中 fork 或关闭已停止行，Esc 返回提示输入；打开子代理/fork 转录后，后续消息与技能进入该代理。边界：v2.1.314 之后 /btw 的回答行为另属交互命令文档，不在本条目展开。 |
| doc_mcp_task_stop_follow_cancel_boundary | Stop following an MCP task and request server cancellation | official-public-documentation-entry | A running task can be selected in /tasks and stopped; Claude Code stops following it and asks the server to cancel, although the server may still finish it. A disconnected server must reconnect before the cancel request can be sent; a stopped task cannot be followed again. |
| doc_mcp_task_exit_clear_resume_lifetime | MCP task lifetime across exit, clear, branch, resume, fork, and one-shot runs | official-public-documentation-entry | A remote server task continues after exit; a stdio server process stops when Claude Code exits. The lifetime table distinguishes /clear, /branch, /resume, interactive resume, one-shot claude -p, new sessions, and --fork-session follow behavior. |
| doc_mcp_task_cloud_session_availability | MCP Tasks in cloud sessions and supported claude.ai chats | official-public-documentation-entry | MCP tasks work in Anthropic-hosted cloud sessions and supported unified Claude chats with claude.ai connectors that support the tasks extension on protocol revision 2026-07-28. |
| doc_sdk_session_store_dual_write_boundary | SessionStore local-first dual-write: external store mirrors local transcript | official-doc-derived | Official session-storage reference: the CLI subprocess writes each transcript batch to local disk first; the SDK then forwards the same batch to the external store append() method. The store is a mirror, not a replacement for local transcript handling during a fresh run. |
| doc_sdk_session_store_compaction_message_chain | getSessionMessages returns post-compaction linked message chain | official-doc-derived | Official session-storage reference: getSessionMessages with sessionStore returns the linked message chain visible on resume after auto-compaction; earlier raw turns are replaced by a summary. Raw pre-compaction history and metadata require direct store.load(key). |
| doc_sdk_session_store_fork_id_remap | forkSession rewrites sessionId and remaps message UUIDs under a new key | official-doc-derived | Official session-storage reference: forkSession reads source entries, rewrites every sessionId field, remaps message UUIDs, and appends transformed entries under a new key. An adapter byte-copy shortcut would retain references to the old session ID and is not used. |
| doc_sdk_session_store_subagent_subpath | Subagent transcripts mirrored under subagents/agent-<id> subpath | official-doc-derived | Official session-storage reference: subagent transcripts are mirrored with subpath subagents/agent-<id>; listSubagents requires listSubkeys, getSubagentMessages falls back to the direct subpath when that method is absent, and resuming restores subagent files only when listSubkeys is implemented. |
| doc_sdk_tool_search_rediscovery_after_compaction | Discovered tools are rediscovered after compaction removes discovery messages | official-doc-derived | Official tool-search reference: loaded tool definitions stay available until the SDK compacts the messages in which the tools were discovered; after that compaction, the agent searches again when the same tools are needed. This records context-lifetime behavior, not persistent tool registration. |
| improvement_long_conversation_resume_memory | Memory use improved when resuming a long conversation | official-doc-derived | Changelog 2.1.332 improvement: resuming a long conversation uses less memory after the improvement. Entry records a public session resume resource characteristic; it does not disclose heap layout, compression internals or platform memory limits. |
| doc_team_teammate_finish_wait_workflow | Agent Teams 等待队友完成与收尾流程（wait for teammates to finish） | official-public-document-entry | 官方团队流程中 lead 等待队友完成任务并汇总结果；条目记录会话协作收尾时机，区分既有优雅关闭流程与进程内队友不可恢复限制。 |
| doc_worktree_pr_mr_ref_creation | PR/MR number, GitHub URL or GitLab MR URL worktree creation reference | official-public-docs-derived | Official worktree workflow: `--worktree` accepts a `#number`, GitHub pull-request URL, or GitLab merge-request URL; Claude Code fetches the change's head commit from origin and creates `.claude/worktrees/pr-<number>`. The fetch never waits for terminal input and fails on password, passphrase, or new-host confirmation prompts. |
| doc_worktree_name_reuse_reset_boundary | Existing worktree name reuse: reopen at old tip or reset to fresh default branch | official-public-docs-derived | Official worktree workflow: an existing worktree with the requested name is opened instead of creating a new one. With the fresh base, it resets to the default branch only when sandbox write restrictions are absent, there are no uncommitted or untracked changes, it remains on its created branch, and it has no own commits or a merged remote-branch-deleted state; otherwise it reopens at its old tip. |
| doc_cross_session_idle_notice | notify_when_idle subscription: one idle/exit notice, 12-hour expiry and local-main-session-only scope | official-public-docs-derived | Official messaging docs: SendMessage can subscribe notify_when_idle so another local session sends one notice when it next goes idle or exits. A standalone subscription starts no turn or watched-session token spend; if the watched session is already idle the notice arrives immediately. Subscriptions expire after 12 hours, inbound controls apply to notices, and only the main conversation on this machine can subscribe to local sessions. |
| doc_headless_background_wait_exit | claude -p background-work wait at exit: idle ceiling, commands, subagents, watches and loop wakeups | official-public-docs-derived | Official headless docs: after the turn finishes and stdin closes, a -p run can remain open for background commands, background subagents/workflows, Monitor watches and pending /loop wakeups. Unless a started background command still runs, Claude Code stops remaining work after a default 10-minute continuous idle wait and drops the partial result; CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS changes the ceiling, with 0 disabling it. MCP backgrounded tasks/calls are not waited on. |
| doc_headless_sigterm_exit | SIGTERM non-interactive exit: unfinished turn, exit 143, process-tree termination and SessionEnd hooks | official-public-docs-derived | Official headless docs: SIGTERM stops a claude -p run with exit code 143, leaves the in-progress turn unfinished with no recorded result, terminates still-running Bash process trees, then runs SessionEnd hooks and exits. No new tool call, model request, or non-SessionEnd hook starts during exit. Use SIGINT or the Agent SDK interrupt() to end the turn instead; resume keeps the interrupted turn by default unless CLAUDE_CODE_RESUME_INTERRUPTED_TURN=1 continues it. |
| doc_headless_deleted_working_directory | Deleted working-directory mid-session: session keeps running, warning emitted, shell commands fail until restored | official-public-docs-derived | Official headless docs: if the working directory of a claude -p or Agent SDK session is deleted mid-session, the session keeps running. When a turn starts while the directory is missing, a warning appears in stream-json output; shell commands fail until the directory exists again. |
| entry_2_1_332_session_save_compact_warning | Session partial-save warning suggesting /compact in VS Code / Desktop Code tab | official-document-derived-entry | Changelog 2.1.332: when part of a session could not be saved, the VS Code and Desktop Code tab warn and explain saving the remaining session with /compact; records the warning affordance, not transcript contents. |
| doc_goal_status_clear_aliases | Goal status check and clear aliases: stop, off, reset, none, cancel | official-documentation-visible-source | 无参数 /goal 查看当前条件、运行时长、评估轮次、token 消耗和最近评估原因；/goal clear 移除活跃目标，stop、off、reset、none、cancel 为 clear 别名，/clear 开启新会话也会移除目标。 |
| doc_goal_noninteractive_loop_boundary | Goal in non-interactive mode: single invocation loop and stream-json visibility | official-documentation-visible-source | /goal 可在 headless、Desktop 和 Remote Control 中使用；-p 调用在单次进程内运行到完成，默认文本输出只在循环结束时打印最终回复，可用 stream-json --verbose 观察每轮消息；Ctrl+C 可中断。 |
| doc_goal_background_work_checkin | Goal background-work deferral and idle check-in intervals | official-documentation-visible-source | 子代理或后台 Shell 仍运行时跳过本轮评估；后台工作结束后作为新回合交付结果。等待超过 30 分钟触发检查，后续间隔按倍率递增；交互会话最多三次空闲检查，第三次后暂停直到用户发消息。 |
| doc_headless_background_wait_ceiling | Headless background-work wait ceiling and MCP work exclusion | official-documentation-visible-source | claude -p 在 stdin 关闭后可等待后台命令、子代理、Workflow、Monitor 和待处理 loop 唤醒；默认连续空闲 10 分钟后停止并丢弃部分结果，可用 CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS 调整，0 表示不限时；后台 MCP 任务或自动转后台的 MCP 调用不在本次等待范围内。 |
| glossary_cloud_session | Cloud session: session kept running on cloud infrastructure after the laptop closes | official-doc-derived | Official glossary: a cloud session runs on Anthropic-managed infrastructure by default, or an organization-operated self-hosted environment; a local session on terminal/IDE/Desktop uses the machine itself. Remote Control continues a local session from another device and differs from a cloud sandbox session. |
| doc_workflow_usage_limit_pause_scope | Workflow usage-limit pause scope versus failing agent | official-public-docs-derived | Official workflows documentation: an agent that reaches a claude.ai usage limit pauses rather than failing when the session is an eligible signed-in interactive terminal or local Code-tab session, `autoContinueAtUsageLimit` is enabled, the limit resets within the allowed window, and the run has not already waited twice. Non-interactive `-p`/Agent SDK sessions, background sessions, Remote Control or teammate sessions, SSH/WSL/Dispatch/scheduled-task sessions, corporate launcher sessions, and sessions with nonessential traffic disabled do not pause under these rules; on a third limit hit the agent fails. |
| doc_sdk_session_store_resume_temp_config_copy | Store resume seeds temporary config directory; copied credentials and settings differ by SDK | official-document-derived-entry | Session-storage documentation: when resume or continue runs against a store, the SDK writes the transcript into a temporary config directory, points CLAUDE_CONFIG_DIR there, and deletes it at run end. TypeScript copies credentials, .claude.json and user settings while stripping incompatible plugin/marketplace and env keys; Python copies credentials and .claude.json only, so settings-file apiKeyHelper authentication may fail on Python resume. |
| doc_context_window_automatic_compaction_before_limit | Automatic compaction runs near the context limit; a full window does not end the session | official-document-derived-entry | Official context-window documentation: Claude Code compacts automatically as it approaches the limit, so a full context window does not end the session. The automatic pass follows the same compaction behavior as /compact; users can also run a focused /compact before a long new task, and idle compaction applies separately to conversations left idle. |
| doc_worktree_interactive_cleanup_work_preservation | Interactive worktree cleanup: changed files, submodule work and new commits kept or removed | official-public-docs-derived | Official worktree cleanup: when an interactive worktree session exits, Claude Code checks changed or untracked files, uncommitted work inside checked-out submodules and new commits. Another active session keeps the worktree and branch; a clean unnamed worktree is removed automatically, a named session prompts first, a worktree with pending work prompts to keep or remove, and an unverifiable state prompts rather than deleting. These rules apply to Git-created worktrees; a WorktreeCreate hook-created worktree uses WorktreeRemove cleanup. |
| doc_worktree_fresh_checkout_environment_setup | Fresh worktree checkout environment: install dependencies or run project setup inside the worktree | official-public-docs-derived | Official worktree setup: a worktree starts as a fresh checkout, so its development environment must be initialized there; Claude can install dependencies on request, or the user can run project setup in the .claude/worktrees/ directory. Gitignored files such as .env are carried into new worktrees through the existing .worktreeinclude mechanism. This entry records the public fresh-checkout setup boundary, not package-manager or dependency internals. |
| cmd_tasks_bashes | `/tasks` (`/bashes`): manage background work and finished subagents in the current session | official-public-docs-derived | Official commands documentation: /tasks views and manages background work in the current session, including subagents that have finished; it is also available as /bashes. This session-local task listing is separate from the agent-team teammate retention boundary and from cross-session messageable peers. |
| entry_2_1_332_piped_at_long_unbroken_string_freeze | Prompt or piped input with an @ followed by a very long unbroken string: long-freeze condition fixed | official-public-docs-derived | Official changelog fix: a prompt or piped input holding an @ followed by a very long unbroken string, such as minified CSS with an embedded font, caused a long freeze. The entry records the public mention/input shape that exceeded parsing behavior; no internal parser structure is modeled. |
| entry_2_1_332_remote_control_dialog_mcp_question_running_status | Remote Control session waiting on a dialog or MCP question no longer shown as running in Desktop, VS Code or Agent SDK | official-public-docs-derived | Official changelog fix: Remote Control could show a session as running in the desktop app, VS Code or Agent SDK while it waited on a dialog or an MCP server question. The entry records the cross-client status boundary between active processing and awaiting user/tool input. |
| entry_2_1_332_usage_limit_already_reset_remote_ide_sdk_report | Usage limit reset no longer reported as reached to Remote Control, IDE and SDK clients | official-public-docs-derived | Official changelog fix: after a usage limit had already reset, Remote Control, IDE and SDK clients could still report it as reached. This records the public limit-state synchronization boundary across clients; account billing internals are not modeled. |
| entry_2_1_332_declined_permission_tool_call_not_done_summary | Tool calls that never ran after a declined permission prompt are not counted as done in claude.ai summary | official-public-docs-derived | Official changelog fix: after declining a permission prompt in a session that had restarted, tool calls that never ran were counted as done in a claude.ai chat summary line. This records the permission-decline versus executed-tool accounting boundary. |
| entry_2_1_332_stats_large_damaged_transcript_input_lag_freeze | /stats lag and transcript-keyboard freeze fixed for transcripts holding many damaged lines | official-public-docs-derived | Official changelog fix: resuming a session and /stats could freeze for seconds when a transcript held many damaged lines; keys also lagged while /stats read large transcripts, and debug logging with a language server flooding stderr worsened the lag. The entry records transcript corruption and diagnostic-volume performance boundary. |
| entry_2_1_332_cloud_default_model_refused_non_enforced_list | Cloud session failing when gateway refused default model and non-enforced availableModels named neither it nor an older model | official-public-docs-derived | Official changelog fix: a session could fail when the cloud refused its default model and an availableModels list that was not enforced named neither that model nor an older model. This records cloud model-selection failure boundary between enforced and non-enforced lists. |
| entry_2_1_332_windows_company_pc_short_no_output_start_exit | Windows company PC startup exiting with no output stability fix | official-public-docs-derived | Official changelog Windows improvement: Claude Code could exit with no output shortly after start on some company PCs; stability was improved. The entry records this public startup regression class; machine policy internals are not inferred. |
| doc_worktree_existing_name_reuse | Worktree name reuse: existing named worktree opens instead of a fresh clone | official-public-docs-derived | Official worktree behavior: when --worktree names a worktree that already exists, Claude Code opens it rather than creating a second worktree. Under the default fresh base, a reopened clean worktree resets to the repository default branch only when the documented sandbox, cleanliness and branch conditions hold; this records the public reuse boundary, not local Git internals. |
| doc_checkpoint_double_esc_vim_input_history_boundary | Checkpoint rewind double-Esc rule: empty prompt opens menu; text double-Esc clears and keeps input history | official-public-docs-derived | Official checkpointing documentation: /rewind opens the rewind menu; pressing Esc twice opens it when the prompt input is empty. In vim mode, double Esc is pressed from NORMAL mode. Outside vim mode, if the prompt contains text, double Esc clears the text instead; the cleared text remains in input history and can be recalled with Up after the rewind session. |
| doc_checkpoint_rewound_messages_return_boundary | Rewound messages can return before the next prompt; restore conversation again or send a prompt before exiting | official-public-docs-derived | Official checkpointing edge case: messages returned after rewinding can reappear before the next prompt. To remove them again, run /rewind in the session and select the same prompt, then Restore conversation. Before exiting, send Claude a prompt because Claude Code saves the rewound conversation together with that prompt; restored files remain as rewind left them. |
| doc_checkpoint_clear_previous_session_rewind_entry | Rewind after /clear exposes a previous-session resume entry until exit or another session resumes | official-public-docs-derived | Official checkpointing boundary: if /clear ran earlier in the same Claude Code process, the rewind menu shows an additional top entry labeled /resume <session-id> (previous session). Selecting it resumes the conversation active before /clear. The entry remains available only until Claude Code exits or a different session resumes. |
| doc_checkpoint_guide_summary_preserves_files_and_transcript | Checkpoint summary guidance: summary does not change files; original messages remain in transcript and optional context can guide focus | official-public-docs-derived | Official checkpointing summary rule: summarizing does not change files on disk, and original messages remain in the session transcript, so Claude can still reference their details. To guide summary focus, highlight a Summarize option and type instructions in the add-context row, or use the number key to summarize immediately without instructions. Summary stays in the same session as a targeted /compact; /branch or claude --continue --fork-session preserves the original session for an alternative branch. |
| doc_command_responder_queue_and_immediate | Command while Claude responds: queue versus immediate command handling | official-public-docs-derived | Official commands documentation: most commands submitted while Claude is responding are queued until the current turn finishes; /status, /tasks and /usage run immediately without interrupting the response. Fullscreen dialog commands such as /theme and /help open immediately in current rendering; before v2.1.234 they were queued. |
| doc_session_store_fresh_run_local_durable_store_copy | Fresh-session dual-write durability: local transcript outlives run; store receives mirror copy | official-public-docs-derived | Official SessionStore behavior notes: a fresh session, or a resume with no stored session, writes local transcript under the config directory as the durable run copy while the external store receives a mirror copy. A run resumed from the store deletes its local copy at run end, leaving the store as the only durable copy. A private temporary CLAUDE_CONFIG_DIR can prevent a fresh session from leaving local transcript. |
| doc_cross_session_noninteractive_inbound_socket_and_expiry | Non-interactive -p session binds an inbox socket; held messages keep the dialogExpiry deadline and bare mode has no socket | official-public-docs-derived | Official cross-session messaging documentation: a claude -p session binds an inbox socket like an interactive session, so a long-running worker can receive messages and appears in the listing; bare-mode sessions do not bind the socket, cannot receive messages, and do not appear. A non-interactive session cannot show an approval dialog; a held message keeps the dialogExpiry deadline, five minutes by default, and is delivered if an allow mode or setting applies before expiry, otherwise dropped and reported expired to a reachable sender. |
| doc_agent_view_target_directory | Repository, registered worktree, existing-session and grouped-row target directory selection | official-public-docs-derived | Official agent-view documentation: a new session runs in the directory agent view was opened from. Other targets are a child repository one level below the launch directory, registered git worktrees inside that repository's tree, any directory that already has a session in the list, a shell cd followed by claude --bg, or the selected row's directory when sessions are grouped by directory. Worktrees added outside the repository with git worktree add are not listed; a directory whose name contains a space is not listed. |
| doc_agent_view_background_work_carryover | Background work carryover, relaunch-only dynamic workflow and stopping monitor boundary | official-public-docs-derived | Official agent-view documentation: when a session moves to the background, running background shell commands, backgrounded subagents and /loop scheduled tasks carry over with the session; a subagent carries over only when all work it started can move too. A running dynamic workflow continues only when Claude relaunches it in the background session; running monitors and shell commands started by a subagent stop with the process. A monitor already running stops when the session backgrounds; the Background this session dialog confirms before that stopping work. |
| setting_desktop_transcript_cleanup_days | desktopSessionCleanupPeriodDays ages out Desktop or Cowork transcripts after both retention limits | official-doc-derived | Official settings reference: this age-limit-in-days setting applies to transcripts of sessions the user started or most recently continued in Claude Desktop or Cowork. Without it, transcripts are kept at any age except documented deleted-session cases. A transcript is deleted only after it is older than both this limit and cleanupPeriodDays; with cleanupPeriodDays at its default 30, a seven-day value still retains 30 days. The key is User or Managed scope and ignored in project/local settings. |
| setting_away_summary_enabled | awaySummaryEnabled shows a one-line session recap after returning from away | official-doc-derived | Official settings reference: this Boolean shows a one-line session recap when the user returns to the terminal after a few minutes away; false, or disabling Session recap in /config, stops it. CLAUDE_CODE_ENABLE_AWAY_SUMMARY overrides the key for one session in either direction. |
| cli_flag_session_display_name | --name / -n 会话显示名 | official-public-documentation | CLI 启动标志设置会话显示名；/resume 与终端标题可见，可按名称恢复。仅为展示名，不等同会话 ID。 |
| cli_flag_cloud_session | --cloud 云会话派发标志 | official-public-documentation | 按任务描述创建新云会话；配合 -p 时向既有云会话排队消息。边界为云会话派发，不描述模型或审批规则。 |
| cli_flag_tmux_worktree | --tmux 工作树 tmux 会话标志 | official-public-documentation | 创建工作树对应的 tmux 会话；必须搭配 --worktree，可使用 iTerm2 原生面板，--tmux=classic 选择传统 tmux。 |
| doc_sdk_session_store_resume_temporary_config_dir | SessionStore resume writes transcript to a temporary config directory | official-doc-derived | Official session-storage documentation: when resume or continue uses a SessionStore, the SDK requests the transcript before spawning the subprocess, writes it to a temporary config directory, points CLAUDE_CONFIG_DIR there, and deletes that directory when the run ends. The real config directory is seeded selectively; because the local transcript disappears with the temporary directory, the external store is the only durable copy on this resume path. |
| doc_worktree_binding_clear_recorded_in_transcript | Worktree binding clearance is recorded in the session transcript | official-doc-derived | Official worktrees documentation: when a resumed interactive session cannot return to its worktree and the worktree binding is cleared, the clearance is recorded in the session transcript. If transcript writes are suppressed, the message instead records that the binding could not be cleared and Claude Code will re-check the worktree on a later resume. |
| setting_remote_default_environment_id | remote.defaultEnvironmentId CLI 云会话默认云环境 ID | public-documentation-setting-no-source-code | Picks the default cloud environment for cloud sessions created from the CLI, such as `claude --cloud`; a self-hosted `ccpool_` ID is read only from user and managed settings. |
| doc_agent_view_fork_copy_independent_session | Agent-view /fork copies the conversation; the original and copy stay independent | official-doc-derived | Official agent-view documentation: /fork copies the current conversation into a new background session while the original keeps running. After the fork the two conversations are independent: work done by the copy does not enter the original on its own. Where cross-session messaging is enabled, either session's Claude may still explicitly message the other. |
| setting_auto_compact_enabled | autoCompactEnabled: automatic near-limit conversation compaction on/off setting | official-doc-derived | Official settings reference: autoCompactEnabled has Claude Code compact the conversation automatically when context approaches the limit. true compacts automatically near the limit; false does not compact automatically, while the manual /compact command keeps working. The default is true; DISABLE_AUTO_COMPACT turns auto-compact off for one session, and whichever of the two turns it off, the other cannot turn it back on. If auto-compact is off, idle compaction turns off too. |
| setting_file_checkpointing_enabled | fileCheckpointingEnabled: pre-edit file snapshots enabling /rewind restore | official-doc-derived | Official settings reference: fileCheckpointingEnabled has Claude Code snapshot files before each edit so /rewind can restore them. true snapshots before edits; false does not snapshot, so /rewind cannot restore files. The default is true; CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING turns checkpointing off for one session. In a -p run or Agent SDK session, Claude Code ignores this key unless managed settings set it to false, which keeps checkpointing off; without that false, enable it with the SDK enableFileCheckpointing option or the documented bare -p environment variable. |
| setting_idle_compaction | idleCompaction: away-from-keyboard long-conversation compaction and summary-on-next-message | official-doc-derived | Official settings reference: idle compaction compacts a long conversation you have stepped away from; the next message sends a summary instead of the whole conversation. After compaction the terminal, VS Code chat panel, or desktop app shows the documented idle-compacted notice. It is on by default only for an interactive terminal session, VS Code chat panel, or desktop Code tab on the machine or SSH; auto-compaction must be on; the conversation uses the one-hour prompt cache TTL; context reaches the token threshold, changeable from the default 200,000; and about an hour has passed since the last request with the computer awake until then. Set the key to false to turn idle compaction off. |
| entry_2_1_332_compaction_summary_attribution_fix | 2.1.332 压缩摘要在重载、恢复或分叉后不再显示为本人提示 | official-public-changelog-entry | 官方 changelog 2.1.332：修复压缩摘要在重新加载、恢复或分叉压缩会话后显示为用户自己的提示，并出现在 Rewind 与提示历史中的归属问题。条目只记录公开会话展示边界，不记录内部摘要算法或提示模板。 |
| doc_session_independent_fresh_context | Session independence: each new session starts a fresh context window | capability-derived | 新会话默认携带独立上下文窗口，不继承前一会话对话历史；跨会话持久信息依靠 Auto Memory、CLAUDE.md 等显式记忆与指令渠道。 |

## Skill

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| skill_workflow | 可复用技能工作流 | capability-derived | 提示词封装的重复工作流；经 Skill 工具执行，可声明 allowed-tools、disallowed-tools、hooks |
| wf_codebase_overview | 工作流：代码库概览与定位相关代码 | configuration-documentation | 先宽后窄提问：高层概览 → 架构模式 → 数据模型 → 认证等专项；定位与某功能相关的代码；适配 monorepo/大型仓库配置 |
| wf_bug_fix | 工作流：错误复现与修复 | configuration-documentation | 提供报错信息与复现命令/堆栈 → 请求修复建议 → 应用修复；需说明间歇性或稳定复现步骤 |
| wf_refactor | 工作流：安全重构 | configuration-documentation | 识别遗留 API → 获取重构建议 → 保持行为不变地改造 → 跑测试验证；小步可测增量，必要时保持向后兼容 |
| wf_test_generation | 工作流：测试补全与用例生成 | configuration-documentation | 识别未覆盖函数 → 生成测试脚手架 → 补充边界/错误条件/异常输入用例 → 运行并修复失败；沿用项目既有测试风格与框架 |
| wf_pull_request | 工作流：变更总结与 PR 创建 | configuration-documentation | 总结变更 → 创建 PR → 补充描述上下文；会话经 gh pr create / glab mr create 或处理既有 PR 与 PR 关联；claude --from-pr <id> 按 PR 过滤会话选择器 |
| wf_documentation | 工作流：文档补全与规范核对 | configuration-documentation | 识别缺注释函数 → 生成 JSDoc/docstring 等文档 → 补充示例与上下文 → 核对项目文档规范；指定文档风格与公开 API/复杂逻辑覆盖 |
| wf_image_context | 工作流：图片作为上下文输入 | configuration-documentation | 拖拽粘贴或提供图片路径；图片用于错误截图、UI 设计稿、数据库结构图等视觉上下文；可由视觉内容生成 CSS/HTML 建议；单会话可使用多张图片 |
| wf_parallel_worktree | 工作流：worktree 并行会话隔离 | configuration-documentation | claude --worktree <name> 在独立分支检出中启动隔离会话；多终端并行编辑互不冲突；仓库需至少一次提交；清理与 .worktreeinclude 见 Worktrees 文档 |
| wf_plan_before_edit | 工作流：编辑前计划评审 | configuration-documentation | plan 模式下只读文件并提出计划，批准前不落盘；claude --permission-mode plan 或会话内 Shift+Tab 切换；状态栏显示 plan mode on |
| wf_pipe_noninteractive | 工作流：管道输入与非交互批处理 | configuration-documentation | stdin 管道（如 git log \| claude -p）配合 -p 非交互模式用于 CI、pre-commit 与批量处理；输出格式、权限标志与 fan-out 见非交互模式文档 |
| skill_command_legacy | 旧版命令文件 .claude/commands/（已并入 Skills 兼容保留） | configuration-documentation | 自定义命令已合并入技能；旧 .claude/commands/ Markdown 文件继续可用；多文件需求可迁移为技能 |
| guide_academy | Claude Academy 免费自学课程（Code 101 / Code in Action） | documentation-public | 官方自助课程集合，含 Claude Code 101 与 Claude Code in Action；文档导航条目 |
| skill_claude_api | claude-api 技能（推荐 ant apply 版本化管理 Managed Agents 资源） | documentation-public | 内置技能更新为推荐使用 ant apply 将 Managed Agents 资源保持为版本受控文件；2.1.282 changelog 记录 |
| skill_when_to_use | 技能 frontmatter: when_to_use 触发条件字段 | configuration-documentation | 追加到 description 的触发上下文（触发短语/示例请求）；与 description 合计在技能列表截断于 1536 字符 |
| skill_argument_hint | 技能 frontmatter: argument-hint 自动补全提示 | configuration-documentation | 补全时显示的参数提示，如 [issue-number]、[filename] [format] |
| skill_user_invocable | 技能 frontmatter: user-invocable 菜单可见性 | configuration-documentation | false 时仅 Claude 可调用：从 / 菜单隐藏且 /name 不运行；用于后台知识类技能；默认 true |
| skill_disallowed_tools | 技能 frontmatter: disallowed-tools 本回合移除工具 | configuration-documentation | 技能激活时从可用工具池移除的工具；下一消息发送后限制解除；与 deny 规则一样不能在其他工具仍存在时移除 EndConversation |
| skill_model_override | 技能 frontmatter: model 回合级模型覆盖 | configuration-documentation | 技能激活期间使用的模型，仅作用当前回合，不写入设置；被组织 availableModels 允许名单排除时沿用当前会话模型；fork 上下文下设置 fork 子代理模型 |
| skill_effort_override | 技能 frontmatter: effort 回合级推理强度覆盖 | configuration-documentation | 覆盖会话 effort 等级但不覆盖 CLAUDE_CODE_EFFORT_LEVEL 环境变量；可选 low/medium/high/xhigh/max，可用等级取决于模型；fork 下作用于 fork 子代理 |
| skill_context_fork | 技能 frontmatter: context=fork 子代理上下文运行 | configuration-documentation | 设为 fork 时在 fork 子代理上下文中运行；配合 agent 字段指定子代理类型 |
| skill_background_flag | 技能 frontmatter: background 后台等待开关 | configuration-documentation | 仅与 context=fork 配合；false 时在调用技能的回合等待 fork 子代理结果，而非后台运行；默认 true |
| skill_hooks_reg | 技能 frontmatter: hooks 技能注册钩子 | configuration-documentation | 技能被调用时注册并在会话剩余期间运行的 Hooks；once 选项与技能 Hooks 限制见 Hooks 文档 |
| skill_arg_indexed | 技能参数占位符：$ARGUMENTS[N] 与 $N 索引形式 | configuration-documentation | 按 0 基索引取参数（$ARGUMENTS[0] / $0）；命名参数经 arguments 字段映射位置；索引位置无参数时保留字面文本，命名占位符展开为空字符串 |
| feat_commit_verify_skill_pre_commit | 提交前运行名为 verify 的项目/用户技能；纯文档或纯测试提交除外 | changelog-derived | 当项目或用户技能中存在名为 verify 的技能时，Claude 在提交前运行该技能；纯文档提交与纯测试提交不触发这一前置检查。 |
| skill_mcp_server_publish | MCP 服务器发布的 Skills（beta）：`server:skill` 菜单条目 | official-document-feature-entry | MCP 服务器可在 beta 阶段发布 Skills；Claude Code `/` 菜单以 `server:skill` 形式显示，其他 Skills 保持原名称。 |
| skill_reserved_computer_use_macos | macOS computer-use 保留 Skill 名称冲突规则 | official-document-feature-entry | 开启 computer use 后，`computer-use` 成为保留 Skill 名称；同名用户 Skill 或命令停止加载，启动通知要求改名。 |
| fix_project_skills_worktree_untracked_load | --worktree 会话加载主仓库未跟踪 .claude/skills 项目技能 | official-public-changelog-entry | 修复 --worktree 会话中主仓库 .claude/skills 未被 Git 跟踪时项目技能未加载的问题。 |
| entry_2_1_332_computer_use_reserved_skill_name_mac | macOS computer-use reserved skill name blocks local command load | official-document-derived-entry | 开启 computer-use 的 Mac 上 computer-use 成为保留技能名；同名本地技能或命令停止加载，并在启动通知中提示改名。 |
| doc_team_parallel_domain_review | Agent team workflow: parallel domain code review（安全/性能/测试覆盖并行评审） | configuration-documentation | 官方 Agent Teams 工作流：把同一 PR 的评审标准拆成互不重叠的领域，由不同队友分别聚焦安全影响、性能影响与测试覆盖；lead 在队友完成后汇总发现。 |
| doc_team_competing_hypotheses | Agent team workflow: competing hypotheses investigation（对抗性假设排查） | configuration-documentation | 官方 Agent Teams 工作流：根因不明时派生多名队友各自调查独立假设，并互相反驳其他理论；通过辩论结构避免顺序调查被首个理论锚定，最终汇总共识发现。 |
| doc_workflow_notes_noncode_folder | 工作流：笔记与非代码 Markdown 目录处理 | public-documentation-workflow | Claude Code 可在笔记库、文档目录或 Markdown 集合中搜索、编辑和重组内容；.claude/ 目录与其他工具配置目录并存，文件在每次工具调用时新鲜读取。 |
| wf_delegate_research_subagents | Workflow: delegate research to subagents（委派研究任务给子代理） | official-public-documentation-workflow | 大型代码库探索在子代理独立上下文窗口中读取文件，仅回传结论摘要，以保持主会话上下文干净；边界是研究结果依赖子代理定义的工具、提示与权限。 |
| wf_pipe_claude_scripts | Workflow: pipe Claude into scripts（把 Claude 管道接入脚本） | official-public-documentation-workflow | 以非交互 `claude -p` 形式把 CLI 输出和标准输入接入 CI、pre-commit 钩子或批处理脚本；边界是输出格式、权限标志与 fan-out 模式需按 headless 文档配置。 |
| doc_workflow_pr_session_resume_by_pr | 工作流：PR 关联会话按 PR 恢复 | official-public-documentation | 通过 gh pr create、glab mr create 或处理现有 PR 建立会话关联；可用 claude --from-pr <number> 打开按 PR 过滤的会话选择器，或在 /resume 选择器粘贴 PR URL。 |
| doc_workflow_pipe_claude_into_scripts | 工作流：非交互 CLI 管道接入脚本 | official-public-documentation | 将命令输出管道传给 claude -p 做 CI、预提交钩子或批处理；输出格式、权限标志与 fan-out 模式由非交互模式文档约束。 |
| doc_action_skill_prompt_invocation | Action prompt 输入调用仓库或插件 Skill | proprietary-all-rights-reserved | Action 的 prompt 输入既接受纯文本，也接受 Skill 调用；仓库 .claude/skills 技能需在 Action 步骤前运行 actions/checkout，打包插件技能需先安装对应插件市场与插件。 |
| wf_codebase_exploration_recipe | Common workflow: understand new codebase prompt recipe | official-public-documentation | 面向陌生代码库的概览、导航与窄化提问提示模式，可在任意 Claude Code 表面使用。 |
| wf_bug_debugging_recipe | Common workflow: fix bugs efficiently prompt recipe | official-public-documentation | 高效定位复现、缩小范围并修复缺陷的提示模式；与测试、重构和 PR 流程衔接。 |
| wf_refactoring_recipe | Common workflow: refactor code prompt recipe | official-public-documentation | 在保持行为与测试通过前提下进行小步重构的提示模式。 |
| wf_test_workflow_recipe | Common workflow: work with tests prompt recipe | official-public-documentation | 编写、运行与完善测试用例并匹配项目既有测试模式的提示模式。 |
| wf_pull_request_recipe | Common workflow: create pull requests prompt recipe | official-public-documentation | 汇总变更、生成 PR 描述并衔接评审完善的提示模式。 |
| wf_documentation_recipe | Common workflow: handle documentation prompt recipe | official-public-documentation | 补齐、核对与更新项目文档的提示模式，可衔接笔记与非代码目录。 |
| wf_notes_noncode_recipe | Common workflow: notes and non-code folder prompt recipe | official-public-documentation | 处理笔记、Markdown 与非代码目录内容的提示模式，避免把非代码资料误当源码改动。 |
| wf_image_input_recipe | Common workflow: work with images prompt recipe | official-public-documentation | 把图片作为上下文输入并引用文件、目录或图片的提示模式。 |
| wf_capability_self_query_recipe | Common workflow: ask Claude about its capabilities prompt recipe | official-public-documentation | 围绕可用能力、文档边界与示例问题进行自身能力查询的提示模式。 |
| wf_resume_previous_conversation_recipe | Common workflow: resume previous conversations prompt recipe | official-public-documentation | 跨多次会话恢复先前对话、延续未完成任务的提示模式。 |
| wf_parallel_worktree_recipe | Common workflow: run parallel sessions with worktrees prompt recipe | official-public-documentation | 使用 Git worktree 隔离并行会话，避免并发编辑相互冲突的提示模式。 |
| wf_plan_before_editing_recipe | Common workflow: plan before editing prompt recipe | official-public-documentation | 先形成计划并在改动落盘前评审的提示模式，受计划权限模式约束。 |
| wf_research_delegation_recipe | Common workflow: delegate research to subagents prompt recipe | official-public-documentation | 把研究任务委派给子代理，主上下文只保留结论的提示模式。 |
| wf_script_pipe_batch_recipe | Common workflow: pipe Claude into scripts prompt recipe | official-public-documentation | 将 CLI 管道接入脚本、CI 与批处理流程的提示模式。 |
| doc_workflow_bundled | 内置捆绑工作流（Bundled workflows） | official-public-docs-derived | 动态工作流提供可直接运行的捆绑流程；用户选择后由 Workflow 工具编排子代理执行。 |
| doc_workflow_saved_reuse | 保存并复用工作流（Save the workflow for reuse） | official-public-docs-derived | Claude 生成的工作流可保存为可复用流程；后续任务可再次加载同一脚本而不必逐轮重写。 |
| doc_chrome_webapp_test_workflow | Chrome Web 应用测试流程（Web app testing workflow） | official-public-docs-derived | Chrome 集成可用于本地 Web 应用测试、表单验证、视觉回归和用户流程检查；流程依托浏览器工具与会话上下文。 |
| improve_verify_skill_run_before_commit_except_docs_tests | 提交前运行名为 verify 的用户或项目技能；纯文档与纯测试提交除外 | changelog-derived | 当项目或用户技能包含名为 verify 的技能时，Claude 现在被要求在提交前运行；docs-only 与 tests-only 提交除外。 |
| doc_team_plan_before_implement | Agent Teams 队友先计划后实现（plan before implementing） | official-public-document-entry | 官方工作流建议队友在实施前先形成计划，使 lead 可在写代码前检查方向；条目记录流程顺序与评审时机，不包含内部提示模板。 |
| doc_team_research_review_sequencing_workflow | Agent Teams 先研究评审再实施的团队序列（research and review first） | official-public-document-entry | 官方建议从研究与评审类队友起步，先收集上下文和评估方案，再让实现队友动手；条目记录阶段顺序，不预设模型组合或内部提示。 |
| doc_large_codebase_per_directory_skills | Per-directory monorepo skills: package-scoped .claude/skills directories and frontmatter paths glob | official-public-docs-derived | Official large-codebase docs: a subdirectory can define package-scoped skills under its .claude/skills directory, committed beside that area’s code; Claude loads a relevant skill on demand. A repository-root skill can instead be scoped to matching files with the paths frontmatter glob. Skills loaded from --add-dir follow the documented additional-directory skill/CLAUDE.md boundary. |
| doc_skill_reference_vs_action | Reference skill versus action skill: knowledge supply versus invocable workflow | official-document-derived-entry | Overview documentation: reference skills provide knowledge Claude uses through the session; action skills tell Claude to perform a specific workflow such as a /deploy checklist. The distinction separates reusable reference material from runnable procedures. |
| glossary_bundled_skills | Bundled skills: prompt-based playbooks included with Claude Code | official-doc-derived | Official glossary: bundled skills such as /batch, /code-review, /debug and /loop differ from fixed-logic built-in commands; they give Claude a detailed prompt that can spawn agents, read files and adapt to the codebase. |
| doc_workflow_saved_meta_block_and_body | Saved workflow `meta` block, JavaScript body and helper functions | official-public-docs-derived | Official workflows documentation: a saved .js workflow begins with an `export const meta` object literal containing name and description; the plain-JavaScript body orchestrates agents with `agent()`, `pipeline()`, and `parallel()`, and may also call `phase()` for titled progress groups, `log()` for messages, and read the global `args`. Non-literal values in `meta` remove `/<name>` autocomplete; body syntax errors are reported when the workflow runs. |
| doc_workflow_name_scope_project_personal_precedence | Project and personal workflow loading: nearest project directory, project wins on name clash | official-public-docs-derived | Official workflows documentation: in a monorepo with several `.claude/` directories, saving to the project location writes to the closest existing `.claude/workflows/` between the working directory and repository root, or the root if none exists. Project workflows load from every such directory along the path; when two project entries define the same name, the one nearest the working directory runs. If a project workflow and a personal workflow share a name, the project workflow runs. |
| doc_extension_reference_skill_vs_action_skill | Reference skill versus action skill | official-public-documentation | Reference skill 提供 Claude 在会话中使用的可复用知识；Action skill 指示 Claude 执行特定可调用工作流。 |
| cmd_team_onboarding | `/team-onboarding`: generate teammate onboarding guide from recent usage history | official-public-docs-derived | Official commands documentation: /team-onboarding analyzes the past 30 days of Claude Code sessions, commands and MCP server usage and produces a Markdown guide a teammate can paste as a first message to start quickly. Team and Enterprise claude.ai subscribers may also receive a share link a teammate can open directly in Claude Code. |
| doc_large_codebase_package_scoped_skill_directory | Per-package .claude/skills directory and SKILL.md scoped skill boundary | official-public-docs-derived | A subdirectory can define stack-scoped skills under its own .claude/skills directory; SKILL.md frontmatter names and describes the skill, the skill loads on demand when relevant, and it is committed beside the package code. |
| doc_feature_skill_mcp_composition | Skill + MCP composition: MCP connection supplied, skill documents usage patterns | official-public-docs-derived | In the documented feature layering, MCP provides the external connection while a skill teaches Claude how to use that connection well; the two are complementary rather than substitutes. |
| doc_feature_skill_subagent_composition | Skill + Subagent composition: reusable skill spawns isolated parallel workers | official-public-docs-derived | A skill can delegate to subagents for parallel work; subagents run in isolated context and return summarized results, keeping the main conversation focused. |
| doc_command_skill_chain_six_limit | Command skill chaining: up to six skills in one message | official-public-docs-derived | Official commands documentation: a terminal message can load several skills with separate slash entries; up to six skills may be chained, and trailing text is passed to each as arguments. This records the message-level composition limit, not per-skill internals. |
| doc_headless_stdin_pipe_and_script_reviewer | Non-interactive stdin pipe feeds diff or log to claude -p; wrapper script acts as project linter or reviewer | official-doc-derived | Official headless documentation: a non-interactive call reads stdin, so a build log or diff can be piped in and the response redirected out; a package script can wrap claude -p as a project-specific typo linter or reviewer. Piping the diff means the reviewer does not need Bash permission to read it; this entry records the documented script boundary, not a general permission bypass. |
| ch_foreground_subagent_task_tracking_tools_fix | Changelog fix: foreground subagent keeps enabled TaskCreate/Get/Update/List and TodoWrite tracking tools | capability-derived | 官方 changelog 修复：前台子代理有时缺少已启用的任务跟踪工具 TaskCreate、TaskGet、TaskUpdate、TaskList 或 TodoWrite；修复后跟踪工具随子代理启动配置保留。 |

## Surface

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| surface_terminal | 终端 CLI 形态 | proprietary-all-rights-reserved | 命令行完整 CLI，文件编辑、命令执行、项目管理均在终端完成 |
| surface_vscode | VS Code / Cursor 扩展 | proprietary-all-rights-reserved | 编辑器内联 diff、@-mention、计划评审与会话历史 |
| surface_jetbrains | JetBrains IDE 插件 | proprietary-all-rights-reserved | IntelliJ/PyCharm/WebStorm 等交互 diff 与选择上下文共享；依赖独立安装的 CLI |
| surface_desktop | 桌面应用 | proprietary-all-rights-reserved | 独立于 IDE/终端运行；可视化 diff、多会话并排、定时任务、云端会话 |
| surface_web | Web 浏览器形态 | proprietary-all-rights-reserved | 浏览器内无本地环境启动长任务，可处理本地不存在的仓库与并行会话 |
| cli_subprocess_mode | CLI 子进程调用模式（-p / JSON 输出） | proprietary-all-rights-reserved | 以子进程方式运行 CLI，使用 -p 标志与 --output-format json，供 Python/TypeScript 以外的语言驱动同一代理循环。 |
| surface_terminal_cli | Terminal CLI 终端命令行形态 | proprietary-all-rights-reserved | 功能最全的 CLI，直接在终端编辑文件、运行命令、管理项目；原生安装脚本、Homebrew、WinGet 三种安装渠道 |
| feat_vscode_status_dialog | VS Code Status 状态对话框（/status） | proprietary-all-rights-reserved | VS Code 面板：/status 打开，展示会话版本、账户、模型与服务器详情 |
| feat_vscode_sandbox_dialog | VS Code Sandbox 沙箱对话框（/sandbox） | proprietary-all-rights-reserved | VS Code 面板：展示沙箱模式、未沙箱回退与排除命令；从面板菜单或 /sandbox 打开 |
| feat_vscode_chrome_dialog | VS Code Claude in Chrome 对话框（/chrome） | proprietary-all-rights-reserved | VS Code 面板：扩展状态、安装、重连与权限页面、默认启用设置；从面板菜单或 /chrome 打开 |
| feat_vscode_connector_check_connection | VS Code claude.ai 连接器授权后检查连接入口 | changelog-derived | 2.1.288 VS Code 修复：授权后连接器仍显示 Needs authentication 时，MCP 服务器对话框提供 Check connection。边界：仅修复 IDE 连接器状态诊断，不扩展 MCP 权限。 |
| fix_phone_cowork_session_prompt_suggestion | 手机加入跨设备 Cowork 云会话时提示建议缺失修复 | changelog-derived | 手机加入由另一设备启动的 Cowork 云会话时，提示建议不再缺失。 |
| fix_terminal_code_block_render_freeze | 短代码块未闭合 script 标签与深层 ${} 替换导致渲染冻结修复 | changelog-derived | 2.1.289 修复：含大量未闭合 <script> 标签或深层嵌套 ${} 替换的短代码块，不再冻结终端；同一渲染缺陷也修复已发布 Artifact 页面在读者浏览器标签页中的崩溃。边界：仅修正界面文本渲染，不改变代码块内容、模型输出或 Artifact 数据。 |
| fix_vscode_new_conversation_view_scope | VS Code 新建会话快捷键只作用于当前 Claude 视图修复 | changelog-derived | 2.1.289 修复：Cmd/Ctrl+N 新建对话只在当前可见 Claude 视图开始会话，不再向每个可见 Claude 视图都启动对话。边界：修正快捷键视图归属，不改变会话隔离或权限模式。 |
| fix_vscode_archive_next_session_resume | 归档当前会话后聊天窗口误恢复下一会话修复 | changelog-derived | 2.1.289 修复：归档当前展示的会话后，聊天视图启动新对话，而不是恢复下一个已保存会话。边界：修正会话选择器的归档后状态，不删除或迁移已归档 transcript。 |
| fix_vscode_auth_status_signout_revert | VS Code auth status 改动导致频繁登出的回退修复 | changelog-derived | 2.1.289 修复：回退 2.1.288 中 VS Code 侧 claude auth status 的改动，避免该改动使会话更频繁地触发登出。边界：仅恢复认证状态展示行为，不改变登录授权、令牌有效期或权限模式。 |
| fix_windows_piped_raw_mode_exit | Windows 管道或重定向输入下交互式 Raw mode 挂起崩溃改为说明退出 | changelog-derived | 2.1.289 修复：Windows 上交互式 claude 在输入被管道或重定向时，不再因 Raw mode 不支持而挂起或崩溃；现在说明原因并退出，管道输入应使用 -p。边界：改善 CLI 启动失败诊断，不改变非交互模式的工具与权限语义。 |
| mobile_app_surface | Claude mobile app 移动端会话形态 | public-product-surface | iOS/Android Claude 应用形态，可与 Web、桌面和 CLI 会话衔接；远程控制与任务派发属于跨设备会话通道。 |
| chrome_integration | Claude in Chrome 浏览器集成 | public-product-browser-surface | 连接 Claude Code 与 Chrome 浏览器的产品形态，支持实时 Web 应用调试；公开文档与权限边界单独记录。 |
| feat_vscode_agent_map | VS Code agent map 子代理地图（N agents 页脚胶囊） | proprietary-all-rights-reserved | VS Code 扩展的 “N agents” 页脚胶囊打开会话子代理地图；卡片展示每个代理、停止代理操作与只读 transcript。 |
| fix_cloud_session_first_reply_stream_late | 云会话首条回复流式延迟修复 | proprietary-all-rights-reserved | 云会话首条回复开头文字有时延迟出现；修复后按 Claude 写作过程流式到达。 |
| claude_desktop_open_flag | `claude --desktop`：在当前目录打开 Claude 桌面应用；可配合 `--continue` 或 `--resume <id>` 打开既有会话 | changelog-derived | 官方 changelog：`claude --desktop` 在当前目录打开 Claude 桌面应用；与 `--continue` 或 `--resume <id>` 组合时打开对应既有会话。 |
| feat_vscode_hooks_dialog | VS Code Hooks 对话框（命令菜单查看/增删 Hooks） | proprietary-all-rights-reserved | VS Code 命令菜单中的 Hooks 对话框：查看并在用户、项目、本地设置中添加、编辑、移除 Hooks；托管、插件与会话 Hooks 保持只读。 |
| surface_jetbrains_plugin | JetBrains IDE 插件接入面（IntelliJ IDEA / PyCharm / WebStorm 等） | official-document-feature-entry | JetBrains 系列 IDE 插件提供交互式 diff 查看和选择上下文共享；CLI 作为独立运行前提。 |
| fix_history_picker_duplicate_timestamp_rows | 全屏 Ctrl+R 历史选择器同时间戳重复行修复 | official-public-documentation | 提示共享时间戳时，全屏 Ctrl+R 历史选择器曾出现陈旧重复行；修复覆盖历史行去重展示。 |
| entry_2_1_289_desktop_signin_usage_limit_message | Claude Desktop sign-in and usage-limit message points to app | official-public-document-entry | 改进 Claude Desktop 登录失败与用量限制错误提示，引导用户在桌面应用内处理，而不是终端命令；属于接入面提示边界。 |
| entry_2_1_289_remote_control_already_connected_menu_home_end | Remote Control connected menu Home/End and row click navigation | official-public-document-entry | Remote Control 已连接菜单支持 Home/End 与点击行导航；记录界面接入面交互能力，不涉及远程会话授权。 |
| entry_2_1_273_mobile_qr_single_app_store_surface | Mobile single QR code opens matching app store | official-public-document-entry | /mobile 为 claude.ai/mobile 展示单个二维码，按手机系统打开对应应用商店；属于移动端接入面。 |
| entry_2_1_332_cyber_verification_access_tier | Cyber Verification Program access tier startup header | official-document-derived-entry | 启动头部在适用模型且已登录 claude.ai 账号时，于模型名称旁展示 Cyber Verification Program 访问等级。 |
| entry_2_1_332_vscode_plain_text_tab_command_output_wrap | VS Code plain text tab wraps commands and one-line output | official-document-derived-entry | VS Code 中命令和单行输出在纯文本标签页打开时改为自动换行。 |
| doc_team_display_mode | Agent Teams 显示模式（in-process / split panes） | configuration-documentation | Agent Teams 支持进程内终端面板切换队友，或分屏为每个队友独立窗格；分屏需要 tmux 或 iTerm2，进程内模式可在普通终端使用。 |
| doc_team_teammate_row_hidden_idle | 队友空闲行隐藏与折叠显示规则 | proprietary-all-rights-reserved | 进程内模式下队友出现在输入框下方代理面板；面板整体空闲 30 秒后空闲队友行隐藏，超过三个空闲队友时折叠为 N idle agents；隐藏行在队友下一轮重新出现。 |
| cli_flag_ax_screen_reader | --ax-screen-reader | proprietary-cli-flag-documented-publicly | 渲染屏幕阅读器友好的纯文本输出：扁平文本，去掉装饰边框和动画；强制经典渲染器。 |
| cli_flag_teammate_mode | --teammate-mode | proprietary-cli-flag-documented-publicly | 覆盖 teammateMode 设置，控制队友显示方式：in-process、auto、tmux 或 iterm2。 |
| doc_agent_view_default_open | Agent view 默认打开（Open agent view by default） | official-public-docs-derived | 代理视图可配置为启动时默认打开；用于同时监控多个独立后台会话的任务状态。 |
| doc_chrome_default_enable | 默认启用 Chrome（Enable Chrome by default） | official-public-docs-derived | 官方启动选项可让后续会话默认启用 Chrome 浏览器集成；一次性启动对话框用于说明站点权限边界。 |
| fix_collapsed_row_click_not_expanding_fullscreen | 全屏模式点击折叠行文字间隙只选中行，不展开完整内容 | changelog-derived | Thought for 4s 等折叠行的词间空隙被点击时，原先会在全屏模式下展开；修复后点击间隙只高亮该行，不展开完整转录。 |
| improve_thinking_spinner_45_seconds_deep_in_thought | 长思考 45 秒后 Spinner 显示 deep in thought；恢复输出 token 限制时显示 picking the thought back up | changelog-derived | 长时间思考期间，加载指示器在 45 秒后显示 deep in thought；从输出 token 限制恢复时显示 picking the thought back up。 |
| doc_desktop_code_tab_surface | Claude Desktop Code tab 会话界面 | official-public-docs-derived | 官方 Desktop 文档：Claude Code 在桌面应用中位于 Code tab；每个对话是独立会话，拥有独立聊天历史与项目文件夹，侧边栏可并行列出会话。 |
| doc_jetbrains_diff_viewer_setting | JetBrains IDE diff viewer 代码变更查看与 Diff 工具设置 | official-doc-derived | JetBrains 插件把代码变更打开在 IDE diff viewer 而非终端；该查看方式可通过 /config 中的 Diff 工具设置调整。 |
| doc_jetbrains_selection_context_sharing | JetBrains 当前选择或标签页上下文自动共享给 Claude Code | official-doc-derived | IDE 当前选择或标签页会自动作为选择上下文共享给 Claude Code；匹配 Read deny 规则的文件会阻止该共享。 |
| doc_mobile_qr_entry_commands | /mobile、/ios、/android 显示 QR 码并打开对应应用商店 | official-doc-derived | 在 Claude Code 会话中运行 /mobile 会显示 claude.ai/mobile 的 QR 码，打开手机对应应用商店；/ios 与 /android 命令执行相同入口。iPad 安装同一 iOS 应用。 |
| entry_2_1_331_vscode_fix_with_claude_quickfix | VS Code Test Peek / Test Results：Fix with Claude Code 快速修复入口 | official-document-derived-entry | 测试窥视面板与 Test Results 视图中的错误、警告和失败测试提供 Fix with Claude Code 快速修复动作；问题文本进入聊天框，由代理继续处理。 |
| entry_2_1_331_vscode_source_control_add_to_chat | VS Code Source Control：变更文件右键 Add to Chat | Surface | Source Control 视图中变更文件的右键菜单提供 Add to Chat；选中文件被 @ 提及到聊天输入，便于把代码变更上下文带入后续请求。 |
| entry_2_1_331_vscode_merge_conflict_resolve_command | VS Code 合并冲突：编辑器标题与 Merge Changes 组的 Resolve Merge Conflicts | official-document-derived-entry | 存在合并冲突的文件在编辑器标题和 Source Control 的 Merge Changes 组提供 Resolve Merge Conflicts 命令，引导处理冲突文件。 |
| entry_2_1_327_tui_classic_renderer_name | /tui classic：非全屏渲染器名称；/tui default 仍可用 | official-document-derived-entry | 终端界面提供 /tui classic 作为非全屏渲染器名称；/tui default 命令仍然可用，用于切换默认渲染模式。 |
| entry_2_1_332_held_message_always_deliver_prompt | Held message “Always deliver” prompt from another session | official-document-derived-entry | Session / surface behavior: when a held message arrives from another session, the prompt includes “Always deliver” so the user can choose delivery; this records the prompt affordance, not message content or authorization. |
| entry_2_1_332_mismatched_model_footer_persists | Persistent model-mismatch footer on a different-model session | official-document-derived-entry | The footer remains while a flagged message keeps the session on another model until the user picks a model with /model; it records UI persistence, not a model-switch permission. |
| entry_2_1_332_context_command_fullscreen_compact_output | /context shorter fullscreen output and single-unit legend | official-document-derived-entry | /context produces shorter fullscreen output to reduce scrolling off a short window; the legend names its unit once; context display compaction, not a change to context limits. |
| doc_setting_worktree_desktop_location | `worktree.location`: Desktop SSH remote-machine worktree folder | official-public-docs-derived | Official worktree settings: only the desktop app reads this user-scoped remote-machine folder for SSH session worktrees; `--worktree`, EnterWorktree, isolated subagents, and background sessions ignore it. A Worktree folder configured on the SSH connection takes precedence. |
| doc_statusline_shell_script_stdin_json | Status line shell script receives JSON session data on stdin and prints displayed output | official-document-derived-entry | Official statusline documentation: the customizable bottom status bar runs a configured shell script; it receives JSON session data on stdin and displays whatever the script prints for persistent context, cost, git, or other tracked session information. The record covers the public configuration/output boundary, not a stored transcript or internal status renderer. |
| doc_keybindings_bindings_array_context_actions | Keybindings configuration file bindings array maps per-context keystrokes to actions | official-document-derived-entry | Official keybinding documentation: keybindings.json is an object with a bindings array; each block specifies a context and a map of keystrokes to actions, and file changes are detected and applied without restarting Claude Code. This records the public configuration schema boundary, not internal key event processing. |
| doc_artifact_owner_gallery_and_session_picker | Artifact gallery and /artifacts owner-plus-shared session picker | official-public-docs-derived | Official Artifacts documentation: the browser page header links to the claude.ai gallery listing artifacts the user created; /artifacts lists owned artifacts and shared artifacts, with current-session entries first. Selector actions open, attach, copy the link or delete an owned non-cloud artifact after confirmation. |
| doc_sdk_session_store_delete_session_operation | deleteSession SDK operation routes to the optional SessionStore.delete adapter method | official-doc-derived | Official supported-operations list: deleteSession accepts a sessionStore and, when the adapter implements delete, calls the adapter deletion path. The Python equivalent is delete_session_via_store; without an adapter method, store-backed deletion remains a no-op. |
| setting_ide_auto_connect | autoConnectIde connects to a running IDE from an external terminal | official-doc-derived | Official settings reference: this Boolean connects Claude Code to a running IDE automatically when started from an external terminal. Inside a VS Code or JetBrains terminal, or with --ide, connection still applies. CLAUDE_CODE_AUTO_CONNECT_IDE overrides the key for one session in either direction. |
| setting_ide_extension_auto_install | autoInstallIdeExtension lets /ide install the running IDE extension from an external terminal | official-doc-derived | Official settings reference: this Boolean lets /ide install the Claude Code IDE extension in a running VS Code, Cursor, or Devin Desktop when the command runs from an external terminal. Claude Code does not install or update the extension when starting claude. CLAUDE_CODE_IDE_SKIP_AUTO_INSTALL=1 skips one session even when the key is true. |
| setting_default_to_agents_view | defaultToAgentsView: open agent view for bare claude unless agent view is disabled | official-doc-derived | Official settings reference: defaultToAgentsView opens agent view instead of a new conversation when claude runs with no arguments. true opens agent view unless agent view has been turned off; false starts a new conversation for a bare claude invocation. This global config key complements the existing disableAgentView boundary; Claude Code ignores it in settings.json. |
| setting_ax_screen_reader | axScreenReader: screen-reader-friendly flat text renderer; tui setting inactive while active | official-doc-derived | Official settings-reference: axScreenReader renders flat text without decorative borders or animations; screen-reader mode uses the classic renderer, so tui has no effect while active, and attached background sessions still render fullscreen. Scope and available values follow the official reference. |
| setting_claude_in_chrome_default_enabled | claudeInChromeDefaultEnabled 默认启用 Chrome 集成开关 | official-doc-derived | 官方 settings-reference：该键让每次交互式 CLI 会话默认开启 Chrome 集成，无需每次传 --chrome；Remote Control 启动的项目线程会话跟随此键，bypassPermissions 模式除外。v2.1.287 起也适用于 VS Code 扩展会话；从 /chrome 或启动对话框开启默认 Chrome 时写入。 |
| doc_claude_code_interface_list | Claude Code access interfaces: terminal, desktop, IDE, claude.ai/code, Remote Control, Slack and CI/CD | proprietary-all-rights-reserved | 官方列出终端、桌面应用、IDE 扩展、claude.ai/code、Remote Control、Slack 与 CI/CD 管道等交互界面；界面决定呈现与操作方式，底层代理循环保持一致。 |

## Tool

| ID | 名称 | 许可证状态 | 摘要 |
| --- | --- | --- | --- |
| tool_artifact | Artifact 制品发布工具 | capability-derived | 将 HTML/Markdown 发布为 claude.ai 私有交互页面；可分享公开链接或组织内共享 |
| tool_ask_user | AskUserQuestion 提问工具 | capability-derived | 多选问题收集需求或澄清歧义；问题默认保持开放直到作答 |
| tool_lsp | LSP 语言服务器工具 | capability-derived | 经语言服务器提供跳转定义、引用查找、类型错误与警告等代码智能 |
| tool_monitor | Monitor 后台监控工具 | capability-derived | 后台运行命令并逐行回传输出；可打开 WebSocket 将入站消息作为事件 |
| tool_task | Task 任务清单工具组 | capability-derived | TaskCreate/Get/List/Update 管理任务列表；TodoWrite 默认禁用，可经环境变量恢复 |
| tool_workflow | Workflow 动态工作流工具 | capability-derived | 后台编排多个子代理并返回合并结果的脚本化工作流 |
| tool_cron_remote | RemoteTrigger 云端定时任务工具 | capability-derived | 创建/更新/运行/列出 claude.ai 云端定时任务；受套餐与托管渠道限制 |
| tool_send_message | SendMessage 跨代理/会话消息 | capability-derived | 向队友、子代理或其他本地/远端会话发消息；可附 5–10 词摘要预览 |
| tool_list_agents | ListAgents 代理列表工具 | capability-derived | 列出可 SendMessage 的子代理、队友、其他本地会话及云端/远程会话 |
| tool_mcp_wait | WaitForMcpServers 等待 MCP 服务 | capability-derived | 等待后台仍在连接的 MCP Server；ToolSearch 启用时由 ToolSearch 承担等待 |
| tool_end_conversation | EndConversation 结束会话工具 | capability-derived | 会话持续出现辱骂输入或用户确认结束时终止会话；不触发 PreToolUse/PostToolUse |
| tool_enter_worktree | EnterWorktree 进入 Git Worktree 工具 | capability-derived | 创建隔离 git worktree 并切入，或切换到已有 worktree |
| tool_exit_worktree | ExitWorktree 退出 Worktree 工具 | capability-derived | 离开 worktree 会话回到原目录；在自身独立工作目录运行的子代理不可用 |
| tool_list_mcp_resources | ListMcpResourcesTool MCP 资源列表工具 | capability-derived | 列出已连接 MCP Server 暴露的资源；桌面应用与第三方提供商不可用 |
| tool_read_mcp_resource | ReadMcpResourceTool MCP 资源读取工具 | capability-derived | 按 URI 读取指定 MCP 资源 |
| tool_repl | REPL JavaScript 执行工具 | capability-derived | Code Mode 开启时运行 Claude 编写的 JavaScript；权限检查覆盖其中工具调用 |
| tool_report_findings | ReportFindings 代码审查结论工具 | capability-derived | 以结构化列表报告审查发现，每条含文件、摘要与失败场景，可带 category 标签 |
| tool_schedule_wakeup | ScheduleWakeup 自节奏循环唤醒工具 | capability-derived | 为自节奏 /loop 重排下一轮迭代（1 分钟到 1 小时）；stop:true 取消待唤醒 |
| tool_search_plugins | SearchPlugins 插件目录检索工具 | capability-derived | 检索 claude.ai 插件目录；与 ListPlugins 同会话可用 |
| tool_search_skills | SearchSkills 技能目录检索工具 | capability-derived | 检索 claude.ai 技能；与 ListPlugins 同会话可用 |
| tool_send_feedback | SendFeedback 反馈草稿工具 | capability-derived | 起草产品问题或会话行为反馈报告，排队待用户审阅后再发送，不主动外发 |
| tool_send_user_file | SendUserFile 文件送达工具 | capability-derived | 将会话生成的报告、图、截图或制品发送到设备；display 控制 render/attach 展示方式 |
| tool_share_onboarding | ShareOnboardingGuide 入职指南分享工具 | capability-derived | 上传 ONBOARDING.md 返回共享链接；Team/Enterprise 订阅可用，由 /team-onboarding 调用 |
| tool_subagent_handback | SubagentHandback 子代理结果回交工具 | capability-derived | 把子代理最终报告交付给接收会话；仅 auto 模式，分类器审阅后投递 |
| tool_suggest_plugin | SuggestPluginInstall 插件建议卡片工具 | capability-derived | 展示可添加的建议插件卡片；与 ListPlugins 同会话可用 |
| tool_suggest_skills | SuggestSkills 技能建议卡片工具 | capability-derived | 展示可添加的 claude.ai 技能卡片；与 ListPlugins 同会话可用 |
| tool_task_get | TaskGet 任务详情工具 | capability-derived | 按 ID 检索指定任务完整详情；默认仅部分模型提供，可 opt-in |
| tool_task_output | TaskOutput 后台任务输出工具 | capability-derived | v2.1.277 已移除；后台任务输出改由 Read 读取输出文件 |
| tool_tool_search | ToolSearch 延迟工具检索加载工具 | capability-derived | 工具搜索启用时检索并加载延迟注册的工具 |
| tool_bash | Bash Shell 命令执行工具 | built-in-tool | 在环境中执行 shell 命令；内置一组只读命令免审批；权限规则与 Monitor 共用 |
| tool_power_shell | PowerShell 原生命令执行工具 | built-in-tool | 按平台原生执行 PowerShell 命令；可用性受操作系统限制 |
| tool_glob | Glob 文件模式匹配工具 | built-in-tool-optional-default | 按模式查找文件；macOS/Linux/WSL 默认可能由 Bash 内 find 替代 |
| tool_grep | Grep 文件内容搜索工具 | built-in-tool-optional-default | 按内容模式搜索文件；默认可选，常由 Bash grep 替代 |
| tool_notebook_edit | NotebookEdit Jupyter 单元格编辑工具 | built-in-tool | 修改 Jupyter Notebook 单元格内容 |
| tool_list_plugins | ListPlugins 插件列表工具 | extension-tool | 列出当前 claude.ai 账号启用的插件；需云端会话或桌面应用，第三方提供商不可用 |
| tool_list_skills | ListSkills 技能列表工具 | extension-tool | 列出账号启用的技能；可用会话与 ListPlugins 相同 |
| tool_push_notification | PushNotification 桌面/手机推送通知工具 | session-cloud-tool | 本地会话发桌面通知；Remote Control 或云端会话可发手机推送；经 Anthropic 托管基础设施，Bedrock/Foundry 等渠道不可用 |
| tool_skill_exec | Skill 技能执行工具 | extension-tool | 在主会话执行技能；可提示设置 allowed-tools、disallowed-tools、hooks，支持 MCP Server 提供的技能 |
| tool_task_create | TaskCreate 任务清单创建工具 | built-in-task-tool | 在任务列表新建任务；默认仅列出的模型提供，其他模型需 opt-in |
| tool_task_list | TaskList 任务清单列表工具 | built-in-task-tool | 列出全部任务及当前状态；模型可用性同 TaskCreate |
| tool_task_stop | TaskStop 后台任务停止工具 | built-in-task-tool | 按 ID 停止运行中的后台任务；也可停止队友或命名后台代理；无匹配时列出运行中代理 |
| tool_task_update | TaskUpdate 任务状态更新工具 | built-in-task-tool | 更新任务状态、依赖、详情或删除任务；模型可用性同 TaskCreate |
| tool_todo_write | TodoWrite 会话待办清单工具 | built-in-task-tool | 管理会话任务清单；默认禁用，让位给 Task 工具组；可经环境变量 CLAUDE_CODE_ENABLE_TASKS=0 恢复 |
| tool_propose_skills | propose_skills 技能建议卡片工具 | extension-tool | 展示待审阅并保存到账号的技能卡片；部分云端会话（如 Cowork）可用 |
| tool_read | Read 文件读取工具 | capability-derived | 读取指定文件内容；工作目录与附加目录内只读不提示，目录外路径仍需权限确认 |
| tool_write | Write 文件创建/覆盖工具 | capability-derived | 创建或整体覆盖文件；文件修改类操作在手动模式下需审批，授权仅持续到会话结束 |
| tool_edit | Edit 定向编辑工具 | capability-derived | 对已有文件做靶向片段编辑；文件修改类操作需审批，授权不持久化到仓库设置文件 |
| tool_web_fetch | WebFetch 网页内容抓取工具 | capability-derived | 抓取指定 URL 内容；除内置预批准文档域名外需审批；规则可按仓库与域名永久保存 |
| tool_web_search | WebSearch 网络搜索工具 | capability-derived | 执行网络检索；手动模式需审批；授权可按仓库永久保存 |
| tool_enter_plan_mode | EnterPlanMode 进入计划模式工具 | capability-derived | 切换到计划模式，在编码前先设计方案；只读研究阶段由 Plan 子代理配合 |
| tool_exit_plan_mode | ExitPlanMode 提交计划审批并退出计划模式工具 | capability-derived | 向用户展示计划等待批准后退出计划模式；被 deny 规则移除时计划模式无法还原 |
| tool_agent | Agent 子代理派生工具 | capability-derived | 派生拥有独立上下文窗口的子代理处理任务；启用 agent teams 时携带 name 的调用可启动队友而非子代理 |
| tool_cron_create | CronCreate 会话内定时任务创建工具 | capability-derived | 在当前会话内调度循环或一次性提示任务；属于会话级定时任务，区别于云端 RemoteTrigger 任务 |
| tool_cron_delete | CronDelete 会话内定时任务取消工具 | capability-derived | 按 ID 取消会话内已调度的定时任务 |
| tool_cron_list | CronList 会话内定时任务列表工具 | capability-derived | 列出当前会话内全部已调度定时任务 |
| tool_remote_trigger | RemoteTrigger 云端定时任务工具 | capability-derived | 在 claude.ai 创建/更新/运行/列出云端调度任务（原 routines），支撑 /schedule；需订阅套餐，Bedrock/Vertex/Foundry 等第三方通道不可用 |
| mcp_cmd_remove | claude mcp remove 服务器移除命令 | capability-derived | 实验结束后按名称从配置移除 MCP 服务器；与 add 命令对应 |
| mcp_reset_project_choices | claude mcp reset-project-choices 重置项目审批 | capability-derived | 撤销已忽略的项目级服务器审批选择；重启会话后重新弹出批准提示 |
| bp_init_command | /init 从代码库生成初始 CLAUDE.md | capability-derived | /init 依据仓库结构生成起始版 CLAUDE.md；后续工作以删减冗余行为主 |
| bp_btw_command | /btw 不入历史的快速问答 | capability-derived | /btw 回答一次性小问题，不向会话历史追加条目 |
| bp_context_all | /context all 确认已加载指令文件 | capability-derived | 会话内 /context all 用于核对 CLAUDE.md 等指令文件是否已被模型加载 |
| flag_debug | --debug / --debug-file 调试日志开关与日志路径 | capability-derived | --debug 按过滤器（如 mcp,startup）开启调试；--debug-file 指定日志文件路径并隐式开启调试，优先级高于 CLAUDE_CODE_DEBUG_LOGS_DIR |
| flag_disable_slash | --disable-slash-commands 禁用技能与命令 | capability-derived | 本次会话禁用全部 skills 与斜杠命令 |
| flag_environment | --environment 自托管云环境会话 ID | capability-derived | 在给定 ID（ccpool_ 前缀）的自托管环境上创建新云会话；v2.1.224 起可用，部分标志组合被拒绝 |
| flag_exclude_dynamic_prompt | --exclude-dynamic-system-prompt-sections 动态提示段外移 | capability-derived | 把用户相关动态上下文（如记忆目录）从系统提示移入首条用户消息，提升跨用户/机器的提示缓存复用；仅默认系统提示生效，受 --system-prompt 覆盖 |
| flag_exec | --exec PTY 后台 shell 任务 | capability-derived | 以 PTY 后台作业方式运行 shell 命令而不启动 Claude 会话；配合 --bg 从 shell 启动 |
| flag_forward_subagent_text | --forward-subagent-text 子代理文本与思考块转发 | capability-derived | 在输出流中以 assistant/user 消息（带 parent_tool_use_id）转发子代理文本与思考块，可重建子代理 transcript；需 --print 与 stream-json；可用环境变量 CLAUDE_CODE_FORWARD_SUBAGENT_TEXT 开启 |
| flag_json_schema | --json-schema 结构化输出 JSON Schema | capability-derived | 为 print 模式结构化输出指定 JSON Schema；非法 schema 退出报错；format 关键字作为标注接受，不做客户端校验 |
| flag_maintenance | --maintenance 启动前维护 Hooks 运行 | capability-derived | print 模式下在会话前以 maintenance matcher 运行 Setup Hooks |
| flag_max_budget | --max-budget-usd 花费上限（美元） | capability-derived | print 模式 API 估算花费达到上限即停止；子代理花费计入上限；可能略超上限需留余量；恢复既有会话的历史总额不计入；v2.1.217 起强制执行停止后台子代理 |
| flag_max_turns | --max-turns 代理回合数上限 | capability-derived | print 模式限制代理回合数，默认不限；stream-json 下回合截止时仍排队的消息保留到下一回合并使用自身限额 |
| flag_no_chrome | --no-chrome 禁用 Chrome 浏览器集成 | capability-derived | 本次会话关闭 Chrome 浏览器集成 |
| flag_permission_prompts | --permission-prompts 无人值守审批应答方式 | capability-derived | print 模式设置谁应答权限提示：默认 host 交给 SDK 宿主或 permission-prompt-tool；none 表示无人应答，提示改为拒绝；v2.1.259 起可用 |
| flag_plugin_dir | --plugin-dir 目录/zip 本地插件加载 | capability-derived | 本次会话从目录、.zip 或插件文件夹加载插件；每个标志一个路径，可重复；文件夹形态需 v2.1.265 起 |
| flag_plugin_url | --plugin-url URL 插件归档加载 | capability-derived | 本次会话从 URL 拉取插件 .zip；可重复标志或单值内空格分隔多个 URL |
| flag_prompt_suggestions | --prompt-suggestions 预测下一条用户提示消息 | capability-derived | 每个产生预测的回合输出 prompt_suggestion 消息；短对话可能不产生；需 --print、stream-json 与 --verbose |
| mcp_wait_tool | WaitForMcpServers 等待未连接 MCP 服务器工具 | capability-derived | 未启用工具搜索时使用；服务器后台连接期间 Claude 等待其完成；工具搜索开启时等待发生在 ToolSearch 调用内部；恢复会话后首次连接最多持有调用 10 秒 |
| tool_suggest_plugin_install | SuggestPluginInstall 推荐插件安装卡片 | capability-derived | 展示可添加插件的推荐卡片；与 ListPlugins 同会话可用；卡片由用户确认后才安装 |
| tool_task_output_removed | TaskOutput 已移除（v2.1.277），后台输出改用 Read 读取输出文件 | capability-derived | TaskOutput 在 v2.1.277 移除；后台任务输出改由 Read 工具读取输出文件；保留条目记录工具退役边界，避免引用已删除接口 |
| tool_ask_user_question | AskUserQuestion 多选澄清提问工具 | capability-derived | 向用户提出选择题以收集需求或消除歧义；问题默认保持开放直到作答；Manual 模式下工作区内不触发审批提示 |
| tool_powershell | PowerShell 原生命令工具 | proprietary-all-rights-reserved | Windows 原生执行 PowerShell 命令；无 Git Bash 时自动启用；有 Git Bash 时按账号/变量开关；PreToolUse 经 tool_input.command 接收命令串，Hook 匹配须用 Bash\|PowerShell 复合名 |
| tool_exit_worktree_remove | ExitWorktree 工作树清理与风险拒绝 | capability-derived | 退出 worktree 会话返回原目录；子代理已在自身工作目录运行时不可用；blockWritesOutsideWorkingDirectories 开启时被移除或拒绝；v2.1.327 起无法检查工作树或发现未推送提交等风险时移除工作树 |
| tool_monitor_websocket | Monitor 后台命令与 WebSocket 事件监听 | capability-derived | Monitor 后台运行命令并把每行输出回喂 Claude；也可打开 WebSocket，把每条入站消息作为事件处理，用于日志、文件变化或轮询状态的会话内反应 |
| tool_monitor_deadline | Monitor 后台监控任务时限 | capability-derived | Monitor 默认 5 分钟时限，最长 30 分钟；非交互 -p 单次提示运行中最长 10 分钟。到达截止时间后任务结束，Claude 收到一条通知，需要继续观察时再启动新任务。 |
| fix_lsp_dynamic_capability_timeout | LSP 动态能力注册或无响应服务 60 秒超时 | changelog-derived | 2.1.288 修复：语言服务器使用动态能力注册或停止响应时，LSP 工具调用不再无限挂起；按服务器 requestTimeout 在 60 秒后超时。 |
| fix_inter_session_message_undelivered_notice | 跨会话消息被持有时未送达提示与 SDK 中途可见 | changelog-derived | 2.1.288 修复：目标会话仍持有消息时，发送方不再误报已送达；提示说明未送达并命名目标会话；SDK 会话可在轮次中途获知该状态。 |
| fix_plugin_lsp_placeholder_values | 插件 LSP Server 配置占位符未替换修复 | changelog-derived | 插件 LSP Server 的 initializationOptions 与 settings 不再收到字面 ${user_config.*} 与 ${CLAUDE_PLUGIN_ROOT}；改为替换后值或清单默认值。 |
| fix_artifact_org_design_system_missing | Artifact 幻灯片与设计遗漏组织设计系统修复 | changelog-derived | Team/Enterprise 或托管设置机器上，Artifact 工具启动幻灯片或设计时不再遗漏组织设计系统。 |
| fix_mcp_protocol_version_double_or_stale_call | MCP Server 协议版本切换导致工具重复调用或连接失败修复 | changelog-derived | 2.1.289 修复：MCP Server 改变所支持的 MCP 协议版本后，连接器工具调用不再偶发运行两次，也不再在重启前持续失败。边界：修正协议协商后的调用状态，不放宽 MCP Server 的工具、资源或权限边界。 |
| fix_remote_file_upload_timeout_35s | 云会话与 Remote Control 文件上传超时由 30 秒放宽到 35 秒 | changelog-derived | 2.1.289 修复：文件上传在 30 秒超时附近完成时不再失败；等待时间调整为 35 秒。边界：延长传输等待，不扩大可发送文件类型、大小限制或远端会话可访问目录。 |
| fix_remote_oversize_image_scale_down | 远端会话超 8000 像素图片发送失败改为缩放副本修复 | changelog-derived | 2.1.289 修复：PNG、JPEG、WebP 图片任一边超过 8000 像素时，远端会话不再发送失败，改为发送缩放后的副本。边界：只处理图片尺寸适配，不解除附件类型、大小或远端目录权限限制。 |
| fix_headless_mcp_refused_call_auth_state | 无头会话 MCP Server 单次拒绝调用后误报需认证修复 | changelog-derived | 2.1.289 修复：无头会话中，MCP Server 一次调用被拒绝后，即使后续调用成功，也不再持续报告该服务器需要认证。边界：修正连接状态判定，不跳过 OAuth、作用域或服务器访问策略检查。 |
| flag_append_subagent_system_prompt_file | --append-subagent-system-prompt-file 子代理系统提示文件入口 | configuration-documentation | 当命令行 --append-subagent-system-prompt 文本过长时，可改用 --append-subagent-system-prompt-file 从文件读取追加到子代理系统提示的内容。边界：文件内容只是子代理提示补充，不替代子代理 frontmatter、tools 字段或权限定义。 |
| fix_remote_attachments_16_file_limit | 云端/遥控会话附件超过 16 个时不再只送达首批 | changelog-derived | changelog 修复：Claude apps 消息附带 17 至 20 个文件时，此前只送达前 16 个；修复后附件数量上限行为与消息送达口径一致。边界：描述公开文件送达修复，不记录附件上传协议或内部分片实现。 |
| fix_workflow_subagent_stall_restart | Workflow 子代理连接停滞时不再从原始提示重启 | changelog-derived | changelog 修复：Workflow 工具派生的子代理在响应中途连接停滞数分钟后，不再从原始提示重新启动；停滞恢复路径保留已有执行上下文。边界：属于动态工作流代理调度修复，不收录工作流引擎内部队列或状态机。 |
| tool_web_fetch_content_negotiation_headers | WebFetch 请求头：Claude-User UA 与 Markdown Accept | configuration-documentation | 官方工具参考：WebFetch 发出的 User-Agent 头以 Claude-User 开头，Accept 头偏好 Markdown 而非 HTML；支持内容协商的服务端可直接返回 Markdown。该条目只记录公开请求头行为，不包含抓取内容、凭证或内部网络实现。 |
| tool_web_search_domain_scope | WebSearch 单次八次检索与 allowed/blocked 域名范围 | configuration-documentation | 官方工具参考：单次 WebSearch 最多向后端发起八次搜索；可用 allowed_domains 限定主机、blocked_domains 排除主机，两类清单不能在同一次调用中合并。搜索后端本身不可配置；要使用其他搜索提供商，需接入对应 MCP 服务器暴露的搜索工具。 |
| perm_webfetch_rule_sandbox_domain_split | WebFetch 裸规则与 domain 规则区别：domain 规则同时写入沙箱域名清单 | official-public-docs-derived | 裸 WebFetch 规则只控制工具调用，不改变沙箱命令可达主机；WebFetch(domain:*) 或具体 domain 规则会同时影响沙箱允许/拒绝域名。Artifact 页面读取另有规则：裸 deny/ask 不覆盖，覆盖 claude.ai 或内容主机的 domain 规则才限制。 |
| feat_mcp_tool_result_images_persisted_file | MCP 工具返回图片保存为文件，供 Bash/Read 打开 | changelog-derived | MCP 工具结果中的图片会被保存为文件，使 Bash、Read 等工具可以直接打开查看。 |
| feat_monitor_notification_output_exit_single | Monitor 最终输出与退出码合并为一条通知，节省模型回合 | changelog-derived | Monitor 后台脚本的最终输出与退出状态合并为一条通知送达，不再分成两条通知，从而节省一次模型回合。 |
| fix_mcp_connector_protocol_version_reconnect | MCP 连接器协议版本切换重复调用与重连修复 | proprietary-all-rights-reserved | MCP 服务器切换支持的协议版本时，连接器工具调用偶尔重复或在重启前失败；该修复区分协议版本变化并避免重复执行。 |
| fix_mcp_tool_search_bare_name | MCP 工具裸名搜索匹配规则 | open-standard-reference | 工具搜索按完整 mcp__server__tool 名称选择；修复后裸名选择也能返回对应 MCP 工具，不再无匹配。 |
| fix_mcp_list_changed_loop_cpu | MCP list_changed 通知紧循环高 CPU 修复 | open-standard-reference | MCP 服务器紧循环发送 list_changed 通知时，不再造成持续高 CPU 和重复工具列表请求。 |
| fix_mcp_tool_org_blocked_warning_icon | /mcp 工具列表组织阻断工具警告图标 | open-standard-reference | /mcp 工具列表一次展示更多工具，支持翻页键和鼠标滚动；组织阻断的工具标记警告图标。 |
| built_in_gh_api_cloud_session | 云会话内置 `gh api`：镜像无 GitHub CLI 时可用；过滤文件名、jq 与错误中的控制字符不外泄到终端 | changelog-derived | 官方 changelog：云会话镜像未安装 GitHub CLI 时提供内置 `gh api`；内置实现会过滤文件名、jq 过滤器与 GitHub 错误中的终端控制字符。 |
| disable_web_fetch_env | `CLAUDE_CODE_DISABLE_WEB_FETCH` 环境变量关闭 WebFetch 工具 | changelog-derived | 官方 changelog：设置 `CLAUDE_CODE_DISABLE_WEB_FETCH` 环境变量可关闭 WebFetch 工具；该开关只控制 WebFetch，不替代网络沙箱域名规则。 |
| feat_vscode_on_demand_diagnostics | VS Code 按需诊断工具（读取 Problems 面板错误与警告） | proprietary-all-rights-reserved | 按需诊断工具：Claude 在面板中可随时读取 Problems 面板当前错误与警告，不再仅限编辑文件后的瞬间。 |
| cap_artifact_watch_idle_deadline_3_5h | 自动 Artifact 监听空闲 3.5 小时截止与重新挂载 | official-public-changelog-entry | 自动挂载而非用户显式请求的 Artifact 监听在无活动 3.5 小时后结束；再次发布或监听该 Artifact 会重新挂载监听。 |
| fix_mcp_task_handle_long_id_1024 | MCP 任务句柄长 ID（≤1024 字符）支持修复 | official-public-documentation | MCP 工具调用曾在服务器任务 ID 超过 128 字符时报 malformed task handle；修复后最长 1024 字符的 ID 可工作。 |
| fix_mcp_malformed_reply_hang_timeout | 本地/WebSocket MCP 畸形回复挂起超时修复 | official-public-documentation | 本地或 WebSocket MCP 服务器返回畸形回复时，工具调用曾挂起最长 30 分钟；修复覆盖该异常回复路径。 |
| fix_grep_empty_match_multiline_non_utf8 | Grep 空匹配、多行与非 UTF-8 文件编号修复 | official-public-documentation | 修复 Grep -o 文件末尾无换行的空匹配、多行模式空行或非 UTF-8 文件行号错位，以及 -A/-B 在零 -C 旁被忽略。 |
| fix_tool_input_large_list_typed_array_refused | 工具输入超大列表与 Typed Array 拒绝边界 | official-public-documentation | Code Mode 曾静默跳过输入列表超过 4096 项的工具调用，超大 Typed Array 会冻结；修复改为拒绝超限输入并避免冻结。 |
| fix_notebook_null_output_traceback_read | 空输出或无 traceback 错误输出 Notebook 读取修复 | official-public-documentation | 读取输出为 null、或错误输出没有 traceback 的 Notebook 曾失败；修复覆盖这类单元格输出读取路径。 |
| fix_push_notification_headless_active_first_minute | 无头运行推送通知首分钟活动状态修复 | official-public-documentation | PushNotification 曾在无头运行（例如定时任务）第一分钟报告终端活动；修复后按是否请求移动端推送判断。 |
| fix_read_named_pipe_timeout_hang | Read / @提及 / 压缩在无写入命名管道上的 20 秒超时 | official-public-documentation-entry | 针对未被写入的命名管道（如被锁定 secrets manager 挂载的 .env），Read、@提及和压缩不再挂起，超过 20 秒失败。 |
| improvement_artifact_publish_existing_update | Code Mode 发布 Artifact 前读取制品并更新已有制品 | official-public-documentation-entry | Code Mode 丢弃 worktree 变更前需确认；发布前读取 artifact 文件，并更新已有 artifact 而非重复创建。 |
| improvement_mcp_tool_search_description_whole | 工具搜索完整展示适配窗口的长 MCP 工具描述 | official-public-documentation-entry | Code Mode 工具搜索在长 MCP 工具描述可放入窗口时完整展示，避免描述截断导致错误调用。 |
| fix_linux_clipboard_package_message | Linux 剪贴板图片读取失败提示安装 wl-clipboard 或 xclip | official-public-documentation-entry | Linux 无法从剪贴板读取图片时，Ctrl+V 提示明确需安装 wl-clipboard 或 xclip 对应包。 |
| improvement_glob_parallel_windows_many_cores | Windows 多核本地目录 Glob 并行遍历与限时已发现结果返回 | official-public-documentation-entry | 6 核及以上 Windows 机器上，Glob 并行遍历大目录；搜索达到时间限制时返回已发现结果。 |
| entry_2_1_289_heapdump_js_heap_native_label_fix | heapdump summary JS heap versus native memory classification fix | official-public-document-entry | 修复 /heapdump 摘要在内存位于 JS 堆快照时仍错误称多数内存为 native 的标签分类问题。 |
| fix_notebook_edit_cell_attachment_refused | NotebookEdit 拒绝把附件单元格改为代码 | proprietary-all-rights-reserved | 修复 NotebookEdit 在单元格类型变更时保存无效 notebook；带有附件的单元格不能被改成代码单元格。 |
| fix_at_mention_file_read_size_notice | @ 提及超长文本文件给出尺寸与读取方式提示 | proprietary-all-rights-reserved | 带扩展名的 @ 文本文件即使前 2000 行已超读取上限也会被静默丢弃；修复后代理获知文件大小及读取方式。 |
| fix_grep_empty_match_multiline_utf8_boundary | Grep -o 空匹配、多行与非 UTF-8 行号边界修复 | proprietary-all-rights-reserved | 修复 Grep -o 在文件末尾无最后换行时漏空匹配、多行模式插入空行或非 UTF-8 文件行号错位，以及 -A/-B 上下文遗漏问题。 |
| fix_design_sync_renamed_uploaded_file_deletion | Claude Design 按变更名称存储文件时，/design-sync 不再误删刚上传文件 | proprietary-all-rights-reserved | Claude Design 按变更名称存储文件时，/design-sync 不再误删刚上传文件 |
| fix_artifacts_list_partial_load_retry | Artifact 列表分页请求失败后重试；仍无法加载完整列表时给出警告，不再误报空列表 | proprietary-all-rights-reserved | Artifact 列表分页请求失败后重试；仍无法加载完整列表时给出警告，不再误报空列表 |
| fix_plugin_mcp_server_removed_on_reload_listing | 插件重载移除正在连接的 MCP 服务器后，/mcp 不再继续列出该服务器 | proprietary-all-rights-reserved | 插件重载移除正在连接的 MCP 服务器后，/mcp 不再继续列出该服务器 |
| doc_ask_user_question_timeout | AskUserQuestion auto-continue timeout (`askUserQuestionTimeout`) | official-public-documentation-entry | 未回答的 AskUserQuestion 问题可按 askUserQuestionTimeout（60s/5m/10m）自动关闭，让 Claude 继续；超时不会代替用户作答。来源：官方 tools-reference 文档。 |
| doc_tool_send_feedback_draft_conditions | SendFeedback 草稿触发条件与本地未发送边界 | proprietary-all-rights-reserved | SendFeedback 工具在工具或命令持续失败、无法完成请求、发现错误或被要求提交反馈时生成 Claude 草拟反馈；v2.1.238 及以上可用，草稿未发送前仅保留在本地。 |
| doc_powershell_tool_enable_environment | PowerShell 工具启用变量与平台依赖边界 | proprietary-all-rights-reserved | CLAUDE_CODE_USE_POWERSHELL_TOOL=1 或 settings.json env 开启 PowerShell 工具；启用后 Claude 通过原生 PowerShell 执行命令，平台依赖与自动检测规则单独记录。 |
| cli_flag_advisor | --advisor | proprietary-cli-flag-documented-publicly | 服务端 advisor 工具会话模型别名：fable、opus、sonnet 或完整模型 ID；优先于 advisorModel 设置。 |
| entry_2_1_332_mcp_task_handle_id_1024_chars | MCP task handle ID supports up to 1024 characters | changelog-derived | 官方 changelog 2.1.332：MCP 服务器任务 ID 超过 128 字符时曾报 malformed task handle；修复后最长 1024 字符的任务句柄 ID 可用。条目只记录公开长度边界。 |
| entry_2_1_332_code_mode_tool_input_list_typed_array_boundary | Code Mode tool input list >4096 items and large Typed Array refusal boundary | changelog-derived | 官方 changelog 2.1.332：Code Mode 曾静默跳过输入列表超过 4096 项的工具调用；超大 Typed Array 会冻结，修复后该类输入被拒绝。条目记录公开输入规模边界。 |
| entry_2_1_332_grep_o_empty_match_multiline_nonutf8_fix | Grep -o empty match, multiline empty line, non-UTF-8 numbering and -A/-B with zero -C fix | changelog-derived | 官方 changelog 2.1.332：Grep 修复 -o 在文件末尾无换行时漏掉空匹配；多行模式下 -o 增加空行或非 UTF-8 文件行号错位；零 -C 时 -A/-B 曾被忽略。 |
| tool_notebook_edit_cell_modes | NotebookEdit：replace / insert / delete 与 cell_id 定位 | built-in-tool | NotebookEdit 按 cell_id 逐单元格修改 Jupyter Notebook：replace 覆盖单元格源码（默认），insert 在目标后新增单元格且无 cell_id 时置于开头，delete 删除目标单元格；insert 需要 code 或 markdown 单元格类型。 |
| tool_lsp_navigation_actions | LSP 代码智能：定义、引用、类型、符号、实现与调用层级 | capability-derived | LSP 工具除类型错误和警告外，可直接导航：跳转符号定义、查找全部引用、获取位置类型信息、列出文件符号、按名称搜索工作区符号、查找接口实现、追踪调用层级；云会话不启动插件语言服务器。 |
| fix_foreground_subagent_task_tracking_tools | 前台子代理保留任务跟踪工具 TaskCreate/Get/Update/List 与 TodoWrite | changelog-derived | 在已启用任务跟踪工具的会话中，前台子代理原先偶尔缺失 TaskCreate、TaskGet、TaskUpdate、TaskList 与 TodoWrite；修复后这些工具按子代理工具池保留。 |
| improve_send_now_subagent_command_background | 子代理视图发送即时消息时，运行中的子代理命令转入后台 | changelog-derived | 子代理视图中使用发送即时消息（Ctrl+Enter）时，改进后先把子代理正在运行的命令移到后台，使用户消息可以被立即读取。 |
| improve_monitor_event_rows_printed_output_not_description | Monitor 事件行展示事件打印内容，不重复等待未完成事件的固定描述 | changelog-derived | Monitor 事件行原先重复描述而不展示实际输出；改进后每行显示事件打印内容，且不再在每个事件后重复未完成事件的等待提示。 |
| improve_web_fetch_safety_check_rate_limit_no_retry_loop | 域名安全检查限流的 WebFetch 错误提示不要循环重试 | changelog-derived | 域名安全检查被限流时 WebFetch 的错误原先可能诱发循环重试；改动后错误提示明确要求不要在循环中重试。 |
| change_artifact_publish_refuse_network_share_unmapped | Artifact 发布拒绝网络共享路径；仅 --add-dir 映射的网络盘除外 | changelog-derived | Artifact 发布改动：网络共享路径（\\host\share 路径或 /net 自动挂载）会被拒绝；只有通过 --add-dir 添加的映射网络驱动器允许。 |
| doc_tool_notebook_replace_cell_clears_outputs | NotebookEdit 替换代码单元格会清除执行计数与已保存输出 | official-doc-derived | NotebookEdit 替换代码单元格时，该单元格执行计数和文件内已保存输出会被清除；要恢复输出需重新运行该单元格及依赖其函数、变量的下游单元格。 |
| fix_read_partial_view_token_notice | Read 大文件 PARTIAL view 截断提示 | official-public-docs-derived | 整文件读取超过 token 限制时，Read 返回截断首页并标注 PARTIAL view，而不是直接硬错误；截断边界不等于完整文件内容。 |
| fix_artifact_publish_connector_unknown_tools | Artifact 发布拒绝未声明连接器工具名 | official-public-docs-derived | Artifact 发布时只接受连接器实际声明的工具；全部缺失则拒绝发布，部分缺失给出警告，避免把不存在的工具名写入发布链路。 |
| doc_ask_user_question_multiple_choice_or_free_text | AskUserQuestion 多选选项、Other 行与备注自由文本输入 | official-public-docs-derived | 官方 tools-reference：AskUserQuestion 在需要决策或澄清时提出多选问题；用户可选择选项，也可通过 Other 行或备注字段输入自有文本。该条目记录交互输入口径，不改变审批权限。 |
| doc_bash_command_runs_in_separate_process | Bash 工具每条命令在独立进程中运行 | official-public-docs-derived | 官方 tools-reference：Bash 工具将每条命令放入单独进程运行；命令之间的工作目录、环境变量与持久化范围以官方持久化规则为准，进程隔离不等于共享 shell 会话。 |
| doc_websearch_backend_returns_titles_urls_not_pages | WebSearch 后端返回标题与 URL，不抓取结果页 | official-public-docs-derived | 官方 tools-reference：WebSearch 查询 Anthropic 网络搜索后端并返回结果标题与 URL；它不抓取页面，读取搜索结果页面需后续调用 WebFetch。条目区分搜索结果检索与页面内容读取。 |
| doc_write_full_content_no_append_or_merge | Write 以完整内容创建或覆盖文件，不追加或合并 | official-public-docs-derived | 官方 tools-reference：Write 创建新文件或用提供的完整内容覆盖已有文件；它不追加、不做内容合并。覆盖前是否要求当前会话读过已有文件，取决于模型与文件条件。 |
| doc_websearch_session_cap_and_refill | WebSearch 每会话次数上限可由环境变量调高但不能关闭；交互式会话按速率补充，补充速率可配置 | official-public-doc | 官方 tools-reference：CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION 提高上限；CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR 调整每小时补充量；/clear 重置计数。 |
| doc_jetbrains_diagnostic_sharing_get_diagnostics | JetBrains 通过 getDiagnostics 读取 IDE lint 与语法检查诊断 | official-doc-derived | 诊断共享机制下，Claude 调用 getDiagnostics 工具读取 IDE 检查结果，例如 lint 和语法错误；Claude Code 不会在编辑后自行持续向插件请求诊断。 |
| doc_jetbrains_file_reference_keyboard_shortcut | JetBrains 文件引用快捷键插入 @file:line 范围引用 | official-doc-derived | macOS 使用 Cmd+Option+K，Linux/Windows 使用 Alt+Ctrl+K，可插入如 @src/auth.ts#L1-99 的文件引用；快捷键把当前 IDE 选择转换为可传递给会话的文件路径引用。 |
| entry_2_1_331_notebook_add_cell_to_chat | Notebook 单元格菜单：Add Cell to Chat 附带输出或错误 | official-document-derived-entry | VS Code Notebook 单元格菜单提供 Add Cell to Chat；附加单元格时连同其输出或错误信息一起进入聊天输入，供后续对话引用。 |
| entry_2_1_330_vscode_workflows_open_agent_map | VS Code /workflows：打开运行中工作流的代理地图 | official-document-derived-entry | VS Code 的 /workflows 命令打开代理地图，展示正在运行的工作流及其代理状态；与既有 Workflow 动态工作流工具组对应。 |
| entry_2_1_323_artifact_docx_asset_upload | Artifact 工具支持 .docx 资产上传 | official-document-derived-entry | Artifact 工具的资产上传范围新增 .docx 文档；文档作为附件资产发布，其内容与生成过程不属于本体结构事实。 |
| entry_2_1_332_listplugins_account_scope_description | ListPlugins description distinguishes claude.ai account-enabled plugins from locally installed /plugin plugins | official-document-derived-entry | Official changelog: ListPlugins tool description now states it lists plugins enabled on the claude.ai account, rather than plugins installed locally through /plugin. This models the listing-scope clarification, not an installation or synchronization rule. |
| doc_sdk_custom_tool_annotation_and_access_policy | Agent SDK custom tool annotations and per-tool approval/access policy | official-document-derived-entry | Official custom-tools reference: a custom tool has name, description, input schema, and handler; SDK in-process MCP server registration wraps the tool. This entry records annotations and per-tool access/approval policy, separating custom tool definition from the general MCP protocol surface. |
| doc_sdk_todo_lifecycle_and_progress_watch | Todo lifecycle states and structured progress-change observation | official-document-derived-entry | Official todo-tracking reference: in sessions with task-tracking tools, Claude keeps a written todo list and updates item status; lifecycle states are Created/pending, Activated/in_progress, Completed, and Removed/deleted. This records lifecycle and observation behavior alongside the existing Task/TodoWrite tool anchors. |
| doc_mcp_list_configured_servers_command | claude mcp list: list configured MCP servers | official-public-documentation-entry | The list command enumerates configured MCP servers; output also surfaces configuration warnings and connection status rather than tool semantics alone. |
| doc_mcp_get_server_details_command | claude mcp get: details for one configured MCP server | official-public-documentation-entry | The get command returns details for a named server. Detail output redacts credential-like text and omits the expanded server URL when it can carry secrets. |
| doc_artifact_private_interactive_web_page | Artifact published as a private interactive web page rather than terminal text | official-document-derived-entry | Overview documentation: an artifact publishes session output as a private, interactive web page for output the user wants to see or share visually instead of terminal text. Privacy and sharing remain governed by product permissions. |
| doc_sdk_custom_tool_definition_four_parts | Custom tool definition: name, description, input schema and validated handler | official-document-derived-entry | Agent SDK custom-tools documentation: a tool helper registers a unique callable name, a description Claude reads when choosing a call, the accepted input schema, and an async handler that receives validated arguments. The handler result separates required content blocks from optional structuredContent and isError metadata. |
| doc_sdk_custom_tool_content_block_types | Tool result content array accepts text, image, audio, resource and resource_link blocks | official-document-derived-entry | Agent SDK custom-tools documentation: the required content array may mix result block types text, image, audio, resource and resource_link. TypeScript saves audio to disk and returns a file-path text block; Python drops audio blocks and logs a warning. Resource links expose name, URI and description, with SDK language differences for structured link exposure. |
| doc_sdk_todo_tool_use_result_created_task_id | TaskCreate assigned ID arrives in paired tool_use_result; tracker correlates by tool_use_id | official-document-derived-entry | Todo-tracking documentation: the TaskCreate input does not carry the assigned task ID. The paired user message carries the structured tool output in tool_use_result; for TaskCreate that output contains task.id and subject. A progress tracker matches the tool_result block to its tool_use call by tool_use_id before reading the returned task ID. |
| entry_2_1_332_feedback_draft_not_now_separate_rows | Terminal `/feedback` draft opens on Not now; separate rows send report alone or with transcript | official-changelog-derived-entry | Changelog 2.1.332: terminal `/feedback` drafts open on Not now, with separate rows above to send the report alone or with the transcript. This records the feedback cancellation affordance and submission split; transcript contents remain outside the ontology. |
| doc_todo_creation_conditions_for_multistep_work | Task-tracking todos are created for multi-step tasks, listed work, longer operations and explicit todo requests | official-document-derived-entry | Official todo-tracking documentation: in a session with task-tracking tools, Claude creates todos for complex multi-step work requiring three or more distinct actions, user-provided lists with multiple items, longer operations that benefit from progress tracking, and explicit requests to organize work. Very short or single-step requests may skip todos. |
| entry_2_1_332_task_id_reuse_deleted_task_and_blocker_fix | Task ID reuse, deleted-task revival and completed-task blocker listing fixed after concurrent task updates | official-changelog-derived-entry | Changelog 2.1.332: after several tasks are deleted or updated at once, task IDs no longer reuse values, deleted tasks do not return, and TaskGet no longer lists completed tasks as blockers. This records the task-list consistency boundary; it does not expose internal task storage layout. |
| doc_artifact_comment_threads | Artifact comment threads: activated threads, reply and public-link boundary | official-public-docs-derived | Organization-shared artifacts support comments; Claude reads comments when given the URL or replies only to an activated Send-to-Claude/@claude thread. Public-link-only viewers cannot see or add comments. |
| doc_artifact_mcp_connector_live_data | Artifact MCP connector calls for viewer live data | official-public-docs-derived | Artifact pages can call declared MCP connectors to show live data to viewers; connector availability and approval are runtime publish capabilities, and an artifact itself remains a page without a backend. |
| doc_artifact_declared_file_download | Artifact declared file download control and viewer download boundary | official-public-docs-derived | An artifact can declare a generated-file download control such as a CSV or PNG button. The viewer blocks ordinary page-initiated downloads, including data: and blob: links; downloads are a declared publish capability. |
| entry_2_1_332_bash_symlink_unchanged_diff_editing | Bash edit diff no longer shows an unchanged symlink as edited after reading through it | official-public-docs-derived | Official changelog Linux fix: after Claude read a file through an unchanged symlink, the Bash edit diff showed the symlink as edited. The entry records public filesystem-link diff boundary; Git index internals are not modeled. |
| entry_2_1_332_install_github_app_esc_back_workflow_tick | /install-github-app no longer ticks a workflow again after going back with Esc | official-public-docs-derived | Official changelog fix: /install-github-app ticked a workflow again after the user went back with Esc. This records the GitHub App installation wizard navigation-state boundary; repository permissions and Actions internals remain outside the entry. |
| doc_sdk_structured_output_tool_call_stream_contract | StructuredOutput tool call: injected schema-returning tool call and paired tool_result block | official-public-docs-derived | Official structured-output stream contract: when outputFormat or output_format is set, the message stream carries an undeclared StructuredOutput tool call. Its tool_use input is the object produced for the schema; a matching tool_result reports success, or is_error when the object does not match. Applications should skip StructuredOutput when displaying or logging tool calls. |
| doc_sdk_todo_active_form_progress_label | Todo activeForm: optional in-progress display label carried by task tracker state | official-public-docs-derived | Official tracker state: a tracked task may carry subject, optional activeForm and status. The real-time progress view uses activeForm when a task is in_progress and activeForm exists; otherwise it shows subject. This records the public tracker field and display-selection boundary. |
| doc_custom_tool_multi_tool_server_array | Custom MCP server tools array: multiple registered tools, per-tool allowlist or server wildcard | official-public-docs-derived | Official custom-tools documentation: an in-process MCP server exposes every tool listed in its tools array. With more than one tool on one server, allowedTools may name each tool separately or use a server wildcard such as mcp__weather__* to cover the whole exposed server group. This records the public registration and access-policy boundary; tool ranking internals are not inferred. |
| fix_notebook_attachment_cell_type_refused | NotebookEdit refuses changing an attachment-bearing cell to a code cell | official-public-docs-derived | Official 2.1.332 changelog: NotebookEdit no longer saves an invalid notebook when an edit changes a cell's type. Converting a cell that contains attachments to a code cell is refused; the boundary applies to cell type transitions and preserves attachment-bearing notebook structure. |
| fix_artifact_design_system_file_list_retained | Artifact deck/design retains migrated design-system README file load list | official-public-docs-derived | Official 2.1.332 changelog: when a long README in a design system moved from standalone Claude Design, Claude previously lost the list of files to load when starting a deck or design; the fix retains that file list. This is an Artifact design-asset preservation boundary, not a separate model or permission rule. |
| doc_artifact_republish_same_url_session_update | Artifact republished to the same URL; another session needs URL or /artifacts attachment | official-public-docs-derived | Official Artifacts documentation: revisions and long-running progress updates publish again to the same artifact URL. To update that artifact from a different session, Claude needs its URL or an /artifacts attachment; without either, the session creates a new artifact. |
| doc_custom_tool_image_block_inline_base64 | Custom-tool image block: inline base64 bytes, required mimeType, no URL field; non-supported formats save to disk | official-public-docs-derived | Official custom-tools documentation: an image block carries inline base64 bytes with no URL field. To return a URL image, the handler fetches bytes and base64-encodes them; PNG, JPEG, GIF and WebP reach Claude as visual input, and any other image type is saved to disk where Claude receives a file path as text. Raw base64 must omit the data:image/...;base64, prefix. |
| doc_sdk_custom_tool_resource_block | Custom-tool resource block: URI-identified inline text or blob content | official-public-documentation | Resource block embeds URI-identified content in text or base64 blob; TypeScript carries binary resources, while Python drops binary resources and logs a warning. |
| doc_sdk_custom_tool_structured_content | Custom-tool structuredContent: optional JSON raw values separate from content array | official-public-documentation | structuredContent returns raw values Claude reads as exact fields instead of parsing text or image; Python requires a standalone MCP server to expose it. |
| doc_sdk_todo_stream_create_update_watch | TaskCreate/TaskUpdate stream monitoring: raw tool_use blocks and defensive field repair | official-public-documentation | Monitor watch logs TaskCreate subjects and TaskUpdate status changes; input fields should be read defensively because stream input keeps the raw model-emitted shape. |
| doc_sdk_custom_tool_structuredcontent_optional | Custom tool structuredContent optional JSON object separate from content array; Python @tool forwards only content and is_error | official-document-derived-entry | Agent SDK custom-tools documentation: structuredContent is an optional JSON object on the tool result, separate from the content array; it returns raw values Claude can read as exact fields instead of parsing text or image content. In a TypeScript tool() handler, structuredContent JSON arrives together with image and resource blocks from content; text blocks in content do not reach Claude. The Python @tool decorator forwards only content and is_error from the handler return dict; to return structuredContent from Python, use a standalone MCP server rather than the in-process SDK server. |
| setting_input_needed_push_notification | inputNeededNotifEnabled pushes a phone notification when input is waiting | official-doc-derived | Official settings reference: this Boolean sends a phone push notification when a permission prompt or question waits for user input. In a local session, notifications are sent only while Remote Control is connected. It appears in /config as Push when actions required; older versions may leave a value in ~/.claude.json. |
| doc_sdk_custom_tool_audio_block_sdk_difference | Custom-tool audio block: TypeScript saves to disk; Python drops the block with a warning | official-doc-derived | Official custom-tools documentation: the tool-result content array accepts audio blocks alongside text, image, resource and resource_link blocks. In TypeScript, the SDK saves audio blocks to disk and Claude receives a text block carrying the saved file path. In Python, the SDK drops audio blocks from the tool result and logs a warning. |
| doc_artifact_static_page_no_backend_viewer_auth_boundary | Artifact static page has no backend and cannot perform viewer authentication itself | official-doc-derived | Official artifacts documentation: an artifact captures work as one self-contained page with no backend, so it cannot serve multiple routes. It is a static page and cannot authenticate viewers itself. For a hosted internal tool that needs a backend, Claude Code directs deployment to the user's own infrastructure rather than the artifact viewer. |
| setting_task_output_max_chars_removed | Removed taskOutputMaxChars: legacy TaskOutput inline output character limit replaced by Read output file | official-doc-derived | Official settings reference: taskOutputMaxChars was removed in v2.1.277 together with the TaskOutput tool it sized; the setting has no effect on current versions. Through v2.1.276 it set the number of characters of a background task output Claude received inline when reading the task with TaskOutput. Current Claude reads a background task's output file with Read instead. This entry records the removed setting and its successor tool boundary; it does not retain a live TaskOutput configuration. |

## 关系清单

| 源实例 | 关系 | 目标实例 | 通道 / 说明 |
| --- | --- | --- | --- |
| HookEvent | 归类为 | hookSpecificOutput.additionalContext 非错误对话上下文 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | hookSpecificOutput.worktreePath 钩子返回工作树路径 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | Hook 退出码、stdout 与 stderr 决策通道 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryFile | 归类为 | CLAUDE_CODE_NEW_INIT /init 交互式初始化流程 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryFile | 归类为 | CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD 附加目录记忆加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CIIntegration | 归类为 | --no-post UltraReview 不回写 PR 标志 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | --tmux 工作树 tmux 会话标志 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Protocol | 归类为 | --mcp-config MCP 配置输入标志 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | --cloud 云会话派发标志 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | --name / -n 会话显示名 | 类到实例的层级归类关系，供按类查询其全部实例 |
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
| CLAUDE.md / AGENTS.md 项目指令记忆 | 暴露能力 | 会话记录与上下文衔接 | 项目指令在会话启动时进入上下文，随 transcript 衔接后续对话 |
| Auto Memory 自动记忆 | 暴露能力 | 会话记录与上下文衔接 | 自动记忆索引和主题文件在需要时读入会话上下文 |
| 会话记录与上下文衔接 | 经由协议连通 | CLAUDE.md / AGENTS.md 项目指令记忆 | 历史消息与指令文件共同构成当前上下文 |
| 压缩、清理与上下文窗口管理 | 集成 | 会话记录与上下文衔接 | 压缩保留摘要，清理重置窗口；根目录指令可重新注入 |
| 文件读取工具 Read | 依赖 | 会话记录与上下文衔接 | 读取结果进入会话记录和后续上下文 |
| 文件编辑工具 Edit / Write / NotebookEdit | 暴露能力 | 跨文件修改 | 编辑工具完成跨文件修改 |
| Shell 执行 Bash / PowerShell / Monitor | 暴露能力 | Git 分支、提交与 PR 协作 | Shell 命令驱动构建、测试和 Git 操作 |
| 文件搜索 Glob / Grep | 暴露能力 | 代码库理解与搜索 | 文件与内容搜索支撑代码库理解 |
| WebFetch / WebSearch | 暴露能力 | 代码库理解与搜索 | 网页资料补充外部上下文 |
| Agent / SendMessage / ListAgents | 暴露能力 | 子代理编排 | 子代理/队友拆分任务并回传结果 |
| MCP 资源与工具调用 | 集成 | Model Context Protocol (MCP) | 管理 MCP Server 资源、连接等待和资源读取 |
| Hooks 生命周期钩子 | 受边界约束 | 权限与沙箱边界 | Hook 在权限闸门前后拦截或记录工具动作 |
| CLAUDE.md / AGENTS.md 项目指令记忆 | 受边界约束 | 许可证与商用条款边界 | 指令文档是行为引导；强制拦截需用 PreToolUse Hook / 权限规则 |
| Auto Memory 自动记忆 | 受边界约束 | 网络与外部服务边界 | 自动记忆是机器本地 Markdown，不跨机器或云环境同步 |
| Claude Code CLI | 集成 | 终端 CLI 形态 | 同一底层引擎；CLAUDE.md、设置、MCP Server 跨形态复用 |
| Claude Code CLI | 集成 | VS Code / Cursor 扩展 | 同一底层引擎；CLAUDE.md、设置、MCP Server 跨形态复用 |
| Claude Code CLI | 集成 | JetBrains IDE 插件 | 同一底层引擎；CLAUDE.md、设置、MCP Server 跨形态复用 |
| Claude Code CLI | 集成 | 桌面应用 | 同一底层引擎；CLAUDE.md、设置、MCP Server 跨形态复用 |
| Claude Code CLI | 集成 | Web 浏览器形态 | 同一底层引擎；CLAUDE.md、设置、MCP Server 跨形态复用 |
| 本地 transcript 会话记录 | 委派 | 会话恢复 Resume/Continue | transcript 记录支撑恢复入口 |
| 会话分支 Branch / Fork | 依赖 | 本地 transcript 会话记录 | 分支复制 transcript 历史，原会话保持不变 |
| 上下文压缩 Compact | 经由协议连通 | 会话记录与上下文衔接 | 压缩在 transcript 历史上生成摘要替换 |
| 上下文清理 Clear | 经由协议连通 | 会话记录与上下文衔接 | 清理前保存前一会话记录，可恢复 |
| 手动审批模式 Manual | 受边界约束 | PreToolUse | PreToolUse 决策可覆盖或补充权限审批 |
| 自动分类模式 Auto | 受边界约束 | PermissionRequest / PermissionDenied | PermissionDenied 节点与分类器判定衔接 |
| 计划模式 Plan | 暴露能力 | 计划模式与 Worktree 工具 | 计划模式由 EnterPlanMode/ExitPlanMode 工具驱动 |
| SessionStart / Setup | 集成 | 本地 transcript 会话记录 | 会话开始/恢复事件与 transcript 状态衔接 |
| PreToolUse | 集成 | Agent / SendMessage / ListAgents | 工具名匹配规则同时作用于内置工具与 MCP 工具 |
| PostToolUse / PostToolUseFailure / PostToolBatch | 集成 | Monitor 后台监控工具 | 工具结果回传与后台监控输出衔接 |
| 可复用技能工作流 | 集成 | Skill / Plugin 检索与执行 | 技能经 Skill 工具在主会话执行 |
| 插件打包单元 | 捆绑 | 可复用技能工作流 | 插件打包技能、代理、Hooks、MCP Server |
| 插件打包单元 | 捆绑 | Hooks 生命周期钩子 | 插件可携带 Hooks 配置 |
| AGENTS.md 指令文件 | 经由协议连通 | CLAUDE.md / AGENTS.md 项目指令记忆 | AGENTS.md 与 CLAUDE.md 可同时加载；目录顺序先 CLAUDE.md 后 AGENTS.md |
| CLAUDE.local.md 本地私有指令 | 经由协议连通 | CLAUDE.md / AGENTS.md 项目指令记忆 | 本地私有指令与项目指令同级加载 |
| Auto Memory 主题文件 | 经由协议连通 | Auto Memory 自动记忆 | 主题文件是 Auto Memory 的按需读取条目 |
| Artifact 制品发布工具 | 集成 | 定时、通知与反馈工具 | 制品发布与通知/反馈工具组衔接 |
| AskUserQuestion 提问工具 | 集成 | Agent / SendMessage / ListAgents | 提问与代理消息通信衔接 |
| LSP 语言服务器工具 | 集成 | 文件读取工具 Read | 代码智能基于文件读取结果 |
| Monitor 后台监控工具 | 集成 | Shell 执行 Bash / PowerShell / Monitor | 后台监控建立在 Shell 命令执行之上 |
| Task 任务清单工具组 | 集成 | Agent / SendMessage / ListAgents | 任务清单与子代理消息衔接 |
| Workflow 动态工作流工具 | 委派 | 子代理编排 | 工作流后台编排多个子代理并合并结果 |
| RemoteTrigger 云端定时任务工具 | 集成 | 定时、通知与反馈工具 | 云端定时任务与本地通知推送衔接 |
| SendMessage 跨代理/会话消息 | 集成 | Agent / SendMessage / ListAgents | 跨代理/会话消息复用 Agent 通信通道 |
| ListAgents 代理列表工具 | 集成 | Agent / SendMessage / ListAgents | 代理列表为 SendMessage 提供可选目标 |
| WaitForMcpServers 等待 MCP 服务 | 经由协议连通 | MCP 资源与工具调用 | 等待后台 MCP Server 连接完成后使用其工具 |
| anthropics/claude-code-action | 集成 | GitLab CI/CD 流水线集成 | GitHub Action 与 GitLab CI/CD 为并列 CI 集成通道 |
| 云端定时任务 Cloud Scheduled Tasks | 依赖 | Claude Model / Managed Model Channel | 云端定时任务由模型服务驱动执行 |
| 桌面本地定时任务 Desktop Scheduled Tasks | 集成 | CLI 会话内 /loop 轮询 | 桌面本地任务与会话内 /loop 为不同节奏层级 |
| GitHub Action 交互模式 | 集成 | anthropics/claude-code-action | 交互模式是 Action 的运行形态之一 |
| GitHub Action 自动化模式 | 集成 | anthropics/claude-code-action | 自动化模式是 Action 的运行形态之一 |
| ListMcpResourcesTool MCP 资源列表工具 | 经由协议连通 | MCP 资源与工具调用 | 列出 MCP 资源属于 MCP 资源接入能力 |
| ReadMcpResourceTool MCP 资源读取工具 | 经由协议连通 | MCP 资源与工具调用 | 按 URI 读取 MCP 资源 |
| ReportFindings 代码审查结论工具 | 集成 | Agent / SendMessage / ListAgents | 审查结论结构化交付，衔接代理消息通道 |
| ScheduleWakeup 自节奏循环唤醒工具 | 集成 | CLI 会话内 /loop 轮询 | 为 /loop 自节奏循环安排下一次唤醒 |
| SearchPlugins 插件目录检索工具 | 集成 | Skill / Plugin 检索与执行 | 插件检索属于技能/插件能力组 |
| SearchSkills 技能目录检索工具 | 集成 | Skill / Plugin 检索与执行 | 技能检索属于技能/插件能力组 |
| SubagentHandback 子代理结果回交工具 | 委派 | 子代理编排 | 子代理结果回交依托子代理编排 |
| TaskGet 任务详情工具 | 集成 | Task 任务清单工具组 | 任务详情查询属于 Task 工具组 |
| TaskOutput 后台任务输出工具 | 集成 | Task 任务清单工具组 | 后台任务输出读取；该工具已移除，由 Read 替代 |
| ToolSearch 延迟工具检索加载工具 | 集成 | MCP 资源与工具调用 | 延迟工具检索与按需加载；启用时承担 MCP 等待职责 |
| EndConversation 结束会话工具 | 集成 | Hooks 生命周期钩子 | EndConversation 跳过 PreToolUse/PostToolUse 两个钩子事件 |
| 绕过权限 BypassPermissions | 受边界约束 | 权限与沙箱边界 | 绕过审批受权限沙箱与启动规则约束；不绕过边界条款 |
| UserPromptSubmit / UserPromptExpansion | 集成 | Hooks 生命周期钩子 | 提示提交到模型处理前的钩子事件 |
| FileChanged | 集成 | 文件读取工具 Read | 文件变更后触发；只读通知，不阻断写入 |
| PreSkillShellCommand | 集成 | Skill / Plugin 检索与执行 | 技能 Shell 命令运行前拦截；归属技能/插件钩子链路 |
| Remote Control 跨设备会话遥控 | 集成 | Claude Code CLI | 跨设备遥控连接到本机 Claude Code 会话 |
| Dispatch 任务派发通道 | 集成 | Claude Code CLI | 手机派发任务在桌面会话打开 |
| Channels 事件接入通道 | 经由协议连通 | Model Context Protocol (MCP) | 外部事件通道经标准接入推入会话；与 MCP 事件接入对齐 |
| EnterWorktree 进入 Git Worktree 工具 | 集成 | 计划模式与 Worktree 工具 | 进入 worktree 与计划 worktree 工具属同一 git 工作树链路 |
| ExitWorktree 退出 Worktree 工具 | 集成 | 计划模式与 Worktree 工具 | 退出 worktree 回到原目录；子代理独立目录下不可用 |
| EnterWorktree 进入 Git Worktree 工具 | 依赖 | Git 分支、提交与 PR 协作 | 依托 git 工作流隔离能力 |
| REPL JavaScript 执行工具 | 受边界约束 | 权限与沙箱边界 | REPL 内工具调用同样经过权限检查 |
| SendFeedback 反馈草稿工具 | 集成 | Agent / SendMessage / ListAgents | 反馈草稿经代理消息通道排队，待用户审阅后发送 |
| SendUserFile 文件送达工具 | 集成 | Artifact 制品发布工具 | 制品文件送达依托工件产出链路 |
| ShareOnboardingGuide 入职指南分享工具 | 集成 | Skill / Plugin 检索与执行 | 入职指南分享由 /team-onboarding 调用，属团队技能链路 |
| SuggestPluginInstall 插件建议卡片工具 | 集成 | Skill / Plugin 检索与执行 | 插件建议卡片与插件目录检索同会话可用 |
| SuggestSkills 技能建议卡片工具 | 集成 | Skill / Plugin 检索与执行 | 技能建议卡片与技能目录检索同会话可用 |
| Product | 归类为 | Claude Code CLI | 类到实例的层级归类关系，供按类查询其全部实例 |
| Product | 归类为 | Claude Code IDE / Desktop / Web Surfaces | 类到实例的层级归类关系，供按类查询其全部实例 |
| AgentSDK | 归类为 | Claude Agent SDK (Python wrapper) | 类到实例的层级归类关系，供按类查询其全部实例 |
| AgentSDK | 归类为 | Claude Agent SDK (TypeScript) | 类到实例的层级归类关系，供按类查询其全部实例 |
| ClientSDK | 归类为 | Anthropic Client SDK (Python / TypeScript) | 类到实例的层级归类关系，供按类查询其全部实例 |
| Protocol | 归类为 | Model Context Protocol (MCP) | 类到实例的层级归类关系，供按类查询其全部实例 |
| SDKImplementation | 归类为 | MCP TypeScript SDK | 类到实例的层级归类关系，供按类查询其全部实例 |
| SDKImplementation | 归类为 | MCP Python SDK | 类到实例的层级归类关系，供按类查询其全部实例 |
| CIIntegration | 归类为 | anthropics/claude-code-action | 类到实例的层级归类关系，供按类查询其全部实例 |
| ModelService | 归类为 | Claude Model / Managed Model Channel | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 代码库理解与搜索 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 跨文件修改 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Git 分支、提交与 PR 协作 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 子代理编排 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | MCP 外部工具与上下文接入 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Skills、Hooks、Memory 与插件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 许可证与商用条款边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 权限与沙箱边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 网络与外部服务边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 商标与品牌边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| RepositoryArtifact | 归类为 | anthropics/claude-code public repository | 类到实例的层级归类关系，供按类查询其全部实例 |
| RepositoryArtifact | 归类为 | @anthropic-ai/claude-code npm package | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | CLAUDE.md / AGENTS.md 项目指令记忆 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Auto Memory 自动记忆 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 会话记录与上下文衔接 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 压缩、清理与上下文窗口管理 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 文件读取工具 Read | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 文件编辑工具 Edit / Write / NotebookEdit | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Shell 执行 Bash / PowerShell / Monitor | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 文件搜索 Glob / Grep | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | WebFetch / WebSearch | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Agent / SendMessage / ListAgents | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | MCP 资源与工具调用 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 计划模式与 Worktree 工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Skill / Plugin 检索与执行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 定时、通知与反馈工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Hooks 生命周期钩子 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | 终端 CLI 形态 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | VS Code / Cursor 扩展 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | JetBrains IDE 插件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | 桌面应用 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | Web 浏览器形态 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 本地 transcript 会话记录 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 会话恢复 Resume/Continue | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 会话分支 Branch / Fork | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 上下文压缩 Compact | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 上下文清理 Clear | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 手动审批模式 Manual | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 自动分类模式 Auto | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 计划模式 Plan | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 绕过权限 BypassPermissions | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | SessionStart / Setup | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | UserPromptSubmit / UserPromptExpansion | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | PreToolUse | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | PostToolUse / PostToolUseFailure / PostToolBatch | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | PermissionRequest / PermissionDenied | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | FileChanged | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | PreSkillShellCommand | 类到实例的层级归类关系，供按类查询其全部实例 |
| Skill | 归类为 | 可复用技能工作流 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件打包单元 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryFile | 归类为 | AGENTS.md 指令文件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryFile | 归类为 | CLAUDE.local.md 本地私有指令 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryFile | 归类为 | Auto Memory 主题文件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Artifact 制品发布工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | AskUserQuestion 提问工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | LSP 语言服务器工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Monitor 后台监控工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Task 任务清单工具组 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Workflow 动态工作流工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | RemoteTrigger 云端定时任务工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | SendMessage 跨代理/会话消息 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | ListAgents 代理列表工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | WaitForMcpServers 等待 MCP 服务 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CIIntegration | 归类为 | GitLab CI/CD 流水线集成 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Product | 归类为 | Remote Control 跨设备会话遥控 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Product | 归类为 | Dispatch 任务派发通道 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Product | 归类为 | Channels 事件接入通道 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 云端定时任务 Cloud Scheduled Tasks | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 桌面本地定时任务 Desktop Scheduled Tasks | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | CLI 会话内 /loop 轮询 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | GitHub Action 交互模式 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | GitHub Action 自动化模式 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | EndConversation 结束会话工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | EnterWorktree 进入 Git Worktree 工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | ExitWorktree 退出 Worktree 工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | ListMcpResourcesTool MCP 资源列表工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | ReadMcpResourceTool MCP 资源读取工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | REPL JavaScript 执行工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | ReportFindings 代码审查结论工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | ScheduleWakeup 自节奏循环唤醒工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | SearchPlugins 插件目录检索工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | SearchSkills 技能目录检索工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | SendFeedback 反馈草稿工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | SendUserFile 文件送达工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | ShareOnboardingGuide 入职指南分享工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | SubagentHandback 子代理结果回交工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | SuggestPluginInstall 插件建议卡片工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | SuggestSkills 技能建议卡片工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | TaskGet 任务详情工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | TaskOutput 后台任务输出工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | ToolSearch 延迟工具检索加载工具 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Managed Agents 托管代理 | 依赖 | Claude Model / Managed Model Channel | 托管 harness 依托 Claude 模型服务运行 |
| Managed Agents 托管代理 | 受边界约束 | 权限与沙箱边界 | 托管与自托管沙箱构成执行隔离边界 |
| CLI 子进程调用模式（-p / JSON 输出） | 集成 | Claude Code CLI | 子进程模式复用同一 CLI 代理循环与内置工具 |
| CLI 子进程调用模式（-p / JSON 输出） | 经由协议连通 | Model Context Protocol (MCP) | 子进程驱动的代理仍可经 MCP 接入外部工具 |
| Bash Shell 命令执行工具 | 集成 | Monitor 后台监控工具 | Monitor 后台命令沿用 Bash 同一套权限规则 |
| Bash Shell 命令执行工具 | 集成 | Agent / SendMessage / ListAgents | Shell 执行结果进入代理会话上下文 |
| Glob 文件模式匹配工具 | 集成 | 代码库理解与搜索 | 文件模式搜索支撑代码库理解 |
| Grep 文件内容搜索工具 | 集成 | 代码库理解与搜索 | 内容搜索支撑代码库理解 |
| ListPlugins 插件列表工具 | 集成 | Skill / Plugin 检索与执行 | 插件列表与插件目录检索同属插件能力组 |
| ListSkills 技能列表工具 | 集成 | Skill / Plugin 检索与执行 | 技能列表与技能目录检索同属技能能力组 |
| PushNotification 桌面/手机推送通知工具 | 集成 | 定时、通知与反馈工具 | 推送通知归入定时/通知工具组 |
| Skill 技能执行工具 | 集成 | Skill / Plugin 检索与执行 | 技能执行经 Skill 工具在主会话运行 |
| TaskCreate 任务清单创建工具 | 集成 | Task 任务清单工具组 | TaskCreate 隶属任务清单工具组 |
| TaskList 任务清单列表工具 | 集成 | Task 任务清单工具组 | TaskList 隶属任务清单工具组 |
| TaskStop 后台任务停止工具 | 集成 | Task 任务清单工具组 | TaskStop 隶属任务清单工具组 |
| TaskUpdate 任务状态更新工具 | 集成 | Task 任务清单工具组 | TaskUpdate 隶属任务清单工具组 |
| TodoWrite 会话待办清单工具 | 集成 | Task 任务清单工具组 | TodoWrite 与 Task 工具组功能衔接，默认让位 |
| 用户级用户设置文件 ~/.claude/settings.json | 依赖 | CLAUDE.md / AGENTS.md 项目指令记忆 | 设置文件与 CLAUDE.md 同属会话启动加载的配置层 |
| 共享项目设置 .claude/settings.json | 集成 | 项目本地设置 .claude/settings.local.json | 共享项目设置被项目本地设置覆盖 |
| 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 受边界约束 | 权限与沙箱边界 | 优先级栈中的权限规则受权限沙箱边界约束 |
| PowerShell 原生命令执行工具 | 集成 | Bash Shell 命令执行工具 | PowerShell 与 Bash 同属命令执行工具族，平台原生命令通道 |
| NotebookEdit Jupyter 单元格编辑工具 | 集成 | 文件编辑工具 Edit / Write / NotebookEdit | NotebookEdit 与文件编辑工具同属文件内容修改链路 |
| propose_skills 技能建议卡片工具 | 集成 | ListSkills 技能列表工具 | propose_skills 与 ListSkills/SearchSkills 同属技能能力组 |
| 托管设置 managed-settings.json / MDM / 控制台 | 受边界约束 | 权限与沙箱边界 | 托管策略下发的权限与合规约束受权限沙箱边界保护 |
| 托管设置 managed-settings.json / MDM / 控制台 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 托管设置处于优先级栈最高层 |
| 会话选择器 Session Picker | 集成 | 会话恢复 Resume/Continue | 选择器是 --resume 恢复入口之一 |
| 会话命名与生成标题 | 集成 | 会话恢复 Resume/Continue | 会话名称作为 --resume / /resume 的恢复句柄 |
| 检查点回溯 Checkpointing | 依赖 | 本地 transcript 会话记录 | 检查点回溯基于会话记录状态 |
| 脚本结构化会话接口（JSON / transcript 路径 / 事件流） | 经由协议连通 | 会话记录与上下文衔接 | 脚本接口读取 transcript 路径与结构化事件 |
| Transcript 存储位置与保留配置 | 依赖 | CLAUDE.md / AGENTS.md 项目指令记忆 | 存储配置与 CLAUDE.md 同属配置/持久化层 |
| Transcript 存储位置与保留配置 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 保留天数等配置经设置文件与优先级栈生效 |
| SessionEnd 会话结束事件 | 集成 | 本地 transcript 会话记录 | 会话结束事件可触发 transcript 归档 |
| capability-derived | 集成 | Hooks 生命周期钩子 | Stop 归属会话生命周期钩子链 |
| capability-derived | 集成 | Hooks 生命周期钩子 | StopFailure 归属生命周期钩子链 |
| capability-derived | 集成 | PushNotification 桌面/手机推送通知工具 | 通知事件衔接推送通知工具 |
| MessageDisplay 消息展示事件 | 集成 | Agent / SendMessage / ListAgents | 消息展示事件衔接代理消息通道 |
| capability-derived | 委派 | 子代理编排 | 子代理启动事件归属子代理编排 |
| capability-derived | 委派 | 子代理编排 | 子代理停止事件归属子代理编排 |
| capability-derived | 集成 | 上下文压缩 Compact | 压缩前事件衔接上下文压缩流程 |
| capability-derived | 集成 | 上下文压缩 Compact | 压缩后事件衔接上下文压缩流程 |
| capability-derived | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 配置变更事件与设置优先级栈衔接 |
| capability-derived | 委派 | 子代理编排 | 队友空闲事件归属代理团队编排 |
| capability-derived | 集成 | Task 任务清单工具组 | 任务创建事件衔接任务清单工具组 |
| capability-derived | 集成 | Task 任务清单工具组 | 任务完成事件衔接任务清单工具组 |
| PreModelSwitch 模型切换前事件 | 集成 | Claude Model / Managed Model Channel | 模型切换前事件衔接模型服务通道 |
| PostModelSwitch 模型切换后事件 | 集成 | Claude Model / Managed Model Channel | 模型切换后事件衔接模型服务通道 |
| InstructionsLoaded 指令文件加载事件 | 集成 | Hooks 生命周期钩子 | 指令加载事件归属会话生命周期钩子 |
| InstructionsLoaded 指令文件加载事件 | 经由协议连通 | CLAUDE.md / AGENTS.md 项目指令记忆 | 触发于 CLAUDE.md / rules 文件进入上下文的时刻 |
| CwdChanged 工作目录变更事件 | 集成 | Hooks 生命周期钩子 | 目录变更事件归属生命周期钩子 |
| DirectoryAdded 工作目录添加事件 | 集成 | Hooks 生命周期钩子 | 目录添加事件归属生命周期钩子 |
| WorktreeCreate 工作树创建事件 | 集成 | EnterWorktree 进入 Git Worktree 工具 | worktree 创建事件与进入 worktree 工具衔接 |
| WorktreeRemove 工作树移除事件 | 集成 | ExitWorktree 退出 Worktree 工具 | worktree 移除事件与退出 worktree 工具衔接 |
| Elicitation MCP 用户输入请求事件 | 经由协议连通 | MCP 资源与工具调用 | MCP 输入请求经 MCP 接入通道触发 |
| ElicitationResult MCP 输入结果事件 | 经由协议连通 | MCP 资源与工具调用 | MCP 输入结果回到 MCP 接入通道 |
| 脚本结构化会话接口 -p JSON / stream-json | 经由协议连通 | 本地 transcript 会话记录 | 结构化输出依托 transcript 记录的会话数据 |
| /export 会话导出 | 集成 | 本地 transcript 会话记录 | 导出基于本地 transcript 会话记录渲染 |
| 会话恢复 Resume/Continue | 集成 | 脚本结构化会话接口 -p JSON / stream-json | --resume 可配合 -p 结构化接口向既有会话追问 |
| MEMORY.md 记忆索引文件 | 集成 | Auto Memory 主题文件 | 索引登记各主题文件位置；主题文件按需回读 |
| MEMORY.md 记忆索引文件 | 依赖 | Auto Memory 自动记忆 | MEMORY.md 是 auto memory 目录的索引入口 |
| 记忆文件 frontmatter 与 modified 时间戳 | 集成 | Auto Memory 主题文件 | frontmatter 写入每个主题记忆文件的类型与时间戳 |
| 子代理独立 Auto Memory 目录 | 委派 | 子代理编排 | 子代理记忆目录依托子代理编排；fork 继承父对话上下文 |
| 记忆保留与 transcript 清理扫描 | 集成 | Transcript 存储位置与保留配置 | 保留扫描作用于 transcript 存储；记忆文件被排除在清理范围外 |
| 压缩后指令重读重注入机制 | 集成 | 上下文压缩 Compact | 压缩触发根目录指令重读重注入；衔接上下文窗口管理 |
| 按需记忆回读（文件工具触发） | 集成 | 文件读取工具 Read | 按需回读经标准文件读取工具触发 |
| 记忆作用域：用户级 / 项目级 / 仓库 worktree 共享 | 经由协议连通 | Auto Memory 自动记忆 | 作用域规则约束 auto memory 目录的共享边界 |
| Explore 只读探索子代理 | 委派 | 子代理编排 | Explore 隶属子代理编排 |
| Plan 计划研究子代理 | 委派 | 子代理编排 | Plan 隶属子代理编排 |
| General-purpose 通用子代理 | 委派 | 子代理编排 | General-purpose 隶属子代理编排 |
| 子代理定义（prompt/frontmatter 字段集） | 集成 | 子代理作用域：用户/项目/托管/插件/CLI 临时 | 定义字段配合作用域层级确定加载方式 |
| 委派模式：自然语言 / @-mention / 会话级 --agent | 集成 | Agent / SendMessage / ListAgents | 委派模式衔接代理消息通道 |
| 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 集成 | 子代理独立 Auto Memory 目录 | 上下文注入与子代理记忆目录衔接 |
| Fork 模式与子代理等待开关 | 集成 | 会话分支 Branch / Fork | fork 模式与会话分支衔接 |
| 恢复状态还原：历史/中断工具/模型/后台任务 | 集成 | 会话恢复 Resume/Continue | 状态还原是 Resume/Continue 机制 |
| 恢复时权限模式还原规则 | 受边界约束 | 计划模式 Plan | 计划模式恢复受权限模式约束 |
| 标题生成：后台小模型摘要首条提示 | 集成 | 会话命名与生成标题 | 标题生成衔接命名机制 |
| 会话清理：claude purge / claude rm | 集成 | Transcript 存储位置与保留配置 | 清理作用于 transcript 存储与保留范围 |
| You should know 内置监督侧代理 | 委派 | 子代理编排 | 监督侧代理依托子代理编排 |
| agent.spawn 队友派生与代理状态查询 | 集成 | ListAgents 代理列表工具 | 队友派生衔接代理名册查询 |
| OpenTelemetry user_prompt prompt_text 字段 | 集成 | 会话记录与上下文衔接 | 可观测事件与会话记录衔接 |
| MCP 断线通知与自动重连放弃提示 | 经由协议连通 | Model Context Protocol (MCP) | 断线通知依托 MCP 连接状态 |
| 按模型保存自动压缩窗口 | 集成 | 上下文压缩 Compact | 按模型压缩窗口衔接压缩机制 |
| 社区泄露源码事件背景（2026-03 npm source map） | 受边界约束 | 许可证与商用条款边界 | 泄露背景受许可证边界约束 |
| 未公开内部特性（社区传闻，官方文档未列） | 受边界约束 | 社区泄露源码事件背景（2026-03 npm source map） | 内部传闻挂接到泄露事件背景 |
| 系统提示词分段构建与缓存分界（社区逆向观察） | 集成 | 会话记录与上下文衔接 | 提示词构建与会话上下文组装主题关联 |
| 两段式自动审批分类器（社区逆向观察） | 受边界约束 | 权限与沙箱边界 | 审批分类器观察属权限沙箱边界主题 |
| 社区第三方重实现项目（非 Anthropic 官方） | 受边界约束 | 许可证与商用条款边界 | 第三方重实现受独立许可证边界约束 |
| 第三方客户端限制与请求校验（社区逆向观察） | 受边界约束 | 网络与外部服务边界 | 客户端校验属网络与外部服务边界主题 |
| Claude Mods 插件深度行为修改机制 | 集成 | 插件打包单元 | Mods 依托插件打包体系加载 |
| LLM 网关提示头（类/类型/时长/压缩标记） | 经由协议连通 | Claude Model / Managed Model Channel | 网关头经模型调用通道透传 |
| 堆叠权限请求计数提示（如 2 of 5） | 受边界约束 | 权限与沙箱边界 | 权限计数提示服务于审批流程 |
| Allow 权限规则（免手动审批） | 受边界约束 | 权限与沙箱边界 | allow 规则受权限沙箱边界约束 |
| Ask 权限规则（每次确认） | 受边界约束 | 权限与沙箱边界 | ask 规则受权限沙箱边界约束 |
| Deny 权限规则（阻止调用） | 受边界约束 | 权限与沙箱边界 | deny 规则受权限沙箱边界约束 |
| 权限规则求值顺序：deny → ask → allow | 集成 | Deny 权限规则（阻止调用） | 求值顺序决定 deny/ask/allow 命中结果 |
| 权限规则求值顺序：deny → ask → allow | 集成 | Allow 权限规则（免手动审批） | 求值顺序衔接 allow 规则 |
| 工具输入参数匹配规则 Tool(param:value) | 集成 | Ask 权限规则（每次确认） | 参数匹配作用于 ask/deny 规则 |
| 工具输入参数匹配规则 Tool(param:value) | 集成 | Deny 权限规则（阻止调用） | 参数匹配作用于 deny 规则 |
| 权限规则通配符模式（* 与 :* 后缀） | 集成 | 工具输入参数匹配规则 Tool(param:value) | 通配符是参数与命令模式匹配的组成部分 |
| 附加工作目录权限范围 | 集成 | 权限与沙箱边界 | 目录范围属于沙箱文件系统边界 |
| 命令行 --settings 会话级覆盖 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 命令行覆盖位于优先级栈第二层 |
| 环境变量与设置键配对覆盖 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 环境变量配对关系与设置层级栈并列生效 |
| 列表型设置键合并而非覆盖 | 集成 | 共享项目设置 .claude/settings.json | 列表合并衔接共享项目设置文件 |
| 云会话设置可达范围 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 云会话仅接收服务器托管设置 |
| 云会话设置可达范围 | 集成 | 云端定时任务 Cloud Scheduled Tasks | 设置范围衔接云会话运行形态 |
| 工作流：代码库概览与定位相关代码 | 集成 | 代码库理解与搜索 | 概览工作流依托代码库理解能力 |
| 工作流：错误复现与修复 | 集成 | 跨文件修改 | 修复工作流衔接多文件编辑能力 |
| 工作流：安全重构 | 集成 | 跨文件修改 | 重构工作流衔接多文件编辑能力 |
| 工作流：测试补全与用例生成 | 集成 | 跨文件修改 | 测试生成衔接编辑能力 |
| 工作流：变更总结与 PR 创建 | 集成 | Git 分支、提交与 PR 协作 | PR 工作流依托 Git 协作流程 |
| 工作流：文档补全与规范核对 | 集成 | 代码库理解与搜索 | 文档工作流依托代码库理解 |
| 工作流：图片作为上下文输入 | 集成 | Artifact 制品发布工具 | 图片上下文衔接消息与产物输入通道 |
| 工作流：worktree 并行会话隔离 | 集成 | EnterWorktree 进入 Git Worktree 工具 | 并行会话依托 worktree 工具 |
| 工作流：编辑前计划评审 | 受边界约束 | 计划模式 Plan | 计划评审工作流受计划权限模式约束 |
| 工作流：管道输入与非交互批处理 | 集成 | GitHub Action 自动化模式 | 管道批处理衔接自动化运行形态 |
| 工作流：错误复现与修复 | 委派 | Explore 只读探索子代理 | 排查可委派只读探索子代理 |
| 工作流：代码库概览与定位相关代码 | 委派 | Explore 只读探索子代理 | 概览探索可委派 Explore 子代理 |
| Team lead 团队主会话（协调者） | 委派 | Teammate 独立队友会话 | 主会话派生并协调队友 |
| Teammate 独立队友会话 | 通信 | Agent mailbox 消息邮箱（JSON 收件箱文件） | 队友经邮箱收发消息 |
| 共享任务列表（pending/in-progress/completed/依赖阻塞） | 集成 | TaskCreate 任务清单创建工具 | 共享任务列表依托 Task 工具体系 |
| 任务认领文件锁（防并发竞态） | 集成 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | 文件锁保护任务认领操作 |
| 队友上下文加载：项目上下文与派生提示，不带主会话历史 | 集成 | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 队友上下文加载规则与子代理上下文机制同源 |
| 队友角色复用子代理定义 | 集成 | 子代理定义（prompt/frontmatter 字段集） | 队友角色复用子代理定义字段 |
| Team lead 团队主会话（协调者） | 集成 | 子代理编排 | 团队协作与单会话子代理编排并列的两种协作形态 |
| 检查点快照保留：最近 100 个检查点文件快照 | 集成 | 检查点回溯 Checkpointing | 快照保留规则属于检查点机制 |
| /rewind 菜单操作：还原代码/对话/单向/总结 | 集成 | 检查点回溯 Checkpointing | 回退菜单项是检查点机制的交互入口 |
| 检查点追踪边界：Bash/子代理/外部改动不完整还原 | 受边界约束 | 权限与沙箱边界 | 追踪边界受会话文件操作范围约束 |
| 检查点随会话持久化，恢复后仍可 /rewind | 集成 | 会话恢复 Resume/Continue | 检查点在会话恢复后仍可用 |
| ~/.claude.json 客户端自持状态文件（账号/MCP/项目信任/全局配置键） | 集成 | 用户级用户设置文件 ~/.claude/settings.json | 自持状态文件与用户配置文件同属配置持久化层 |
| 托管模型约束：availableModels / deniedModels 锁定（model 默认值非锁） | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 模型锁定规则隶属托管设置层级 |
| 多云仓库云会话仅读取 enabledPlugins 与 extraKnownMarketplaces | 集成 | 云会话设置可达范围 | 云仓库可读键规则补充云会话设置可达范围 |
| Read 文件读取工具 | 集成 | 代码库理解与搜索 | 读取文件支撑代码库理解 |
| Write 文件创建/覆盖工具 | 集成 | 跨文件修改 | 整体写文件属于多文件编辑能力 |
| Edit 定向编辑工具 | 集成 | 跨文件修改 | 片段编辑属于多文件编辑能力 |
| WebFetch 网页内容抓取工具 | 集成 | MCP 外部工具与上下文接入 | 外部内容获取与工具通道并列于外部资源访问 |
| WebSearch 网络搜索工具 | 集成 | MCP 外部工具与上下文接入 | 网络检索属外部信息获取通道 |
| EnterPlanMode 进入计划模式工具 | 集成 | 计划模式与 Worktree 工具 | 进入计划模式衔接计划与 worktree 工具组 |
| ExitPlanMode 提交计划审批并退出计划模式工具 | 受边界约束 | 计划模式 Plan | 退出计划模式受计划权限模式约束 |
| Agent 子代理派生工具 | 委派 | 子代理编排 | Agent 工具是子代理委派入口 |
| CronCreate 会话内定时任务创建工具 | 集成 | RemoteTrigger 云端定时任务工具 | 会话级 CronCreate 与云端 RemoteTrigger 并列于调度能力 |
| CronDelete 会话内定时任务取消工具 | 集成 | RemoteTrigger 云端定时任务工具 | 取消会话任务与云端调度任务并列 |
| CronList 会话内定时任务列表工具 | 集成 | RemoteTrigger 云端定时任务工具 | 列出会话任务与云端调度任务并列 |
| RemoteTrigger 云端定时任务工具 | 集成 | RemoteTrigger 云端定时任务工具 | RemoteTrigger 即云端调度任务工具 |
| default 手动权限模式（Manual 别名） | 受边界约束 | 权限与沙箱边界 | 手动模式属权限沙箱审批体系 |
| 用户级设置 ~/.claude/settings.json | 集成 | Skills、Hooks、Memory 与插件 | 设置文件与 Hooks/技能/记忆配置同属运行配置层 |
| 共享项目设置 .claude/settings.json | 集成 | Skills、Hooks、Memory 与插件 | 共享项目设置承载团队 Hooks 与插件配置 |
| 项目本地设置 .claude/settings.local.json | 受边界约束 | 权限与沙箱边界 | 本地设置的 allow 规则属权限审批体系 |
| 设置优先级栈：托管 > 命令行 > 项目本地 > 共享项目 > 用户 | 集成 | 项目本地设置 .claude/settings.local.json | 优先级栈定义各设置文件覆盖关系 |
| 列表型设置键合并而非整体覆盖 | 集成 | 设置优先级栈：托管 > 命令行 > 项目本地 > 共享项目 > 用户 | 列表合并规则衔接层级覆盖语义 |
| /config 配置菜单（主题/编辑器模式/verbose 等个人选项） | 集成 | 插件打包单元 | 配置菜单与插件/设置文件体系衔接 |
| fallbackModel 有序回退模型链 | 集成 | Claude Model / Managed Model Channel | 回退模型链作用于模型选择通道 |
| modelPicker 模型选择器列表与替换标志 | 集成 | Claude Model / Managed Model Channel | 选择器列表衔接模型选择 |
| modelSettings 分模型设置（与 effortLevel 联合解析） | 集成 | Claude Model / Managed Model Channel | 分模型设置作用于模型运行配置 |
| 托管设置优先级例外：限制性键可覆盖托管默认 | 受边界约束 | 权限与沙箱边界 | 限制性设置例外属权限与沙箱边界范畴 |
| 环境变量与设置键配对覆盖规则（非层级栈） | 集成 | default 手动权限模式（Manual 别名） | 环境变量配对与手动默认模式设置共同决定运行配置 |
| MCP stdio 本地进程传输 | 经由协议连通 | Model Context Protocol (MCP) | stdio 是 MCP 协议本地传输实现 |
| MCP HTTP / SSE / WebSocket 远程传输 | 经由协议连通 | Model Context Protocol (MCP) | 远程传输是 MCP 协议网络实现 |
| claude mcp add / add-json 配置命令 | 集成 | Model Context Protocol (MCP) | CLI 命令配置并挂载 MCP Server |
| MCP roots/list 工作目录边界请求 | 经由协议连通 | Model Context Protocol (MCP) | roots/list 是 MCP 目录边界请求 |
| stdio Server 断开时的进程信号收尾顺序 | 集成 | MCP stdio 本地进程传输 | 收尾顺序作用于 stdio Server 进程生命周期 |
| 插件捆绑 MCP 的工具名与作用域命名规则 | 集成 | 插件打包单元 | 插件命名规则依托插件打包体系 |
| claude mcp serve 将 Claude Code 自身作为 MCP Server | 经由协议连通 | Model Context Protocol (MCP) | 自身作为 Server 经 MCP 协议对外提供能力 |
| --add-dir 附加工作目录授权 | 受边界约束 | 权限与沙箱边界 | 附加目录授权受文件访问沙箱约束 |
| --advisor 服务端 advisor 工具模型指定 | 集成 | Claude Model / Managed Model Channel | advisor 模型经模型服务通道调用 |
| --restricted 受限评测模式 | 受边界约束 | 权限与沙箱边界 | 受限模式由权限沙箱边界强制 |
| --safe-mode 全自定义禁用排障模式 | 集成 | AGENTS.md 指令文件 | 安全模式禁用对象含 CLAUDE.md 指令文件 |
| --teammate-mode 队友显示模式（in-process/auto/tmux/iterm2） | 集成 | SendMessage 跨代理/会话消息 | 队友显示模式服务于代理团队协作通道 |
| --system-prompt / --system-prompt-file / --system-prompt-snapshot | 集成 | 会话记录与上下文衔接 | 提示词配置与会话上下文组装衔接 |
| --tools 内置工具允许清单限制 | 受边界约束 | 权限与沙箱边界 | 工具清单限制属权限边界范畴 |
| --no-session-persistence 关闭会话落盘 | 集成 | Transcript 存储位置与保留配置 | 落盘开关作用于 transcript 存储 |
| SDK 内置工具能力 | 集成 | Claude Agent SDK (TypeScript) | TS SDK 暴露内置工具集 |
| SDK 内置工具能力 | 集成 | Claude Agent SDK (Python wrapper) | Python SDK 暴露内置工具集 |
| SDK Hooks 生命周期钩子 | 集成 | Claude Agent SDK (TypeScript) | TS SDK 挂载生命周期 Hooks |
| SDK 子代理派生能力 | 集成 | 子代理编排 | SDK 子代理依托子代理编排 |
| SDK 权限控制能力 | 受边界约束 | 权限与沙箱边界 | SDK 权限控制受权限沙箱边界约束 |
| SDK 会话持久与恢复能力 | 集成 | 会话恢复 Resume/Continue | SDK 会话衔接恢复机制 |
| SDK 技能/命令/记忆自动加载 | 集成 | Auto Memory 自动记忆 | SDK 记忆加载衔接 Auto Memory |
| SDK 插件打包加载能力 | 集成 | 插件打包单元 | SDK 插件依托插件打包体系 |
| SDK 外接 MCP 工具能力 | 经由协议连通 | Model Context Protocol (MCP) | SDK 经 MCP 协议连接外部工具 |
| SDK 成本与用量追踪 | 集成 | OpenTelemetry user_prompt prompt_text 字段 | 用量观测衔接 OpenTelemetry 事件 |
| SDK 待办跟踪能力 | 集成 | Task 任务清单工具组 | 待办跟踪衔接任务工具 |
| Action 交互模式（@claude 触发短语） | 集成 | Git 分支、提交与 PR 协作 | 交互模式衔接 Git issue/PR 协作流 |
| Action 自动化模式（prompt 输入直跑） | 集成 | Workflow 动态工作流工具 | 自动化模式衔接动态工作流工具 |
| 触发者写权限检查 | 受边界约束 | 权限与沙箱边界 | 触发权限检查属权限沙箱边界 |
| 触发者人类身份检查（防机器人循环） | 受边界约束 | 权限与沙箱边界 | 防 bot 循环检查属权限边界 |
| Action 常用输入参数集 | 集成 | Claude Agent SDK (TypeScript) | Action 参数透传 CLI 参数与 SDK 配置 |
| 定时计划工作流运行（cron schedule） | 集成 | RemoteTrigger 云端定时任务工具 | 计划任务衔接定时调度能力 |
| CI 凭证保密边界（GitHub Secrets） | 受边界约束 | 许可证与商用条款边界 | 凭证边界与许可证/合规边界并列受约束 |
| SDK 实时流式响应接口 | 集成 | Claude Agent SDK (Python wrapper) | Python SDK 接收流式消息 |
| SDK 实时流式响应接口 | 集成 | Claude Agent SDK (TypeScript) | TS SDK 接收流式消息 |
| SDK 结构化输出接口 | 集成 | 脚本结构化会话接口 -p JSON / stream-json | 结构化输出衔接脚本 JSON 结果格式 |
| Hook 事件节奏：每会话级（SessionStart / SessionEnd） | 集成 | SessionStart / Setup | 会话级节奏承载 SessionStart 事件 |
| Hook 事件节奏：每回合级（UserPromptSubmit / Stop / StopFailure） | 集成 | SessionEnd 会话结束事件 | 回合级与会话级节奏同属 Hook 生命周期体系 |
| Hook 事件节奏：每次工具调用级（PreToolUse / PostToolUse） | 集成 | PreSkillShellCommand | 工具调用级节奏覆盖工具与技能命令前置事件 |
| UserPromptExpansion 提示词展开事件 | 集成 | Skills、Hooks、Memory 与插件 | 提示词展开事件属 Hooks 能力组 |
| PermissionRequest 权限请求事件 | 受边界约束 | 权限与沙箱边界 | 权限请求事件受权限沙箱边界约束 |
| PermissionDenied 自动模式拒绝事件 | 受边界约束 | 权限与沙箱边界 | 拒绝事件与重试标志属权限审批流程 |
| PostToolUseFailure 工具失败事件 | 集成 | Skills、Hooks、Memory 与插件 | 失败后事件属 Hooks 能力组 |
| PostToolUseFailure 后批量并行工具回调事件 | 集成 | Skills、Hooks、Memory 与插件 | 批量回调事件属 Hooks 能力组 |
| Hook matcher 匹配组过滤层 | 集成 | Hook 处理器类型：命令 / HTTP 端点 / MCP 工具 / 提示 / 代理 | 匹配组决定哪个处理器被触发 |
| Hook 处理器类型：命令 / HTTP 端点 / MCP 工具 / 提示 / 代理 | 集成 | Hook matcher 匹配组过滤层 | 处理器挂载在匹配组之下 |
| Hook 决策优先级 deny > defer > ask > allow | 受边界约束 | 权限与沙箱边界 | Hook 决策优先级服务于权限审批边界 |
| Skill YAML frontmatter 字段集（name/description/shell/allowed-tools/disallowed-tools/agent 等） | 集成 | 可复用技能工作流 | frontmatter 字段定义技能工作流条目 |
| 压缩后技能保留预算（每技能前 5000 tokens / 合计 25000） | 集成 | 上下文压缩 Compact | 技能保留预算衔接上下文压缩机制 |
| 技能参数占位符 $ARGUMENTS | 集成 | Skill 技能执行工具 | 参数占位符在技能执行时替换 |
| 旧版命令文件 .claude/commands/（已并入 Skills 兼容保留） | 集成 | 可复用技能工作流 | 旧命令文件作为技能兼容形态 |
| disableBundledSkills 内置技能关闭设置 | 受边界约束 | 权限与沙箱边界 | 技能开关受设置与权限体系约束 |
| 项目级 MCP 配置 .mcp.json（团队共享与审批） | 集成 | claude mcp add / add-json 配置命令 | 项目级文件由 mcp add --scope project 写入更新 |
| type: sdk 进程内 Server（仅 SDK 宿主应用可注册） | 经由协议连通 | Claude Agent SDK (TypeScript) | 进程内服务器依托 SDK 宿主应用注册 |
| MCP Server 来源 provenance（plugin/sdk/user/project 等） | 集成 | MCP 资源与工具调用 | 来源标注附着于 MCP 工具调用输入 |
| 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | 受边界约束 | 权限与沙箱边界 | 托管服务器清单受组织策略边界约束 |
| claude agents 代理视图（后台会话监控与派发） | 集成 | ListAgents 代理列表工具 | 代理视图衔接代理名册工具 |
| claude auth status 认证状态 JSON 查询 | 受边界约束 | 网络与外部服务边界 | 认证状态查询属于网络与外部服务边界 |
| claude mcp login MCP Server OAuth 登录 | 经由协议连通 | Model Context Protocol (MCP) | MCP 登录走 MCP 协议 OAuth 流程 |
| claude daemon run 前台运行监督进程 | 集成 | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 监督进程管理后台子代理会话上下文 |
| claude self-hosted-runner 自托管环境注册进程 | 受边界约束 | 权限与沙箱边界 | 自托管 runner 受权限与沙箱边界约束 |
| claude setup-token CI/脚本长生命周期令牌生成 | 受边界约束 | 许可证与商用条款边界 | CI 令牌受账户授权与许可证边界约束 |
| claude import 跨代理配置导入 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | 导入配置写入用户级设置体系 |
| claude doctor 安装与设置只读诊断 | 集成 | 设置优先级栈：托管 > 命令行 > 项目本地 > 共享项目 > 用户 | 诊断读取设置优先级栈 |
| 定位相关代码（探索式窄化提问流程） | 集成 | 工作流：代码库概览与定位相关代码 | 窄化定位承接代码库概览流程 |
| 笔记与非代码目录工作流 | 集成 | 代码库理解与搜索 | 非代码目录工作流依托代码库理解能力 |
| 定时任务四类落点选择（云端/桌面/CI/会话内 loop） | 集成 | 云端定时任务 Cloud Scheduled Tasks | 定时落点体系衔接云端调度 |
| 定时任务四类落点选择（云端/桌面/CI/会话内 loop） | 集成 | 桌面本地定时任务 Desktop Scheduled Tasks | 衔接桌面调度 |
| 定时任务四类落点选择（云端/桌面/CI/会话内 loop） | 集成 | GitLab CI/CD 流水线集成 | 衔接 CI 流水线调度 |
| 托管优先级例外：限制性值覆盖托管设置 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 例外规则依附托管设置层级 |
| claude update 版本更新命令 | 集成 | Claude Code CLI | 版本更新命令属于 CLI 命令族 |
| claude install [version] 原生二进制安装/重装 | 集成 | Claude Code CLI | 二进制安装命令属于 CLI 命令族 |
| claude auth login 登录命令（--email/--sso/--console） | 集成 | claude auth status 认证状态 JSON 查询 | 登录与认证状态同属认证命令族 |
| claude auth logout 登出命令 | 集成 | claude auth status 认证状态 JSON 查询 | 登出与认证状态同属认证命令族 |
| claude attach 附加到后台会话 | 集成 | claude agents 代理视图（后台会话监控与派发） | 接入后台会话衔接代理视图 |
| claude auto-mode defaults 内置分类规则导出 | 集成 | claude auto-mode reset 分类配置重置 | 默认规则导出与配置重置配对 |
| claude daemon logs 后台监督进程日志跟随 | 集成 | claude daemon status 监督进程状态诊断 | 日志跟随与状态诊断同属监督进程命令族 |
| claude daemon stop 停止监督进程 | 集成 | claude daemon status 监督进程状态诊断 | 停止监督进程衔接状态诊断 |
| claude logs 后台会话近期输出查询 | 集成 | claude attach 附加到后台会话 | 会话输出查询与后台接入同属后台会话命令族 |
| claude mcp logout 清除 MCP Server OAuth 凭证 | 集成 | claude mcp login MCP Server OAuth 登录 | 登出与登录同属 MCP 认证命令族 |
| claude respawn 重启后台会话 | 集成 | claude attach 附加到后台会话 | 重启后台会话衔接会话接入 |
| claude stop / kill 停止后台会话 | 集成 | claude respawn 重启后台会话 | 停止与重启同属后台会话生命周期命令族 |
| claude ultrareview 非交互代码审查 | 集成 | 工作流：变更总结与 PR 创建 | 非交互审查衔接 PR 工作流 |
| claude gateway 自托管 Claude apps 网关服务 | 经由协议连通 | Claude Model / Managed Model Channel | 网关服务经由模型服务通道部署 |
| 裸工具名 Deny：整工具移出上下文 | 受边界约束 | Deny 权限规则（阻止调用） | 裸工具移除属于 Deny 规则行为类别 |
| 工作区信任对话框与 allow 规则生效前提 | 受边界约束 | 权限与沙箱边界 | 信任对话框属权限沙箱准入环节 |
| 受保护路径（.git / .claude 目录）写入限制 | 受边界约束 | 权限与沙箱边界 | 受保护路径写入限制归属权限沙箱边界 |
| 阻塞型 Hook 优先于 Allow 规则 | 集成 | PreToolUse | 阻塞 Hook 经 PreToolUse 节点介入审批 |
| 未匹配已知工具的规则启动告警 | 集成 | 命令行 --settings 会话级覆盖 | 规则拼写校验在设置加载阶段产生告警 |
| Agent Teams 实验开关 CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS | 集成 | Team lead 团队主会话（协调者） | 实验开关控制 Lead 与队友团队启动 |
| 代理面板：队友选择/消息/空闲折叠显示 | 集成 | Teammate 独立队友会话 | 面板展示与操作队友会话 |
| 任务分派模式：Lead 指派与队友自认领 | 集成 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | 认领模式作用于共享任务列表 |
| Mailbox 条目格式校验与写失败语义 | 集成 | Agent mailbox 消息邮箱（JSON 收件箱文件） | 校验规则作用于 mailbox 文件 |
| 团队本地存储布局：config.json 与 tasks 目录 | 集成 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | 存储布局承载任务列表持久化 |
| 会话与 PR 关联及 --from-pr 恢复 | 集成 | Git 分支、提交与 PR 协作 | 会话 PR 关联衔接 Git PR 协作流程 |
| @ 文件/目录/MCP 资源引用语法与限制 | 集成 | Agent / SendMessage / ListAgents | @ 引用经消息输入进入会话上下文 |
| 队友模型选择优先级（派生提示指定优先） | 集成 | Teammate 独立队友会话 | 模型选择作用于派生队友 |
| MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 经由协议连通 | Model Context Protocol (MCP) | 状态分类依托 MCP 协议连接管理 |
| MCP Server 注册作用域（local/project/user）与配置文件 | 集成 | 项目级 MCP 配置 .mcp.json（团队共享与审批） | 注册作用域衔接项目级 .mcp.json 配置 |
| MCP OAuth 浏览器登录流程与静态 Token Header 备选 | 经由协议连通 | Model Context Protocol (MCP) | OAuth 登录经 MCP Server 认证通道 |
| 网关 Bedrock assume_role 跨账号 IAM 角色 | 经由协议连通 | Claude Model / Managed Model Channel | 网关角色调用经模型服务通道 |
| 网关 Bedrock 上游 guardrail {id,version} 绑定 | 受边界约束 | 网络与外部服务边界 | guardrail 作用于出站模型请求边界 |
| settings attribution:false 隐藏提交与 PR 署名 | 集成 | Git 分支、提交与 PR 协作 | 署名开关作用于提交与 PR 流程 |
| Remote 会话 Fast mode（host 设置或 /fast） | 集成 | Remote Control 跨设备会话遥控 | 快速模式覆盖 Remote Control 远程会话 |
| claude plugin eval 插件评测套件运行 | 集成 | 插件打包单元 | 评测针对插件打包组件运行 |
| /output-style 输出风格列表与切换 | 集成 | 会话记录与上下文衔接 | 输出风格作用于会话响应呈现 |
| Bash 工具结果附带文件改动 diff（bashEditDiffEnabled） | 集成 | Glob 文件模式匹配工具 | diff 随 Bash 工具结果返回 |
| OTel 指标事件仓库属性标记 OTEL_METRICS_INCLUDE_REPOSITORY | 集成 | OpenTelemetry user_prompt prompt_text 字段 | 仓库属性与提示词字段同属可观测事件层 |
| maxEffortLevel 设置限制努力级别上限 | 集成 | modelSettings 分模型设置（与 effortLevel 联合解析） | 努力上限与分模型设置联合解析 |
| --system-prompt-snapshot off 每请求新鲜渲染提示词 | 集成 | 系统提示词分段构建与缓存分界（社区逆向观察） | 快照开关作用于提示词构建流程 |
| 自动模式沙箱命令级 allowed_domains | 受边界约束 | 权限与沙箱边界 | 命令级域名放行归属权限沙箱边界 |
| 子代理 omitClaudeMd 跳过用户/项目/本地 CLAUDE.md | 集成 | 子代理定义（prompt/frontmatter 字段集） | 字段属子代理定义 frontmatter |
| Terminal CLI 终端命令行形态 | 集成 | Claude Code CLI | 终端形态即 CLI 运行载体 |
| VS Code / Cursor 扩展 | 集成 | Claude Code IDE / Desktop / Web Surfaces | VS Code/Cursor 隶属 IDE 扩展形态 |
| Web 浏览器形态 | 集成 | Remote Control 跨设备会话遥控 | Web 形态与跨设备会话遥控衔接 |
| 原生安装脚本（install.sh / install.ps1 / install.cmd） | 捆绑 | Terminal CLI 终端命令行形态 | 安装脚本落地终端 CLI |
| Homebrew 安装渠道（claude-code / claude-code@latest cask） | 依赖 | 原生安装脚本（install.sh / install.ps1 / install.cmd） | Homebrew 渠道包装同一 CLI 制品 |
| WinGet 安装渠道（Anthropic.ClaudeCode） | 依赖 | 原生安装脚本（install.sh / install.ps1 / install.cmd） | WinGet 渠道包装同一 CLI 制品 |
| --teleport 会话迁移（云端/移动端拉回终端） | 集成 | 会话恢复 Resume/Continue | 会话迁移依托恢复机制接续上下文 |
| /desktop 终端会话移交桌面应用 | 集成 | 桌面应用 | 移交目标为桌面应用形态 |
| 第三方模型提供商接入（Bedrock / Vertex / Foundry） | 经由协议连通 | Claude Model / Managed Model Channel | 第三方提供商作为模型调用通道备选 |
| Telegram 频道插件 | 集成 | Channels 事件接入通道 | Telegram 隶属 Channels 事件接入通道 |
| Discord 频道插件 | 集成 | Channels 事件接入通道 | Discord 隶属 Channels 事件接入通道 |
| iMessage 频道插件 | 集成 | Channels 事件接入通道 | iMessage 隶属 Channels 事件接入通道 |
| Fakechat 本地演示频道 | 集成 | Channels 事件接入通道 | Fakechat 隶属 Channels 演示通道 |
| 频道插件白名单与托管开关（channelsEnabled / allowedChannelPlugins） | 受边界约束 | 权限与沙箱边界 | 白名单准入受权限沙箱边界约束 |
| 频道权限提示远程转发（permission relay） | 受边界约束 | 权限与沙箱边界 | 远程审批转发受权限边界约束 |
| CLI 管道非交互批处理（-p 输入流串联） | 集成 | CLI 子进程调用模式（-p / JSON 输出） | 管道批处理衔接脚本结构化会话接口 |
| 工作流：图片作为上下文输入 | 集成 | 会话记录与上下文衔接 | 图片条目进入会话上下文记录 |
| @ 文件引用关闭开关（CLAUDE_CODE_DISABLE_FILE_MENTIONS） | 受边界约束 | 权限与沙箱边界 | 文件引用关闭配合读取权限规则 |
| 基于文档的自身能力问答（/powerup 交互课程） | 集成 | 子代理编排 | 能力问答可委派子代理检索文档 |
| MCP 状态：已连接但工具列表获取失败 | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 工具获取失败是连接状态分类的一种 |
| MCP 状态：项目内禁用（disabledMcpServers） | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 禁用状态归入连接状态分类 |
| MCP 状态：被企业托管策略阻止 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 托管策略阻止受托管设置边界约束 |
| claude mcp remove 服务器移除命令 | 经由协议连通 | Model Context Protocol (MCP) | 移除命令作用于 MCP 服务器注册配置 |
| claude mcp reset-project-choices 重置项目审批 | 集成 | 项目级 MCP 配置 .mcp.json（团队共享与审批） | 重置项目审批配合项目级 .mcp.json 审批流程 |
| MCP 配置条目字段：HTTP url / stdio command+args | 集成 | type: sdk 进程内 Server（仅 SDK 宿主应用可注册） | 配置字段与服务器类型对应 |
| CLAUDE.md 写入范围原则：只记录代码读不到的信息 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 写入原则衔接 CLAUDE.md 记忆文件 |
| 具体提示词写法：文件、症状、验收标准前置 | 集成 | @ 文件/目录/MCP 资源引用语法与限制 | 素材交付衔接 @ 文件引用语法 |
| 推理强度由 effort level 控制，普通措辞不提升档位 | 集成 | maxEffortLevel 设置限制努力级别上限 | 推理强度原则与最大 effort 级别设置衔接 |
| .worktreeinclude 工作tree复制文件清单 | 集成 | EnterWorktree 进入 Git Worktree 工具 | 文件清单配合 worktree 创建流程 |
| /batch 大规模机械改动拆分工作流 | 集成 | 工作流：worktree 并行会话隔离 | 批量拆分依托并行 worktree 执行 |
| /init 从代码库生成初始 CLAUDE.md | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | /init 生成 CLAUDE.md 起始版本 |
| /btw 不入历史的快速问答 | 集成 | 本地 transcript 会话记录 | 快速问答不写入会话记录历史 |
| /context all 确认已加载指令文件 | 集成 | 压缩后指令重读重注入机制 | 上下文查看衔接指令文件加载状态 |
| 插件清单 .claude-plugin/plugin.json | 捆绑 | 插件打包单元 | 清单是插件打包目录的元数据载体 |
| 插件市场 marketplace.json 目录仓库 | 暴露能力 | 插件打包单元 | 市场目录列出可安装插件条目 |
| 市场分层：官方 / 社区 / 第三方 | 受边界约束 | 许可证与商用条款边界 | 市场分层受许可证与来源信任边界约束 |
| 插件加载三层：设置清单 / 磁盘缓存 / 会话加载 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 加载层级配合设置优先级栈 |
| 插件安装作用域：用户 / 项目 / 本地 | 集成 | 项目本地设置 .claude/settings.local.json | 安装作用域与设置文件作用域对应 |
| 插件上下文占用与用量计费 | 集成 | 会话记录与上下文衔接 | 上下文占用计入会话上下文预算 |
| 指令确定性分层：模型决策 vs harness 强制 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 非确定性指令载体与 CLAUDE.md 衔接 |
| 指令确定性分层：模型决策 vs harness 强制 | 受边界约束 | 权限与沙箱边界 | 确定性强制规则落在权限与沙箱边界内 |
| /goal 目标条件检查（独立模型逐轮校验完成条件） | 集成 | 上下文压缩 Compact | 目标条件逐轮校验服务于长会话推进 |
| Stop Hook 强制收尾检查（退出码 2 送回继续） | 集成 | SessionEnd 会话结束事件 | Stop Hook 与会话结束钩子机制衔接 |
| /code-review 独立子代理评审（未见对话历史） | 委派 | General-purpose 通用子代理 | 独立评审依托子代理上下文隔离 |
| 无人值守运行五项前置检查 | 受边界约束 | 回合数与花费上限（--max-turns / --max-budget-usd / spend limit） | 前置检查中的停止上限由预算/回合边界约束 |
| 回合数与花费上限（--max-turns / --max-budget-usd / spend limit） | 受边界约束 | 权限与沙箱边界 | 花费与回合上限属于运行约束边界 |
| ultrathink 单回合深度推理提示词 | 集成 | maxEffortLevel 设置限制努力级别上限 | 单回合提示与 effort 级别控制互补 |
| 可运行的 pass/fail 自检闭环（测试/构建退出码/lint/截图比对） | 集成 | /goal 目标条件检查（独立模型逐轮校验完成条件） | 自检闭环可作为目标条件的校验手段 |
| Claude in Slack：频道/线程 @Claude 触发云会话 | 集成 | Channels 事件接入通道 | Slack 触发并入频道事件接入体系 |
| Channel 权限转发受发送者白名单门禁约束 | 受边界约束 | 频道权限提示远程转发（permission relay） | 转发能力受既有权限转发边界与白名单规则约束 |
| Channels 托管开关与允许插件清单（channelsEnabled / allowedChannelPlugins） | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 托管开关与清单由托管设置下发 |
| 开发频道加载标志 --dangerously-load-development-channels | 集成 | --tools 内置工具允许清单限制 | 开发标志与插件白名单机制配合 |
| 频道 Webhook 接收：CI/错误追踪/部署流水线事件推入会话 | 经由协议连通 | Model Context Protocol (MCP) | 频道作为推送型 MCP Server 接入 |
| 频道配对码流程（Telegram/Discord 私信配对后加入白名单） | 集成 | 频道插件白名单与托管开关（channelsEnabled / allowedChannelPlugins） | 配对流程产出白名单条目 |
| autoMemoryDirectory 自定义记忆目录设置 | 集成 | MEMORY.md 记忆索引文件 | 自定义目录内仍以 MEMORY.md 作为索引 |
| Auto Memory 开关作用域与限制（/memory 切换 / autoMemoryEnabled / 环境变量） | 集成 | Auto Memory 自动记忆 | 开关作用于 Auto Memory 机制本身 |
| 项目指令来源模式（claude-md / claude-md-and-agents-md / managed-only） | 集成 | AGENTS.md 指令文件 | 指令来源模式决定 AGENTS.md 是否被加载 |
| CLAUDE.md 引用 AGENTS.md：@ 导入与符号链接约束 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 导入/链接方式连接 CLAUDE.md 与 AGENTS.md |
| /powerup 交互式功能演示课程 | 集成 | 基于文档的自身能力问答（/powerup 交互课程） | 演示课程与文档能力问答并列 |
| 小步可测重构工作流 | 集成 | 工作流：安全重构 | 小步增量衔接重构流程 |
| 图片上下文三种附加方式 | 集成 | 工作流：图片作为上下文输入 | 附加方式衔接图片上下文流程 |
| 环境变量与设置键配对覆盖规则 | 集成 | 设置文件 env 块（普通键，走优先级栈） | 配对规则作用于环境变量与文件键之间 |
| 托管优先级例外：disableClaudeAiConnectors | 受边界约束 | 权限与沙箱边界 | 例外键服务于权限与连接安全边界 |
| 托管模型锁定 availableModels / deniedModels | 受边界约束 | Claude Model / Managed Model Channel | 模型锁定受模型服务边界约束 |
| 宿主嵌入应用模型配置覆盖（PROVIDER_MANAGED_BY_HOST） | 集成 | Claude Agent SDK (TypeScript) | 宿主覆盖衔接嵌入应用 SDK 场景 |
| Monorepo / 大型仓库概览流程 | 集成 | 工作流：代码库概览与定位相关代码 | 大型仓库概览衔接代码库概览 |
| 错误复现与堆栈追踪工作流 | 集成 | 工作流：错误复现与修复 | 复现追踪衔接错误修复 |
| 边界条件测试补全工作流 | 集成 | 工作流：测试补全与用例生成 | 边界用例衔接测试生成 |
| GitLab MR 创建（glab mr create） | 集成 | 工作流：变更总结与 PR 创建 | MR 衔接 PR 创建流程 |
| 文档补全风格指定工作流 | 集成 | 工作流：文档补全与规范核对 | 风格指定衔接文档补全 |
| ~/.claude.json 全局自持状态文件 | 集成 | /config 配置菜单（主题/编辑器模式/verbose 等个人选项） | 全局状态文件承接 /config 全局键写入 |
| JetBrains IDE 插件 | 集成 | Claude Code CLI | JetBrains 插件依托独立安装的 CLI 运行 |
| isolatePeerMachines 跨机器会话隔离提示 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 隔离提示键纳入设置优先级栈解析 |
| language 响应语言设置键 | 集成 | Claude Model / Managed Model Channel | 语言设置作用于模型响应 |
| theme 界面颜色主题键 | 集成 | JetBrains IDE 插件 | 主题键作用于各界面形态 |
| verbose 完整工具输出键 | 集成 | 会话记录与上下文衔接 | 完整输出影响 transcript 展开粒度 |
| viewMode 会话视图模式键 | 集成 | verbose 完整工具输出键 | 视图模式与 verbose 输出存在优先关系 |
| editorMode 输入键绑定模式 | 集成 | /config 配置菜单（主题/编辑器模式/verbose 等个人选项） | 编辑器模式经 /config 菜单写入 |
| skillOverrides 技能可见性覆盖键 | 集成 | 可复用技能工作流 | 技能可见性覆盖作用于技能清单与自动补全 |
| syncClaudeAiSkills 账号技能同步开关 | 集成 | 可复用技能工作流 | 账号同步技能纳入技能加载来源 |
| allowedChannelPlugins 频道插件白名单键 | 集成 | 频道插件白名单与托管开关（channelsEnabled / allowedChannelPlugins） | 频道插件白名单键约束频道准入 |
| blockedMarketplaces 插件市场屏蔽名单 | 集成 | 插件加载三层：设置清单 / 磁盘缓存 / 会话加载 | 市场屏蔽名单参与插件加载层检查 |
| modelSettings 分模型条目字段（effortLevel/maxEffortLevel/autoCompactWindow） | 集成 | modelSettings 分模型设置（与 effortLevel 联合解析） | 分模型条目是 modelSettings 键的内部结构 |
| PR 描述完善与风险提示流程 | 集成 | 工作流：变更总结与 PR 创建 | PR 完善流程衔接 PR 创建工作流 |
| 图片拖放/粘贴/路径三种附加方式细节 | 集成 | 工作流：图片作为上下文输入 | 图片附加细节归属图片上下文工作流 |
| @ 引用 token 预算与大小上限 | 集成 | @ 文件/目录/MCP 资源引用语法与限制 | 引用预算规则衔接 @ 文件引用机制 |
| @ 引用不触发 PreToolUse Hook 的边界 | 受边界约束 | PreToolUse | Hook 缺口边界受 PreToolUse 事件约束 |
| 计划模式会话内切换（Shift+Tab） | 集成 | 计划模式 Plan | 会话内切换归属计划权限模式 |
| timeFormat 界面时间格式键 | 集成 | theme 界面颜色主题键 | 时间格式与主题同属界面与终端分组设置 |
| --debug / --debug-file 调试日志开关与日志路径 | 集成 | Transcript 存储位置与保留配置 | 调试日志写入日志文件，与 transcript 存储同属本地会话记录 |
| --environment 自托管云环境会话 ID | 经由协议连通 | Model Context Protocol (MCP) | 云会话经环境通道运行；环境 ID 指向自托管 runner |
| --forward-subagent-text 子代理文本与思考块转发 | 集成 | General-purpose 通用子代理 | 子代理文本转发衔接通用子代理输出流 |
| --json-schema 结构化输出 JSON Schema | 集成 | Claude Agent SDK (TypeScript) | 结构化输出 schema 服务于 SDK/脚本接入场景 |
| --max-budget-usd 花费上限（美元） | 受边界约束 | 权限与沙箱边界 | 花费上限属运行资源约束，纳入权限/沙箱边界 |
| --max-turns 代理回合数上限 | 受边界约束 | 权限与沙箱边界 | 回合数上限属运行资源约束 |
| --plugin-dir 目录/zip 本地插件加载 | 集成 | 插件打包单元 | 本地插件目录加载衔接插件打包体系 |
| --plugin-url URL 插件归档加载 | 集成 | 插件打包单元 | URL 插件归档加载衔接插件打包体系 |
| crossSessionInbound 跨会话入站接收档位 | 受边界约束 | 网络与外部服务边界 | 跨会话入站属网络连接边界主题 |
| permissions.blockReadsOutsideWorkingDirectories 工作区外读阻断 | 受边界约束 | 权限与沙箱边界 | 工作区外读阻断受权限沙箱约束 |
| permissions.blockWritesOutsideWorkingDirectories 工作区外写阻断 | 受边界约束 | 权限与沙箱边界 | 工作区外写阻断受权限沙箱约束 |
| 云会话设置可达范围规则 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | 云会话设置规则作用于云会话启动与恢复上下文 |
| --disable-slash-commands 禁用技能与命令 | 集成 | 可复用技能工作流 | 禁用开关作用于技能与命令工作流 |
| --exclude-dynamic-system-prompt-sections 动态提示段外移 | 集成 | 子代理独立 Auto Memory 目录 | 动态段外移涉及记忆目录等用户上下文位置 |
| --exec PTY 后台 shell 任务 | 集成 | Agent / SendMessage / ListAgents | 后台 shell 作业与会话后台任务通道衔接 |
| --maintenance 启动前维护 Hooks 运行 | 集成 | SessionStart / Setup | 维护 Hook 在会话启动前运行 |
| --no-chrome 禁用 Chrome 浏览器集成 | 经由协议连通 | 网络与外部服务边界 | Chrome 集成属外部浏览器连接边界 |
| --permission-prompts 无人值守审批应答方式 | 受边界约束 | 权限与沙箱边界 | 审批应答方式受权限沙箱约束 |
| --prompt-suggestions 预测下一条用户提示消息 | 集成 | 脚本结构化会话接口（JSON / transcript 路径 / 事件流） | 预测提示消息经脚本输出流交付 |
| syncClaudeAiPlugins 与 claude.ai 插件同步开关 | 集成 | 插件打包单元 | 插件同步开关衔接插件打包体系 |
| enableArtifact / disableArtifact Artifact 工具开关 | 集成 | Skills、Hooks、Memory 与插件 | Artifact 工具开关属能力配置层 |
| permissions.denyInsteadOfPrompting 拒绝替代提示 | 受边界约束 | 权限与沙箱边界 | 拒绝替代提示受权限沙箱约束 |
| autoMode.classifyAllShell 全部 shell 命令分类开关 | 受边界约束 | 权限与沙箱边界 | shell 分类开关属自动审批权限边界 |
| remoteControlAtStartup 启动时遥控连接开关 | 受边界约束 | 网络与外部服务边界 | 启动遥控连接属网络连接边界 |
| useAutoModeDuringPlan 计划模式内自动模式开关 | 受边界约束 | 计划模式 Plan | 计划模式内自动模式衔接计划权限模式 |
| advisorModel 服务端顾问模型配置 | 经由协议连通 | Claude Model / Managed Model Channel | 顾问模型经模型服务通道调用 |
| Code Mode 代码模式（实验特性，JS 批量工具调用） | 暴露能力 | REPL JavaScript 执行工具 | Code Mode 启用 REPL 工具运行 JS |
| Code Mode 权限审查：分类器审查代码而非逐个工具调用 | 受边界约束 | 自动分类模式 Auto | 代码审查规则衔接 auto 模式分类器 |
| Code Mode 限制：恢复条件、长代码十分钟上限、Hooks 默认拒绝 | 集成 | 会话恢复 Resume/Continue | 恢复条件受会话恢复机制约束 |
| CLAUDE_CODE_EXPERIMENTAL_CODE_MODE 环境变量开关 | 集成 | Code Mode 代码模式（实验特性，JS 批量工具调用） | 环境变量控制 Code Mode 开关 |
| disableClaudeAiConnectors 托管例外键 | 受边界约束 | 权限与沙箱边界 | 连接器限制属权限沙箱边界 |
| enableArtifact / disableArtifact Artifact 工具开关例外键 | 集成 | Artifact 制品发布工具 | 开关直接控制 Artifact 工具可用性 |
| isolatePeerMachines 对等机器隔离例外键 | 受边界约束 | 网络与外部服务边界 | 机器隔离属网络与外部服务边界 |
| blockReadsOutsideWorkingDirectories 工作区外读阻断例外键 | 受边界约束 | 权限与沙箱边界 | 工作区外读阻断属权限沙箱边界 |
| denyInsteadOfPrompting 例外键（用户/命令行作用域） | 受边界约束 | Deny 权限规则（阻止调用） | 拒绝替代提示规则衔接 deny 规则体系 |
| autoMode.classifyAllShell 全 Shell 分类例外键 | 集成 | 自动分类模式 Auto | 全 Shell 分类衔接 auto 模式 |
| remoteControlAtStartup 启动遥控例外键（项目/本地作用域） | 集成 | Remote Control 跨设备会话遥控 | 启动遥控开关衔接 Remote Control 通道 |
| crossSessionInbound 跨会话入站严格值例外键 | 集成 | SendMessage 跨代理/会话消息 | 入站限制衔接跨会话消息通道 |
| useAutoModeDuringPlan 计划模式 auto 例外键 | 集成 | 计划模式 Plan | 计划模式 auto 衔接计划权限模式 |
| syncClaudeAiSkills 技能同步例外键 | 集成 | ListSkills 技能列表工具 | 技能同步衔接技能列表工具 |
| syncClaudeAiPlugins 插件同步例外键 | 集成 | ListPlugins 插件列表工具 | 插件同步衔接插件列表工具 |
| maxEffortLevel 推理强度上限最低值例外键 | 受边界约束 | Claude Model / Managed Model Channel | 推理强度上限约束模型调用配置 |
| 宿主嵌入应用模型配置覆盖（CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST） | 集成 | Claude Agent SDK (TypeScript) | 宿主嵌入场景衔接 Agent SDK 嵌入形态 |
| MCP 服务器发现缓存（cached 状态） | 经由协议连通 | Model Context Protocol (MCP) | 缓存机制依托 MCP 协议发现流程 |
| WaitForMcpServers 等待未连接 MCP 服务器工具 | 集成 | WaitForMcpServers 等待 MCP 服务 | 等待工具与既有 MCP 等待能力衔接 |
| MCP list_changed 动态工具更新通知 | 经由协议连通 | Model Context Protocol (MCP) | 变更通知走 MCP 协议消息通道 |
| MCP Apps UI 资源（ui:// URI / HTML profile） | 集成 | ListMcpResourcesTool MCP 资源列表工具 | UI 资源与资源列表工具的排除规则相关 |
| MCP 工具搜索阈值模式 ENABLE_TOOL_SEARCH=auto / auto:N | 集成 | ToolSearch 延迟工具检索加载工具 | 阈值模式衔接 ToolSearch 工具 |
| MCP SDK 代际与协议协商变量 MCP_SDK_GENERATION / MCP_PROTOCOL_NEGOTIATION | 经由协议连通 | Model Context Protocol (MCP) | 代际与协商变量作用于 MCP 协议运行时 |
| 各工具类型 Manual 模式审批行为表 | 受边界约束 | 手动审批模式 Manual | 审批行为表对应 Manual 模式 |
| 规则模式匹配深度：锚定与 gitignore 语义 | 集成 | 权限规则通配符模式（* 与 :* 后缀） | 深度规则衔接通配符模式匹配 |
| MCP 工具规则命名：mcp__server__tool 与通配符 | 经由协议连通 | Model Context Protocol (MCP) | MCP 工具规则经由 MCP 工具命名空间生效 |
| 计划模式 Hook/Mod 审批受限：只读外调用不被 allow 放行 | 受边界约束 | 计划模式 Plan | 计划模式 Hook 审批限制受计划模式约束 |
| 工作区信任键定范围：仓库根 / 启动目录 / 主检出 | 集成 | 工作区信任对话框与 allow 规则生效前提 | 信任键范围规则属于工作区信任机制 |
| 永久审批规则落盘位置与有效期 | 集成 | Allow 权限规则（免手动审批） | 永久审批落盘衔接 Allow 规则 |
| EndConversation 工具豁免裸名移除 | 集成 | 裸工具名 Deny：整工具移出上下文 | 豁免例外补充裸工具移除规则 |
| 规则特异性不改变求值顺序：deny > ask > allow | 受边界约束 | Deny 权限规则（阻止调用） | 求值顺序由 Deny/Ask/Allow 规则层级保证 |
| 代码库概览：宽泛提问到窄化组件的探索顺序 | 集成 | 子代理编排 | 概览探索可委派子代理 |
| 定位相关代码（探索式窄化提问流程） | 集成 | 代码库概览：宽泛提问到窄化组件的探索顺序 | 定位代码衔接概览探索顺序 |
| PR 创建：变更摘要 → 生成 PR → 评审完善描述与风险提示 | 集成 | 会话与 PR 关联及 --from-pr 恢复 | PR 评审流程衔接会话与 PR 关联 |
| 委派研究给子代理：只回传结论以保持主上下文清洁 | 委派 | General-purpose 通用子代理 | 研究委派交给通用子代理执行 |
| ListMcpResourcesTool MCP 资源列表工具 | 经由协议连通 | Model Context Protocol (MCP) | 经 MCP 协议枚举资源 |
| ReadMcpResourceTool MCP 资源读取工具 | 经由协议连通 | Model Context Protocol (MCP) | 经 MCP 协议按 URI 读取资源 |
| ShareOnboardingGuide 入职指南分享工具 | 集成 | Team lead 团队主会话（协调者） | 入职指南服务于 Agent Teams 队友协作 |
| SuggestPluginInstall 推荐插件安装卡片 | 集成 | 插件打包单元 | 推荐卡片衔接插件安装流程 |
| TaskOutput 已移除（v2.1.277），后台输出改用 Read 读取输出文件 | 依赖 | Read 文件读取工具 | 退役后替代路径为 Read 读取后台输出文件 |
| /config 选项落盘位置分流（用户设置 / 项目本地 / 全局状态文件） | 集成 | ~/.claude.json 全局自持状态文件 | 全局选项落盘到 ~/.claude.json 自持状态文件 |
| /model 选择器 s 键切换不保存为用户默认 | 集成 | 会话恢复 Resume/Continue | 会话级模型切换不跨会话持久化 |
| UserPromptSubmit 提示词提交事件 | 集成 | 会话记录与上下文衔接 | 提交事件进入会话上下文流程 |
| PreSkillShellCommand | 集成 | 可复用技能工作流 | 前置事件衔接技能命令执行 |
| FileChanged | 集成 | AGENTS.md 指令文件 | 文件变更监听可覆盖指令类配置文件 |
| allowedProviders 托管设置：限定可用 API 提供商 | 受边界约束 | 计划模式 Plan | 托管权限范围限定可用模型通道 |
| CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES 超时重发上限 | 集成 | 上下文压缩 Compact | 重发上限作用于会话请求重试链路 |
| 会话中途切模型 set_model / Agent SDK setModel 窗口沿用修复 | 集成 | Claude Agent SDK (TypeScript) | 模型切换行为经 Agent SDK 暴露 |
| telemetry.resource_attributes 固定标签（网关/Desktop/登录会话） | 集成 | 会话记录与上下文衔接 | 遥测属性与会话行为记录层衔接 |
| claude plugin configure 插件选项查看与 stdin 写入 | 集成 | 插件打包单元 | 配置命令作用于插件打包体系 |
| plugin install --config 安装期配置捆绑 MCP 服务器 | 经由协议连通 | Model Context Protocol (MCP) | 安装期配置作用于捆绑 MCP 服务器 |
| desktop 策略块键（blockReadsOutsideWorkingDirectories / disableBypassPermissionsMode） | 受边界约束 | 计划模式 Plan | 策略键约束桌面会话权限边界 |
| /insights 自动模式权限提示估算建议 | 集成 | 计划模式 Plan | 权限提示统计衔接权限模式决策 |
| Artifact 同时可监听发布数量上限（5 → 10） | 集成 | Artifact 制品发布工具 | 监听能力依托 Artifact 工具 |
| 未配置权限模式时终端/VS Code 默认进入 auto mode | 集成 | 计划模式 Plan | 默认启动模式属于权限模式体系 |
| Hook matcher 按事件类型匹配不同字段 | 集成 | SessionStart / Setup | matcher 字段规则作用于各事件匹配层 |
| matcher 字面匹配与正则路径规则 | 集成 | Hook 处理器 if 字段按权限规则语法过滤工具参数 | 字面/正则路径与 if 参数过滤互补 |
| Exit code 2 阻塞能力矩阵（按事件区分） | 受边界约束 | 权限与沙箱边界 | 阻塞能力受权限沙箱边界约束 |
| SessionStart 后台运行与等待语义 | 集成 | SessionStart / Setup | 后台等待语义属于 SessionStart 事件机制 |
| 设置文件严格 JSON 语法与 Settings Error 报告 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 设置文件语法规则作用于各作用域设置 |
| 托管来源合并规则（availableModels 等列表不跨托管源合并） | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 托管来源合并规则衔接托管设置体系 |
| 仓库共享设置文件的作用域键限制 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 作用域键限制衔接托管与项目设置优先级栈 |
| Cowork 桌面会话策略读取规则 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 桌面 Cowork 策略读取属于托管设置分发场景 |
| 云会话线程设置可达范围 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | 云会话设置范围与会话运行环境相关联 |
| CLAUDE_CONFIG_DIR 自定义配置目录 | 集成 | Transcript 存储位置与保留配置 | 配置目录同时承载会话历史与插件存储 |
| 错误修复流程：复现命令与堆栈追踪输入 | 集成 | 子代理编排 | 调试流程可委派子代理保持主上下文清洁 |
| 小步可测重构流程与向后兼容要求 | 集成 | 计划模式 Plan | 重构前计划评审衔接计划模式 |
| 测试生成匹配项目既有模式与边界用例 | 集成 | 子代理编排 | 测试补全可经子代理探索现有测试模式 |
| 会话与 PR 关联及 --from-pr 恢复 | 集成 | 会话恢复 Resume/Continue | PR 链接会话经恢复机制找回 |
| 笔记与非代码目录工作流 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 笔记目录工作流与 CLAUDE.md 指令文件共存 |
| 定时任务四类落点选择（云端/桌面/CI/会话内 loop） | 集成 | GitHub Action 交互模式 | 定时落点衔接 GitHub Action 触发模式 |
| CLAUDE_CODE_DISABLE_WEB_FETCH 关闭 WebFetch 工具开关 | 集成 | WebFetch 网页内容抓取工具 | 环境变量开关作用于 WebFetch 工具 |
| claude --desktop 在当前目录或指定会话打开桌面应用 | 集成 | /desktop 终端会话移交桌面应用 | --desktop 标志衔接桌面应用移交通道 |
| maxProseWidth 宽终端正文宽度上限 | 集成 | telemetry.resource_attributes 固定标签（网关/Desktop/登录会话） | 排版设置与宿主运行配置同属设置体系 |
| CLAUDE_CODE_MAX_MCP_DESCRIPTION_LENGTH MCP 描述长度上限 | 经由协议连通 | Model Context Protocol (MCP) | 描述长度上限作用于 MCP 工具与服务器指令 |
| availableModelsMatch 托管模型版本精确匹配规则 | 受边界约束 | allowedProviders 托管设置：限定可用 API 提供商 | 模型匹配规则受托管提供商限制设置约束 |
| load_test_mode 网关配置块（请求构造签名但不发上游） | 集成 | claude gateway 自托管 Claude apps 网关服务 | 压测模式属于 Claude apps 网关配置 |
| allowClaudeInChromeWithManagedMcp 托管 MCP 下允许 Chrome 运行 | 受边界约束 | desktop 策略块键（blockReadsOutsideWorkingDirectories / disableBypassPermissionsMode） | Chrome/MCP 并存例外受桌面策略块约束 |
| store.readiness_grace_seconds 网关就绪宽限时长 | 集成 | claude gateway 自托管 Claude apps 网关服务 | 就绪宽限属于网关运行配置 |
| x-claude-code-prompt-id 网关提示头（按用户提示分组请求） | 经由协议连通 | Claude Model / Managed Model Channel | 提示头经模型调用通道透传给网关 |
| tool.output OTel span 事件纳入 MCP/WebFetch/WebSearch 输出 | 集成 | OpenTelemetry user_prompt prompt_text 字段 | 工具输出 span 与提示词事件同属 OTel 可观测层 |
| hook_execution_complete 事件记录 Hook 输出体积与超限落盘数 | 集成 | OTel 指标事件仓库属性标记 OTEL_METRICS_INCLUDE_REPOSITORY | Hook 执行体积事件与仓库属性标记同属 OTel 层 |
| /doctor prompt-audit（别名 /checkup prompt-audit）提示词审计 | 集成 | claude doctor 安装与设置只读诊断 | 提示词审计是 doctor 诊断命令的子能力 |
| 启动通知与 /status、doctor 中被忽略的遥测变量清单 | 集成 | telemetry.resource_attributes 固定标签（网关/Desktop/登录会话） | 遥测变量通知依托遥测配置体系 |
| Mantle 上游提供商（Amazon Bedrock Mantle 端点） | 经由协议连通 | Claude Model / Managed Model Channel | Mantle 上游经模型服务通道接入 |
| Claude Opus 5.5（claude-opus-5-5，默认 Opus 模型） | 经由协议连通 | Claude Model / Managed Model Channel | Opus 5.5 经模型服务通道调用 |
| Claude Academy 免费自学课程（Code 101 / Code in Action） | 集成 | claude-api 技能（推荐 ant apply 版本化管理 Managed Agents 资源） | 课程指南与内置技能条目同属学习与技能体系 |
| Troubleshooting 常见问题排障指南 | 集成 | claude doctor 安装与设置只读诊断 | 排障指南与诊断命令衔接 |
| claude-api 技能（推荐 ant apply 版本化管理 Managed Agents 资源） | 集成 | Managed Agents 托管代理 | 技能推荐 ant apply 管理托管代理资源 |
| 宿主嵌入 managedSettings 策略选项（SDK 传入） | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 宿主 managedSettings 并入托管设置来源栈 |
| 宿主嵌入 managedSettings 策略选项（SDK 传入） | 集成 | 宿主嵌入应用模型配置覆盖（CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST） | 宿主策略与宿主模型配置覆盖配合生效 |
| Cowork 桌面会话策略读取与 requireCoworkFullVmSandbox | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | Cowork 策略读取衔接托管设置来源 |
| Cowork 桌面会话策略读取与 requireCoworkFullVmSandbox | 集成 | 桌面应用 | 策略作用于桌面应用 Cowork 会话 |
| 仓库共享设置键的信任门禁（allow/additionalDirectories/marketplace/env） | 受边界约束 | 工作区信任对话框与 allow 规则生效前提 | 共享键生效受工作区信任状态约束 |
| 仓库共享设置键的信任门禁（allow/additionalDirectories/marketplace/env） | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 信任门禁位于设置优先级栈的项目共享层 |
| 全局配置键载体 ~/.claude.json（账号/MCP/项目状态/全局键） | 集成 | Transcript 存储位置与保留配置 | 同属本地持久化状态文件层 |
| MCP bareElicitationCapability 配置项（URL 提示兼容） | 经由协议连通 | Model Context Protocol (MCP) | 配置项依附 MCP 协议连接条目 |
| 插件安装来源限制：拒绝 git/文件夹 npm 源，依赖仅取 registry 包 | 集成 | 插件安装作用域：用户 / 项目 / 本地 | 来源限制作用于插件安装流程 |
| 插件安装/启停菜单关闭即生效，无需 /reload-plugins | 集成 | 插件打包单元 | 热重载衔接插件打包加载链路 |
| CLAUDE_CODE_GATEWAY_MODEL_DISCOVERY_TIMEOUT_MS 网关模型发现超时 | 集成 | LLM 网关提示头（类/类型/时长/压缩标记） | 同属网关连接配置层 |
| 代理视图 n:<text> 名称与任务过滤（Enter 最佳匹配） | 集成 | ListAgents 代理列表工具 | 过滤作用于代理/会话列表视图 |
| 后台命令时限仅无人值守会话（-p/SDK/CI/云）适用 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | 后台任务时限与会话运行形态相关 |
| 中断行提示：ctrl+enter 排队消息后的替代操作提示 | 集成 | 上下文清理 Clear | 提示边界属会话中断与清理交互层 |
| MCP alwaysLoad:false 服务器首回合不阻塞等待 | 经由协议连通 | Model Context Protocol (MCP) | 加载策略依附 MCP 服务器配置 |
| 技能 frontmatter: when_to_use 触发条件字段 | 集成 | 旧版命令文件 .claude/commands/（已并入 Skills 兼容保留） | 字段集衔接命令/技能 frontmatter 兼容形态 |
| 技能 frontmatter: argument-hint 自动补全提示 | 集成 | 技能参数占位符：$ARGUMENTS[N] 与 $N 索引形式 | 参数提示与参数占位符配套 |
| 技能 frontmatter: user-invocable 菜单可见性 | 集成 | 可复用技能工作流 | 菜单可见性作用于技能工作流条目 |
| 技能 frontmatter: disallowed-tools 本回合移除工具 | 受边界约束 | 权限与沙箱边界 | 工具移除受权限沙箱与 EndConversation 豁免约束 |
| 技能 frontmatter: model 回合级模型覆盖 | 集成 | Claude Model / Managed Model Channel | 回合级模型覆盖衔接模型服务选择 |
| 技能 frontmatter: effort 回合级推理强度覆盖 | 集成 | Claude Model / Managed Model Channel | 推理强度覆盖作用于当前回合模型调用 |
| 技能 frontmatter: context=fork 子代理上下文运行 | 委派 | General-purpose 通用子代理 | fork 上下文经子代理委派运行 |
| 技能 frontmatter: background 后台等待开关 | 集成 | Fork 模式与子代理等待开关 | 后台等待开关衔接 fork 子代理模式 |
| 技能 frontmatter: hooks 技能注册钩子 | 集成 | Agent / SendMessage / ListAgents | 技能注册钩子与会话事件通道衔接 |
| DISABLE_DOCTOR_COMMAND 关闭 /doctor 命令 | 集成 | 可复用技能工作流 | 命令可见性受技能开关设置约束 |
| 托管 model 为起始默认而非锁定；锁定键 availableModels/deniedModels | 受边界约束 | 许可证与商用条款边界 | 托管模型锁定规则属于组织策略边界 |
| 设置文件 env 块为普通键、走优先级栈 | 集成 | Transcript 存储位置与保留配置 | env 块与配置目录/状态文件同属配置层 |
| 列表型设置键合并而非覆盖 | 集成 | 子代理作用域：用户/项目/托管/插件/CLI 临时 | 列表合并规则作用于各作用域设置文件 |
| AskUserQuestion 多选澄清提问工具 | 集成 | Agent / SendMessage / ListAgents | 提问结果回交主代理上下文 |
| SubagentStop 输入字段（agent_id/agent_type/transcript/last message） | 集成 | capability-derived | 输入结构挂载到 SubagentStop 事件 |
| 进程内存上限分类排除（CLAUDE_CODE_TOOL_MEMORY_CGROUP_EXCLUDE） | 受边界约束 | 权限与沙箱边界 | 内存分类与权限门禁 Hook 隔离相关 |
| Glob 对 .gitignore 的忽略开关（CLAUDE_CODE_GLOB_NO_IGNORE） | 集成 | Glob 文件模式匹配工具 | 忽略开关作用于 Glob 工具行为 |
| Task 跟踪工具模型可用性与 TodoWrite 回退开关 | 集成 | TaskCreate 任务清单创建工具 | 可用性规则约束 Task 系列工具 |
| MCP Apps UI 资源（宿主应用渲染页面，不列入资源枚举） | 经由协议连通 | Model Context Protocol (MCP) | UI 资源依托 MCP 协议暴露 |
| 托管设置来源：managed-settings.json / MDM / 服务端控制台 / 宿主 SDK | 受边界约束 | 权限与沙箱边界 | 托管策略属于权限与策略边界 |
| 环境变量与设置键配对覆盖规则（非优先级层级） | 集成 | 托管设置来源：managed-settings.json / MDM / 服务端控制台 / 宿主 SDK | 配对规则与托管来源层级配合判定最终值 |
| 云会话设置可达范围（项目线程 / 多仓库 / 用户本地排除） | 集成 | 托管设置来源：managed-settings.json / MDM / 服务端控制台 / 宿主 SDK | 云会话托管设置可达性衔接托管来源 |
| 列表型设置键跨作用域合并规则 | 集成 | 托管设置来源：managed-settings.json / MDM / 服务端控制台 / 宿主 SDK | 列表合并在托管优先级框架内执行 |
| PowerShell 原生命令工具 | 集成 | Bash Shell 命令执行工具 | 同属 shell 命令执行层；Bash deny 规则在 Windows Git Bash 会话中同时关闭 PowerShell |
| 任务跟踪工具模型可用性与 opt-in 开关 | 集成 | TaskCreate 任务清单创建工具 | 可用性规则约束任务跟踪工具组 |
| 任务跟踪工具模型可用性与 opt-in 开关 | 集成 | TodoWrite 会话待办清单工具 | 可用性规则约束 TodoWrite 回退形态 |
| enforceAvailableModels 默认选择受允许列表约束 | 受边界约束 | 计划模式 Plan | 模型选择限制属权限/策略配置范畴 |
| fastMode 快速模式开关设置键 | 集成 | Claude Model / Managed Model Channel | 快速模式作用于模型响应通道 |
| modelOverrides 模型 ID 到提供商 ID 映射 | 经由协议连通 | Model Context Protocol (MCP) | 映射衔接模型提供商调用通道 |
| CLAUDE_CODE_USE_POWERSHELL_TOOL PowerShell 工具开关 | 集成 | PowerShell 原生命令工具 | 变量直接控制 PowerShell 工具可用性 |
| CLAUDE_CODE_ENABLE_TODO_TOOLS 任务工具跨模型开启变量 | 集成 | 任务跟踪工具模型可用性与 opt-in 开关 | 变量是任务工具 opt-in 通道之一 |
| Bash/PowerShell 输出流式落盘与读回限额 | 集成 | Bash Shell 命令执行工具 | 输出限额作用于 Bash 工具结果回流 |
| Bash/PowerShell 输出流式落盘与读回限额 | 集成 | PowerShell 原生命令工具 | 同一超时与输出规则适用于 PowerShell 工具 |
| Mods $.ui.selection() 全屏选中文本读取 | 集成 | Claude Mods 插件深度行为修改机制 | Mod UI 选择能力依托 Claude Mods 机制 |
| Ctrl+C 清空提示后草稿恢复（Up 键） | 集成 | 本地 transcript 会话记录 | 草稿恢复作用于会话提示输入与历史记录 |
| 工具调用中 MCP 追加 OAuth 作用域的重新授权提示 | 经由协议连通 | Model Context Protocol (MCP) | 重新授权依托 MCP OAuth 连接流程 |
| /code-review --max-findings 发现条数上限参数 | 集成 | ReportFindings 代码审查结论工具 | 条数上限作用于评审发现报告工具 |
| 代理视图会话查找与分组跳转快捷键（可重绑定） | 集成 | ListAgents 代理列表工具 | 快捷键服务于代理视图与代理名册 |
| modelPricing / 网关 pricing 倍率（multiplier ≤10） | 受边界约束 | 许可证与商用条款边界 | 计费倍率受商用条款与许可证边界约束 |
| ExitWorktree 工作树清理与风险拒绝 | 集成 | EnterWorktree 进入 Git Worktree 工具 | 退出工作树与进入工作树工具成对衔接 |
| ReportFindings 发现条目分类 slug（correctness / test-coverage） | 集成 | ReportFindings 代码审查结论工具 | 分类字段挂接评审发现报告工具 |
| Monitor 后台命令与 WebSocket 事件监听 | 集成 | Monitor 后台监控工具 | WebSocket 监听是 Monitor 工具的扩展形态 |
| SendMessage 可选 summary 一行预览（≤200 字符截断） | 集成 | SendMessage 跨代理/会话消息 | 预览摘要属于代理消息工具输入 |
| SendUserFile display 呈现模式（render / attach / 默认按类型） | 集成 | SendUserFile 文件送达工具 | 呈现模式属于用户文件发送工具输入 |
| 云会话内置 gh api（无 GitHub CLI 镜像） | 集成 | GitLab CI/CD 流水线集成 | 内置命令能力与 CI 流水线命令执行衔接 |
| self-hosted-runner --drain-marker-file 排空标记文件 | 集成 | claude self-hosted-runner 自托管环境注册进程 | 排空标记参数挂接自托管 runner CLI 命令 |
| WebFetch 超时截止与 CLAUDE_CODE_WEBFETCH_DEADLINE_MS | 集成 | WebFetch 网页内容抓取工具 | 超时截止作用于 WebFetch 工具 |
| 网关访问控制 allow_cidrs 与公网地址告警 | 受边界约束 | 网络与外部服务边界 | CIDR 访问控制属网络边界主题 |
| gatewayInternalNetworks 托管设置放行组织公网 IPv4 段 | 受边界约束 | 网络与外部服务边界 | 内部网络放行规则属网络边界主题 |
| self-hosted-runner --remove-session-state 会话目录清理 | 集成 | Transcript 存储位置与保留配置 | 会话目录清理作用于 transcript 与状态存储 |
| 插件命令 --json 输出与 errorDetails/noteDetails 行字段 | 集成 | 插件打包单元 | 插件命令输出衔接插件打包体系 |
| 已发布 Artifact 浏览器标签页图标由 Claude 按页面选择 | 集成 | Agent / SendMessage / ListAgents | Artifact 呈现衔接消息交付通道 |
| plugin validate 的 MCP 服务器检查（静默丢弃/未声明引用/不安全 URL） | 经由协议连通 | Model Context Protocol (MCP) | 校验检查针对 MCP 配置条目 |
| MCP OAuth 本地回调端口绑定失败处理 | 经由协议连通 | Model Context Protocol (MCP) | OAuth 回调属 MCP 连接认证环节 |
| /compact 与自动压缩对 $ 序列文本的摘要修复 | 集成 | 上下文压缩 Compact | 文本修复作用于压缩摘要流程 |
| 工作负载身份联邦 profile 共享 jti 复用 401 修复 | 受边界约束 | 网络与外部服务边界 | 身份联邦属网络与认证边界主题 |
| auth status --json 输出 configDirectory 字段 | 集成 | CLAUDE_CONFIG_DIR 自定义配置目录 | 配置目录字段衔接既有配置目录设置 |
| /skills /mcp /plugin 已安装列表全屏滚动条 | 集成 | ListSkills 技能列表工具 | 滚动条衔接技能列表视图（同模式覆盖 MCP/插件列表） |
| maxProseWidth 宽终端正文宽度上限 | 集成 | claude auto-mode defaults 内置分类规则导出 | 设置项归入会话配置体系 |
| 服务端分类器默认自动模式（auto mode server-side classifier） | 受边界约束 | 权限与沙箱边界 | 服务端分类器属于自动模式审批边界 |
| VS Code Status 状态对话框（/status） | 集成 | Claude Code IDE / Desktop / Web Surfaces | 对话框依托 IDE 扩展呈现 |
| VS Code Sandbox 沙箱对话框（/sandbox） | 受边界约束 | 权限与沙箱边界 | 沙箱对话框服务于权限沙箱边界 |
| VS Code Claude in Chrome 对话框（/chrome） | 集成 | allowClaudeInChromeWithManagedMcp 托管 MCP 下允许 Chrome 运行 | Chrome 对话框与托管 MCP 并存设置衔接 |
| VS Code /plan 计划模式命令 | 集成 | 计划模式 Plan | 计划命令衔接计划权限模式 |
| Slack 线程原生状态指示与停止按钮 | 经由协议连通 | Claude in Slack：频道/线程 @Claude 触发云会话 | 线程状态依托 Slack 频道通道 |
| 保留名称插件市场注册守卫 | 受边界约束 | 许可证与商用条款边界 | 市场名称守卫受插件分发合规边界约束 |
| PermissionRequest 钩子排除 agent 类型处理器 | 集成 | PreToolUse | 钩子类型排除规则衔接工具调用钩子体系 |
| redacted_thinking 块无效时丢弃并重试一次 | 集成 | 上下文压缩 Compact | thinking 块重试与会话上下文恢复衔接 |
| 压缩摘要被拒时回退模型重试 | 集成 | 上下文压缩 Compact | 压缩回退模型衔接压缩机制 |
| --bare 会话登录凭据保护 | 受边界约束 | 网络与外部服务边界 | 登录凭据保护属于网络与凭据边界 |
| PreToolUse/PermissionRequest 钩子输入序列化失败时阻塞调用 | 集成 | PreToolUse | 序列化阻塞规则挂到 PreToolUse 钩子 |
| MCP URL 提示等待“完成后继续”确认 | 经由协议连通 | Model Context Protocol (MCP) | URL 提示依托 MCP 协议交互 |
| 自托管 runner 生命周期钩子 Git 协议白名单 | 集成 | Git 分支、提交与 PR 协作 | runner Git 协议规则衔接 Git 工作流 |
| Remote Control 过期服务端凭据自动恢复 | 集成 | Remote Control 跨设备会话遥控 | 凭据恢复衔接远程控制通道 |
| Bash 权限提示简短原因 | 受边界约束 | 权限与沙箱边界 | 简短原因提示服务于审批流程 |
| managed_settings_resolved OTel 事件（托管设置来源与策略状态） | 集成 | 权限与沙箱边界 | 托管设置来源属权限与策略边界主题 |
| 网关 Postgres 连接超时 store.connect_timeout_seconds | 经由协议连通 | Claude Model / Managed Model Channel | 网关配置衔接模型服务通道 |
| 遥测 enduser.sub IdP 主体标识 | 集成 | 会话记录与上下文衔接 | 遥测标识与会话记录同属可观测层 |
| CLAUDE_CODE_MCP_STARTUP_WAIT_MS 首轮 MCP 等待上限 | 集成 | Model Context Protocol (MCP) | 等待上限作用于 MCP 服务器连接阶段 |
| 损坏 transcript 自愈与 tool_use_id 400 终止循环 | 集成 | 会话恢复 Resume/Continue | 自愈机制保障会话恢复时记录可用 |
| MCP 403 insufficient_scope 错误命名缺失权限 | 经由协议连通 | Model Context Protocol (MCP) | 权限不足错误经由 MCP 连接报告 |
| 托管 Hook URL / 环境变量 / 渠道插件不可读时默认拒绝 | 受边界约束 | 权限与沙箱边界 | 托管白名单默认拒绝属权限沙箱边界 |
| MCP 2026-07-28 协议 URL-mode 引导 | 经由协议连通 | Model Context Protocol (MCP) | 协议版本条目挂接 MCP 协议本体 |
| 全屏队友/代理消息点击展开（click-to-expand） | 委派 | 子代理编排 | 队友消息展开依托子代理/队友会话体系 |
| 内存临界占用告警与安全释放步骤 | 集成 | 子代理独立 Auto Memory 目录 | 内存告警衔接记忆与会话资源管理 |
| claudeCode.lockEditorGroups 编辑器组锁定开关 | 集成 | Claude Code IDE / Desktop / Web Surfaces | VS Code 设置项衔接 IDE 扩展界面 |
| 云端 Routine 连接缺失时跳过并 72 小时重试 | 集成 | Channels 事件接入通道 | 云端 Routine 属于外部事件接入通道的定时任务形态 |
| 云会话 diff 视图“Compare against”分支选择器 | 集成 | 会话分支 Branch / Fork | 分支对比衔接会话分支与 Git 工作流 |
| Claude Tag Guests 访客作用域设置（Inherit/Allow/Channel only/Restrict） | 受边界约束 | 权限与沙箱边界 | 访客作用域受权限与沙箱边界约束 |
| Slack 实时进度清单字符上限与重发节流 | 集成 | Claude in Slack：频道/线程 @Claude 触发云会话 | 进度清单属于 Slack 频道会话表现 |
| 代码审查发现条目措辞规范（受影响方/问题位置/修复前置） | 集成 | PR 创建：变更摘要 → 生成 PR → 评审完善描述与风险提示 | 审查措辞服务于 PR 评审流程 |
| 组织限额跳过审查的检查运行卡片与 PR 评论说明 | 集成 | PR 创建：变更摘要 → 生成 PR → 评审完善描述与风险提示 | 限额卡片衔接 PR 评论与检查运行 |
| 代码审查启动期瞬时失败等待重试 | 集成 | claude ultrareview 非交互代码审查 | 重试机制作用于代码审查命令 |
| SDK 会话早退时延迟工具调用与已完成结果保留修复 | 集成 | Claude Agent SDK (TypeScript) | SDK 会话恢复能力归属 Agent SDK |
| 长时工具调用转后台后保留最新 MCP 进度通知 | 经由协议连通 | Model Context Protocol (MCP) | 进度通知依托 MCP 协议事件通道 |
| 无状态远程 MCP Server 瞬时 404 后的可用性恢复 | 经由协议连通 | Model Context Protocol (MCP) | 远程 Server 可用性恢复依托 MCP 连接层 |
| 模型选择器跟随 ANTHROPIC_DEFAULT_HAIKU_MODEL 固定版本 | 集成 | modelPicker 模型选择器列表与替换标志 | 选择器修复衔接模型选择器设置 |
| 模型回退期间动态工作流各代理模型一致性修复 | 集成 | Workflow 动态工作流工具 | 动态工作流模型指派衔接工作流工具 |
| --plugin-dir 加载失败条目携带目录路径 | 集成 | --plugin-dir 目录/zip 本地插件加载 | 错误路径字段归属插件目录加载标志 |
| idle_prompt 通知钩子在后台代理运行期间不再触发 | 集成 | 子代理编排 | 钩子触发时机与后台子代理运行状态相关 |
| InstructionsLoaded 钩子补全 agent_id / agent_type 与 effort 字段 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 指令加载事件衔接 CLAUDE.md 层级 |
| claude mcp serve 下 Agent 工具可用子代理类型修复 | 集成 | claude mcp serve 将 Claude Code 自身作为 MCP Server | Agent 列表修复发生在 MCP Server 模式下 |
| 云会话首轮不等待 alwaysLoad:false 的 stdio MCP Server | 经由协议连通 | MCP stdio 本地进程传输 | 首轮等待规则作用于 stdio 传输 Server |
| You should know 备注按决策归属切换人称 | 集成 | You should know 内置监督侧代理 | 备注人称归属属于监督侧代理输出行为 |
| Artifact 数据库写入超限错误提示容量与释放方式 | 集成 | Artifact 制品发布工具 | 容量错误属于 Artifact 制品工具的数据层 |
| 自托管 runner 内置 gh api 拒绝命令的等价命令打印与分页跟随 | 集成 | claude self-hosted-runner 自托管环境注册进程 | gh api 能力归属自托管 runner |
| Remote Control 服务端凭据过期期间会话保持连接 | 集成 | Remote Control 跨设备会话遥控 | 凭据续期衔接 Remote Control 跨设备会话 |
| 后台命令时限仅适用于无人值守会话 | 受边界约束 | 权限与沙箱边界 | 时限规则受运行形态与权限边界约束 |
| 组织关闭用量额度请求时 /usage-credits 提示适配 | 集成 | Claude Model / Managed Model Channel | 额度提示衔接模型服务计费通道 |
| effortSlider 快捷键动作（decrease/increase/toggleUltracode） | 集成 | 可复用技能工作流 | 快捷键动作衔接技能/命令配置层 |
| /rate-limit-options 用量限制命令入口 | 集成 | 上下文清理 Clear | 命令入口挂接会话命令体系 |
| /mcp reconnect all 交互式终端批量重连命令 | 经由协议连通 | Model Context Protocol (MCP) | 重连命令经 MCP 协议通道 |
| 网关花费限额美元字段（used_usd/limit_usd/period） | 集成 | Claude Model / Managed Model Channel | 花费字段对接模型服务计费统计 |
| Claude Sonnet 5.5（claude-sonnet-5-5）默认模型条目 | 经由协议连通 | Claude Model / Managed Model Channel | 模型条目归属模型服务通道 |
| 工作区外读取“本次允许、下次再问”审批选项 | 受边界约束 | 手动审批模式 Manual | 审批选项受权限沙箱边界约束 |
| fork 子代理保留父会话计划模式 / dontAsk 模式 | 集成 | Fork 模式与子代理等待开关 | fork 模式权限模式保留机制 |
| 会话中途切换模型后输出限额与压缩窗口沿用修复 | 集成 | 上下文压缩 Compact | 模型切换影响压缩窗口与限额配置 |
| 内联脚本沙箱自动放行不再因等号重复审批 | 受边界约束 | 手动审批模式 Manual | 内联脚本审批属权限沙箱流程 |
| Remote Control 附件下载失败重试（最多两次） | 集成 | Remote Control 跨设备会话遥控 | 附件重试属遥控会话通道 |
| 会话中途关闭 MCP 服务器后工具残留修复 | 经由协议连通 | Model Context Protocol (MCP) | 工具残留修复依托 MCP 连接状态 |
| MCP 列表输出转义字符与换行清理修复 | 经由协议连通 | Model Context Protocol (MCP) | 列表输出清理属 MCP CLI 命令层 |
| class:PermissionMode | 归类为 | acceptEdits 自动接受编辑模式 | 权限模式类到 acceptEdits 实例的归类 |
| acceptEdits 自动接受编辑模式 | 受边界约束 | 权限与沙箱边界 | 编辑与文件命令放行仍受权限沙箱边界约束 |
| acceptEdits 自动接受编辑模式 | 集成 | 手动审批模式 Manual | 同属 CLI/IDE/桌面权限模式族 |
| class:PermissionMode | 归类为 | dontAsk 自动拒绝待审批调用模式 | 权限模式类到 dontAsk 实例的归类 |
| dontAsk 自动拒绝待审批调用模式 | 受边界约束 | 权限与沙箱边界 | 自动拒绝策略受权限与沙箱边界约束 |
| dontAsk 自动拒绝待审批调用模式 | 集成 | 自动分类模式 Auto | 自动模式分类决策与 dontAsk 拒绝兜底相邻 |
| class:PermissionMode | 归类为 | 复合命令子命令权限拆分规则 | 权限规则类到复合命令拆分规则的归类 |
| 复合命令子命令权限拆分规则 | 集成 | 权限规则求值顺序：deny → ask → allow | 复合命令拆分与 deny→ask→allow 求值顺序配合 |
| 复合命令子命令权限拆分规则 | 受边界约束 | 权限与沙箱边界 | 命令子命令匹配结果受沙箱与权限边界约束 |
| class:PermissionMode | 归类为 | 符号链接请求路径与解析目标匹配规则 | 权限规则类到符号链接匹配规则的归类 |
| 符号链接请求路径与解析目标匹配规则 | 集成 | 文件读取工具 Read | 读取路径经符号链接时适用目标解析检查 |
| 符号链接请求路径与解析目标匹配规则 | 集成 | 文件编辑工具 Edit / Write / NotebookEdit | 编辑路径经符号链接时适用目标解析检查 |
| class:Capability | 归类为 | 权限规则、Hook 与 Mod 审批优先级 | 能力类到 Hook/Mod/规则优先级能力的归类 |
| 权限规则、Hook 与 Mod 审批优先级 | 集成 | 阻塞型 Hook 优先于 Allow 规则 | 阻塞型 Hook 规则是整体优先级体系的一部分 |
| 权限规则、Hook 与 Mod 审批优先级 | 受边界约束 | 权限与沙箱边界 | Mod 与 Hook 审批不能越过组织权限边界 |
| class:Tool | 归类为 | Monitor 后台监控任务时限 | 工具类到 Monitor 时限实例的归类 |
| Monitor 后台监控任务时限 | 集成 | Monitor 后台监控工具 | 时限规则作用于 Monitor 后台观察任务 |
| class:Capability | 归类为 | Workflow 并发代理上限环境变量 | 能力类到 Workflow 并发配置实例的归类 |
| Workflow 并发代理上限环境变量 | 集成 | Workflow 动态工作流工具 | 环境变量调整 Workflow 工具单次运行并发代理数 |
| class:Capability | 归类为 | 大型 MCP 工具结果内存与会话文件处理 | 能力类到大型 MCP 结果处理实例的归类 |
| 大型 MCP 工具结果内存与会话文件处理 | 集成 | MCP 资源与工具调用 | 内存与会话文件优化作用于 MCP 工具结果 |
| class:Capability | 归类为 | 远程会话文件流式传输与失败重试 | 能力类到远程文件传输实例的归类 |
| 远程会话文件流式传输与失败重试 | 集成 | SendUserFile 文件送达工具 | 流式传输服务于会话文件送达工具 |
| 远程会话文件流式传输与失败重试 | 集成 | Remote Control 附件下载失败重试（最多两次） | 流式文件传输与远程控制附件重试链路衔接 |
| class:Capability | 归类为 | /goal API 错误、断网与限额退避重试 | 能力类到 /goal 退避重试实例的归类 |
| /goal API 错误、断网与限额退避重试 | 集成 | /goal 目标条件检查（独立模型逐轮校验完成条件） | 退避重试保障 /goal 后台长任务持续推进 |
| class:Capability | 归类为 | 网关遥测 Google Cloud OTLP 导出认证 | 能力类到网关遥测认证配置实例的归类 |
| 网关遥测 Google Cloud OTLP 导出认证 | 集成 | store.readiness_grace_seconds 网关就绪宽限时长 | 同属 Claude apps 网关运行配置 |
| class:ModelService | 归类为 | 默认 1M 上下文窗口与关闭开关 | 模型服务类到上下文窗口配置实例的归类 |
| 默认 1M 上下文窗口与关闭开关 | 依赖 | Claude Model / Managed Model Channel | 1M 窗口配置依附 Claude 模型与托管调用通道 |
| Session | 归类为 | 非交互会话与子代理部分响应续跑重试 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 恢复 2.1.286 及更早会话时早期思考内容丢失修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | CLAUDE_CODE_DISABLE_STRUCTURED_OUTPUTS 结构化输出关闭开关 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | LSP 动态能力注册或无响应服务 60 秒超时 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | 跨会话消息被持有时未送达提示与 SDK 中途可见 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | 插件定义代理按名称派生时保留自定义 prompt、工具与限制配置 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 仓库/分发制品 | 归类为 | npm 自动更新器原生二进制下载失败占位桩误报成功修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryFile | 归类为 | Write/Edit 触发路径作用域规则与嵌套 CLAUDE.md 加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | bash -c / sh -c 包装脚本内危险 rm 权限检查绕过修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 非交互会话与子代理部分响应续跑重试 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | 部分响应续跑纳入会话恢复状态处理 |
| 恢复 2.1.286 及更早会话时早期思考内容丢失修复 | 集成 | 会话恢复 Resume/Continue | 恢复旧版本会话时保留早期 thinking |
| CLAUDE_CODE_DISABLE_STRUCTURED_OUTPUTS 结构化输出关闭开关 | 集成 | 环境变量与设置键配对覆盖 | 环境变量与设置键配对覆盖规则适用 |
| LSP 动态能力注册或无响应服务 60 秒超时 | 集成 | LSP 语言服务器工具 | 超时规则作用于 LSP 语言服务器工具 |
| 跨会话消息被持有时未送达提示与 SDK 中途可见 | 集成 | SendMessage 跨代理/会话消息 | 未送达状态由跨代理/会话消息工具反馈 |
| 插件定义代理按名称派生时保留自定义 prompt、工具与限制配置 | 委派 | Agent 子代理派生工具 | 插件定义代理经 Agent 工具按名称派生 |
| npm 自动更新器原生二进制下载失败占位桩误报成功修复 | 集成 | @anthropic-ai/claude-code npm package | 更新器成功状态需对应原生 npm 包可执行二进制 |
| Write/Edit 触发路径作用域规则与嵌套 CLAUDE.md 加载 | 集成 | InstructionsLoaded 指令文件加载事件 | 规则与嵌套指令文件加载进入 InstructionsLoaded 事件链路 |
| bash -c / sh -c 包装脚本内危险 rm 权限检查绕过修复 | 受边界约束 | 权限与沙箱边界 | 包装脚本内危险命令仍受权限与沙箱边界约束 |
| PermissionMode | 归类为 | 复合命令嵌套权限规则与用户安装 Mod 审批在托管机上的保持修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 复合命令嵌套权限规则与用户安装 Mod 审批在托管机上的保持修复 | 集成 | 复合命令子命令权限拆分规则 | 复合命令拆分规则与 Mod 审批优先级配合 |
| 复合命令嵌套权限规则与用户安装 Mod 审批在托管机上的保持修复 | 集成 | 权限规则、Hook 与 Mod 审批优先级 | 规则、Hook 与 Mod 审批先后顺序适用本修复 |
| 复合命令嵌套权限规则与用户安装 Mod 审批在托管机上的保持修复 | 受边界约束 | 权限与沙箱边界 | 命令嵌套片段匹配结果仍受权限与沙箱边界约束 |
| PermissionMode | 归类为 | Read 拒绝规则覆盖 @提及与 IDE 符号链接选中文件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Read 拒绝规则覆盖 @提及与 IDE 符号链接选中文件 | 集成 | 符号链接请求路径与解析目标匹配规则 | 符号链接请求路径与解析目标匹配规则覆盖该场景 |
| Read 拒绝规则覆盖 @提及与 IDE 符号链接选中文件 | 集成 | 文件读取工具 Read | Read 工具在 @提及与 IDE 选中文件上执行拒绝规则 |
| Read 拒绝规则覆盖 @提及与 IDE 符号链接选中文件 | 受边界约束 | 权限与沙箱边界 | 读取路径审批受权限与沙箱边界约束 |
| 核心能力 | 归类为 | 插件代码面板大文件一次性最终宽度布局性能优化 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 插件代码面板大文件一次性最终宽度布局性能优化 | 集成 | 插件打包单元 | 优化作用于插件打包单元提供的代码面板视图 |
| 核心能力 | 归类为 | 本地文件夹市场插件陈旧副本与符号链接 --plugin-dir 热重载修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 本地文件夹市场插件陈旧副本与符号链接 --plugin-dir 热重载修复 | 集成 | 插件市场 marketplace.json 目录仓库 | 本地文件夹市场条目的安装副本与刷新状态纳入修复 |
| 本地文件夹市场插件陈旧副本与符号链接 --plugin-dir 热重载修复 | 集成 | --plugin-dir 目录/zip 本地插件加载 | --plugin-dir 符号链接目录的热重载路径纳入修复 |
| 本地文件夹市场插件陈旧副本与符号链接 --plugin-dir 热重载修复 | 集成 | 插件加载三层：设置清单 / 磁盘缓存 / 会话加载 | 磁盘缓存与会话加载层不再保留陈旧插件副本 |
| 核心能力 | 归类为 | 升级后首个会话已安装 Mod 未加载修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 升级后首个会话已安装 Mod 未加载修复 | 集成 | Claude Mods 插件深度行为修改机制 | 修复作用于 Claude Mods 的会话加载链路 |
| 升级后首个会话已安装 Mod 未加载修复 | 集成 | 插件加载三层：设置清单 / 磁盘缓存 / 会话加载 | 升级后磁盘清单、缓存与会话加载层需一致恢复已安装 Mod |
| 安全与许可边界 | 归类为 | 用户插件不得改写组织托管 MCP 服务器登录工具描述守卫 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 用户插件不得改写组织托管 MCP 服务器登录工具描述守卫 | 集成 | Model Context Protocol (MCP) | 隔离对象为 MCP 服务器及其登录工具对象 |
| 用户插件不得改写组织托管 MCP 服务器登录工具描述守卫 | 集成 | 插件打包单元 | 用户插件对托管 MCP 工具描述的修改被边界拦截 |
| 用户插件不得改写组织托管 MCP 服务器登录工具描述守卫 | 受边界约束 | 权限与沙箱边界 | 托管 MCP 工具与第三方插件之间的隔离受权限边界约束 |
| 核心能力 | 归类为 | plugin validate 同目录市场清单导致插件被跳过与误报修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| plugin validate 同目录市场清单导致插件被跳过与误报修复 | 集成 | 插件清单 .claude-plugin/plugin.json | 校验同时识别 plugin.json 与同目录 marketplace 清单 |
| plugin validate 同目录市场清单导致插件被跳过与误报修复 | 集成 | 插件市场 marketplace.json 目录仓库 | 市场清单存在时保留对插件本体的校验 |
| plugin validate 同目录市场清单导致插件被跳过与误报修复 | 集成 | plugin validate 的 MCP 服务器检查（静默丢弃/未声明引用/不安全 URL） | 插件校验流程与既有 MCP 配置校验检查同属加载前检查 |
| PermissionMode | 归类为 | Bash 环境变量前缀与裸赋值命令的权限规则匹配修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Bash 环境变量前缀与裸赋值命令的权限规则匹配修复 | 集成 | Bash Shell 命令执行工具 | 规则匹配作用于 Bash 命令及其前缀解析 |
| Bash 环境变量前缀与裸赋值命令的权限规则匹配修复 | 集成 | 权限规则、Hook 与 Mod 审批优先级 | 命令前缀规则与 Hook/Mod 审批优先级保持一致 |
| Bash 环境变量前缀与裸赋值命令的权限规则匹配修复 | 受边界约束 | 权限与沙箱边界 | 自动允许沙箱策略与命令审批边界共同约束该匹配行为 |
| Session | 归类为 | 新环境或模型切换后首轮输出限额与压缩窗口沿用修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 超长会话自动模式分类器容量不足时压缩兜底 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 模型与托管服务 | 归类为 | 自动模式分类器忽略 5.5 模型钉选并回退 Sonnet 5 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | VS Code claude.ai 连接器授权后检查连接入口 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CI/自动化集成 | 归类为 | 自托管 Runner 启动期间停止取消排队消息 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Channel | 归类为 | Slack 主动关注相关公开频道 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | plugin test 远程 Mod 开关陈旧保存设置误报修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 新环境或模型切换后首轮输出限额与压缩窗口沿用修复 | 集成 | 上下文压缩 Compact | 首轮自动压缩窗口纳入会话压缩状态处理 |
| 新环境或模型切换后首轮输出限额与压缩窗口沿用修复 | 依赖 | Claude Model / Managed Model Channel | 模型切换后输出限额与窗口随模型通道沿用 |
| 超长会话自动模式分类器容量不足时压缩兜底 | 集成 | 自动分类模式 Auto | 超长历史兜底作用于自动模式审批路径 |
| 超长会话自动模式分类器容量不足时压缩兜底 | 集成 | 上下文压缩 Compact | 分类器容量不足时先压缩上下文 |
| 自动模式分类器忽略 5.5 模型钉选并回退 Sonnet 5 | 集成 | 自动分类模式 Auto | 分类器辅助模型选择服务于自动模式 |
| 自动模式分类器忽略 5.5 模型钉选并回退 Sonnet 5 | 依赖 | Claude Model / Managed Model Channel | 分类器回退模型仍受模型服务与授权边界约束 |
| VS Code claude.ai 连接器授权后检查连接入口 | 集成 | VS Code / Cursor 扩展 | 检查连接入口位于 VS Code 扩展界面 |
| 自托管 Runner 启动期间停止取消排队消息 | 集成 | anthropics/claude-code-action | 停止信号与排队消息生命周期关联 CI 自动化执行 |
| Slack 主动关注相关公开频道 | 集成 | Claude in Slack：频道/线程 @Claude 触发云会话 | 主动关注相关公开频道属于 Claude in Slack 的上下文衔接行为 |
| plugin test 远程 Mod 开关陈旧保存设置误报修复 | 集成 | 插件打包单元 | Mod 状态由插件打包单元承载并被测试命令读取 |
| PermissionMode | 归类为 | 自动模式拒绝非 Bash 工具时权限规则指向修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | Bedrock/Mantle 自动模式旧模型请求后本地分类器切换修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 云会话服务器拒绝模型后仍用被拒模型回复修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | Cowork 云会话 WebFetch 权限提示超时后等待输入状态修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | 手机加入跨设备 Cowork 云会话时提示建议缺失修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | Mod 旧视图按钮偶发执行其他按钮动作修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件面板不可解析 diff 降级为普通代码绘制修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | 插件 LSP Server 配置占位符未替换修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | 插件 tool.call Hook 影响 worktree 子代理 Bash 与文件搜索修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 仓库/分发制品 | 归类为 | 旧 Git 版本 git-subdir 插件安装与缓存不完整修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | --plugin-dir 插件 /plugin 配置选项入口缺失修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 插件重载禁用时后台会话定时器与读取被结束修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 沙箱自动允许下 heredoc 重复审批提示修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | BASHPID 算术赋值 Bash 权限静默放行修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | tool.blocked_on_user OTel span 来源与决策 unknown 修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | 未答复权限请求遗漏 tool_decision 事件修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | 大型或不可解析 MCP 结果导致工具重复调用修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 代理 SDK | 归类为 | Desktop Code 子代理缺失 memory MCP Server 工具修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | Chrome 已允许站点截图与页面读取重复询问修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 无 SSH Key 机器 GitHub 源插件安装 HTTPS 回退修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Artifact 幻灯片与设计遗漏组织设计系统修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | 大量 Agent(...) 工具条目导致代理启动卡顿修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 整份 PDF 进入对话后 Claude 3 会话每回合失败修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件市场 SSH 与 HTTPS 失败错误同时展示修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Channel | 归类为 | 跨频道相关 Slack 线程跟随修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 自动模式拒绝非 Bash 工具时权限规则指向修复 | 集成 | PermissionDenied 自动模式拒绝事件 | 拒绝规则按实际工具归类，不再误指 Bash 规则 |
| Bedrock/Mantle 自动模式旧模型请求后本地分类器切换修复 | 集成 | 服务端分类器默认自动模式（auto mode server-side classifier） | 分类器通道回退行为纳入自动模式分类器分组 |
| 云会话服务器拒绝模型后仍用被拒模型回复修复 | 集成 | 会话中途切模型 set_model / Agent SDK setModel 窗口沿用修复 | 模型切换后的拒绝处理与会话模型状态衔接 |
| Cowork 云会话 WebFetch 权限提示超时后等待输入状态修复 | 集成 | Cowork 桌面会话策略读取规则 | Cowork 会话权限提示等待状态受桌面会话策略分组约束 |
| 手机加入跨设备 Cowork 云会话时提示建议缺失修复 | 集成 | 桌面应用 | 手机跨设备加入桌面/Cowork 会话的界面提示链路 |
| Mod 旧视图按钮偶发执行其他按钮动作修复 | 集成 | Mods $.ui.selection() 全屏选中文本读取 | Mod 旧视图动作绑定归入 Mod UI 能力分组 |
| 插件 LSP Server 配置占位符未替换修复 | 集成 | LSP 语言服务器工具 | 插件 LSP 配置占位符替换作用于 LSP 语言服务器工具 |
| 插件 tool.call Hook 影响 worktree 子代理 Bash 与文件搜索修复 | 集成 | Hooks 生命周期钩子 | tool.call Hook 在 worktree 子代理中的生命周期影响 |
| 旧 Git 版本 git-subdir 插件安装与缓存不完整修复 | 集成 | --plugin-dir 目录/zip 本地插件加载 | 本地目录插件安装缓存问题归入 --plugin-dir 插件加载分组 |
| --plugin-dir 插件 /plugin 配置选项入口缺失修复 | 集成 | claude plugin configure 插件选项查看与 stdin 写入 | 插件配置选项入口与 plugin configure 能力分组 |
| 插件重载禁用时后台会话定时器与读取被结束修复 | 集成 | 插件安装/启停菜单关闭即生效，无需 /reload-plugins | 插件重载生命周期与后台会话运行状态衔接 |
| 沙箱自动允许下 heredoc 重复审批提示修复 | 受边界约束 | Bash Shell 命令执行工具 | heredoc 审批受 Bash 工具沙箱权限规则约束 |
| BASHPID 算术赋值 Bash 权限静默放行修复 | 受边界约束 | Bash Shell 命令执行工具 | BASHPID 算术赋值受 Bash 权限检查约束 |
| tool.blocked_on_user OTel span 来源与决策 unknown 修复 | 集成 | tool.output OTel span 事件纳入 MCP/WebFetch/WebSearch 输出 | 权限阻断 span 纳入工具输出遥测分组 |
| 未答复权限请求遗漏 tool_decision 事件修复 | 集成 | PermissionRequest 权限请求事件 | 权限请求事件与 tool_decision 事件链路分组 |
| 大型或不可解析 MCP 结果导致工具重复调用修复 | 集成 | MCP 外部工具与上下文接入 | 大型 MCP 结果处理归入 MCP 外部工具能力分组 |
| Desktop Code 子代理缺失 memory MCP Server 工具修复 | 集成 | SDK 外接 MCP 工具能力 | 子代理 MCP 工具可见性归入 SDK 外接 MCP 能力分组 |
| Chrome 已允许站点截图与页面读取重复询问修复 | 受边界约束 | allowClaudeInChromeWithManagedMcp 托管 MCP 下允许 Chrome 运行 | Chrome 站点截图/读取提示受 Chrome 与托管 MCP 权限设置约束 |
| 无 SSH Key 机器 GitHub 源插件安装 HTTPS 回退修复 | 集成 | 插件市场 marketplace.json 目录仓库 | GitHub 传输回退归入插件市场安装分组 |
| Artifact 幻灯片与设计遗漏组织设计系统修复 | 集成 | Artifact 制品发布工具 | 组织设计系统缺失修复归入 Artifact 工具分组 |
| 大量 Agent(...) 工具条目导致代理启动卡顿修复 | 集成 | 子代理编排 | 大量 Agent 条目启动卡顿归入子代理编排分组 |
| 整份 PDF 进入对话后 Claude 3 会话每回合失败修复 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | PDF 上下文导致的会话回合失败归入会话状态恢复分组 |
| 插件市场 SSH 与 HTTPS 失败错误同时展示修复 | 集成 | 插件市场 marketplace.json 目录仓库 | 市场传输错误展示归入插件市场分组 |
| 跨频道相关 Slack 线程跟随修复 | 集成 | Claude in Slack：频道/线程 @Claude 触发云会话 | 跨频道线程跟随归入 Slack 频道/线程会话分组 |
| Surface | 归类为 | 短代码块未闭合 script 标签与深层 ${} 替换导致渲染冻结修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件界面处理器异步抛错结束监督/后台会话修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件面板 localhost、@路径、大写主机与 file: 路径空白渲染修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | Mod Client 绘制失败独立隔离并触发 ui.fault | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 无高度 Mod 区域持续增长导致接口错误结束会话修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | VS Code 新建会话快捷键只作用于当前 Claude 视图修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | 归档当前会话后聊天窗口误恢复下一会话修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Channel | 归类为 | Slack 频道配置页保存错误提示区分过长指令与失去访问权限 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Channel | 归类为 | 自动创建频道设置不再提供无效移除范围选项修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | 云会话管理开关被无关安全设置加载失败连带锁定修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 短代码块未闭合 script 标签与深层 ${} 替换导致渲染冻结修复 | 集成 | 终端 CLI 形态 | 渲染冻结修复作用于终端界面与 Artifact 读者页面 |
| 插件界面处理器异步抛错结束监督/后台会话修复 | 集成 | 插件打包单元 | 异步界面处理器异常由插件打包单元承载 |
| 插件面板 localhost、@路径、大写主机与 file: 路径空白渲染修复 | 集成 | 插件打包单元 | URL 渲染问题属于插件面板显示行为 |
| Mod Client 绘制失败独立隔离并触发 ui.fault | 集成 | 插件打包单元 | Mod Client 故障隔离属于插件组件边界 |
| 无高度 Mod 区域持续增长导致接口错误结束会话修复 | 集成 | 插件打包单元 | Mod 区域布局生命周期由插件打包单元管理 |
| VS Code 新建会话快捷键只作用于当前 Claude 视图修复 | 集成 | VS Code / Cursor 扩展 | 新建会话快捷键归属 VS Code 扩展视图 |
| 归档当前会话后聊天窗口误恢复下一会话修复 | 集成 | 会话选择器 Session Picker | 归档后状态修正衔接会话选择器 |
| 归档当前会话后聊天窗口误恢复下一会话修复 | 集成 | VS Code / Cursor 扩展 | 会话归档后行为发生在 VS Code 扩展界面 |
| Slack 频道配置页保存错误提示区分过长指令与失去访问权限 | 集成 | Claude in Slack：频道/线程 @Claude 触发云会话 | 配置保存提示属于 Claude in Slack 频道管理行为 |
| 自动创建频道设置不再提供无效移除范围选项修复 | 集成 | Claude in Slack：频道/线程 @Claude 触发云会话 | 无效范围选项属于 Claude Tag 频道管理入口 |
| 云会话管理开关被无关安全设置加载失败连带锁定修复 | 集成 | 云会话设置可达范围规则 | 管理开关加载状态纳入云会话设置可达范围规则 |
| Surface | 归类为 | VS Code auth status 改动导致频繁登出的回退修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 后台任务对话框全屏时插件提示行陈旧副本修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件 Box 使用终端未知边框样式导致启动冻结或强退修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 制表符、转义与 C1 控制字符文本覆盖下方行修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | Mod 面板或带区右对齐内容与关闭标记重叠修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | Mod 带区绘制失败原因提示与相邻卡片避让修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 安全与许可边界 | 归类为 | 已撤销 claude.ai 登录返回 OAuth 令牌撤销而非通用 401 提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 压缩过程中重启的云会话丢失早期对话修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | MCP Server 协议版本切换导致工具重复调用或连接失败修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | 同步插件的 SessionStart Hook 在新云会话未运行修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | Hook 摘要与调试日志误计内部回调数量修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | 云会话与 Remote Control 文件上传超时由 30 秒放宽到 35 秒 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 会话中途添加仓库的技能、插件与 CLAUDE.md 延迟加载修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | 远端会话超 8000 像素图片发送失败改为缩放副本修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | 无头会话 MCP Server 单次拒绝调用后误报需认证修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | Windows 管道或重定向输入下交互式 Raw mode 挂起崩溃改为说明退出 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件市场被忽略或拒绝原因与处理建议的清晰提示改进 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件依赖未安装状态标注与未完成安装重试改进 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 模型与托管服务 | 归类为 | 网关拒绝 Bedrock 模型 ID 时错误信息命名不可用模型修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 代理 SDK | 归类为 | SDK 优先消息不再取消运行中的 WebFetch 或 WebSearch | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 等待中的权限提示按最早优先展示，倒计时提示仍置顶 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 模型与托管服务 | 归类为 | 标记消息后的自动模型切换保留当前 effort 级别 | 类到实例的层级归类关系，供按类查询其全部实例 |
| VS Code auth status 改动导致频繁登出的回退修复 | 集成 | VS Code / Cursor 扩展 | 认证状态问题发生在 VS Code 扩展界面 |
| VS Code auth status 改动导致频繁登出的回退修复 | 集成 | claude auth status 认证状态 JSON 查询 | 回退对象为 claude auth status 行为 |
| 后台任务对话框全屏时插件提示行陈旧副本修复 | 集成 | 插件打包单元 | 陈旧提示行属于插件界面刷新链路 |
| 后台任务对话框全屏时插件提示行陈旧副本修复 | 集成 | TaskOutput 后台任务输出工具 | 后台任务对话框对应后台任务输出视图 |
| 插件 Box 使用终端未知边框样式导致启动冻结或强退修复 | 集成 | 插件打包单元 | Box 边框兼容属于插件终端渲染 |
| 制表符、转义与 C1 控制字符文本覆盖下方行修复 | 集成 | 终端 CLI 形态 | 文本控制字符布局发生在终端显示层 |
| Mod 面板或带区右对齐内容与关闭标记重叠修复 | 集成 | 插件打包单元 | Mod pane/band 布局属于插件界面组件 |
| Mod 带区绘制失败原因提示与相邻卡片避让修复 | 集成 | Mod Client 绘制失败独立隔离并触发 ui.fault | 带区失败提示延续 Mod Client 故障隔离语义 |
| 已撤销 claude.ai 登录返回 OAuth 令牌撤销而非通用 401 提示 | 受边界约束 | 网络与外部服务边界 | 认证失败诊断受网络与身份校验边界约束 |
| 已撤销 claude.ai 登录返回 OAuth 令牌撤销而非通用 401 提示 | 集成 | claude auth status 认证状态 JSON 查询 | 错误状态与认证状态命令输出相关 |
| 压缩过程中重启的云会话丢失早期对话修复 | 集成 | 上下文压缩 Compact | 历史丢失发生在压缩重启衔接过程 |
| 压缩过程中重启的云会话丢失早期对话修复 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | 修复后恢复状态需要保留早期对话 |
| MCP Server 协议版本切换导致工具重复调用或连接失败修复 | 集成 | MCP SDK 代际与协议协商变量 MCP_SDK_GENERATION / MCP_PROTOCOL_NEGOTIATION | 问题源于 MCP SDK/协议版本协商 |
| MCP Server 协议版本切换导致工具重复调用或连接失败修复 | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 重复调用或失败后状态由 MCP 连接状态管理 |
| 同步插件的 SessionStart Hook 在新云会话未运行修复 | 集成 | SessionStart / Setup | 遗漏事件为 SessionStart Hook |
| 同步插件的 SessionStart Hook 在新云会话未运行修复 | 集成 | syncClaudeAiPlugins 插件同步例外键 | Hook 来自同步到会话的插件 |
| Hook 摘要与调试日志误计内部回调数量修复 | 集成 | Hook 事件节奏：每会话级（SessionStart / SessionEnd） | 计数摘要属于会话级 Hook 统计 |
| 云会话与 Remote Control 文件上传超时由 30 秒放宽到 35 秒 | 集成 | SendUserFile 文件送达工具 | 超时对象为文件送达工具 |
| 云会话与 Remote Control 文件上传超时由 30 秒放宽到 35 秒 | 集成 | Remote Control 跨设备会话遥控 | 传输场景覆盖 Remote Control 会话 |
| 会话中途添加仓库的技能、插件与 CLAUDE.md 延迟加载修复 | 集成 | SDK 技能/命令/记忆自动加载 | 技能、插件与指令文件装载属于 SDK 会话上下文能力 |
| 会话中途添加仓库的技能、插件与 CLAUDE.md 延迟加载修复 | 集成 | 本地 transcript 会话记录 | 仓库上下文在会话中途加入并进入 transcript 衔接 |
| 远端会话超 8000 像素图片发送失败改为缩放副本修复 | 集成 | SendUserFile 文件送达工具 | 图片附件通过文件送达工具进入远端会话 |
| 无头会话 MCP Server 单次拒绝调用后误报需认证修复 | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 误报认证状态属于 MCP 连接状态分类 |
| 无头会话 MCP Server 单次拒绝调用后误报需认证修复 | 集成 | MCP Server 注册作用域（local/project/user）与配置文件 | 服务器状态判定受注册作用域与配置约束 |
| Windows 管道或重定向输入下交互式 Raw mode 挂起崩溃改为说明退出 | 集成 | 终端 CLI 形态 | Raw mode 与管道输入属于终端 CLI 形态 |
| Windows 管道或重定向输入下交互式 Raw mode 挂起崩溃改为说明退出 | 集成 | CLI 管道非交互批处理（-p 输入流串联） | 管道/重定向非交互用法对应 CLI 批处理工作流 |
| 插件市场被忽略或拒绝原因与处理建议的清晰提示改进 | 集成 | 插件市场 marketplace.json 目录仓库 | 错误提示对象为插件市场目录仓库 |
| 插件依赖未安装状态标注与未完成安装重试改进 | 集成 | 插件安装来源限制：拒绝 git/文件夹 npm 源，依赖仅取 registry 包 | 依赖安装仍受注册表来源限制规则约束 |
| 插件依赖未安装状态标注与未完成安装重试改进 | 集成 | 插件市场 marketplace.json 目录仓库 | 依赖状态展示与插件市场安装流程衔接 |
| 网关拒绝 Bedrock 模型 ID 时错误信息命名不可用模型修复 | 集成 | Claude Model / Managed Model Channel | 模型错误经托管模型服务网关返回 |
| 网关拒绝 Bedrock 模型 ID 时错误信息命名不可用模型修复 | 集成 | Mantle 上游提供商（Amazon Bedrock Mantle 端点） | Bedrock/Mantle 上游模型可用性诊断相关 |
| SDK 优先消息不再取消运行中的 WebFetch 或 WebSearch | 集成 | SDK 会话持久与恢复能力 | 消息优先级与后台任务衔接属于 SDK 会话能力 |
| SDK 优先消息不再取消运行中的 WebFetch 或 WebSearch | 集成 | WebFetch 网页内容抓取工具 | 运行中的 WebFetch 保持后台加载 |
| SDK 优先消息不再取消运行中的 WebFetch 或 WebSearch | 集成 | WebSearch 网络搜索工具 | 运行中的 WebSearch 保持后台加载 |
| 等待中的权限提示按最早优先展示，倒计时提示仍置顶 | 集成 | Ask 权限规则（每次确认） | 排队提示对应 ask 权限规则请求 |
| 标记消息后的自动模型切换保留当前 effort 级别 | 集成 | modelSettings 分模型设置（与 effortLevel 联合解析） | effort 偏好由模型设置条目保存 |
| 标记消息后的自动模型切换保留当前 effort 级别 | 集成 | maxEffortLevel 设置限制努力级别上限 | 保留档位与 effort level 上限规则衔接 |
| 核心能力 | 归类为 | CLAUDE_CODE_SUBAGENT_MODEL_FORCE 强制统一子代理模型 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS 关闭内置 Explore/Plan 代理 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | --append-subagent-system-prompt-file 子代理系统提示文件入口 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | 子代理工具池两层过滤与 fork 豁免 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 子代理 permissionMode 随主会话模式继承与覆盖规则 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | CLAUDE_CODE_DISABLE_BACKGROUND_TASKS 关闭后台任务等待开关 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 核心能力 | 归类为 | Agent name 参数与可寻址子代理/队友名称 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | Mod ui.render 行抛错时引擎回退绘制自有行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | plugin validate 不再误判官方市场插件并列出干净 plugin.json | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件失败组件展示携带的失败原因而非空 Error | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | Mod Client 区域单次绘制抛错后不再整会话持续失败 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | 云端/遥控会话附件超过 16 个时不再只送达首批 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Channel | 归类为 | macOS 空闲睡眠期间 Remote Control 会话不再中途停止 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 安全与许可边界 | 归类为 | 跳过鉴权可用性检查保持自定义 Authorization 头部一致 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 代理回复排队送达与运行中斜杠命令延后执行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 恢复崩溃会话时并行工具调用后的回合记录不再丢失 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | 工具或钩子返回非文本对象不再触发 API 400 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 超大历史云会话在 transcript 加载期间容器停止后仍可唤醒 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 模型与托管服务 | 归类为 | 回退模型无法快速运行时采用标准速度并给出一次性提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 协议/标准 | 归类为 | 发现缓存开启时重新授权后不再重复提示 MCP 需要认证 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 代理 SDK | 归类为 | 子代理回交消息优先显示代理名称而非原始 task id | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Workflow 子代理连接停滞时不再从原始提示重启 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 协议/标准 | 归类为 | MCP 旧握手断连后工具列表延迟恢复修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | --bare 最小会话语义：仅命令行 MCP、无后台任务与系统提醒 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_SUBAGENT_MODEL_FORCE 强制统一子代理模型 | 集成 | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 强制模型选择纳入子代理上下文配置 |
| CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS 关闭内置 Explore/Plan 代理 | 集成 | Explore 只读探索子代理 | 开关直接影响内置 Explore 代理是否注册 |
| CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS 关闭内置 Explore/Plan 代理 | 集成 | Plan 计划研究子代理 | 开关同时影响内置 Plan 代理是否注册 |
| --append-subagent-system-prompt-file 子代理系统提示文件入口 | 集成 | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 追加提示文件进入子代理启动上下文 |
| 子代理工具池两层过滤与 fork 豁免 | 委派 | Agent 子代理派生工具 | Agent 工具派生子代理时应用工具池过滤 |
| 子代理工具池两层过滤与 fork 豁免 | 集成 | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 工具池范围与子代理上下文加载规则衔接 |
| 子代理 permissionMode 随主会话模式继承与覆盖规则 | 集成 | 计划模式 Plan | 计划模式主会话下的子代理权限继承规则 |
| CLAUDE_CODE_DISABLE_BACKGROUND_TASKS 关闭后台任务等待开关 | 集成 | Fork 模式与子代理等待开关 | 后台任务开关与 fork/等待模式相互衔接 |
| Agent name 参数与可寻址子代理/队友名称 | 通信 | SendMessage 跨代理/会话消息 | 可寻址名称供后续消息发送与恢复使用 |
| Mod ui.render 行抛错时引擎回退绘制自有行 | 集成 | Claude Mods 插件深度行为修改机制 | 渲染失败隔离属于 Mods 行为修改机制 |
| plugin validate 不再误判官方市场插件并列出干净 plugin.json | 集成 | 插件清单 .claude-plugin/plugin.json | 校验行为围绕 plugin.json 清单展开 |
| 插件失败组件展示携带的失败原因而非空 Error | 集成 | 插件打包单元 | 失败提示由插件打包单元的界面组件展示 |
| Mod Client 区域单次绘制抛错后不再整会话持续失败 | 集成 | Claude Mods 插件深度行为修改机制 | Client 区域恢复归属于 Mods 故障隔离范围 |
| 云端/遥控会话附件超过 16 个时不再只送达首批 | 集成 | SendUserFile 文件送达工具 | 附件送达行为对应 SendUserFile 文件送达工具 |
| macOS 空闲睡眠期间 Remote Control 会话不再中途停止 | 经由协议连通 | Remote Control 跨设备会话遥控 | 电源状态修复作用于 Remote Control 遥控通道 |
| 跳过鉴权可用性检查保持自定义 Authorization 头部一致 | 受边界约束 | 网络与外部服务边界 | 外部提供商请求头部一致性受网络与鉴权边界约束 |
| 代理回复排队送达与运行中斜杠命令延后执行 | 通信 | SendMessage 跨代理/会话消息 | 排队消息通过跨代理消息通道送达 |
| 代理回复排队送达与运行中斜杠命令延后执行 | 集成 | 本地 transcript 会话记录 | 命令与回复顺序进入会话记录衔接流程 |
| 恢复崩溃会话时并行工具调用后的回合记录不再丢失 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | 并行工具调用历史纳入恢复状态还原 |
| 工具或钩子返回非文本对象不再触发 API 400 | 集成 | PostToolUseFailure 工具失败事件 | 非文本结果处理与 PostToolUse 失败/结果事件链路相关 |
| 超大历史云会话在 transcript 加载期间容器停止后仍可唤醒 | 集成 | Transcript 存储位置与保留配置 | 超大历史唤醒依赖 transcript 加载与保留状态 |
| 回退模型无法快速运行时采用标准速度并给出一次性提示 | 集成 | fallbackModel 有序回退模型链 | 回退速度规则作用于 fallbackModel 有序模型链 |
| 发现缓存开启时重新授权后不再重复提示 MCP 需要认证 | 集成 | MCP 服务器发现缓存（cached 状态） | 重复认证提醒由 MCP 发现缓存状态触发 |
| 子代理回交消息优先显示代理名称而非原始 task id | 集成 | SubagentHandback 子代理结果回交工具 | 标签修复作用于 SubagentHandback 结果回交工具 |
| Workflow 子代理连接停滞时不再从原始提示重启 | 集成 | Workflow 动态工作流工具 | 停滞恢复属于 Workflow 动态工作流工具调度 |
| MCP 旧握手断连后工具列表延迟恢复修复 | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 握手恢复后同步刷新 MCP 连接状态与工具枚举 |
| --bare 最小会话语义：仅命令行 MCP、无后台任务与系统提醒 | 集成 | CLI 子进程调用模式（-p / JSON 输出） | 最小会话语义与 CLI 子进程/非交互调用模式衔接 |
| Session | 归类为 | 恢复会话时活跃目标（goal）及其状态基线还原 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 恢复会话时活跃目标（goal）及其状态基线还原 | 集成 | 会话恢复 Resume/Continue | 活跃目标随 --continue/--resume 恢复链路还原 |
| 恢复会话时活跃目标（goal）及其状态基线还原 | 集成 | /goal 目标条件检查（独立模型逐轮校验完成条件） | 恢复后的目标继续受 goal 条件检查机制约束 |
| Session | 归类为 | 恢复时还原未到期会话定时任务；后台 Bash/Monitor 任务不还原 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 恢复时还原未到期会话定时任务；后台 Bash/Monitor 任务不还原 | 集成 | 会话恢复 Resume/Continue | 定时任务恢复属于会话恢复状态还原的一部分 |
| 恢复时还原未到期会话定时任务；后台 Bash/Monitor 任务不还原 | 集成 | CLI 会话内 /loop 轮询 | 会话内 /loop 等会话级定时任务纳入可恢复范围 |
| 恢复时还原未到期会话定时任务；后台 Bash/Monitor 任务不还原 | 集成 | Monitor 后台监控工具 | 后台 Monitor 任务被明确列为恢复后不还原的对象 |
| Session | 归类为 | 恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型） | 类到实例的层级归类关系，供按类查询其全部实例 |
| 恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型） | 集成 | 会话恢复 Resume/Continue | 未还原标志需要在恢复命令中显式补齐 |
| 恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型） | 集成 | --plugin-dir 目录/zip 本地插件加载 | --plugin-dir 插件目录配置不随普通恢复路径自动还原 |
| 恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型） | 集成 | --add-dir 附加工作目录授权 | --add-dir 附加工作目录需要重新授权传入 |
| 恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型） | 集成 | 命令行 --settings 会话级覆盖 | --settings 会话级覆盖配置不会随历史会话自动恢复 |
| 恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型） | 集成 | fallbackModel 有序回退模型链 | --fallback-model 回退模型链需要在恢复命令中重新指定 |
| Session | 归类为 | 会话选择器工作树、全项目范围展开与分支过滤快捷键 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 会话选择器工作树、全项目范围展开与分支过滤快捷键 | 集成 | 会话选择器 Session Picker | 范围展开与过滤作用于交互式会话选择器 |
| 会话选择器工作树、全项目范围展开与分支过滤快捷键 | 集成 | 会话分支 Branch / Fork | 分支会话作为独立条目出现在选择器分组中 |
| 会话选择器工作树、全项目范围展开与分支过滤快捷键 | 集成 | 本地 transcript 会话记录 | 选择器范围依据本地 transcript 存储位置解析会话条目 |
| Session | 归类为 | 会话分支继承：进程内授权随分支；独立进程不继承；后台任务与 Remote Control 跟随分支 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 会话分支继承：进程内授权随分支；独立进程不继承；后台任务与 Remote Control 跟随分支 | 集成 | 会话分支 Branch / Fork | 分支继承规则描述 /branch 与 --fork-session 的状态差异 |
| 会话分支继承：进程内授权随分支；独立进程不继承；后台任务与 Remote Control 跟随分支 | 集成 | 永久审批规则落盘位置与有效期 | 进程内会话授权与独立进程审批边界构成继承差异 |
| 会话分支继承：进程内授权随分支；独立进程不继承；后台任务与 Remote Control 跟随分支 | 集成 | Remote Control 跨设备会话遥控 | Remote Control 连接随分支切换到新会话 |
| 会话分支继承：进程内授权随分支；独立进程不继承；后台任务与 Remote Control 跟随分支 | 集成 | Monitor 后台监控工具 | 后台 Bash/Monitor 任务继续运行并把输出交给分支会话 |
| Session | 归类为 | 同一会话并发恢复共写 transcript；需 --fork-session 保留两份对话 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 同一会话并发恢复共写 transcript；需 --fork-session 保留两份对话 | 集成 | 会话分支 Branch / Fork | --fork-session 通过独立分支会话避免共写同一记录 |
| 同一会话并发恢复共写 transcript；需 --fork-session 保留两份对话 | 集成 | 本地 transcript 会话记录 | 并发恢复风险直接体现为 transcript 消息缺失 |
| 同一会话并发恢复共写 transcript；需 --fork-session 保留两份对话 | 集成 | 会话恢复 Resume/Continue | 防护规则适用于 --continue/--resume 的并发恢复场景 |
| 核心能力 | 归类为 | CLAUDE_CODE_PROJECT_DIR_NAME 配置目录内项目会话与记忆分目录名 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_PROJECT_DIR_NAME 配置目录内项目会话与记忆分目录名 | 集成 | CLAUDE_CONFIG_DIR 自定义配置目录 | 项目目录名依附于自定义 CLAUDE_CONFIG_DIR 存储布局 |
| CLAUDE_CODE_PROJECT_DIR_NAME 配置目录内项目会话与记忆分目录名 | 集成 | ~/.claude.json 客户端自持状态文件（账号/MCP/项目信任/全局配置键） | 分目录影响会话历史、记忆与客户端自持状态文件的落盘位置 |
| HookEvent | 归类为 | Notification 事件 matcher 通知类型枚举 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Notification 事件 matcher 通知类型枚举 | 集成 | capability-derived | 类型枚举服务于 Notification 事件匹配 |
| Notification 事件 matcher 通知类型枚举 | 集成 | Hook matcher 按事件类型匹配不同字段 | 各事件 matcher 匹配字段规则适用于通知类型过滤 |
| HookEvent | 归类为 | Hook 事件与处理器类型支持矩阵（command/http/mcp_tool/prompt/agent） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Hook 事件与处理器类型支持矩阵（command/http/mcp_tool/prompt/agent） | 集成 | Hook 处理器类型：命令 / HTTP 端点 / MCP 工具 / 提示 / 代理 | 矩阵按已有命令/HTTP/MCP/prompt/代理处理器形态展开 |
| Hook 事件与处理器类型支持矩阵（command/http/mcp_tool/prompt/agent） | 集成 | PreToolUse | 工具调用前事件是支持五类处理器的代表事件 |
| Hook 事件与处理器类型支持矩阵（command/http/mcp_tool/prompt/agent） | 集成 | SessionStart / Setup | 会话级事件与工具回合事件的处理器支持范围需要区分 |
| HookEvent | 归类为 | Setup 生命周期事件与 init/maintenance 启动标志匹配 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Setup 生命周期事件与 init/maintenance 启动标志匹配 | 集成 | SessionStart / Setup | Setup 与会话启动类生命周期事件同属启动阶段钩子 |
| Setup 生命周期事件与 init/maintenance 启动标志匹配 | 集成 | --maintenance 启动前维护 Hooks 运行 | maintenance 启动标志参与 Setup 事件匹配 |
| Setup 生命周期事件与 init/maintenance 启动标志匹配 | 集成 | capability-derived | 一次性准备动作与配置变更钩子职责分离 |
| 核心能力 | 归类为 | Hook 文件路径在 Windows 反斜杠与 POSIX 分隔符之间的归一化 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Hook 文件路径在 Windows 反斜杠与 POSIX 分隔符之间的归一化 | 集成 | PreToolUse | 路径归一化发生在工具调用前的 Hook 输入比较阶段 |
| Hook 文件路径在 Windows 反斜杠与 POSIX 分隔符之间的归一化 | 受边界约束 | 权限与沙箱边界 | 路径匹配规则属于权限与沙箱边界的一部分 |
| Hook 文件路径在 Windows 反斜杠与 POSIX 分隔符之间的归一化 | 集成 | 符号链接请求路径与解析目标匹配规则 | 符号链接解析路径同样要求避免分隔符写法造成误匹配 |
| HookEvent | 归类为 | PreToolUse 旧版 decision/reason 字段与 hookSpecificOutput 决策格式兼容 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PreToolUse 旧版 decision/reason 字段与 hookSpecificOutput 决策格式兼容 | 集成 | Hook 决策优先级 deny > defer > ask > allow | 决策格式兼容不改变 deny/defer/ask/allow 的优先级顺序 |
| PreToolUse 旧版 decision/reason 字段与 hookSpecificOutput 决策格式兼容 | 集成 | PreToolUse | 旧版与新版字段过渡规则作用于 PreToolUse 事件 |
| HookEvent | 归类为 | SubagentStop 的 background_tasks 与 session_crons 按父会话作用域传入 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SubagentStop 的 background_tasks 与 session_crons 按父会话作用域传入 | 集成 | SubagentStop 输入字段（agent_id/agent_type/transcript/last message） | 父会话任务数组是 SubagentStop 输入字段补充 |
| SubagentStop 的 background_tasks 与 session_crons 按父会话作用域传入 | 集成 | capability-derived | 数组作用域规则约束子代理停止钩子读取的任务上下文 |
| SubagentStop 的 background_tasks 与 session_crons 按父会话作用域传入 | 集成 | TaskList 任务清单列表工具 | 任务清单条目与 background_tasks 概念相关联 |
| SubagentStop 的 background_tasks 与 session_crons 按父会话作用域传入 | 集成 | CLI 会话内 /loop 轮询 | session_crons 与会话内定时任务作用域一致 |
| HookEvent | 归类为 | 内置 web-fetch 子代理 SubagentStop 钩子仅托管设置生效 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 内置 web-fetch 子代理 SubagentStop 钩子仅托管设置生效 | 集成 | capability-derived | 作用域规则限定内置 web-fetch 子代理停止钩子来源 |
| 内置 web-fetch 子代理 SubagentStop 钩子仅托管设置生效 | 集成 | WebFetch 网页内容抓取工具 | 替代观测路径为 PostToolUse 匹配 WebFetch 工具 |
| 内置 web-fetch 子代理 SubagentStop 钩子仅托管设置生效 | 集成 | 托管设置来源：managed-settings.json / MDM / 服务端控制台 / 宿主 SDK | 托管设置来源是该子代理 SubagentStop 钩子的唯一生效范围 |
| 子代理 autoCompactWindow 前置字段（100k–1M tokens） | 集成 | 子代理定义（prompt/frontmatter 字段集） | 压缩窗口字段属于子代理定义前置配置 |
| 子代理 autoCompactWindow 前置字段（100k–1M tokens） | 集成 | 上下文压缩 Compact | 字段作用于子代理运行时自动压缩机制 |
| 子代理 prompt / initialPrompt 定义输入字段 | 集成 | 子代理定义（prompt/frontmatter 字段集） | prompt/initialPrompt 是代理定义的输入字段 |
| 子代理 prompt / initialPrompt 定义输入字段 | 集成 | CLI 子进程调用模式（-p / JSON 输出） | CLI JSON 定义与空 prompt 语义用于非交互代理配置 |
| 子代理 description 合并超 15k tokens 启动警告 | 集成 | 子代理定义（prompt/frontmatter 字段集） | 警告依据子代理 description 字段计算 |
| 子代理 description 合并超 15k tokens 启动警告 | 集成 | 子代理编排 | description 预算约束主代理拆分与子代理编排 |
| WebFetch 请求头：Claude-User UA 与 Markdown Accept | 集成 | WebFetch 网页内容抓取工具 | 请求头行为隶属于 WebFetch 工具 |
| WebFetch 请求头：Claude-User UA 与 Markdown Accept | 受边界约束 | 网络与外部服务边界 | 外部 HTTP 请求边界只记录公开头语义，不记录内部凭证 |
| WebSearch 单次八次检索与 allowed/blocked 域名范围 | 集成 | WebSearch 网络搜索工具 | 域名清单与检索次数限制隶属于 WebSearch 工具 |
| WebSearch 单次八次检索与 allowed/blocked 域名范围 | 集成 | MCP 外部工具与上下文接入 | 更换搜索提供商的替代路径是外接 MCP 搜索工具 |
| --agents 非交互 JSON 文件路径与空 prompt 定义 | 集成 | 子代理作用域：用户/项目/托管/插件/CLI 临时 | CLI 临时定义对应不落盘的会话级子代理作用域 |
| --agents 非交互 JSON 文件路径与空 prompt 定义 | 集成 | 子代理定义（prompt/frontmatter 字段集） | JSON 文件承载与内联定义相同的代理字段结构 |
| --agents 非交互 JSON 文件路径与空 prompt 定义 | 集成 | CLI 子进程调用模式（-p / JSON 输出） | 文件路径形式仅在非交互 CLI 运行方式下接受 |
| 插件子代理忽略 hooks / mcpServers / permissionMode | 集成 | 插件打包单元 | 受限字段规则属于插件打包与加载边界 |
| 插件子代理忽略 hooks / mcpServers / permissionMode | 集成 | 子代理作用域：用户/项目/托管/插件/CLI 临时 | 规则限定插件来源子代理与其他用户/项目代理作用域 |
| 插件子代理忽略 hooks / mcpServers / permissionMode | 集成 | 子代理定义（prompt/frontmatter 字段集） | 被忽略字段与允许配置的代理定义字段形成边界 |
| Capability | 归类为 | 网络共享目录需先映射为本地路径：Windows 盘符或 macOS/Linux 挂载点 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 设置重载时机：直接编辑触发 ConfigChange；托管策略按计划到达；部分键启动时只读一次 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | WebFetch 裸规则与 domain 规则区别：domain 规则同时写入沙箱域名清单 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 设置错误分级：Settings Error 阻断/可修复；Warning 跳过单项；托管非法项回退更严格值 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 网络共享目录需先映射为本地路径：Windows 盘符或 macOS/Linux 挂载点 | 集成 | 附加工作目录权限范围 | 网络共享映射后纳入附加工作目录授权范围 |
| 网络共享目录需先映射为本地路径：Windows 盘符或 macOS/Linux 挂载点 | 集成 | --add-dir 附加工作目录授权 | 本地挂载路径通过 --add-dir 传入会话 |
| 设置重载时机：直接编辑触发 ConfigChange；托管策略按计划到达；部分键启动时只读一次 | 集成 | capability-derived | 直接设置文件编辑触发 ConfigChange Hook |
| 设置重载时机：直接编辑触发 ConfigChange；托管策略按计划到达；部分键启动时只读一次 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 托管 MDM/控制台策略不走文件编辑 Hook，按计划到达会话 |
| 设置重载时机：直接编辑触发 ConfigChange；托管策略按计划到达；部分键启动时只读一次 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 重载时机位于优先级栈之下的运行态生效规则 |
| WebFetch 裸规则与 domain 规则区别：domain 规则同时写入沙箱域名清单 | 集成 | WebFetch 网页内容抓取工具 | 规则作用于 WebFetch 工具及其主机访问边界 |
| WebFetch 裸规则与 domain 规则区别：domain 规则同时写入沙箱域名清单 | 受边界约束 | Deny 权限规则（阻止调用） | domain 拒绝规则同时限制工具调用与沙箱主机清单 |
| 设置错误分级：Settings Error 阻断/可修复；Warning 跳过单项；托管非法项回退更严格值 | 集成 | 设置文件严格 JSON 语法与 Settings Error 报告 | 严格 JSON 语法错误与单项 Warning 都是设置校验产物 |
| 设置错误分级：Settings Error 阻断/可修复；Warning 跳过单项；托管非法项回退更严格值 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 托管非法条目回退严格默认值，不能被用户低层级配置放宽 |
| Capability | 归类为 | claude agents 回复排队到达；回合运行中除 /stop 外斜杠命令延迟到回合结束执行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件 npm 源安装：npm pack --ignore-scripts 抓取并校验完整性，安装脚本不执行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | /code-review 为无定制调参模型使用精简内联评审提示，不再派生多个评审子代理 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | MCP 工具返回图片保存为文件，供 Bash/Read 打开 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 无头模式 MCP 远程服务器瞬时首连失败可重试，不必等待最慢服务器完成连接 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | stream-json 首轮不再等待尚未连接的延迟加载 MCP；工具在后续回合到达 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Monitor 最终输出与退出码合并为一条通知，节省模型回合 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 删除含子模块检出的代理 worktree 前执行安全检查 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 本地会话监听 Artifact 外部重发布不再自动开启新回合，改由后续 Artifact 工具结果获知 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Skill | 归类为 | 提交前运行名为 verify 的项目/用户技能；纯文档或纯测试提交除外 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 后台 Workflow 状态行展示名称、进度条、宽屏代理数、耗时、token 与大工作流警告 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | managed-mcp.json 不可读或解析失败时保留 MCP 独占控制并在启动时告警 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | API 请求重试预算按整个模型调用共享；流式与非流式兜底、中途断连不再另起预算 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 含 __SYSTEM_PROMPT_DYNAMIC_BOUNDARY__ 的 --system-prompt：分隔线上方文本全局缓存 | 类到实例的层级归类关系，供按类查询其全部实例 |
| claude agents 回复排队到达；回合运行中除 /stop 外斜杠命令延迟到回合结束执行 | 集成 | claude agents 代理视图（后台会话监控与派发） | 排队回复与延迟命令作用于 agents 代理视图 |
| claude agents 回复排队到达；回合运行中除 /stop 外斜杠命令延迟到回合结束执行 | 集成 | 子代理编排 | 后台子代理会话通过代理视图接收排队回复 |
| 插件 npm 源安装：npm pack --ignore-scripts 抓取并校验完整性，安装脚本不执行 | 集成 | 插件安装来源限制：拒绝 git/文件夹 npm 源，依赖仅取 registry 包 | 安装脚本隔离与 registry-only 来源限制同属插件安装安全规则 |
| 插件 npm 源安装：npm pack --ignore-scripts 抓取并校验完整性，安装脚本不执行 | 捆绑 | 插件打包单元 | 校验后的插件包随插件打包单元分发 |
| /code-review 为无定制调参模型使用精简内联评审提示，不再派生多个评审子代理 | 集成 | /code-review 独立子代理评审（未见对话历史） | 内联提示模式替代或补充独立评审子代理路径 |
| /code-review 为无定制调参模型使用精简内联评审提示，不再派生多个评审子代理 | 集成 | /code-review --max-findings 发现条数上限参数 | 评审提示精简后仍受发现条数上限参数约束 |
| MCP 工具返回图片保存为文件，供 Bash/Read 打开 | 集成 | MCP 资源与工具调用 | 图片结果来自 MCP 工具/资源返回通道 |
| MCP 工具返回图片保存为文件，供 Bash/Read 打开 | 集成 | Read 文件读取工具 | 落盘图片可由 Read 文件读取工具打开 |
| 无头模式 MCP 远程服务器瞬时首连失败可重试，不必等待最慢服务器完成连接 | 经由协议连通 | MCP HTTP / SSE / WebSocket 远程传输 | 瞬时重试作用于远程 HTTP/SSE/WebSocket MCP 传输 |
| 无头模式 MCP 远程服务器瞬时首连失败可重试，不必等待最慢服务器完成连接 | 集成 | CLAUDE_CODE_MCP_STARTUP_WAIT_MS 首轮 MCP 等待上限 | 重试语义与启动阶段 MCP 等待上限共同约束首回合连接行为 |
| stream-json 首轮不再等待尚未连接的延迟加载 MCP；工具在后续回合到达 | 集成 | 脚本结构化会话接口 -p JSON / stream-json | 延迟 MCP 工具到达行为发生在 stream-json 结构化会话接口中 |
| stream-json 首轮不再等待尚未连接的延迟加载 MCP；工具在后续回合到达 | 集成 | MCP alwaysLoad:false 服务器首回合不阻塞等待 | 延迟加载服务器对应 alwaysLoad:false 的首回合非阻塞模式 |
| Monitor 最终输出与退出码合并为一条通知，节省模型回合 | 集成 | Monitor 后台监控工具 | 合并通知由 Monitor 后台监控工具产生 |
| 删除含子模块检出的代理 worktree 前执行安全检查 | 集成 | EnterWorktree 进入 Git Worktree 工具 | 安全检查围绕代理进入和移除的 Git worktree 执行 |
| 删除含子模块检出的代理 worktree 前执行安全检查 | 集成 | 子代理编排 | 受检查的 worktree 属于子代理隔离运行环境 |
| 本地会话监听 Artifact 外部重发布不再自动开启新回合，改由后续 Artifact 工具结果获知 | 集成 | Artifact 制品发布工具 | 监听对象是 Artifact 工具发布的制品 |
| 本地会话监听 Artifact 外部重发布不再自动开启新回合，改由后续 Artifact 工具结果获知 | 集成 | Artifact 同时可监听发布数量上限（5 → 10） | 不自动开回合的行为与同时监听数量上限同属 Artifact 监听规则 |
| 提交前运行名为 verify 的项目/用户技能；纯文档或纯测试提交除外 | 集成 | Git 分支、提交与 PR 协作 | verify 技能挂载到提交前的 Git 工作流环节 |
| 后台 Workflow 状态行展示名称、进度条、宽屏代理数、耗时、token 与大工作流警告 | 集成 | Workflow 动态工作流工具 | 状态行展示的数据来自 Workflow 动态工作流工具 |
| managed-mcp.json 不可读或解析失败时保留 MCP 独占控制并在启动时告警 | 集成 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | 解析失败兜底是托管 MCP 配置策略的启动期边界规则 |
| API 请求重试预算按整个模型调用共享；流式与非流式兜底、中途断连不再另起预算 | 集成 | CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES 超时重发上限 | 共享重试预算与既有非流式超时重试上限配置相互约束 |
| 含 __SYSTEM_PROMPT_DYNAMIC_BOUNDARY__ 的 --system-prompt：分隔线上方文本全局缓存 | 集成 | --system-prompt / --system-prompt-file / --system-prompt-snapshot | 动态边界缓存规则作用于 --system-prompt 系列命令行提示入口 |
| Linux 包管理器安装渠道（apt / dnf / apk 签名仓库） | 依赖 | 原生安装脚本（install.sh / install.ps1 / install.cmd） | Linux 包仓库渠道落地同一 CLI 二进制制品，包管理器负责仓库签名与系统升级流程。 |
| Linux 包管理器安装渠道（apt / dnf / apk 签名仓库） | 捆绑 | Terminal CLI 终端命令行形态 | 包安装完成后提供终端运行的 claude CLI。 |
| Code Review 托管自动 PR 评审服务（无需维护工作流文件） | 集成 | anthropics/claude-code-action | 同属 GitHub 评审链路：Action 在自有 runner 按工作流触发；Code Review 是托管服务，无需编写或维护工作流文件。 |
| Code Review 托管自动 PR 评审服务（无需维护工作流文件） | 集成 | 工作流：变更总结与 PR 创建 | 评审结果挂在对应 PR 的行内评论、摘要评论与 check run 上。 |
| Code Review 评审深度等级（Quick / Standard / Deep） | 集成 | Code Review 托管自动 PR 评审服务（无需维护工作流文件） | 深度等级控制托管评审的彻底度、耗时与成本。 |
| REVIEW.md 代码评审指导文件 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | REVIEW.md 与 CLAUDE.md 共同提供仓库级指导；REVIEW.md 只作用于 Code Review 评审关注点。 |
| RepositoryArtifact | 归类为 | Linux 包管理器安装渠道（apt / dnf / apk 签名仓库） | 类到实例的层级归类关系，供按类查询其全部实例 |
| CIIntegration | 归类为 | Code Review 托管自动 PR 评审服务（无需维护工作流文件） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Code Review 评审深度等级（Quick / Standard / Deep） | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryFile | 归类为 | REVIEW.md 代码评审指导文件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | __proto__ 命名 MCP 工具：组织级每工具权限上限不再被静默丢弃 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 集成 | 插件打包单元 | Mod 作为插件打包单元内的钩子模块组件加载 |
| Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 集成 | You should know 内置监督侧代理 | You should know 是内置 Mod 形态的监督侧代理示例 |
| __proto__ 命名 MCP 工具：组织级每工具权限上限不再被静默丢弃 | 受边界约束 | 权限与沙箱边界 | 权限上限保持属于组织托管权限与沙箱边界 |
| __proto__ 命名 MCP 工具：组织级每工具权限上限不再被静默丢弃 | 集成 | MCP 工具规则命名：mcp__server__tool 与通配符 | 修复对象是 MCP 工具命名规则对应的权限规则边界 |
| __proto__ 命名 MCP 工具：组织级每工具权限上限不再被静默丢弃 | 经由协议连通 | Model Context Protocol (MCP) | __proto__ 工具经由 MCP 协议暴露给会话 |
| AgentSDK | 归类为 | `claude mcp serve` Agent 工具子代理注册表修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Agents 视图 `n:<text>` 筛选与回车最佳匹配会话 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 屏幕阅读器权限规则选择与播报保留 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | `--bare` 会话 `/login` 凭证适用范围提示修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| `claude mcp serve` Agent 工具子代理注册表修复 | 经由协议连通 | Model Context Protocol (MCP) | MCP serve 通道暴露 Agent 工具与子代理注册表 |
| `claude mcp serve` Agent 工具子代理注册表修复 | 委派 | SDK 子代理派生能力 | Agent 工具向子代理派生能力提交专项任务 |
| Agents 视图 `n:<text>` 筛选与回车最佳匹配会话 | 集成 | claude agents 代理视图（后台会话监控与派发） | 筛选规则作用于后台代理视图的会话名称与任务 |
| Agents 视图 `n:<text>` 筛选与回车最佳匹配会话 | 暴露能力 | Terminal CLI 终端命令行形态 | 终端 CLI 视图提供筛选与会话跳转交互 |
| 屏幕阅读器权限规则选择与播报保留 | 集成 | SDK 权限控制能力 | 无障碍播报伴随权限规则选择流程 |
| 屏幕阅读器权限规则选择与播报保留 | 受边界约束 | 权限与沙箱边界 | 权限规则选择不改变工作区与工具调用的沙箱边界 |
| `--bare` 会话 `/login` 凭证适用范围提示修复 | 集成 | claude auth login 登录命令（--email/--sso/--console） | 凭证提示作用于 `/login` 登录命令流程 |
| `--bare` 会话 `/login` 凭证适用范围提示修复 | 暴露能力 | Terminal CLI 终端命令行形态 | 非交互 bare 终端会话展示适用凭证提示 |
| Capability | 归类为 | 堆叠权限请求的 “2 of 5” 数量提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 全屏列表 “N more” 行鼠标跳转与悬停按压状态 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | GCP/AWS 刷新凭证过期时避免重复打开登录浏览器 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Explore 子代理继承未知代理模型 ID | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 自节奏 /loop 状态更新与停止结果可见输出 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | MCP 连接阻塞模式与连接超时环境变量 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 堆叠权限请求的 “2 of 5” 数量提示 | 集成 | SDK 权限控制能力 | 计数提示伴随叠加权限审批流程 |
| 堆叠权限请求的 “2 of 5” 数量提示 | 受边界约束 | 权限与沙箱边界 | 提示计数不改变权限规则与沙箱边界 |
| 全屏列表 “N more” 行鼠标跳转与悬停按压状态 | 暴露能力 | Terminal CLI 终端命令行形态 | 鼠标交互作用于终端全屏列表界面 |
| GCP/AWS 刷新凭证过期时避免重复打开登录浏览器 | 集成 | claude auth login 登录命令（--email/--sso/--console） | 刷新凭证过期处理衔接登录认证流程 |
| Explore 子代理继承未知代理模型 ID | 委派 | Explore 只读探索子代理 | 模型继承规则作用于 Explore 只读探索子代理 |
| 自节奏 /loop 状态更新与停止结果可见输出 | 集成 | CLI 会话内 /loop 轮询 | 可见状态输出作用于会话内 /loop 轮询机制 |
| MCP 连接阻塞模式与连接超时环境变量 | 经由协议连通 | Model Context Protocol (MCP) | 超时与阻塞模式约束 MCP 服务器连接阶段 |
| MCP 连接阻塞模式与连接超时环境变量 | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 连接等待行为影响 MCP 服务器连接状态判定 |
| OpenAI | 提供 | OpenAI GPT / Codex Model Service | OpenAI 提供 GPT/Codex 模型推理服务。 |
| OpenAI | 提供 | OpenAI Codex Agent Surfaces | OpenAI 提供 Codex 多形态编程代理产品。 |
| Anthropic | 提供 | Claude Model / Managed Model Channel | Anthropic 提供 Claude 模型及托管模型通道。 |
| Anthropic | 提供 | Claude Code CLI | Anthropic 提供 Claude Code CLI 编程代理形态。 |
| Google AI / Gemini | 提供 | Google Gemini Model Service | Google 提供 Gemini 模型 API 与云端模型通道。 |
| Google AI / Gemini | 提供 | Gemini CLI | Google 提供 Gemini CLI 开源终端代理。 |
| GitHub Copilot | 提供 | GitHub Copilot CLI | GitHub 提供 Copilot CLI 与 GitHub 工作流代理形态。 |
| Moonshot AI · Kimi | 提供 | Kimi Model Service | Moonshot AI 提供 Kimi 模型服务。 |
| Alibaba Cloud Model Studio · Qwen | 提供 | Qwen Model Service on DashScope / Model Studio | 阿里云 Model Studio 提供 Qwen 模型服务。 |
| DeepSeek | 提供 | DeepSeek Model Service | DeepSeek 提供模型 API 与 Harness 预览接入。 |
| Zhipu AI · GLM | 提供 | GLM Model Service on Zhipu Open Platform | 智谱提供 GLM 模型服务与 Agent API。 |
| Tencent Cloud · Hunyuan | 提供 | Tencent Hunyuan Model Service | 腾讯云提供混元模型服务。 |
| MiniMax | 提供 | MiniMax M-Series Model Service | MiniMax 提供 M 系列模型与 Agent 接入。 |
| ByteDance · Doubao / Volcengine Ark | 提供 | Doubao Model Service on Volcengine Ark | 火山方舟提供豆包模型 API 服务。 |
| OpenAI Codex Agent Surfaces | 作为后端服务 | OpenAI GPT / Codex Model Service | Codex 产品调用 OpenAI 模型推理后端。 |
| Gemini CLI | 作为后端服务 | Google Gemini Model Service | Gemini CLI 调用 Gemini 模型服务。 |
| GitHub Copilot CLI | 集成 | GitHub Copilot | Copilot CLI 接入 GitHub 仓库、Issue、PR 与账号权限体系。 |
| OpenAI Codex Agent Surfaces | 经由协议连通 | Model Context Protocol (MCP) | Codex 可经 MCP 连接外部工具和系统。 |
| Gemini CLI | 经由协议连通 | Model Context Protocol (MCP) | Gemini CLI 支持本地或远程 MCP 服务器。 |
| GitHub Copilot CLI | 经由协议连通 | Model Context Protocol (MCP) | Copilot CLI 默认 GitHub MCP server，并支持自定义 MCP 服务器。 |
| OpenAI Codex Agent Surfaces | 暴露接入面 | OpenAI Responses Compatible Format | Codex/开发者工具使用 Responses 相关模型与工具调用接口。 |
| Kimi Model Service | 暴露接入面 | OpenAI Chat Completions Compatible Format | Kimi API 提供 OpenAI Chat Completions 兼容接入。 |
| Kimi Model Service | 暴露接入面 | OpenAI Responses Compatible Format | Kimi API 提供 OpenAI Responses 兼容接入。 |
| Kimi Model Service | 暴露接入面 | Anthropic Messages Compatible Format | Kimi API 提供 Anthropic Messages 兼容接入。 |
| DeepSeek Model Service | 暴露接入面 | OpenAI Chat Completions Compatible Format | DeepSeek API 兼容 OpenAI Chat Completions 格式。 |
| DeepSeek Model Service | 暴露接入面 | Anthropic Messages Compatible Format | DeepSeek API 提供 Anthropic Messages 兼容接入。 |
| Qwen Model Service on DashScope / Model Studio | 暴露接入面 | OpenAI Chat Completions Compatible Format | Qwen/DashScope 提供 OpenAI 兼容 SDK 或对话接入方式。 |
| Tencent Hunyuan Model Service | 暴露接入面 | OpenAI Chat Completions Compatible Format | 混元提供 OpenAI 兼容 Chat Completions 接口。 |
| MiniMax M-Series Model Service | 暴露接入面 | OpenAI Chat Completions Compatible Format | MiniMax 可经 OpenAI SDK 接入。 |
| MiniMax M-Series Model Service | 暴露接入面 | Anthropic Messages Compatible Format | MiniMax 可经 Anthropic SDK 接入。 |
| Doubao Model Service on Volcengine Ark | 暴露接入面 | OpenAI Responses Compatible Format | Ark Doubao 推荐 Responses API 接入。 |
| Doubao Model Service on Volcengine Ark | 暴露接入面 | OpenAI Chat Completions Compatible Format | Ark Doubao Chat API 兼容 OpenAI SDK 客户端使用方式。 |
| Capability | 归类为 | PreToolUse / PermissionRequest 钩子匹配失败或工具输入无法序列化时阻断调用 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 新环境或模型切换后首个请求使用服务端输出上限与自动压缩窗口 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 屏幕阅读器短播报保留到下次按键或上方界面变化 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 屏幕阅读器问题对话框答复后播报 answered 标记 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 全屏转录查看器搜索与 /theme 自定义颜色搜索中光标跟随已输入文本 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 云会话管理开关不再被无关安全设置加载或失败状态锁定关闭 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PreToolUse / PermissionRequest 钩子匹配失败或工具输入无法序列化时阻断调用 | 集成 | PreToolUse | 阻断规则作用于 PreToolUse 工具调用前事件 |
| PreToolUse / PermissionRequest 钩子匹配失败或工具输入无法序列化时阻断调用 | 集成 | PermissionRequest 权限请求事件 | 阻断规则作用于 PermissionRequest 权限请求事件 |
| PreToolUse / PermissionRequest 钩子匹配失败或工具输入无法序列化时阻断调用 | 集成 | SDK Hooks 生命周期钩子 | 钩子决策语义由 SDK 与 CLI 共享的生命周期钩子机制承载 |
| PreToolUse / PermissionRequest 钩子匹配失败或工具输入无法序列化时阻断调用 | 受边界约束 | 权限与沙箱边界 | 阻断不改变权限沙箱规则，只防止钩子在异常输入下被静默跳过 |
| 新环境或模型切换后首个请求使用服务端输出上限与自动压缩窗口 | 集成 | 上下文压缩 Compact | 自动压缩窗口与输出上限共同约束首个请求的上下文边界 |
| 新环境或模型切换后首个请求使用服务端输出上限与自动压缩窗口 | 集成 | PostModelSwitch 模型切换后事件 | 模型切换触发场景衔接切换后的模型会话配置 |
| 新环境或模型切换后首个请求使用服务端输出上限与自动压缩窗口 | 集成 | Claude Model / Managed Model Channel | 服务端模型配置决定输出上限与自动压缩窗口 |
| 屏幕阅读器短播报保留到下次按键或上方界面变化 | 集成 | 屏幕阅读器权限规则选择与播报保留 | 同属屏幕阅读器界面播报可见性修复 |
| 屏幕阅读器短播报保留到下次按键或上方界面变化 | 暴露能力 | Terminal CLI 终端命令行形态 | 播报行为作用于终端 CLI 界面 |
| 屏幕阅读器问题对话框答复后播报 answered 标记 | 集成 | 屏幕阅读器权限规则选择与播报保留 | 同属屏幕阅读器对话框状态播报改进 |
| 屏幕阅读器问题对话框答复后播报 answered 标记 | 暴露能力 | Terminal CLI 终端命令行形态 | 对话框状态标记作用于终端 CLI 界面 |
| 全屏转录查看器搜索与 /theme 自定义颜色搜索中光标跟随已输入文本 | 暴露能力 | Terminal CLI 终端命令行形态 | 光标跟随作用于终端全屏搜索界面 |
| 云会话管理开关不再被无关安全设置加载或失败状态锁定关闭 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 锁定状态来源为托管管理设置加载流程 |
| 云会话管理开关不再被无关安全设置加载或失败状态锁定关闭 | 集成 | 云会话设置可达范围 | 修复对象是云会话功能的管理设置开关 |
| 子代理编排 | 委派 | Background session 后台会话 | 子代理编排能力区分独立后台会话与后台子代理。 |
| 子代理编排 | 委派 | Background subagent 后台子代理 | 后台子代理在主会话继续工作时并发执行。 |
| 子代理编排 | 委派 | Foreground subagent 前台子代理 | 前台子代理阻塞主对话直到任务完成。 |
| Background subagent 后台子代理 | 集成 | Fork mode 子代理分叉模式（CLAUDE_CODE_FORK_SUBAGENT） | 后台子代理行为受 fork mode 配置控制。 |
| Foreground subagent 前台子代理 | 集成 | Fork mode 子代理分叉模式（CLAUDE_CODE_FORK_SUBAGENT） | 关闭 fork mode 后可让 Claude 等待前台子代理结果。 |
| Background subagent 后台子代理 | 集成 | Fork worktree isolation 分叉会话工作树隔离 | 隔离型分叉子代理可把文件改动写入独立 Git worktree。 |
| 子代理编排 | 集成 | Managed subagent 组织托管子代理定义 | 托管子代理定义纳入子代理配置来源层级。 |
| Plugin subagent 插件子代理 | 集成 | 子代理编排 | 插件子代理作为可派生代理类型参与子代理编排。 |
| Agent(agent_type) 子代理类型白名单 | 受边界约束 | Allow 权限规则（免手动审批） | 白名单语法属于主线程 Agent 工具的权限配置边界。 |
| 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 集成 | Agent(agent_type) 子代理类型白名单 | 子代理上下文配置包含可派生类型限制。 |
| 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 集成 | Sibling roster 兄弟代理名册 | 兄弟名册是子代理可通信代理清单的运行时上下文状态。 |
| SendMessage 跨代理/会话消息 | 委派 | Resumed subagent 可恢复子代理 | SendMessage 按代理 ID 或名称恢复先前子代理。 |
| Team lead 团队主会话（协调者） | 集成 | Team config 团队配置文件（config.json） | 团队主会话读写团队配置文件中的成员与运行状态。 |
| 本地 transcript 会话记录 | 集成 | Session project directory 会话项目目录布局 | transcript 文件按项目目录布局存储与恢复。 |
| Shell 执行 Bash / PowerShell / Monitor | 集成 | Git for Windows Bash 工具依赖 | Windows Bash 工具依赖 Git for Windows；缺失时回退 PowerShell。 |
| Web 浏览器形态 | 集成 | Claude mobile app 移动端会话形态 | Web 与移动端形态共享跨设备会话衔接。 |
| Claude in Chrome 浏览器集成 | 集成 | 桌面应用 | Chrome 浏览器集成与桌面/浏览器产品形态衔接。 |
| statusline-setup 内置状态行配置代理 | 委派 | 子代理编排 | 内置状态行配置代理通过子代理机制被调用。 |
| 工具名通配规则：全工具名匹配；`*` 匹配全部工具，`mcp__*` 匹配全部 MCP 工具 | 集成 | Deny 权限规则（阻止调用） | 工具名 glob 属于 Deny 规则求值的一部分 |
| MCP 服务器提供的技能（beta，/ 菜单显示为 server:skill） | 经由协议连通 | Model Context Protocol (MCP) | MCP 技能随 MCP 服务器协议通道接入 |
| 其他会话挂起消息提示新增 “Always deliver” 送达选项 | 集成 | SendMessage 跨代理/会话消息 | 送达选项作用于跨代理/会话消息通道 |
| OpenTelemetry assistant_response 事件记录 SendUserMessage / Cowork 消息工具发出的文本 | 集成 | OpenTelemetry user_prompt prompt_text 字段 | 同属 OpenTelemetry 会话消息可观测事件族 |
| 会话部分内容未能保存时 VS Code / Desktop Code 标签页警告，提示用 /compact 保存 | 集成 | 上下文压缩 Compact | 部分保存警告衔接 /compact 压缩保存流程 |
| 恢复会话时早期消息未加载的提示（VS Code / Desktop Code 标签页） | 集成 | 会话恢复 Resume/Continue | 未加载消息提示挂载到会话恢复流程 |
| 定时任务文案由 routine / cloud schedule 更名为 cloud scheduled task；/routines 仍可用 | 集成 | 云端定时任务 Cloud Scheduled Tasks | 命名变更作用于云端定时任务条目 |
| 移动端或 claude.ai 切换模型时保留上一模型已保存的 effort 级别 | 集成 | modelSettings 分模型设置（与 effortLevel 联合解析） | effort 保留规则归入分模型模型设置解析 |
| 终端 /feedback 草稿默认打开 Not now，上方单独列出仅发送报告或附带 transcript 的行 | 集成 | SendFeedback 反馈草稿工具 | 草稿默认选项属于反馈草稿工具行为 |
| 自托管 runner CLAUDE_CODE_OAUTH_TOKEN 前缀可结束于 oat02-（原有 oat01-） | 集成 | claude self-hosted-runner 自托管环境注册进程 | 令牌前缀规则依附自托管 runner 注册进程 |
| VS Code agent map 子代理地图（N agents 页脚胶囊） | 集成 | 子代理编排 | VS Code 地图展示同一会话的子代理卡片、停止操作与只读 transcript |
| VS Code agent map 子代理地图（N agents 页脚胶囊） | 暴露能力 | 桌面应用 | 地图作为 VS Code 界面能力，附着于代理运行界面 |
| VS Code Permission rules 规则对话框 | 受边界约束 | 权限与沙箱边界 | 对话框可编辑 user/project/local 规则；托管与会话临时规则只读 |
| VS Code Permission rules 规则对话框 | 集成 | 项目本地设置 .claude/settings.local.json | 规则写入或读取项目本地设置范围 |
| 自动模式子代理回报专用 hand-back 调用 | 委派 | Explore 只读探索子代理 | 回报路径作用于子代理向主代理交还结果的环节 |
| 自动模式子代理回报专用 hand-back 调用 | 集成 | 服务端分类器默认自动模式（auto mode server-side classifier） | 安全分类器审阅专用 hand-back 调用 |
| type: sdk MCP 条目跳过并告警规则 | 经由协议连通 | Model Context Protocol (MCP) | type: sdk 条目属于 MCP 配置注册边界 |
| type: sdk MCP 条目跳过并告警规则 | 集成 | type: sdk 进程内 Server（仅 SDK 宿主应用可注册） | 跳过规则与 SDK 宿主进程内服务器注册限制一致 |
| MCP 连接器协议版本切换重复调用与重连修复 | 经由协议连通 | Model Context Protocol (MCP) | 协议版本切换发生在 MCP 连接器连接阶段 |
| MCP 连接器协议版本切换重复调用与重连修复 | 集成 | MCP Server 协议版本切换导致工具重复调用或连接失败修复 | 同属 MCP 协议版本导致的重复调用或陈旧连接问题 |
| 远端会话图片发送缩放副本与上传超时修复 | 集成 | 远端会话超 8000 像素图片发送失败改为缩放副本修复 | 缩放副本修复沿用 8000 像素图片边界 |
| 远端会话图片发送缩放副本与上传超时修复 | 暴露能力 | Read 文件读取工具 | 缩小后的图片可由 Read 文件读取工具打开 |
| 插件安装 ID 近似冲突拒绝规则 | 捆绑 | 插件打包单元 | ID 冲突保护作用于插件安装目录、缓存与数据文件夹 |
| 插件安装 ID 近似冲突拒绝规则 | 受边界约束 | 插件捆绑 MCP 的工具名与作用域命名规则 | 插件标识与工具命名同属稳定标识边界 |
| 无版本插件缓存缺失时保留已安装版本规则 | 捆绑 | 插件打包单元 | 版本保留规则约束插件包缓存恢复行为 |
| 插件与市场配置目录迁移后的 cache-miss 修复 | 集成 | 旧 Git 版本 git-subdir 插件安装与缓存不完整修复 | 两者都处理插件缓存缺失导致的加载失败 |
| 插件与市场配置目录迁移后的 cache-miss 修复 | 捆绑 | 插件打包单元 | 缓存目录属于插件运行时加载单元 |
| 托管设置文件不可读时告警并启动边界 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 托管设置文件可读性与可解析性构成启动权限边界 |
| 插件市场安装更新遵循 GIT_SSH 与 core.sshCommand | 依赖 | 原生安装脚本（install.sh / install.ps1 / install.cmd） | SSH 程序选择作用于插件市场 Git 安装与更新流程 |
| 插件市场安装更新遵循 GIT_SSH 与 core.sshCommand | 集成 | Linux 包管理器安装渠道（apt / dnf / apk 签名仓库） | Git 渠道安装更新遵循配置的 SSH 命令 |
| 自托管 Runner Git LFS pre-push、hooksPath 与提交签名策略 | 集成 | Action 常用输入参数集 | Runner Git 策略属于 CI 执行环境边界 |
| 自托管 Runner Git LFS pre-push、hooksPath 与提交签名策略 | 受边界约束 | 权限与沙箱边界 | 跳过 Hook 与不签名提交不扩大 Runner 提交权限 |
| 大会话恢复保留并行工具调用与 Hook 输出 | 集成 | 本地 transcript 会话记录 | 恢复对象为会话 transcript 中的工具调用与 Hook 输出 |
| 大会话恢复保留并行工具调用与 Hook 输出 | 经由协议连通 | PreToolUse | 保留输出包含 PreToolUse 等 Hook 记录 |
| 云会话持久化项目文件夹一天保留修复 | 集成 | Session project directory 会话项目目录布局 | 持久化文件夹按会话项目目录布局保存 |
| MCP 工具裸名搜索匹配规则 | 经由协议连通 | Model Context Protocol (MCP) | 裸名匹配属于 MCP 工具发现与搜索边界 |
| MCP 工具裸名搜索匹配规则 | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 工具搜索发生在 MCP 服务器已连接或待加载状态下 |
| MCP OAuth 客户端注册并发与同意边界修复 | 受边界约束 | 网络与外部服务边界 | OAuth 注册同意与重定向 URI 属于外部连接安全边界 |
| MCP list_changed 通知紧循环高 CPU 修复 | 经由协议连通 | Model Context Protocol (MCP) | list_changed 是 MCP 动态工具更新通知 |
| MCP list_changed 通知紧循环高 CPU 修复 | 集成 | MCP list_changed 动态工具更新通知 | 紧循环通知触发重复工具列表请求问题 |
| 用户插件改写组织托管 MCP 登录工具描述边界 | 受边界约束 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | 组织托管 MCP 服务器工具描述受托管配置边界保护 |
| 托管 allowManagedPermissionRulesOnly 下插件预批准工具边界 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 托管 allowManagedPermissionRulesOnly 限制插件自行预批准 |
| 托管 allowManagedPermissionRulesOnly 下插件预批准工具边界 | 集成 | 插件捆绑 MCP 的工具名与作用域命名规则 | allowed-tools 预批准与插件工具标识规则相关 |
| Elicitation/ElicitationResult block 决策拒绝规则 | 集成 | ElicitationResult MCP 输入结果事件 | block 决策处理扩展到 ElicitationResult Hook |
| Elicitation/ElicitationResult block 决策拒绝规则 | 受边界约束 | Deny 权限规则（阻止调用） | block 决策语义等同拒绝引导请求 |
| Skill 拒绝规则覆盖插件投递与别名显示名匹配 | 集成 | Skill 技能执行工具 | 拒绝规则在技能执行投递路径生效 |
| Skill 拒绝规则覆盖插件投递与别名显示名匹配 | 捆绑 | 插件打包单元 | 插件投递的技能受插件包边界约束 |
| Bash 权限规则环境变量前缀与自动沙箱匹配修复 | 受边界约束 | 权限与沙箱边界 | 环境变量前缀命令匹配受自动沙箱权限规则约束 |
| Bash 权限规则环境变量前缀与自动沙箱匹配修复 | 集成 | Bash Shell 命令执行工具 | 规则作用于 Bash 命令审批路径 |
| /rewind 与 /diff 列表快捷键统一规则 | 集成 | /rewind 菜单操作：还原代码/对话/单向/总结 | 列表按键规则服务于 rewind 与 diff 会话历史视图 |
| /workflows 运行列表内联终端尺寸规则 | 暴露能力 | Terminal CLI 终端命令行形态 | Workflow 运行列表是终端 CLI 界面组件 |
| plugin eval 要求 Git 2.31 或更高版本规则 | 依赖 | 原生安装脚本（install.sh / install.ps1 / install.cmd） | plugin eval 的 Git 版本要求来自安装运行环境 |
| 自动武装 Artifact 监听空闲 3.5 小时结束规则 | 集成 | Artifact 同时可监听发布数量上限（5 → 10） | 监听数量上限与空闲超时共同约束 Artifact watch 行为 |
| 自动武装 Artifact 监听空闲 3.5 小时结束规则 | 暴露能力 | Artifact 制品发布工具 | 空闲结束和重新武装由 Artifact 发布/监听触发 |
| 本地文件夹市场插件 stale 副本与符号链接热重载修复 | 捆绑 | 插件打包单元 | 本地市场插件缓存副本与符号链接目录属于插件包加载单元 |
| 插件面板 localhost、@、大写主机与 file: 链接渲染修复 | 捆绑 | 插件打包单元 | URL 链接渲染发生在插件面板组件内 |
| Mod 不支持边框样式启动冻结与故障隔离修复 | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | Mod 组件绘制故障由插件钩子模块隔离处理 |
| 插件异步处理器与无高度区域导致会话结束修复 | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 异步屏幕处理器与区域绘制属于插件 Mod 运行边界 |
| /feedback 导出 transcript 脱敏后 JSON 行有效性修复 | 集成 | 本地 transcript 会话记录 | 导出对象是会话记录中的脱敏 transcript |
| 压缩重启后云会话 Artifact 更新接受修复 | 集成 | 上下文压缩 Compact | 压缩重启后的 Artifact 状态恢复衔接上下文压缩流程 |
| 压缩重启后云会话 Artifact 更新接受修复 | 暴露能力 | Artifact 制品发布工具 | Artifact 已读或已发布状态决定后续更新是否接受 |
| 插件卸载大小写 ID 碰撞移除其他插件修复 | 捆绑 | 插件打包单元 | 卸载保护涉及插件选项、密钥与安装目录 |
| 云会话首条回复流式延迟修复 | 暴露能力 | Web 浏览器形态 | 流式修复作用于云会话 Web 回复界面 |
| /mcp 工具列表组织阻断工具警告图标 | 经由协议连通 | Model Context Protocol (MCP) | /mcp 列表展示 MCP 服务器工具 |
| /mcp 工具列表组织阻断工具警告图标 | 集成 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | 组织阻断工具标记来自托管 MCP 配置边界 |
| --system-prompt 文本与文件形式组合规则 | 集成 | --system-prompt / --system-prompt-file / --system-prompt-snapshot | 文本与文件形式组合属于系统提示命令行参数规则 |
| 设置文件忽略或关闭遥测变量启动提示 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 启动提示读取项目与托管设置中的遥测变量状态 |
| 应用网关 availableModels 空或遗漏启动模型告警边界 | 受边界约束 | 托管模型约束：availableModels / deniedModels 锁定（model 默认值非锁） | availableModels、model 与 enforceAvailableModels 构成托管模型策略边界 |
| 托管仅插件 MCP 策略下 claude mcp add 拒绝规则 | 受边界约束 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | 托管仅插件来源限制拒绝手动 mcp add 保存 |
| 前台子代理任务跟踪工具缺失修复 | 委派 | Foreground subagent 前台子代理 | 任务跟踪工具缺失修复针对前台子代理 |
| 前台子代理任务跟踪工具缺失修复 | 集成 | 子代理编排 | 工具集合属于子代理编排能力边界 |
| Workflow 子代理连接停滞时不再从原始提示重启 | 委派 | 子代理编排 | 停滞重启修复作用于 Workflow 派生的子代理 |
| 恢复子代理与队友重载 MCP 工具定义缓存修复 | 经由协议连通 | Model Context Protocol (MCP) | 重载对象为 MCP 工具定义 |
| 恢复子代理与队友重载 MCP 工具定义缓存修复 | 集成 | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 子代理与队友上下文缓存避免重复渲染工具定义 |
| 云会话与 /remote-env 环境列表最新二十项规则 | 集成 | 云会话设置可达范围 | 环境列表读取作用于云会话环境选择范围 |
| `agent.spawn` 队友派生：跨插件钩子事件的统一代理 ID，`$.agent.list()` 含 idle/waiting 状态 | 委派 | 子代理编排 | 队友派生属于子代理编排能力 |
| Mod `$.ui.selection()`：返回全屏模式最近选中文本；选择位于单条 transcript 行时返回该行 | 集成 | 插件打包单元 | 选择读取能力由插件 Mod 钩子模块提供 |
| 云会话内置 `gh api`：镜像无 GitHub CLI 时可用；过滤文件名、jq 与错误中的控制字符不外泄到终端 | 集成 | Claude Model / Managed Model Channel | 内置工具随云会话运行环境提供 |
| Ctrl+C 清空提示词后按 Up 恢复草稿，含粘贴文本与图片 | 集成 | 上下文压缩 Compact | 草稿恢复属于会话输入状态衔接 |
| 工具调用期间 MCP 服务器请求更多 OAuth scope 时触发重新认证提示 | 经由协议连通 | Model Context Protocol (MCP) | 重新认证提示经由 MCP OAuth 授权流程 |
| /code-review `--max-findings <n>\|all`：覆盖常规发现条数上限；选择沿用至传入 `--max-findings default` | 集成 | Git 分支、提交与 PR 协作 | 发现条数上限作用于代码评审工作流 |
| Agents 视图 Ctrl+F 按名称查找会话，Alt+↑/↓ 跳转分组；查找、跳转与重命名可在 keybindings.json 重绑 | 集成 | 子代理编排 | 键盘导航作用于后台代理会话视图 |
| 批准计划时播报新权限模式；Shift+Tab 切换同样播报 | 集成 | SDK 权限控制能力 | 权限模式播报伴随权限审批流程 |
| 托管设置 `allowedProviders`：限制机器可用 API 提供方（Anthropic、自定义端点、Bedrock、Mantle、Vertex、Foundry、AWS Claude Platform、Cloud 网关） | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 提供方白名单属于托管策略边界 |
| `CLAUDE_CODE_DISABLE_WEB_FETCH` 环境变量关闭 WebFetch 工具 | 受边界约束 | WebFetch 网页内容抓取工具 | 环境变量开关约束 WebFetch 工具可用性 |
| `claude --desktop`：在当前目录打开 Claude 桌面应用；可配合 `--continue` 或 `--resume <id>` 打开既有会话 | 暴露接入面 | Claude Model / Managed Model Channel | 命令行入口暴露桌面应用形态 |
| `claude plugin configure <plugin>`：展示插件选项与未设置项；`--values-stdin` 从标准输入保存新值 | 捆绑 | 插件打包单元 | 配置命令随插件打包单元提供 |
| `claude plugin install --config <server>.<key>=<value>`：安装时设置捆绑 `.mcpb` MCP 服务器选项，无需进入 `/plugin → Configure` | 捆绑 | 插件打包单元 | 安装期配置作用于插件捆绑的 MCP 服务器 |
| Claude 应用网关 Bedrock 上游 `assume_role`：经 STS 假设 IAM 角色；可跨 AWS 账号，可选每开发者一个会话 | 经由协议连通 | Claude Model / Managed Model Channel | 角色假设连接网关与 Bedrock 模型上游 |
| 阻塞事件上的 `mcp_tool` 钩子等待 MCP 服务器连接，最长到 MCP 连接超时 | 集成 | PreToolUse | 等待语义作用于阻塞型工具钩子事件 |
| `claude_code.managed_settings_resolved` OTel 事件：托管设置来源与策略辅助状态；`OTEL_LOG_MANAGED_SETTINGS=1` 记录脱敏设置与摘要 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 可观测事件反映托管设置解析结果 |
| `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`（1–256）：调高 Workflow 工具单次运行的并发代理上限 | 集成 | Workflow 动态工作流工具 | 并发上限约束 Workflow 工具的代理扇出 |
| `maxEffortLevel` 设置（顶层或 `modelSettings` 下按模型）：在所有提供方限制 effort 等级；用户仍可选更低等级 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | effort 上限属于模型调用策略设置 |
| 自动模式沙箱下 Bash/PowerShell/Monitor 按命令配置 `allowed_domains`：仅为该命令评审并开放所需主机 | 受边界约束 | Deny 权限规则（阻止调用） | 按命令域名白名单受权限与沙箱边界约束 |
| Monitor 监听始终带截止时间：最长 30 分钟；单提示 `-p` 运行中为 10 分钟；到期通知 Claude 重新武装 | 集成 | Monitor 后台监控工具 | 截止时间规则约束 Monitor 后台监听 |
| `--host-config-snapshot disk\|memory`：主机配置目录超 64 MiB 时避免静默丢失设置、技能、插件与 MCP 服务器 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 快照方式影响主机配置加载完整性 |
| LLM 网关提示头：`x-claude-code-request-class`、`agent-type`、`prev-tool-durations`、`compaction`、`context-compacted`；`CLAUDE_CODE_GATEWAY_HINT_HEADERS=1` 开启 | 经由协议连通 | Claude Model / Managed Model Channel | 提示头经由网关请求连接传递 |
| MCP 会话中断且自动重连放弃后通知用户，并指向 `/mcp` | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 放弃重连通知对应 MCP 连接状态分类 |
| VS Code Hooks 对话框（命令菜单查看/增删 Hooks） | 集成 | VS Code / Cursor 扩展 | Hooks 对话框作为 VS Code 扩展内的 Hooks 管理界面 |
| VS Code 按需诊断工具（读取 Problems 面板错误与警告） | 集成 | VS Code / Cursor 扩展 | 诊断工具依托 VS Code Problems 面板 |
| 插件选项表单（Manage plugins 安装配置与后续修改） | 集成 | 插件打包单元 | 选项表单服务于插件打包单元的配置项 |
| 外部符号链接规则目录的导入审批边界 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 外部导入审批属于托管与项目设置加载边界 |
| plugin validate 同目录市场清单误判修复 | 集成 | 插件打包单元 | 校验规则作用于插件打包单元 |
| `.mcp.json` 中 sdk 类型 MCP 条目跳过并告警 | 集成 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | SDK 条目边界属于托管 MCP 配置解析规则 |
| Artifact 大页面慢连接压缩上传 | 集成 | Artifact 制品发布工具 | 压缩上传作用于 Artifact 制品发布工具 |
| 会话恢复已读文件缓存匹配 | 集成 | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 文件缓存衔接子代理/会话上下文恢复机制 |
| 内存占用临界警告与安全重启提示 | 集成 | 子代理编排 | 内存提示作用于会话与子代理运行时资源状态 |
| 复合 Shell 命令嵌套片段 deny/ask 规则与托管机器 Mod 审批修复 | 受边界约束 | 权限与沙箱边界 | 复合命令规则受权限沙箱边界约束 |
| 复合 Shell 命令嵌套片段 deny/ask 规则与托管机器 Mod 审批修复 | 集成 | Deny 权限规则（阻止调用） | deny 规则作用于命令嵌套片段 |
| 复合 Shell 命令嵌套片段 deny/ask 规则与托管机器 Mod 审批修复 | 集成 | Ask 权限规则（每次确认） | ask 规则作用于命令嵌套片段 |
| 短代码块未闭合 script 标签与深层 ${} 替换终端冻结修复 | 暴露能力 | Terminal CLI 终端命令行形态 | 渲染问题发生在终端 CLI 界面 |
| Read 拒绝规则对 IDE @提及/改动/符号链接选择文件生效修复 | 集成 | Read 文件读取工具 | 规则作用于 Read 文件读取工具 |
| Read 拒绝规则对 IDE @提及/改动/符号链接选择文件生效修复 | 受边界约束 | 权限与沙箱边界 | 文件访问受权限沙箱边界约束 |
| 插件代码面板大文件单次最终宽度布局优化 | 集成 | 插件打包单元 | 面板绘制属于插件打包单元渲染层 |
| 本地文件夹市场插件陈旧副本与符号链接热重载修复 | 集成 | 插件安装来源限制：拒绝 git/文件夹 npm 源，依赖仅取 registry 包 | 本地文件夹来源与插件安装来源限制相关 |
| 升级后首个会话 Mod 未加载修复 | 集成 | 插件打包单元 | Mod 加载依赖插件打包单元初始化 |
| 后台任务对话框全屏时插件提示行陈旧显示修复 | 集成 | Monitor 后台监控工具 | 后台任务对话框与 Monitor 后台监控工具关联 |
| 插件面板 localhost/@/大写主机/file: 链接绘制修复 | 集成 | 插件打包单元 | 链接绘制属于插件打包单元界面组件 |
| 用户插件改写组织托管 MCP 登录工具描述边界修复 | 受边界约束 | 权限与沙箱边界 | 托管描述篡改属于权限与沙箱边界问题 |
| 用户插件改写组织托管 MCP 登录工具描述边界修复 | 集成 | MCP 资源与工具调用 | 保护对象是 MCP 服务器登录工具 |
| 插件未知边框 Box 导致启动冻结强退修复 | 集成 | 插件打包单元 | 问题组件来自插件打包单元界面绘制 |
| Mod 屏幕处理器异步抛错导致监督/后台会话结束修复 | 集成 | 子代理编排 | 后台会话与子代理编排运行时相邻 |
| Mod 屏幕处理器异步抛错导致监督/后台会话结束修复 | 集成 | 插件打包单元 | 处理器属于插件 Mod 钩子模块 |
| 无高度插件区域持续增长接口错误修复 | 集成 | 插件打包单元 | 区域属于插件打包单元界面布局 |
| 环境变量前缀展开值命令的 Bash deny/ask 规则缺失修复 | 受边界约束 | 权限与沙箱边界 | 命令规则受沙箱权限边界约束 |
| 环境变量前缀展开值命令的 Bash deny/ask 规则缺失修复 | 集成 | Deny 权限规则（阻止调用） | 修复对象包含 Bash deny 规则 |
| 命令前裸变量赋值跳过 Bash 规则修复 | 受边界约束 | 权限与沙箱边界 | 规则判定受权限沙箱边界约束 |
| 命令前裸变量赋值跳过 Bash 规则修复 | 集成 | Ask 权限规则（每次确认） | 修复对象包含 Bash ask 规则 |
| Mod ui.render 钩子行绘制抛错引擎自绘兜底 | 集成 | 插件打包单元 | ui.render 属于插件 Mod 钩子模块 |
| 失败 Mod Client 区域隔离并抛出 ui.fault | 集成 | 插件打包单元 | Client 区域属于插件打包单元 |
| Mod 面板带绘制失败卡片避让修复 | 集成 | 插件打包单元 | 面板带属于插件 Mod 界面组件 |
| 失败插件组件无消息时 Error/空白原因修复 | 集成 | 插件打包单元 | 组件属于插件打包单元 |
| Mod 面板/带失败提示命名 Mod 且说明未绘制 | 集成 | 插件打包单元 | 失败提示来自插件 Mod 绘制层 |
| 已发布 Artifact 短代码块浏览器标签冻结修复 | 集成 | Artifact 制品发布工具 | 修复对象是 Artifact 制品发布页面 |
| MCP 403 权限不足错误命名缺失权限并指向重认证 | 经由协议连通 | Model Context Protocol (MCP) | 错误来自 MCP 协议调用响应 |
| MCP 403 权限不足错误命名缺失权限并指向重认证 | 集成 | MCP 资源与工具调用 | 关联 MCP 服务器工具接入 |
| MCP 错误信息不泄露 Bearer/Basic 凭证值 | 受边界约束 | 权限与沙箱边界 | 凭证保护属于安全与沙箱边界 |
| MCP 错误信息不泄露 Bearer/Basic 凭证值 | 经由协议连通 | Model Context Protocol (MCP) | 保护对象是 MCP 连接错误消息 |
| 百分号编码 Bearer 令牌部分掩码修复 | 受边界约束 | 权限与沙箱边界 | 令牌脱敏属于安全边界 |
| 键名含不可见字符的密钥日志转录泄露修复 | 受边界约束 | 权限与沙箱边界 | 秘密信息保护属于安全边界 |
| URL 密码标点/括号/方括号主机泄露修复 | 受边界约束 | 权限与沙箱边界 | URL 凭据保护属于安全边界 |
| /feedback zip 转录脱敏后无效 JSON 行修复 | 集成 | 本地 transcript 会话记录 | 修复对象是会话记录导出文件 |
| 旧握手丢弃后 MCP 连接器不列工具修复 | 经由协议连通 | Model Context Protocol (MCP) | 握手与工具清单属于 MCP 协议层 |
| 重复 MCP 登录请求替换待处理链接修复 | 经由协议连通 | Model Context Protocol (MCP) | 认证流程走 MCP 服务器连接通道 |
| /usage 连接中 MCP 工具调用记账修复 | 经由协议连通 | Model Context Protocol (MCP) | 用量归属基于 MCP 服务器连接状态 |
| claude.ai 插件瞬时服务器错误后丢失修复 | 集成 | 插件打包单元 | 恢复对象是已安装插件打包单元 |
| 运行中子代理消息转录重复显示修复 | 委派 | 子代理编排 | 修复对象是子代理运行时转录 |
| 子代理 hand-back 原始任务 ID 显示名称修复 | 委派 | 子代理编排 | hand-back 发生在子代理委派链路 |
| Remote Control 策略关闭后会话断开提示修复 | 受边界约束 | 权限与沙箱边界 | 远程控制开关属于组织权限边界 |
| Remote Control 文件未到达通知与下载重试修复 | 集成 | 本地 transcript 会话记录 | 文件交接属于远程会话消息记录 |
| 退出时到达的 Remote Control 消息留待下次运行排队 | 集成 | 本地 transcript 会话记录 | 排队消息进入会话记录队列 |
| auth status Console API Key 标签识别修复 | 集成 | claude auth login 登录命令（--email/--sso/--console） | 状态识别衔接登录命令认证流程 |
| /status 不再显示配置文件与 API Key 同时生效 | 集成 | claude auth login 登录命令（--email/--sso/--console） | 状态页反映登录会话认证状态 |
| Fork 子代理继承父会话计划/dontAsk 权限模式 | 委派 | 子代理编排 | 模式继承作用于派生子代理 |
| Fork 子代理继承父会话计划/dontAsk 权限模式 | 受边界约束 | 权限与沙箱边界 | 权限模式受沙箱边界约束 |
| 会话内切换模型输出上限与压缩窗口保留修复 | 集成 | Claude Model / Managed Model Channel | 模型切换衔接托管模型通道 |
| 会话内切换模型输出上限与压缩窗口保留修复 | 集成 | 上下文压缩 Compact | 压缩窗口属于上下文压缩机制 |
| worktree/teleport SSH 口令新主机提示快速失败 | 集成 | EnterWorktree 进入 Git Worktree 工具 | 抓取场景围绕代理 Git worktree |
| worktree/teleport SSH 口令新主机提示快速失败 | 受边界约束 | 权限与沙箱边界 | 终端交互与凭据提示属于安全边界 |
| SDK/-p 会话中途关闭 MCP 服务器工具残留修复 | 经由协议连通 | Model Context Protocol (MCP) | 服务器停用状态走 MCP 连接通道 |
| 后台子代理权限请求走提示工具修复 | 委派 | 子代理编排 | 后台子代理属于委派链路 |
| 后台子代理权限请求走提示工具修复 | 受边界约束 | 权限与沙箱边界 | 权限请求受沙箱边界约束 |
| MCP 命令输出服务器名称值换行转义序列修复 | 经由协议连通 | Model Context Protocol (MCP) | 输出来自 MCP 服务器配置命令 |
| 内联脚本含等号不再触发重复沙箱批准 | 受边界约束 | 权限与沙箱边界 | 内联脚本判定受沙箱边界约束 |
| Remote Control chrome 标志帮助说明与默认值修复 | 集成 | 桌面应用 | Chrome 集成与桌面/浏览器产品形态衔接 |
| 自动模式后台子代理冗余回复修复 | 委派 | 子代理编排 | 修复对象是后台子代理自动模式行为 |
| 自动模式子代理交还报告后立即结束 | 委派 | 子代理编排 | 结束时机由子代理委派回路控制 |
| 工具 _meta alwaysLoad false 保持延迟加载 | 经由协议连通 | Model Context Protocol (MCP) | 延迟加载标记属于 MCP 工具元数据 |
| VS Code 自动保存无响应导致工具停滞跳过修复 | 暴露能力 | VS Code / Cursor 扩展 | 问题发生在 VS Code 扩展形态 |
| VS Code 自动保存无响应导致工具停滞跳过修复 | 集成 | Read 文件读取工具 | 涉及文件读取工具停滞场景 |
| VS Code 代理地图子代理模型标注修复 | 委派 | 子代理编排 | 地图标注对象是派生子代理 |
| Manage plugins 对话框卸载插件错误安装修复 | 集成 | 插件打包单元 | 卸载对象是插件打包单元安装记录 |
| VS Code 返回重选同登录方式停留在授权码步骤修复 | 暴露能力 | VS Code / Cursor 扩展 | 登录流程位于 VS Code 扩展形态 |
| MCP 提示与资源 list-changed 通知刷新修复 | 经由协议连通 | Model Context Protocol (MCP) | 通知属于 MCP 服务器协议消息 |
| Streamable HTTP MCP 工具调用遵循服务器超时 | 经由协议连通 | Model Context Protocol (MCP) | 超时约束作用于 MCP HTTP 传输 |
| 损坏转录 unexpected tool_use_id 400 自愈修复 | 集成 | 本地 transcript 会话记录 | 损坏对象是本地会话转录记录 |
| 旧版 HTTP+SSE MCP 服务器首请求 4xx 连接修复 | 经由协议连通 | Model Context Protocol (MCP) | 传输兼容属于 MCP 协议连接层 |
| 钩子驱动会话上下文溢出压缩而非结束 | 集成 | 上下文压缩 Compact | 溢出恢复走上下文压缩机制 |
| 钩子驱动会话上下文溢出压缩而非结束 | 集成 | PreToolUse | 钩子驱动会话由生命周期钩子触发 |
| 恢复已压缩会话活动 /goal 丢失修复 | 集成 | 本地 transcript 会话记录 | 恢复读取会话转录与任务状态 |
| claude agents 自动更新重启保留命令行标志修复 | 集成 | CLI 子进程调用模式（-p / JSON 输出） | 标志属于 CLI 子进程调用配置 |
| 语言服务器项目级诊断导致单回合变慢修复 | 集成 | VS Code / Cursor 扩展 | 诊断来源是编辑器语言服务器扩展 |
| 托管平台 opus 子代理模型家族识别修复 | 委派 | 子代理编排 | 修复对象是子代理模型选择 |
| 自托管 Runner 401 后令牌刷新重试修复 | 集成 | Code Review 托管自动 PR 评审服务（无需维护工作流文件） | Runner 场景关联 CI 自动化集成 |
| 本地文件链接 VS Code file:// URI 修复 | 暴露能力 | VS Code / Cursor 扩展 | 链接可用性位于 VS Code 宿主界面 |
| 转录有序列表编号不再重排修复 | 集成 | 本地 transcript 会话记录 | 编号显示属于会话转录渲染 |
| AskUserQuestion 预览备注附着选项修复 | 集成 | 子代理编排 | 提问工具用于子代理与主会话交互 |
| AskUserQuestion 预览模式提交备注高亮选项丢失修复 | 集成 | 子代理编排 | 提问选项交互属于代理会话能力 |
| 恢复后台代理中断工具批次保留修复 | 委派 | 子代理编排 | 后台代理属于子代理委派运行时 |
| 恢复中断回合时报告遗留后台任务 | 集成 | 本地 transcript 会话记录 | 后台任务状态来自会话恢复记录 |
| 云会话首回合缺少连接中 SDK MCP 工具修复 | 经由协议连通 | Model Context Protocol (MCP) | 工具到达状态基于 MCP 连接进度 |
| Capability | 归类为 | 复合 Shell 命令嵌套片段 deny/ask 规则与托管机器 Mod 审批修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 短代码块未闭合 script 标签与深层 ${} 替换终端冻结修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Read 拒绝规则对 IDE @提及/改动/符号链接选择文件生效修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 插件代码面板大文件单次最终宽度布局优化 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 本地文件夹市场插件陈旧副本与符号链接热重载修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 升级后首个会话 Mod 未加载修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 后台任务对话框全屏时插件提示行陈旧显示修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 插件面板 localhost/@/大写主机/file: 链接绘制修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 用户插件改写组织托管 MCP 登录工具描述边界修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 插件未知边框 Box 导致启动冻结强退修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod 屏幕处理器异步抛错导致监督/后台会话结束修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 无高度插件区域持续增长接口错误修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 环境变量前缀展开值命令的 Bash deny/ask 规则缺失修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 命令前裸变量赋值跳过 Bash 规则修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod ui.render 钩子行绘制抛错引擎自绘兜底 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 失败 Mod Client 区域隔离并抛出 ui.fault | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod 面板带绘制失败卡片避让修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 失败插件组件无消息时 Error/空白原因修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod 面板/带失败提示命名 Mod 且说明未绘制 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 已发布 Artifact 短代码块浏览器标签冻结修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | MCP 403 权限不足错误命名缺失权限并指向重认证 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | MCP 错误信息不泄露 Bearer/Basic 凭证值 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 百分号编码 Bearer 令牌部分掩码修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 键名含不可见字符的密钥日志转录泄露修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | URL 密码标点/括号/方括号主机泄露修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | /feedback zip 转录脱敏后无效 JSON 行修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 旧握手丢弃后 MCP 连接器不列工具修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 重复 MCP 登录请求替换待处理链接修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | /usage 连接中 MCP 工具调用记账修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | claude.ai 插件瞬时服务器错误后丢失修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 运行中子代理消息转录重复显示修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 子代理 hand-back 原始任务 ID 显示名称修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Remote Control 策略关闭后会话断开提示修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Remote Control 文件未到达通知与下载重试修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 退出时到达的 Remote Control 消息留待下次运行排队 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | auth status Console API Key 标签识别修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | /status 不再显示配置文件与 API Key 同时生效 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | Fork 子代理继承父会话计划/dontAsk 权限模式 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 会话内切换模型输出上限与压缩窗口保留修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | worktree/teleport SSH 口令新主机提示快速失败 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | SDK/-p 会话中途关闭 MCP 服务器工具残留修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 后台子代理权限请求走提示工具修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | MCP 命令输出服务器名称值换行转义序列修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionMode | 归类为 | 内联脚本含等号不再触发重复沙箱批准 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Remote Control chrome 标志帮助说明与默认值修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 自动模式后台子代理冗余回复修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 自动模式子代理交还报告后立即结束 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 工具 _meta alwaysLoad false 保持延迟加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | VS Code 自动保存无响应导致工具停滞跳过修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | VS Code 代理地图子代理模型标注修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Manage plugins 对话框卸载插件错误安装修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | VS Code 返回重选同登录方式停留在授权码步骤修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | MCP 提示与资源 list-changed 通知刷新修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Streamable HTTP MCP 工具调用遵循服务器超时 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 损坏转录 unexpected tool_use_id 400 自愈修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 旧版 HTTP+SSE MCP 服务器首请求 4xx 连接修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 钩子驱动会话上下文溢出压缩而非结束 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 恢复已压缩会话活动 /goal 丢失修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | claude agents 自动更新重启保留命令行标志修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 语言服务器项目级诊断导致单回合变慢修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 托管平台 opus 子代理模型家族识别修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 自托管 Runner 401 后令牌刷新重试修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 本地文件链接 VS Code file:// URI 修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 转录有序列表编号不再重排修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | AskUserQuestion 预览备注附着选项修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | AskUserQuestion 预览模式提交备注高亮选项丢失修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 恢复后台代理中断工具批次保留修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 恢复中断回合时报告遗留后台任务 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 云会话首回合缺少连接中 SDK MCP 工具修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | SDK 会话早退回合保留延迟工具调用、完成工具结果与重启后审批提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 会话结束时仍在启动的 stdio MCP 服务器不再残留运行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 无有效 URL 的 MCP 服务器登录不再给出不透明 SDK 错误 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 遥测关闭时每周 Fable 用量限制在 /usage 与 VS Code 计量器显示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | /model 接受带日期或 -v1:0 后缀的 Sonnet 4.6 / Sonnet 5 ID | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | DISABLE_PROMPT_CACHING_HAIKU 在 Haiku 为主模型时生效 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | plugin validate 校验 outputStyles、themes、monitors、lspServers 缺失或越界路径 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | plugin details 展示 plugin.json 声明的 MCP 服务器数量 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | marketplace remove 列出随市场卸载的已安装插件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Windows/WSL 无效或不可读托管策略不阻断用户可写策略应用 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | anthropic-skills / claude-ai 命名空间规则只覆盖 claude.ai 同步技能 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | /batch 在 WorktreeCreate Hook 提供代理工作树时也可运行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | plugin validate 警告 shell 形式 Hook 未给 ${CLAUDE_PLUGIN_ROOT} 加引号 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | claude.ai 同步技能在菜单中按短名显示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Hook 详情页说明 Hook 类型与修改位置，而非固定指向 settings.json | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 插件文件夹被其他插件共用或安装记录不可读时卸载保留数据并说明 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 升级后首个会话已安装 Mod 正常加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SDK 会话早退回合保留延迟工具调用、完成工具结果与重启后审批提示 | 集成 | 子代理编排 | 工具结果与审批提示保留发生在 SDK 会话及其代理任务链路 |
| SDK 会话早退回合保留延迟工具调用、完成工具结果与重启后审批提示 | 受边界约束 | 权限与沙箱边界 | 保留审批提示不改变权限审批与沙箱边界 |
| 会话结束时仍在启动的 stdio MCP 服务器不再残留运行 | 经由协议连通 | MCP stdio 本地进程传输 | 生命周期修复作用于 stdio 本地进程传输 |
| 会话结束时仍在启动的 stdio MCP 服务器不再残留运行 | 集成 | stdio Server 断开时的进程信号收尾顺序 | 收尾规则并入 stdio 服务器断开信号顺序 |
| 无有效 URL 的 MCP 服务器登录不再给出不透明 SDK 错误 | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 缺少有效 URL 的服务器登录入口受连接状态校验约束 |
| 无有效 URL 的 MCP 服务器登录不再给出不透明 SDK 错误 | 经由协议连通 | Model Context Protocol (MCP) | 登录校验属于 MCP 服务器接入面规则 |
| 遥测关闭时每周 Fable 用量限制在 /usage 与 VS Code 计量器显示 | 集成 | SDK 成本与用量追踪 | 限制信息纳入用量计量与成本追踪展示 |
| /model 接受带日期或 -v1:0 后缀的 Sonnet 4.6 / Sonnet 5 ID | 集成 | Claude Model / Managed Model Channel | 模型 ID 后缀接受规则作用于会话模型选择通道 |
| DISABLE_PROMPT_CACHING_HAIKU 在 Haiku 为主模型时生效 | 集成 | 含 __SYSTEM_PROMPT_DYNAMIC_BOUNDARY__ 的 --system-prompt：分隔线上方文本全局缓存 | 同属提示缓存与会话模型配置边界 |
| plugin validate 校验 outputStyles、themes、monitors、lspServers 缺失或越界路径 | 集成 | 插件清单 .claude-plugin/plugin.json | 路径校验读取插件清单声明的资源条目 |
| plugin validate 校验 outputStyles、themes、monitors、lspServers 缺失或越界路径 | 集成 | plugin validate 的 MCP 服务器检查（静默丢弃/未声明引用/不安全 URL） | 与 plugin validate 的 MCP 服务器检查同属清单校验 |
| plugin details 展示 plugin.json 声明的 MCP 服务器数量 | 集成 | 插件清单 .claude-plugin/plugin.json | MCP 服务器声明来自 plugin.json 清单 |
| plugin details 展示 plugin.json 声明的 MCP 服务器数量 | 经由协议连通 | Model Context Protocol (MCP) | 清单声明的 MCP 服务器经由 MCP 协议接入 |
| marketplace remove 列出随市场卸载的已安装插件 | 集成 | 插件市场 marketplace.json 目录仓库 | 卸载清单关联插件市场移除流程 |
| Windows/WSL 无效或不可读托管策略不阻断用户可写策略应用 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 无效托管策略与用户策略的优先级边界受托管设置规则约束 |
| anthropic-skills / claude-ai 命名空间规则只覆盖 claude.ai 同步技能 | 集成 | Skill 技能执行工具 | 命名空间规则约束技能匹配与执行入口 |
| anthropic-skills / claude-ai 命名空间规则只覆盖 claude.ai 同步技能 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 受限命名空间与托管允许规则保持一致 |
| /batch 在 WorktreeCreate Hook 提供代理工作树时也可运行 | 集成 | WorktreeCreate 工作树创建事件 | 批量流程依赖 WorktreeCreate Hook 提供的工作树 |
| /batch 在 WorktreeCreate Hook 提供代理工作树时也可运行 | 集成 | /batch 大规模机械改动拆分工作流 | 工作树能力接入 /batch 批量改动工作流 |
| plugin validate 警告 shell 形式 Hook 未给 ${CLAUDE_PLUGIN_ROOT} 加引号 | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 引号校验针对插件 Mod Hook 模块的 shell 命令 |
| plugin validate 警告 shell 形式 Hook 未给 ${CLAUDE_PLUGIN_ROOT} 加引号 | 集成 | 插件清单 .claude-plugin/plugin.json | Hook 命令声明位于插件清单与加载配置 |
| claude.ai 同步技能在菜单中按短名显示 | 集成 | ListSkills 技能列表工具 | 短名展示作用于技能列表菜单 |
| Hook 详情页说明 Hook 类型与修改位置，而非固定指向 settings.json | 集成 | SDK Hooks 生命周期钩子 | 详情页类型与位置说明对应生命周期 Hooks 机制 |
| 插件文件夹被其他插件共用或安装记录不可读时卸载保留数据并说明 | 集成 | 插件安装作用域：用户 / 项目 / 本地 | 数据保留规则按插件安装作用域与共用文件夹判定 |
| 插件文件夹被其他插件共用或安装记录不可读时卸载保留数据并说明 | 集成 | 插件打包单元 | 保留对象为插件打包单元及其配置数据 |
| 失败 Mod Client 区域隔离并抛出 ui.fault | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 故障隔离作用于 Mod 客户端绘制区域 |
| 升级后首个会话已安装 Mod 正常加载 | 集成 | 插件加载三层：设置清单 / 磁盘缓存 / 会话加载 | 升级首会话加载纳入插件/Mod 三层加载流程 |
| Meta AI · Llama | 提供 | Meta Llama Model Service | Meta 提供 Llama 模型服务与开发者通道。 |
| Mistral AI | 提供 | Mistral AI Model Service | Mistral AI 提供模型推理服务。 |
| xAI · Grok | 提供 | xAI Grok Model Service | xAI 提供 Grok 模型服务。 |
| Cohere | 提供 | Cohere Model Service | Cohere 提供模型推理服务。 |
| Cursor | 提供 | Cursor Coding Agent and IDE Surface | Cursor 提供编程代理与 IDE 接入面。 |
| Cline | 提供 | Cline Coding Agent | Cline 提供编程代理扩展。 |
| Continue | 提供 | Continue Assistant | Continue 提供编程助手扩展。 |
| Devin AI | 提供 | Devin Autonomous Coding Agent | Devin 提供自主编程代理。 |
| Amazon Q Developer | 提供 | Amazon Q Developer Agent | Amazon Q Developer 提供编程助手与 AWS 集成代理。 |
| OpenAI | 提供 | OpenAI Agents SDK | OpenAI 提供 Agents SDK。 |
| Cursor Coding Agent and IDE Surface | 经由协议连通 | Model Context Protocol (MCP) | Cursor 经 MCP 协议连接外部工具和数据源。 |
| Cline Coding Agent | 经由协议连通 | Model Context Protocol (MCP) | Cline 经 MCP 协议连接外部工具和数据源。 |
| OpenAI Agents SDK | 经由协议连通 | Model Context Protocol (MCP) | OpenAI Agents SDK 支持 stdio、Streamable HTTP、SSE 与托管 MCP 工具接入。 |
| Amazon Q Developer Agent | 集成 | Amazon Web Services · Bedrock / Nova | Amazon Q Developer 与 AWS 服务体系集成；具体模型后端以官方文档为准。 |
| Cursor Coding Agent and IDE Surface | 集成 | Cursor | Cursor IDE 代理形态与 Cursor 产品体系衔接。 |
| You Should Know 内置 Mod：侧代理观察并提示遗漏事项 | 集成 | 插件打包单元 | Mod 作为插件/扩展组件挂载。 |
| CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES：非流式超时重发上限 | 集成 | Claude Code CLI | CLI 环境变量配置项。 |
| 会话中途切换模型后保留输出上限与自动压缩窗口 | 集成 | 会话恢复 Resume/Continue | 会话模型切换状态衔接。 |
| Remote Control 附件下载失败重试 | 集成 | Claude Code CLI | Remote Control 会话附件通道。 |
| 会话中途关闭 MCP 服务器后移除其工具 | 经由协议连通 | Model Context Protocol (MCP) | MCP 服务器工具生命周期。 |
| Fork 子代理继承父会话权限模式 | 受边界约束 | 权限与沙箱边界 | 子代理权限边界继承。 |
| 托管设置限制 MCP 服务器为插件时拒绝手动添加 | 经由协议连通 | Model Context Protocol (MCP) | 托管 MCP 注册限制。 |
| 项目与本地设置忽略 OpenTelemetry 导出变量 | 集成 | Claude Code CLI | 设置与遥测边界。 |
| anthropic-skills / claude-ai 技能规则仅限同步技能 | 受边界约束 | 权限与沙箱边界 | 技能命名空间权限规则范围。 |
| Worktree 会话加载主仓库项目技能 | 集成 | 可复用技能工作流 | 工作树会话技能加载。 |
| 恢复后的子代理不重复渲染 MCP 工具定义 | 经由协议连通 | Model Context Protocol (MCP) | 子代理 MCP 定义缓存。 |
| 已安装插件提示市场新版本与更新命令 | 集成 | 插件打包单元 | 插件市场安装提示。 |
| 代理面板行点击后键盘光标跟随选中行 | 委派 | 子代理编排 | 代理面板交互。 |
| Esc 在代理面板取消选中行而非中断运行回合 | 委派 | 子代理编排 | 代理面板交互。 |
| 全屏对话框列表支持 PgUp/PgDn 翻页 | 集成 | 可复用技能工作流 | 对话框列表导航。 |
| /heapdump 摘要区分 JS 堆快照与原生内存 | 集成 | Claude Code CLI | 诊断工具输出分类。 |
| Bash edit-diff 临时快照目录自动清理 | 集成 | Claude Code CLI | 临时文件生命周期。 |
| /workflows 列表新运行时指针与停止动作跟随目标 | 集成 | Workflow 动态工作流工具 | 工作流列表交互。 |
| 无颜色模式下标签对话框保留标签焦点高亮 | 集成 | Claude Code CLI | 终端对话框焦点状态。 |
| /plugin 已安装列表鼠标滚轮作用于列表本身 | 集成 | 插件打包单元 | 插件列表交互。 |
| 列表悬停高亮在滚动或过滤后清除 | 集成 | Claude Code CLI | 列表交互状态。 |
| 窄终端长列表行截断为省略号而非换行 | 集成 | Claude Code CLI | 窄终端布局。 |
| /hooks 与 /mcp 详情窄终端长值不覆盖下一行 | 经由协议连通 | Model Context Protocol (MCP) | 详情终端布局。 |
| 列表状态选项支持屏幕阅读器数字选择 | 集成 | 插件打包单元 | 无障碍交互。 |
| Windows Bash 写入 TMPDIR 不再权限拒绝 | 集成 | Claude Code CLI | Windows 运行环境边界。 |
| Windows 并发会话不互删 claude.exe 备份 | 集成 | 会话恢复 Resume/Continue | Windows 会话文件竞争。 |
| 托管设置与策略获取不对注定失败请求重试 | 集成 | Claude Code CLI | 启动策略获取。 |
| 启动首帧前不阻塞读取 Git、遥测与模型升级检查 | 集成 | Claude Code CLI | 启动性能。 |
| 长会话恢复文件缓存匹配读取时状态 | 集成 | 会话恢复 Resume/Continue | 会话恢复缓存。 |
| 压缩超长会话恢复速度改善 | 集成 | 会话恢复 Resume/Continue | 压缩会话恢复。 |
| 超大首提示词单独摘要以恢复超长提示会话 | 集成 | 会话恢复 Resume/Continue | 上下文压缩恢复。 |
| 新进程恢复会话后自动模式复用提示缓存 | 集成 | 会话恢复 Resume/Continue | 自动模式缓存复用。 |
| 自动模式拒绝覆盖结果而非仅原命令 | 受边界约束 | 权限与沙箱边界 | 自动模式拒绝语义。 |
| 危险 rm 检查覆盖变量派生目录与反斜杠目标 | 受边界约束 | 权限与沙箱边界 | 危险命令检查边界。 |
| macOS 本地开发服务器端口绑定失败指向沙箱网络配置 | 受边界约束 | 权限与沙箱边界 | macOS 沙箱网络边界。 |
| --agents 接受 JSON 文件路径并允许空 prompt | 委派 | 子代理编排 | 代理配置输入形态。 |
| /batch 在 WorktreeCreate Hook 提供工作树时运行 | 集成 | WorktreeCreate 工作树创建事件 | 批量任务与工作树 Hook。 |
| 插件 Hook 未引用 CLAUDE_PLUGIN_ROOT 时校验告警 | 集成 | 插件打包单元 | 插件 Hook 校验。 |
| /deep-research 长研究简报移除未用必填字段 | 集成 | Workflow 动态工作流工具 | 研究工作流。 |
| 制品页面设计技能要求平实直接文字 | 集成 | 可复用技能工作流 | 制品页面技能。 |
| 慢连接下大页面制品压缩上传 | 集成 | Artifact 制品发布工具 | 制品上传通道。 |
| CLAUDE.md 启动通知合并统计指令文件与 @-imports | 集成 | 会话恢复 Resume/Continue | 启动上下文提示。 |
| 调试日志标注被启动环境覆盖忽略的设置 env 变量 | 集成 | Claude Code CLI | 调试日志可追溯性。 |
| 标签对话框键盘焦点在标签行与内容间转移 | 集成 | Claude Code CLI | 对话框键盘导航。 |
| /help 与 /sandbox 标签列表内方向键切换 | 集成 | Claude Code CLI | 帮助与沙箱对话框导航。 |
| 安装/桌面/权限/插件提示使用标准对话框框架 | 集成 | Claude Code CLI | 标准对话框交互。 |
| /workflows 与 /mcp 列表支持翻页、j/k、鼠标与停止动作 | 经由协议连通 | Model Context Protocol (MCP) | 工作流与 MCP 列表交互。 |
| 插件详情与远程控制菜单支持 Home/End 与点击 | 集成 | 插件打包单元 | 插件菜单交互。 |
| 后台工作流行展示名称、进度、代理数、耗时与 token | 集成 | Workflow 动态工作流工具 | 后台工作流状态展示。 |
| /plugin 已安装列表按状态、名称、类型、详情对齐 | 集成 | 插件打包单元 | 插件列表布局。 |
| /skills 列表名称在前、开关单列、窄终端单行 | 集成 | 可复用技能工作流 | 技能列表布局。 |
| MCP 服务器发布的 Skills（beta）：`server:skill` 菜单条目 | 经由协议连通 | Model Context Protocol (MCP) | MCP 服务器经协议发布可被菜单发现的 Skill 条目。 |
| MCP 服务器发布的 Skills（beta）：`server:skill` 菜单条目 | 集成 | Plugin subagent 插件子代理 | Skill 菜单条目与插件/子代理扩展体系同属代理能力扩展层。 |
| PreSkillShellCommand 加载期内联 Shell 命令拒绝钩子事件 | 受边界约束 | Auto Memory 自动记忆 | 加载期命令拒绝受权限与上下文边界约束；不代表命令自动执行。 |
| 跨会话挂起消息的 “Always deliver” 投递提示 | 集成 | 会话选择器 Session Picker | 跨会话投递提示与会话选择/恢复入口衔接。 |
| 被标记消息处于不同模型时的页脚模型提示 | 受边界约束 | 检查点回溯 Checkpointing | 模型页脚提示依附当前会话模型状态与会话恢复边界。 |
| OpenTelemetry `assistant_response` 事件：SendUserMessage / Cowork 消息工具文本 | 集成 | Claude Agent SDK (Python wrapper) | OTel 事件覆盖 SDK 与 CLI/桌面消息工具发出的文本。 |
| 会话部分内容未保存时的 `/compact` 补救警告 | 集成 | 检查点回溯 Checkpointing | 未保存警告与压缩、检查点和转录持久化流程衔接。 |
| 恢复会话早期消息未加载的提示通知 | 集成 | 检查点回溯 Checkpointing | 恢复会话历史加载提示依附会话恢复流程。 |
| Manage plugins 插件管理行显示已安装版本 | 集成 | 插件市场 marketplace.json 目录仓库 | 插件管理版本行与市场/本地插件清单衔接。 |
| macOS computer-use 保留 Skill 名称冲突规则 | 受边界约束 | Plugin subagent 插件子代理 | 保留名称冲突规则约束 Skill/命令命名空间加载。 |
| 桌面 Code 标签页默认 OTel `service.name`：`claude-code-desktop` | 集成 | OpenTelemetry `assistant_response` 事件：SendUserMessage / Cowork 消息工具文本 | 桌面服务名与 assistant_response 事件同属 OTel 观测配置。 |
| Agent Teams 实验开关 `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` | 委派 | Team config 团队配置文件（config.json） | 团队实验开关与团队配置文件共同控制多会话协作形态。 |
| JetBrains IDE 插件接入面（IntelliJ IDEA / PyCharm / WebStorm 等） | 集成 | Claude Code CLI | JetBrains 插件以单独安装的 Claude Code CLI 为运行前提。 |
| Teammate 独立队友会话 | 集成 | 空闲队友行折叠：超过三个空闲代理合并为 N idle agents 行 | 空闲队友行折叠规则挂载到队友面板展示。 |
| Teammate 独立队友会话 | 暴露接入面 | Agent Teams 分屏面板模式（tmux / iTerm2） | 队友可在分屏面板表面展示。 |
| Team lead 团队主会话（协调者） | 受边界约束 | 团队层级边界：仅主会话可派生队友，禁止嵌套团队 | 主会话受禁止嵌套团队与 Lead 固定边界约束。 |
| Teammate 独立队友会话 | 受边界约束 | 团队层级边界：仅主会话可派生队友，禁止嵌套团队 | 队友不能嵌套派生自己的团队。 |
| 检查点回溯 Checkpointing | 受边界约束 | 检查点还原跳过符号链接与硬链接路径 | 检查点还原跳过符号链接与硬链接路径。 |
| 检查点回溯 Checkpointing | 集成 | 回合进行中发送的消息无独立检查点快照 | 回合中途消息无独立快照规则挂到检查点会话。 |
| 检查点追踪边界：Bash/子代理/外部改动不完整还原 | 集成 | 检查点是会话级恢复，不替代 Git 版本控制 | 检查点会话级恢复边界与版本控制职责分离。 |
| 检查点还原跳过符号链接与硬链接路径 | 受边界约束 | 检查点是会话级恢复，不替代 Git 版本控制 | 链接路径还原仍需版本控制或反向编辑兜底。 |
| Amazon Web Services · Bedrock / Nova | 提供 | Amazon Bedrock / Nova Model Service | Amazon Bedrock 提供托管模型推理服务，包含 Amazon Nova 模型通道。 |
| 压缩进度条：压缩开始计时并流式统计摘要 token | 集成 | 上下文压缩 Compact | 压缩进度计时与 token 计数挂载到上下文压缩会话流程。 |
| Artifact 数据库有序分页查询与查看层级（as_level view） | 集成 | Artifact 制品发布工具 | 分页查询与查看层级提示服务于 Artifact 制品发布工具的数据读取。 |
| 已恢复子代理/队友不再重复渲染 MCP 工具定义以保护提示缓存 | 集成 | 子代理编排 | 恢复子代理/队友场景；MCP 工具定义重复渲染会影响提示缓存。 |
| 已恢复子代理/队友不再重复渲染 MCP 工具定义以保护提示缓存 | 经由协议连通 | Model Context Protocol (MCP) | MCP 工具定义来自 MCP 服务器连接。 |
| 无头恢复会话退出时保存成本与用量累计 | 集成 | 会话恢复 Resume/Continue | 无头恢复会话的成本用量累计随恢复流程保存。 |
| --worktree 会话加载主仓库未跟踪 .claude/skills 项目技能 | 集成 | 可复用技能工作流 | 项目技能加载到 worktree 隔离会话。 |
| --worktree 会话加载主仓库未跟踪 .claude/skills 项目技能 | 依赖 | 计划模式与 Worktree 工具 | worktree 隔离目录是该修复的运行场景。 |
| 自动 Artifact 监听空闲 3.5 小时截止与重新挂载 | 暴露能力 | Artifact 制品发布工具 | Artifact 监听截止行为挂载到 Artifact 工具。 |
| 自托管 Runner 主机配置快照模式与 64 MiB 上限保护 | 捆绑 | 托管设置 managed-settings.json / MDM / 控制台 | 主机配置快照覆盖托管设置、技能、插件与 MCP 配置。 |
| 自托管 Runner 主机配置快照模式与 64 MiB 上限保护 | 集成 | 子代理编排 | 自托管 Runner 主机配置服务代理运行环境。 |
| 云会话 /remote-env 读取账号环境数量限制修复 | 集成 | 会话恢复 Resume/Continue | 云会话环境上下文在创建与恢复流程中读取。 |
| Remote Control 退出时排队消息保留并在下次恢复到达 | 集成 | Remote Control 跨设备会话遥控 | 排队消息状态属于 Remote Control 通道。 |
| Remote Control 退出时排队消息保留并在下次恢复到达 | 集成 | 会话恢复 Resume/Continue | 排队消息在下次会话恢复时送达。 |
| Claude Tag 可搜索 Slack 频道管理员设置（组织/工作区/频道级） | 集成 | Claude in Slack：频道/线程 @Claude 触发云会话 | 频道搜索范围规则作用于 Claude in Slack 通道。 |
| 规则附着访问包的 Slack 频道展示连接器与插件 | 集成 | Claude in Slack：频道/线程 @Claude 触发云会话 | 规则附着访问包的连接器/插件展示属于 Slack 频道配置。 |
| 访问包仓库搜索覆盖 GitHub App 选定仓库安装 | 集成 | Claude in Slack：频道/线程 @Claude 触发云会话 | 仓库搜索结果服务 Slack 频道访问包授权。 |
| 新消息打断回复时避免重复发送同一条回复 | 集成 | 本地 transcript 会话记录 | 重复回复修复作用于会话消息转录状态。 |
| Workflow 工具单次运行并发代理上限配置 CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS | 集成 | 子代理编排 | Workflow 并发代理上限服务子代理/队友扇出。 |
| Worktree 拒绝符号链接目录或硬链接 Git 布局检出 | 集成 | 检查点还原跳过符号链接与硬链接路径 | 工作树文件系统链接检查与检查点还原的符号/硬链接跳过规则同属文件系统边界。 |
| IDE 模型选择器或启动后 applyFlagSettings 模型选择生效修复 | 暴露接入面 | modelPicker 模型选择器列表与替换标志 | 模型选择应用修复挂到 modelPicker 选择器接入面。 |
| Agent 工具 name 参数误派生嵌套队友修复 | 受边界约束 | 团队层级边界：仅主会话可派生队友，禁止嵌套团队 | 嵌套队友派生修复受仅主会话可派生队友的层级边界约束。 |
| Artifact 数据库行写入隐藏标记文件隔离 | 捆绑 | Artifact 制品发布工具 | 标记文件隔离机制服务于 Artifact 制品工具的本地数据库行持久化。 |
| MDM 托管策略缓慢读取重试与超时报告边界 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | MDM 托管策略读取边界挂到托管设置分组。 |
| 插件清单 optionalDependencies 可选依赖声明 | 集成 | 插件市场 marketplace.json 目录仓库 | 插件清单可选依赖与插件市场安装/卸载体系衔接。 |
| 插件更新中断残留目录与技能/组件缺失修复 | 集成 | 插件清单 optionalDependencies 可选依赖声明 | 残留目录修复覆盖可选依赖安装后插件组件完整性。 |
| 插件缓存 temp_* 临时目录堆积清理规则 | 集成 | 插件市场 marketplace.json 目录仓库 | 临时缓存目录服务于插件市场安装流程。 |
| MCP 任务句柄长 ID（≤1024 字符）支持修复 | 经由协议连通 | Model Context Protocol (MCP) | 长任务句柄属于 MCP 工具调用协议边界。 |
| 本地/WebSocket MCP 畸形回复挂起超时修复 | 经由协议连通 | Model Context Protocol (MCP) | 畸形回复挂起路径发生在 MCP 传输与工具调用之间。 |
| Workflow 回交后后台 Shell 与 MCP 服务器清理 | 集成 | Workflow 动态工作流工具 | 后台 Shell 与 MCP 服务器由 Workflow 代理生命周期管理。 |
| 子代理模型权限规则与后续消息边界 | 受边界约束 | 权限与沙箱边界 | 模型选择规则与后续消息边界受权限规则求值约束。 |
| PermissionRequest 钩子 Skill(name:*) 本地设置允许规则保存 | 受边界约束 | PermissionRequest / PermissionDenied | Skill 允许规则通过 PermissionRequest 钩子进入本地设置。 |
| Code Mode 命令运行中输入消息与 Esc 未答复边界 | 集成 | 会话恢复 Resume/Continue | 未答复消息与会话回合恢复状态衔接。 |
| 后台慢命令空输出与时限通知 | 集成 | TaskOutput 后台任务输出工具 | 后台命令输出与任务输出通知衔接。 |
| Code Mode 脚本停止后恢复丢失最后回复修复 | 集成 | 会话恢复 Resume/Continue | 脚本停止后的最后回复属于会话恢复路径。 |
| Remote Control 压缩期间空闲状态误报修复 | 集成 | Remote Control 跨设备会话遥控 | 压缩期间空闲状态由 Remote Control 宿主通道展示。 |
| 后台任务报告后 needs-input 状态保留修复 | 集成 | TaskOutput 后台任务输出工具 | 后台任务报告后会话待输入状态需要保留。 |
| Grep 空匹配、多行与非 UTF-8 文件编号修复 | 集成 | Grep 文件内容搜索工具 | Grep 编码、换行和行号规则挂到 Grep 工具。 |
| 全屏 Ctrl+R 历史选择器同时间戳重复行修复 | 集成 | 会话选择器 Session Picker | 历史选择器行去重展示属于会话选择界面。 |
| 工具输入超大列表与 Typed Array 拒绝边界 | 受边界约束 | MCP 外部工具与上下文接入 | 工具输入大小边界保护 MCP 与内置工具调用。 |
| 空输出或无 traceback 错误输出 Notebook 读取修复 | 集成 | NotebookEdit Jupyter 单元格编辑工具 | 空输出 Notebook 读取与单元格编辑工具衔接。 |
| Fork/Rewind 计划文件复制失败警告边界 | 集成 | MEMORY.md 记忆索引文件 | 计划文件复制失败警告挂到会话记忆文件体系。 |
| Artifact 邀请链接识别与接受提示修复 | 集成 | Artifact 制品发布工具 | 邀请链接接受流程属于 Artifact 制品分享。 |
| 临时盘满时沙箱 Bash 命令启动失败边界 | 受边界约束 | 权限与沙箱边界 | 临时盘满命令启动失败受沙箱文件规则约束。 |
| Electron 包装器启动 ELECTRON_RUN_AS_NODE 环境变量要求 | 依赖 | 文件编辑工具 Edit / Write / NotebookEdit | Electron/Node 启动包装环境与宿主编辑器进程衔接。 |
| Claude 网关 OIDC groups JSONPath 配置 | 集成 | claude gateway 自托管 Claude apps 网关服务 | OIDC 组 JSONPath 配置挂到 Claude apps 网关命令/配置体系。 |
| CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION 响应压缩开关 | 暴露能力 | MCP 外部工具与上下文接入 | 响应压缩开关影响工具与模型响应传输。 |
| 网关 OIDC 代理按 IdP 主机名连接开关 | 集成 | claude gateway 自托管 Claude apps 网关服务 | 网关代理按 IdP 主机名连接配置挂到网关体系。 |
| OTel gen_ai 用量、模型与操作命名事件 | 集成 | telemetry.resource_attributes 固定标签（网关/Desktop/登录会话） | gen_ai 用量、模型和操作命名挂到 OTel 资源属性体系。 |
| 无头运行推送通知首分钟活动状态修复 | 集成 | PushNotification 桌面/手机推送通知工具 | 无头活动状态修复挂到推送通知工具。 |
| Plugin | 归类为 | 插件清单 optionalDependencies 可选依赖声明 | TBox 类归类边 |
| Plugin | 归类为 | 插件更新中断残留目录与技能/组件缺失修复 | TBox 类归类边 |
| Plugin | 归类为 | 插件缓存 temp_* 临时目录堆积清理规则 | TBox 类归类边 |
| Tool | 归类为 | MCP 任务句柄长 ID（≤1024 字符）支持修复 | TBox 类归类边 |
| Tool | 归类为 | 本地/WebSocket MCP 畸形回复挂起超时修复 | TBox 类归类边 |
| Capability | 归类为 | Workflow 回交后后台 Shell 与 MCP 服务器清理 | TBox 类归类边 |
| PermissionBoundary | 归类为 | 子代理模型权限规则与后续消息边界 | TBox 类归类边 |
| PermissionBoundary | 归类为 | PermissionRequest 钩子 Skill(name:*) 本地设置允许规则保存 | TBox 类归类边 |
| Session | 归类为 | Code Mode 命令运行中输入消息与 Esc 未答复边界 | TBox 类归类边 |
| Capability | 归类为 | 后台慢命令空输出与时限通知 | TBox 类归类边 |
| Session | 归类为 | Code Mode 脚本停止后恢复丢失最后回复修复 | TBox 类归类边 |
| Channel | 归类为 | Remote Control 压缩期间空闲状态误报修复 | TBox 类归类边 |
| Session | 归类为 | 后台任务报告后 needs-input 状态保留修复 | TBox 类归类边 |
| Tool | 归类为 | Grep 空匹配、多行与非 UTF-8 文件编号修复 | TBox 类归类边 |
| Surface | 归类为 | 全屏 Ctrl+R 历史选择器同时间戳重复行修复 | TBox 类归类边 |
| Tool | 归类为 | 工具输入超大列表与 Typed Array 拒绝边界 | TBox 类归类边 |
| Tool | 归类为 | 空输出或无 traceback 错误输出 Notebook 读取修复 | TBox 类归类边 |
| MemoryFile | 归类为 | Fork/Rewind 计划文件复制失败警告边界 | TBox 类归类边 |
| IntegrationArtifact | 归类为 | Artifact 邀请链接识别与接受提示修复 | TBox 类归类边 |
| SecurityBoundary | 归类为 | 临时盘满时沙箱 Bash 命令启动失败边界 | TBox 类归类边 |
| IntegrationArtifact | 归类为 | Electron 包装器启动 ELECTRON_RUN_AS_NODE 环境变量要求 | TBox 类归类边 |
| Protocol | 归类为 | Claude 网关 OIDC groups JSONPath 配置 | TBox 类归类边 |
| Capability | 归类为 | CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION 响应压缩开关 | TBox 类归类边 |
| Protocol | 归类为 | 网关 OIDC 代理按 IdP 主机名连接开关 | TBox 类归类边 |
| IntegrationArtifact | 归类为 | OTel gen_ai 用量、模型与操作命名事件 | TBox 类归类边 |
| Tool | 归类为 | 无头运行推送通知首分钟活动状态修复 | TBox 类归类边 |
| Send-Now 快捷键：打断当前回合并发送排队消息 | 集成 | 代理回复排队送达与运行中斜杠命令延后执行 | Send-Now 快捷键作用于排队消息送达流程。 |
| plugin install --marketplace <source> 先注册市场再安装 | 捆绑 | 插件市场 marketplace.json 目录仓库 | 安装命令通过市场来源条目定位插件市场。 |
| AWS DynamoDB/Kinesis 账号端点经 Claude Tag 连接认证修复 | 受边界约束 | Amazon Web Services · Bedrock / Nova | AWS 连接端点认证受 AWS 账号与连接权限边界约束。 |
| 设置优先级栈：托管 > CLI/环境 > 项目本地 > 共享项目 > 用户设置 | 受边界约束 | 工作区信任范围：仓库根目录、目录起点与会话级主目录信任 | 设置优先级与工作区信任共同约束规则生效范围。 |
| 队友收件箱 ~/.claude/teams/{team-name}/inboxes/{agent-name}.json | 集成 | Team lead 团队主会话（协调者） | 队友收件箱服务于 Lead 协调的团队会话。 |
| 团队任务依赖：完成任务自动解除下游阻塞 | 集成 | 任务分派模式：Lead 指派与队友自认领 | 任务依赖与 Lead 指派/自认领模式配合维护共享任务列表。 |
| 队友权限提示不可代为同意：代理转达的批准视为不可信输入 | 受边界约束 | 工作区信任范围：仓库根目录、目录起点与会话级主目录信任 | 未信任目录与队友代理边界共同限制规则和同意来源。 |
| 单会话单团队边界：不可嵌套团队、不可转移 Lead、进程内队友不随会话恢复 | 受边界约束 | 队友权限提示不可代为同意：代理转达的批准视为不可信输入 | 团队结构边界与权限同意边界共同约束多代理协作。 |
| 检查点文件快照默认约 30 天保留期；过期快照缺失可导致还原失败 | 集成 | 检查点回溯 Checkpointing | 快照保留规则挂载到检查点回溯机制。 |
| 检查点文件快照默认约 30 天保留期；过期快照缺失可导致还原失败 | 受边界约束 | 检查点是会话级恢复，不替代 Git 版本控制 | 检查点快照只承担会话级恢复，长期历史仍由版本控制承担。 |
| auth login 保存失败退出码与诊断 | 集成 | claude auth login 登录命令（--email/--sso/--console） | 官方 changelog/文档条目挂载到既有分组。 |
| Read / @提及 / 压缩在无写入命名管道上的 20 秒超时 | 集成 | Artifact 制品发布工具 | 官方 changelog/文档条目挂载到既有分组。 |
| /permissions 拒绝启动即跳过的规则并说明原因 | 集成 | PermissionRequest 权限请求事件 | 官方 changelog/文档条目挂载到既有分组。 |
| /context 全屏输出精简与单位图例 | 集成 | /context all 确认已加载指令文件 | 官方 changelog/文档条目挂载到既有分组。 |
| /usage 在多历史会话场景的峰值内存与速度改进 | 集成 | /usage 连接中 MCP 工具调用记账修复 | 官方 changelog/文档条目挂载到既有分组。 |
| Code Mode 发布 Artifact 前读取制品并更新已有制品 | 集成 | Artifact 制品发布工具 | 官方 changelog/文档条目挂载到既有分组。 |
| 工具搜索完整展示适配窗口的长 MCP 工具描述 | 集成 | 文件搜索 Glob / Grep | 官方 changelog/文档条目挂载到既有分组。 |
| Linux 剪贴板图片读取失败提示安装 wl-clipboard 或 xclip | 集成 | 文件搜索 Glob / Grep | 官方 changelog/文档条目挂载到既有分组。 |
| Windows 多核本地目录 Glob 并行遍历与限时已发现结果返回 | 集成 | Glob 文件模式匹配工具 | 官方 changelog/文档条目挂载到既有分组。 |
| 代理/网关请求体积限制下长会话与 /compact 恢复改进 | 集成 | 检查点回溯 Checkpointing | 官方 changelog/文档条目挂载到既有分组。 |
| PromptHint hook 全屏页脚右侧标签存在时省略选中文本提示 | 集成 | PermissionRequest / PermissionDenied | 官方 changelog/文档条目挂载到既有分组。 |
| awsCredentialExport 10 分钟超时，不再永久等待 | 受边界约束 | 网络与外部服务边界 | 官方 changelog/文档条目挂载到既有分组。 |
| 语音口述输入 Tap-mode Voice Dictation | 集成 | SendFeedback 反馈草稿工具 | 官方 changelog/文档条目挂载到既有分组。 |
| Product | 归类为 | Managed Agents 托管代理 | TBox 类层级归类边。 |
| Capability | 归类为 | 用户级用户设置文件 ~/.claude/settings.json | TBox 类层级归类边。 |
| Capability | 归类为 | 共享项目设置 .claude/settings.json | TBox 类层级归类边。 |
| Capability | 归类为 | 项目本地设置 .claude/settings.local.json | TBox 类层级归类边。 |
| Capability | 归类为 | 托管设置 managed-settings.json / MDM / 控制台 | TBox 类层级归类边。 |
| Capability | 归类为 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | TBox 类层级归类边。 |
| Capability | 归类为 | 记忆保留与 transcript 清理扫描 | TBox 类层级归类边。 |
| Capability | 归类为 | 压缩后指令重读重注入机制 | TBox 类层级归类边。 |
| Capability | 归类为 | 按需记忆回读（文件工具触发） | TBox 类层级归类边。 |
| Capability | 归类为 | 记忆作用域：用户级 / 项目级 / 仓库 worktree 共享 | TBox 类层级归类边。 |
| Capability | 归类为 | Explore 只读探索子代理 | TBox 类层级归类边。 |
| Capability | 归类为 | Plan 计划研究子代理 | TBox 类层级归类边。 |
| Capability | 归类为 | General-purpose 通用子代理 | TBox 类层级归类边。 |
| Capability | 归类为 | 子代理定义（prompt/frontmatter 字段集） | TBox 类层级归类边。 |
| Capability | 归类为 | 子代理作用域：用户/项目/托管/插件/CLI 临时 | TBox 类层级归类边。 |
| Capability | 归类为 | 委派模式：自然语言 / @-mention / 会话级 --agent | TBox 类层级归类边。 |
| Capability | 归类为 | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | TBox 类层级归类边。 |
| Capability | 归类为 | Fork 模式与子代理等待开关 | TBox 类层级归类边。 |
| Capability | 归类为 | Claude Mods 插件深度行为修改机制 | TBox 类层级归类边。 |
| Capability | 归类为 | You should know 内置监督侧代理 | TBox 类层级归类边。 |
| Capability | 归类为 | agent.spawn 队友派生与代理状态查询 | TBox 类层级归类边。 |
| Capability | 归类为 | LLM 网关提示头（类/类型/时长/压缩标记） | TBox 类层级归类边。 |
| Capability | 归类为 | OpenTelemetry user_prompt prompt_text 字段 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP 断线通知与自动重连放弃提示 | TBox 类层级归类边。 |
| Capability | 归类为 | 按模型保存自动压缩窗口 | TBox 类层级归类边。 |
| Capability | 归类为 | 堆叠权限请求计数提示（如 2 of 5） | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 社区泄露源码事件背景（2026-03 npm source map） | TBox 类层级归类边。 |
| Capability | 归类为 | 未公开内部特性（社区传闻，官方文档未列） | TBox 类层级归类边。 |
| Capability | 归类为 | 系统提示词分段构建与缓存分界（社区逆向观察） | TBox 类层级归类边。 |
| Capability | 归类为 | 两段式自动审批分类器（社区逆向观察） | TBox 类层级归类边。 |
| Product | 归类为 | 社区第三方重实现项目（非 Anthropic 官方） | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 第三方客户端限制与请求校验（社区逆向观察） | TBox 类层级归类边。 |
| Capability | 归类为 | 权限规则求值顺序：deny → ask → allow | TBox 类层级归类边。 |
| Capability | 归类为 | 工具输入参数匹配规则 Tool(param:value) | TBox 类层级归类边。 |
| Capability | 归类为 | 权限规则通配符模式（* 与 :* 后缀） | TBox 类层级归类边。 |
| Capability | 归类为 | 附加工作目录权限范围 | TBox 类层级归类边。 |
| Capability | 归类为 | 命令行 --settings 会话级覆盖 | TBox 类层级归类边。 |
| Capability | 归类为 | 环境变量与设置键配对覆盖 | TBox 类层级归类边。 |
| Capability | 归类为 | 列表型设置键合并而非覆盖 | TBox 类层级归类边。 |
| Capability | 归类为 | 云会话设置可达范围 | TBox 类层级归类边。 |
| Capability | 归类为 | Team lead 团队主会话（协调者） | TBox 类层级归类边。 |
| Capability | 归类为 | Teammate 独立队友会话 | TBox 类层级归类边。 |
| Capability | 归类为 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | TBox 类层级归类边。 |
| Capability | 归类为 | Agent mailbox 消息邮箱（JSON 收件箱文件） | TBox 类层级归类边。 |
| Capability | 归类为 | 任务认领文件锁（防并发竞态） | TBox 类层级归类边。 |
| Capability | 归类为 | 队友上下文加载：项目上下文与派生提示，不带主会话历史 | TBox 类层级归类边。 |
| Capability | 归类为 | 队友角色复用子代理定义 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 检查点追踪边界：Bash/子代理/外部改动不完整还原 | TBox 类层级归类边。 |
| Capability | 归类为 | 托管模型约束：availableModels / deniedModels 锁定（model 默认值非锁） | TBox 类层级归类边。 |
| Capability | 归类为 | 多云仓库云会话仅读取 enabledPlugins 与 extraKnownMarketplaces | TBox 类层级归类边。 |
| Capability | 归类为 | 用户级设置 ~/.claude/settings.json | TBox 类层级归类边。 |
| Capability | 归类为 | 共享项目设置 .claude/settings.json | TBox 类层级归类边。 |
| Capability | 归类为 | 项目本地设置 .claude/settings.local.json | TBox 类层级归类边。 |
| Capability | 归类为 | 设置优先级栈：托管 > 命令行 > 项目本地 > 共享项目 > 用户 | TBox 类层级归类边。 |
| Capability | 归类为 | 列表型设置键合并而非整体覆盖 | TBox 类层级归类边。 |
| Capability | 归类为 | /config 配置菜单（主题/编辑器模式/verbose 等个人选项） | TBox 类层级归类边。 |
| Capability | 归类为 | fallbackModel 有序回退模型链 | TBox 类层级归类边。 |
| Capability | 归类为 | modelPicker 模型选择器列表与替换标志 | TBox 类层级归类边。 |
| Capability | 归类为 | modelSettings 分模型设置（与 effortLevel 联合解析） | TBox 类层级归类边。 |
| Capability | 归类为 | 托管设置优先级例外：限制性键可覆盖托管默认 | TBox 类层级归类边。 |
| Capability | 归类为 | 环境变量与设置键配对覆盖规则（非层级栈） | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP stdio 本地进程传输 | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP HTTP / SSE / WebSocket 远程传输 | TBox 类层级归类边。 |
| Capability | 归类为 | claude mcp add / add-json 配置命令 | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP roots/list 工作目录边界请求 | TBox 类层级归类边。 |
| Capability | 归类为 | stdio Server 断开时的进程信号收尾顺序 | TBox 类层级归类边。 |
| Capability | 归类为 | 插件捆绑 MCP 的工具名与作用域命名规则 | TBox 类层级归类边。 |
| Capability | 归类为 | claude mcp serve 将 Claude Code 自身作为 MCP Server | TBox 类层级归类边。 |
| Capability | 归类为 | --add-dir 附加工作目录授权 | TBox 类层级归类边。 |
| Capability | 归类为 | --advisor 服务端 advisor 工具模型指定 | TBox 类层级归类边。 |
| Capability | 归类为 | --safe-mode 全自定义禁用排障模式 | TBox 类层级归类边。 |
| Capability | 归类为 | --teammate-mode 队友显示模式（in-process/auto/tmux/iterm2） | TBox 类层级归类边。 |
| Capability | 归类为 | --system-prompt / --system-prompt-file / --system-prompt-snapshot | TBox 类层级归类边。 |
| Capability | 归类为 | --tools 内置工具允许清单限制 | TBox 类层级归类边。 |
| Capability | 归类为 | --no-session-persistence 关闭会话落盘 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 内置工具能力 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK Hooks 生命周期钩子 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 子代理派生能力 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 权限控制能力 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 会话持久与恢复能力 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 技能/命令/记忆自动加载 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 插件打包加载能力 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 实时流式响应接口 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 结构化输出接口 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 外接 MCP 工具能力 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 成本与用量追踪 | TBox 类层级归类边。 |
| AgentSDK | 归类为 | SDK 待办跟踪能力 | TBox 类层级归类边。 |
| CIIntegration | 归类为 | Action 交互模式（@claude 触发短语） | TBox 类层级归类边。 |
| CIIntegration | 归类为 | Action 自动化模式（prompt 输入直跑） | TBox 类层级归类边。 |
| CIIntegration | 归类为 | 触发者写权限检查 | TBox 类层级归类边。 |
| CIIntegration | 归类为 | 触发者人类身份检查（防机器人循环） | TBox 类层级归类边。 |
| CIIntegration | 归类为 | Action 常用输入参数集 | TBox 类层级归类边。 |
| CIIntegration | 归类为 | 定时计划工作流运行（cron schedule） | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | CI 凭证保密边界（GitHub Secrets） | TBox 类层级归类边。 |
| Capability | 归类为 | Hook matcher 匹配组过滤层 | TBox 类层级归类边。 |
| Capability | 归类为 | Hook 处理器类型：命令 / HTTP 端点 / MCP 工具 / 提示 / 代理 | TBox 类层级归类边。 |
| Capability | 归类为 | Hook 决策优先级 deny > defer > ask > allow | TBox 类层级归类边。 |
| Capability | 归类为 | Skill YAML frontmatter 字段集（name/description/shell/allowed-tools/disallowed-tools/agent 等） | TBox 类层级归类边。 |
| Capability | 归类为 | 压缩后技能保留预算（每技能前 5000 tokens / 合计 25000） | TBox 类层级归类边。 |
| Capability | 归类为 | 技能参数占位符 $ARGUMENTS | TBox 类层级归类边。 |
| Capability | 归类为 | disableBundledSkills 内置技能关闭设置 | TBox 类层级归类边。 |
| Capability | 归类为 | 项目级 MCP 配置 .mcp.json（团队共享与审批） | TBox 类层级归类边。 |
| Protocol | 归类为 | type: sdk 进程内 Server（仅 SDK 宿主应用可注册） | TBox 类层级归类边。 |
| Capability | 归类为 | MCP Server 来源 provenance（plugin/sdk/user/project 等） | TBox 类层级归类边。 |
| Capability | 归类为 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | TBox 类层级归类边。 |
| Capability | 归类为 | claude update 版本更新命令 | TBox 类层级归类边。 |
| Capability | 归类为 | claude install [version] 原生二进制安装/重装 | TBox 类层级归类边。 |
| Capability | 归类为 | claude auth login 登录命令（--email/--sso/--console） | TBox 类层级归类边。 |
| Capability | 归类为 | claude auth logout 登出命令 | TBox 类层级归类边。 |
| Capability | 归类为 | claude auth status 认证状态 JSON 查询 | TBox 类层级归类边。 |
| Capability | 归类为 | claude agents 代理视图（后台会话监控与派发） | TBox 类层级归类边。 |
| Capability | 归类为 | claude attach 附加到后台会话 | TBox 类层级归类边。 |
| Capability | 归类为 | claude auto-mode defaults 内置分类规则导出 | TBox 类层级归类边。 |
| Capability | 归类为 | claude auto-mode reset 分类配置重置 | TBox 类层级归类边。 |
| Capability | 归类为 | claude daemon logs 后台监督进程日志跟随 | TBox 类层级归类边。 |
| Capability | 归类为 | claude daemon run 前台运行监督进程 | TBox 类层级归类边。 |
| Capability | 归类为 | claude daemon status 监督进程状态诊断 | TBox 类层级归类边。 |
| Capability | 归类为 | claude daemon stop 停止监督进程 | TBox 类层级归类边。 |
| Capability | 归类为 | claude doctor 安装与设置只读诊断 | TBox 类层级归类边。 |
| Capability | 归类为 | claude import 跨代理配置导入 | TBox 类层级归类边。 |
| Capability | 归类为 | claude logs 后台会话近期输出查询 | TBox 类层级归类边。 |
| Capability | 归类为 | claude mcp login MCP Server OAuth 登录 | TBox 类层级归类边。 |
| Capability | 归类为 | claude mcp logout 清除 MCP Server OAuth 凭证 | TBox 类层级归类边。 |
| Capability | 归类为 | claude respawn 重启后台会话 | TBox 类层级归类边。 |
| Capability | 归类为 | claude stop / kill 停止后台会话 | TBox 类层级归类边。 |
| Capability | 归类为 | claude self-hosted-runner 自托管环境注册进程 | TBox 类层级归类边。 |
| Capability | 归类为 | claude setup-token CI/脚本长生命周期令牌生成 | TBox 类层级归类边。 |
| Capability | 归类为 | claude ultrareview 非交互代码审查 | TBox 类层级归类边。 |
| Capability | 归类为 | claude gateway 自托管 Claude apps 网关服务 | TBox 类层级归类边。 |
| Capability | 归类为 | 定位相关代码（探索式窄化提问流程） | TBox 类层级归类边。 |
| Capability | 归类为 | 笔记与非代码目录工作流 | TBox 类层级归类边。 |
| Capability | 归类为 | 定时任务四类落点选择（云端/桌面/CI/会话内 loop） | TBox 类层级归类边。 |
| Capability | 归类为 | 托管优先级例外：限制性值覆盖托管设置 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 受保护路径（.git / .claude 目录）写入限制 | TBox 类层级归类边。 |
| Capability | 归类为 | Agent Teams 实验开关 CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS | TBox 类层级归类边。 |
| Capability | 归类为 | 代理面板：队友选择/消息/空闲折叠显示 | TBox 类层级归类边。 |
| Capability | 归类为 | 任务分派模式：Lead 指派与队友自认领 | TBox 类层级归类边。 |
| Capability | 归类为 | Mailbox 条目格式校验与写失败语义 | TBox 类层级归类边。 |
| Capability | 归类为 | 团队本地存储布局：config.json 与 tasks 目录 | TBox 类层级归类边。 |
| Capability | 归类为 | 会话与 PR 关联及 --from-pr 恢复 | TBox 类层级归类边。 |
| Capability | 归类为 | @ 文件/目录/MCP 资源引用语法与限制 | TBox 类层级归类边。 |
| Capability | 归类为 | 队友模型选择优先级（派生提示指定优先） | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP Server 注册作用域（local/project/user）与配置文件 | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP OAuth 浏览器登录流程与静态 Token Header 备选 | TBox 类层级归类边。 |
| ModelService | 归类为 | 网关 Bedrock assume_role 跨账号 IAM 角色 | TBox 类层级归类边。 |
| ModelService | 归类为 | 网关 Bedrock 上游 guardrail {id,version} 绑定 | TBox 类层级归类边。 |
| Capability | 归类为 | settings attribution:false 隐藏提交与 PR 署名 | TBox 类层级归类边。 |
| Capability | 归类为 | Remote 会话 Fast mode（host 设置或 /fast） | TBox 类层级归类边。 |
| Capability | 归类为 | claude plugin eval 插件评测套件运行 | TBox 类层级归类边。 |
| Capability | 归类为 | /output-style 输出风格列表与切换 | TBox 类层级归类边。 |
| Capability | 归类为 | Bash 工具结果附带文件改动 diff（bashEditDiffEnabled） | TBox 类层级归类边。 |
| Capability | 归类为 | OTel 指标事件仓库属性标记 OTEL_METRICS_INCLUDE_REPOSITORY | TBox 类层级归类边。 |
| Capability | 归类为 | maxEffortLevel 设置限制努力级别上限 | TBox 类层级归类边。 |
| Capability | 归类为 | --system-prompt-snapshot off 每请求新鲜渲染提示词 | TBox 类层级归类边。 |
| Capability | 归类为 | 子代理 omitClaudeMd 跳过用户/项目/本地 CLAUDE.md | TBox 类层级归类边。 |
| RepositoryArtifact | 归类为 | 原生安装脚本（install.sh / install.ps1 / install.cmd） | TBox 类层级归类边。 |
| RepositoryArtifact | 归类为 | Homebrew 安装渠道（claude-code / claude-code@latest cask） | TBox 类层级归类边。 |
| RepositoryArtifact | 归类为 | WinGet 安装渠道（Anthropic.ClaudeCode） | TBox 类层级归类边。 |
| Capability | 归类为 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | TBox 类层级归类边。 |
| Capability | 归类为 | 频道插件白名单与托管开关（channelsEnabled / allowedChannelPlugins） | TBox 类层级归类边。 |
| Capability | 归类为 | 频道权限提示远程转发（permission relay） | TBox 类层级归类边。 |
| Capability | 归类为 | CLI 管道非交互批处理（-p 输入流串联） | TBox 类层级归类边。 |
| Capability | 归类为 | @ 文件引用关闭开关（CLAUDE_CODE_DISABLE_FILE_MENTIONS） | TBox 类层级归类边。 |
| Capability | 归类为 | 基于文档的自身能力问答（/powerup 交互课程） | TBox 类层级归类边。 |
| Capability | 归类为 | MCP 状态：已连接但工具列表获取失败 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP 状态：项目内禁用（disabledMcpServers） | TBox 类层级归类边。 |
| Capability | 归类为 | MCP 状态：被企业托管策略阻止 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP 配置条目字段：HTTP url / stdio command+args | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE.md 写入范围原则：只记录代码读不到的信息 | TBox 类层级归类边。 |
| Capability | 归类为 | 具体提示词写法：文件、症状、验收标准前置 | TBox 类层级归类边。 |
| Capability | 归类为 | 推理强度由 effort level 控制，普通措辞不提升档位 | TBox 类层级归类边。 |
| Capability | 归类为 | .worktreeinclude 工作tree复制文件清单 | TBox 类层级归类边。 |
| Capability | 归类为 | /batch 大规模机械改动拆分工作流 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 市场分层：官方 / 社区 / 第三方 | TBox 类层级归类边。 |
| Capability | 归类为 | 插件加载三层：设置清单 / 磁盘缓存 / 会话加载 | TBox 类层级归类边。 |
| Capability | 归类为 | 插件安装作用域：用户 / 项目 / 本地 | TBox 类层级归类边。 |
| Capability | 归类为 | 插件上下文占用与用量计费 | TBox 类层级归类边。 |
| Capability | 归类为 | 指令确定性分层：模型决策 vs harness 强制 | TBox 类层级归类边。 |
| Capability | 归类为 | /goal 目标条件检查（独立模型逐轮校验完成条件） | TBox 类层级归类边。 |
| Capability | 归类为 | Stop Hook 强制收尾检查（退出码 2 送回继续） | TBox 类层级归类边。 |
| Capability | 归类为 | /code-review 独立子代理评审（未见对话历史） | TBox 类层级归类边。 |
| Capability | 归类为 | 无人值守运行五项前置检查 | TBox 类层级归类边。 |
| Capability | 归类为 | 回合数与花费上限（--max-turns / --max-budget-usd / spend limit） | TBox 类层级归类边。 |
| Capability | 归类为 | ultrathink 单回合深度推理提示词 | TBox 类层级归类边。 |
| Capability | 归类为 | 可运行的 pass/fail 自检闭环（测试/构建退出码/lint/截图比对） | TBox 类层级归类边。 |
| Capability | 归类为 | 频道 Webhook 接收：CI/错误追踪/部署流水线事件推入会话 | TBox 类层级归类边。 |
| Capability | 归类为 | /powerup 交互式功能演示课程 | TBox 类层级归类边。 |
| Capability | 归类为 | Monorepo / 大型仓库概览流程 | TBox 类层级归类边。 |
| Capability | 归类为 | 错误复现与堆栈追踪工作流 | TBox 类层级归类边。 |
| Capability | 归类为 | 小步可测重构工作流 | TBox 类层级归类边。 |
| Capability | 归类为 | 边界条件测试补全工作流 | TBox 类层级归类边。 |
| Capability | 归类为 | GitLab MR 创建（glab mr create） | TBox 类层级归类边。 |
| Capability | 归类为 | 图片上下文三种附加方式 | TBox 类层级归类边。 |
| Capability | 归类为 | 文档补全风格指定工作流 | TBox 类层级归类边。 |
| Capability | 归类为 | 设置文件 env 块（普通键，走优先级栈） | TBox 类层级归类边。 |
| Capability | 归类为 | 环境变量与设置键配对覆盖规则 | TBox 类层级归类边。 |
| Capability | 归类为 | 托管优先级例外：disableClaudeAiConnectors | TBox 类层级归类边。 |
| Capability | 归类为 | 托管模型锁定 availableModels / deniedModels | TBox 类层级归类边。 |
| Capability | 归类为 | 宿主嵌入应用模型配置覆盖（PROVIDER_MANAGED_BY_HOST） | TBox 类层级归类边。 |
| Capability | 归类为 | ~/.claude.json 全局自持状态文件 | TBox 类层级归类边。 |
| Capability | 归类为 | isolatePeerMachines 跨机器会话隔离提示 | TBox 类层级归类边。 |
| Capability | 归类为 | language 响应语言设置键 | TBox 类层级归类边。 |
| Capability | 归类为 | theme 界面颜色主题键 | TBox 类层级归类边。 |
| Capability | 归类为 | timeFormat 界面时间格式键 | TBox 类层级归类边。 |
| Capability | 归类为 | verbose 完整工具输出键 | TBox 类层级归类边。 |
| Capability | 归类为 | viewMode 会话视图模式键 | TBox 类层级归类边。 |
| Capability | 归类为 | editorMode 输入键绑定模式 | TBox 类层级归类边。 |
| Capability | 归类为 | skillOverrides 技能可见性覆盖键 | TBox 类层级归类边。 |
| Capability | 归类为 | syncClaudeAiSkills 账号技能同步开关 | TBox 类层级归类边。 |
| Capability | 归类为 | allowedChannelPlugins 频道插件白名单键 | TBox 类层级归类边。 |
| Capability | 归类为 | blockedMarketplaces 插件市场屏蔽名单 | TBox 类层级归类边。 |
| Capability | 归类为 | modelSettings 分模型条目字段（effortLevel/maxEffortLevel/autoCompactWindow） | TBox 类层级归类边。 |
| Capability | 归类为 | PR 描述完善与风险提示流程 | TBox 类层级归类边。 |
| Capability | 归类为 | 图片拖放/粘贴/路径三种附加方式细节 | TBox 类层级归类边。 |
| Capability | 归类为 | @ 引用 token 预算与大小上限 | TBox 类层级归类边。 |
| Capability | 归类为 | @ 引用不触发 PreToolUse Hook 的边界 | TBox 类层级归类边。 |
| Capability | 归类为 | 计划模式会话内切换（Shift+Tab） | TBox 类层级归类边。 |
| Capability | 归类为 | crossSessionInbound 跨会话入站接收档位 | TBox 类层级归类边。 |
| Capability | 归类为 | syncClaudeAiPlugins 与 claude.ai 插件同步开关 | TBox 类层级归类边。 |
| Capability | 归类为 | enableArtifact / disableArtifact Artifact 工具开关 | TBox 类层级归类边。 |
| Capability | 归类为 | autoMode.classifyAllShell 全部 shell 命令分类开关 | TBox 类层级归类边。 |
| Capability | 归类为 | remoteControlAtStartup 启动时遥控连接开关 | TBox 类层级归类边。 |
| Capability | 归类为 | useAutoModeDuringPlan 计划模式内自动模式开关 | TBox 类层级归类边。 |
| Capability | 归类为 | advisorModel 服务端顾问模型配置 | TBox 类层级归类边。 |
| Capability | 归类为 | 云会话设置可达范围规则 | TBox 类层级归类边。 |
| Capability | 归类为 | Code Mode 代码模式（实验特性，JS 批量工具调用） | TBox 类层级归类边。 |
| Capability | 归类为 | Code Mode 限制：恢复条件、长代码十分钟上限、Hooks 默认拒绝 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CODE_EXPERIMENTAL_CODE_MODE 环境变量开关 | TBox 类层级归类边。 |
| Capability | 归类为 | disableClaudeAiConnectors 托管例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | enableArtifact / disableArtifact Artifact 工具开关例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | isolatePeerMachines 对等机器隔离例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | blockReadsOutsideWorkingDirectories 工作区外读阻断例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | denyInsteadOfPrompting 例外键（用户/命令行作用域） | TBox 类层级归类边。 |
| Capability | 归类为 | autoMode.classifyAllShell 全 Shell 分类例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | remoteControlAtStartup 启动遥控例外键（项目/本地作用域） | TBox 类层级归类边。 |
| Capability | 归类为 | crossSessionInbound 跨会话入站严格值例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | useAutoModeDuringPlan 计划模式 auto 例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | syncClaudeAiSkills 技能同步例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | syncClaudeAiPlugins 插件同步例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | maxEffortLevel 推理强度上限最低值例外键 | TBox 类层级归类边。 |
| Capability | 归类为 | 宿主嵌入应用模型配置覆盖（CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST） | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP 服务器发现缓存（cached 状态） | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP list_changed 动态工具更新通知 | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP Apps UI 资源（ui:// URI / HTML profile） | TBox 类层级归类边。 |
| Capability | 归类为 | MCP 工具搜索阈值模式 ENABLE_TOOL_SEARCH=auto / auto:N | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP SDK 代际与协议协商变量 MCP_SDK_GENERATION / MCP_PROTOCOL_NEGOTIATION | TBox 类层级归类边。 |
| Capability | 归类为 | 代码库概览：宽泛提问到窄化组件的探索顺序 | TBox 类层级归类边。 |
| Capability | 归类为 | PR 创建：变更摘要 → 生成 PR → 评审完善描述与风险提示 | TBox 类层级归类边。 |
| Capability | 归类为 | 委派研究给子代理：只回传结论以保持主上下文清洁 | TBox 类层级归类边。 |
| Capability | 归类为 | /config 选项落盘位置分流（用户设置 / 项目本地 / 全局状态文件） | TBox 类层级归类边。 |
| Capability | 归类为 | /model 选择器 s 键切换不保存为用户默认 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES 超时重发上限 | TBox 类层级归类边。 |
| Capability | 归类为 | 会话中途切模型 set_model / Agent SDK setModel 窗口沿用修复 | TBox 类层级归类边。 |
| Capability | 归类为 | telemetry.resource_attributes 固定标签（网关/Desktop/登录会话） | TBox 类层级归类边。 |
| Capability | 归类为 | /insights 自动模式权限提示估算建议 | TBox 类层级归类边。 |
| Capability | 归类为 | Artifact 同时可监听发布数量上限（5 → 10） | TBox 类层级归类边。 |
| Capability | 归类为 | 设置文件严格 JSON 语法与 Settings Error 报告 | TBox 类层级归类边。 |
| Capability | 归类为 | 托管来源合并规则（availableModels 等列表不跨托管源合并） | TBox 类层级归类边。 |
| Capability | 归类为 | 仓库共享设置文件的作用域键限制 | TBox 类层级归类边。 |
| Capability | 归类为 | Cowork 桌面会话策略读取规则 | TBox 类层级归类边。 |
| Capability | 归类为 | 云会话线程设置可达范围 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CONFIG_DIR 自定义配置目录 | TBox 类层级归类边。 |
| Capability | 归类为 | 错误修复流程：复现命令与堆栈追踪输入 | TBox 类层级归类边。 |
| Capability | 归类为 | 小步可测重构流程与向后兼容要求 | TBox 类层级归类边。 |
| Capability | 归类为 | 测试生成匹配项目既有模式与边界用例 | TBox 类层级归类边。 |
| Capability | 归类为 | 笔记与非代码目录工作流 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CODE_DISABLE_WEB_FETCH 关闭 WebFetch 工具开关 | TBox 类层级归类边。 |
| Capability | 归类为 | claude --desktop 在当前目录或指定会话打开桌面应用 | TBox 类层级归类边。 |
| Capability | 归类为 | maxProseWidth 宽终端正文宽度上限 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CODE_MAX_MCP_DESCRIPTION_LENGTH MCP 描述长度上限 | TBox 类层级归类边。 |
| Capability | 归类为 | load_test_mode 网关配置块（请求构造签名但不发上游） | TBox 类层级归类边。 |
| Capability | 归类为 | store.readiness_grace_seconds 网关就绪宽限时长 | TBox 类层级归类边。 |
| Capability | 归类为 | x-claude-code-prompt-id 网关提示头（按用户提示分组请求） | TBox 类层级归类边。 |
| Capability | 归类为 | tool.output OTel span 事件纳入 MCP/WebFetch/WebSearch 输出 | TBox 类层级归类边。 |
| Capability | 归类为 | hook_execution_complete 事件记录 Hook 输出体积与超限落盘数 | TBox 类层级归类边。 |
| Capability | 归类为 | /doctor prompt-audit（别名 /checkup prompt-audit）提示词审计 | TBox 类层级归类边。 |
| Capability | 归类为 | 启动通知与 /status、doctor 中被忽略的遥测变量清单 | TBox 类层级归类边。 |
| ModelService | 归类为 | Mantle 上游提供商（Amazon Bedrock Mantle 端点） | TBox 类层级归类边。 |
| ModelService | 归类为 | Claude Opus 5.5（claude-opus-5-5，默认 Opus 模型） | TBox 类层级归类边。 |
| Capability | 归类为 | Troubleshooting 常见问题排障指南 | TBox 类层级归类边。 |
| Capability | 归类为 | 宿主嵌入 managedSettings 策略选项（SDK 传入） | TBox 类层级归类边。 |
| Capability | 归类为 | Cowork 桌面会话策略读取与 requireCoworkFullVmSandbox | TBox 类层级归类边。 |
| Capability | 归类为 | 仓库共享设置键的信任门禁（allow/additionalDirectories/marketplace/env） | TBox 类层级归类边。 |
| Capability | 归类为 | MCP bareElicitationCapability 配置项（URL 提示兼容） | TBox 类层级归类边。 |
| Capability | 归类为 | 插件安装/启停菜单关闭即生效，无需 /reload-plugins | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CODE_GATEWAY_MODEL_DISCOVERY_TIMEOUT_MS 网关模型发现超时 | TBox 类层级归类边。 |
| Capability | 归类为 | 代理视图 n:<text> 名称与任务过滤（Enter 最佳匹配） | TBox 类层级归类边。 |
| Capability | 归类为 | 后台命令时限仅无人值守会话（-p/SDK/CI/云）适用 | TBox 类层级归类边。 |
| Capability | 归类为 | 中断行提示：ctrl+enter 排队消息后的替代操作提示 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP alwaysLoad:false 服务器首回合不阻塞等待 | TBox 类层级归类边。 |
| Capability | 归类为 | DISABLE_DOCTOR_COMMAND 关闭 /doctor 命令 | TBox 类层级归类边。 |
| Capability | 归类为 | 托管 model 为起始默认而非锁定；锁定键 availableModels/deniedModels | TBox 类层级归类边。 |
| Capability | 归类为 | 设置文件 env 块为普通键、走优先级栈 | TBox 类层级归类边。 |
| Capability | 归类为 | 进程内存上限分类排除（CLAUDE_CODE_TOOL_MEMORY_CGROUP_EXCLUDE） | TBox 类层级归类边。 |
| Capability | 归类为 | Glob 对 .gitignore 的忽略开关（CLAUDE_CODE_GLOB_NO_IGNORE） | TBox 类层级归类边。 |
| Capability | 归类为 | Task 跟踪工具模型可用性与 TodoWrite 回退开关 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP Apps UI 资源（宿主应用渲染页面，不列入资源枚举） | TBox 类层级归类边。 |
| Capability | 归类为 | 托管设置来源：managed-settings.json / MDM / 服务端控制台 / 宿主 SDK | TBox 类层级归类边。 |
| Capability | 归类为 | 环境变量与设置键配对覆盖规则（非优先级层级） | TBox 类层级归类边。 |
| Capability | 归类为 | 云会话设置可达范围（项目线程 / 多仓库 / 用户本地排除） | TBox 类层级归类边。 |
| Capability | 归类为 | 列表型设置键跨作用域合并规则 | TBox 类层级归类边。 |
| Capability | 归类为 | 任务跟踪工具模型可用性与 opt-in 开关 | TBox 类层级归类边。 |
| Capability | 归类为 | enforceAvailableModels 默认选择受允许列表约束 | TBox 类层级归类边。 |
| Capability | 归类为 | fastMode 快速模式开关设置键 | TBox 类层级归类边。 |
| Capability | 归类为 | modelOverrides 模型 ID 到提供商 ID 映射 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CODE_USE_POWERSHELL_TOOL PowerShell 工具开关 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CODE_ENABLE_TODO_TOOLS 任务工具跨模型开启变量 | TBox 类层级归类边。 |
| Capability | 归类为 | Bash/PowerShell 输出流式落盘与读回限额 | TBox 类层级归类边。 |
| Capability | 归类为 | Mods $.ui.selection() 全屏选中文本读取 | TBox 类层级归类边。 |
| Capability | 归类为 | 云会话内置 gh api（无 GitHub CLI 镜像） | TBox 类层级归类边。 |
| Capability | 归类为 | 工具调用中 MCP 追加 OAuth 作用域的重新授权提示 | TBox 类层级归类边。 |
| Capability | 归类为 | /code-review --max-findings 发现条数上限参数 | TBox 类层级归类边。 |
| Capability | 归类为 | 代理视图会话查找与分组跳转快捷键（可重绑定） | TBox 类层级归类边。 |
| Capability | 归类为 | self-hosted-runner --drain-marker-file 排空标记文件 | TBox 类层级归类边。 |
| Capability | 归类为 | modelPricing / 网关 pricing 倍率（multiplier ≤10） | TBox 类层级归类边。 |
| Capability | 归类为 | ReportFindings 发现条目分类 slug（correctness / test-coverage） | TBox 类层级归类边。 |
| Capability | 归类为 | SendMessage 可选 summary 一行预览（≤200 字符截断） | TBox 类层级归类边。 |
| Capability | 归类为 | SendUserFile display 呈现模式（render / attach / 默认按类型） | TBox 类层级归类边。 |
| Capability | 归类为 | WebFetch 超时截止与 CLAUDE_CODE_WEBFETCH_DEADLINE_MS | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 网关访问控制 allow_cidrs 与公网地址告警 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | gatewayInternalNetworks 托管设置放行组织公网 IPv4 段 | TBox 类层级归类边。 |
| Capability | 归类为 | self-hosted-runner --remove-session-state 会话目录清理 | TBox 类层级归类边。 |
| Capability | 归类为 | auth status --json 输出 configDirectory 字段 | TBox 类层级归类边。 |
| Capability | 归类为 | 插件命令 --json 输出与 errorDetails/noteDetails 行字段 | TBox 类层级归类边。 |
| Capability | 归类为 | 已发布 Artifact 浏览器标签页图标由 Claude 按页面选择 | TBox 类层级归类边。 |
| Capability | 归类为 | plugin validate 的 MCP 服务器检查（静默丢弃/未声明引用/不安全 URL） | TBox 类层级归类边。 |
| Capability | 归类为 | /skills /mcp /plugin 已安装列表全屏滚动条 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP OAuth 本地回调端口绑定失败处理 | TBox 类层级归类边。 |
| Capability | 归类为 | /compact 与自动压缩对 $ 序列文本的摘要修复 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 工作负载身份联邦 profile 共享 jti 复用 401 修复 | TBox 类层级归类边。 |
| Capability | 归类为 | 服务端分类器默认自动模式（auto mode server-side classifier） | TBox 类层级归类边。 |
| Capability | 归类为 | VS Code /plan 计划模式命令 | TBox 类层级归类边。 |
| Capability | 归类为 | Slack 线程原生状态指示与停止按钮 | TBox 类层级归类边。 |
| Capability | 归类为 | 保留名称插件市场注册守卫 | TBox 类层级归类边。 |
| Capability | 归类为 | redacted_thinking 块无效时丢弃并重试一次 | TBox 类层级归类边。 |
| Capability | 归类为 | 压缩摘要被拒时回退模型重试 | TBox 类层级归类边。 |
| Capability | 归类为 | --bare 会话登录凭据保护 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP URL 提示等待“完成后继续”确认 | TBox 类层级归类边。 |
| Capability | 归类为 | 自托管 runner 生命周期钩子 Git 协议白名单 | TBox 类层级归类边。 |
| Capability | 归类为 | Remote Control 过期服务端凭据自动恢复 | TBox 类层级归类边。 |
| Capability | 归类为 | Bash 权限提示简短原因 | TBox 类层级归类边。 |
| Capability | 归类为 | managed_settings_resolved OTel 事件（托管设置来源与策略状态） | TBox 类层级归类边。 |
| Capability | 归类为 | 网关 Postgres 连接超时 store.connect_timeout_seconds | TBox 类层级归类边。 |
| Capability | 归类为 | 遥测 enduser.sub IdP 主体标识 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CODE_MCP_STARTUP_WAIT_MS 首轮 MCP 等待上限 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP 403 insufficient_scope 错误命名缺失权限 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 托管 Hook URL / 环境变量 / 渠道插件不可读时默认拒绝 | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP 2026-07-28 协议 URL-mode 引导 | TBox 类层级归类边。 |
| Capability | 归类为 | 全屏队友/代理消息点击展开（click-to-expand） | TBox 类层级归类边。 |
| Capability | 归类为 | claudeCode.lockEditorGroups 编辑器组锁定开关 | TBox 类层级归类边。 |
| Capability | 归类为 | 云端 Routine 连接缺失时跳过并 72 小时重试 | TBox 类层级归类边。 |
| Capability | 归类为 | 云会话 diff 视图“Compare against”分支选择器 | TBox 类层级归类边。 |
| Capability | 归类为 | Claude Tag Guests 访客作用域设置（Inherit/Allow/Channel only/Restrict） | TBox 类层级归类边。 |
| Capability | 归类为 | Slack 实时进度清单字符上限与重发节流 | TBox 类层级归类边。 |
| Capability | 归类为 | 代码审查发现条目措辞规范（受影响方/问题位置/修复前置） | TBox 类层级归类边。 |
| Capability | 归类为 | 组织限额跳过审查的检查运行卡片与 PR 评论说明 | TBox 类层级归类边。 |
| Capability | 归类为 | 代码审查启动期瞬时失败等待重试 | TBox 类层级归类边。 |
| Capability | 归类为 | SDK 会话早退时延迟工具调用与已完成结果保留修复 | TBox 类层级归类边。 |
| Capability | 归类为 | 长时工具调用转后台后保留最新 MCP 进度通知 | TBox 类层级归类边。 |
| Capability | 归类为 | 无状态远程 MCP Server 瞬时 404 后的可用性恢复 | TBox 类层级归类边。 |
| Capability | 归类为 | 模型选择器跟随 ANTHROPIC_DEFAULT_HAIKU_MODEL 固定版本 | TBox 类层级归类边。 |
| Capability | 归类为 | 模型回退期间动态工作流各代理模型一致性修复 | TBox 类层级归类边。 |
| Capability | 归类为 | --plugin-dir 加载失败条目携带目录路径 | TBox 类层级归类边。 |
| Capability | 归类为 | claude mcp serve 下 Agent 工具可用子代理类型修复 | TBox 类层级归类边。 |
| Capability | 归类为 | 云会话首轮不等待 alwaysLoad:false 的 stdio MCP Server | TBox 类层级归类边。 |
| Capability | 归类为 | You should know 备注按决策归属切换人称 | TBox 类层级归类边。 |
| Capability | 归类为 | Artifact 数据库写入超限错误提示容量与释放方式 | TBox 类层级归类边。 |
| Capability | 归类为 | 自托管 runner 内置 gh api 拒绝命令的等价命令打印与分页跟随 | TBox 类层级归类边。 |
| Capability | 归类为 | Remote Control 服务端凭据过期期间会话保持连接 | TBox 类层级归类边。 |
| Capability | 归类为 | 后台命令时限仅适用于无人值守会话 | TBox 类层级归类边。 |
| Capability | 归类为 | 组织关闭用量额度请求时 /usage-credits 提示适配 | TBox 类层级归类边。 |
| Capability | 归类为 | effortSlider 快捷键动作（decrease/increase/toggleUltracode） | TBox 类层级归类边。 |
| Capability | 归类为 | /rate-limit-options 用量限制命令入口 | TBox 类层级归类边。 |
| Capability | 归类为 | /mcp reconnect all 交互式终端批量重连命令 | TBox 类层级归类边。 |
| Capability | 归类为 | 网关花费限额美元字段（used_usd/limit_usd/period） | TBox 类层级归类边。 |
| ModelService | 归类为 | Claude Sonnet 5.5（claude-sonnet-5-5）默认模型条目 | TBox 类层级归类边。 |
| ModelService | 归类为 | 会话中途切换模型后输出限额与压缩窗口沿用修复 | TBox 类层级归类边。 |
| Capability | 归类为 | Remote Control 附件下载失败重试（最多两次） | TBox 类层级归类边。 |
| Capability | 归类为 | 会话中途关闭 MCP 服务器后工具残留修复 | TBox 类层级归类边。 |
| Protocol | 归类为 | MCP 列表输出转义字符与换行清理修复 | TBox 类层级归类边。 |
| Capability | 归类为 | 子代理 autoCompactWindow 前置字段（100k–1M tokens） | TBox 类层级归类边。 |
| Capability | 归类为 | 子代理 prompt / initialPrompt 定义输入字段 | TBox 类层级归类边。 |
| Capability | 归类为 | 子代理 description 合并超 15k tokens 启动警告 | TBox 类层级归类边。 |
| Capability | 归类为 | --agents 非交互 JSON 文件路径与空 prompt 定义 | TBox 类层级归类边。 |
| ModelService | 归类为 | OpenAI GPT / Codex Model Service | TBox 类层级归类边。 |
| ModelService | 归类为 | Google Gemini Model Service | TBox 类层级归类边。 |
| ModelService | 归类为 | Kimi Model Service | TBox 类层级归类边。 |
| ModelService | 归类为 | Qwen Model Service on DashScope / Model Studio | TBox 类层级归类边。 |
| ModelService | 归类为 | DeepSeek Model Service | TBox 类层级归类边。 |
| ModelService | 归类为 | GLM Model Service on Zhipu Open Platform | TBox 类层级归类边。 |
| ModelService | 归类为 | Tencent Hunyuan Model Service | TBox 类层级归类边。 |
| ModelService | 归类为 | MiniMax M-Series Model Service | TBox 类层级归类边。 |
| ModelService | 归类为 | Doubao Model Service on Volcengine Ark | TBox 类层级归类边。 |
| Capability | 归类为 | Background subagent 后台子代理 | TBox 类层级归类边。 |
| Capability | 归类为 | Foreground subagent 前台子代理 | TBox 类层级归类边。 |
| Capability | 归类为 | Managed subagent 组织托管子代理定义 | TBox 类层级归类边。 |
| Capability | 归类为 | Sibling roster 兄弟代理名册 | TBox 类层级归类边。 |
| Capability | 归类为 | statusline-setup 内置状态行配置代理 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP 服务器提供的技能（beta，/ 菜单显示为 server:skill） | TBox 类层级归类边。 |
| Capability | 归类为 | 其他会话挂起消息提示新增 “Always deliver” 送达选项 | TBox 类层级归类边。 |
| Capability | 归类为 | OpenTelemetry assistant_response 事件记录 SendUserMessage / Cowork 消息工具发出的文本 | TBox 类层级归类边。 |
| Capability | 归类为 | 会话部分内容未能保存时 VS Code / Desktop Code 标签页警告，提示用 /compact 保存 | TBox 类层级归类边。 |
| Capability | 归类为 | 恢复会话时早期消息未加载的提示（VS Code / Desktop Code 标签页） | TBox 类层级归类边。 |
| Capability | 归类为 | 定时任务文案由 routine / cloud schedule 更名为 cloud scheduled task；/routines 仍可用 | TBox 类层级归类边。 |
| Capability | 归类为 | 移动端或 claude.ai 切换模型时保留上一模型已保存的 effort 级别 | TBox 类层级归类边。 |
| Capability | 归类为 | 终端 /feedback 草稿默认打开 Not now，上方单独列出仅发送报告或附带 transcript 的行 | TBox 类层级归类边。 |
| Capability | 归类为 | 自托管 runner CLAUDE_CODE_OAUTH_TOKEN 前缀可结束于 oat02-（原有 oat01-） | TBox 类层级归类边。 |
| Capability | 归类为 | 自动模式子代理回报专用 hand-back 调用 | TBox 类层级归类边。 |
| Protocol | 归类为 | type: sdk MCP 条目跳过并告警规则 | TBox 类层级归类边。 |
| Capability | 归类为 | 远端会话图片发送缩放副本与上传超时修复 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 托管设置文件不可读时告警并启动边界 | TBox 类层级归类边。 |
| RepositoryArtifact | 归类为 | 插件市场安装更新遵循 GIT_SSH 与 core.sshCommand | TBox 类层级归类边。 |
| CIIntegration | 归类为 | 自托管 Runner Git LFS pre-push、hooksPath 与提交签名策略 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | MCP OAuth 客户端注册并发与同意边界修复 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 用户插件改写组织托管 MCP 登录工具描述边界 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 托管 allowManagedPermissionRulesOnly 下插件预批准工具边界 | TBox 类层级归类边。 |
| Capability | 归类为 | /rewind 与 /diff 列表快捷键统一规则 | TBox 类层级归类边。 |
| Capability | 归类为 | /workflows 运行列表内联终端尺寸规则 | TBox 类层级归类边。 |
| Capability | 归类为 | 自动武装 Artifact 监听空闲 3.5 小时结束规则 | TBox 类层级归类边。 |
| Capability | 归类为 | --system-prompt 文本与文件形式组合规则 | TBox 类层级归类边。 |
| Capability | 归类为 | 设置文件忽略或关闭遥测变量启动提示 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 应用网关 availableModels 空或遗漏启动模型告警边界 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 托管仅插件 MCP 策略下 claude mcp add 拒绝规则 | TBox 类层级归类边。 |
| Capability | 归类为 | 前台子代理任务跟踪工具缺失修复 | TBox 类层级归类边。 |
| Capability | 归类为 | 恢复子代理与队友重载 MCP 工具定义缓存修复 | TBox 类层级归类边。 |
| Capability | 归类为 | `agent.spawn` 队友派生：跨插件钩子事件的统一代理 ID，`$.agent.list()` 含 idle/waiting 状态 | TBox 类层级归类边。 |
| Capability | 归类为 | Mod `$.ui.selection()`：返回全屏模式最近选中文本；选择位于单条 transcript 行时返回该行 | TBox 类层级归类边。 |
| Capability | 归类为 | Ctrl+C 清空提示词后按 Up 恢复草稿，含粘贴文本与图片 | TBox 类层级归类边。 |
| Capability | 归类为 | /code-review `--max-findings <n>\|all`：覆盖常规发现条数上限；选择沿用至传入 `--max-findings default` | TBox 类层级归类边。 |
| Capability | 归类为 | Agents 视图 Ctrl+F 按名称查找会话，Alt+↑/↓ 跳转分组；查找、跳转与重命名可在 keybindings.json 重绑 | TBox 类层级归类边。 |
| Protocol | 归类为 | Claude 应用网关 Bedrock 上游 `assume_role`：经 STS 假设 IAM 角色；可跨 AWS 账号，可选每开发者一个会话 | TBox 类层级归类边。 |
| Capability | 归类为 | `claude_code.managed_settings_resolved` OTel 事件：托管设置来源与策略辅助状态；`OTEL_LOG_MANAGED_SETTINGS=1` 记录脱敏设置与摘要 | TBox 类层级归类边。 |
| Capability | 归类为 | `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`（1–256）：调高 Workflow 工具单次运行的并发代理上限 | TBox 类层级归类边。 |
| Capability | 归类为 | `maxEffortLevel` 设置（顶层或 `modelSettings` 下按模型）：在所有提供方限制 effort 等级；用户仍可选更低等级 | TBox 类层级归类边。 |
| Capability | 归类为 | Monitor 监听始终带截止时间：最长 30 分钟；单提示 `-p` 运行中为 10 分钟；到期通知 Claude 重新武装 | TBox 类层级归类边。 |
| Capability | 归类为 | `--host-config-snapshot disk\|memory`：主机配置目录超 64 MiB 时避免静默丢失设置、技能、插件与 MCP 服务器 | TBox 类层级归类边。 |
| Protocol | 归类为 | LLM 网关提示头：`x-claude-code-request-class`、`agent-type`、`prev-tool-durations`、`compaction`、`context-compacted`；`CLAUDE_CODE_GATEWAY_HINT_HEADERS=1` 开启 | TBox 类层级归类边。 |
| Capability | 归类为 | MCP 会话中断且自动重连放弃后通知用户，并指向 `/mcp` | TBox 类层级归类边。 |
| Capability | 归类为 | 插件选项表单（Manage plugins 安装配置与后续修改） | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 外部符号链接规则目录的导入审批边界 | TBox 类层级归类边。 |
| Capability | 归类为 | plugin validate 同目录市场清单误判修复 | TBox 类层级归类边。 |
| Capability | 归类为 | `.mcp.json` 中 sdk 类型 MCP 条目跳过并告警 | TBox 类层级归类边。 |
| Capability | 归类为 | Artifact 大页面慢连接压缩上传 | TBox 类层级归类边。 |
| Capability | 归类为 | 会话恢复已读文件缓存匹配 | TBox 类层级归类边。 |
| Capability | 归类为 | 内存占用临界警告与安全重启提示 | TBox 类层级归类边。 |
| ModelService | 归类为 | Meta Llama Model Service | TBox 类层级归类边。 |
| ModelService | 归类为 | Mistral AI Model Service | TBox 类层级归类边。 |
| ModelService | 归类为 | xAI Grok Model Service | TBox 类层级归类边。 |
| ModelService | 归类为 | Cohere Model Service | TBox 类层级归类边。 |
| AgentSDK | 归类为 | OpenAI Agents SDK | TBox 类层级归类边。 |
| Protocol | 归类为 | Agent2Agent (A2A) Protocol | TBox 类层级归类边。 |
| Capability | 归类为 | You Should Know 内置 Mod：侧代理观察并提示遗漏事项 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE_CODE_NONSTREAMING_TIMEOUT_RETRIES：非流式超时重发上限 | TBox 类层级归类边。 |
| Capability | 归类为 | 会话中途切换模型后保留输出上限与自动压缩窗口 | TBox 类层级归类边。 |
| Capability | 归类为 | Remote Control 附件下载失败重试 | TBox 类层级归类边。 |
| Capability | 归类为 | 会话中途关闭 MCP 服务器后移除其工具 | TBox 类层级归类边。 |
| Capability | 归类为 | 托管设置限制 MCP 服务器为插件时拒绝手动添加 | TBox 类层级归类边。 |
| Capability | 归类为 | 项目与本地设置忽略 OpenTelemetry 导出变量 | TBox 类层级归类边。 |
| Capability | 归类为 | Worktree 会话加载主仓库项目技能 | TBox 类层级归类边。 |
| Capability | 归类为 | 恢复后的子代理不重复渲染 MCP 工具定义 | TBox 类层级归类边。 |
| Capability | 归类为 | 已安装插件提示市场新版本与更新命令 | TBox 类层级归类边。 |
| Capability | 归类为 | 代理面板行点击后键盘光标跟随选中行 | TBox 类层级归类边。 |
| Capability | 归类为 | Esc 在代理面板取消选中行而非中断运行回合 | TBox 类层级归类边。 |
| Capability | 归类为 | 全屏对话框列表支持 PgUp/PgDn 翻页 | TBox 类层级归类边。 |
| Capability | 归类为 | /heapdump 摘要区分 JS 堆快照与原生内存 | TBox 类层级归类边。 |
| Capability | 归类为 | Bash edit-diff 临时快照目录自动清理 | TBox 类层级归类边。 |
| Capability | 归类为 | /workflows 列表新运行时指针与停止动作跟随目标 | TBox 类层级归类边。 |
| Capability | 归类为 | 无颜色模式下标签对话框保留标签焦点高亮 | TBox 类层级归类边。 |
| Capability | 归类为 | /plugin 已安装列表鼠标滚轮作用于列表本身 | TBox 类层级归类边。 |
| Capability | 归类为 | 列表悬停高亮在滚动或过滤后清除 | TBox 类层级归类边。 |
| Capability | 归类为 | 窄终端长列表行截断为省略号而非换行 | TBox 类层级归类边。 |
| Capability | 归类为 | /hooks 与 /mcp 详情窄终端长值不覆盖下一行 | TBox 类层级归类边。 |
| Capability | 归类为 | 列表状态选项支持屏幕阅读器数字选择 | TBox 类层级归类边。 |
| Capability | 归类为 | Windows Bash 写入 TMPDIR 不再权限拒绝 | TBox 类层级归类边。 |
| Capability | 归类为 | Windows 并发会话不互删 claude.exe 备份 | TBox 类层级归类边。 |
| Capability | 归类为 | 托管设置与策略获取不对注定失败请求重试 | TBox 类层级归类边。 |
| Capability | 归类为 | 启动首帧前不阻塞读取 Git、遥测与模型升级检查 | TBox 类层级归类边。 |
| Capability | 归类为 | 长会话恢复文件缓存匹配读取时状态 | TBox 类层级归类边。 |
| Capability | 归类为 | 压缩超长会话恢复速度改善 | TBox 类层级归类边。 |
| Capability | 归类为 | 超大首提示词单独摘要以恢复超长提示会话 | TBox 类层级归类边。 |
| Capability | 归类为 | 新进程恢复会话后自动模式复用提示缓存 | TBox 类层级归类边。 |
| Capability | 归类为 | 自动模式拒绝覆盖结果而非仅原命令 | TBox 类层级归类边。 |
| Capability | 归类为 | 危险 rm 检查覆盖变量派生目录与反斜杠目标 | TBox 类层级归类边。 |
| Capability | 归类为 | macOS 本地开发服务器端口绑定失败指向沙箱网络配置 | TBox 类层级归类边。 |
| Capability | 归类为 | --agents 接受 JSON 文件路径并允许空 prompt | TBox 类层级归类边。 |
| Capability | 归类为 | /batch 在 WorktreeCreate Hook 提供工作树时运行 | TBox 类层级归类边。 |
| Capability | 归类为 | 插件 Hook 未引用 CLAUDE_PLUGIN_ROOT 时校验告警 | TBox 类层级归类边。 |
| Capability | 归类为 | /deep-research 长研究简报移除未用必填字段 | TBox 类层级归类边。 |
| Capability | 归类为 | 制品页面设计技能要求平实直接文字 | TBox 类层级归类边。 |
| Capability | 归类为 | 慢连接下大页面制品压缩上传 | TBox 类层级归类边。 |
| Capability | 归类为 | CLAUDE.md 启动通知合并统计指令文件与 @-imports | TBox 类层级归类边。 |
| Capability | 归类为 | 调试日志标注被启动环境覆盖忽略的设置 env 变量 | TBox 类层级归类边。 |
| Capability | 归类为 | 标签对话框键盘焦点在标签行与内容间转移 | TBox 类层级归类边。 |
| Capability | 归类为 | /help 与 /sandbox 标签列表内方向键切换 | TBox 类层级归类边。 |
| Capability | 归类为 | 安装/桌面/权限/插件提示使用标准对话框框架 | TBox 类层级归类边。 |
| Capability | 归类为 | /workflows 与 /mcp 列表支持翻页、j/k、鼠标与停止动作 | TBox 类层级归类边。 |
| Capability | 归类为 | 插件详情与远程控制菜单支持 Home/End 与点击 | TBox 类层级归类边。 |
| Capability | 归类为 | 后台工作流行展示名称、进度、代理数、耗时与 token | TBox 类层级归类边。 |
| Capability | 归类为 | /plugin 已安装列表按状态、名称、类型、详情对齐 | TBox 类层级归类边。 |
| Capability | 归类为 | /skills 列表名称在前、开关单列、窄终端单行 | TBox 类层级归类边。 |
| Capability | 归类为 | 空闲队友行折叠：超过三个空闲代理合并为 N idle agents 行 | TBox 类层级归类边。 |
| Product | 归类为 | Agent Teams 分屏面板模式（tmux / iTerm2） | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 团队层级边界：仅主会话可派生队友，禁止嵌套团队 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 检查点还原跳过符号链接与硬链接路径 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 检查点是会话级恢复，不替代 Git 版本控制 | TBox 类层级归类边。 |
| ModelService | 归类为 | Amazon Bedrock / Nova Model Service | TBox 类层级归类边。 |
| Capability | 归类为 | 压缩进度条：压缩开始计时并流式统计摘要 token | TBox 类层级归类边。 |
| Capability | 归类为 | Artifact 数据库有序分页查询与查看层级（as_level view） | TBox 类层级归类边。 |
| Capability | 归类为 | 已恢复子代理/队友不再重复渲染 MCP 工具定义以保护提示缓存 | TBox 类层级归类边。 |
| Capability | 归类为 | 无头恢复会话退出时保存成本与用量累计 | TBox 类层级归类边。 |
| Capability | 归类为 | 云会话 /remote-env 读取账号环境数量限制修复 | TBox 类层级归类边。 |
| Capability | 归类为 | 新消息打断回复时避免重复发送同一条回复 | TBox 类层级归类边。 |
| Capability | 归类为 | Workflow 工具单次运行并发代理上限配置 CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS | TBox 类层级归类边。 |
| Capability | 归类为 | Worktree 拒绝符号链接目录或硬链接 Git 布局检出 | TBox 类层级归类边。 |
| Capability | 归类为 | IDE 模型选择器或启动后 applyFlagSettings 模型选择生效修复 | TBox 类层级归类边。 |
| Capability | 归类为 | Agent 工具 name 参数误派生嵌套队友修复 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | MDM 托管策略缓慢读取重试与超时报告边界 | TBox 类层级归类边。 |
| Capability | 归类为 | Send-Now 快捷键：打断当前回合并发送排队消息 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | AWS DynamoDB/Kinesis 账号端点经 Claude Tag 连接认证修复 | TBox 类层级归类边。 |
| Capability | 归类为 | 设置优先级栈：托管 > CLI/环境 > 项目本地 > 共享项目 > 用户设置 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 工作区信任范围：仓库根目录、目录起点与会话级主目录信任 | TBox 类层级归类边。 |
| RepositoryArtifact | 归类为 | 队友收件箱 ~/.claude/teams/{team-name}/inboxes/{agent-name}.json | TBox 类层级归类边。 |
| Capability | 归类为 | 团队任务依赖：完成任务自动解除下游阻塞 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 队友权限提示不可代为同意：代理转达的批准视为不可信输入 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | 单会话单团队边界：不可嵌套团队、不可转移 Lead、进程内队友不随会话恢复 | TBox 类层级归类边。 |
| Capability | 归类为 | 检查点文件快照默认约 30 天保留期；过期快照缺失可导致还原失败 | TBox 类层级归类边。 |
| Capability | 归类为 | auth login 保存失败退出码与诊断 | TBox 类层级归类边。 |
| Capability | 归类为 | /context 全屏输出精简与单位图例 | TBox 类层级归类边。 |
| Capability | 归类为 | /usage 在多历史会话场景的峰值内存与速度改进 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | awsCredentialExport 10 分钟超时，不再永久等待 | TBox 类层级归类边。 |
| Capability | 归类为 | 语音口述输入 Tap-mode Voice Dictation | TBox 类层级归类边。 |
| MCP alwaysLoad false defers tool definitions behind tool search | 经由协议连通 | Model Context Protocol (MCP) | 工具定义推迟加载经 MCP 服务器配置与工具搜索机制生效。 |
| agent.spawn teammate shared agent id across plugin hook events | 委派 | Claude Agent SDK (Python wrapper) | 队友派生状态与共享 agent id 挂载到 Agent SDK 子代理能力分组。 |
| plugin validate unquoted CLAUDE_PLUGIN_ROOT shell-form hook warning | 集成 | 插件打包单元 | 钩子路径校验属于插件打包清单与安装校验分组。 |
| Cloud session remote-env account environment count limit | 集成 | 会话分支继承：进程内授权随分支；独立进程不继承；后台任务与 Remote Control 跟随分支 | 远程环境数量限制挂载到云会话状态分组。 |
| Code Review PR fetch failure single retry and explanatory comment | 集成 | Code Review 托管自动 PR 评审服务（无需维护工作流文件） | PR 获取重试挂载到 Code Review 托管评审服务分组。 |
| Timed-out unverified Code Review marked incomplete and not charged | 受边界约束 | Code Review PR fetch failure single retry and explanatory comment | 未完成评审的计费边界依附于评审重试流程。 |
| Windows Bash TMPDIR write permission boundary | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 临时目录写权限受平台命令沙箱与托管设置约束。 |
| Claude Desktop sign-in and usage-limit message points to app | 集成 | 桌面应用 | 桌面登录与用量提示属于 Claude 桌面接入面。 |
| Non-retryable managed settings and policy startup fetch boundary | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 策略获取不重试边界依附托管设置分组。 |
| Remote Control connected menu Home/End and row click navigation | 集成 | Remote Control 跨设备会话遥控 | 远程控制菜单交互挂载到 Remote Control 通道分组。 |
| Mobile single QR code opens matching app store | 集成 | Claude mobile app 移动端会话形态 | 移动端二维码接入面挂载到移动应用会话形态。 |
| gatewayInternalNetworks managed setting organization public IPv4 login block | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 网关内部网段登录边界由托管策略配置。 |
| Plugin CLI JSON row errorDetails and noteDetails fields | 捆绑 | 插件打包单元 | 插件 CLI JSON 明细字段作为插件命令导出制品捆绑到插件分组。 |
| Published artifact browser-tab icon selected by Claude | 集成 | Artifact 制品发布工具 | 浏览器标签页图标挂载到 Artifact 发布工具分组。 |
| 能力项 | 归类为 | Gateway telemetry Google Cloud OTLP export destination | TBox 归类边 |
| 安全与许可边界 | 归类为 | Gateway identity provider private_key_jwt client certificate authentication boundary | TBox 归类边 |
| 插件技能 | 归类为 | plugin validate unquoted CLAUDE_PLUGIN_ROOT shell-form hook warning | TBox 归类边 |
| 能力项 | 归类为 | MCP alwaysLoad false defers tool definitions behind tool search | TBox 归类边 |
| 代理 SDK | 归类为 | agent.spawn teammate shared agent id across plugin hook events | TBox 归类边 |
| 插件 | 归类为 | plugin marketplace sparse and git-subdir plain http transport install fix | TBox 归类边 |
| 会话 | 归类为 | Cloud session remote-env account environment count limit | TBox 归类边 |
| 流水线集成 | 归类为 | Code Review PR fetch failure single retry and explanatory comment | TBox 归类边 |
| 安全与许可边界 | 归类为 | Timed-out unverified Code Review marked incomplete and not charged | TBox 归类边 |
| 工具 | 归类为 | heapdump summary JS heap versus native memory classification fix | TBox 归类边 |
| 安全与许可边界 | 归类为 | Windows Bash TMPDIR write permission boundary | TBox 归类边 |
| 交互形态 | 归类为 | Claude Desktop sign-in and usage-limit message points to app | TBox 归类边 |
| 安全与许可边界 | 归类为 | Non-retryable managed settings and policy startup fetch boundary | TBox 归类边 |
| 交互形态 | 归类为 | Remote Control connected menu Home/End and row click navigation | TBox 归类边 |
| 交互形态 | 归类为 | Mobile single QR code opens matching app store | TBox 归类边 |
| 安全与许可边界 | 归类为 | gatewayInternalNetworks managed setting organization public IPv4 login block | TBox 归类边 |
| 集成制品 | 归类为 | Plugin CLI JSON row errorDetails and noteDetails fields | TBox 归类边 |
| 插件技能 | 归类为 | Published artifact browser-tab icon selected by Claude | TBox 归类边 |
| Cyber Verification Program access tier startup header | 集成 | 桌面应用 | 启动头部访问等级展示与桌面/IDE 会话界面衔接。 |
| VS Code proposed diff close leaves edit unapplied notification | 集成 | Claude Code IDE / Desktop / Web Surfaces | diff 未应用通知挂载到 VS Code 编辑器交互。 |
| VS Code /rewind restore stops self-paced /loop warning | 集成 | 桌面本地定时任务 Desktop Scheduled Tasks | 回退检查点与自节奏轮询任务的会话状态提示。 |
| Manage plugins row shows installed plugin version | 集成 | 插件市场 marketplace.json 目录仓库 | 插件管理版本行属于插件市场与安装清单展示。 |
| Computer use Screen Recording permission prompt restart and chat resume | 受边界约束 | 桌面应用 | 屏幕录制权限受操作系统授权边界约束。 |
| Foundry and Vertex Sonnet/Opus alias and region model mapping | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | 第三方托管平台模型别名、区域变量与部署模型映射。 |
| Retired Foundry platform models excluded from step-down | 受边界约束 | modelPicker 模型选择器列表与替换标志 | 退役模型可用性限制模型自动回退选择。 |
| SDK and claude -p relayed mid-turn message marked isSynthetic | 集成 | Code Mode 代码模式（实验特性，JS 批量工具调用） | 回合中转发消息的来源标记与 Code Mode/CLI 会话上下文衔接。 |
| macOS computer-use reserved skill name blocks local command load | 受边界约束 | 可复用技能工作流 | 保留技能名称规则约束本地同名技能或命令加载。 |
| Self-hosted runner setup terminal environment key hidden paste input | 集成 | claude self-hosted-runner 自托管环境注册进程 | 自托管 Runner 安装阶段的终端密钥输入流程。 |
| Desktop Code tab ignores non-Claude sidecar model IDs beside gateway address | 受边界约束 | 桌面应用 | 桌面客户端模型 ID 过滤边界与网关配置相邻。 |
| Desktop ignores under-200K local auto-compact-window beside gateway | 受边界约束 | 桌面应用 | 桌面自动压缩窗口本地配置忽略边界。 |
| Plan mode asks approval instead of refusing unjudgeable command | 受边界约束 | /permissions 拒绝启动即跳过的规则并说明原因 | 计划模式无法判断命令时回落到审批权限模式。 |
| PgUp and Home choose No on destructive questions from agent view | 受边界约束 | /permissions 拒绝启动即跳过的规则并说明原因 | 破坏性确认问题的键盘默认否定选择受权限确认边界约束。 |
| Code Mode resume warns earlier script variables are unavailable | 集成 | Code Mode 代码模式（实验特性，JS 批量工具调用） | 恢复会话脚本变量可用性提示挂载到 Code Mode。 |
| Code Mode confirms before discarding worktree changes | 集成 | Code Mode 代码模式（实验特性，JS 批量工具调用） | Code Mode 工作树改动丢弃确认流程。 |
| VS Code panel open, long session stream and large-workspace diagnostics speed | 集成 | Claude Code IDE / Desktop / Web Surfaces | 面板、长会话和诊断性能改进挂载到 VS Code 客户端。 |
| VS Code plain text tab wraps commands and one-line output | 集成 | Claude Code IDE / Desktop / Web Surfaces | 纯文本标签页输出换行属于 VS Code 展示形态。 |
| Surface | 归类为 | Cyber Verification Program access tier startup header | TBox class membership edge |
| Capability | 归类为 | VS Code proposed diff close leaves edit unapplied notification | TBox class membership edge |
| Session | 归类为 | VS Code /rewind restore stops self-paced /loop warning | TBox class membership edge |
| Plugin | 归类为 | Manage plugins row shows installed plugin version | TBox class membership edge |
| PermissionBoundary | 归类为 | Computer use Screen Recording permission prompt restart and chat resume | TBox class membership edge |
| ModelService | 归类为 | Foundry and Vertex Sonnet/Opus alias and region model mapping | TBox class membership edge |
| ModelService | 归类为 | Retired Foundry platform models excluded from step-down | TBox class membership edge |
| Session | 归类为 | SDK and claude -p relayed mid-turn message marked isSynthetic | TBox class membership edge |
| Skill | 归类为 | macOS computer-use reserved skill name blocks local command load | TBox class membership edge |
| IntegrationArtifact | 归类为 | Self-hosted runner setup terminal environment key hidden paste input | TBox class membership edge |
| PermissionBoundary | 归类为 | Desktop Code tab ignores non-Claude sidecar model IDs beside gateway address | TBox class membership edge |
| PermissionBoundary | 归类为 | Desktop ignores under-200K local auto-compact-window beside gateway | TBox class membership edge |
| PermissionMode | 归类为 | Plan mode asks approval instead of refusing unjudgeable command | TBox class membership edge |
| PermissionMode | 归类为 | PgUp and Home choose No on destructive questions from agent view | TBox class membership edge |
| Session | 归类为 | Code Mode resume warns earlier script variables are unavailable | TBox class membership edge |
| Session | 归类为 | Code Mode confirms before discarding worktree changes | TBox class membership edge |
| Capability | 归类为 | VS Code panel open, long session stream and large-workspace diagnostics speed | TBox class membership edge |
| Surface | 归类为 | VS Code plain text tab wraps commands and one-line output | TBox class membership edge |
| VS Code：关闭建议差异导致编辑未应用时补提示；已应答差异的分屏副本不再重复差异通知 | 集成 | Claude Code IDE / Desktop / Web Surfaces | 通知行为挂载到 IDE 交互界面分组。 |
| computer use 安装：屏幕录制权限提示可重启 Claude Code 并恢复对话 | 集成 | Claude Code IDE / Desktop / Web Surfaces | 安装权限流程挂载到客户端界面分组。 |
| 代理/网关截断压缩响应时：回合以普通文案结束，不再暴露原始 ZlibError | 受边界约束 | Claude Model / Managed Model Channel | 错误呈现受模型调用通道的网络代理边界约束。 |
| Hook 阻塞/失败或压缩后超大日志：约 50,000 字符以上文本截断，避免冻结与上下文溢出 | 集成 | PreToolUse | 日志截断边界挂载到 Hook 事件分组。 |
| 本地 stdio MCP 服务器泛滥标准输出导致终端冻结：Ctrl+C 可忽略响应的冻结修复 | 经由协议连通 | Model Context Protocol (MCP) | stdout 刷屏问题经由 MCP stdio 传输通道。 |
| 提示词或管道输入中 @ 后超长无分隔字符串（如内嵌字体的压缩 CSS）导致挂起修复 | 集成 | Read 文件读取工具 | 解析边界挂载到读取/提及工具分组。 |
| SSE MCP 服务器事件流断开后重连端点异常：未手动重连前工具调用挂起或拒绝修复 | 经由协议连通 | Model Context Protocol (MCP) | 事件流恢复问题经由 MCP SSE 传输。 |
| Remote Control：用量限额重置后仍被报为已达上限的状态修复 | 集成 | Claude Model / Managed Model Channel | 限额状态挂载到模型服务用量通道分组。 |
| Windows 部分公司 PC：启动后无输出退出的稳定性修复 | 集成 | Claude Code CLI | 启动稳定性挂载到 CLI 运行形态分组。 |
| computer use：在 Claude 使用前尽量少占上下文 | 集成 | 上下文压缩 Compact | 上下文占用改进挂载到会话上下文分组。 |
| OpenTelemetry tool_input text length recording boundary | 集成 | OpenTelemetry assistant_response 事件记录 SendUserMessage / Cowork 消息工具发出的文本 | Same OpenTelemetry assistant/message tool response logging boundary. |
| Tap-mode voice dictation extended idle timeout | 集成 | 语音口述输入 Tap-mode Voice Dictation | Timeout and idle stop behavior belong to the tap-mode dictation capability. |
| Windows plugin marketplace file-lock retry | 集成 | 插件市场 marketplace.json 目录仓库 | Retry behavior belongs to the plugin marketplace installation flow. |
| Capability | 归类为 | OpenTelemetry tool_input text length recording boundary | Controlled TBox class membership |
| Capability | 归类为 | Tap-mode voice dictation extended idle timeout | Controlled TBox class membership |
| Capability | 归类为 | Windows plugin marketplace file-lock retry | Controlled TBox class membership |
| Tool | 归类为 | NotebookEdit 拒绝把附件单元格改为代码 | 类到实例的层级归类关系，供按类查询其全部实例 |
| NotebookEdit 拒绝把附件单元格改为代码 | 集成 | NotebookEdit Jupyter 单元格编辑工具 | 官方 changelog：单元格附件类型约束挂载到 NotebookEdit 工具。 |
| Session | 归类为 | 空闲压缩保留未达周限额的订阅会话 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 空闲压缩保留未达周限额的订阅会话 | 集成 | 会话记录与上下文衔接 | 官方 changelog：压缩会话上下文规则挂载到会话 transcript。 |
| Tool | 归类为 | @ 提及超长文本文件给出尺寸与读取方式提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| @ 提及超长文本文件给出尺寸与读取方式提示 | 集成 | 文件编辑工具 Edit / Write / NotebookEdit | 官方 changelog：@ 文件读取边界挂载到文件编辑/读取工具组。 |
| CIIntegration | 归类为 | 自托管 runner 规避 git includeIf 配置导致首次克隆失败 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 自托管 runner 规避 git includeIf 配置导致首次克隆失败 | 集成 | RemoteTrigger 云端定时任务工具 | 官方 changelog：runner 流水线克隆环境边界挂载到远程触发/CI 集成组。 |
| Tool | 归类为 | Grep -o 空匹配、多行与非 UTF-8 行号边界修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Grep -o 空匹配、多行与非 UTF-8 行号边界修复 | 集成 | 文件搜索 Glob / Grep | 官方 changelog：Grep 匹配边界挂载到 Glob/Grep 文件搜索工具。 |
| Capability | 归类为 | 键位和弦解绑 meta/alt 别名残留首键等待修复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 键位和弦解绑 meta/alt 别名残留首键等待修复 | 集成 | claude gateway 自托管 Claude apps 网关服务 | 官方 changelog：快捷键绑定边界挂载到 CLI 交互能力组。 |
| Capability | 归类为 | 未启用内置 MCP 服务器不再上报连接失败事件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 未启用内置 MCP 服务器不再上报连接失败事件 | 集成 | MCP 资源与工具调用 | 官方 changelog：MCP 连接遥测边界挂载到 MCP 资源/工具组。 |
| MemoryFile | 归类为 | 并发会话保存 ~/.claude.json 时不再误报损坏 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 并发会话保存 ~/.claude.json 时不再误报损坏 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 官方 changelog：全局状态文件并发保存边界挂载到记忆/配置文件组。 |
| PermissionBoundary | 归类为 | Web 搜索允许/阻止域名列表为空或重复时可运行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Web 搜索允许/阻止域名列表为空或重复时可运行 | 集成 | 网络与外部服务边界 | 官方 changelog：网络域名规则边界挂载到现有安全边界。 |
| CodingAgent | 归类为 | Code Mode 子代理脚本超 10 分钟不再报 Agent stalled 丢命令 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Code Mode 子代理脚本超 10 分钟不再报 Agent stalled 丢命令 | 集成 | Background subagent 后台子代理 | 官方 changelog：子代理长脚本边界挂载到后台子代理分组。 |
| 模型切换状态页脚提示 | 集成 | modelPicker 模型选择器列表与替换标志 | 模型选择状态与会话模型不一致提示 |
| /stats 活动按本地时区日期统计，而非 UTC 日期日界 | 集成 | 会话记录与上下文衔接 | 会话统计日界使用本地时区 |
| Claude Design 按变更名称存储文件时，/design-sync 不再误删刚上传文件 | 集成 | Artifact 制品发布工具 | 设计制品上传与同步文件命名边界 |
| macOS 钥匙串可读但不可写时，会话到期停止并说明原因，其他会话保持登录 | 受边界约束 | claude auth login 登录命令（--email/--sso/--console） | 本地凭证存储可写性边界 |
| CLAUDE_AUTOCOMPACT_PCT_OVERRIDE 从 settings.json | 集成 | 上下文压缩 Compact | 自动压缩阈值覆盖项的运行时失效边界 |
| /terminal-setup 不再破坏 VS Code settings 或 keybindi | 集成 | 用户级用户设置文件 ~/.claude/settings.json | 终端初始化写入设置与键绑定文件 |
| 云会话或其他电脑未列出时，跨会话消息说明 Remote Control 已关闭 | 集成 | Remote Control 跨设备会话遥控 | 远程控制关闭状态的跨会话提示 |
| CLAUDE_STREAM_IDLE_TIMEOUT_MS 在网关、自定义 base URL 和 | 集成 | 环境变量与设置键配对覆盖 | 流式空闲超时覆盖网关与自定义端点 |
| Artifact 列表分页请求失败后重试；仍无法加载完整列表时给出警告，不再误报空列表 | 集成 | Artifact 制品发布工具 | 制品列表分页失败恢复与提示 |
| 配置目录不再堆积 .oauth_refresh.lock.owner.tmp.* 残留临时文件 | 集成 | CLAUDE_CONFIG_DIR 自定义配置目录 | OAuth 刷新锁临时文件清理边界 |
| 无 HOME 环境变量启动时，AWS credential_process 辅助与 Google | 集成 | claude auth login 登录命令（--email/--sso/--console） | 无 HOME 环境下云凭证发现路径 |
| 插件重载移除正在连接的 MCP 服务器后，/mcp 不再继续列出该服务器 | 经由协议连通 | MCP 资源与工具调用 | 插件重载后的 MCP 服务器清单一致性 |
| 子代理压缩时，PreCompact、PostCompact 与压缩后 SessionStart | 集成 | 子代理上下文：指令层级/Git 快照/预载技能/兄弟名册 | 子代理压缩生命周期钩子上下文字段 |
| 另一进程重写转录文件期间裁剪本地转录 GC，不再丢失已保存消息 | 集成 | 本地 transcript 会话记录 | 并发重写下的转录文件裁剪一致性 |
| claude attach 与 claude agents 会话中，移到后台按键生效；Ctrl+ | 集成 | CLI 子进程调用模式（-p / JSON 输出） | 附加/代理会话后台分离按键时序 |
| Session | 归类为 | 恢复会话早期消息未加载提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 会话部分内容未保存与 /compact 恢复提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| ModelService | 归类为 | 默认模型不可用时回退到旧模型 | 类到实例的层级归类关系，供按类查询其全部实例 |
| ModelService | 归类为 | 网关内置模型列表 Sonnet 5.5 替换 Sonnet 4.5 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 恢复会话早期消息未加载提示 | 集成 | 会话恢复 Resume/Continue | 提示挂载在会话恢复流程上；边界仅覆盖未加载早期消息的界面通知。 |
| 会话部分内容未保存与 /compact 恢复提示 | 集成 | 上下文压缩 Compact | 部分未保存提示挂载在压缩/会话保存恢复流程上。 |
| 默认模型不可用时回退到旧模型 | 集成 | Claude Model / Managed Model Channel | 模型不可用回退行为属于 Claude 模型调用通道的可用性策略。 |
| 网关内置模型列表 Sonnet 5.5 替换 Sonnet 4.5 | 集成 | Claude Model / Managed Model Channel | 网关内置模型列表与桌面默认模型挂载在 Claude 模型调用通道上。 |
| AskUserQuestion auto-continue timeout (`askUserQuestionTimeout`) | 集成 | AskUserQuestion 多选澄清提问工具 | 超时设置挂在 AskUserQuestion 提问工具行为上。 |
| Subagent `mcpServers` frontmatter field | 集成 | 子代理编排 | mcpServers 字段属于子代理编排配置面。 |
| Subagent `memory` persistent scope field (`user` / `project` / `local`) | 集成 | 子代理独立 Auto Memory 目录 | 记忆作用域字段挂载到子代理独立记忆目录。 |
| Concurrent subagent limit and `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | 集成 | 子代理编排 | 并发上限规则属于子代理编排能力边界。 |
| MCP remote HTTP server installation option | 经由协议连通 | Model Context Protocol (MCP) | 远程 HTTP 接入选项经由 MCP 协议通道注册。 |
| MCP remote SSE server installation option | 经由协议连通 | Model Context Protocol (MCP) | 远程 SSE 接入选项经由 MCP 事件流通道注册。 |
| Skill | 归类为 | Agent team workflow: parallel domain code review（安全/性能/测试覆盖并行评审） | TBox 类层级归类边。 |
| Skill | 归类为 | Agent team workflow: competing hypotheses investigation（对抗性假设排查） | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | Agent team file-ownership conflict boundary（队友避免同文件并发覆盖） | TBox 类层级归类边。 |
| Session | 归类为 | Agent Teams in-process teammate resumption limitation（进程内队友不可随 /resume 或 /rewind 恢复） | TBox 类层级归类边。 |
| Agent team workflow: parallel domain code review（安全/性能/测试覆盖并行评审） | 集成 | Teammate 独立队友会话 | 队友并行评审挂载到独立队友会话 |
| Agent team workflow: competing hypotheses investigation（对抗性假设排查） | 集成 | Teammate 独立队友会话 | 对抗性假设排查挂载到独立队友会话 |
| Agent team file-ownership conflict boundary（队友避免同文件并发覆盖） | 受边界约束 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | 文件归属边界衔接共享任务拆分 |
| Agent Teams in-process teammate resumption limitation（进程内队友不可随 /resume 或 /rewind 恢复） | 受边界约束 | --teammate-mode 队友显示模式（in-process/auto/tmux/iterm2） | 进程内模式恢复限制衔接队友显示模式 |
| Agent Teams quality-gate hooks（TeammateIdle / TaskCreated / TaskCompleted） | 集成 | Teammate 独立队友会话 | Hook 在队友空闲与任务流转节点执行质量门 |
| Agent Teams quality-gate hooks（TeammateIdle / TaskCreated / TaskCompleted） | 集成 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | TaskCreated/TaskCompleted 挂钩共享任务列表状态流转 |
| Teammate graceful shutdown flow（命名请求、批准退出或拒绝说明） | 委派 | Teammate 独立队友会话 | Lead 按名称请求队友优雅关闭 |
| Agent Teams task-status lag limitation（任务完成状态滞后阻塞下游） | 受边界约束 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | 任务状态滞后会使下游依赖任务保持阻塞 |
| Split-pane teammate tool-rule boundary（--allowedTools 不传至分屏队友） | 受边界约束 | Agent Teams 分屏面板模式（tmux / iTerm2） | 工具允许/禁止规则按分屏与进程内模式区分传递 |
| Teammate graceful shutdown flow（命名请求、批准退出或拒绝说明） | 受边界约束 | 单会话单团队边界：不可嵌套团队、不可转移 Lead、进程内队友不随会话恢复 | 关闭与目录清理作用于当前会话所属团队，不跨会话共享 |
| PR Steward 代理（GitHub PR 检查、冲突与评审反馈修复） | 集成 | Code Review 托管自动 PR 评审服务（无需维护工作流文件） | PR Steward 与托管 Code Review 服务同属 PR 代理工作流；边界是不执行审批或合并。 |
| PR Steward 不批准、不合并 PR 的权限边界 | 受边界约束 | PR Steward 代理（GitHub PR 检查、冲突与评审反馈修复） | 该边界限定 PR Steward 的动作范围，不扩展其代码仓库或模型服务权限。 |
| Claude Approvals PR 检查与审批策略评估 | 集成 | Code Review 托管自动 PR 评审服务（无需维护工作流文件） | Approvals 检查与 Code Review 集成相邻；策略条件不能读取 CI 结果，CI 仍应作为独立必需检查。 |
| `.claude/approvals.yml` 审批策略文件 | 依赖 | Claude Approvals PR 检查与审批策略评估 | 策略文件挂载到 Approvals 检查；只记录公开配置规则，不收录组织内部审批身份或密钥。 |
| 检查点边界：子代理编辑通常不随会话检查点恢复 | 集成 | 检查点回溯 Checkpointing | Checkpointing 文档：subagent edits not restored 边界 |
| Session | 归类为 | 检查点边界：子代理编辑通常不随会话检查点恢复 | 受控 TBox 归类边 |
| 检查点边界：会话外部与并发会话改动不被跟踪 | 集成 | 检查点回溯 Checkpointing | Checkpointing 文档：external changes not tracked 边界 |
| Session | 归类为 | 检查点边界：会话外部与并发会话改动不被跟踪 | 受控 TBox 归类边 |
| 工作流：笔记与非代码 Markdown 目录处理 | 集成 | 工作流：文档补全与规范核对 | Common workflows：work in notes and non-code folders |
| Skill | 归类为 | 工作流：笔记与非代码 Markdown 目录处理 | 受控 TBox 归类边 |
| 能力：查询自身功能与文档限制 | 暴露能力 | Claude Code CLI | Common workflows：ask Claude about its capabilities |
| Capability | 归类为 | 能力：查询自身功能与文档限制 | 受控 TBox 归类边 |
| Agent Teams：复用子代理定义作为队友角色 | 集成 | Teammate 独立队友会话 | Agent Teams：use subagent definitions for teammates |
| Capability | 归类为 | Agent Teams：复用子代理定义作为队友角色 | 受控 TBox 归类边 |
| Agent Teams：队友消息不能代为审批权限或绕过同意 | 受边界约束 | Teammate 独立队友会话 | Agent Teams：messages between agents 权限同意边界 |
| PermissionBoundary | 归类为 | Agent Teams：队友消息不能代为审批权限或绕过同意 | 受控 TBox 归类边 |
| Agent Teams：团队规模受 token 成本与协调开销约束 | 集成 | Teammate 独立队友会话 | Agent Teams：choose an appropriate team size |
| Capability | 归类为 | Agent Teams：团队规模受 token 成本与协调开销约束 | 受控 TBox 归类边 |
| 权限规则优先：PreToolUse Hook 不能绕过 deny/ask 规则 | 集成 | 计划模式 Hook/Mod 审批受限：只读外调用不被 allow 放行 | Permissions：precedence among rules, hooks, and mods |
| PermissionMode | 归类为 | 权限规则优先：PreToolUse Hook 不能绕过 deny/ask 规则 | 受控 TBox 归类边 |
| 附加目录只授予文件访问，不成为完整配置根 | 受边界约束 | 工作区信任对话框与 allow 规则生效前提 | Permissions：additional directories grant file access, not configuration |
| PermissionBoundary | 归类为 | 附加目录只授予文件访问，不成为完整配置根 | 受控 TBox 归类边 |
| Skill | 归类为 | Workflow: delegate research to subagents（委派研究任务给子代理） | TBox 类到实例归类边 |
| Workflow: delegate research to subagents（委派研究任务给子代理） | 集成 | 子代理编排 | 研究委派工作流挂载到子代理编排能力。 |
| Skill | 归类为 | Workflow: pipe Claude into scripts（把 Claude 管道接入脚本） | TBox 类到实例归类边 |
| Workflow: pipe Claude into scripts（把 Claude 管道接入脚本） | 集成 | 脚本结构化会话接口（JSON / transcript 路径 / 事件流） | 脚本化管道工作流挂载到结构化会话脚本接口。 |
| Capability | 归类为 | Agent Teams 与 Subagents 并行模型适用边界比较 | TBox 类到实例归类边 |
| Agent Teams 与 Subagents 并行模型适用边界比较 | 集成 | 子代理编排 | 架构比较边界挂载到子代理/团队编排能力。 |
| PermissionBoundary | 归类为 | Agent Teams 代理间 SendMessage 权限提示与同意边界 | TBox 类到实例归类边 |
| Agent Teams 代理间 SendMessage 权限提示与同意边界 | 受边界约束 | Teammate 独立队友会话 | 代理间消息不可代同意边界约束独立队友会话。 |
| Capability | 归类为 | Agent Teams 队友独立上下文窗口与项目上下文通信范围 | TBox 类到实例归类边 |
| Agent Teams 队友独立上下文窗口与项目上下文通信范围 | 集成 | 队友上下文加载：项目上下文与派生提示，不带主会话历史 | 上下文通信范围挂载到队友上下文加载条目。 |
| Capability | 归类为 | Agent Teams token 用量随活跃队友增长与成本权衡边界 | TBox 类到实例归类边 |
| Agent Teams token 用量随活跃队友增长与成本权衡边界 | 集成 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | 成本权衡边界与共享任务列表协作模型关联。 |
| Capability | 归类为 | 子代理定义文件作用域与优先级位置配置 | TBox 类到实例归类边 |
| 子代理定义文件作用域与优先级位置配置 | 集成 | 子代理编排 | 定义文件作用域配置属于子代理编排配置面。 |
| PermissionBoundary | 归类为 | 子代理可用工具继承池与 tools/disallowedTools 限制边界 | TBox 类到实例归类边 |
| 子代理可用工具继承池与 tools/disallowedTools 限制边界 | 受边界约束 | 子代理编排 | 工具池限制边界约束子代理编排能力。 |
| PermissionBoundary | 归类为 | Agent(agent_type) 限制可派生子代理类型的边界 | TBox 类到实例归类边 |
| Agent(agent_type) 限制可派生子代理类型的边界 | 受边界约束 | 子代理编排 | 派生类型限制边界约束子代理编排。 |
| PermissionBoundary | 归类为 | 子代理 mcpServers 内联 MCP 服务器目录信任要求 | TBox 类到实例归类边 |
| 子代理 mcpServers 内联 MCP 服务器目录信任要求 | 受边界约束 | MCP 资源与工具调用 | 内联 MCP 信任边界约束 MCP 资源/工具接入面。 |
| Capability | 归类为 | 子代理启动时 skills 字段预加载技能内容 | TBox 类到实例归类边 |
| 子代理启动时 skills 字段预加载技能内容 | 集成 | Skill 技能执行工具 | 预加载技能能力挂载到技能执行工具。 |
| PermissionMode | 归类为 | Agent(subagent-name) deny 规则禁用指定子代理 | TBox 类到实例归类边 |
| Agent(subagent-name) deny 规则禁用指定子代理 | 受边界约束 | 子代理编排 | 禁用规则作为子代理编排的权限模式边界。 |
| HookEvent | 归类为 | 项目级 SubagentStart/SubagentStop 生命周期钩子与类型匹配器 | TBox 类到实例归类边 |
| 项目级 SubagentStart/SubagentStop 生命周期钩子与类型匹配器 | 集成 | capability-derived | 项目级子代理钩子事件挂载到 SubagentStart 事件。 |
| Capability | 归类为 | 权限提示单条批准/拒绝答复附加评论字段 | TBox 类到实例归类边 |
| 权限提示单条批准/拒绝答复附加评论字段 | 集成 | Agent / SendMessage / ListAgents | 评论答复能力与代理/权限提示交互面关联。 |
| PermissionBoundary | 归类为 | 团队共享项目设置覆盖个人用户设置，本地项目设置可回退边界 | TBox 类到实例归类边 |
| 团队共享项目设置覆盖个人用户设置，本地项目设置可回退边界 | 受边界约束 | 共享项目设置 .claude/settings.json | 共享/个人覆盖边界约束共享项目设置。 |
| PermissionBoundary | 归类为 | 少数安全敏感限制性键可在低作用域覆盖托管设置的例外 | TBox 类到实例归类边 |
| 少数安全敏感限制性键可在低作用域覆盖托管设置的例外 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 托管优先级例外边界约束托管设置。 |
| Session | 归类为 | 会话 transcript 与相关状态删除命令及保留期清理边界 | TBox 类到实例归类边 |
| 会话 transcript 与相关状态删除命令及保留期清理边界 | 集成 | 会话清理：claude purge / claude rm | 会话删除边界挂载到既有会话清理命令条目。 |
| SecurityBoundary | 归类为 | Monitor WebSocket 私有/链路本地/云元数据地址与被拒主机访问边界 | TBox 类到实例归类边 |
| Monitor WebSocket 私有/链路本地/云元数据地址与被拒主机访问边界 | 受边界约束 | Monitor 后台命令与 WebSocket 事件监听 | WebSocket 监听地址边界约束 Monitor WebSocket 工具。 |
| PermissionMode | 归类为 | Windows Git Bash 下 Bash deny 规则同时关闭 PowerShell 工具的联动边界 | TBox 类到实例归类边 |
| Windows Git Bash 下 Bash deny 规则同时关闭 PowerShell 工具的联动边界 | 集成 | Bash Shell 命令执行工具 | Bash/PowerShell 联动关闭规则挂载到 Bash 工具。 |
| 项目级 SubagentStart/SubagentStop 生命周期钩子与类型匹配器 | 集成 | capability-derived | 项目级钩子覆盖 SubagentStop 完成事件。 |
| 团队共享项目设置覆盖个人用户设置，本地项目设置可回退边界 | 受边界约束 | 项目本地设置 .claude/settings.local.json | 项目本地设置可在共享项目设置之上恢复本项目个人值。 |
| Windows Git Bash 下 Bash deny 规则同时关闭 PowerShell 工具的联动边界 | 集成 | PowerShell 原生命令执行工具 | 联动关闭边界同样作用于 PowerShell 原生工具。 |
| .claude/rules/ 模块化规则文件目录 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 规则目录作为项目指令记忆的模块化组织载体。 |
| paths frontmatter 路径作用域规则 | 集成 | .claude/rules/ 模块化规则文件目录 | 路径作用域规则挂载到规则目录组织方式。 |
| paths frontmatter 路径作用域规则 | 受边界约束 | CLAUDE.md / AGENTS.md 项目指令记忆 | 规则加载顺序与目录上下文受 CLAUDE.md 指令体系约束。 |
| 规则目录跨项目符号链接共享 | 集成 | .claude/rules/ 模块化规则文件目录 | 符号链接共享复用规则目录中的规则文件。 |
| 规则目录跨项目符号链接共享 | 受边界约束 | CLAUDE.md / AGENTS.md 项目指令记忆 | 外部链接导入信任边界纳入项目指令记忆体系。 |
| 附加目录 CLAUDE.md 加载开关 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 附加目录指令加载开关衔接项目指令记忆加载链路。 |
| 附加目录 CLAUDE.md 加载开关 | 依赖 | 设置优先级栈：托管 > CLI/环境 > 项目本地 > 共享项目 > 用户设置 | 附加目录指令来源受设置作用域与排除规则约束。 |
| Agent SDK / CLI / Client SDK / Managed Agents 选型比较 | 集成 | Claude Agent SDK (Python wrapper) | 选型比较覆盖 Python Agent SDK 形态。 |
| Agent SDK / CLI / Client SDK / Managed Agents 选型比较 | 集成 | Claude Agent SDK (TypeScript) | 选型比较覆盖 TypeScript Agent SDK 形态。 |
| Agent SDK / CLI / Client SDK / Managed Agents 选型比较 | 经由协议连通 | Anthropic Client SDK (Python / TypeScript) | 与直接调用模型 API 的 Client SDK 区分接入路径。 |
| Agent SDK / CLI / Client SDK / Managed Agents 选型比较 | 作为后端服务 | Managed Agents 托管代理 | 托管代理作为官方托管 harness 选型之一纳入比较。 |
| Agent SDK / CLI / Client SDK / Managed Agents 选型比较 | 暴露接入面 | Claude Code CLI | CLI 子进程 -p JSON 输出是跨语言复用 agent loop 的衔接面。 |
| Agent SDK 第三方 claude.ai 登录与商用条款边界 | 受边界约束 | 许可证与商用条款边界 | SDK 商用条款与组件许可证边界受许可证边界约束。 |
| Agent SDK 第三方 claude.ai 登录与商用条款边界 | 受边界约束 | SDK 权限控制能力 | 第三方登录/速率限制限制不改变 SDK 工具权限审批模型。 |
| PermissionBoundary | 归类为 | 权限规则与 Hook 匹配使用工具规范名，不使用转录展示标签 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | 文件工具 (*) 允许规则仅预批准工作目录内路径的边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 检查点保留最近 100 个快照；旧快照引用解除后清理 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 会话快照默认约 30 天清理；cleanupPeriodDays 可调保留期 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 恢复会话时中断的工具调用不自动重跑 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Agent SDK 第三方产品不得默认提供 claude.ai 登录或速率限制条款 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Agent SDK 集成方 Claude 品牌用语允许范围与禁用 Claude Code 标识 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 权限规则与 Hook 匹配使用工具规范名，不使用转录展示标签 | 集成 | 权限规则求值顺序：deny → ask → allow | 规范名匹配规则依附权限规则求值体系 |
| 权限规则与 Hook 匹配使用工具规范名，不使用转录展示标签 | 受边界约束 | 裸工具名 Deny：整工具移出上下文 | 裸名与作用域规则同样以规范名作为匹配端点 |
| 文件工具 (*) 允许规则仅预批准工作目录内路径的边界 | 集成 | Read 文件读取工具 | Read/Edit/Write 类文件工具的工作目录边界由该规则限定 |
| 文件工具 (*) 允许规则仅预批准工作目录内路径的边界 | 集成 | Edit 定向编辑工具 | 编辑工具 (*) 规则只覆盖工作目录内路径 |
| 文件工具 (*) 允许规则仅预批准工作目录内路径的边界 | 集成 | Write 文件创建/覆盖工具 | 写入工具 (*) 规则只覆盖工作目录内路径 |
| 检查点保留最近 100 个快照；旧快照引用解除后清理 | 集成 | 检查点回溯 Checkpointing | 快照数量规则隶属于检查点回溯机制 |
| 检查点保留最近 100 个快照；旧快照引用解除后清理 | 集成 | /rewind 菜单操作：还原代码/对话/单向/总结 | 保留的快照支撑还原代码或对话等 /rewind 动作 |
| 会话快照默认约 30 天清理；cleanupPeriodDays 可调保留期 | 集成 | 检查点回溯 Checkpointing | 保留天数规则隶属于检查点快照生命周期 |
| 会话快照默认约 30 天清理；cleanupPeriodDays 可调保留期 | 集成 | 检查点随会话持久化，恢复后仍可 /rewind | 快照随会话持久化后仍受保留清扫期限约束 |
| 恢复会话时中断的工具调用不自动重跑 | 集成 | 会话恢复 Resume/Continue | 中断工具调用语义是会话恢复状态还原的一部分 |
| 恢复会话时中断的工具调用不自动重跑 | 集成 | 本地 transcript 会话记录 | 恢复依据 transcript 记录，不补跑已中断调用 |
| 恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型） | 集成 | Background session 后台会话 | 仍在运行的后台会话保留自身标志；该规则适用于普通恢复路径 |
| Agent SDK 第三方产品不得默认提供 claude.ai 登录或速率限制条款 | 受边界约束 | Agent SDK / CLI / Client SDK / Managed Agents 选型比较 | 条款边界区分 Agent SDK 嵌入式产品与官方 Managed Agents 接入方式 |
| Agent SDK 集成方 Claude 品牌用语允许范围与禁用 Claude Code 标识 | 受边界约束 | Agent SDK / CLI / Client SDK / Managed Agents 选型比较 | 品牌用语边界适用于 SDK 集成方产品呈现 |
| 子代理继承主会话 Extended thinking 配置 | 集成 | 子代理定义（prompt/frontmatter 字段集） | 子代理 frontmatter 与运行模型配置衔接 |
| 子代理 API 错误与部分输出回交 | 委派 | Background subagent 后台子代理 | 后台/前台子代理失败结果回交主会话 |
| 子代理最终报告指令注入扫描边界 | 受边界约束 | 阻塞型 Hook 优先于 Allow 规则 | 报告扫描属于子代理输出安全约束层 |
| 可派生子代理类型限制（Agent(agent_type) tools 规则） | 受边界约束 | Agent 子代理派生工具 | Agent 工具派生范围受 tools/Agent 规则限制 |
| 嵌套子代理模型默认继承父级 | 集成 | 子代理定义（prompt/frontmatter 字段集） | 嵌套子代理模型字段与父级模型关系 |
| Agent Teams 显示模式（in-process / split panes） | 暴露能力 | Teammate 独立队友会话 | 队友会话通过终端面板或分屏展示 |
| 团队任务清单：分配、领取与依赖阻塞 | 集成 | Agent mailbox 消息邮箱（JSON 收件箱文件） | 任务清单与团队消息/协作状态衔接 |
| MCP v2 list_changed 通知流与重连限制 | 经由协议连通 | MCP Server 注册作用域（local/project/user）与配置文件 | 通知流属于 MCP 服务器运行时连接范围 |
| MCP claude/channel 推送消息能力 | 经由协议连通 | MCP Server 来源 provenance（plugin/sdk/user/project 等） | 通道推送能力由 MCP Server 来源与配置声明 |
| MCP 工具调用超时边界（per-server timeout / MCP_TOOL_TIMEOUT） | 受边界约束 | MCP 工具规则命名：mcp__server__tool 与通配符 | MCP 工具调用超时与权限规则共同约束调用边界 |
| 长时间 MCP 工具调用自动转入后台任务 | 集成 | Background session 后台会话 | 长 MCP 调用转入后台会话任务 |
| MCP Tasks 扩展：服务器侧长任务 | 实现 | 项目级 MCP 配置 .mcp.json（团队共享与审批） | 服务器任务扩展通过 MCP 配置/接入面集成 |
| 项目 MCP Server 审批与工作区信任边界 | 受边界约束 | 工作区信任对话框与 allow 规则生效前提 | 项目服务器审批依赖工作区信任门禁 |
| MCP 服务器缓存工具列表状态（cached） | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | 缓存状态归入 MCP 服务器连接状态分类 |
| Bash 复合命令分隔符与逐条放行规则 | 受边界约束 | 工具输入参数匹配规则 Tool(param:value) | 复合命令与参数匹配共同构成 Bash 权限规则 |
| Agent(AgentName) 子代理权限规则 | 受边界约束 | 可派生子代理类型限制（Agent(agent_type) tools 规则） | Agent 名称规则与可派生类型限制互相衔接 |
| Cd 目录切换规则边界 | 受边界约束 | --add-dir 附加工作目录授权 | 目录切换规则与附加工作目录授权边界相关 |
| 设置文件作用域比较（机器/队友/云会话/项目） | 集成 | 设置优先级栈：托管 > 命令行 > 项目本地 > 共享项目 > 用户 | 设置文件作用域并入优先级栈模型 |
| 团队共享设置与个人本地例外覆盖边界 | 集成 | 项目本地设置 .claude/settings.local.json | 个人本地例外覆盖共享项目设置 |
| 无头 -p 运行损坏设置跳过与 stderr 报告 | 集成 | 设置文件严格 JSON 语法与 Settings Error 报告 | 损坏设置跳过规则与严格 JSON 设置校验衔接 |
| 同类列表键合并而非整体覆盖 | 集成 | 设置优先级栈：托管 > 命令行 > 项目本地 > 共享项目 > 用户 | 列表合并规则属于设置优先级处理逻辑 |
| Perforce 工作区只读文件保护模式 | 集成 | 文件编辑工具 Edit / Write / NotebookEdit | 挂载到既有工具或工作流锚点 |
| 非 UTF-8 文件编辑拒绝边界 | 集成 | 文件编辑工具 Edit / Write / NotebookEdit | 挂载到既有工具或工作流锚点 |
| 安全与许可边界 | 归类为 | LSP 语言服务器插件与二进制安装边界 | TBox 归类边 |
| LSP 语言服务器插件与二进制安装边界 | 集成 | LSP 语言服务器工具 | 挂载到既有工具或工作流锚点 |
| 协议/标准 | 归类为 | Monitor WebSocket 事件消息规则 | TBox 归类边 |
| Monitor WebSocket 事件消息规则 | 集成 | Monitor 后台命令与 WebSocket 事件监听 | 挂载到既有工具或工作流锚点 |
| 任务跟踪工具在子代理与队友中的继承边界 | 集成 | Task 跟踪工具模型可用性与 TodoWrite 回退开关 | 挂载到既有工具或工作流锚点 |
| 核心能力 | 归类为 | NotebookEdit 替换代码单元清除保存输出 | TBox 归类边 |
| NotebookEdit 替换代码单元清除保存输出 | 集成 | NotebookEdit Jupyter 单元格编辑工具 | 挂载到既有工具或工作流锚点 |
| 工作流：PR 关联会话按 PR 恢复 | 集成 | PR 创建：变更摘要 → 生成 PR → 评审完善描述与风险提示 | 挂载到既有工具或工作流锚点 |
| 工作流：非交互 CLI 管道接入脚本 | 集成 | Workflow: delegate research to subagents（委派研究任务给子代理） | 挂载到既有工具或工作流锚点 |
| --restricted 评测托管受限模式 | 受边界约束 | 权限与沙箱边界 | restricted 模式作为权限/沙箱边界子项挂载 |
| 托管策略 CLAUDE.md（macOS/Linux/Windows 系统路径） | 集成 | 记忆作用域：用户级 / 项目级 / 仓库 worktree 共享 | 挂到既有记忆作用域家族 |
| 项目记忆外部路径导入首次审批对话 | 受边界约束 | CLAUDE.md 引用 AGENTS.md：@ 导入与符号链接约束 | 导入路径边界挂到既有导入/符号链接记录 |
| --replay-user-messages 用户输入回执重放开关 | 集成 | 脚本结构化会话接口 -p JSON / stream-json | 挂到脚本结构化会话接口 |
| 托管策略 CLAUDE.md（macOS/Linux/Windows 系统路径） | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 策略指令文件与项目指令文件同属 CLAUDE.md 分层体系 |
| --restricted 评测托管受限模式 | 集成 | Claude Code CLI | restricted 是 CLI 启动模式 |
| PermissionBoundary | 归类为 | Bash 规则匹配前剥离固定命令包装器 | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | Bash 前缀规则不能自动批准 exec 包装器与 find 写删动作 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | Bash 规则只匹配生成命令文本，不构成程序级安全边界 | TBox 类层级归类边。 |
| PermissionMode | 归类为 | 内置只读 Bash 命令免提示集合与例外 | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | Shell 重定向目标按文件规则检查 | TBox 类层级归类边。 |
| PermissionMode | 归类为 | PowerShell 规则别名规范化、AST 解析与复合命令逐子命令检查 | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | Read(path) 拒绝规则覆盖粘贴图片与目录清单范围 | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | Write/Glob/Grep 路径规则应映射为 Edit/Read 规则 | TBox 类层级归类边。 |
| Session | 归类为 | 会话命名方式与按名称恢复 | TBox 类层级归类边。 |
| Session | 归类为 | 按会话 ID 恢复的查找顺序与唯一匹配边界 | TBox 类层级归类边。 |
| Session | 归类为 | 其他工作树与无关项目的恢复位置规则 | TBox 类层级归类边。 |
| Capability | 归类为 | 脚本读取会话结构化结果、transcript 路径与事件流接口 | TBox 类层级归类边。 |
| Session | 归类为 | claude purge 删除本地状态与后台会话 transcript 保留边界 | TBox 类层级归类边。 |
| IntegrationArtifact | 归类为 | CLAUDE_CODE_PROJECT_DIR_NAME 自定义项目目录名 | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | settings.local.json 在仓库根/主检出根的写入位置边界 | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | 组织托管设置来源与 /status 可见性 | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | 损坏设置文件的 Error/Warning/托管配置处理边界 | TBox 类层级归类边。 |
| Capability | 归类为 | 子代理模型被 availableModels 允许列表阻止时的回退顺序 | TBox 类层级归类边。 |
| Session | 归类为 | EndConversation 后会话锁定与非交互退出码边界 | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | EnterWorktree 进入外部路径的审批与目录限制边界 | TBox 类层级归类边。 |
| Capability | 归类为 | Glob/Grep 在平台默认工具集中的可用性条件 | TBox 类层级归类边。 |
| Capability | 归类为 | Grep 基于 ripgrep 语法与三种输出模式 | TBox 类层级归类边。 |
| Session | 归类为 | 后台命令生命周期：父级会话/子代理运行结束规则 | TBox 类层级归类边。 |
| Capability | 归类为 | 无人值守会话后台命令时限与超时提升环境变量 | TBox 类层级归类边。 |
| Capability | 归类为 | 前台命令超时自动转后台与目录变更不继承规则 | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | Linux/WSL 工具命令内存上限 cgroup 与共享配额边界 | TBox 类层级归类边。 |
| Bash 规则匹配前剥离固定命令包装器 | 受边界约束 | 工具输入参数匹配规则 Tool(param:value) | Bash 包装器剥离规则与命令参数匹配规则共同构成权限匹配面。 |
| Bash 前缀规则不能自动批准 exec 包装器与 find 写删动作 | 受边界约束 | 工具输入参数匹配规则 Tool(param:value) | exec/find 动作限制属于 Bash 命令文本匹配边界。 |
| Bash 规则只匹配生成命令文本，不构成程序级安全边界 | 受边界约束 | 工具输入参数匹配规则 Tool(param:value) | 文本规则边界与程序级沙箱强制区分。 |
| 内置只读 Bash 命令免提示集合与例外 | 集成 | Bash Shell 命令执行工具 | 只读命令集合挂在 Bash Shell 工具行为上。 |
| Shell 重定向目标按文件规则检查 | 受边界约束 | 文件编辑工具 Edit / Write / NotebookEdit | 输出重定向目标文件写访问受文件规则约束。 |
| PowerShell 规则别名规范化、AST 解析与复合命令逐子命令检查 | 集成 | PowerShell 原生命令执行工具 | PowerShell AST/别名规则挂载到 PowerShell 原生工具。 |
| Read(path) 拒绝规则覆盖粘贴图片与目录清单范围 | 受边界约束 | 文件编辑工具 Edit / Write / NotebookEdit | Read deny 的图片与目录范围边界衔接文件读取/编辑工具。 |
| Write/Glob/Grep 路径规则应映射为 Edit/Read 规则 | 受边界约束 | 文件编辑工具 Edit / Write / NotebookEdit | 路径规则映射到既有 Edit/Read 文件规则。 |
| 会话命名方式与按名称恢复 | 集成 | 会话选择器 Session Picker | 会话名称作为选择器与恢复查找依据。 |
| 按会话 ID 恢复的查找顺序与唯一匹配边界 | 集成 | 会话选择器 Session Picker | 按 ID 恢复规则挂载到会话选择/恢复面。 |
| 其他工作树与无关项目的恢复位置规则 | 集成 | 会话选择器 Session Picker | 跨工作树/项目恢复位置规则衔接会话选择器。 |
| 脚本读取会话结构化结果、transcript 路径与事件流接口 | 集成 | 本地 transcript 会话记录 | 结构化脚本接口依赖 transcript 与会话状态数据。 |
| claude purge 删除本地状态与后台会话 transcript 保留边界 | 集成 | 会话清理：claude purge / claude rm | 后台会话删除与本地清理命令的 transcript 保留边界。 |
| CLAUDE_CODE_PROJECT_DIR_NAME 自定义项目目录名 | 集成 | Session project directory 会话项目目录布局 | 项目目录名环境变量影响 transcript 与 auto memory 目录布局。 |
| settings.local.json 在仓库根/主检出根的写入位置边界 | 受边界约束 | 项目本地设置 .claude/settings.local.json | 本地设置文件根位置边界约束项目本地设置。 |
| 组织托管设置来源与 /status 可见性 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 托管来源可见性边界约束组织托管设置。 |
| 损坏设置文件的 Error/Warning/托管配置处理边界 | 受边界约束 | 设置文件严格 JSON 语法与 Settings Error 报告 | 损坏设置处理模式与设置 JSON 校验衔接。 |
| 子代理模型被 availableModels 允许列表阻止时的回退顺序 | 集成 | 子代理定义（prompt/frontmatter 字段集） | 模型回退规则属于子代理定义模型配置面。 |
| EndConversation 后会话锁定与非交互退出码边界 | 集成 | EndConversation 结束会话工具 | 结束会话工具的锁定与退出码行为挂载到 EndConversation。 |
| EnterWorktree 进入外部路径的审批与目录限制边界 | 受边界约束 | EnterWorktree 进入 Git Worktree 工具 | 外部路径审批边界约束 EnterWorktree 工具。 |
| Glob/Grep 在平台默认工具集中的可用性条件 | 集成 | Glob 文件模式匹配工具 | 平台可用性条件同时覆盖 Glob 与 Grep 文件搜索工具。 |
| Grep 基于 ripgrep 语法与三种输出模式 | 集成 | Grep 文件内容搜索工具 | ripgrep 语法与输出模式挂载到 Grep 工具。 |
| 后台命令生命周期：父级会话/子代理运行结束规则 | 集成 | Background subagent 后台子代理 | 后台命令生命周期与后台/前台子代理运行边界衔接。 |
| 无人值守会话后台命令时限与超时提升环境变量 | 集成 | Background subagent 后台子代理 | 无人值守后台命令时限规则挂载到后台任务能力。 |
| 前台命令超时自动转后台与目录变更不继承规则 | 集成 | Background subagent 后台子代理 | 自动转后台与目录 cwd 规则衔接后台任务运行面。 |
| Linux/WSL 工具命令内存上限 cgroup 与共享配额边界 | 受边界约束 | Bash Shell 命令执行工具 | 工具命令内存配额边界约束 Bash/Shell 命令集合。 |
| MCP OAuth pre-configured client credentials (`clientId` / `clientSecret`) | 经由协议连通 | Model Context Protocol (MCP) | 预注册 OAuth 客户端配置依附 MCP Server 连接认证通道 |
| MCP OAuth authorization server metadata override (`authServerMetadataUrl`) | 经由协议连通 | Model Context Protocol (MCP) | 授权服务器元数据覆盖作用于 MCP OAuth 发现流程 |
| MCP OAuth pinned request scopes (`oauth.scopes`) | 受边界约束 | MCP OAuth 浏览器登录流程与静态 Token Header 备选 | 固定 scope 边界约束 MCP OAuth 授权请求范围 |
| MCP OAuth behind authenticating proxy: required header and Authorization separation | 受边界约束 | MCP OAuth 浏览器登录流程与静态 Token Header 备选 | 代理头与 Authorization 分离边界约束 MCP OAuth 登录流程 |
| 项目 MCP Server 审批与工作区信任边界 | 受边界约束 | MCP remote HTTP server installation option | 项目服务器审批与信任规则约束远程 HTTP MCP Server 接入 |
| 项目 MCP Server 审批与工作区信任边界 | 受边界约束 | MCP remote SSE server installation option | 项目服务器审批与信任规则约束远程 SSE MCP Server 接入 |
| Inline MCP server declared in a subagent definition: trust required | 集成 | Subagent `mcpServers` frontmatter field | 内联 MCP Server 信任边界挂接到子代理 mcpServers 字段 |
| Permission rule match by tool input parameter | 受边界约束 | MCP 工具规则命名：mcp__server__tool 与通配符 | 参数匹配规则与 MCP 工具命名空间权限规则同属权限规则维度 |
| Permission rule tool-name wildcard patterns | 受边界约束 | MCP 工具规则命名：mcp__server__tool 与通配符 | 工具名通配符规则与 MCP 工具命名空间权限规则同属权限规则维度 |
| Capability | 归类为 | MCP OAuth pre-configured client credentials (`clientId` / `clientSecret`) | TBox 类层级归类边。 |
| Capability | 归类为 | MCP OAuth authorization server metadata override (`authServerMetadataUrl`) | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | MCP OAuth pinned request scopes (`oauth.scopes`) | TBox 类层级归类边。 |
| SecurityBoundary | 归类为 | MCP OAuth behind authenticating proxy: required header and Authorization separation | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | Inline MCP server declared in a subagent definition: trust required | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | Permission rule match by tool input parameter | TBox 类层级归类边。 |
| PermissionBoundary | 归类为 | Permission rule tool-name wildcard patterns | TBox 类层级归类边。 |
| GitHub App 共享权限集（Action / Code Review / 云端自动修复共用） | 集成 | anthropics/claude-code-action | GitHub App 权限集覆盖 Action 集成链路 |
| Action prompt 输入调用仓库或插件 Skill | 集成 | Action 常用输入参数集 | prompt 参数支持 Skill 调用形态 |
| Agent Teams 遗留 tmux 会话清理边界 | 集成 | Agent team workflow: parallel domain code review（安全/性能/测试覆盖并行评审） | 团队会话排查挂到 Agent Teams 分组 |
| 队友遇错提前停止的恢复与替换边界 | 集成 | Agent team workflow: parallel domain code review（安全/性能/测试覆盖并行评审） | 队友恢复与替换挂到团队工作流分组 |
| 队友空闲行隐藏与折叠显示规则 | 集成 | Agent Teams 显示模式（in-process / split panes） | 空闲显示规则挂到团队显示形态 |
| 恢复仍在运行的后台会话边界 | 集成 | Background session 后台会话 | 运行后台会话恢复边界挂到后台会话锚点 |
| 交互式会话选择器键盘导航与预览规则 | 集成 | 会话选择器 Session Picker | 选择器导航规则挂到会话选择器 |
| 会话恢复可还原的对话与保存状态边界 | 集成 | 恢复会话时需重新传入的启动标志（MCP/插件/目录/设置/回退模型） | 可还原状态边界与未恢复启动标志规则衔接 |
| 会话选择器默认项目目录与工作树范围 | 集成 | 会话选择器工作树、全项目范围展开与分支过滤快捷键 | 选择器范围规则挂到既有工作树范围条目 |
| 团队共享 .claude/settings.json 与本地例外边界 | 集成 | Subagent `memory` persistent scope field (`user` / `project` / `local`) | 项目共享设置与个人例外边界挂到设置/作用域分组 |
| 单次会话启动设置覆盖层级与受限键边界 | 集成 | Bash 复合命令分隔符与逐条放行规则 | 单次启动设置覆盖层级挂到权限规则分组 |
| 云端会话项目线程设置应用边界 | 集成 | Agent team workflow: parallel domain code review（安全/性能/测试覆盖并行评审） | 云端会话设置边界挂到团队/云端上下文分组 |
| SendFeedback 草稿触发条件与本地未发送边界 | 集成 | SendFeedback 反馈草稿工具 | 反馈草稿条件挂到 SendFeedback 工具 |
| 会话 WebSearch 调用限额与子代理共享计数 | 集成 | SendFeedback 反馈草稿工具 | 搜索限额作为会话能力边界挂到工具分组 |
| 运行会话工具集查看方式：对话摘要与 /mcp 精确名称 | 集成 | SendFeedback 反馈草稿工具 | 运行工具查看方式挂到工具分组 |
| PowerShell 工具启用变量与平台依赖边界 | 集成 | PowerShell 规则别名规范化、AST 解析与复合命令逐子命令检查 | PowerShell 启用环境挂到 PowerShell 规则条目 |
| Git worktree 并行隔离会话工作流 | 集成 | 会话分支 Branch / Fork | 并行 worktree 会话挂到分支会话锚点 |
| Team config runtime state file（config.json 成员、session ID、tmux pane ID） | 集成 | Team lead 团队主会话（协调者） | Lead 读写团队配置运行态状态。 |
| Capability | 归类为 | Team config runtime state file（config.json 成员、session ID、tmux pane ID） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Team task list on-disk directory（~/.claude/tasks/{team-name}/） | 集成 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | 共享任务列表依托本地任务目录持久化。 |
| Capability | 归类为 | Team task list on-disk directory（~/.claude/tasks/{team-name}/） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent mailbox delivery success boundary（write-to-recipient mailbox succeeds） | 受边界约束 | Agent mailbox 消息邮箱（JSON 收件箱文件） | 邮箱交付成功以收件人文件写入成功为准。 |
| PermissionBoundary | 归类为 | Agent mailbox delivery success boundary（write-to-recipient mailbox succeeds） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Team task dependency automatic downstream unblock | 集成 | 团队任务依赖：完成任务自动解除下游阻塞 | 任务依赖衔接自动下游解除阻塞规则。 |
| Capability | 归类为 | Team task dependency automatic downstream unblock | 类到实例的层级归类关系，供按类查询其全部实例 |
| User settings machine-only scope（~/.claude/settings.json） | 集成 | 用户级用户设置文件 ~/.claude/settings.json | 用户级设置作用域限定为本机项目。 |
| Capability | 归类为 | User settings machine-only scope（~/.claude/settings.json） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Shared project settings version-control reachability | 集成 | 共享项目设置 .claude/settings.json | 共享项目设置可达范围受版本控制提交状态约束。 |
| Capability | 归类为 | Shared project settings version-control reachability | 类到实例的层级归类关系，供按类查询其全部实例 |
| Project local settings personal file git exclusion | 集成 | 项目本地设置 .claude/settings.local.json | 本地设置文件作为个人配置排除在仓库提交之外。 |
| Capability | 归类为 | Project local settings personal file git exclusion | 类到实例的层级归类关系，供按类查询其全部实例 |
| Managed settings non-editable deployment source boundary | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 托管设置来源不可由终端用户编辑。 |
| PermissionBoundary | 归类为 | Managed settings non-editable deployment source boundary | 类到实例的层级归类关系，供按类查询其全部实例 |
| Subagent inherited built-in and MCP tool pool first filter | 受边界约束 | 子代理可用工具继承池与 tools/disallowedTools 限制边界 | 第一重工具池过滤依附子代理可用工具边界。 |
| PermissionBoundary | 归类为 | Subagent inherited built-in and MCP tool pool first filter | 类到实例的层级归类关系，供按类查询其全部实例 |
| Background subagent removal of most inherited built-in tools | 受边界约束 | 子代理可用工具继承池与 tools/disallowedTools 限制边界 | 后台运行第二重工具移除规则依附子代理工具边界。 |
| PermissionBoundary | 归类为 | Background subagent removal of most inherited built-in tools | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent-team teammate retained task and cron tools | 集成 | 任务跟踪工具在子代理与队友中的继承边界 | 队友保留任务与定时工具属于团队工具继承规则。 |
| Capability | 归类为 | Agent-team teammate retained task and cron tools | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: understand new codebase prompt recipe | 集成 | 工作流：代码库概览与定位相关代码 | 代码库探索提示模式挂载到概览工作流。 |
| Skill | 归类为 | Common workflow: understand new codebase prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: fix bugs efficiently prompt recipe | 集成 | 工作流：错误复现与修复 | 缺陷调试提示模式挂载到错误修复工作流。 |
| Skill | 归类为 | Common workflow: fix bugs efficiently prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: refactor code prompt recipe | 集成 | 工作流：安全重构 | 重构提示模式挂载到重构工作流。 |
| Skill | 归类为 | Common workflow: refactor code prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: work with tests prompt recipe | 集成 | 工作流：测试补全与用例生成 | 测试工作流提示模式挂载到测试生成工作流。 |
| Skill | 归类为 | Common workflow: work with tests prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: create pull requests prompt recipe | 集成 | 工作流：变更总结与 PR 创建 | PR 提示模式挂载到 PR 创建工作流。 |
| Skill | 归类为 | Common workflow: create pull requests prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: handle documentation prompt recipe | 集成 | 工作流：文档补全与规范核对 | 文档提示模式挂载到文档补全工作流。 |
| Skill | 归类为 | Common workflow: handle documentation prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: notes and non-code folder prompt recipe | 集成 | 笔记与非代码目录工作流 | 笔记与非代码目录提示模式挂载到既有非代码目录工作流。 |
| Skill | 归类为 | Common workflow: notes and non-code folder prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: work with images prompt recipe | 集成 | 工作流：图片作为上下文输入 | 图片输入提示模式挂载到图片上下文工作流。 |
| Skill | 归类为 | Common workflow: work with images prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: ask Claude about its capabilities prompt recipe | 集成 | 能力：查询自身功能与文档限制 | 能力自查询提示模式挂载到既有能力问答工作流。 |
| Skill | 归类为 | Common workflow: ask Claude about its capabilities prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: resume previous conversations prompt recipe | 集成 | 会话恢复 Resume/Continue | 会话恢复提示模式挂载到既有会话恢复能力。 |
| Skill | 归类为 | Common workflow: resume previous conversations prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: run parallel sessions with worktrees prompt recipe | 集成 | 工作流：worktree 并行会话隔离 | 并行 worktree 提示模式挂载到既有并行隔离工作流。 |
| Skill | 归类为 | Common workflow: run parallel sessions with worktrees prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: plan before editing prompt recipe | 集成 | 工作流：编辑前计划评审 | 编辑前计划提示模式挂载到计划评审工作流。 |
| Skill | 归类为 | Common workflow: plan before editing prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: delegate research to subagents prompt recipe | 集成 | Workflow: delegate research to subagents（委派研究任务给子代理） | 研究委派提示模式挂载到子代理研究委派工作流。 |
| Skill | 归类为 | Common workflow: delegate research to subagents prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| Common workflow: pipe Claude into scripts prompt recipe | 集成 | Workflow: pipe Claude into scripts（把 Claude 管道接入脚本） | 脚本管道提示模式挂载到既有脚本管道工作流。 |
| Skill | 归类为 | Common workflow: pipe Claude into scripts prompt recipe | 类到实例的层级归类关系，供按类查询其全部实例 |
| --advisor | 暴露能力 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --append-system-prompt | 暴露能力 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --append-system-prompt-file | 依赖 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --betas | 经由协议连通 | Claude Model / Managed Model Channel | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --correlation-id | 集成 | 会话选择器 Session Picker | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --include-partial-messages | 暴露能力 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --replay-user-messages | 暴露能力 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --session-id | 集成 | 会话选择器 Session Picker | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --setting-sources | 集成 | 设置优先级栈：托管 > CLI/环境 > 项目本地 > 共享项目 > 用户设置 | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --system-prompt | 暴露能力 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --system-prompt-file | 依赖 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --system-prompt-snapshot | 集成 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --ref | 集成 | 会话选择器 Session Picker | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --metadata | 集成 | 会话选择器 Session Picker | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --input-format | 暴露能力 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --dry-run | 暴露能力 | Claude Code CLI | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --all | 集成 | 会话选择器 Session Picker | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --cwd | 集成 | 会话选择器 Session Picker | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --from-pr | 集成 | 会话选择器 Session Picker | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --agents | 委派 | General-purpose 通用子代理 | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --append-subagent-system-prompt | 集成 | General-purpose 通用子代理 | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --append-subagent-system-prompt-file | 依赖 | General-purpose 通用子代理 | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --autocompact | 集成 | 会话恢复 Resume/Continue | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --ax-screen-reader | 集成 | 终端 CLI 形态 | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --channels | 集成 | Model Context Protocol (MCP) | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --exclude-dynamic-system-prompt-sections | 集成 | 会话恢复 Resume/Continue | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --include-hook-events | 集成 | SessionStart / Setup | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --no-browser | 经由协议连通 | Model Context Protocol (MCP) | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --permission-prompt-tool | 受边界约束 | Permission rule match by tool input parameter | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --permission-prompts | 受边界约束 | Permission rule match by tool input parameter | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --remote-control-session-name-prefix | 集成 | Remote Control 跨设备会话遥控 | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --safe-mode | 受边界约束 | Permission rule match by tool input parameter | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --setting-sources | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --strict-mcp-config | 经由协议连通 | Model Context Protocol (MCP) | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --teammate-mode | 集成 | Agent Teams 分屏面板模式（tmux / iTerm2） | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --hook-label | 集成 | SessionStart / Setup | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| --keep-workers | 集成 | Background session 后台会话 | 官方 CLI reference 命令行参数；挂载到既有功能锚点。 |
| SDK agent loop message types（System/Assistant/User/Stream/Result） | 集成 | SDK 会话持久与恢复能力 | 消息类型归属 SDK 会话循环接口。 |
| SDK max_turns / maxTurns 循环回合上限 | 受边界约束 | SDK 会话持久与恢复能力 | 回合上限约束 SDK 代理循环长度。 |
| StreamEvent 与 include_partial_messages / includePartialMessages | 集成 | SDK 实时流式响应接口 | 部分消息开关接入 SDK 流式响应接口。 |
| ResultMessage subtype：成功、限额与任务结束状态 | 集成 | SDK 会话持久与恢复能力 | 结束状态子类型挂到 SDK 会话结果模型。 |
| 成本/用量字段对子代理开销的统计口径 | 集成 | SDK 成本与用量追踪 | 子代理成本拆分规则挂到 SDK 成本追踪能力。 |
| maxBudgetUsd / max_budget_usd 仅统计当前 query 调用 | 受边界约束 | SDK 成本与用量追踪 | 预算边界限定单次 SDK 调用成本范围。 |
| 自托管 Runner checkout 生命周期钩子 | 委派 | claude self-hosted-runner 自托管环境注册进程 | Runner 把仓库检出阶段委派给 checkout 生命周期钩子。 |
| 自托管 Runner post-session 生命周期钩子 | 委派 | claude self-hosted-runner 自托管环境注册进程 | Runner 将会话后收尾委派给 post-session 钩子。 |
| Runner 空闲会话释放与待机退出策略 | 集成 | claude self-hosted-runner 自托管环境注册进程 | 空闲回收与寿命上限属于 Runner 调度策略。 |
| Runner /healthz 与 /metrics 健康和指标端点 | 暴露能力 | claude self-hosted-runner 自托管环境注册进程 | Runner 对外暴露健康检查与指标采集端点。 |
| 自托管会话首轮等待 MCP Server 就绪配置 | 集成 | 云会话首轮不等待 alwaysLoad:false 的 stdio MCP Server | 首轮 MCP 等待规则挂到既有 MCP 连接行为锚点。 |
| 自托管部署默认拒绝出站网络访问 | 受边界约束 | 网络与外部服务边界 | 默认拒绝出站规则属于网络边界约束。 |
| 出站代理授权来源：命令或文件，禁止持久化明文凭证 | 受边界约束 | 网络与外部服务边界 | 代理授权受网络凭证边界约束。 |
| 云环境 Setup script 与会话缓存边界 | 集成 | 云会话首轮不等待 alwaysLoad:false 的 stdio MCP Server | 云环境初始化脚本归入会话环境准备制品。 |
| Worktree 会话 transcript 随检出目录迁移 | 集成 | EnterWorktree 进入 Git Worktree 工具 | 转录位置跟随 EnterWorktree 创建的工作树会话。 |
| 隔离 Worktree 阻止重定向 Git 命令回主检出 | 受边界约束 | EnterWorktree 进入 Git Worktree 工具 | Git 重定向隔离规则约束 Worktree 会话工具调用。 |
| Permission prompt comment note field（审批/拒绝时附带备注） | 集成 | 永久审批规则落盘位置与有效期 | 备注字段附着在单次权限审批/拒绝交互上，不改变永久规则落盘范围。 |
| Capability | 归类为 | doctor API connectivity section: reachability, HTTP status or error | 类到实例的层级归类关系。 |
| doctor API connectivity section: reachability, HTTP status or error | 集成 | claude doctor 安装与设置只读诊断 | 连通性诊断属于 doctor 只读诊断能力。 |
| IntegrationArtifact | 归类为 | llm_request span: gen_ai usage, model, operation; input_tokens include prompt cache tokens | 类到实例的层级归类关系。 |
| llm_request span: gen_ai usage, model, operation; input_tokens include prompt cache tokens | 集成 | OTel gen_ai 用量、模型与操作命名事件 | 缓存 token 字段口径挂到既有 gen_ai OTel 事件锚点。 |
| HookEvent | 归类为 | PermissionDenied retry:true resends only the originally requested call | 类到实例的层级归类关系。 |
| PermissionDenied retry:true resends only the originally requested call | 集成 | PermissionDenied 自动模式拒绝事件 | 重试边界属于 PermissionDenied 钩子决策语义。 |
| Session | 归类为 | Long conversation resume peak memory improvement | 类到实例的层级归类关系。 |
| Long conversation resume peak memory improvement | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | 长会话恢复内存改进挂到会话恢复状态锚点。 |
| Capability | 归类为 | Startup memory improvement for MCP servers listing many tools | 类到实例的层级归类关系。 |
| Startup memory improvement for MCP servers listing many tools | 集成 | CLAUDE_CODE_MCP_STARTUP_WAIT_MS 首轮 MCP 等待上限 | MCP 工具清单规模相关启动内存改进挂到 MCP 启动行为锚点。 |
| HookEvent | 归类为 | Hook unbounded output freeze and runaway memory fix | 类到实例的层级归类关系。 |
| Hook unbounded output freeze and runaway memory fix | 受边界约束 | PermissionRequest / PermissionDenied | 无界输出风险受钩子生命周期与资源边界约束。 |
| Session | 归类为 | Rewind point freeze after large tracked file rewrite fix | 类到实例的层级归类关系。 |
| Rewind point freeze after large tracked file rewrite fix | 集成 | /rewind 菜单操作：还原代码/对话/单向/总结 | 回退点冻结修复挂到 /rewind 菜单操作锚点。 |
| Tool | 归类为 | MCP task handle ID supports up to 1024 characters | 类到实例的层级归类关系。 |
| MCP task handle ID supports up to 1024 characters | 集成 | MCP 资源与工具调用 | 任务句柄长度边界属于 MCP 工具调用协议行为。 |
| Session | 归类为 | Fullscreen Ctrl+R history picker stale repeated rows on shared timestamp | 类到实例的层级归类关系。 |
| Fullscreen Ctrl+R history picker stale repeated rows on shared timestamp | 集成 | 会话选择器 Session Picker | 历史选择器重复行修复挂到会话选择器锚点。 |
| Tool | 归类为 | Code Mode tool input list >4096 items and large Typed Array refusal boundary | 类到实例的层级归类关系。 |
| Code Mode tool input list >4096 items and large Typed Array refusal boundary | 受边界约束 | Task 任务清单工具组 | 工具输入规模边界约束任务工具调用输入。 |
| Tool | 归类为 | Grep -o empty match, multiline empty line, non-UTF-8 numbering and -A/-B with zero -C fix | 类到实例的层级归类关系。 |
| Grep -o empty match, multiline empty line, non-UTF-8 numbering and -A/-B with zero -C fix | 集成 | Grep 文件内容搜索工具 | Grep 输出模式边界修复挂到 Grep 工具锚点。 |
| MemoryFile | 归类为 | 托管 CLAUDE.md：managed-settings.json 的 claudeMd 内容键 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 托管 CLAUDE.md：managed-settings.json 的 claudeMd 内容键 | 集成 | 托管策略 CLAUDE.md（macOS/Linux/Windows 系统路径） | 托管内容键与系统路径托管文件同属组织级指令作用域；不记录组织内部策略文本。 |
| MemoryFile | 归类为 | claudeMdExcludes：按绝对路径 glob 跳过祖先 CLAUDE.md | 类到实例的层级归类关系，供按类查询其全部实例 |
| claudeMdExcludes：按绝对路径 glob 跳过祖先 CLAUDE.md | 受边界约束 | CLAUDE.md / AGENTS.md 项目指令记忆 | 排除规则是指令加载边界；被排除文件本身仍属公开文档描述的项目指令机制。 |
| MemoryFile | 归类为 | @path 导入语法：递归引用最多四跳 | 类到实例的层级归类关系，供按类查询其全部实例 |
| @path 导入语法：递归引用最多四跳 | 集成 | CLAUDE.md 引用 AGENTS.md：@ 导入与符号链接约束 | 导入深度与路径解析规则挂载到既有 CLAUDE.md/AGENTS.md 引用边界。 |
| Capability | 归类为 | MCP 资源 @ 提及格式：@server:protocol://resource/path | 类到实例的层级归类关系，供按类查询其全部实例 |
| MCP 资源 @ 提及格式：@server:protocol://resource/path | 集成 | MCP 资源与工具调用 | 资源 URI 提及属于 MCP 资源接入能力，不把资源内容或第三方服务条款写入本体。 |
| Capability | 归类为 | 单条提示引用多个 MCP 资源 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 单条提示引用多个 MCP 资源 | 集成 | MCP 资源 @ 提及格式：@server:protocol://resource/path | 多资源引用挂载到资源 URI 提及格式；不推断资源之间的排名或兼容性。 |
| Capability | 归类为 | MCP Prompt 暴露为 /servername:promptname 命令 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MCP Prompt 暴露为 /servername:promptname 命令 | 集成 | Skill 技能执行工具 | MCP Prompt 命令与技能执行入口相关，但 Prompt 不等于 Skill；二者分别建模。 |
| IntegrationArtifact | 归类为 | MCP Tasks：ttlMs、pollIntervalMs 与 statusMessage 任务字段 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MCP Tasks：ttlMs、pollIntervalMs 与 statusMessage 任务字段 | 集成 | MCP Tasks 扩展：服务器侧长任务 | 任务字段挂载到既有 MCP Tasks 扩展；字段语义来自官方 MCP Tasks 文档与 Claude Code MCP 页面。 |
| Tool | 归类为 | NotebookEdit：replace / insert / delete 与 cell_id 定位 | 类到实例的层级归类关系，供按类查询其全部实例 |
| NotebookEdit：replace / insert / delete 与 cell_id 定位 | 集成 | NotebookEdit Jupyter 单元格编辑工具 | 编辑模式与定位字段属于 NotebookEdit 工具行为；不跨 Notebook 做普通字符串替换。 |
| Tool | 归类为 | LSP 代码智能：定义、引用、类型、符号、实现与调用层级 | 类到实例的层级归类关系，供按类查询其全部实例 |
| LSP 代码智能：定义、引用、类型、符号、实现与调用层级 | 集成 | LSP 语言服务器工具 | 导航动作挂载到既有 LSP 工具；语言服务器二进制由插件配置并由用户安装。 |
| Channel | 归类为 | Monitor WebSocket：protocols 子协议握手字段 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Monitor WebSocket：protocols 子协议握手字段 | 经由协议连通 | Monitor 后台监控工具 | 子协议字段经由 WebSocket 通道；凭证不得嵌入 ws/wss URL。 |
| SecurityBoundary | 归类为 | Monitor WebSocket：二进制帧不透传，仅占位提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Monitor WebSocket：二进制帧不透传，仅占位提示 | 受边界约束 | Monitor WebSocket：protocols 子协议握手字段 | 二进制帧与大小限制属于监控通道边界；不记录帧载荷、密钥或内部协议实现。 |
| 会话恢复 Resume/Continue | 集成 | Resume dialog usage-limit estimate | 恢复对话框与会话恢复流程衔接 |
| 会话选择器 Session Picker | 集成 | Picker hides /loop, -p, Agent SDK and background sessions | 选择器可见性边界 |
| 子代理编排 | 受边界约束 | Subagent files skipped for invalid frontmatter | 子代理定义文件加载边界 |
| 嵌套子代理模型默认继承父级 | 集成 | Subagent model alias family and unknown-family resolution | 模型别名解析边界 |
| 子代理编排 | 受边界约束 | Subagent effort fallback when no effort field or parameter | 推理强度回退顺序 |
| 子代理可用工具继承池与 tools/disallowedTools 限制边界 | 受边界约束 | tools allowlist and disallowedTools denylist order | 工具限制字段顺序边界 |
| Subagent `mcpServers` frontmatter field | 集成 | mcpServers inline lifecycle and string reference sharing | MCP 服务器生命周期与引用边界 |
| Bash Shell 命令执行工具 | 受边界约束 | Bash cwd carry-over and non-persistent environment variables | Shell 状态持久化边界 |
| Bash Shell 命令执行工具 | 集成 | BASH_DEFAULT_TIMEOUT_MS and BASH_MAX_TIMEOUT_MS foreground ceiling | 前台命令超时配置边界 |
| Bash/PowerShell 输出流式落盘与读回限额 | 集成 | Bash output valid and failure read-back windows | 输出限额与失败结果边界 |
| 文件编辑工具 Edit / Write / NotebookEdit | 受边界约束 | Non-UTF-8 Edit/Write encoding refusal and U+FFFD guard | 文件编码保护边界 |
| Surface | 归类为 | Agent view 默认打开（Open agent view by default） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Agent view 行摘要（Row summaries） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Agent view PR 状态列（Pull request status） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Agent view 查看与回复（Peek and reply） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | Agent view 附着到会话（Attach to a session） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Agent view 会话筛选（Filter sessions） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 从 Shell 派发代理会话（Dispatch from shell） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Skill | 归类为 | 内置捆绑工作流（Bundled workflows） | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | 工作流计划审批（Approve the plan before it runs） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Skill | 归类为 | 保存并复用工作流（Save the workflow for reuse） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 经插件分发工作流（Distribute a workflow in a plugin） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 工作流输入参数（Pass input to a saved workflow） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 工作流扇出提示缓存（Prompt caching in a fan-out） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Chrome 集成前置条件（Prerequisites） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | 默认启用 Chrome（Enable Chrome by default） | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | Chrome 站点权限（Site permissions） | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | 计划模式下的浏览器工具（Browser tools in plan mode） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Skill | 归类为 | Chrome Web 应用测试流程（Web app testing workflow） | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | Computer use 按会话审批应用（Approve apps per session） | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | Computer use 单会话约束（One session at a time） | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 工作期间隐藏应用边界（Apps are hidden while Claude works） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 截图自动降分辨率（Screenshots are downscaled automatically） | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | Computer use 辅助功能权限（Accessibility permission） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 提示缓存层顺序（How the cache is organized） | 类到实例的层级归类关系，供按类查询其全部实例 |
| ModelService | 归类为 | 提示缓存位置（Where the cache lives） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 模型切换使缓存失效（Switching models） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 推理强度切换使缓存失效（Changing effort level） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | MCP 服务器连接/移除使缓存失效 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 插件启用/停用使缓存失效 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 上下文压缩使缓存失效（Compacting the conversation） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 仓库文件编辑保持缓存（Editing files in your repository） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 缓存 TTL 与请求生命周期（Which TTL each request gets） | 类到实例的层级归类关系，供按类查询其全部实例 |
| RepositoryArtifact | 归类为 | .claude 目录文件参考（File reference） | 类到实例的层级归类关系，供按类查询其全部实例 |
| IntegrationArtifact | 归类为 | 会话暂存目录（Session scratchpad directory） | 类到实例的层级归类关系，供按类查询其全部实例 |
| IntegrationArtifact | 归类为 | 暂存目录平台路径（Scratchpad platform paths） | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 本地应用数据清理边界（Local application data cleanup） | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | 自动记忆保留清理边界（Auto memory retention sweep） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent view 默认打开（Open agent view by default） | 暴露能力 | Claude Code CLI | 默认打开属于 CLI 代理视图入口能力 |
| Agent view 行摘要（Row summaries） | 集成 | Monitor 后台监控工具 | 行摘要服务于后台会话监控视图 |
| Agent view PR 状态列（Pull request status） | 集成 | Task 任务清单工具组 | PR 状态与任务会话行并列展示 |
| Agent view 查看与回复（Peek and reply） | 集成 | 本地 transcript 会话记录 | 查看与回复依托会话 transcript 上下文 |
| Agent view 附着到会话（Attach to a session） | 依赖 | 会话恢复 Resume/Continue | 附着会话需要恢复状态与 transcript 支撑 |
| Agent view 会话筛选（Filter sessions） | 暴露能力 | Claude Code CLI | 筛选条件作用于代理视图面板 |
| 从 Shell 派发代理会话（Dispatch from shell） | 委派 | Background session 后台会话 | shell 派发的会话进入后台会话运行集合 |
| 内置捆绑工作流（Bundled workflows） | 集成 | Workflow 动态工作流工具 | 捆绑流程由动态工作流工具加载执行 |
| 工作流计划审批（Approve the plan before it runs） | 受边界约束 | 权限与沙箱边界 | 计划审批不替代沙箱和工具权限规则 |
| 保存并复用工作流（Save the workflow for reuse） | 集成 | Workflow 动态工作流工具 | 保存的流程再次由 Workflow 工具加载运行 |
| 经插件分发工作流（Distribute a workflow in a plugin） | 捆绑 | 插件打包单元 | 工作流作为插件分发内容被插件打包单元承载 |
| 工作流输入参数（Pass input to a saved workflow） | 集成 | Workflow 动态工作流工具 | 输入参数传给工作流扇出的子代理 |
| 工作流扇出提示缓存（Prompt caching in a fan-out） | 集成 | MCP 服务器连接/移除使缓存失效 | 扇出缓存与 MCP/插件等工具定义变化共同影响命中 |
| Chrome 集成前置条件（Prerequisites） | 集成 | Claude in Chrome 浏览器集成 | 前置条件约束浏览器集成是否可用 |
| 默认启用 Chrome（Enable Chrome by default） | 集成 | Web 浏览器形态 | 默认启用作用于 Web/浏览器形态 |
| Chrome 站点权限（Site permissions） | 受边界约束 | 权限与沙箱边界 | 站点权限纳入权限与沙箱边界 |
| 计划模式下的浏览器工具（Browser tools in plan mode） | 受边界约束 | 权限与沙箱边界 | 计划模式浏览器工具受权限边界约束 |
| Chrome Web 应用测试流程（Web app testing workflow） | 集成 | Claude in Chrome 浏览器集成 | Web 应用测试流程依托 Chrome 浏览器工具 |
| Computer use 按会话审批应用（Approve apps per session） | 受边界约束 | 权限与沙箱边界 | 按会话审批应用属于权限沙箱边界 |
| Computer use 单会话约束（One session at a time） | 受边界约束 | 权限与沙箱边界 | 单会话约束受权限与运行时边界控制 |
| 工作期间隐藏应用边界（Apps are hidden while Claude works） | 受边界约束 | 权限与沙箱边界 | 隐藏应用边界保护代理可见屏幕范围 |
| 截图自动降分辨率（Screenshots are downscaled automatically） | 集成 | Claude Code CLI | 截图降尺度发生在 CLI computer-use 运行链路 |
| Computer use 辅助功能权限（Accessibility permission） | 受边界约束 | 权限与沙箱边界 | 辅助功能权限是操作系统授权边界 |
| 提示缓存层顺序（How the cache is organized） | 集成 | Claude Model / Managed Model Channel | 前缀排序作用于发往模型服务的请求 |
| 提示缓存位置（Where the cache lives） | 依赖 | Claude Model / Managed Model Channel | 缓存位置跟随模型托管通道 |
| 模型切换使缓存失效（Switching models） | 集成 | Claude Model / Managed Model Channel | 模型切换失效规则作用于模型服务缓存 |
| 推理强度切换使缓存失效（Changing effort level） | 集成 | Claude Model / Managed Model Channel | 强度级别缓存属于模型请求通道行为 |
| MCP 服务器连接/移除使缓存失效 | 经由协议连通 | Model Context Protocol (MCP) | MCP 服务器变化改变协议接入的工具定义集合 |
| 插件启用/停用使缓存失效 | 集成 | 插件打包单元 | 插件启停改变打包组件与可用工具 |
| 上下文压缩使缓存失效（Compacting the conversation） | 集成 | 本地 transcript 会话记录 | 压缩作用于会话上下文记录 |
| 仓库文件编辑保持缓存（Editing files in your repository） | 集成 | 本地 transcript 会话记录 | 仓库编辑与会话上下文稳定前缀相关 |
| 缓存 TTL 与请求生命周期（Which TTL each request gets） | 集成 | Claude Model / Managed Model Channel | TTL 规则由模型服务请求生命周期管理 |
| .claude 目录文件参考（File reference） | 依赖 | anthropics/claude-code public repository | 目录参考作为公开仓库文档制品存在 |
| 会话暂存目录（Session scratchpad directory） | 集成 | 本地 transcript 会话记录 | 暂存目录与会话运行产物相邻 |
| 暂存目录平台路径（Scratchpad platform paths） | 集成 | 会话暂存目录（Session scratchpad directory） | 平台路径规则描述暂存目录位置 |
| 本地应用数据清理边界（Local application data cleanup） | 受边界约束 | 权限与沙箱边界 | 本地数据清理边界受权限与保留策略约束 |
| 自动记忆保留清理边界（Auto memory retention sweep） | 集成 | Auto Memory 自动记忆 | 记忆保留扫描约束自动记忆目录 |
| Capability | 归类为 | 会话中途加入仓库后加载 Skills、插件与迟到的 CLAUDE.md | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 远程会话大文件从磁盘流式发送，超限文件按服务端上限拒绝 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 大型 MCP 工具结果降低内存与会话文件体积，超限结果不额外计 token 上传 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | 前台子代理保留任务跟踪工具 TaskCreate/Get/Update/List 与 TodoWrite | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | worktree 隔离子代理首次读文件时不重复加载项目 CLAUDE.md 及其导入 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 后台代理或队友转录中执行 /compact、/clear、/rewind 前先弹窗确认目标 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | 等待审批的后台任务不再显示已完成 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | 全屏模式点击折叠行文字间隙只选中行，不展开完整内容 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件市场被忽略或拒绝时用普通语言说明原因与处理方式 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Skill | 归类为 | 提交前运行名为 verify 的用户或项目技能；纯文档与纯测试提交除外 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | 子代理视图发送即时消息时，运行中的子代理命令转入后台 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 技能或插件命令很多时，斜杠命令按词前缀匹配提升建议响应 | 类到实例的层级归类关系，供按类查询其全部实例 |
| ModelService | 归类为 | 模型调用共享一次重试预算，默认最多发出 14 个请求 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PluginSkill | 归类为 | 发送即时消息把技能自身 Shell 命令转入后台，而不是结束命令 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin | 归类为 | 插件安装拒绝 npm 源中的 Git 仓库或文件夹，依赖仅取注册表包 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | /hooks 打开按事件分组的单一 Hook 列表，查看只需一次回车 | 类到实例的层级归类关系，供按类查询其全部实例 |
| AgentSDK | 归类为 | SDK 优先级 now 消息不取消后台 WebFetch 或 WebSearch，任务保持后台加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Monitor 事件行展示事件打印内容，不重复等待未完成事件的固定描述 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 设置 Schema 只按实际使用的设置文件按需构建部分结构，降低启动时间与内存 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Git trace2 输出配置下 settings.local.json allow 规则不再被留在仓库外 | 类到实例的层级归类关系，供按类查询其全部实例 |
| ModelService | 归类为 | Bedrock 与 Vertex 在默认模型被管理员移除时回退到同档可用旧模型 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | 域名安全检查限流的 WebFetch 错误提示不要循环重试 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CodingAgent | 归类为 | 自动模式子代理回交报告后立即结束，不再额外消耗无人接收的回合 | 类到实例的层级归类关系，供按类查询其全部实例 |
| AgentSDK | 归类为 | 非流式回退请求期间部分消息开启时，每 30 秒发送 ping 流事件保活 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | /resume 或 --resume 可打开运行中后台会话，并把提示作为下一回合发送 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Protocol | 归类为 | 工具自身 _meta anthropic/alwaysLoad=false 时，即使服务器 alwaysLoad 开启也保持延迟加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryFile | 归类为 | Auto-memory 不能从后台会话或 Claude Code 自有工具启动的会话开启；关闭仍允许 | 类到实例的层级归类关系，供按类查询其全部实例 |
| ModelService | 归类为 | 托管策略 availableModels 为空或漏掉启动模型且未设置 model/enforce 时给出网关启动警告 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CodingAgent | 归类为 | Explore 子代理在代理背后自定义模型 ID 不识别时继承该会话模型，不切到 Opus | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | 屏幕阅读器权限对话框不把引用命令和路径读作对话框自身文本 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Protocol | 归类为 | claude mcp add/add-json/remove 在本地配置文件无法写入时不再报成功 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 恢复转录含无良好 Hook 列表的 stop hook 摘要时不再崩溃 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | sandbox.excludedCommands 复合 Bash 命令必须每一部分匹配才能整体豁免 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | Claude 仍在工作时输入的消息不被模型忽略 | 类到实例的层级归类关系，供按类查询其全部实例 |
| AgentSDK | 归类为 | SDK 与无头 -p 会话首轮不再等待逐目录 CLAUDE.md 查找 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Protocol | 归类为 | 无 ToolSearch 会话中新增的中途 MCP/插件工具以延迟定义交付，保护提示缓存 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Channel | 归类为 | 从 Claude 应用分叉 claude --remote-control 或 /remote-control 会话，分叉以后台会话在本机运行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | SessionStart、UserPromptSubmit、PreToolUse、SessionEnd Hook 运行时 Spinner 显示耗时，Esc 可取消等待 SessionStart Hook 的提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | 长思考 45 秒后 Spinner 显示 deep in thought；恢复输出 token 限制时显示 picking the thought back up | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | claude mcp serve 运行中的工具调用每 30 秒发送进度更新，避免空闲超时中止长命令 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Artifact 发布拒绝网络共享路径；仅 --add-dir 映射的网络盘除外 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 会话中途加入仓库后加载 Skills、插件与迟到的 CLAUDE.md | 集成 | 可复用技能工作流 | 仓库技能与工作流上下文在加入仓库后进入会话 |
| 会话中途加入仓库后加载 Skills、插件与迟到的 CLAUDE.md | 集成 | Auto Memory 自动记忆 | 迟到的 CLAUDE.md 属于项目记忆文件加载边界 |
| 远程会话大文件从磁盘流式发送，超限文件按服务端上限拒绝 | 集成 | Remote Control 跨设备会话遥控 | 流式大文件路径同时服务云会话与 Remote Control 文件交付 |
| 远程会话大文件从磁盘流式发送，超限文件按服务端上限拒绝 | 受边界约束 | Bash/PowerShell 输出流式落盘与读回限额 | 内存与读回限额边界同属大体积内容的流式处理规则 |
| 大型 MCP 工具结果降低内存与会话文件体积，超限结果不额外计 token 上传 | 经由协议连通 | Model Context Protocol (MCP) | 大型结果是 MCP 工具调用返回内容 |
| 大型 MCP 工具结果降低内存与会话文件体积，超限结果不额外计 token 上传 | 集成 | Monitor 后台监控工具 | 会话文件体积与后台工具结果记录共享内存约束 |
| 前台子代理保留任务跟踪工具 TaskCreate/Get/Update/List 与 TodoWrite | 委派 | Agent / SendMessage / ListAgents | 任务跟踪工具属于代理与子代理工具池边界 |
| 前台子代理保留任务跟踪工具 TaskCreate/Get/Update/List 与 TodoWrite | 集成 | VS Code agent map 子代理地图（N agents 页脚胶囊） | 子代理工具池状态可在代理地图中观察 |
| worktree 隔离子代理首次读文件时不重复加载项目 CLAUDE.md 及其导入 | 集成 | Auto Memory 自动记忆 | 重复加载对象为项目 CLAUDE.md 及其导入 |
| worktree 隔离子代理首次读文件时不重复加载项目 CLAUDE.md 及其导入 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | worktree 隔离会话状态与上下文加载规则衔接 |
| 后台代理或队友转录中执行 /compact、/clear、/rewind 前先弹窗确认目标 | 集成 | 上下文压缩 Compact | 目标确认规则覆盖 /compact 命令 |
| 后台代理或队友转录中执行 /compact、/clear、/rewind 前先弹窗确认目标 | 集成 | 上下文清理 Clear | 目标确认规则覆盖 /clear 命令 |
| 后台代理或队友转录中执行 /compact、/clear、/rewind 前先弹窗确认目标 | 集成 | /rewind 菜单操作：还原代码/对话/单向/总结 | 目标确认规则覆盖 /rewind 操作 |
| 等待审批的后台任务不再显示已完成 | 受边界约束 | 权限与沙箱边界 | 审批未完成前任务状态受权限决策边界约束 |
| 全屏模式点击折叠行文字间隙只选中行，不展开完整内容 | 暴露能力 | VS Code / Cursor 扩展 | 折叠行交互属于终端与编辑器转录界面 |
| 插件市场被忽略或拒绝时用普通语言说明原因与处理方式 | 集成 | 插件市场 marketplace.json 目录仓库 | 市场错误提示挂到插件市场加载对象 |
| 提交前运行名为 verify 的用户或项目技能；纯文档与纯测试提交除外 | 委派 | Common workflow: delegate research to subagents prompt recipe | 提交前技能检查属于可复用工作流前置步骤 |
| 子代理视图发送即时消息时，运行中的子代理命令转入后台 | 集成 | SendMessage 跨代理/会话消息 | 发送即时消息工具与子代理后台命令状态衔接 |
| 技能或插件命令很多时，斜杠命令按词前缀匹配提升建议响应 | 集成 | 可复用技能工作流 | 命令建议覆盖技能与插件命令入口 |
| 技能或插件命令很多时，斜杠命令按词前缀匹配提升建议响应 | 暴露能力 | VS Code / Cursor 扩展 | 建议响应作用于编辑器与终端命令界面 |
| 模型调用共享一次重试预算，默认最多发出 14 个请求 | 依赖 | Claude Model / Managed Model Channel | 重试预算作用于对模型服务的请求 |
| 发送即时消息把技能自身 Shell 命令转入后台，而不是结束命令 | 集成 | 可复用技能工作流 | 技能 Shell 命令受技能工作流运行边界约束 |
| 插件安装拒绝 npm 源中的 Git 仓库或文件夹，依赖仅取注册表包 | 受边界约束 | 插件市场 marketplace.json 目录仓库 | 安装源策略约束插件市场与插件依赖来源 |
| /hooks 打开按事件分组的单一 Hook 列表，查看只需一次回车 | 集成 | SessionStart / Setup | Hook 列表按 SessionStart 等事件分组展示 |
| SDK 优先级 now 消息不取消后台 WebFetch 或 WebSearch，任务保持后台加载 | 集成 | Claude Agent SDK (TypeScript) | SDK 优先级消息行为属于 SDK 会话能力 |
| SDK 优先级 now 消息不取消后台 WebFetch 或 WebSearch，任务保持后台加载 | 集成 | WebFetch 网页内容抓取工具 | 后台不取消的任务包括 WebFetch |
| Monitor 事件行展示事件打印内容，不重复等待未完成事件的固定描述 | 集成 | Monitor 后台监控工具 | 事件行展示规则属于 Monitor 工具界面 |
| 设置 Schema 只按实际使用的设置文件按需构建部分结构，降低启动时间与内存 | 集成 | 项目本地设置 .claude/settings.local.json | 按需 Schema 构建与本地及托管设置文件加载相关 |
| Git trace2 输出配置下 settings.local.json allow 规则不再被留在仓库外 | 集成 | 项目本地设置 .claude/settings.local.json | 修复对象为本地设置 allow 规则保留范围 |
| Bedrock 与 Vertex 在默认模型被管理员移除时回退到同档可用旧模型 | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | 回退规则作用于第三方模型提供商会话 |
| Bedrock 与 Vertex 在默认模型被管理员移除时回退到同档可用旧模型 | 依赖 | Claude Model / Managed Model Channel | 模型回退通过托管模型通道完成 |
| 域名安全检查限流的 WebFetch 错误提示不要循环重试 | 集成 | WebFetch 网页内容抓取工具 | 安全检查限流规则属于 WebFetch 错误边界 |
| 自动模式子代理回交报告后立即结束，不再额外消耗无人接收的回合 | 委派 | Agent / SendMessage / ListAgents | 子代理回交报告通过代理消息通道送达调用方 |
| 非流式回退请求期间部分消息开启时，每 30 秒发送 ping 流事件保活 | 集成 | Claude Agent SDK (Python wrapper) | SDK 保活事件作用于 SDK 运行时消息流 |
| /resume 或 --resume 可打开运行中后台会话，并把提示作为下一回合发送 | 集成 | 会话恢复 Resume/Continue | 后台会话恢复沿用既有恢复入口与提示投递规则 |
| 工具自身 _meta anthropic/alwaysLoad=false 时，即使服务器 alwaysLoad 开启也保持延迟加载 | 经由协议连通 | Model Context Protocol (MCP) | 工具级延迟加载标记遵循 MCP 工具元数据规则 |
| Auto-memory 不能从后台会话或 Claude Code 自有工具启动的会话开启；关闭仍允许 | 受边界约束 | Auto Memory 开关作用域与限制（/memory 切换 / autoMemoryEnabled / 环境变量） | Auto-memory 开关作用域由会话来源边界决定 |
| 托管策略 availableModels 为空或漏掉启动模型且未设置 model/enforce 时给出网关启动警告 | 依赖 | Claude Model / Managed Model Channel | 网关模型策略警告约束启动模型选择 |
| Explore 子代理在代理背后自定义模型 ID 不识别时继承该会话模型，不切到 Opus | 委派 | Agent / SendMessage / ListAgents | Explore 子代理模型继承属于子代理委派边界 |
| 屏幕阅读器权限对话框不把引用命令和路径读作对话框自身文本 | 受边界约束 | 权限与沙箱边界 | 对话框文本归属受权限提示展示边界约束 |
| claude mcp add/add-json/remove 在本地配置文件无法写入时不再报成功 | 经由协议连通 | Model Context Protocol (MCP) | 配置写入命令管理 MCP Server 注册配置 |
| 恢复转录含无良好 Hook 列表的 stop hook 摘要时不再崩溃 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | 残缺 Hook 摘要在恢复状态还原路径处理 |
| 恢复转录含无良好 Hook 列表的 stop hook 摘要时不再崩溃 | 集成 | SessionEnd 会话结束事件 | 记录残缺类型来自 stop hook 摘要与 Hook 列表边界 |
| sandbox.excludedCommands 复合 Bash 命令必须每一部分匹配才能整体豁免 | 受边界约束 | 权限与沙箱边界 | 复合命令豁免规则受沙箱权限边界约束 |
| Claude 仍在工作时输入的消息不被模型忽略 | 集成 | 恢复状态还原：历史/中断工具/模型/后台任务 | 工作期间输入消息与会话状态保留衔接 |
| SDK 与无头 -p 会话首轮不再等待逐目录 CLAUDE.md 查找 | 集成 | Claude Agent SDK (Python wrapper) | 无头会话启动路径属于 SDK 与命令行会话能力 |
| SDK 与无头 -p 会话首轮不再等待逐目录 CLAUDE.md 查找 | 集成 | Auto Memory 自动记忆 | 首轮跳过的查找对象为 CLAUDE.md 项目记忆文件 |
| 无 ToolSearch 会话中新增的中途 MCP/插件工具以延迟定义交付，保护提示缓存 | 经由协议连通 | Model Context Protocol (MCP) | 中途工具延迟定义涉及 MCP 与插件服务器工具清单 |
| 从 Claude 应用分叉 claude --remote-control 或 /remote-control 会话，分叉以后台会话在本机运行 | 集成 | Remote Control 跨设备会话遥控 | 分叉运行对象为 Remote Control 跨设备会话 |
| SessionStart、UserPromptSubmit、PreToolUse、SessionEnd Hook 运行时 Spinner 显示耗时，Esc 可取消等待 SessionStart Hook 的提示 | 集成 | SessionStart / Setup | 反馈事件覆盖 SessionStart Hook 运行 |
| SessionStart、UserPromptSubmit、PreToolUse、SessionEnd Hook 运行时 Spinner 显示耗时，Esc 可取消等待 SessionStart Hook 的提示 | 集成 | UserPromptSubmit 提示词提交事件 | 反馈事件覆盖 UserPromptSubmit Hook 运行 |
| SessionStart、UserPromptSubmit、PreToolUse、SessionEnd Hook 运行时 Spinner 显示耗时，Esc 可取消等待 SessionStart Hook 的提示 | 集成 | SessionEnd 会话结束事件 | 反馈事件覆盖 SessionEnd Hook 运行 |
| 长思考 45 秒后 Spinner 显示 deep in thought；恢复输出 token 限制时显示 picking the thought back up | 暴露能力 | VS Code / Cursor 扩展 | 思考进度指示器属于代理会话界面 |
| claude mcp serve 运行中的工具调用每 30 秒发送进度更新，避免空闲超时中止长命令 | 集成 | claude mcp serve 下 Agent 工具可用子代理类型修复 | 进度更新挂在 claude mcp serve 的服务器运行态 |
| Artifact 发布拒绝网络共享路径；仅 --add-dir 映射的网络盘除外 | 受边界约束 | enableArtifact / disableArtifact Artifact 工具开关 | 发布路径拒绝规则受 Artifact 工具配置与边界约束 |
| SecurityBoundary | 归类为 | HIPAA 配置：BAA 覆盖的 Claude Code CLI / Desktop Code 本地模式边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Zero Data Retention (ZDR) 组织级配置覆盖边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | OAuth 令牌与 API Key 认证用途区分边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryFile | 归类为 | AGENTS.md 可在项目指令上下文中等位替代 CLAUDE.md 加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 子代理仅回传最终摘要与少量元数据，主体读取留在子代理上下文 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | /fewer-permission-prompts 将近期只读 Bash 与 MCP 调用写入本地设置允许列表 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HIPAA 配置：BAA 覆盖的 Claude Code CLI / Desktop Code 本地模式边界 | 受边界约束 | 权限与沙箱边界 | HIPAA 配置覆盖范围受产品运行模式与路由边界约束 |
| HIPAA 配置：BAA 覆盖的 Claude Code CLI / Desktop Code 本地模式边界 | 集成 | Claude Code CLI | 受 HIPAA 配置约束的 CLI 运行形态 |
| Zero Data Retention (ZDR) 组织级配置覆盖边界 | 受边界约束 | 权限与沙箱边界 | ZDR 数据保留边界属于组织合规约束 |
| Zero Data Retention (ZDR) 组织级配置覆盖边界 | 依赖 | Claude Model / Managed Model Channel | ZDR 配置作用于 Claude 模型托管会话通道 |
| OAuth 令牌与 API Key 认证用途区分边界 | 受边界约束 | 权限与沙箱边界 | 认证凭证用途区分受安全边界约束 |
| OAuth 令牌与 API Key 认证用途区分边界 | 集成 | claude auth login 登录命令（--email/--sso/--console） | 认证边界挂靠官方登录命令流程 |
| AGENTS.md 可在项目指令上下文中等位替代 CLAUDE.md 加载 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | AGENTS.md 与 CLAUDE.md 在项目指令上下文等位 |
| AGENTS.md 可在项目指令上下文中等位替代 CLAUDE.md 加载 | 集成 | AGENTS.md 指令文件 | 新条目明确 AGENTS.md 自身加载位置与替代关系 |
| 子代理仅回传最终摘要与少量元数据，主体读取留在子代理上下文 | 集成 | 子代理编排 | 回传摘要机制属于子代理编排能力 |
| 子代理仅回传最终摘要与少量元数据，主体读取留在子代理上下文 | 集成 | 压缩、清理与上下文窗口管理 | 主体读取隔离与上下文窗口管理相关 |
| /fewer-permission-prompts 将近期只读 Bash 与 MCP 调用写入本地设置允许列表 | 受边界约束 | 权限与沙箱边界 | 允许列表写入受权限提示边界约束 |
| /fewer-permission-prompts 将近期只读 Bash 与 MCP 调用写入本地设置允许列表 | 集成 | 项目本地设置 .claude/settings.local.json | 允许项写入项目本地设置文件 |
| 团队任务领取的文件锁与竞态防护 | 集成 | 团队任务清单：分配、领取与依赖阻塞 | 文件锁语义依附共享任务清单的分配、领取与依赖阻塞流程 |
| 权限规则求值顺序先于规则粒度：deny → ask → allow | 受边界约束 | 权限规则求值顺序：deny → ask → allow | 顺序规则记录 deny/ask/allow 求值先于规则粒度匹配 |
| MCP allow 规则工具名 glob 必须带固定服务器前缀 | 集成 | 工具名通配规则：全工具名匹配；`*` 匹配全部工具，`mcp__*` 匹配全部 MCP 工具 | MCP allow glob 前缀约束属于工具名通配规则的一部分 |
| 网络路径读取的独立权限检查与凭证外发边界 | 受边界约束 | 附加目录只授予文件访问，不成为完整配置根 | 网络路径检查与附加目录文件访问边界分开建模 |
| claude -p / headless 运行内存占用改进 | 集成 | 脚本结构化会话接口 -p JSON / stream-json | 无头 -p 内存改进挂到结构化脚本会话接口。 |
| 工具搜索中完整展示可容纳的长 MCP 工具描述 | 集成 | MCP 资源与工具调用 | MCP 工具描述展示规则挂到 MCP 资源与工具调用能力。 |
| 代理/网关请求体积限制下长会话压缩恢复改进 | 集成 | Long conversation resume peak memory improvement | 体积限制恢复规则挂到长会话恢复改进锚点。 |
| Capability | 归类为 | SessionStart Hook 返回 reloadSkills 后重扫技能目录 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStart Hook 返回 reloadSkills 后重扫技能目录 | 集成 | Skills、Hooks、Memory 与插件 | 技能重扫机制属于 Skills、Hooks 与插件协同能力。 |
| Capability | 归类为 | SessionStart Hook 通过 CLAUDE_ENV_FILE 持久化会话环境变量 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStart Hook 通过 CLAUDE_ENV_FILE 持久化会话环境变量 | 集成 | Skills、Hooks、Memory 与插件 | 环境变量持久化属于 SessionStart Hook 输出与会话运行环境协同。 |
| PermissionMode | 归类为 | 列表型设置合并规则与 fallbackModel/modelPicker 等特殊有序键例外 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 列表型设置合并规则与 fallbackModel/modelPicker 等特殊有序键例外 | 集成 | 同类列表键合并而非整体覆盖 | 特殊有序模型键是普通列表合并规则的例外边界。 |
| MemoryFile | 归类为 | CLAUDE.md @path 导入支持递归路径与四跳深度 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE.md @path 导入支持递归路径与四跳深度 | 集成 | MEMORY.md 记忆索引文件 | 导入路径规则挂到 CLAUDE.md/记忆文件索引。 |
| MemoryFile | 归类为 | Project instructions 配置选择 CLAUDE.md、AGENTS.md 或二者共同加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Project instructions 配置选择 CLAUDE.md、AGENTS.md 或二者共同加载 | 集成 | Auto Memory 自动记忆 | 指令文件选择器边界挂到自动记忆与项目指令配置。 |
| MemoryFile | 归类为 | 设置读取的 AGENTS.md 与 CLAUDE.md 在 Hook、附加目录和外部导入审批上的差异 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 设置读取的 AGENTS.md 与 CLAUDE.md 在 Hook、附加目录和外部导入审批上的差异 | 集成 | AGENTS.md 可在项目指令上下文中等位替代 CLAUDE.md 加载 | AGENTS.md 差异边界挂靠既有等位替代关系条目。 |
| MemoryFile | 归类为 | 跨编码工具共享 AGENTS.md 与 /init、/import 指令迁移边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 跨编码工具共享 AGENTS.md 与 /init、/import 指令迁移边界 | 集成 | MEMORY.md 记忆索引文件 | 跨工具指令共享与迁移挂到记忆文件索引。 |
| MemoryFile | 归类为 | /memory 命令列出用户与项目记忆文件并支持打开新建和切换自动记忆 | 类到实例的层级归类关系，供按类查询其全部实例 |
| /memory 命令列出用户与项目记忆文件并支持打开新建和切换自动记忆 | 集成 | Auto Memory 自动记忆 | 记忆文件查看编辑命令挂靠自动记忆能力。 |
| CodingAgent | 归类为 | 队友可复用项目、用户、托管或插件作用域的子代理定义 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 队友可复用项目、用户、托管或插件作用域的子代理定义 | 集成 | 队友角色复用子代理定义 | 子代理定义作用域补充既有队友角色复用锚点。 |
| Capability | 归类为 | 团队任务粒度：自包含交付单元、每名队友约五到六个任务 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 团队任务粒度：自包含交付单元、每名队友约五到六个任务 | 集成 | 共享任务列表（pending/in-progress/completed/依赖阻塞） | 任务粒度规则挂到共享任务清单流程。 |
| Tool | 归类为 | NotebookEdit 替换代码单元格会清除执行计数与已保存输出 | 类到实例的层级归类关系，供按类查询其全部实例 |
| NotebookEdit 替换代码单元格会清除执行计数与已保存输出 | 集成 | NotebookEdit Jupyter 单元格编辑工具 | 单元格输出清除边界挂靠 NotebookEdit 工具。 |
| CodingAgent | 归类为 | 内置 web-fetch 子代理的调用模型、关闭条件与替代直连 WebFetch | 类到实例的层级归类关系，供按类查询其全部实例 |
| 内置 web-fetch 子代理的调用模型、关闭条件与替代直连 WebFetch | 集成 | WebFetch 网页内容抓取工具 | WebFetch 子代理模型与关闭边界挂靠 WebFetch 工具。 |
| 频道通知载荷：content 事件体与 meta 路由属性 | 集成 | Channels 事件接入通道 | 频道通知载荷挂到 Channels 事件接入通道 |
| 频道通知载荷：content 事件体与 meta 路由属性 | 经由协议连通 | Model Context Protocol (MCP) | 通知经标准 MCP 通知通道传输 |
| 频道入站发送者白名单门禁（sender allowlist gate） | 受边界约束 | Channels 事件接入通道 | 入站门禁约束频道外部事件接收 |
| 频道入站发送者白名单门禁（sender allowlist gate） | 受边界约束 | Channel 权限转发受发送者白名单门禁约束 | 发送者门禁与权限转发可信发送者边界对齐 |
| 频道权限转发请求字段：request_id、tool_name、description、input_preview | 集成 | 频道权限提示远程转发（permission relay） | 请求字段属于权限转发提示协议 |
| claude/channel/permission 权限转发能力声明 | 集成 | 频道权限提示远程转发（permission relay） | 能力声明开启权限转发接收 |
| claude/channel/permission 权限转发能力声明 | 受边界约束 | 频道入站发送者白名单门禁（sender allowlist gate） | 权限转发能力受已认证发送者门禁约束 |
| Tool | 归类为 | Read 大文件 PARTIAL view 截断提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Artifact 发布拒绝未声明连接器工具名 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CIIntegration | 归类为 | 自托管 Runner 恢复会话保留任务清单 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | 队友权限提示邮箱短暂锁定导致重复答复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 策略助手超时与刷新间隔定时器上限钳制 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CIIntegration | 归类为 | Runner 工单到注册与首会话生命周期指标 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | 托管技能插件锁定下附加目录子代理加载边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 键位和弦解绑等待与超时提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | /workflows 打开运行中工作流代理地图 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | claudeCode.escapeStopsClaude Escape 停止开关 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | claudeCode.pinPrompt 消息输入框固定开关 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | claudeCode.contextUsageThreshold 上下文指标阈值 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Read 大文件 PARTIAL view 截断提示 | 集成 | Read 文件读取工具 | 截断提示作用于 Read 文件读取工具的超限首页返回。 |
| Artifact 发布拒绝未声明连接器工具名 | 集成 | Artifact 制品发布工具 | 连接器工具名校验属于 Artifact 发布流程的前置检查。 |
| 自托管 Runner 恢复会话保留任务清单 | 集成 | TaskList 任务清单列表工具 | 恢复会话时任务清单与 TaskList 工具状态保持关联。 |
| 自托管 Runner 恢复会话保留任务清单 | 集成 | anthropics/claude-code-action | Runner 恢复状态属于流水线集成运行上下文。 |
| 队友权限提示邮箱短暂锁定导致重复答复 | 集成 | Agent mailbox 消息邮箱（JSON 收件箱文件） | 重复答复竞态通过队友邮箱写入链路暴露。 |
| 队友权限提示邮箱短暂锁定导致重复答复 | 受边界约束 | Agent mailbox delivery success boundary（write-to-recipient mailbox succeeds） | 邮箱写入成功语义不能被重复权限答复替代。 |
| 策略助手超时与刷新间隔定时器上限钳制 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 策略助手定时器字段跟随托管设置策略配置。 |
| Runner 工单到注册与首会话生命周期指标 | 集成 | anthropics/claude-code-action | 生命周期指标采集于流水线 Runner 运行阶段。 |
| 托管技能插件锁定下附加目录子代理加载边界 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 子代理加载范围受托管 Skills/插件锁定策略约束。 |
| 托管技能插件锁定下附加目录子代理加载边界 | 集成 | 共享项目设置 .claude/settings.json | 附加目录与项目共享设置共同决定可加载范围。 |
| 键位和弦解绑等待与超时提示 | 暴露能力 | Terminal CLI 终端命令行形态 | 和弦解绑超时提示出现在终端/编辑器键位交互层。 |
| /workflows 打开运行中工作流代理地图 | 集成 | Workflow 动态工作流工具 | /workflows 入口导航到运行中工作流的代理地图。 |
| claudeCode.escapeStopsClaude Escape 停止开关 | 集成 | Terminal CLI 终端命令行形态 | Escape 快捷键行为作用于编辑器交互表面。 |
| claudeCode.pinPrompt 消息输入框固定开关 | 集成 | Terminal CLI 终端命令行形态 | 输入框固定开关作用于终端/编辑器界面布局。 |
| claudeCode.contextUsageThreshold 上下文指标阈值 | 集成 | 会话记录与上下文衔接 | 上下文用量阈值依据会话上下文状态触发界面提示。 |
| Capability | 归类为 | 示例子代理：code-reviewer 代码评审代理 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 示例子代理：debugger 调试排错代理 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 示例子代理：data scientist 数据分析代理 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 示例子代理：database query validator 只读 SQL 校验代理 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 动态工作流：逐文件审计同类问题并交叉验证 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 动态工作流：循环修复直到检查通过或无进展 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 动态工作流：隔离副本并行迁移多文件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 动态工作流：逐文件评审并汇总去重排名 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 动态工作流：跨公开来源并行调研同一主题 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 动态工作流：轮次搜索直到问题清单不再增长 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 工作流代理规模指引（size guideline） | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | 动态工作流关闭范围：个人 / 托管组织设置 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CIIntegration | 归类为 | GitHub Action 自动识别交互模式与自动化模式 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CIIntegration | 归类为 | GitHub Action beta 到 v1 升级：移除 mode 输入 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 示例子代理：code-reviewer 代码评审代理 | 委派 | General-purpose 通用子代理 | 评审示例代理挂在通用子代理定义模式下 |
| 示例子代理：debugger 调试排错代理 | 委派 | General-purpose 通用子代理 | 调试示例代理挂在通用子代理定义模式下 |
| 示例子代理：data scientist 数据分析代理 | 委派 | General-purpose 通用子代理 | 数据分析示例代理挂在通用子代理定义模式下 |
| 示例子代理：database query validator 只读 SQL 校验代理 | 委派 | General-purpose 通用子代理 | 只读 SQL 校验示例代理挂在通用子代理定义模式下 |
| 示例子代理：database query validator 只读 SQL 校验代理 | 受边界约束 | 工作区信任对话框与 allow 规则生效前提 | 只读命令校验边界不替代工作区信任与文件访问权限 |
| 动态工作流：逐文件审计同类问题并交叉验证 | 依赖 | Workflow 动态工作流工具 | 逐文件审计模式由动态 Workflow 工具编排 |
| 动态工作流：循环修复直到检查通过或无进展 | 依赖 | Workflow 动态工作流工具 | 循环修复模式由动态 Workflow 工具编排 |
| 动态工作流：隔离副本并行迁移多文件 | 依赖 | Workflow 动态工作流工具 | 隔离并行迁移模式由动态 Workflow 工具编排 |
| 动态工作流：逐文件评审并汇总去重排名 | 依赖 | Workflow 动态工作流工具 | 汇总评审模式由动态 Workflow 工具编排 |
| 动态工作流：跨公开来源并行调研同一主题 | 依赖 | Workflow 动态工作流工具 | 并行来源调研模式由动态 Workflow 工具编排 |
| 动态工作流：轮次搜索直到问题清单不再增长 | 依赖 | Workflow 动态工作流工具 | 轮次搜索停止规则由动态 Workflow 工具编排 |
| 工作流代理规模指引（size guideline） | 集成 | Workflow 动态工作流工具 | 规模指引作用于工作流生成阶段的代理数量选择 |
| 动态工作流关闭范围：个人 / 托管组织设置 | 受边界约束 | 云会话设置可达范围 | 组织级关闭边界与托管设置作用域一致 |
| GitHub Action 自动识别交互模式与自动化模式 | 集成 | Action 交互模式（@claude 触发短语） | 模式识别补充既有交互模式与自动化模式划分 |
| GitHub Action 自动识别交互模式与自动化模式 | 受边界约束 | 触发者写权限检查 | 无论哪种模式，触发者写权限检查都先于代理运行 |
| GitHub Action beta 到 v1 升级：移除 mode 输入 | 集成 | anthropics/claude-code-action | 升级规则作用于 GitHub Action 仓库引用 |
| GitHub Action beta 到 v1 升级：移除 mode 输入 | 集成 | Action 常用输入参数集 | 旧 mode 输入被自动模式检测替代，参数迁移需同步核对 |
| CIIntegration | 归类为 | 定时任务 API trigger：外部程序调用触发运行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CIIntegration | 归类为 | 定时任务 GitHub trigger：仓库事件触发运行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | 定时任务仓库与分支权限边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Protocol | 归类为 | 定时任务使用的已连接 claude.ai 连接器 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Remote Control Trusted Devices 受信设备登记边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Surface | 归类为 | Claude Desktop Code tab 会话界面 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Product | 归类为 | Claude Desktop 平台安装包：macOS / Windows / Linux beta | 类到实例的层级归类关系，供按类查询其全部实例 |
| AgentSDK | 归类为 | Agent SDK Hosting：宿主应用部署位置 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Agent SDK Securely deploying AI agents 部署安全边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 检查点边界：外部与并发会话改动不被跟踪 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 定时任务 API trigger：外部程序调用触发运行 | 依赖 | 云端定时任务 Cloud Scheduled Tasks | API 触发作用于云端定时任务运行 |
| 定时任务 GitHub trigger：仓库事件触发运行 | 依赖 | 云端定时任务 Cloud Scheduled Tasks | GitHub 触发作用于云端定时任务运行 |
| 定时任务 GitHub trigger：仓库事件触发运行 | 集成 | RemoteTrigger 云端定时任务工具 | 仓库事件触发与远程任务触发工具口径衔接 |
| 定时任务仓库与分支权限边界 | 受边界约束 | 定时任务 GitHub trigger：仓库事件触发运行 | GitHub 触发运行先受仓库与分支权限边界约束 |
| 定时任务使用的已连接 claude.ai 连接器 | 集成 | 定时任务 API trigger：外部程序调用触发运行 | 任务运行可使用已连接连接器读取或写入外部服务 |
| 定时任务使用的已连接 claude.ai 连接器 | 集成 | 定时任务 GitHub trigger：仓库事件触发运行 | GitHub 触发的任务同样受连接器配置范围约束 |
| Remote Control Trusted Devices 受信设备登记边界 | 受边界约束 | Remote Control 跨设备会话遥控 | 受信设备登记是 Remote Control 连接安全边界的一部分 |
| Claude Desktop Code tab 会话界面 | 集成 | 桌面应用 | Code tab 是桌面应用内的 Claude Code 会话表面 |
| Claude Desktop 平台安装包：macOS / Windows / Linux beta | 捆绑 | 桌面应用 | 平台安装包分发桌面应用表面；安装包本身为专有分发制品 |
| Agent SDK Hosting：宿主应用部署位置 | 依赖 | Claude Agent SDK (Python wrapper) | Hosting 部署主题挂靠 Python Agent SDK 锚点；TypeScript SDK 同理适用 |
| Agent SDK Securely deploying AI agents 部署安全边界 | 受边界约束 | Claude Agent SDK (Python wrapper) | 生产部署安全边界约束 SDK 代理宿主应用 |
| 检查点边界：外部与并发会话改动不被跟踪 | 受边界约束 | 检查点回溯 Checkpointing | 外部改动排除在检查点跟踪与恢复范围之外 |
| 检查点边界：外部与并发会话改动不被跟踪 | 集成 | 检查点追踪边界：Bash/子代理/外部改动不完整还原 | 补充既有检查点限制中外部改动不完整还原的口径 |
| Capability | 归类为 | UltraReview diff size limit and empty-diff fallback | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | UltraReview background running review tracked by /tasks | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | UltraReview --trust-workspace one-run folder trust boundary | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Advisor common main/advisor model pairings | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Advisor toggle preserves main-model prompt cache prefix | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod event matcher filter narrows on() hook event handling | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | Mod tool.call hook pending approval before user decision | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod tool.check e.isReadOnly read-only tool-call report | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod hook middleware chain execution order and outer mod | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod background timer jobs via $.clock.every and $.clock.after | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod background job $.prompt.submit starts a new idle session turn | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Mod post-interruption queued prompt/command drop boundary | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod dialog holdToasts delays notifications while decision pane shows | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod theme backdrop and Backdrop render site | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod theme sound layers and session cue lifecycle | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Mod pane keyboard focus, autoFocus and control hotkey rules | 类到实例的层级归类关系，供按类查询其全部实例 |
| UltraReview diff size limit and empty-diff fallback | 集成 | UltraReview background running review tracked by /tasks | 审查规模门槛与后台审查任务跟踪同属 UltraReview 流程 |
| UltraReview background running review tracked by /tasks | 集成 | Claude Mods 插件深度行为修改机制 | 后台任务跟踪对应 Mod/插件运行态面板与任务清单机制 |
| UltraReview --trust-workspace one-run folder trust boundary | 受边界约束 | 权限与沙箱边界 | 文件夹信任与单次信任标志受工作区权限沙箱边界约束 |
| Advisor common main/advisor model pairings | 集成 | Claude Model / Managed Model Channel | 主模型与 advisor 模型配对经由 Claude 模型服务通道调用 |
| Advisor toggle preserves main-model prompt cache prefix | 依赖 | Claude Model / Managed Model Channel | 缓存前缀保留与 advisor 调用读取依赖模型服务的提示缓存行为 |
| Mod event matcher filter narrows on() hook event handling | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | matcher 是 Mod 插件 Hook 模块的事件过滤参数 |
| Mod tool.call hook pending approval before user decision | 受边界约束 | 权限与沙箱边界 | 挂起工具调用等待用户审批属于权限沙箱与审批边界 |
| Mod tool.check e.isReadOnly read-only tool-call report | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 只读标志由 tool.check Mod Hook 模块读取并报告 |
| Mod hook middleware chain execution order and outer mod | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 中间件链顺序描述 Mod Hook 模块的执行层关系 |
| Mod background timer jobs via $.clock.every and $.clock.after | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 定时器后台工作属于 Mod Hook 模块跨事件能力 |
| Mod background job $.prompt.submit starts a new idle session turn | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | 后台任务提交 prompt 是 Mod 模块启动新回合的接口 |
| Mod post-interruption queued prompt/command drop boundary | 受边界约束 | 权限与沙箱边界 | 中断后队列丢弃规则受会话权限与任务生命周期边界约束 |
| Mod dialog holdToasts delays notifications while decision pane shows | 集成 | Claude Mods 插件深度行为修改机制 | toast 延迟显示属于 Mod 界面行为机制 |
| Mod theme backdrop and Backdrop render site | 集成 | Claude Mods 插件深度行为修改机制 | 背景主题与渲染站点属于 Mod 界面绘制机制 |
| Mod theme sound layers and session cue lifecycle | 集成 | Claude Mods 插件深度行为修改机制 | 主题声音生命周期属于 Mod 界面与主题能力 |
| Mod pane keyboard focus, autoFocus and control hotkey rules | 集成 | Claude Mods 插件深度行为修改机制 | Pane 焦点与控件热键属于 Mod 界面交互规则 |
| Session | 归类为 | 检查点：仅 Bash 命令改动的文件不被跟踪 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 检查点：子代理编辑是否恢复取决于运行模式 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | 检查点：回合进行中输入的消息没有独立检查点 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 检查点恢复：符号链接与硬链接路径跳过 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | 检查点不是版本控制替代品 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | AskUserQuestion 多选选项、Other 行与备注自由文本输入 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Bash 工具每条命令在独立进程中运行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | WebSearch 后端返回标题与 URL，不抓取结果页 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool | 归类为 | Write 以完整内容创建或覆盖文件，不追加或合并 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 检查点：仅 Bash 命令改动的文件不被跟踪 | 集成 | 检查点回溯 Checkpointing | Bash-only 文件跟踪限制属于会话检查点的恢复边界。 |
| 检查点：子代理编辑是否恢复取决于运行模式 | 集成 | 检查点回溯 Checkpointing | 子代理编辑恢复条件由检查点会话状态与运行模式共同决定。 |
| 检查点：回合进行中输入的消息没有独立检查点 | 集成 | /rewind 菜单操作：还原代码/对话/单向/总结 | 回合中消息的独立检查点缺失体现在 /rewind 菜单恢复选择中。 |
| 检查点恢复：符号链接与硬链接路径跳过 | 受边界约束 | 检查点回溯 Checkpointing | 链接路径跳过规则受检查点恢复范围约束。 |
| 检查点不是版本控制替代品 | 受边界约束 | 检查点回溯 Checkpointing | 会话检查点与长期版本控制职责分离。 |
| AskUserQuestion 多选选项、Other 行与备注自由文本输入 | 集成 | AskUserQuestion 多选澄清提问工具 | 选项、Other 行与备注输入属于 AskUserQuestion 交互能力。 |
| Bash 工具每条命令在独立进程中运行 | 集成 | Bash/PowerShell 输出流式落盘与读回限额 | 命令独立进程边界与 Bash 输出读回限额同属 Bash 工具运行规则。 |
| WebSearch 后端返回标题与 URL，不抓取结果页 | 集成 | WebSearch 网络搜索工具 | 搜索标题/URL 返回与页面抓取分离属于 WebSearch 工具行为边界。 |
| Write 以完整内容创建或覆盖文件，不追加或合并 | 集成 | Write 文件创建/覆盖工具 | 完整覆盖、不追加合并的写入口径属于 Write 工具行为。 |
| PowerShell 预览限制：不加载 PowerShell profile；Windows 平台不支持沙箱 | 集成 | PowerShell 原生命令工具 | 官方公开文档边界挂载到既有工具/能力锚点 |
| settings `defaultShell`、Hook `shell` 与 Skill frontmatter `shell` 选择 PowerShell 的作用域边界 | 集成 | PowerShell 原生命令工具 | 官方公开文档边界挂载到既有工具/能力锚点 |
| 已结束子代理恢复时占用新槽位且不先检查并发上限，可能使运行数量越过限制 | 集成 | Concurrent subagent limit and `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | 官方公开文档边界挂载到既有工具/能力锚点 |
| WebSearch 每会话次数上限可由环境变量调高但不能关闭；交互式会话按速率补充，补充速率可配置 | 集成 | WebSearch 网络搜索工具 | 官方公开文档边界挂载到既有工具/能力锚点 |
| 队友任务跟踪工具默认跟随模型；shell 导出的 todo 开关不会自动传入队友，需通过会话 settings env 显式配置 | 集成 | CLAUDE_CODE_ENABLE_TODO_TOOLS 任务工具跨模型开启变量 | 官方公开文档边界挂载到既有工具/能力锚点 |
| 组织策略关闭 WebFetch 后，策略允许配置加载时无需重启即可恢复可用；策略未加载时按提示修复 | 集成 | WebFetch 网页内容抓取工具 | 官方公开文档边界挂载到既有工具/能力锚点 |
| CIIntegration | 归类为 | GitLab CI/CD Google Cloud Agent Platform 使用 Workload Identity Federation | 类到实例的层级归类关系，供按类查询其全部实例 |
| GitLab CI/CD Google Cloud Agent Platform 使用 Workload Identity Federation | 集成 | GitLab CI/CD 流水线集成 | 云身份联邦认证挂靠既有 GitLab CI/CD 流水线集成。 |
| CIIntegration | 归类为 | GitLab MR 创建、Issue 转代码与项目感知行为 | 类到实例的层级归类关系，供按类查询其全部实例 |
| GitLab MR 创建、Issue 转代码与项目感知行为 | 集成 | GitLab CI/CD 流水线集成 | GitLab 作业能力边界挂靠既有流水线集成。 |
| Surface | 归类为 | JetBrains IDE diff viewer 代码变更查看与 Diff 工具设置 | 类到实例的层级归类关系，供按类查询其全部实例 |
| JetBrains IDE diff viewer 代码变更查看与 Diff 工具设置 | 集成 | JetBrains IDE 插件接入面（IntelliJ IDEA / PyCharm / WebStorm 等） | IDE 差异查看能力挂靠 JetBrains 插件接入面。 |
| Surface | 归类为 | JetBrains 当前选择或标签页上下文自动共享给 Claude Code | 类到实例的层级归类关系，供按类查询其全部实例 |
| JetBrains 当前选择或标签页上下文自动共享给 Claude Code | 集成 | JetBrains IDE 插件接入面（IntelliJ IDEA / PyCharm / WebStorm 等） | 选择上下文共享边界挂靠 JetBrains 插件接入面。 |
| Tool | 归类为 | JetBrains 通过 getDiagnostics 读取 IDE lint 与语法检查诊断 | 类到实例的层级归类关系，供按类查询其全部实例 |
| JetBrains 通过 getDiagnostics 读取 IDE lint 与语法检查诊断 | 集成 | JetBrains IDE 插件接入面（IntelliJ IDEA / PyCharm / WebStorm 等） | 诊断读取工具边界挂靠 JetBrains 插件接入面。 |
| Tool | 归类为 | JetBrains 文件引用快捷键插入 @file:line 范围引用 | 类到实例的层级归类关系，供按类查询其全部实例 |
| JetBrains 文件引用快捷键插入 @file:line 范围引用 | 集成 | JetBrains IDE 插件接入面（IntelliJ IDEA / PyCharm / WebStorm 等） | 文件引用快捷键挂靠 JetBrains 插件接入面。 |
| Surface | 归类为 | /mobile、/ios、/android 显示 QR 码并打开对应应用商店 | 类到实例的层级归类关系，供按类查询其全部实例 |
| /mobile、/ios、/android 显示 QR 码并打开对应应用商店 | 集成 | Claude mobile app 移动端会话形态 | 移动入口命令挂靠既有移动端会话形态。 |
| Channel | 归类为 | 移动端 Dispatch 是在应用内发送消息的任务通道 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 移动端 Dispatch 是在应用内发送消息的任务通道 | 集成 | Dispatch 任务派发通道 | Dispatch 任务形态边界挂靠既有派发通道。 |
| Capability | 归类为 | Claude Code 操作系统、内存/处理器、网络与 Shell 系统要求 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Code 操作系统、内存/处理器、网络与 Shell 系统要求 | 集成 | claude doctor 安装与设置只读诊断 | 系统安装要求挂靠 doctor 安装诊断能力。 |
| Capability | 归类为 | 原生安装、包管理器与 npm 卸载及配置文件移除路径 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 原生安装、包管理器与 npm 卸载及配置文件移除路径 | 集成 | claude doctor 安装与设置只读诊断 | 卸载与配置移除边界挂靠安装诊断能力。 |
| Capability | 归类为 | 磁盘满、配额耗尽、inode 不足与命令未启动错误类别 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 磁盘满、配额耗尽、inode 不足与命令未启动错误类别 | 集成 | Troubleshooting 常见问题排障指南 | 磁盘资源错误类别挂靠既有排障指南。 |
| Session | 归类为 | Not enough messages to compact：会话轮次过少导致无法压缩 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Not enough messages to compact：会话轮次过少导致无法压缩 | 集成 | 压缩、清理与上下文窗口管理 | 压缩失败边界挂靠既有上下文清理机制。 |
| Session | 归类为 | Context window 交互时间线模拟：自动加载内容、读取成本与规则/钩子触发 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Context window 交互时间线模拟：自动加载内容、读取成本与规则/钩子触发 | 集成 | 会话记录与上下文衔接 | 上下文时间线模拟挂靠会话记录与上下文衔接。 |
| CodingAgent | 归类为 | 子代理把大型读取隔离在主会话上下文之外 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 子代理把大型读取隔离在主会话上下文之外 | 集成 | 子代理编排 | 子代理上下文隔离边界挂靠既有子代理编排锚点。 |
| Tool | 归类为 | Notebook 单元格菜单：Add Cell to Chat 附带输出或错误 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Notebook 单元格菜单：Add Cell to Chat 附带输出或错误 | 集成 | NotebookEdit Jupyter 单元格编辑工具 | 该入口是 NotebookEdit 编辑工具在 IDE 聊天面板中的附加动作；不把单元格输出内容作为本体事实。 |
| Surface | 归类为 | VS Code Test Peek / Test Results：Fix with Claude Code 快速修复入口 | 类到实例的层级归类关系，供按类查询其全部实例 |
| VS Code Test Peek / Test Results：Fix with Claude Code 快速修复入口 | 暴露能力 | VS Code / Cursor 扩展 | 入口属于 VS Code 测试视图与 Claude Code 聊天面板的集成；测试结果本身不由本体解释为代码缺陷。 |
| Surface | 归类为 | VS Code Source Control：变更文件右键 Add to Chat | 类到实例的层级归类关系，供按类查询其全部实例 |
| VS Code Source Control：变更文件右键 Add to Chat | 暴露能力 | VS Code / Cursor 扩展 | 文件选择动作挂载到既有 VS Code 表面；不推断文件之间的依赖或修改排名。 |
| Surface | 归类为 | VS Code 合并冲突：编辑器标题与 Merge Changes 组的 Resolve Merge Conflicts | 类到实例的层级归类关系，供按类查询其全部实例 |
| VS Code 合并冲突：编辑器标题与 Merge Changes 组的 Resolve Merge Conflicts | 暴露能力 | VS Code / Cursor 扩展 | 命令入口属于 IDE 版本控制集成；冲突解决方案与文件内容不纳入本体事实。 |
| Session | 归类为 | VS Code /fork：在最后一条回复之后分叉会话 | 类到实例的层级归类关系，供按类查询其全部实例 |
| VS Code /fork：在最后一条回复之后分叉会话 | 集成 | 会话恢复 Resume/Continue | 分叉动作挂载到既有会话恢复/分支边界；不记录分叉后的对话内容。 |
| Tool | 归类为 | VS Code /workflows：打开运行中工作流的代理地图 | 类到实例的层级归类关系，供按类查询其全部实例 |
| VS Code /workflows：打开运行中工作流的代理地图 | 暴露能力 | Workflow 动态工作流工具 | 命令是工作流工具在 IDE 中的查看入口；地图中的代理状态由运行时生成，本体不固化瞬时状态。 |
| Capability | 归类为 | /status：损坏代理、技能、命令、输出样式文件与按键/沙箱/规则/钩子匹配清单 | 类到实例的层级归类关系，供按类查询其全部实例 |
| /status：损坏代理、技能、命令、输出样式文件与按键/沙箱/规则/钩子匹配清单 | 集成 | 代码库理解与搜索 | 诊断清单挂载到既有配置/代码库理解能力；只记录配置检查范围，不保存具体报错文本。 |
| Surface | 归类为 | /tui classic：非全屏渲染器名称；/tui default 仍可用 | 类到实例的层级归类关系，供按类查询其全部实例 |
| /tui classic：非全屏渲染器名称；/tui default 仍可用 | 集成 | VS Code / Cursor 扩展 | 渲染器命名属于终端/IDE 表面配置；不记录内部 TUI 实现或像素布局。 |
| HookEvent | 归类为 | mcp_tool Hook：onFailure=block 在调用失败时阻断动作 | 类到实例的层级归类关系，供按类查询其全部实例 |
| mcp_tool Hook：onFailure=block 在调用失败时阻断动作 | 受边界约束 | PreToolUse | 失败阻断策略属于 Hook 执行边界；Hook 处理器类型、命令与第三方服务条款分别建模。 |
| IntegrationArtifact | 归类为 | OTel 导出器无端点：/status 与 claude doctor 提示数据可能丢失 | 类到实例的层级归类关系，供按类查询其全部实例 |
| OTel 导出器无端点：/status 与 claude doctor 提示数据可能丢失 | 受边界约束 | OTel gen_ai 用量、模型与操作命名事件 | 端点缺失提示挂载到既有 OTel 用量/模型事件工件；不记录遥测载荷或导出地址。 |
| SecurityBoundary | 归类为 | CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME：阻止宿主恢复 Hook 延迟的工具调用 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME：阻止宿主恢复 Hook 延迟的工具调用 | 受边界约束 | 会话恢复 Resume/Continue | 环境变量是会话恢复与 Hook 延迟工具之间的安全边界；不绕过权限规则或组织策略。 |
| Protocol | 归类为 | /mcp 服务器页：远程 HTTP MCP 拒绝连接时的 Server message JSON-RPC 错误行 | 类到实例的层级归类关系，供按类查询其全部实例 |
| /mcp 服务器页：远程 HTTP MCP 拒绝连接时的 Server message JSON-RPC 错误行 | 集成 | Model Context Protocol (MCP) | 错误展示属于 MCP 连接诊断；JSON-RPC 错误载荷只作为边界提示，不纳入本体事实三元组。 |
| Plugin | 归类为 | /status：Marketplace auto-update 行列出托管市场及其不自动更新原因 | 类到实例的层级归类关系，供按类查询其全部实例 |
| /status：Marketplace auto-update 行列出托管市场及其不自动更新原因 | 集成 | 插件市场 marketplace.json 目录仓库 | 市场更新状态挂载到既有插件市场工件；不推断市场排名、许可证或插件兼容性。 |
| Capability | 归类为 | 会话中途新增 managed-mcp.json：MCP 服务器停止加载并说明原因 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 会话中途新增 managed-mcp.json：MCP 服务器停止加载并说明原因 | 受边界约束 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | 中途配置变更边界挂载到既有托管 MCP 配置；托管策略文本与服务器名单不写入本体。 |
| Plugin | 归类为 | plugin.json engines["claude-code"]：版本范围外插件不安装、更新或加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| plugin.json engines["claude-code"]：版本范围外插件不安装、更新或加载 | 受边界约束 | 插件清单 optionalDependencies 可选依赖声明 | 引擎版本范围属于插件清单兼容性边界；插件自身源码、依赖许可证与服务条款另行核对。 |
| Tool | 归类为 | Artifact 工具支持 .docx 资产上传 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Artifact 工具支持 .docx 资产上传 | 暴露能力 | Artifact 制品发布工具 | 资产格式能力挂载到既有 Artifact 工具；不记录文件内部段落、表格或样式。 |
| Product | 归类为 | claude remote-control --settings：为启动的每个会话应用设置文件 | 类到实例的层级归类关系，供按类查询其全部实例 |
| claude remote-control --settings：为启动的每个会话应用设置文件 | 集成 | Claude Code IDE / Desktop / Web Surfaces | 参数属于 Remote Control 表面与会话设置作用域；设置文件内容不纳入本体。 |
| HTTP Hook 远端端点处理器（HTTP hooks） | 经由协议连通 | Hook 处理器类型：命令 / HTTP 端点 / MCP 工具 / 提示 / 代理 | HTTP 端点是 Hook 处理器类型之一 |
| HTTP Hook 远端端点处理器（HTTP hooks） | 经由协议连通 | Model Context Protocol (MCP) | Hook 文档将 HTTP 端点与 MCP 工具处理器并列；本边界不把 HTTP Hook 等同于 MCP 协议 |
| Hook 处理器公共字段（Common fields） | 集成 | Hook 处理器类型：命令 / HTTP 端点 / MCP 工具 / 提示 / 代理 | 公共字段适用于各类 Hook 处理器配置 |
| Prompt / Agent Hook 处理器字段 | 集成 | Hook 处理器类型：命令 / HTTP 端点 / MCP 工具 / 提示 / 代理 | 提示/代理专用字段属于 Hook 处理器配置分组 |
| Hook 输入输出与退出码契约（JSON input/output、Exit code output） | 受边界约束 | Exit code 2 阻塞能力矩阵（按事件区分） | 退出码 2 的阻塞语义受事件矩阵约束 |
| Hook 输入输出与退出码契约（JSON input/output、Exit code output） | 集成 | PreToolUse 旧版 decision/reason 字段与 hookSpecificOutput 决策格式兼容 | JSON 输出决策格式与退出码契约衔接 |
| MDM 策略作为托管设置来源 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | MDM 策略归入组织托管设置来源层 |
| Managed Agents 运行主体与内置能力选型边界 | 集成 | Managed Agents 托管代理 | 条目描述 Managed Agents 在 SDK/CLI/Client SDK 选型中的运行主体边界 |
| Capability | 归类为 | promptCacheTtl：主对话提示缓存保留时长设置 | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | subagentPromptCacheTtl：子代理提示缓存保留时长设置 | 类到实例的层级归类关系，供按类查询其全部实例 |
| HookEvent | 归类为 | Hook updatedInput 输入校验：未知键丢弃、工具拒绝时阻断调用 | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | disableAllHooks 与托管 Hook 层级：用户设置不能关闭组织托管 Hook | 类到实例的层级归类关系，供按类查询其全部实例 |
| promptCacheTtl：主对话提示缓存保留时长设置 | 依赖 | 缓存 TTL 与请求生命周期（Which TTL each request gets） | 主对话 TTL 设置挂靠既有缓存 TTL 与请求生命周期概念 |
| subagentPromptCacheTtl：子代理提示缓存保留时长设置 | 依赖 | 缓存 TTL 与请求生命周期（Which TTL each request gets） | 子代理 TTL 设置挂靠既有缓存 TTL 与请求生命周期概念 |
| subagentPromptCacheTtl：子代理提示缓存保留时长设置 | 集成 | Agent Teams 队友独立上下文窗口与项目上下文通信范围 | 队友/子代理缓存时长与独立上下文窗口通信口径衔接 |
| Hook updatedInput 输入校验：未知键丢弃、工具拒绝时阻断调用 | 集成 | PreToolUse/PermissionRequest 钩子输入序列化失败时阻塞调用 | 输入校验补充既有 Hook 序列化失败阻塞边界 |
| Hook updatedInput 输入校验：未知键丢弃、工具拒绝时阻断调用 | 受边界约束 | Hook 输入输出与退出码契约（JSON input/output、Exit code output） | updatedInput 结果仍受 Hook JSON 输入输出与退出码契约约束 |
| disableAllHooks 与托管 Hook 层级：用户设置不能关闭组织托管 Hook | 受边界约束 | MDM 策略作为托管设置来源 | 托管 Hook 不可被个人设置关闭，纳入组织托管设置边界 |
| 权限规则由 Claude Code 执行，不由模型提示或 CLAUDE.md 放宽 | 受边界约束 | Deny 权限规则（阻止调用） | 权限执行主体边界约束 deny 规则的强制地位 |
| 权限规则由 Claude Code 执行，不由模型提示或 CLAUDE.md 放宽 | 受边界约束 | Allow 权限规则（免手动审批） | 提示词与 CLAUDE.md 不能放宽 allow/deny 规则 |
| 持久审批 Allow 规则写入仓库根 settings.local.json（经 worktree 解析） | 集成 | Allow 权限规则（免手动审批） | 持久审批形成的 allow 规则与本地设置文件衔接 |
| 持久审批 Allow 规则写入仓库根 settings.local.json（经 worktree 解析） | 集成 | 项目本地设置 .claude/settings.local.json | Allow 规则落盘到项目本地设置文件 |
| 托管/企业登录下 Mod 审批不能解除 deny、ask、Hook 或只读目录阻断 | 受边界约束 | 权限规则优先：PreToolUse Hook 不能绕过 deny/ask 规则 | 托管/企业登录下 Mod 审批不能越过规则与 Hook 优先级 |
| 托管/企业登录下 Mod 审批不能解除 deny、ask、Hook 或只读目录阻断 | 集成 | dontAsk 自动拒绝待审批调用模式 | Mod 审批与 dontAsk 拒绝行为按公开前置条件区分 |
| 恢复会话保留 --agent/agent 设置的代理工具限制与模型；定义按原目录与恢复目录查找 | 集成 | 会话恢复 Resume/Continue | 代理定义、工具限制与模型属于会话恢复状态的一部分 |
| 恢复会话保留 --agent/agent 设置的代理工具限制与模型；定义按原目录与恢复目录查找 | 集成 | 子代理可用工具继承池与 tools/disallowedTools 限制边界 | 恢复代理保留子代理/代理工具限制边界 |
| 少数安全敏感设置在较低层级的更严格值优先于托管值 | 受边界约束 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 安全敏感键在常规托管优先级栈之外保留更严格值 |
| 少数安全敏感设置在较低层级的更严格值优先于托管值 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | 例外规则作用于托管设置与组织部署来源 |
| Windows plugin marketplace file-lock retry | 集成 | 插件代码面板大文件一次性最终宽度布局性能优化 | 插件市场安装重试属于插件安装流程；锚点为插件流程分组 |
| Computer use Screen Recording permission prompt restart and chat resume | 受边界约束 | 权限与沙箱边界 | 屏幕录制授予恢复流程受 OS 权限边界约束 |
| Code Mode resume warns earlier script variables are unavailable | 集成 | 会话恢复 Resume/Continue | Code Mode 恢复变量状态提示属于会话恢复流程 |
| Held message “Always deliver” prompt from another session | 集成 | Claude Code IDE / Desktop / Web Surfaces | 跨会话持有消息提示由 IDE/桌面会话表面展示 |
| Persistent model-mismatch footer on a different-model session | 集成 | Claude Code IDE / Desktop / Web Surfaces | 模型不一致页脚由会话表面持续展示，直到 /model 选择 |
| Notice that resumed session earlier messages were not loaded | 集成 | 会话恢复 Resume/Continue | 恢复会话早期消息未加载提示挂到会话恢复流程 |
| macOS computer-use updated safety rules | 依赖 | Claude Code CLI | macOS computer-use 安全规则由 Claude Code 调用表面执行 |
| Model switch preserves previous model saved effort when new model has none | 集成 | Claude Code IDE / Desktop / Web Surfaces | 模型切换保留旧模型 effort 偏好衔接模型选择表面 |
| awsCredentialExport times out after 10 minutes instead of waiting forever | 依赖 | Claude Code CLI | awsCredentialExport 超时边界挂到 CLI 外部凭证导出操作 |
| Proxy/gateway compressed-response failure ends turn in plain error instead of ZlibError text | 依赖 | Claude Code CLI | 压缩响应损坏错误由 CLI 网络层转为普通提示 |
| /context shorter fullscreen output and single-unit legend | 集成 | Claude Code CLI | /context 全屏输出压缩属于 CLI 上下文展示命令 |
| /usage peak memory and speed improved with many recent sessions | 集成 | Claude Code CLI | /usage 多会话内存与速度改进挂到 CLI 统计命令 |
| Code Mode reads artifact files before publishing and updates existing artifact | 集成 | Artifact 制品发布工具 | Artifact 发布前读取与既有制品更新流程挂到制品工具 |
| Proxy/gateway request-size-limit long conversation recovery after 413 | 集成 | Long conversation resume peak memory improvement | 网关载荷限制长会话恢复挂到长会话恢复改进锚点 |
| Glob walks folders in parallel on Windows machines with 6+ CPUs and lists partial results on time limit | 依赖 | 文件编辑工具 Edit / Write / NotebookEdit | Glob 并行遍历性能边界挂到文件工具族 |
| /permissions refuses rules that would be skipped at next start, such as bare rm -rf | 受边界约束 | 权限与沙箱边界 | 无效权限规则校验受权限与沙箱边界约束 |
| 内置 Explore / Plan 子代理（read-only 代码探索与计划上下文代理） | 委派 | 子代理编排 | 主代理把只读探索或计划上下文任务委派给内置 Explore/Plan 子代理 |
| 子代理生命周期钩子：frontmatter 私有钩子与 settings 会话级钩子 | 集成 | 项目级 SubagentStart/SubagentStop 生命周期钩子与类型匹配器 | frontmatter 私有钩子与 settings 会话级钩子并入子代理生命周期钩子分组 |
| 非 fork 子代理启动上下文：隔离窗口、任务消息与继承资料 | 依赖 | 子代理把大型读取隔离在主会话上下文之外 | 隔离启动上下文与大型读取留在子代理上下文的边界相互挂载 |
| 子代理自动压缩：上下文压缩触发、transcript compact_boundary 与 autoCompactWindow | 依赖 | Resumed subagent 可恢复子代理 | 压缩事件与 transcript 边界挂到子代理恢复会话锚点 |
| Fork 子代理继承整段父会话上下文、提示、工具与模型 | 集成 | Fork 模式与子代理等待开关 | 继承父会话的 fork 行为挂到 fork 模式能力锚点 |
| 运行中 fork 面板：行列导航、转录查看、后续消息、停止与关闭 | 集成 | Fork 子代理继承整段父会话上下文、提示、工具与模型 | 运行面板观察与操控挂到 fork 会话本体 |
| Fork 与普通子代理差异：完整历史、同源提示工具模型、共享提示缓存与独立工具调用 | 依赖 | Fork 子代理继承整段父会话上下文、提示、工具与模型 | fork/普通子代理差异对比挂到继承父会话的 fork 定义 |
| Fork 模式关闭边界：Agent(fork) deny 规则与 CLAUDE_CODE_FORK_SUBAGENT=0 | 受边界约束 | Agent(subagent-name) deny 规则禁用指定子代理 | Agent(fork) 拒绝规则挂到子代理 deny 规则分组 |
| Fork 模式关闭边界：Agent(fork) deny 规则与 CLAUDE_CODE_FORK_SUBAGENT=0 | 集成 | Fork 模式与子代理等待开关 | 环境变量关闭开关与 fork 模式能力锚点连通 |
| 能力项 | 归类为 | Background subagent may use the LSP tool when an LSP plugin is active | TBox 归类边 |
| 能力项 | 归类为 | /tasks folds Claude Code self-run background work under one System tasks row | TBox 归类边 |
| 工具 | 归类为 | ListPlugins description distinguishes claude.ai account-enabled plugins from locally installed /plugin plugins | TBox 归类边 |
| 能力项 | 归类为 | Classifier rules and the Artifact tool load lazily on first use rather than at startup | TBox 归类边 |
| 内置 Explore / Plan 子代理（read-only 代码探索与计划上下文代理） | 集成 | Background subagent may use the LSP tool when an LSP plugin is active | 后台子代理锚点挂载 LSP 插件可用边界 |
| LSP 语言服务器工具 | 集成 | Background subagent may use the LSP tool when an LSP plugin is active | LSP 工具分组挂载后台子代理可用性条目 |
| 代理面板：队友选择/消息/空闲折叠显示 | 集成 | /tasks folds Claude Code self-run background work under one System tasks row | /tasks 面板锚点挂载系统任务分组行为 |
| ListPlugins 插件列表工具 | 集成 | ListPlugins description distinguishes claude.ai account-enabled plugins from locally installed /plugin plugins | ListPlugins 工具锚点挂载账号与本地安装范围说明 |
| Skill / Plugin 检索与执行 | 集成 | ListPlugins description distinguishes claude.ai account-enabled plugins from locally installed /plugin plugins | 插件/技能能力分组挂载插件列举范围边界 |
| Artifact 制品发布工具 | 集成 | Classifier rules and the Artifact tool load lazily on first use rather than at startup | Artifact 工具锚点挂载延迟加载边界 |
| Claude Agent SDK (Python wrapper) | 暴露能力 | SessionStore external transcript adapter interface | Python Agent SDK exposes the SessionStore adapter capability |
| Claude Agent SDK (TypeScript) | 暴露能力 | SessionStore external transcript adapter interface | TypeScript Agent SDK exposes the SessionStore adapter capability |
| SDK 会话持久与恢复能力 | 集成 | SessionStore external transcript adapter interface | Session persistence capability anchors external transcript adapter |
| SDK 结构化输出接口 | 集成 | Structured output JSON Schema, Zod and Pydantic schema boundary | Structured-output interface anchors schema/validation boundary |
| SDK 外接 MCP 工具能力 | 集成 | Agent SDK custom tool annotations and per-tool approval/access policy | SDK external-tool capability anchors custom tool policy record |
| Agent SDK custom tool annotations and per-tool approval/access policy | 经由协议连通 | Model Context Protocol (MCP) | Custom tools are registered through the SDK in-process MCP server |
| Task 任务清单工具组 | 集成 | Todo lifecycle states and structured progress-change observation | Task tool group anchors todo lifecycle record |
| TodoWrite 会话待办清单工具 | 集成 | Todo lifecycle states and structured progress-change observation | TodoWrite anchors todo lifecycle and progress observation |
| SDK 待办跟踪能力 | 集成 | Todo lifecycle states and structured progress-change observation | SDK todo tracking capability anchors structured progress observation |
| Tool search on-demand deferral, discovery optimization and deployment limits | 依赖 | Agent SDK custom tool annotations and per-tool approval/access policy | Tool-search catalog applies to registered custom tools |
| SDK 会话持久与恢复能力 | 集成 | Agent SDK OpenTelemetry trace linking, end-user attribution and sensitive-data export control | Session/SDK telemetry anchor links external observability record |
| MCP server added from a remote URL endpoint | 集成 | claude mcp add / add-json 配置命令 | Installation input, not a runtime transport implementation; do not store token values. |
| MCP server added from an npx, uvx, or binary launch command | 集成 | MCP stdio 本地进程传输 | Documents the -- separator and env placement; process internals and package registry availability are not ontology facts. |
| MCP server imported from an mcpServers JSON block | 集成 | claude mcp add / add-json 配置命令 | Import mapping and validation boundary; shell escaping and project scope remain documented separately. |
| claude mcp list: list configured MCP servers | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | CLI inspection command; list contents are runtime state and are not persisted as ontology facts. |
| claude mcp get: details for one configured MCP server | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | Read-only inspection boundary; credential values, expanded URLs, and exception payloads are excluded. |
| MCP remove deletes local OAuth tokens and client registration; server-side revocation is separate | 受边界约束 | 项目 MCP Server 审批与工作区信任边界 | Local storage versus authorization-server boundary; do not model token material. |
| MCP configuration warning: hidden leading or trailing whitespace | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | Configuration diagnostic; exact whitespace, tokens, and header values are not recorded. |
| MCP configuration warning: same server name in more than one scope | 集成 | 项目 MCP Server 审批与工作区信任边界 | Scope and authentication boundary; endpoints are retained as configured, with unresolved variables not expanded. |
| MCP reserved built-in server names and rename warning | 集成 | MCP Server 连接状态分类（Connected/Needs auth/Failed/Pending/Disabled/Blocked） | Naming boundary for built-in and user-configured servers; no internal server implementation is recorded. |
| MCP configuration warning: missing referenced environment variable | 集成 | 项目 MCP Server 审批与工作区信任边界 | Variable substitution diagnostic; secret values and expanded URLs are out of scope. |
| MCP client runtime v1 and v2 selection by SDK generation and protocol revision | 实现 | Model Context Protocol (MCP) | Runtime/protocol boundary; session feature flags and managed-host overrides remain external configuration. |
| MCP Tasks: long job accepted and run by the MCP server | 暴露能力 | MCP Tasks 扩展：服务器侧长任务 | Server-side task lifecycle; transcript text and transient footer counts are not stored as facts. |
| Stop following an MCP task and request server cancellation | 受边界约束 | MCP Tasks 扩展：服务器侧长任务 | Client follow state versus server cancellation boundary; Esc does not stop a background task. |
| MCP task elicitation question dialog and deferred answer | 集成 | MCP Tasks 扩展：服务器侧长任务 | Question/answer boundary; hook and SDK callback names remain their own documented components. |
| MCP task lifetime across exit, clear, branch, resume, fork, and one-shot runs | 受边界约束 | MCP Tasks 扩展：服务器侧长任务 | Transport and session lifecycle boundary; remote task outlives the client, stdio task does not unless server documentation says otherwise. |
| Requirements for a plain tool call to become an MCP task | 受边界约束 | MCP Tasks 扩展：服务器侧长任务 | Eligibility conditions, not a guarantee for every call; unsupported calls remain plain tool calls. |
| MCP Tasks in cloud sessions and supported claude.ai chats | 集成 | MCP Tasks 扩展：服务器侧长任务 | Cloud availability boundary; connector support and plan eligibility remain outside this local ontology record. |
| MCP server author task capability negotiation in _meta clientCapabilities | 实现 | Model Context Protocol (MCP) | Server-author protocol negotiation; extension names are public protocol fields, not internal source structure. |
| MCP task result object: taskId, status, timestamps, TTL, poll interval, and statusMessage | 集成 | MCP Tasks：ttlMs、pollIntervalMs 与 statusMessage 任务字段 | Public result schema and status vocabulary; task handles remain opaque to the model and are not modeled as model identifiers. |
| AgentSDK | 归类为 | SessionKey projectKey, sessionId and optional subpath transcript address | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionKey projectKey, sessionId and optional subpath transcript address | 集成 | SessionStore external transcript adapter interface | SessionKey address fields hang on the existing SessionStore external adapter anchor. |
| AgentSDK | 归类为 | SessionStoreEntry transcript entry passed to append and load | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStoreEntry transcript entry passed to append and load | 集成 | SessionStore external transcript adapter interface | Transcript record type hangs on the existing SessionStore adapter anchor. |
| AgentSDK | 归类为 | SessionSummaryEntry session metadata with sessionId, mtime and data | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionSummaryEntry session metadata with sessionId, mtime and data | 集成 | SessionStore external transcript adapter interface | Summary metadata entry hangs on the existing SessionStore adapter anchor. |
| Session | 归类为 | SessionStore local-first dual-write: external store mirrors local transcript | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore local-first dual-write: external store mirrors local transcript | 集成 | SessionStore external transcript adapter interface | Local-first mirror boundary hangs on the existing SessionStore anchor. |
| SecurityBoundary | 归类为 | SessionStore mirror append retry, timeout and mirror_error failure boundary | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore mirror append retry, timeout and mirror_error failure boundary | 受边界约束 | SessionStore external transcript adapter interface | Mirror reliability and failure boundary hangs on the existing SessionStore anchor. |
| Session | 归类为 | getSessionMessages returns post-compaction linked message chain | 类到实例的层级归类关系，供按类查询其全部实例 |
| getSessionMessages returns post-compaction linked message chain | 集成 | SessionStore external transcript adapter interface | Compaction-aware message chain boundary hangs on the existing SessionStore anchor. |
| Session | 归类为 | forkSession rewrites sessionId and remaps message UUIDs under a new key | 类到实例的层级归类关系，供按类查询其全部实例 |
| forkSession rewrites sessionId and remaps message UUIDs under a new key | 集成 | SessionStore external transcript adapter interface | Fork transcript remap boundary hangs on the existing SessionStore anchor. |
| Session | 归类为 | Subagent transcripts mirrored under subagents/agent-<id> subpath | 类到实例的层级归类关系，供按类查询其全部实例 |
| Subagent transcripts mirrored under subagents/agent-<id> subpath | 集成 | SessionStore external transcript adapter interface | Subagent transcript address boundary hangs on the existing SessionStore anchor. |
| SecurityBoundary | 归类为 | SessionStore retention is adapter-managed; SDK does not delete external transcripts | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore retention is adapter-managed; SDK does not delete external transcripts | 受边界约束 | SessionStore external transcript adapter interface | External retention responsibility boundary hangs on the existing SessionStore anchor. |
| Capability | 归类为 | Tool search returns up to five most relevant tools per search by default | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool search returns up to five most relevant tools per search by default | 集成 | Tool search on-demand deferral, discovery optimization and deployment limits | Default result count hangs on the existing tool-search deferral anchor. |
| Session | 归类为 | Discovered tools are rediscovered after compaction removes discovery messages | 类到实例的层级归类关系，供按类查询其全部实例 |
| Discovered tools are rediscovered after compaction removes discovery messages | 集成 | Tool search on-demand deferral, discovery optimization and deployment limits | Post-compaction rediscovery boundary hangs on the existing tool-search anchor. |
| AgentSDK | 归类为 | Structured output validation re-prompts and returns error after retry limit | 类到实例的层级归类关系，供按类查询其全部实例 |
| Structured output validation re-prompts and returns error after retry limit | 集成 | Structured output JSON Schema, Zod and Pydantic schema boundary | Validation retry and error boundary hangs on the existing structured-output schema anchor. |
| ModelService | 归类为 | Default model selection steps to an available older model instead of stopping on error | 类到实例的层级归类关系，供按类查询其全部实例 |
| Default model selection steps to an available older model instead of stopping on error | 集成 | Foundry and Vertex Sonnet/Opus alias and region model mapping | Model selection fallback hangs on the existing platform model alias and mapping anchor. |
| SecurityBoundary | 归类为 | Self-hosted runner OAuth token accepts oat02- prefix alongside oat01- | 类到实例的层级归类关系，供按类查询其全部实例 |
| Self-hosted runner OAuth token accepts oat02- prefix alongside oat01- | 受边界约束 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Runner token prefix boundary hangs on the existing third-party provider/runner capability anchor. |
| PermissionBoundary | 归类为 | Permissions rejects a rule that would be skipped at next startup and shows reason | 类到实例的层级归类关系，供按类查询其全部实例 |
| Permissions rejects a rule that would be skipped at next startup and shows reason | 受边界约束 | 定时、通知与反馈工具 | Invalid rule validation boundary hangs on an existing permissions-facing utility anchor. |
| Session | 归类为 | Memory use improved when resuming a long conversation | 类到实例的层级归类关系，供按类查询其全部实例 |
| Memory use improved when resuming a long conversation | 集成 | 代理/网关请求体积限制下长会话与 /compact 恢复改进 | Long-session resume memory behavior hangs on the existing long-conversation recovery anchor. |
| Team lead 团队主会话（协调者） | 委派 | Agent Teams 队友模型选择（per-teammate model selection） | official-agent-teams-docs |
| Teammate 独立队友会话 | 集成 | Agent Teams 队友先计划后实现（plan before implementing） | official-agent-teams-docs |
| 共享任务列表（pending/in-progress/completed/依赖阻塞） | 暴露能力 | Agent Teams 任务分派与自认领工作流（assignment and claim） | official-agent-teams-docs |
| Agent Teams 队友权限作用域边界（teammate permission scope） | 受边界约束 | Agent Teams 代理间 SendMessage 权限提示与同意边界 | official-agent-teams-docs |
| Teammate 独立队友会话 | 集成 | Agent Teams 先研究评审再实施的团队序列（research and review first） | official-agent-teams-docs |
| Team lead 团队主会话（协调者） | 作为后端服务 | Agent Teams 等待队友完成与收尾流程（wait for teammates to finish） | official-agent-teams-docs |
| `agent` setting: run the main thread as a named subagent | 委派 | 子代理编排 | Named main-thread agent hangs on the existing subagent orchestration anchor. |
| `disableAgentView`: background agents and agent-view availability boundary | 受边界约束 | Agent view 默认打开（Open agent view by default） | Disable boundary hangs on the existing agent-view surface anchor. |
| `processWrapper`: corporate argv-prefix launcher for background processes | 集成 | Background session 后台会话 | Wrapper applies to background processes started by a background session. |
| `teammateMode`: in-process, auto, tmux and iTerm2 teammate display values | 集成 | --teammate-mode 队友显示模式（in-process/auto/tmux/iterm2） | Setting values supplement the existing teammate-mode CLI anchor. |
| `worktree.baseRef`: fresh remote default branch or local HEAD branch source | 依赖 | Git worktree 并行隔离会话工作流 | Base-ref selection hangs on the existing parallel isolated worktree workflow. |
| `worktree.symlinkDirectories`: shared large directories symlinked into worktrees | 集成 | Git worktree 并行隔离会话工作流 | Shared directory symlinks hang on the existing worktree workflow. |
| `worktree.sparsePaths`: sparse-checkout directories retained in each worktree | 集成 | Git worktree 并行隔离会话工作流 | Sparse checkout paths hang on the existing worktree workflow. |
| `worktree.bgIsolation`: background session worktree or direct working-copy edit mode | 受边界约束 | Background session 后台会话 | Background edit isolation boundary hangs on the existing background session anchor. |
| `worktree.location`: Desktop SSH remote-machine worktree folder | 暴露接入面 | Git worktree 并行隔离会话工作流 | Desktop remote folder setting hangs on the existing worktree session surface. |
| PR/MR number, GitHub URL or GitLab MR URL worktree creation reference | 集成 | Git worktree 并行隔离会话工作流 | PR/MR creation reference hangs on the existing worktree workflow. |
| Existing worktree name reuse: reopen at old tip or reset to fresh default branch | 集成 | 其他工作树与无关项目的恢复位置规则 | Reuse/reset boundary hangs on the existing worktree resume behavior anchor. |
| Non-git VCS: WorktreeCreate/WorktreeRemove hooks replace default git worktree logic | 集成 | WorktreeCreate 工作树创建事件 | Non-git VCS creation hangs on the existing WorktreeCreate hook anchor. |
| Non-git VCS: WorktreeCreate/WorktreeRemove hooks replace default git worktree logic | 集成 | WorktreeRemove 工作树移除事件 | Non-git VCS cleanup hangs on the existing WorktreeRemove hook anchor. |
| SecurityBoundary | 归类为 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Sandbox protected paths: settings, hooks, MCP config, Git metadata and credential store | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | 类到实例的层级归类关系，供按类查询其全部实例 |
| IntegrationArtifact | 归类为 | Sandbox custom localhost proxy ports and corporate upstream proxy configuration | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | Sandbox excludedCommands: trusted matching commands run outside filesystem and network restrictions | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | Sandbox failIfUnavailable: refuse startup instead of falling back to unsandboxed execution | 类到实例的层级归类关系，供按类查询其全部实例 |
| IntegrationArtifact | 归类为 | Linux/WSL2 sandbox dependencies: bubblewrap filesystem isolation, socat proxy relay, optional seccomp filter | 类到实例的层级归类关系，供按类查询其全部实例 |
| RepositoryArtifact | 归类为 | @anthropic-ai/sandbox-runtime standalone package used to wrap the Claude Code process | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | OpenTelemetry metrics, log events and traces: independent exporter switches and signals | 类到实例的层级归类关系，供按类查询其全部实例 |
| AgentSDK | 归类为 | Agent SDK per-call env options: process-environment inheritance versus per-query telemetry configuration | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | OTel short-lived call flush: batched export intervals, bounded exit flush and killed-process loss | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | OTel exporter diagnostics: silent default drop, CLAUDE_CODE_OTEL_DIAG_STDERR and SDK stderr callback | 类到实例的层级归类关系，供按类查询其全部实例 |
| IntegrationArtifact | 归类为 | Cross-session inbox socket: per-session Unix socket/named pipe, status variable and own-child verification boundary | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | isolatePeerMachines: explicit approval required before messages leave this machine | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | Incoming cross-session message limits: no consent, no config change, plain-text commands, receiving-side prompts still apply | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | notify_when_idle subscription: one idle/exit notice, 12-hour expiry and local-main-session-only scope | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | --bare non-interactive mode: skip hooks, skills, commands, subagents, plugins, MCP, memory and CLAUDE.md discovery | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | claude -p background-work wait at exit: idle ceiling, commands, subagents, watches and loop wakeups | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | SIGTERM non-interactive exit: unfinished turn, exit 143, process-tree termination and SessionEnd hooks | 类到实例的层级归类关系，供按类查询其全部实例 |
| Session | 归类为 | Deleted working-directory mid-session: session keeps running, warning emitted, shell commands fail until restored | 类到实例的层级归类关系，供按类查询其全部实例 |
| SecurityBoundary | 归类为 | CLAUDE_CODE_SUBPROCESS_ENV_SCRUB: credential removal, retained GitHub tokens/proxy settings and Linux PID namespace | 类到实例的层级归类关系，供按类查询其全部实例 |
| Capability | 归类为 | Settings-file env block: shell versus settings precedence, in-place running-session application and startup-only exceptions | 类到实例的层级归类关系，供按类查询其全部实例 |
| MemoryContext | 归类为 | Monorepo layered CLAUDE.md: root repository rules plus per-package on-demand conventions and claudeMdExcludes | 类到实例的层级归类关系，供按类查询其全部实例 |
| PermissionBoundary | 归类为 | Large-codebase read reduction: Read deny rules for generated/vendored paths and code-intelligence language-server lookups | 类到实例的层级归类关系，供按类查询其全部实例 |
| Skill | 归类为 | Per-directory monorepo skills: package-scoped .claude/skills directories and frontmatter paths glob | 类到实例的层级归类关系，供按类查询其全部实例 |
| Sandbox filesystem isolation: write/read paths and per-user temp directory | 集成 | Claude Code CLI | 文件系统隔离作用于 CLI 启动的 Bash/PowerShell/Monitor 命令及其子进程 |
| Sandbox protected paths: settings, hooks, MCP config, Git metadata and credential store | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 受保护路径是可写目录内的文件系统写入限制补充层 |
| Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | 集成 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 网络隔离与文件系统隔离共同构成沙箱边界；协议与代理变量在网络层生效 |
| Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | 操作系统原语强制执行网络与文件系统边界 |
| Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | 凭据替换依赖沙箱代理在允许出站连接上工作，并受网络允许域约束 |
| Sandbox custom localhost proxy ports and corporate upstream proxy configuration | 集成 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | 自定义 localhost 代理端口或企业上游代理替换/承载内置沙箱代理链路 |
| Sandbox excludedCommands: trusted matching commands run outside filesystem and network restrictions | 受边界约束 | Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | 排除命令在 OS 沙箱之外运行，是受权限规则约束的例外通道 |
| Sandbox failIfUnavailable: refuse startup instead of falling back to unsandboxed execution | 受边界约束 | Sandbox excludedCommands: trusted matching commands run outside filesystem and network restrictions | 沙箱不可用时的启动拒绝策略与排除命令例外同属沙箱可用性治理 |
| Linux/WSL2 sandbox dependencies: bubblewrap filesystem isolation, socat proxy relay, optional seccomp filter | 依赖 | Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | Linux/WSL2 隔离原语依赖 bubblewrap、socat 与可选 seccomp 组件 |
| @anthropic-ai/sandbox-runtime standalone package used to wrap the Claude Code process | 捆绑 | Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | 内置沙箱构建于公开引用的 sandbox-runtime 包，该包也可单独包裹 Claude Code 进程 |
| OpenTelemetry metrics, log events and traces: independent exporter switches and signals | 集成 | Agent SDK OpenTelemetry trace linking, end-user attribution and sensitive-data export control | 指标、日志事件与追踪信号属于既有 OTel 链路关联、终端用户归因和导出控制的观测能力组 |
| Agent SDK per-call env options: process-environment inheritance versus per-query telemetry configuration | 集成 | Claude Agent SDK (Python wrapper) | Python Agent SDK 的 ClaudeAgentOptions.env 提供每次调用的遥测配置入口 |
| Agent SDK per-call env options: process-environment inheritance versus per-query telemetry configuration | 集成 | Claude Agent SDK (TypeScript) | TypeScript Agent SDK 的 options.env 提供每次调用的遥测配置入口，且需先展开 process.env |
| OTel short-lived call flush: batched export intervals, bounded exit flush and killed-process loss | 依赖 | OpenTelemetry metrics, log events and traces: independent exporter switches and signals | 短生命周期调用的缓冲导出与间隔变量依赖三类 OTel 信号导出机制 |
| OTel exporter diagnostics: silent default drop, CLAUDE_CODE_OTEL_DIAG_STDERR and SDK stderr callback | 受边界约束 | OTel short-lived call flush: batched export intervals, bounded exit flush and killed-process loss | 导出诊断用于观察失败/丢弃的遥测，与短任务缓冲丢失边界相关 |
| Cross-session inbox socket: per-session Unix socket/named pipe, status variable and own-child verification boundary | 集成 | Claude Code CLI | 每会话收件箱套接字由 CLI 会话绑定并通过状态行与环境变量暴露 |
| crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | 受边界约束 | Cross-session inbox socket: per-session Unix socket/named pipe, status variable and own-child verification boundary | 入站 accept/hold/refuse 规则应用于到达收件箱套接字的消息 |
| isolatePeerMachines: explicit approval required before messages leave this machine | 受边界约束 | crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | 跨机器审批隔离是入站消息控制之外的出站机器范围边界 |
| Incoming cross-session message limits: no consent, no config change, plain-text commands, receiving-side prompts still apply | 受边界约束 | crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | 入站消息不能替代用户同意；接收会话自身权限规则继续约束其动作 |
| notify_when_idle subscription: one idle/exit notice, 12-hour expiry and local-main-session-only scope | 通信 | Cross-session inbox socket: per-session Unix socket/named pipe, status variable and own-child verification boundary | 空闲通知经由会话间消息通道与收件箱套接字投递 |
| --bare non-interactive mode: skip hooks, skills, commands, subagents, plugins, MCP, memory and CLAUDE.md discovery | 集成 | Claude Code CLI | --bare 是非交互 CLI 启动模式，跳过自动发现并保留设置与权限规则读取 |
| claude -p background-work wait at exit: idle ceiling, commands, subagents, watches and loop wakeups | 集成 | --bare non-interactive mode: skip hooks, skills, commands, subagents, plugins, MCP, memory and CLAUDE.md discovery | 非交互运行退出时等待后台任务；bare 模式同时关闭后台任务等可用特性 |
| SIGTERM non-interactive exit: unfinished turn, exit 143, process-tree termination and SessionEnd hooks | 受边界约束 | claude -p background-work wait at exit: idle ceiling, commands, subagents, watches and loop wakeups | SIGTERM 退出中断后台等待流程并按会话结束钩子生命周期处理 |
| Deleted working-directory mid-session: session keeps running, warning emitted, shell commands fail until restored | 受边界约束 | SIGTERM non-interactive exit: unfinished turn, exit 143, process-tree termination and SessionEnd hooks | 工作目录删除后的继续运行边界与非交互会话退出/恢复行为同属会话生命周期 |
| CLAUDE_CODE_SUBPROCESS_ENV_SCRUB: credential removal, retained GitHub tokens/proxy settings and Linux PID namespace | 受边界约束 | Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | 子进程环境凭据清除与沙箱凭据遮蔽共同保护出站请求和子进程环境 |
| Settings-file env block: shell versus settings precedence, in-place running-session application and startup-only exceptions | 集成 | Claude Code CLI | 设置文件 env 块、shell 变量、CLI 参数与会话命令共同决定 CLI 启动配置 |
| Monorepo layered CLAUDE.md: root repository rules plus per-package on-demand conventions and claudeMdExcludes | 集成 | Monorepo / 大型仓库概览流程 | 分层 CLAUDE.md 是大型仓库工作流中按目录聚焦约定的记忆上下文方案 |
| Large-codebase read reduction: Read deny rules for generated/vendored paths and code-intelligence language-server lookups | 受边界约束 | Monorepo layered CLAUDE.md: root repository rules plus per-package on-demand conventions and claudeMdExcludes | 读取缩减规则保护相关目录记忆上下文不被生成代码、vendor 代码占用 |
| Per-directory monorepo skills: package-scoped .claude/skills directories and frontmatter paths glob | 集成 | Monorepo layered CLAUDE.md: root repository rules plus per-package on-demand conventions and claudeMdExcludes | 按目录技能与分层 CLAUDE.md 一同提供包级约定加载 |
| Session partial-save warning suggesting /compact in VS Code / Desktop Code tab | 集成 | 会话恢复 Resume/Continue | Attaches session-save warning to session resume/compact lifecycle. |
| VERTEX_REGION_CLAUDE_5_5_SONNET region selection for Vertex Sonnet and background requests | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Provider routing boundary anchored to third-party provider group. |
| Settings env empty string treated as unset; subprocess still inherits empty value | 受边界约束 | CLAUDE_CODE_SUBPROCESS_ENV_SCRUB: credential removal, retained GitHub tokens/proxy settings and Linux PID namespace | Attaches empty-value selection boundary to subprocess environment boundary. |
| Output style: session-wide role, tone and response format | 集成 | /output-style 输出风格列表与切换 | Anchors response-format concept to existing output-style command entry. |
| .claude/rules files with paths frontmatter scoped to matching files | 集成 | .claude/rules/ 模块化规则文件目录 | Attaches path-scoped rules concept to existing rules directory. |
| Reference skill versus action skill: knowledge supply versus invocable workflow | 集成 | 可复用技能工作流 | Anchors skill-kind distinction to reusable skill workflow group. |
| Subagent preloads named skills; a skill can run in isolated fork context | 集成 | Plugin subagent 插件子代理 | Attaches skill/subagent composition to plugin subagent anchor. |
| Extension name precedence by source scope; hooks merge across registered sources | 集成 | Model Context Protocol (MCP) | Protocol group anchor carries MCP scope precedence; hooks merge behavior noted in summary. |
| Hook deterministic lifecycle execution versus skill instruction interpretation | 集成 | PermissionRequest / PermissionDenied | Hook comparison anchored to permission hook event group. |
| Extension context-window cost versus retained signal tradeoff | 集成 | 上下文压缩 Compact | Context-cost tradeoff attached to compact/context management anchor. |
| Artifact published as a private interactive web page rather than terminal text | 集成 | Artifact 制品发布工具 | Attaches artifact presentation boundary to existing artifact tool. |
| Dynamic workflow: script-written background run of many subagents returning one result | 依赖 | CLI 会话内 /loop 轮询 | Background workflow capability anchored to existing background loop/schedule group. |
| Settings env values copied as written; shell shorthand remains literal, paths need absolute form | 受边界约束 | Settings-file env block: shell versus settings precedence, in-place running-session application and startup-only exceptions | Value-encoding boundary attached to settings env application entry. |
| /goal evaluator verdicts: not yet met, met, impossible | 集成 | /goal 目标条件检查（独立模型逐轮校验完成条件） | 评估器判定挂接到目标条件检查机制 |
| Goal condition: measurable end state, stated check, constraints and 4,000-character limit | 集成 | /goal 目标条件检查（独立模型逐轮校验完成条件） | 条件写法约束服务于目标评估证据 |
| Goal status check and clear aliases: stop, off, reset, none, cancel | 集成 | 会话恢复 Resume/Continue | 目标状态查看与清除随会话状态管理 |
| Goal in non-interactive mode: single invocation loop and stream-json visibility | 集成 | Claude Code CLI | headless CLI 单次进程运行目标循环 |
| Goal cleared by unrecoverable authentication, disk-full, balance, overflow or unavailable-model errors | 受边界约束 | /goal 目标条件检查（独立模型逐轮校验完成条件） | 不可恢复错误触发目标清除边界 |
| Goal retry versus pause: transient retry, rate-limit or usage-limit pause | 集成 | /goal 目标条件检查（独立模型逐轮校验完成条件） | 可重试与暂停错误分类作用于目标推进 |
| Goal background-work deferral and idle check-in intervals | 集成 | /goal 目标条件检查（独立模型逐轮校验完成条件） | 后台工作延迟评估与检查节奏挂接目标循环 |
| Headless background-work wait ceiling and MCP work exclusion | 集成 | --bare non-interactive mode: skip hooks, skills, commands, subagents, plugins, MCP, memory and CLAUDE.md discovery | 后台等待边界属于非交互运行约束 |
| Headless piped stdin 10 MB input cap and non-zero failure status | 受边界约束 | SIGTERM non-interactive exit: unfinished turn, exit 143, process-tree termination and SessionEnd hooks | 输入容量与失败退出状态共同约束脚本化运行 |
| Status line shell script receives JSON session data on stdin and prints displayed output | 集成 | statusline-setup 内置状态行配置代理 | Attaches the statusline script/stdin-data concept to the existing built-in statusline setup agent anchor. |
| Keybindings configuration file bindings array maps per-context keystrokes to actions | 集成 | effortSlider 快捷键动作（decrease/increase/toggleUltracode） | Attaches the keybindings file and bindings array to the existing shortcut-action anchor. |
| Voice dictation audio streams to Anthropic servers for transcription; audio is not processed locally | 受边界约束 | 语音口述输入 Tap-mode Voice Dictation | Constrains the voice dictation capability to the documented audio-transcription and availability boundary. |
| Built-in output styles: four styles besides Default keep base instructions and add their own changes | 集成 | Output style: session-wide role, tone and response format | Attaches the built-in style set concept to the existing output-style role/tone/format entry. |
| Code Mode experimental JavaScript runs several tool calls in one step inside the session | 集成 | Code Mode 代码模式（实验特性，JS 批量工具调用） | Attaches the documented Code Mode JavaScript/tool-call execution concept to the existing Code Mode capability anchor. |
| Surface | 归类为 | Status line shell script receives JSON session data on stdin and prints displayed output | TBox class membership edge for the incremental documentation entry. |
| Surface | 归类为 | Keybindings configuration file bindings array maps per-context keystrokes to actions | TBox class membership edge for the incremental documentation entry. |
| SecurityBoundary | 归类为 | Voice dictation audio streams to Anthropic servers for transcription; audio is not processed locally | TBox class membership edge for the incremental documentation entry. |
| Capability | 归类为 | Built-in output styles: four styles besides Default keep base instructions and add their own changes | TBox class membership edge for the incremental documentation entry. |
| Capability | 归类为 | Code Mode experimental JavaScript runs several tool calls in one step inside the session | TBox class membership edge for the incremental documentation entry. |
| PermissionMode | 归类为 | 复合命令尾部空操作数不可解析时不拆分匹配 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 复合命令尾部空操作数不可解析时不拆分匹配 | 受边界约束 | Bash 复合命令分隔符与逐条放行规则 | 该边界只记录命令解析与规则匹配语义；不把未解析命令视为已获审批。 |
| Capability | 归类为 | 队友定义 skills 字段不应用于队友；技能从项目与用户设置加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 队友定义 skills 字段不应用于队友；技能从项目与用户设置加载 | 集成 | Agent Teams：复用子代理定义作为队友角色 | 技能加载挂载到既有队友角色复用锚点；不记录具体技能内容或排名。 |
| Capability | 归类为 | 团队 config members 记录成员名称、agent ID；Lead 类型固定 team-lead | 类到实例的层级归类关系，供按类查询其全部实例 |
| 团队 config members 记录成员名称、agent ID；Lead 类型固定 team-lead | 集成 | Team config runtime state file（config.json 成员、session ID、tmux pane ID） | 成员标识结构挂到团队运行态配置；不推断成员之间的权限继承。 |
| Capability | 归类为 | 项目云线程不应用仓库 settings.json 的权限规则、Hook 与 env | 类到实例的层级归类关系，供按类查询其全部实例 |
| 项目云线程不应用仓库 settings.json 的权限规则、Hook 与 env | 受边界约束 | 云会话设置可达范围 | 缺失项按官方可达范围建模；不把本地项目规则视为云端自动继承。 |
| SecurityBoundary | 归类为 | 主目录启动的工作区信任仅当前会话有效且不落盘 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 主目录启动的工作区信任仅当前会话有效且不落盘 | 受边界约束 | 工作区信任范围：仓库根目录、目录起点与会话级主目录信任 | 信任边界挂载到既有工作区范围；不保存具体目录凭证或审批状态。 |
| Capability | 归类为 | Agentic harness: tools, context management and execution environment around the model | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agentic harness: tools, context management and execution environment around the model | 集成 | SDK agent loop message types（System/Assistant/User/Stream/Result） | Harness concept hangs on the SDK agent-loop message-type anchor. |
| Capability | 归类为 | Agentic loop: gather context, act, verify, repeat until done | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agentic loop: gather context, act, verify, repeat until done | 集成 | SDK agent loop message types（System/Assistant/User/Stream/Result） | Agent loop concept hangs on the existing SDK loop anchor. |
| Capability | 归类为 | System prompt: pre-request instructions for tools, safety and response format | 类到实例的层级归类关系，供按类查询其全部实例 |
| System prompt: pre-request instructions for tools, safety and response format | 集成 | --system-prompt / --system-prompt-file / --system-prompt-snapshot | System prompt definition hangs on the existing system-prompt CLI flag anchor. |
| Capability | 归类为 | System reminder: harness-injected conversation context beyond the system prompt | 类到实例的层级归类关系，供按类查询其全部实例 |
| System reminder: harness-injected conversation context beyond the system prompt | 集成 | --system-prompt / --system-prompt-file / --system-prompt-snapshot | System reminder boundary hangs on the system-prompt anchor that separates prompt layers. |
| SecurityBoundary | 归类为 | Project trust: directory approval before repository configuration loads | 类到实例的层级归类关系，供按类查询其全部实例 |
| Project trust: directory approval before repository configuration loads | 受边界约束 | 主目录启动的工作区信任仅当前会话有效且不落盘 | Project trust concept hangs on the existing home-directory trust boundary anchor. |
| SecurityBoundary | 归类为 | Prompt injection: hostile instructions embedded in files, web pages or tool results | 类到实例的层级归类关系，供按类查询其全部实例 |
| Prompt injection: hostile instructions embedded in files, web pages or tool results | 受边界约束 | 子代理最终报告指令注入扫描边界 | Prompt-injection threat boundary hangs on the existing report-scan security anchor. |
| Capability | 归类为 | Verification loop: iterate until a supplied check passes instead of trusting a plausible result | 类到实例的层级归类关系，供按类查询其全部实例 |
| Verification loop: iterate until a supplied check passes instead of trusting a plausible result | 集成 | /goal 目标条件检查（独立模型逐轮校验完成条件） | Verification-loop prerequisite hangs on the existing goal condition-check anchor. |
| Skill | 归类为 | Bundled skills: prompt-based playbooks included with Claude Code | 类到实例的层级归类关系，供按类查询其全部实例 |
| Bundled skills: prompt-based playbooks included with Claude Code | 集成 | 内置捆绑工作流（Bundled workflows） | Bundled skill concept hangs on the existing bundled-workflow anchor. |
| Capability | 归类为 | Settings layers: managed policy, --settings, local, shared project and user precedence | 类到实例的层级归类关系，供按类查询其全部实例 |
| Settings layers: managed policy, --settings, local, shared project and user precedence | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | Settings-layer concept hangs on the existing precedence-stack anchor. |
| PermissionMode | 归类为 | Permission rule: allow/ask/deny entry matched by tool name and argument pattern | 类到实例的层级归类关系，供按类查询其全部实例 |
| Permission rule: allow/ask/deny entry matched by tool name and argument pattern | 集成 | 权限规则求值顺序：deny → ask → allow | Canonical permission-rule concept hangs on the existing rule evaluation-order anchor. |
| IntegrationArtifact | 归类为 | Worktree isolation: separate git worktree directory and branch for parallel edits | 类到实例的层级归类关系，供按类查询其全部实例 |
| Worktree isolation: separate git worktree directory and branch for parallel edits | 集成 | Git worktree 并行隔离会话工作流 | Canonical worktree-isolation concept hangs on the existing parallel-worktree workflow anchor. |
| Session | 归类为 | Cloud session: session kept running on cloud infrastructure after the laptop closes | 类到实例的层级归类关系，供按类查询其全部实例 |
| Cloud session: session kept running on cloud infrastructure after the laptop closes | 集成 | MCP Tasks in cloud sessions and supported claude.ai chats | Cloud session concept hangs on the existing cloud-session availability anchor; Remote Control distinction is recorded in the summary. |
| Protocol | 归类为 | Connector: claude.ai-account MCP server shown beside locally configured servers | 类到实例的层级归类关系，供按类查询其全部实例 |
| Connector: claude.ai-account MCP server shown beside locally configured servers | 集成 | disableClaudeAiConnectors 托管例外键 | Account-connector concept hangs on the existing connector-disable setting anchor. |
| Capability | 归类为 | MCP Tool Search: defer full MCP tool schemas until a tool is needed | 类到实例的层级归类关系，供按类查询其全部实例 |
| MCP Tool Search: defer full MCP tool schemas until a tool is needed | 集成 | Tool search on-demand deferral, discovery optimization and deployment limits | MCP Tool Search canonical concept hangs on the existing tool-search deferral anchor. |
| SecurityBoundary | 归类为 | Sandboxing: OS-level filesystem and network isolation for the Bash tool | 类到实例的层级归类关系，供按类查询其全部实例 |
| Sandboxing: OS-level filesystem and network isolation for the Bash tool | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | Canonical sandboxing boundary hangs on the existing filesystem-isolation sandbox anchor. |
| Capability | 归类为 | Dictated text past 10,000 characters no longer lost | 类到实例的层级归类关系，供按类查询其全部实例 |
| Dictated text past 10,000 characters no longer lost | 集成 | 语音口述输入 Tap-mode Voice Dictation | Dictation length fix hangs on the existing voice dictation capability anchor. |
| Plugin | 归类为 | Plugin publish distribution: marketplace listing, folder/zip share and per-marketplace auto-update | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin publish distribution: marketplace listing, folder/zip share and per-marketplace auto-update | 集成 | 插件市场 marketplace.json 目录仓库 | Distribution routes hang on the existing plugin marketplace catalog anchor. |
| Capability | 归类为 | Plugin cost and usage measurement: plugin details reports always-on and on-invoke token estimates | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin cost and usage measurement: plugin details reports always-on and on-invoke token estimates | 依赖 | claude plugin eval 插件评测套件运行 | Cost measurement hangs on the existing plugin evaluation run anchor; evaluation and token estimation are separate documented concerns. |
| Plugin | 归类为 | Plugin dependency version range: semver constraint, marketplace resolution and cross-marketplace allowlist | 类到实例的层级归类关系，供按类查询其全部实例 |
| Plugin dependency version range: semver constraint, marketplace resolution and cross-marketplace allowlist | 集成 | 插件清单 optionalDependencies 可选依赖声明 | Semver dependency constraints hang on the existing optional-dependency declaration entry. |
| Capability | 归类为 | CLI plugin hint: claude-code-hint tag on stderr gates official-marketplace install prompt | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLI plugin hint: claude-code-hint tag on stderr gates official-marketplace install prompt | 集成 | 插件市场 marketplace.json 目录仓库 | Hint-tag install prompt hangs on the official marketplace plugin grouping. |
| CIIntegration | 归类为 | Approvals classifier: named question, defined outputs, rule condition and per-run usage billing | 类到实例的层级归类关系，供按类查询其全部实例 |
| Approvals classifier: named question, defined outputs, rule condition and per-run usage billing | 集成 | Claude Approvals PR 检查与审批策略评估 | Classifier concept hangs on the existing Approvals PR check; rule conditions read the classifier answer. |
| Capability | 归类为 | Mods API: session.start registers user commands and Claude-callable tools with input schema | 类到实例的层级归类关系，供按类查询其全部实例 |
| Mods API: session.start registers user commands and Claude-callable tools with input schema | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | Mod API registration hangs on the existing Mod hook module anchor. |
| HookEvent | 归类为 | Mod event handler: observe unchanged, rewrite event copy, or answer in place via next middleware chain | 类到实例的层级归类关系，供按类查询其全部实例 |
| Mod event handler: observe unchanged, rewrite event copy, or answer in place via next middleware chain | 集成 | Mod event matcher filter narrows on() hook event handling | Event middleware behavior hangs on the existing Mod event matcher filter anchor. |
| Capability | 归类为 | Mod test kit: fire events and stub answers with no session, sign-in, or network | 类到实例的层级归类关系，供按类查询其全部实例 |
| Mod test kit: fire events and stub answers with no session, sign-in, or network | 集成 | claude plugin eval 插件评测套件运行 | Mod test kit hangs on the existing plugin evaluation run anchor; tests do not require a session or network. |
| Capability | 归类为 | Mod render sites: pane, prompt band, spinner and other UI locations supplied through ui.render | 类到实例的层级归类关系，供按类查询其全部实例 |
| Mod render sites: pane, prompt band, spinner and other UI locations supplied through ui.render | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | Render-site layout hangs on the Mod hook module anchor; interface positions and state boundaries come from public documentation. |
| AgentSDK | 归类为 | Agent SDK quickstart prerequisites: Node.js 18.14+ or Python 3.10+ and language package install | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent SDK quickstart prerequisites: Node.js 18.14+ or Python 3.10+ and language package install | 集成 | Claude Agent SDK (Python wrapper) | SDK runtime prerequisites hang on the Python SDK anchor; TypeScript runtime and package are recorded in attributes. |
| Workflow runtime isolated script environment and retained script file | 依赖 | Workflow 动态工作流工具 | Runtime isolation hangs on the existing Workflow tool anchor. |
| Saved workflow `meta` block, JavaScript body and helper functions | 集成 | 可复用技能工作流 | Saved script structure hangs on the existing reusable workflow skill anchor. |
| Workflow deterministic replay: Date.now, Math.random and no-arg Date throw | 受边界约束 | 会话恢复 Resume/Continue | Replay determinism hangs on the existing session resume anchor. |
| Workflow script caps: agent count, concurrent agents and list-item length | 集成 | Concurrent subagent limit and `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | Script caps hang on the existing concurrent subagent limit anchor. |
| Workflow agent schema: self-contradiction checked before start; validation retries before failure | 集成 | Structured output validation re-prompts and returns error after retry limit | Workflow schema checks hang on the existing structured-output retry anchor. |
| Workflow usage-limit pause scope versus failing agent | 依赖 | Workflow 动态工作流工具 | Pause eligibility hangs on the existing Workflow tool anchor. |
| Workflow stalled-agent restart: six attempts, transcript gap and null pipeline result | 依赖 | Workflow 动态工作流工具 | Stall restart semantics hang on the existing Workflow tool anchor. |
| Workflow large-run advisory warning: agent count and projected token threshold | 暴露能力 | 工作流代理规模指引（size guideline） | Advisory warning hangs on the existing workflow size guideline anchor. |
| Workflow agent model selection order and allowlist substitution | 集成 | 工作流扇出提示缓存（Prompt caching in a fan-out） | Workflow model selection hangs on the existing workflow fan-out anchor. |
| Workflow save symlink guard for project and personal locations | 受边界约束 | 保存并复用工作流（Save the workflow for reuse） | Save symlink guard hangs on the existing saved-workflow anchor. |
| Project and personal workflow loading: nearest project directory, project wins on name clash | 集成 | 保存并复用工作流（Save the workflow for reuse） | Name-scope resolution hangs on the existing saved-workflow anchor. |
| Plugin workflow namespaced command: `<plugin-name>:<workflow-name>` | 捆绑 | 经插件分发工作流（Distribute a workflow in a plugin） | Namespaced plugin command hangs on the existing plugin distribution anchor. |
| Settings list keys merge across non-managed scopes | 捆绑 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | Settings list keys merge across non-managed settings scopes |
| --settings session override sits below managed settings | 受边界约束 | Settings layers: managed policy, --settings, local, shared project and user precedence | --settings session override sits below managed settings |
| Reference skill versus action skill | 捆绑 | Extension name precedence by source scope; hooks merge across registered sources | Reference versus action skill distinction in extension layer |
| skillOverrides suppresses skill description context without editing the file | 集成 | 技能 frontmatter: model 回合级模型覆盖 | Skill description context suppression through frontmatter or skillOverrides |
| Bare WebFetch deny removes the tool; domain deny keeps it | 受边界约束 | WebFetch 裸规则与 domain 规则区别：domain 规则同时写入沙箱域名清单 | Bare versus domain-scoped WebFetch deny tool-removal boundary |
| Mod approval cannot override managed deny, ask, hook or read blocks | 受边界约束 | 权限规则优先：PreToolUse Hook 不能绕过 deny/ask 规则 | Managed or enterprise-login policy locks mod approval above deny, ask, hooks and read blocks |
| Custom tool definition: name, description, input schema and validated handler | 集成 | Agent SDK custom tool annotations and per-tool approval/access policy | Definition structure anchored to existing SDK custom-tool policy entry. |
| SDK in-process MCP server wraps custom tools inside the host application | 集成 | SDK 外接 MCP 工具能力 | In-process server concept attached to existing SDK external-tool MCP capability. |
| Optional schema parameter omitted from required; handler applies fallback default | 集成 | Agent SDK custom tool annotations and per-tool approval/access policy | Optional-parameter boundary anchored to custom-tool entry. |
| Tool result content array accepts text, image, audio, resource and resource_link blocks | 集成 | Agent SDK custom tool annotations and per-tool approval/access policy | Result block boundary anchored to custom-tool entry. |
| Custom tool error: caught isError result versus uncaught raw exception continuation | 受边界约束 | Agent SDK custom tool annotations and per-tool approval/access policy | Error-message boundary anchored to custom-tool policy entry. |
| SessionStore adapter conformance suite checks append, load and optional method contract | 集成 | SessionStore external transcript adapter interface | Adapter validation anchored to external SessionStore interface. |
| InMemorySessionStore development and testing transcript mirror | 集成 | SessionStore external transcript adapter interface | Built-in development adapter anchored to SessionStore interface. |
| SessionStore delete: main-key cascade to subkeys and summary; omission is append-only no-op | 受边界约束 | SessionStore retention is adapter-managed; SDK does not delete external transcripts | Delete cascade boundary anchored to retention boundary entry. |
| Store resume seeds temporary config directory; copied credentials and settings differ by SDK | 集成 | SessionStore local-first dual-write: external store mirrors local transcript | Resume temporary-config behavior anchored to dual-write boundary. |
| Structured output draft-07 schema validation and Zod/Pydantic typed parse | 集成 | Structured output JSON Schema, Zod and Pydantic schema boundary | Schema dialect and typed parsing anchored to structured-output runtime entry. |
| TaskCreate assigned ID arrives in paired tool_use_result; tracker correlates by tool_use_id | 集成 | Todo lifecycle states and structured progress-change observation | Task ID result correlation anchored to todo lifecycle/progress observation entry. |
| MCP server skills shown as `server:skill` in the `/` menu (beta) | 集成 | Skill / Plugin 检索与执行 | MCP-sourced skill menu naming anchored to plugin/skill search group. |
| Flagged message on a different model keeps footer until `/model` selection | 集成 | 模型切换状态页脚提示 | Different-model message footer anchored to existing model-footer flag entry. |
| Bedrock Mantle, Agent Platform and Foundry sessions start in auto mode without a set mode | 集成 | Bedrock/Mantle 自动模式旧模型请求后本地分类器切换修复 | Managed-platform auto-mode default anchored to existing Bedrock/Mantle auto-mode entry. |
| Unavailable requested model falls back to an older available model; auto mode accepts only accepted models | 集成 | Bedrock 与 Vertex 在默认模型被管理员移除时回退到同档可用旧模型 | Model fallback selection rule anchored to existing platform model-switch fallback entry. |
| Retired Foundry models stop step-downs above them; pinned retired model warns | 受边界约束 | 网关 Bedrock assume_role 跨账号 IAM 角色 | Retired-model selection boundary anchored to gateway/platform model group. |
| SDK and `claude -p` relayed mid-turn messages mark synthetic text with isSynthetic | 集成 | SDK 实时流式响应接口 | Mid-turn relayed-message flag anchored to SDK stream response entry. |
| OTel tool_input records SendUserMessage/Cowork message text length unless response logging is enabled | 集成 | OpenTelemetry user_prompt prompt_text 字段 | OTel input-length boundary anchored to existing prompt-text telemetry entry. |
| Desktop Code tab ignores non-Claude sidecar model IDs beside a gateway address | 受边界约束 | Desktop Code tab ignores non-Claude sidecar model IDs beside gateway address | Related desktop gateway setting boundary anchored to its existing changelog entry. |
| Terminal `/feedback` draft opens on Not now; separate rows send report alone or with transcript | 集成 | SendFeedback 反馈草稿工具 | Feedback draft state anchored to SendFeedback tool entry. |
| Telemetry remains disabled until CLAUDE_CODE_ENABLE_TELEMETRY=1 and an exporter is selected | 依赖 | OpenTelemetry metrics, log events and traces: independent exporter switches and signals | Enablement and exporter selection anchored to existing OTel signal exporter entry. |
| SDK propagates W3C TRACEPARENT and TRACESTATE into the CLI subprocess | 集成 | Agent SDK OpenTelemetry trace linking, end-user attribution and sensitive-data export control | W3C trace propagation anchored to existing SDK trace-linking entry. |
| OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES tag every emitted span, metric and event | 集成 | telemetry.resource_attributes 固定标签（网关/Desktop/登录会话） | Service-name and resource tagging anchored to existing fixed telemetry resource-attribute entry. |
| Enhanced telemetry exposes interaction, llm_request, tool and hook agent-loop spans | 集成 | Agent SDK OpenTelemetry trace linking, end-user attribution and sensitive-data export control | Agent-loop span inventory anchored to existing SDK trace-linking entry. |
| Launch directory determines granted file access, startup CLAUDE.md scope and applicable project settings | 受边界约束 | Monorepo layered CLAUDE.md: root repository rules plus per-package on-demand conventions and claudeMdExcludes | Launch-directory access boundary anchored to layered CLAUDE.md entry. |
| additionalDirectories grants sibling package or separate-checkout access outside the working directory | 集成 | 附加工作目录权限范围 | Cross-package directory grant anchored to existing additional-directories permission entry. |
| Centralize stale layered conventions in on-demand skills and centrally owned plugins | 集成 | 插件打包单元 | Centralized convention packaging anchored to existing plugin bundle entry. |
| SessionStart hook maps launch directory to a repository-owned plugin recommendation | 集成 | SessionStart / Setup | Directory-to-plugin recommendation hook anchored to existing SessionStart event entry. |
| Compaction preserves system prompt, output style, disk-reinjected rules, memory, rebuilt skill descriptions and fresh Git snapshot | 集成 | 压缩后指令重读重注入机制 | Compaction survivor inventory anchored to existing post-compaction reinjection entry. |
| Automatic compaction runs near the context limit; a full window does not end the session | 集成 | 上下文压缩 Compact | Automatic compaction trigger anchored to existing Compact session entry. |
| Tool search defaults on except unsupported models; Agent Platform generation and beta-header limits override ENABLE_TOOL_SEARCH | 受边界约束 | Tool search on-demand deferral, discovery optimization and deployment limits | Model and platform tool-search defaults anchored to existing deferral/limit entry. |
| Task-tracking todos are created for multi-step tasks, listed work, longer operations and explicit todo requests | 集成 | Todo lifecycle states and structured progress-change observation | Todo creation conditions anchored to existing todo lifecycle/progress observation entry. |
| Task ID reuse, deleted-task revival and completed-task blocker listing fixed after concurrent task updates | 集成 | TaskUpdate 任务状态更新工具 | Task-list consistency fix anchored to existing TaskUpdate tool entry. |
| ANTHROPIC_CUSTOM_HEADERS 自定义请求头 | 经由协议连通 | Claude Model / Managed Model Channel | env-vars: custom headers attach to outgoing API requests |
| ANTHROPIC_CUSTOM_HEADERS 自定义请求头 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | credential, tenant, routing or behavior headers require approval under server-managed settings |
| Workload Identity Federation 联邦身份环境变量 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | federation rule, organization and workspace identifiers resolve under authentication policy |
| Microsoft Foundry 认证与端点环境变量 | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Foundry credentials and resource endpoint configure a third-party managed provider |
| AWS Claude Platform 工作区与端点环境变量 | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | AWS Claude Platform key, endpoint and workspace identify the managed provider channel |
| Google Cloud Anthropic Managed 工作区环境变量 | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Google Cloud project, location and workspace identify the managed provider channel |
| Bedrock 区域前缀与服务等级环境变量 | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Bedrock region prefix and service tier configure the managed Bedrock inference channel |
| 模型别名与自定义 /model 选择器环境变量 | 暴露能力 | Claude Model / Managed Model Channel | alias and custom option variables expose selectable model entries to the /model picker |
| ANTHROPIC_PROFILE 认证配置文件 | 受边界约束 | 命令行 --settings 会话级覆盖 | profile selection participates in authentication precedence alongside CLI and session configuration |
| PermissionBoundary | 归类为 | permissions.allow 无需审批的工具规则列表 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| permissions.allow 无需审批的工具规则列表 | 受边界约束 | Permission rule: allow/ask/deny entry matched by tool name and argument pattern | allow 规则作为权限规则锚点的一类条目；官方设置口径，不收录未公开匹配算法。 |
| PermissionBoundary | 归类为 | permissions.ask 强制确认的工具规则列表 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| permissions.ask 强制确认的工具规则列表 | 受边界约束 | Permission rule: allow/ask/deny entry matched by tool name and argument pattern | ask 规则挂靠既有权限规则概念；规则叠加优先级边界以官方 permissions 文档为准。 |
| PermissionBoundary | 归类为 | permissions.defaultMode 新会话默认权限模式 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| permissions.defaultMode 新会话默认权限模式 | 受边界约束 | Permission rule: allow/ask/deny entry matched by tool name and argument pattern | 默认模式挂靠权限规则/权限模式锚点；模式枚举边界以官方 permission-modes 页面为准。 |
| PermissionBoundary | 归类为 | permissions.additionalDirectories 附加工作目录访问 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| permissions.additionalDirectories 附加工作目录访问 | 受边界约束 | Launch directory determines granted file access, startup CLAUDE.md scope and applicable project settings | 附加目录与启动目录访问范围同属文件访问边界；不扩展为配置目录继承。 |
| SecurityBoundary | 归类为 | sandbox.enabled Bash 命令沙箱总开关 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.enabled Bash 命令沙箱总开关 | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 沙箱总开关挂靠既有文件系统隔离锚点；运行原语边界另由 OS enforcement 条目承载。 |
| SecurityBoundary | 归类为 | sandbox.autoAllowBashIfSandboxed 沙箱内 Bash 免提示 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.autoAllowBashIfSandboxed 沙箱内 Bash 免提示 | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 自动允许挂靠沙箱文件系统隔离；权限提示交互边界与 permissions 规则衔接。 |
| SecurityBoundary | 归类为 | sandbox.allowUnsandboxedCommands 沙箱外重试开关 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.allowUnsandboxedCommands 沙箱外重试开关 | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 沙箱外重试边界挂靠既有隔离锚点；托管 false 覆盖其覆盖开发者的严格模式。 |
| SecurityBoundary | 归类为 | sandbox.filesystem.allowWrite 沙箱允许写路径 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.filesystem.allowWrite 沙箱允许写路径 | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 写入允许路径挂靠文件系统隔离锚点；路径前缀与覆盖规则以官方 sandboxing 文档为准。 |
| SecurityBoundary | 归类为 | sandbox.filesystem.denyWrite 沙箱禁止写路径 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.filesystem.denyWrite 沙箱禁止写路径 | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 写入拒绝路径挂靠文件系统隔离锚点；不扩展为读取或网络允许规则。 |
| SecurityBoundary | 归类为 | sandbox.filesystem.denyRead 沙箱禁止读路径 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.filesystem.denyRead 沙箱禁止读路径 | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 读取拒绝路径挂靠文件系统隔离锚点；与凭据替换规则分开建模。 |
| SecurityBoundary | 归类为 | sandbox.filesystem.allowRead 受限区域内允许读路径 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.filesystem.allowRead 受限区域内允许读路径 | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 读取允许路径挂靠文件系统隔离锚点；重叠优先级以官方 sandboxing 路径覆盖表为准。 |
| SecurityBoundary | 归类为 | sandbox.filesystem.disabled 仅保留网络隔离的文件系统豁免 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.filesystem.disabled 仅保留网络隔离的文件系统豁免 | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | 文件系统豁免与网络隔离互补；托管凭据 deny 文件存在时该开关只能由托管设置设定。 |
| SecurityBoundary | 归类为 | sandbox.network.strictAllowlist 网络严格白名单 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.network.strictAllowlist 网络严格白名单 | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | 严格网络白名单挂靠既有网络隔离锚点；模式相关放行边界不在本条目内重述。 |
| SecurityBoundary | 归类为 | sandbox.network.allowedDomains 预允许出站域名 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.network.allowedDomains 预允许出站域名 | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | 网络允许域名挂靠网络隔离锚点；通配符与端口语法边界以官方 sandboxing 文档为准。 |
| SecurityBoundary | 归类为 | sandbox.network.deniedDomains 阻断出站域名 | TBox 类层级归类边，供按类查询该设置边界实例。 |
| sandbox.network.deniedDomains 阻断出站域名 | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | 网络拒绝域名挂靠网络隔离锚点；deny 优先于 allow 的官方边界仅记录域名匹配层。 |
| PR/MR 会话行编号标签（#1234 / !1234） | 集成 | Agent view PR 状态列（Pull request status） | 视图行标签与 PR/MR 状态列共用同一后台会话行展示 |
| FORCE_HYPERLINK 终端超链接开关与纯文本回退 | 受边界约束 | Agent view PR 状态列（Pull request status） | 超链接开关作用于代理视图 PR/MR 标签展示 |
| 跨会话消息 Delivered 已送达状态 | 集成 | crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | 送达状态由入站接受/持有/拒绝控制链路管理 |
| 跨会话消息 Held 暂存未送达状态 | 受边界约束 | crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | Held 属于入站消息控制规则的一种结果状态 |
| sessions/ 运行会话小文件：并发检测与崩溃残留清理 | 集成 | 会话暂存目录（Session scratchpad directory） | 运行会话目录文件与暂存目录同属会话工作区布局 |
| seed-admin/ 打包评审与云会话上传临时 Git 目录 | 依赖 | 会话暂存目录（Session scratchpad directory） | 临时 Git 目录复用会话工作区隔离边界 |
| 最近 Artifact 快捷键重开（Ctrl+]） | 集成 | Artifact 制品发布工具 | 快捷键绑定到 Artifact 发布工具的会话制品集合 |
| Tool Search 工具目录上下文预算与按需加载 | 集成 | ToolSearch 延迟工具检索加载工具 | 目录预算规则作用于延迟工具检索工具 |
| Workflow 权限规则：通用 Workflow 与具名工作流审批 | 受边界约束 | Workflow 动态工作流工具 | 审批规则约束动态工作流工具的启动行为 |
| Monorepo 子目录 CLAUDE.md 分层指令 | 集成 | CLAUDE.md / AGENTS.md 项目指令记忆 | 子目录指令是项目指令记忆在分层代码库中的组织方式 |
| SessionStore 多主机部署、持久化与合规审计理由 | 集成 | SessionStore external transcript adapter interface | 多主机与持久化需求由外部会话存储适配器承接 |
| Session | 归类为 | Interactive worktree cleanup: changed files, submodule work and new commits kept or removed | 类到实例的层级归类关系，供按类查询其全部实例 |
| Interactive worktree cleanup: changed files, submodule work and new commits kept or removed | 集成 | Git worktree 并行隔离会话工作流 | Interactive cleanup preservation rules hang on the existing parallel-worktree session workflow anchor. |
| IntegrationArtifact | 归类为 | Worktree shares repository .git, project-scope plugins, saved approvals and read-through agents/commands | 类到实例的层级归类关系，供按类查询其全部实例 |
| Worktree shares repository .git, project-scope plugins, saved approvals and read-through agents/commands | 集成 | settings.local.json 在仓库根/主检出根的写入位置边界 | Shared main-checkout state hangs on the existing local-settings location boundary anchor; plugin and skills read-through are recorded as public scope behavior. |
| IntegrationArtifact | 归类为 | Manual Git worktree lifecycle: add a branch, list checkouts and remove an external worktree | 类到实例的层级归类关系，供按类查询其全部实例 |
| Manual Git worktree lifecycle: add a branch, list checkouts and remove an external worktree | 集成 | Git 分支、提交与 PR 协作 | Manual Git worktree lifecycle hangs on the existing Git workflow capability anchor. |
| PermissionBoundary | 归类为 | Worktree isolation command-shape check: unverifiable runtime command text must stay inside the worktree | 类到实例的层级归类关系，供按类查询其全部实例 |
| Worktree isolation command-shape check: unverifiable runtime command text must stay inside the worktree | 受边界约束 | 隔离 Worktree 阻止重定向 Git 命令回主检出 | Command-shape isolation check hangs on the existing worktree Git-redirect boundary anchor; its text-only inspection limit matches the existing Bash command-text permission boundary. |
| Session | 归类为 | Fresh worktree checkout environment: install dependencies or run project setup inside the worktree | 类到实例的层级归类关系，供按类查询其全部实例 |
| Fresh worktree checkout environment: install dependencies or run project setup inside the worktree | 依赖 | Git worktree 并行隔离会话工作流 | Fresh-checkout environment setup hangs on the existing parallel-worktree workflow anchor and depends on the recorded worktree include file mechanism. |
| Product | 归类为 | Claude for Teams: self-service team deployment with collaboration, SSO, billing and server-managed settings | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude for Teams: self-service team deployment with collaboration, SSO, billing and server-managed settings | 集成 | Managed settings non-editable deployment source boundary | Teams deployment hangs on the existing managed-settings deployment-source boundary anchor; server-managed settings are recorded as an organization-wide configuration surface. |
| Product | 归类为 | Claude for Enterprise: domain capture, role-based permissions and compliance API access | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude for Enterprise: domain capture, role-based permissions and compliance API access | 集成 | Managed settings non-editable deployment source boundary | Enterprise deployment hangs on the existing managed-settings anchor; role-based permissions and compliance API access are recorded as organization-level deployment attributes. |
| Product | 归类为 | Anthropic Console deployment: individual-developer PAYG option with Console sign-in or API key | 类到实例的层级归类关系，供按类查询其全部实例 |
| Anthropic Console deployment: individual-developer PAYG option with Console sign-in or API key | 依赖 | Claude Model / Managed Model Channel | Console deployment depends on the existing managed Claude model service channel anchor; it records the individual-developer access and billing comparison row. |
| ModelService | 归类为 | Claude Platform on AWS / Amazon Bedrock: AWS-native deployment with AWS credentials, Cost Explorer and IAM/CloudTrail controls | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Platform on AWS / Amazon Bedrock: AWS-native deployment with AWS credentials, Cost Explorer and IAM/CloudTrail controls | 集成 | Amazon Web Services · Bedrock / Nova | AWS Bedrock deployment row hangs on the existing AWS Bedrock vendor anchor; credentials, billing dashboard and documented IAM/CloudTrail controls are public deployment attributes. |
| ModelService | 归类为 | Google Cloud Agent Platform (formerly Vertex AI): GCP-native deployment with GCP credentials, GCP Billing and Cloud Audit Logs | 类到实例的层级归类关系，供按类查询其全部实例 |
| Google Cloud Agent Platform (formerly Vertex AI): GCP-native deployment with GCP credentials, GCP Billing and Cloud Audit Logs | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | GCP Agent Platform deployment row hangs on the existing third-party provider capability anchor; credentials, billing and documented audit-log control come from the public comparison table. |
| ModelService | 归类为 | Microsoft Foundry: Azure-native deployment with Microsoft Entra ID, Azure Cost Management, RBAC and Azure Monitor | 类到实例的层级归类关系，供按类查询其全部实例 |
| Microsoft Foundry: Azure-native deployment with Microsoft Entra ID, Azure Cost Management, RBAC and Azure Monitor | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Microsoft Foundry Azure deployment row hangs on the existing third-party provider anchor; Entra authentication, billing dashboard and documented RBAC/monitor controls are public comparison attributes. |
| `/list-agents` (`/peers`): list messageable subagents, teammates and sessions | 集成 | ListAgents 代理列表工具 | Command surface hangs on the existing ListAgents tool anchor. |
| `/list-agents` (`/peers`): list messageable subagents, teammates and sessions | 集成 | Agent Teams 队友独立上下文窗口与项目上下文通信范围 | Listing teammates hangs on the existing Agent Teams context communication anchor. |
| `/list-agents` (`/peers`): list messageable subagents, teammates and sessions | 受边界约束 | crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | Availability follows the existing cross-session messaging control anchor. |
| `/install-github-app`: install Claude GitHub App and optional Actions workflow setup | 集成 | anthropics/claude-code-action | GitHub App setup hangs on the existing Claude Code Action integration anchor. |
| `/install-github-app`: install Claude GitHub App and optional Actions workflow setup | 依赖 | GitHub App 共享权限集（Action / Code Review / 云端自动修复共用） | Shared permission scope hangs on the existing GitHub App permissions anchor. |
| `/install-slack-app`: install Claude Slack app through browser OAuth flow | 经由协议连通 | Claude in Slack：频道/线程 @Claude 触发云会话 | Slack app installation hangs on the existing Claude-in-Slack channel anchor. |
| `/reload-skills`: rescan on-disk skill and command directories without restart | 集成 | Skill / Plugin 检索与执行 | Skill/command rescanning hangs on the existing Skill/Plugin retrieval anchor. |
| `/reload-skills`: rescan on-disk skill and command directories without restart | 集成 | SessionStart Hook 返回 reloadSkills 后重扫技能目录 | Runtime rescan is distinguished from the existing SessionStart reloadSkills hook boundary. |
| `/plugin-authoring`: built-in plugin reference for writing a Mod | 捆绑 | 插件清单 .claude-plugin/plugin.json | Built-in plugin authoring reference hangs on the existing plugin manifest anchor. |
| `/skill-doctor`: skill context cost and usage-frequency diagnostics | 暴露能力 | Skills、Hooks、Memory 与插件 | Skill cost diagnostics hang on the existing Skills/Hooks/Memory capability anchor. |
| `/tasks` (`/bashes`): manage background work and finished subagents in the current session | 集成 | Agent-team teammate retained task and cron tools | Session task listing is separated from the existing teammate retained task-tools boundary. |
| `/team-onboarding`: generate teammate onboarding guide from recent usage history | 委派 | 子代理编排 | Onboarding guide generation hangs on the existing subagent/capability orchestration anchor. |
| `/setup-bedrock`: interactive Amazon Bedrock authentication, region and model-pin wizard | 依赖 | Amazon Web Services · Bedrock / Nova | Bedrock wizard hangs on the existing AWS Bedrock vendor anchor. |
| `/setup-vertex`: interactive Google Cloud Agent Platform auth, project, region and model-pin wizard | 依赖 | Google Cloud Anthropic Managed 工作区环境变量 | Vertex wizard hangs on the existing Google Cloud workspace configuration anchor. |
| `/plugin-authoring`: built-in plugin reference for writing a Mod | 集成 | MCP 服务器发布的 Skills（beta）：`server:skill` 菜单条目 | Built-in plugin authoring reference anchors alongside existing server-published skill entries; MCP server skills remain the separate beta entry. |
| `OTEL_METRICS_EXPORTER`: OpenTelemetry metrics signal exporter selector | 依赖 | OpenTelemetry metrics, log events and traces: independent exporter switches and signals | Metrics exporter selector hangs on the existing independent-signals OTel anchor. |
| `OTEL_LOGS_EXPORTER`: OpenTelemetry log-event exporter selector | 依赖 | OpenTelemetry metrics, log events and traces: independent exporter switches and signals | Log-event exporter selector hangs on the existing independent-signals OTel anchor. |
| `OTEL_TRACES_EXPORTER`: OpenTelemetry trace-span exporter selector | 依赖 | OpenTelemetry metrics, log events and traces: independent exporter switches and signals | Trace exporter selector hangs on the existing independent-signals OTel anchor. |
| `OTEL_EXPORTER_OTLP_ENDPOINT`: OTLP collector endpoint for telemetry export | 经由协议连通 | SDK propagates W3C TRACEPARENT and TRACESTATE into the CLI subprocess | OTLP endpoint configuration sits alongside the existing W3C trace-context channel anchor; endpoint and context propagation remain distinct. |
| `OTEL_EXPORTER_OTLP_HEADERS`: OTLP exporter request headers and credential-masking boundary | 受边界约束 | Agent SDK OpenTelemetry trace linking, end-user attribution and sensitive-data export control | Header credential boundary hangs on the existing SDK export-control anchor. |
| `OTEL_METRICS_INCLUDE_SESSION_ID`: session ID inclusion in metric and event attributes | 集成 | OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES tag every emitted span, metric and event | Session-ID attribution metadata hangs on the existing resource-tagging OTel anchor. |
| `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES`: resource-attribute labels on metric datapoints | 集成 | OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES tag every emitted span, metric and event | Resource-attribute metric labels hang on the existing resource-tagging OTel anchor. |
| `OTEL_LOG_USER_PROMPTS=1`: opt-in prompt-text telemetry content gate | 受边界约束 | Agent SDK OpenTelemetry trace linking, end-user attribution and sensitive-data export control | Prompt-content gate hangs on the existing export-control anchor. |
| `OTEL_LOG_TOOL_DETAILS=1`: tool arguments, actor names and classifier-category telemetry gate | 受边界约束 | Agent SDK OpenTelemetry trace linking, end-user attribution and sensitive-data export control | Tool-detail gate hangs on the existing export-control anchor. |
| `OTEL_LOG_RAW_API_BODIES`: full Messages API request and response body telemetry gate | 受边界约束 | Agent SDK OpenTelemetry trace linking, end-user attribution and sensitive-data export control | Raw API-body gate hangs on the existing export-control anchor. |
| alwaysThinkingEnabled: per-session extended-thinking on/off setting and model/provider limit | 集成 | advisorModel 服务端顾问模型配置 | Model response setting anchored to existing advisor-model settings entry. |
| fastModePerSessionOptIn: require each session to opt in to saved fast mode | 集成 | fastMode 快速模式开关设置键 | Per-session opt-in rule anchored to existing fastMode setting entry. |
| skipDangerousModePermissionPrompt: suppress confirmation before entering bypassPermissions | 受边界约束 | 绕过权限 BypassPermissions | Dangerous-mode confirmation gate anchored to existing bypassPermissions mode. |
| sandbox.ignoreViolations: suppress expected denied-path violation reports without removing the block | 受边界约束 | Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | Violation reporting suppression anchored to OS-level sandbox enforcement. |
| sandbox.enableWeakerNestedSandbox: reuse container /proc instead of mounting a fresh one | 受边界约束 | Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | Weakened nested-container isolation anchored to OS sandbox primitives. |
| sandbox.enableWeakerNetworkIsolation: macOS trustd access for Go CLI TLS verification behind a MITM proxy | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | Weakened macOS network isolation anchored to existing sandbox network isolation. |
| sandbox.allowAppleEvents: permit macOS Apple Events from sandboxed commands | 受边界约束 | Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | Apple Events isolation widening anchored to OS-level sandbox enforcement. |
| sandbox.allowNestedUserNamespaces: permit Linux/WSL2 user-namespace creation with explicit loss of boundary reliance | 受边界约束 | Sandbox OS-level enforcement: macOS Seatbelt and Linux/WSL2 bubblewrap isolation primitives | Nested namespace permission anchored to OS sandbox enforcement and its loss-of-isolation warning. |
| sandbox.bwrapPath: managed absolute path to a bubblewrap binary outside PATH | 依赖 | Linux/WSL2 sandbox dependencies: bubblewrap filesystem isolation, socat proxy relay, optional seccomp filter | Managed bubblewrap path anchored to existing sandbox dependency entry. |
| sandbox.socatPath: managed absolute path to the socat proxy binary outside PATH | 依赖 | Linux/WSL2 sandbox dependencies: bubblewrap filesystem isolation, socat proxy relay, optional seccomp filter | Managed socat path anchored to existing sandbox dependency entry. |
| sandbox.credentials.allowPlaintextInject: allow masked-credential injection on plain HTTP | 受边界约束 | Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | Plain HTTP credential injection boundary anchored to credential masking. |
| sandbox.credentials.awsPairs: group custom-named masked variables into one AWS SigV4 credential | 受边界约束 | Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | Custom AWS credential pairing anchored to credential masking and signing boundary. |
| sandbox.credentials.sigv4: deny or passthrough policy for non-resignable AWS request forms | 受边界约束 | Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | Non-resignable AWS request policy anchored to credential masking. |
| sandbox.network.allowAllUnixSockets: allow every sandboxed Unix/VM socket connection | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | Socket-wide allow rule anchored to existing sandbox network isolation. |
| sandbox.network.allowLocalBinding: macOS sandboxed port listening and localhost connections | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | Local binding permission anchored to sandbox network isolation. |
| sandbox.network.allowMachLookup: list permitted macOS XPC/Mach service names | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | Mach/XPC service allowlist anchored to network isolation. |
| sandbox.network.allowManagedDomainsOnly: lock domain allowlist to managed settings | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | Managed-only domain lock anchored to existing network isolation boundary. |
| sandbox.network.httpProxyPort: custom local HTTP proxy for sandboxed traffic | 集成 | Sandbox custom localhost proxy ports and corporate upstream proxy configuration | HTTP proxy port anchored to existing custom-proxy documentation entry. |
| sandbox.network.socksProxyPort: custom local SOCKS5 proxy for sandboxed traffic | 集成 | Sandbox custom localhost proxy ports and corporate upstream proxy configuration | SOCKS proxy port anchored to existing custom-proxy documentation entry. |
| sandbox.network.tlsTerminate: sandbox proxy TLS termination for HTTPS inspection and masked credentials | 受边界约束 | Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | TLS termination boundary anchored to credential masking, because mask injection depends on it. |
| SessionStore.listSessions optional project-session listing method | 集成 | SessionStore external transcript adapter interface | Official public documentation mapping; entry mounted to existing anchor group. |
| SessionStore.listSessionSummaries optional metadata listing method | 集成 | SessionStore external transcript adapter interface | Official public documentation mapping; entry mounted to existing anchor group. |
| SessionStore.listSubkeys optional subagent transcript discovery method | 集成 | Subagent transcripts mirrored under subagents/agent-<id> subpath | Official public documentation mapping; entry mounted to existing anchor group. |
| SessionStore object-store reference adapter model | 依赖 | SessionStore external transcript adapter interface | Official public documentation mapping; entry mounted to existing anchor group. |
| SessionStore key-value store reference adapter model | 依赖 | SessionStore external transcript adapter interface | Official public documentation mapping; entry mounted to existing anchor group. |
| SessionStore relational/document database reference adapter model | 依赖 | SessionStore external transcript adapter interface | Official public documentation mapping; entry mounted to existing anchor group. |
| Artifact comment threads: activated threads, reply and public-link boundary | 集成 | Artifact 制品发布工具 | Official public documentation mapping; entry mounted to existing anchor group. |
| Artifact MCP connector calls for viewer live data | 经由协议连通 | Artifact 制品发布工具 | Official public documentation mapping; entry mounted to existing anchor group. |
| Artifact declared file download control and viewer download boundary | 集成 | Artifact 制品发布工具 | Official public documentation mapping; entry mounted to existing anchor group. |
| Cross-session machine transport: local socket/pipe, Remote Control relay or cloud server channel | 经由协议连通 | crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | Official public documentation mapping; entry mounted to existing anchor group. |
| Cross-session inbox socket token and per-user socket ownership boundary | 受边界约束 | Cross-session inbox socket: per-session Unix socket/named pipe, status variable and own-child verification boundary | Official public documentation mapping; entry mounted to existing anchor group. |
| Large-codebase LSP code-intelligence plugin lookup boundary | 集成 | Large-codebase read reduction: Read deny rules for generated/vendored paths and code-intelligence language-server lookups | Official public documentation mapping; entry mounted to existing anchor group. |
| Per-package .claude/skills directory and SKILL.md scoped skill boundary | 集成 | Per-directory monorepo skills: package-scoped .claude/skills directories and frontmatter paths glob | Official public documentation mapping; entry mounted to existing anchor group. |
| Prompt cache kept when an MCP server drops out without deliberate removal | 集成 | 上下文压缩使缓存失效（Compacting the conversation） | Official public documentation mapping; entry mounted to existing anchor group. |
| Prompt cache invalidated by enabling or disabling a plugin | 集成 | 上下文压缩使缓存失效（Compacting the conversation） | Official public documentation mapping; entry mounted to existing anchor group. |
| Prompt cache invalidated when an entire tool is denied | 集成 | 上下文压缩使缓存失效（Compacting the conversation） | Official public documentation mapping; entry mounted to existing anchor group. |
| Prompt cache invalidated by accumulating many images in conversation | 集成 | 上下文压缩使缓存失效（Compacting the conversation） | Official public documentation mapping; entry mounted to existing anchor group. |
| Prompt cache invalidated by upgrading Claude Code | 集成 | 上下文压缩使缓存失效（Compacting the conversation） | Official public documentation mapping; entry mounted to existing anchor group. |
| Prompt cache retained when changing permission mode | 集成 | 上下文压缩使缓存失效（Compacting the conversation） | Official public documentation mapping; entry mounted to existing anchor group. |
| Prompt cache retained when changing output style | 集成 | 上下文压缩使缓存失效（Compacting the conversation） | Official public documentation mapping; entry mounted to existing anchor group. |
| Prompt cache retained by running /recap | 集成 | 上下文压缩使缓存失效（Compacting the conversation） | Official public documentation mapping; entry mounted to existing anchor group. |
| Skill + MCP composition: MCP connection supplied, skill documents usage patterns | 集成 | Extension context-window cost versus retained signal tradeoff | Official public documentation mapping; entry mounted to existing anchor group. |
| Skill + Subagent composition: reusable skill spawns isolated parallel workers | 集成 | Extension context-window cost versus retained signal tradeoff | Official public documentation mapping; entry mounted to existing anchor group. |
| CLAUDE.md + Skills composition: always-on rules versus on-demand reference material | 集成 | Extension context-window cost versus retained signal tradeoff | Official public documentation mapping; entry mounted to existing anchor group. |
| Hook + MCP composition: event trigger invokes external action through MCP | 集成 | Extension context-window cost versus retained signal tradeoff | Official public documentation mapping; entry mounted to existing anchor group. |
| Tool search auto threshold: deferred-definition share of context window and auto:N override | 集成 | MCP 工具搜索阈值模式 ENABLE_TOOL_SEARCH=auto / auto:N | Official public documentation mapping; entry mounted to existing anchor group. |
| PermissionMode | 归类为 | disableAutoMode: stop Bedrock Mantle, Agent Platform and Foundry sessions starting in auto mode | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableAutoMode: stop Bedrock Mantle, Agent Platform and Foundry sessions starting in auto mode | 受边界约束 | Bedrock Mantle, Agent Platform and Foundry sessions start in auto mode without a set mode | Hangs on the existing managed-platform auto-mode session entry; the setting disables only that platform-start default. |
| HookEvent | 归类为 | Permission rule or hook condition with several wildcards checked against a long command: freeze fixed | 类到实例的层级归类关系，供按类查询其全部实例 |
| Permission rule or hook condition with several wildcards checked against a long command: freeze fixed | 集成 | Hooks 生命周期钩子 | Mounted on the existing Hooks lifecycle anchor as a hook-condition matching boundary. |
| HookEvent | 归类为 | Hook block or failure with large log: turn/after-compaction log text shortened around 50,000 characters | 类到实例的层级归类关系，供按类查询其全部实例 |
| Hook block or failure with large log: turn/after-compaction log text shortened around 50,000 characters | 受边界约束 | Hook 事件节奏：每次工具调用级（PreToolUse / PostToolUse） | Mounted on tool-call hook cadence; records public log-size truncation after hook block or failure. |
| Capability | 归类为 | Local MCP server flooded standard output: terminal freeze and ignored Ctrl+C fixed | 类到实例的层级归类关系，供按类查询其全部实例 |
| Local MCP server flooded standard output: terminal freeze and ignored Ctrl+C fixed | 集成 | MCP HTTP / SSE / WebSocket 远程传输 | Mounted on existing MCP transport anchor alongside recorded remote SSE behavior; local stdout flood remains a separate transport condition. |
| Session | 归类为 | Prompt or piped input with an @ followed by a very long unbroken string: long-freeze condition fixed | 类到实例的层级归类关系，供按类查询其全部实例 |
| Prompt or piped input with an @ followed by a very long unbroken string: long-freeze condition fixed | 依赖 | 本地 transcript 会话记录 | Mounted on the local session transcript anchor as an input-loading regression boundary. |
| Session | 归类为 | Remote Control session waiting on a dialog or MCP question no longer shown as running in Desktop, VS Code or Agent SDK | 类到实例的层级归类关系，供按类查询其全部实例 |
| Remote Control session waiting on a dialog or MCP question no longer shown as running in Desktop, VS Code or Agent SDK | 集成 | Remote Control 跨设备会话遥控 | Mounted on Remote Control channel anchor; applies to Desktop, VS Code and Agent SDK presentation. |
| Session | 归类为 | Usage limit reset no longer reported as reached to Remote Control, IDE and SDK clients | 类到实例的层级归类关系，供按类查询其全部实例 |
| Usage limit reset no longer reported as reached to Remote Control, IDE and SDK clients | 受边界约束 | Remote Control 跨设备会话遥控 | Mounted on Remote Control anchor; clients covered are Remote Control, IDE and SDK. |
| MemoryFile | 归类为 | CLAUDE.md and rules files sent only once after EnterWorktree or resume under .claude/worktrees | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE.md and rules files sent only once after EnterWorktree or resume under .claude/worktrees | 集成 | EnterWorktree 进入 Git Worktree 工具 | Mounted on EnterWorktree tool anchor; applies to moving into and resuming a .claude/worktrees worktree. |
| Session | 归类为 | Tool calls that never ran after a declined permission prompt are not counted as done in claude.ai summary | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool calls that never ran after a declined permission prompt are not counted as done in claude.ai summary | 受边界约束 | 本地 transcript 会话记录 | Mounted on transcript anchor; distinguishes declined and unexecuted calls from completed tool results. |
| Tool | 归类为 | Bash edit diff no longer shows an unchanged symlink as edited after reading through it | 类到实例的层级归类关系，供按类查询其全部实例 |
| Bash edit diff no longer shows an unchanged symlink as edited after reading through it | 集成 | Glob 文件模式匹配工具 | Mounted on file-search/tool filesystem anchor as a Bash diff regression boundary. |
| Session | 归类为 | /stats lag and transcript-keyboard freeze fixed for transcripts holding many damaged lines | 类到实例的层级归类关系，供按类查询其全部实例 |
| /stats lag and transcript-keyboard freeze fixed for transcripts holding many damaged lines | 受边界约束 | 本地 transcript 会话记录 | Mounted on transcript anchor; covers resume, /stats reading and large diagnostic output as public performance conditions. |
| ModelService | 归类为 | Family name in --fallback-model retained when availableModels allows only an older version | 类到实例的层级归类关系，供按类查询其全部实例 |
| Family name in --fallback-model retained when availableModels allows only an older version | 集成 | Unavailable requested model falls back to an older available model; auto mode accepts only accepted models | Mounted on existing unavailable-model fallback rule anchor. |
| Session | 归类为 | Cloud session failing when gateway refused default model and non-enforced availableModels named neither it nor an older model | 类到实例的层级归类关系，供按类查询其全部实例 |
| Cloud session failing when gateway refused default model and non-enforced availableModels named neither it nor an older model | 依赖 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Mounted on third-party provider capability anchor as a cloud model refusal regression. |
| ModelService | 归类为 | Enforced older-model list on Agent Platform and Foundry steps down to next listed family model when first is refused | 类到实例的层级归类关系，供按类查询其全部实例 |
| Enforced older-model list on Agent Platform and Foundry steps down to next listed family model when first is refused | 集成 | Google Cloud Agent Platform (formerly Vertex AI): GCP-native deployment with GCP credentials, GCP Billing and Cloud Audit Logs | Mounted on GCP Agent Platform deployment anchor; behavior also applies to Foundry per changelog wording. |
| ModelService | 归类为 | Bedrock and Vertex startup model upgrade offer no longer names a model omitted by the availableModels list | 类到实例的层级归类关系，供按类查询其全部实例 |
| Bedrock and Vertex startup model upgrade offer no longer names a model omitted by the availableModels list | 受边界约束 | Mantle 上游提供商（Amazon Bedrock Mantle 端点） | Mounted on provider/Mantle anchor; Bedrock and Vertex offer availability is governed by availableModels. |
| ModelService | 归类为 | Bedrock sub-agents use the model's own profile outside the parent region when account lists no parent-region profile | 类到实例的层级归类关系，供按类查询其全部实例 |
| Bedrock sub-agents use the model's own profile outside the parent region when account lists no parent-region profile | 依赖 | Mantle 上游提供商（Amazon Bedrock Mantle 端点） | Mounted on Bedrock provider anchor; applies to sub-agent model profile region selection. |
| ModelService | 归类为 | Foundry session uses newest allowed version under built-in or mapped name when admin list blocks the version sonnet, opus or haiku points to | 类到实例的层级归类关系，供按类查询其全部实例 |
| Foundry session uses newest allowed version under built-in or mapped name when admin list blocks the version sonnet, opus or haiku points to | 受边界约束 | Microsoft Foundry: Azure-native deployment with Microsoft Entra ID, Azure Cost Management, RBAC and Azure Monitor | Mounted on Microsoft Foundry deployment anchor; aliases covered are sonnet, opus and haiku. |
| ModelService | 归类为 | Bedrock Mantle sonnet alias resolves to Sonnet 5, not Haiku 4.5; account without Sonnet 5 gets an explicit enablement error | 类到实例的层级归类关系，供按类查询其全部实例 |
| Bedrock Mantle sonnet alias resolves to Sonnet 5, not Haiku 4.5; account without Sonnet 5 gets an explicit enablement error | 集成 | Mantle 上游提供商（Amazon Bedrock Mantle 端点） | Mounted on Mantle provider anchor; alias mapping and error condition are official changelog facts. |
| Session | 归类为 | Windows company PC startup exiting with no output stability fix | 类到实例的层级归类关系，供按类查询其全部实例 |
| Windows company PC startup exiting with no output stability fix | 集成 | Claude Code CLI | Mounted on CLI product anchor as a Windows startup stability boundary. |
| Tool | 归类为 | /install-github-app no longer ticks a workflow again after going back with Esc | 类到实例的层级归类关系，供按类查询其全部实例 |
| /install-github-app no longer ticks a workflow again after going back with Esc | 集成 | Skill / Plugin 检索与执行 | Mounted on existing command/tool capability anchor for the install-github-app wizard. |
| Capability | 归类为 | Broken or interrupted non-streaming retry no longer surfaces raw JSON Parse error or aborted-operation API text | 类到实例的层级归类关系，供按类查询其全部实例 |
| Broken or interrupted non-streaming retry no longer surfaces raw JSON Parse error or aborted-operation API text | 受边界约束 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Mounted on provider capability anchor as a non-streaming retry error boundary. |
| PermissionBoundary | 归类为 | Esc means computer-use stop instead of reaching an allowed app popup when Claude Code or allowed app window is front on macOS | 类到实例的层级归类关系，供按类查询其全部实例 |
| Esc means computer-use stop instead of reaching an allowed app popup when Claude Code or allowed app window is front on macOS | 受边界约束 | Computer use Screen Recording permission prompt restart and chat resume | Mounted on existing macOS computer-use permission boundary anchor. |
| SecurityBoundary | 归类为 | Helper command such as an API key helper running past its time limit no longer causes a rare hang | 类到实例的层级归类关系，供按类查询其全部实例 |
| Helper command such as an API key helper running past its time limit no longer causes a rare hang | 受边界约束 | claude auth login 登录命令（--email/--sso/--console） | Mounted on auth login CLI anchor; helper examples are public changelog wording only. |
| HookEvent | 归类为 | PromptHint hook hint omits selected-text hint when fullscreen footer has a right-hand label | 类到实例的层级归类关系，供按类查询其全部实例 |
| PromptHint hook hint omits selected-text hint when fullscreen footer has a right-hand label | 集成 | Hooks 生命周期钩子 | Mounted on Hooks lifecycle anchor as a PromptHint input-shape boundary. |
| HookEvent | 归类为 | PreToolUse hook ask reason now shown on terminal Read, Grep, Glob, Edit and Write permission prompts | 类到实例的层级归类关系，供按类查询其全部实例 |
| PreToolUse hook ask reason now shown on terminal Read, Grep, Glob, Edit and Write permission prompts | 暴露能力 | Hook 事件节奏：每次工具调用级（PreToolUse / PostToolUse） | Mounted on tool-call hook cadence; exposed reason appears in terminal file-tool permission prompts. |
| Plugin | 归类为 | temp_* folders no longer pile up in ~/.claude/plugins/cache after a downloaded plugin cannot be copied into place | 类到实例的层级归类关系，供按类查询其全部实例 |
| temp_* folders no longer pile up in ~/.claude/plugins/cache after a downloaded plugin cannot be copied into place | 依赖 | Windows plugin marketplace file-lock retry | Mounted on existing plugin marketplace Windows file-lock improvement anchor. |
| Capability | 归类为 | --effort ignored at interactive session start with --environment when CLAUDE_CODE_EFFORT_LEVEL already sets the same level | 类到实例的层级归类关系，供按类查询其全部实例 |
| --effort ignored at interactive session start with --environment when CLAUDE_CODE_EFFORT_LEVEL already sets the same level | 依赖 | Model switch preserves previous model saved effort when new model has none | Mounted on existing effort-preservation entry; covers interactive --environment startup only. |
| AgentSDK | 归类为 | SessionStore.append required method: ordered transcript-entry batch write | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore.append required method: ordered transcript-entry batch write | 集成 | SessionStore external transcript adapter interface | Mounted on the external SessionStore adapter anchor; append is one of the two required interface methods. |
| AgentSDK | 归类为 | SessionStore.load required method: read transcript entries back for resume | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore.load required method: read transcript entries back for resume | 集成 | SessionStore external transcript adapter interface | Mounted on the external SessionStore adapter anchor; load is the companion required method to append. |
| AgentSDK | 归类为 | SessionStore conformance suite skips optional-method tests when an adapter omits them | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore conformance suite skips optional-method tests when an adapter omits them | 受边界约束 | SessionStore adapter conformance suite checks append, load and optional method contract | Hangs on the existing conformance-suite anchor; optional omission is allowed and exercised by skipping its contract tests. |
| AgentSDK | 归类为 | Structured output outputFormat / output_format option: json_schema type and schema object | 类到实例的层级归类关系，供按类查询其全部实例 |
| Structured output outputFormat / output_format option: json_schema type and schema object | 集成 | Structured output JSON Schema, Zod and Pydantic schema boundary | Mounted on the existing schema-runtime anchor; records the language-specific option names and option object fields. |
| Tool | 归类为 | StructuredOutput tool call: injected schema-returning tool call and paired tool_result block | 类到实例的层级归类关系，供按类查询其全部实例 |
| StructuredOutput tool call: injected schema-returning tool call and paired tool_result block | 集成 | Structured output validation re-prompts and returns error after retry limit | Hangs on the existing validation retry/error anchor; records the injected tool call and paired result block boundary. |
| SecurityBoundary | 归类为 | JSON Schema format keyword accepted as annotation and not enforced by the SDK validator | 类到实例的层级归类关系，供按类查询其全部实例 |
| JSON Schema format keyword accepted as annotation and not enforced by the SDK validator | 受边界约束 | Structured output draft-07 schema validation and Zod/Pydantic typed parse | Mounted on the draft-07 typed parse anchor; distinguishes supported schema constraints from non-enforced format annotations. |
| Capability | 归类为 | Todo creation conditions: multi-step work, provided lists, longer operations and explicit organization requests | 类到实例的层级归类关系，供按类查询其全部实例 |
| Todo creation conditions: multi-step work, provided lists, longer operations and explicit organization requests | 暴露能力 | Todo lifecycle states and structured progress-change observation | Hangs on the lifecycle/progress anchor; creation conditions complement the existing pending, in_progress, completed and deleted status records. |
| Tool | 归类为 | Todo activeForm: optional in-progress display label carried by task tracker state | 类到实例的层级归类关系，供按类查询其全部实例 |
| Todo activeForm: optional in-progress display label carried by task tracker state | 集成 | TaskUpdate 任务状态更新工具 | Mounted on TaskUpdate anchor; activeForm is a display label rather than a separate lifecycle status. |
| AgentSDK | 归类为 | Task notification message: SDKTaskNotificationMessage / TaskNotificationMessage task-system stream type | 类到实例的层级归类关系，供按类查询其全部实例 |
| Task notification message: SDKTaskNotificationMessage / TaskNotificationMessage task-system stream type | 集成 | TaskCreate 任务清单创建工具 | Hangs on TaskCreate anchor as the companion notification message type for task-tracking streams. |
| Capability | 归类为 | Tool search applies to every registered tool, including remote MCP servers and custom SDK MCP servers | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool search applies to every registered tool, including remote MCP servers and custom SDK MCP servers | 集成 | Tool Search 工具目录上下文预算与按需加载 | Mounted on the catalog context-budget anchor; records remote MCP and custom SDK MCP inclusion in the registered-tool set. |
| SecurityBoundary | 归类为 | Tool search catalog maximum: 10,000 tools; default search returns up to five relevant results | 类到实例的层级归类关系，供按类查询其全部实例 |
| Tool search catalog maximum: 10,000 tools; default search returns up to five relevant results | 受边界约束 | Tool search defaults on except unsupported models; Agent Platform generation and beta-header limits override ENABLE_TOOL_SEARCH | Hangs on the model-support/defaults anchor; complements the existing platform and beta-header availability boundary. |
| Session | 归类为 | Worktree name reuse: existing named worktree opens instead of a fresh clone | 类到实例的层级归类关系，供按类查询其全部实例 |
| Worktree name reuse: existing named worktree opens instead of a fresh clone | 集成 | Common workflow: run parallel sessions with worktrees prompt recipe | Mounted on the parallel worktree recipe anchor; distinguishes opening an existing named worktree from creating a new branch checkout. |
| CIIntegration | 归类为 | Worktree from PR/MR: issue number, GitHub PR URL or GitLab MR URL selects fetched head commit | 类到实例的层级归类关系，供按类查询其全部实例 |
| Worktree from PR/MR: issue number, GitHub PR URL or GitLab MR URL selects fetched head commit | 集成 | Common workflow: run parallel sessions with worktrees prompt recipe | Hangs on the worktree parallel workflow anchor; covers PR/MR source selection rather than code-review subagent behavior. |
| Tool | 归类为 | Custom MCP server tools array: multiple registered tools, per-tool allowlist or server wildcard | 类到实例的层级归类关系，供按类查询其全部实例 |
| Custom MCP server tools array: multiple registered tools, per-tool allowlist or server wildcard | 集成 | Custom tool definition: name, description, input schema and validated handler | Mounted on the custom-tool definition anchor; complements the existing single definition, annotation and error boundary records. |
| Capability | 归类为 | Settings env variable removal: running session retains value; unset applies only at next launch | 类到实例的层级归类关系，供按类查询其全部实例 |
| Settings env variable removal: running session retains value; unset applies only at next launch | 受边界约束 | Settings-file env block: shell versus settings precedence, in-place running-session application and startup-only exceptions | Hangs on the settings-file env application anchor; records deletion/removal lifecycle separately from shell-versus-file precedence. |
| RepositoryArtifact | 归类为 | SessionStore reference adapters live in TypeScript and Python SDK examples/session-stores directories | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore reference adapters live in TypeScript and Python SDK examples/session-stores directories | 捆绑 | SessionStore external transcript adapter interface | Mounted on the external SessionStore adapter anchor; complements the existing object-store, key-value, relational/document and in-memory adapter model entries. |
| SecurityBoundary | 归类为 | Agent Teams one-team-per-session boundary: no extra named teams and no cross-session sharing | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent Teams one-team-per-session boundary: no extra named teams and no cross-session sharing | 受边界约束 | Teammate 独立队友会话 | Team session-scope boundary hangs on the existing teammate anchor. |
| SecurityBoundary | 归类为 | Agent Teams no nested teammates: only the lead manages teammates and teammates cannot spawn teammates | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent Teams no nested teammates: only the lead manages teammates and teammates cannot spawn teammates | 受边界约束 | Team lead 团队主会话（协调者） | Nested-team prohibition hangs on the existing lead anchor. |
| SecurityBoundary | 归类为 | Agent Teams fixed lead: main session remains lead for its lifetime; no teammate promotion or leadership transfer | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent Teams fixed lead: main session remains lead for its lifetime; no teammate promotion or leadership transfer | 受边界约束 | Team lead 团队主会话（协调者） | Fixed-lead boundary hangs on the existing lead anchor. |
| SecurityBoundary | 归类为 | In-process teammate subagents run in foreground: teammate background work cannot outlive the lead process | 类到实例的层级归类关系，供按类查询其全部实例 |
| In-process teammate subagents run in foreground: teammate background work cannot outlive the lead process | 受边界约束 | Agent Teams in-process teammate resumption limitation（进程内队友不可随 /resume 或 /rewind 恢复） | Subagent foreground boundary hangs on the existing in-process teammate limitation anchor. |
| SecurityBoundary | 归类为 | Claude Action OIDC federation requires workflow id-token: write permission | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Action OIDC federation requires workflow id-token: write permission | 受边界约束 | anthropics/claude-code-action | OIDC token permission hangs on the existing Claude Code Action anchor. |
| CIIntegration | 归类为 | Claude Action organization rollout: organization-level GitHub App, shared Actions secret and reusable or per-repo workflow | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Action organization rollout: organization-level GitHub App, shared Actions secret and reusable or per-repo workflow | 集成 | anthropics/claude-code-action | Organization rollout configuration hangs on the existing Action integration anchor. |
| SecurityBoundary | 归类为 | Scheduled Action workflow runs from the default branch; public schedules stop after 60 days without repository activity | 类到实例的层级归类关系，供按类查询其全部实例 |
| Scheduled Action workflow runs from the default branch; public schedules stop after 60 days without repository activity | 受边界约束 | GitHub Action 自动化模式 | Schedule branch and activity boundary hangs on the existing Action automation anchor. |
| Capability | 归类为 | Action prompt can invoke a repository skill or namespaced plugin skill after checkout and plugin install | 类到实例的层级归类关系，供按类查询其全部实例 |
| Action prompt can invoke a repository skill or namespaced plugin skill after checkout and plugin install | 暴露能力 | Action 常用输入参数集 | Skill prompt invocation hangs on the existing Action input-parameter anchor. |
| Session | 归类为 | Checkpoint rewind double-Esc rule: empty prompt opens menu; text double-Esc clears and keeps input history | 类到实例的层级归类关系，供按类查询其全部实例 |
| Checkpoint rewind double-Esc rule: empty prompt opens menu; text double-Esc clears and keeps input history | 集成 | /rewind 菜单操作：还原代码/对话/单向/总结 | Rewind keyboard boundary hangs on the existing rewind action anchor. |
| Session | 归类为 | Rewound messages can return before the next prompt; restore conversation again or send a prompt before exiting | 类到实例的层级归类关系，供按类查询其全部实例 |
| Rewound messages can return before the next prompt; restore conversation again or send a prompt before exiting | 集成 | 检查点随会话持久化，恢复后仍可 /rewind | Returned-message boundary hangs on the existing persistent checkpoint anchor. |
| Session | 归类为 | Rewind after /clear exposes a previous-session resume entry until exit or another session resumes | 类到实例的层级归类关系，供按类查询其全部实例 |
| Rewind after /clear exposes a previous-session resume entry until exit or another session resumes | 集成 | 检查点回溯 Checkpointing | Cleared-session rewind entry hangs on the existing checkpoint session anchor. |
| Session | 归类为 | Checkpoint summary guidance: summary does not change files; original messages remain in transcript and optional context can guide focus | 类到实例的层级归类关系，供按类查询其全部实例 |
| Checkpoint summary guidance: summary does not change files; original messages remain in transcript and optional context can guide focus | 集成 | /rewind 菜单操作：还原代码/对话/单向/总结 | Summary preservation boundary hangs on the existing rewind action anchor. |
| `spinnerVerbs`: customize turn-progress spinner verbs and append/replace mode | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | Spinner wording follows the existing settings precedence stack. |
| `spinnerVerbs`: customize turn-progress spinner verbs and append/replace mode | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | Managed-settings source remains distinct from the spinner verb configuration. |
| NotebookEdit refuses changing an attachment-bearing cell to a code cell | 受边界约束 | NotebookEdit Jupyter 单元格编辑工具 | The refusal boundary hangs on the existing NotebookEdit tool anchor. |
| NotebookEdit refuses changing an attachment-bearing cell to a code cell | 受边界约束 | NotebookEdit 拒绝把附件单元格改为代码 | Cell attachment refusal is grouped with the existing NotebookEdit attachment boundary. |
| Artifact deck/design retains migrated design-system README file load list | 集成 | Artifact 制品发布工具 | Design-system file retention hangs on the existing Artifact tool anchor. |
| Artifact deck/design retains migrated design-system README file load list | 依赖 | Artifact 幻灯片与设计遗漏组织设计系统修复 | The retained design-system list is grouped with the existing Artifact design-system boundary entry. |
| VS Code spinnerVerbs loaded from user and managed settings | 集成 | `spinnerVerbs`: customize turn-progress spinner verbs and append/replace mode | The VS Code fix applies to the existing spinnerVerbs configuration anchor. |
| VS Code spinnerVerbs loaded from user and managed settings | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | Managed settings source is preserved as the existing managed settings anchor. |
| Command skill chaining: up to six skills in one message | 依赖 | 可复用技能工作流 | Skill chaining hangs on the existing reusable skill workflow anchor. |
| Command while Claude responds: queue versus immediate command handling | 集成 | 脚本结构化会话接口（JSON / transcript 路径 / 事件流） | Command queue timing hangs on the existing session interaction anchor. |
| Artifact republished to the same URL; another session needs URL or /artifacts attachment | 集成 | Artifact published as a private interactive web page rather than terminal text | Same-URL republish hangs on the existing private artifact page anchor. |
| Artifact gallery and /artifacts owner-plus-shared session picker | 暴露能力 | Artifact 制品发布工具 | Gallery and picker actions hang on the existing artifact tool anchor. |
| Artifact viewer versus editor role; stale-copy republish refusal and newer-version merge | 受边界约束 | Artifact published as a private interactive web page rather than terminal text | Viewer/editor sharing boundary hangs on the existing artifact page anchor. |
| CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS=0 disables one-step publish edits | 受边界约束 | Artifact 制品发布工具 | Publish-edit environment gate hangs on the existing artifact tool anchor. |
| Artifact direct-view anchor link for tabs or sections | 暴露能力 | Artifact 制品发布工具 | Direct-view anchor capability hangs on the existing artifact tool anchor. |
| Enterprise Artifact activity audit via Compliance API Activity Feed | 受边界约束 | Artifact 制品发布工具 | Audit boundary hangs on the existing artifact tool anchor. |
| Artifact viewer sandboxed claudeusercontent.com origin allowlist boundary | 受边界约束 | Artifact published as a private interactive web page rather than terminal text | Viewer origin allowlist boundary hangs on the existing artifact page anchor. |
| SessionStore method contract: append and load required; four methods optional | 实现 | SessionStore.append required method: ordered transcript-entry batch write | Method contract anchors the existing required append method. |
| SessionStore method contract: append and load required; four methods optional | 实现 | SessionStore.listSessions optional project-session listing method | Optional method grouping anchors the existing listSessions anchor. |
| Fresh-session dual-write durability: local transcript outlives run; store receives mirror copy | 依赖 | SessionStore local-first dual-write: external store mirrors local transcript | Durability copy rule hangs on the existing dual-write anchor. |
| Custom tool availability versus approval permission: tools, allowedTools and disallowedTools layers | 集成 | Agent SDK custom tool annotations and per-tool approval/access policy | Availability/permission layers hang on the existing custom-tool access-policy anchor. |
| TypeScript custom-tool permission_policy: always_ask reaches callback; always_deny blocks tool | 受边界约束 | SDK in-process MCP server wraps custom tools inside the host application | Per-tool policy hangs on the existing in-process custom MCP server anchor. |
| Streamed subagent and forked-skill messages carry parent_tool_use_id for run ownership | 集成 | SDK agent loop message types（System/Assistant/User/Stream/Result） | Stream subagent messages join the documented SDK agent-loop message types. |
| Streamed subagent and forked-skill messages carry parent_tool_use_id for run ownership | 委派 | --forward-subagent-text 子代理文本与思考块转发 | Forwarding control applies to subagent/skill message output already carried by parent_tool_use_id. |
| system/api_retry retry event exposes attempt, max_retries, delay and reason for a retryable API failure | 集成 | SDK 实时流式响应接口 | Retry event is part of the SDK stream response surface observed by a headless consumer. |
| Custom-tool image block: inline base64 bytes, required mimeType, no URL field; non-supported formats save to disk | 集成 | Tool result content array accepts text, image, audio, resource and resource_link blocks | Image block is one block kind inside the documented tool-result content array. |
| Custom-tool image block: inline base64 bytes, required mimeType, no URL field; non-supported formats save to disk | 受边界约束 | Custom tool error: caught isError result versus uncaught raw exception continuation | Result block formatting remains separate from the documented handler error continuation boundary. |
| Artifact comment auto-reply follows permission mode: auto-reply, waiting approval, or plan-mode pause | 受边界约束 | Artifact comment threads: activated threads, reply and public-link boundary | Auto-reply behavior is mounted on the existing activated-thread and public-link comment boundary. |
| TypeScript SDK session methods accepting sessionStore route to the external adapter when supplied | 集成 | SessionStore external transcript adapter interface | SDK methods route to the external adapter through the documented sessionStore option. |
| TypeScript SDK session methods accepting sessionStore route to the external adapter when supplied | 依赖 | Subagent transcripts mirrored under subagents/agent-<id> subpath | Adapter-facing main-session methods coexist with the documented subagent transcript subpath boundary. |
| Agent-created git worktree lock protects the first run; sweep releases process-exited locks but never manual locks | 受边界约束 | EnterWorktree 进入 Git Worktree 工具 | Lock lifecycle constrains worktree creation, sweep and cleanup for agent-owned worktrees. |
| Non-interactive -p session binds an inbox socket; held messages keep the dialogExpiry deadline and bare mode has no socket | 受边界约束 | crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | Non-interactive socket and expiry rules extend the accept/hold/refuse inbound control boundary. |
| Non-interactive -p session binds an inbox socket; held messages keep the dialogExpiry deadline and bare mode has no socket | 集成 | Cross-session inbox socket: per-session Unix socket/named pipe, status variable and own-child verification boundary | The non-interactive session reuses the documented inbox socket transport boundary. |
| Custom-tool resource block: URI-identified inline text or blob content | 集成 | Tool result content array accepts text, image, audio, resource and resource_link blocks | Resource block joins the documented tool-result content array block kinds. |
| Custom-tool structuredContent: optional JSON raw values separate from content array | 集成 | Custom tool definition: name, description, input schema and validated handler | StructuredContent belongs to a custom-tool handler result returned by the defined tool. |
| Custom-tool structuredContent: optional JSON raw values separate from content array | 受边界约束 | Custom tool error: caught isError result versus uncaught raw exception continuation | Python handler return forwarding boundary applies alongside structured content availability. |
| SessionStore conformance factory must provide fresh empty storage per contract | 集成 | SessionStore adapter conformance suite checks append, load and optional method contract | Fresh-store factory requirement extends the documented SessionStore conformance suite contract. |
| Structured-output failure subtype and is_error/absent structured_output result checks | 集成 | Structured output validation re-prompts and returns error after retry limit | Result subtype and absent-output checks extend the structured-output retry failure boundary. |
| TaskCreate/TaskUpdate stream monitoring: raw tool_use blocks and defensive field repair | 集成 | Todo lifecycle states and structured progress-change observation | Stream create/update observation is a monitoring view over the documented todo lifecycle. |
| TaskCreate/TaskUpdate stream monitoring: raw tool_use blocks and defensive field repair | 依赖 | TaskCreate assigned ID arrives in paired tool_use_result; tracker correlates by tool_use_id | Tracker correlation still relies on the paired tool_use_result task ID captured separately from streamed TaskCreate input. |
| Supervisor process hosts each background session as its own Claude Code process | 集成 | 从 Shell 派发代理会话（Dispatch from shell） | Supervisor process model anchored to existing shell dispatch entry. |
| Supervisor roster, daemon log, session state.json, scratch tmp directory and CLAUDE_JOB_DIR storage boundary | 集成 | claude daemon status 监督进程状态诊断 | State storage layout anchored to existing daemon status diagnostic entry. |
| Dispatch prompt prefixes select subagent, repository, command, shell job or existing PR row | 集成 | 从 Shell 派发代理会话（Dispatch from shell） | Dispatch prefix grammar anchored to existing shell dispatch entry. |
| Repository, registered worktree, existing-session and grouped-row target directory selection | 集成 | 从 Shell 派发代理会话（Dispatch from shell） | Target directory selection anchored to existing shell dispatch entry. |
| Background work carryover, relaunch-only dynamic workflow and stopping monitor boundary | 集成 | Agent view 附着到会话（Attach to a session） | Background work carryover boundary anchored to existing attach-session entry. |
| MCP, settings, setting sources, add-dir, plugin dir, fallback model and session-added directories carried into background | 受边界约束 | 从 Shell 派发代理会话（Dispatch from shell） | Carried launch-flag boundary anchored to existing shell dispatch entry. |
| Agent-view dispatch defaults for permission mode, model, effort, agent, restricted and skip-permissions flags | 集成 | claude agents 代理视图（后台会话监控与派发） | Dispatch default flag boundary anchored to existing agents-view CLI entry. |
| claude agents --json session array: state, busy/waiting/idle status, waitingFor, pid and sessionId fields | 集成 | claude agents 代理视图（后台会话监控与派发） | JSON session-state array anchored to existing agents-view CLI entry. |
| Supervisor reconnect within about one minute after stop, restart after auto-update, and restart stalled or exited session processes | 集成 | claude daemon status 监督进程状态诊断 | Supervisor reconnect and restart boundary anchored to existing daemon status entry. |
| Custom tool structuredContent optional JSON object separate from content array; Python @tool forwards only content and is_error | 集成 | Custom tool definition: name, description, input schema and validated handler | structuredContent result field anchored to existing custom-tool definition entry. |
| prompt.change Mod hook fires when prompt text changes without a typed edit | 集成 | Mod event matcher filter narrows on() hook event handling | prompt.change Mod hook anchored to existing Mod matcher-filter entry. |
| Capability | 归类为 | /goal evaluator: session-configured provider, small fast model and tool-free verdict | 类到实例的层级归类关系，供按类查询其全部实例 |
| /goal evaluator: session-configured provider, small fast model and tool-free verdict | 依赖 | /goal 目标条件检查（独立模型逐轮校验完成条件） | Evaluator model boundary hangs on the existing goal condition anchor. |
| Capability | 归类为 | ANTHROPIC_DEFAULT_HAIKU_MODEL also resolves haiku alias, title generation and other small-model tasks | 类到实例的层级归类关系，供按类查询其全部实例 |
| ANTHROPIC_DEFAULT_HAIKU_MODEL also resolves haiku alias, title generation and other small-model tasks | 依赖 | /goal evaluator verdicts: not yet met, met, impossible | Global small-model variable boundary hangs on the existing goal verdict anchor. |
| Capability | 归类为 | Telemetry service name and resource attributes filter multiple agents or SDK-backed services in one collector | 类到实例的层级归类关系，供按类查询其全部实例 |
| Telemetry service name and resource attributes filter multiple agents or SDK-backed services in one collector | 集成 | OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES tag every emitted span, metric and event | Multi-agent telemetry filtering hangs on the existing resource-attribute anchor. |
| IntegrationArtifact | 归类为 | Agent traces expose interaction, request, tool and hook spans for reading an agent run | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent traces expose interaction, request, tool and hook spans for reading an agent run | 暴露能力 | Enhanced telemetry exposes interaction, llm_request, tool and hook agent-loop spans | Trace-reading surface hangs on the existing enhanced agent-loop span anchor. |
| AgentSDK | 归类为 | system/init plugins array and plugin_errors array record loaded plugins versus load failures | 类到实例的层级归类关系，供按类查询其全部实例 |
| system/init plugins array and plugin_errors array record loaded plugins versus load failures | 集成 | Streamed subagent and forked-skill messages carry parent_tool_use_id for run ownership | Init plugin/error fields hang on the existing headless stream-event anchor. |
| AgentSDK | 归类为 | system/plugin_install stream event reports started, installed, failed and completed marketplace install states | 类到实例的层级归类关系，供按类查询其全部实例 |
| system/plugin_install stream event reports started, installed, failed and completed marketplace install states | 集成 | system/api_retry retry event exposes attempt, max_retries, delay and reason for a retryable API failure | Plugin install event states hang on the existing headless system-event anchor. |
| Skill | 归类为 | Non-interactive stdin pipe feeds diff or log to claude -p; wrapper script acts as project linter or reviewer | 类到实例的层级归类关系，供按类查询其全部实例 |
| Non-interactive stdin pipe feeds diff or log to claude -p; wrapper script acts as project linter or reviewer | 集成 | 工作流：管道输入与非交互批处理 | Scripted reviewer pattern hangs on the existing non-interactive pipe workflow anchor. |
| AgentSDK | 归类为 | system/init reports model, tools, MCP servers and loaded plugins; install or hook events may precede it | 类到实例的层级归类关系，供按类查询其全部实例 |
| system/init reports model, tools, MCP servers and loaded plugins; install or hook events may precede it | 暴露能力 | Streamed subagent and forked-skill messages carry parent_tool_use_id for run ownership | Init metadata and startup-event precedence hang on the existing headless stream anchor. |
| PluginSkill | 归类为 | Per-directory skills under .claude/skills scope a package or subsystem and load on demand | 类到实例的层级归类关系，供按类查询其全部实例 |
| Per-directory skills under .claude/skills scope a package or subsystem and load on demand | 集成 | Skill + Subagent composition: reusable skill spawns isolated parallel workers | Per-directory skill layout hangs on the existing skill composition anchor. |
| PluginSkill | 归类为 | Skill discovery reads name and description; only the chosen skill's full content enters context | 类到实例的层级归类关系，供按类查询其全部实例 |
| Skill discovery reads name and description; only the chosen skill's full content enters context | 依赖 | Skill + MCP composition: MCP connection supplied, skill documents usage patterns | Discovery-on-demand loading boundary hangs on the existing skill/MCP composition anchor. |
| PermissionBoundary | 归类为 | Skill scope follows launch directory: subdirectory, ancestors to root, user and enterprise levels | 类到实例的层级归类关系，供按类查询其全部实例 |
| Skill scope follows launch directory: subdirectory, ancestors to root, user and enterprise levels | 受边界约束 | Skill + Subagent composition: reusable skill spawns isolated parallel workers | Skill filesystem scope hangs on the existing skill composition anchor as a boundary. |
| PermissionBoundary | 归类为 | skipAutoPermissionPrompt: skip the one-time auto-mode explanatory notice | 类到实例的层级归类关系，供按类查询其全部实例 |
| skipAutoPermissionPrompt: skip the one-time auto-mode explanatory notice | 受边界约束 | 网络路径读取的独立权限检查与凭证外发边界 | Auto-mode notice suppression hangs on the existing permission boundary anchor. |
| SecurityBoundary | 归类为 | sandbox.filesystem.allowManagedReadPathsOnly: honor managed allowRead entries only | 类到实例的层级归类关系，供按类查询其全部实例 |
| sandbox.filesystem.allowManagedReadPathsOnly: honor managed allowRead entries only | 受边界约束 | Sandbox filesystem isolation: write/read paths and per-user temp directory | Managed read-path lock hangs on the existing filesystem isolation anchor. |
| SecurityBoundary | 归类为 | sandbox.credentials.files: deny or mask credential files for sandboxed commands | 类到实例的层级归类关系，供按类查询其全部实例 |
| sandbox.credentials.files: deny or mask credential files for sandboxed commands | 受边界约束 | Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | Credential-file protection entries hang on the existing credential masking anchor. |
| SecurityBoundary | 归类为 | sandbox.credentials.envVars: remove or mask credential environment variables | 类到实例的层级归类关系，供按类查询其全部实例 |
| sandbox.credentials.envVars: remove or mask credential environment variables | 受边界约束 | Sandbox credential masking: sentinel placeholder, TLS termination, inject hosts and trusted settings scope | Credential-variable protection entries hang on the existing credential masking anchor. |
| SecurityBoundary | 归类为 | sandbox.network.allowUnixSockets: listed macOS Unix socket paths for sandboxed commands | 类到实例的层级归类关系，供按类查询其全部实例 |
| sandbox.network.allowUnixSockets: listed macOS Unix socket paths for sandboxed commands | 受边界约束 | Sandbox network isolation: local proxy, domain allow/deny, non-TCP and proxy-ignore boundaries | Per-path socket allowlist hangs on the existing network isolation anchor. |
| IntegrationArtifact | 归类为 | sandbox.ripgrep: choose an alternate ripgrep binary and prepended arguments | 类到实例的层级归类关系，供按类查询其全部实例 |
| sandbox.ripgrep: choose an alternate ripgrep binary and prepended arguments | 依赖 | Linux/WSL2 sandbox dependencies: bubblewrap filesystem isolation, socat proxy relay, optional seccomp filter | Alternate ripgrep runtime dependency hangs on the existing sandbox dependency artifact. |
| Capability | 归类为 | bashOutputMaxChars: inline Bash/PowerShell output character limit before file fallback | 类到实例的层级归类关系，供按类查询其全部实例 |
| bashOutputMaxChars: inline Bash/PowerShell output character limit before file fallback | 依赖 | Bash/PowerShell 输出流式落盘与读回限额 | Inline output size setting hangs on the existing Bash output limit capability anchor. |
| Capability | 归类为 | API_TIMEOUT_MS：单次 API 请求响应头等待上限 | 类到实例的层级归类关系，供按类查询其全部实例 |
| API_TIMEOUT_MS：单次 API 请求响应头等待上限 | 集成 | 环境变量与设置键配对覆盖 | API timeout variable pairs with settings/configuration precedence and request lifecycle. |
| SecurityBoundary | 归类为 | API_FORCE_IDLE_TIMEOUT：流式响应空闲体超时覆盖 | 类到实例的层级归类关系，供按类查询其全部实例 |
| API_FORCE_IDLE_TIMEOUT：流式响应空闲体超时覆盖 | 受边界约束 | 权限与沙箱边界 | Streaming idle timeout boundary remains a runtime safety/availability constraint. |
| Capability | 归类为 | CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING：关闭文件检查点 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING：关闭文件检查点 | 集成 | 检查点回溯 Checkpointing | Disable-file-checkpoint variable attaches to existing checkpoint session capability. |
| Capability | 归类为 | CLAUDE_CODE_PLUGIN_CACHE_DIR：插件根目录覆盖 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_PLUGIN_CACHE_DIR：插件根目录覆盖 | 集成 | 插件打包单元 | Plugin root directory override hangs on existing plugin packaging/load group. |
| Capability | 归类为 | CLAUDE_CODE_PLUGIN_DIRS：会话级插件目录加载 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_PLUGIN_DIRS：会话级插件目录加载 | 集成 | 插件打包单元 | Session plugin directory loading hangs on existing plugin load capability. |
| Capability | 归类为 | CLAUDE_CODE_PLUGIN_SEED_DIR：容器只读插件种子目录 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_PLUGIN_SEED_DIR：容器只读插件种子目录 | 集成 | 插件打包单元 | Container plugin seed directories hang on existing plugin distribution group. |
| SecurityBoundary | 归类为 | CLAUDE_CODE_PROCESS_WRAPPER：子进程企业启动器前缀 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_PROCESS_WRAPPER：子进程企业启动器前缀 | 受边界约束 | 权限与沙箱边界 | Process launcher inheritance and settings-scope limit is a process-launch configuration boundary. |
| SecurityBoundary | 归类为 | CLAUDE_CODE_TMPDIR：内部临时目录覆盖与沙箱短路径边界 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_TMPDIR：内部临时目录覆盖与沙箱短路径边界 | 受边界约束 | 权限与沙箱边界 | Internal temp override retains the sandbox short-path fallback boundary. |
| Capability | 归类为 | CLAUDE_CODE_WARN_DISK_FREE_GIB：工作目录文件系统剩余空间告警 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_WARN_DISK_FREE_GIB：工作目录文件系统剩余空间告警 | 集成 | 压缩、清理与上下文窗口管理 | Resource warning threshold attaches to existing session context/resource-management anchor. |
| Capability | 归类为 | CLAUDE_CODE_WARN_MEMORY_FREE_GIB：Linux/WSL 可用内存告警 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_WARN_MEMORY_FREE_GIB：Linux/WSL 可用内存告警 | 集成 | 压缩、清理与上下文窗口管理 | Memory warning threshold attaches to existing session resource-management anchor. |
| Capability | 归类为 | CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS：空闲压缩触发上下文阈值 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS：空闲压缩触发上下文阈值 | 集成 | 压缩、清理与上下文窗口管理 | Idle-compaction token threshold attaches to existing compaction anchor. |
| Capability | 归类为 | OTEL_RESOURCE_INCLUDE_HOST：主机名称与 ID 资源属性 | 类到实例的层级归类关系，供按类查询其全部实例 |
| OTEL_RESOURCE_INCLUDE_HOST：主机名称与 ID 资源属性 | 集成 | telemetry.resource_attributes 固定标签（网关/Desktop/登录会话） | Host resource attributes hang on existing OTel resource-attribute capability. |
| Capability | 归类为 | CLAUDE_CODE_DISABLE_WORKFLOWS：关闭动态工作流环境变量 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_DISABLE_WORKFLOWS：关闭动态工作流环境变量 | 集成 | 动态工作流关闭范围：个人 / 托管组织设置 | Workflow-disable variable hangs on existing workflow scope anchor. |
| Capability | 归类为 | CLAUDE_CODE_DISABLE_BUNDLED_SKILLS：关闭内置技能与工作流环境变量 | 类到实例的层级归类关系，供按类查询其全部实例 |
| CLAUDE_CODE_DISABLE_BUNDLED_SKILLS：关闭内置技能与工作流环境变量 | 集成 | disableBundledSkills 内置技能关闭设置 | Bundled-skills disable variable hangs on existing bundled-skills setting anchor. |
| PluginSkill | 归类为 | virtualText：Mod 提示框装饰文本且不进入草稿/提交提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| virtualText：Mod 提示框装饰文本且不进入草稿/提交提示 | 集成 | Mod：插件钩子模块（JS 函数，可绘制面板并新增命令） | virtualText decoration hangs on existing Mod hooks module group. |
| Capability | 归类为 | feedbackDrafts 设置：关闭 SendFeedback 反馈草稿 | 类到实例的层级归类关系，供按类查询其全部实例 |
| feedbackDrafts 设置：关闭 SendFeedback 反馈草稿 | 集成 | SendFeedback 反馈草稿工具 | feedbackDrafts toggle hangs on existing SendFeedback tool record. |
| Capability | 归类为 | SessionStore.delete optional method: main-key deletion cascades subkeys and summary | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore.delete optional method: main-key deletion cascades subkeys and summary | 集成 | SessionStore external transcript adapter interface | Optional adapter delete operation hangs on the existing SessionStore external adapter anchor. |
| Surface | 归类为 | deleteSession SDK operation routes to the optional SessionStore.delete adapter method | 类到实例的层级归类关系，供按类查询其全部实例 |
| deleteSession SDK operation routes to the optional SessionStore.delete adapter method | 委派 | SessionStore.delete optional method: main-key deletion cascades subkeys and summary | SDK deletion operation hangs on the optional adapter delete method. |
| Capability | 归类为 | foldSessionSummary helper derives main-session summary entries from append batches | 类到实例的层级归类关系，供按类查询其全部实例 |
| foldSessionSummary helper derives main-session summary entries from append batches | 依赖 | SessionStore.listSessionSummaries optional metadata listing method | Summary fold helper hangs on the existing session summary listing method. |
| Capability | 归类为 | Custom-tool resource block uri field identifies the referenced resource | 类到实例的层级归类关系，供按类查询其全部实例 |
| Custom-tool resource block uri field identifies the referenced resource | 集成 | Custom-tool resource block: URI-identified inline text or blob content | Resource URI field hangs on the existing custom-tool resource block anchor. |
| Capability | 归类为 | Custom-tool resource block text field carries inline plaintext resource content | 类到实例的层级归类关系，供按类查询其全部实例 |
| Custom-tool resource block text field carries inline plaintext resource content | 集成 | Custom-tool resource block uri field identifies the referenced resource | Inline resource text field hangs on the resource URI field record. |
| Capability | 归类为 | Custom-tool resource block blob field carries inline binary resource payload | 类到实例的层级归类关系，供按类查询其全部实例 |
| Custom-tool resource block blob field carries inline binary resource payload | 集成 | Custom-tool resource block uri field identifies the referenced resource | Inline resource blob field hangs on the resource URI field record. |
| Capability | 归类为 | Custom-tool resource block mimeType field declares the inline resource media type | 类到实例的层级归类关系，供按类查询其全部实例 |
| Custom-tool resource block mimeType field declares the inline resource media type | 集成 | Custom-tool resource block uri field identifies the referenced resource | Resource media-type field hangs on the resource URI field record. |
| Capability | 归类为 | Custom-tool resource_link result block associates a referenced resource with linked content | 类到实例的层级归类关系，供按类查询其全部实例 |
| Custom-tool resource_link result block associates a referenced resource with linked content | 集成 | Tool result content array accepts text, image, audio, resource and resource_link blocks | Resource-link block hangs on the existing tool-result content block type anchor. |
| Capability | 归类为 | ToolSearch defers SDK MCP tool full schemas; name list loads before schema on demand | 类到实例的层级归类关系，供按类查询其全部实例 |
| ToolSearch defers SDK MCP tool full schemas; name list loads before schema on demand | 集成 | ToolSearch 延迟工具检索加载工具 | Deferred custom-tool schema behavior hangs on the existing ToolSearch anchor. |
| Capability | 归类为 | outputStyle setting selects a built-in or custom output style by name | 类到实例的层级归类关系，供按类查询其全部实例 |
| outputStyle setting selects a built-in or custom output style by name | 集成 | Output style: session-wide role, tone and response format | Settings key hangs on the existing output-style role/tone/format capability. |
| Capability | 归类为 | showThinkingSummaries exposes full extended-thinking summaries when expanded | 类到实例的层级归类关系，供按类查询其全部实例 |
| showThinkingSummaries exposes full extended-thinking summaries when expanded | 集成 | alwaysThinkingEnabled: per-session extended-thinking on/off setting and model/provider limit | Thinking-summary display setting hangs on the existing extended-thinking setting anchor. |
| PermissionMode | 归类为 | switchModelsOnFlag chooses automatic fallback versus pausing after a flagged request | 类到实例的层级归类关系，供按类查询其全部实例 |
| switchModelsOnFlag chooses automatic fallback versus pausing after a flagged request | 依赖 | fallbackModel 有序回退模型链 | Flag-triggered model-switch policy hangs on the existing fallback-model anchor. |
| Capability | 归类为 | ultracode starts sessions with workflow-first planning when supported | 类到实例的层级归类关系，供按类查询其全部实例 |
| ultracode starts sessions with workflow-first planning when supported | 集成 | effortSlider 快捷键动作（decrease/increase/toggleUltracode） | Session-start ultracode setting hangs on the existing effort/ultracode keybinding anchor. |
| PermissionBoundary | 归类为 | allowManagedHooksOnly restricts hook execution to organization-deployed hooks | 类到实例的层级归类关系，供按类查询其全部实例 |
| allowManagedHooksOnly restricts hook execution to organization-deployed hooks | 受边界约束 | Hooks 生命周期钩子 | Managed-only hook policy hangs on the existing hooks lifecycle anchor. |
| PermissionBoundary | 归类为 | strictKnownMarketplaces allowlists marketplace sources for add, install and update | 类到实例的层级归类关系，供按类查询其全部实例 |
| strictKnownMarketplaces allowlists marketplace sources for add, install and update | 受边界约束 | 插件市场 marketplace.json 目录仓库 | Marketplace source allowlist hangs on the existing plugin marketplace anchor. |
| Plugin | 归类为 | enabledPlugins maps plugin@marketplace names to per-scope on/off booleans | 类到实例的层级归类关系，供按类查询其全部实例 |
| enabledPlugins maps plugin@marketplace names to per-scope on/off booleans | 集成 | Skill / Plugin 检索与执行 | Per-plugin enablement map hangs on the existing Skill/Plugin retrieval and execution anchor. |
| Plugin | 归类为 | extraKnownMarketplaces pre-registers additional marketplace sources by name | 类到实例的层级归类关系，供按类查询其全部实例 |
| extraKnownMarketplaces pre-registers additional marketplace sources by name | 集成 | 插件市场 marketplace.json 目录仓库 | Pre-registered marketplace configuration hangs on the existing plugin marketplace anchor. |
| Plugin | 归类为 | prependPlugins orders managed-plugin mods before every user-installed mod | 类到实例的层级归类关系，供按类查询其全部实例 |
| prependPlugins orders managed-plugin mods before every user-installed mod | 集成 | enabledPlugins maps plugin@marketplace names to per-scope on/off booleans | Mod ordering list hangs on the existing per-plugin enablement configuration. |
| Plugin | 归类为 | appendPlugins orders managed-plugin mods after every user-installed mod | 类到实例的层级归类关系，供按类查询其全部实例 |
| appendPlugins orders managed-plugin mods after every user-installed mod | 集成 | enabledPlugins maps plugin@marketplace names to per-scope on/off booleans | Secondary mod ordering list hangs on the existing per-plugin enablement configuration. |
| PermissionBoundary | 归类为 | allowedMcpServers allowlists MCP servers regardless of where the server definition appears | 类到实例的层级归类关系，供按类查询其全部实例 |
| allowedMcpServers allowlists MCP servers regardless of where the server definition appears | 受边界约束 | MCP Server 注册作用域（local/project/user）与配置文件 | MCP server allowlist hangs on the existing MCP registration-scope protocol anchor. |
| PermissionBoundary | 归类为 | disableDirectMcpSkills turns organization MCP-server skills on or off outside connectors | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableDirectMcpSkills turns organization MCP-server skills on or off outside connectors | 受边界约束 | MCP 服务器发布的 Skills（beta）：`server:skill` 菜单条目 | Direct MCP skill policy hangs on the existing MCP-server skill entry. |
| PermissionBoundary | 归类为 | disableRemoteControl refuses remote-control CLI, flag, auto-start and session toggle | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableRemoteControl refuses remote-control CLI, flag, auto-start and session toggle | 受边界约束 | Remote Control 跨设备会话遥控 | Remote Control availability policy hangs on the existing Remote Control product anchor. |
| Capability | 归类为 | agentPushNotifEnabled permits Claude to send phone push notifications when it decides one matters | 类到实例的层级归类关系，供按类查询其全部实例 |
| agentPushNotifEnabled permits Claude to send phone push notifications when it decides one matters | 通信 | Remote Control 跨设备会话遥控 | Push-notification preference hangs on the existing Remote Control/session channel anchor. |
| SecurityBoundary | 归类为 | apiKeyHelper runs a shell command to produce rotating model-request credentials | 类到实例的层级归类关系，供按类查询其全部实例 |
| apiKeyHelper runs a shell command to produce rotating model-request credentials | 依赖 | allowedProviders 托管设置：限定可用 API 提供商 | Credential helper boundary hangs on the existing managed provider policy anchor. |
| SecurityBoundary | 归类为 | otelHeadersHelper generates rotating OpenTelemetry export headers from a command | 类到实例的层级归类关系，供按类查询其全部实例 |
| otelHeadersHelper generates rotating OpenTelemetry export headers from a command | 依赖 | `OTEL_EXPORTER_OTLP_HEADERS`: OTLP exporter request headers and credential-masking boundary | Telemetry header helper hangs on the existing OTLP header/credential-masking boundary. |
| PermissionBoundary | 归类为 | disableSideloadFlags rejects CLI flags that sideload plugins, agents or MCP servers for one run | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableSideloadFlags rejects CLI flags that sideload plugins, agents or MCP servers for one run | 受边界约束 | strictKnownMarketplaces allowlists marketplace sources for add, install and update | Sideload-flag rejection policy hangs on the existing marketplace source allowlist. |
| Capability | 归类为 | `plansDirectory`: plan-mode plan files directory, relative to project root | 类到实例的层级归类关系，供按类查询其全部实例 |
| `plansDirectory`: plan-mode plan files directory, relative to project root | 集成 | 计划模式 Plan | Plan-file directory hangs on the existing Plan mode anchor. |
| IntegrationArtifact | 归类为 | `prUrlTemplate`: internal review-tool URL template for rendered PR links | 类到实例的层级归类关系，供按类查询其全部实例 |
| `prUrlTemplate`: internal review-tool URL template for rendered PR links | 集成 | settings attribution:false 隐藏提交与 PR 署名 | Review-link template hangs on the existing commit/PR attribution setting anchor. |
| Capability | 归类为 | `workflowSizeGuideline`: advisory agent-count guideline for generated dynamic workflows | 类到实例的层级归类关系，供按类查询其全部实例 |
| `workflowSizeGuideline`: advisory agent-count guideline for generated dynamic workflows | 集成 | 工作流代理规模指引（size guideline） | Settings key hangs on the existing workflow size-guideline concept. |
| Capability | 归类为 | `skillListingBudgetFraction`: context-window share reserved for the per-turn skill listing | 类到实例的层级归类关系，供按类查询其全部实例 |
| `skillListingBudgetFraction`: context-window share reserved for the per-turn skill listing | 集成 | Skill / Plugin 检索与执行 | Skill listing budget setting hangs on the existing Skill/Plugin retrieval anchor. |
| Capability | 归类为 | `skillListingMaxDescChars`: character cap on each listed skill description | 类到实例的层级归类关系，供按类查询其全部实例 |
| `skillListingMaxDescChars`: character cap on each listed skill description | 集成 | Skill / Plugin 检索与执行 | Per-skill description character cap hangs on the existing Skill/Plugin retrieval anchor. |
| PermissionBoundary | 归类为 | `disableSkillShellExecution`: policy blocks inline shell commands in skills and custom commands | 类到实例的层级归类关系，供按类查询其全部实例 |
| `disableSkillShellExecution`: policy blocks inline shell commands in skills and custom commands | 受边界约束 | Skill / Plugin 检索与执行 | Inline shell policy boundary hangs on the existing Skill/Plugin retrieval anchor. |
| SecurityBoundary | 归类为 | `strictPluginOnlyCustomization`: lock skills, agents, hooks and MCP servers to non-user/project sources | 类到实例的层级归类关系，供按类查询其全部实例 |
| `strictPluginOnlyCustomization`: lock skills, agents, hooks and MCP servers to non-user/project sources | 受边界约束 | syncClaudeAiPlugins 与 claude.ai 插件同步开关 | Strict source-lock boundary hangs on the existing plugin synchronization anchor. |
| Plugin | 归类为 | `pluginTrustMessage`: organization text appended to the pre-install plugin trust warning | 类到实例的层级归类关系，供按类查询其全部实例 |
| `pluginTrustMessage`: organization text appended to the pre-install plugin trust warning | 集成 | Plugin publish distribution: marketplace listing, folder/zip share and per-marketplace auto-update | Trust-warning custom text hangs on the existing plugin distribution anchor. |
| Plugin | 归类为 | `pluginConfigs`: stored non-sensitive userConfig answers keyed by plugin ID | 类到实例的层级归类关系，供按类查询其全部实例 |
| `pluginConfigs`: stored non-sensitive userConfig answers keyed by plugin ID | 集成 | Plugin publish distribution: marketplace listing, folder/zip share and per-marketplace auto-update | Persistent plugin configuration answers hang on the existing plugin distribution anchor. |
| Capability | 归类为 | `includeGitInstructions`: built-in commit/PR instructions and git status snapshot inclusion gate | 类到实例的层级归类关系，供按类查询其全部实例 |
| `includeGitInstructions`: built-in commit/PR instructions and git status snapshot inclusion gate | 集成 | settings attribution:false 隐藏提交与 PR 署名 | Git instruction inclusion gate hangs on the existing commit/PR attribution anchor. |
| PermissionBoundary | 归类为 | policyHelper: startup executable derives managed session policy | 类到实例的层级归类关系，供按类查询其全部实例 |
| policyHelper: startup executable derives managed session policy | 受边界约束 | Managed settings non-editable deployment source boundary | Policy helper hangs on the existing managed-settings deployment source anchor. |
| SecurityBoundary | 归类为 | httpHookAllowedEnvVars lists environment variables an HTTP hook may expose | 类到实例的层级归类关系，供按类查询其全部实例 |
| httpHookAllowedEnvVars lists environment variables an HTTP hook may expose | 受边界约束 | HTTP Hook 远端端点处理器（HTTP hooks） | HTTP hook environment-variable allowlist hangs on the existing HTTP hook endpoint anchor. |
| SecurityBoundary | 归类为 | allowedHttpHookUrls restricts HTTP hook target URL patterns | 类到实例的层级归类关系，供按类查询其全部实例 |
| allowedHttpHookUrls restricts HTTP hook target URL patterns | 受边界约束 | HTTP Hook 远端端点处理器（HTTP hooks） | HTTP hook destination allowlist hangs on the existing HTTP hook endpoint anchor. |
| PermissionBoundary | 归类为 | allowManagedMcpServersOnly locks the MCP allowlist to managed settings | 类到实例的层级归类关系，供按类查询其全部实例 |
| allowManagedMcpServersOnly locks the MCP allowlist to managed settings | 受边界约束 | allowedMcpServers allowlists MCP servers regardless of where the server definition appears | Managed-only MCP allowlist boundary hangs on the existing MCP allowlist anchor. |
| PermissionBoundary | 归类为 | deniedMcpServers blocks matching MCP servers from any defined source | 类到实例的层级归类关系，供按类查询其全部实例 |
| deniedMcpServers blocks matching MCP servers from any defined source | 受边界约束 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | MCP server denylist hangs on the existing managed MCP configuration anchor. |
| Capability | 归类为 | managedMcpServers distributes remote MCP servers from managed settings | 类到实例的层级归类关系，供按类查询其全部实例 |
| managedMcpServers distributes remote MCP servers from managed settings | 集成 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | Managed distributed MCP server entries hang on the existing managed MCP configuration anchor. |
| PermissionBoundary | 归类为 | enableAllProjectMcpServers approves every project .mcp.json server without prompting | 类到实例的层级归类关系，供按类查询其全部实例 |
| enableAllProjectMcpServers approves every project .mcp.json server without prompting | 受边界约束 | 项目 MCP Server 审批与工作区信任边界 | Project-wide MCP approval gate hangs on the existing project-server trust approval anchor. |
| PermissionBoundary | 归类为 | enabledMcpjsonServers approves named project .mcp.json servers on connection | 类到实例的层级归类关系，供按类查询其全部实例 |
| enabledMcpjsonServers approves named project .mcp.json servers on connection | 受边界约束 | 项目 MCP Server 审批与工作区信任边界 | Named project MCP allowlist hangs on the existing project-server trust approval anchor. |
| PermissionBoundary | 归类为 | disabledMcpjsonServers rejects named project .mcp.json servers before approval | 类到实例的层级归类关系，供按类查询其全部实例 |
| disabledMcpjsonServers rejects named project .mcp.json servers before approval | 受边界约束 | 项目 MCP Server 审批与工作区信任边界 | Named project MCP denylist hangs on the existing project-server trust approval anchor. |
| PermissionBoundary | 归类为 | allowAllClaudeAiMcps loads fetched claude.ai connectors beside managed-mcp.json | 类到实例的层级归类关系，供按类查询其全部实例 |
| allowAllClaudeAiMcps loads fetched claude.ai connectors beside managed-mcp.json | 受边界约束 | 托管 MCP 配置 managed-mcp.json / allowed / denied 服务器清单 | claude.ai connector coexistence rule hangs on the existing managed MCP configuration anchor. |
| Capability | 归类为 | workflowKeywordTriggerEnabled controls the ultracode dynamic-workflow keyword | 类到实例的层级归类关系，供按类查询其全部实例 |
| workflowKeywordTriggerEnabled controls the ultracode dynamic-workflow keyword | 集成 | 动态工作流关闭范围：个人 / 托管组织设置 | Workflow keyword trigger hangs on the existing dynamic-workflow scope anchor. |
| Plugin | 归类为 | pluginSuggestionMarketplaces names sources for contextual plugin install suggestions | 类到实例的层级归类关系，供按类查询其全部实例 |
| pluginSuggestionMarketplaces names sources for contextual plugin install suggestions | 集成 | 插件市场 marketplace.json 目录仓库 | Plugin suggestion marketplace allowlist hangs on the existing plugin marketplace anchor. |
| Surface | 归类为 | autoConnectIde connects to a running IDE from an external terminal | 类到实例的层级归类关系，供按类查询其全部实例 |
| autoConnectIde connects to a running IDE from an external terminal | 集成 | Claude Code IDE / Desktop / Web Surfaces | IDE auto-connect surface behavior hangs on the existing IDE/desktop/web surface product anchor. |
| Surface | 归类为 | autoInstallIdeExtension lets /ide install the running IDE extension from an external terminal | 类到实例的层级归类关系，供按类查询其全部实例 |
| autoInstallIdeExtension lets /ide install the running IDE extension from an external terminal | 集成 | Claude Code IDE / Desktop / Web Surfaces | IDE extension auto-install setting hangs on the existing IDE surface product anchor. |
| PermissionBoundary | 归类为 | requiredMinimumVersion blocks startup below the organization's oldest allowed version | 类到实例的层级归类关系，供按类查询其全部实例 |
| requiredMinimumVersion blocks startup below the organization's oldest allowed version | 受边界约束 | Managed settings non-editable deployment source boundary | Managed startup version floor hangs on the existing managed-settings source anchor. |
| PermissionBoundary | 归类为 | requiredMaximumVersion blocks startup above the organization's newest allowed version | 类到实例的层级归类关系，供按类查询其全部实例 |
| requiredMaximumVersion blocks startup above the organization's newest allowed version | 受边界约束 | Managed settings non-editable deployment source boundary | Managed startup version ceiling hangs on the existing managed-settings source anchor. |
| SecurityBoundary | 归类为 | skipWebFetchPreflight skips the per-hostname WebFetch domain safety check | 类到实例的层级归类关系，供按类查询其全部实例 |
| skipWebFetchPreflight skips the per-hostname WebFetch domain safety check | 受边界约束 | WebFetch 网页内容抓取工具 | WebFetch preflight bypass boundary hangs on the existing WebFetch tool anchor. |
| Capability | 归类为 | feedbackSurveyRate controls session quality survey appearance probability | 类到实例的层级归类关系，供按类查询其全部实例 |
| feedbackSurveyRate controls session quality survey appearance probability | 集成 | SendFeedback 反馈草稿工具 | Survey rate setting hangs on the existing feedback tool anchor. |
| Session | 归类为 | desktopSessionCleanupPeriodDays ages out Desktop or Cowork transcripts after both retention limits | 类到实例的层级归类关系，供按类查询其全部实例 |
| desktopSessionCleanupPeriodDays ages out Desktop or Cowork transcripts after both retention limits | 依赖 | 本地 transcript 会话记录 | Desktop transcript retention limit hangs on the existing transcript session anchor. |
| PermissionBoundary | 归类为 | sshHostAllowlist restricts Desktop SSH session host patterns | 类到实例的层级归类关系，供按类查询其全部实例 |
| sshHostAllowlist restricts Desktop SSH session host patterns | 受边界约束 | 桌面应用 | Desktop SSH host allowlist hangs on the existing desktop surface anchor. |
| IntegrationArtifact | 归类为 | sshConfigs distributes shared Desktop SSH connections to a team | 类到实例的层级归类关系，供按类查询其全部实例 |
| sshConfigs distributes shared Desktop SSH connections to a team | 集成 | 桌面应用 | Shared SSH connection configuration hangs on the existing desktop surface anchor. |
| Session | 归类为 | awaySummaryEnabled shows a one-line session recap after returning from away | 类到实例的层级归类关系，供按类查询其全部实例 |
| awaySummaryEnabled shows a one-line session recap after returning from away | 依赖 | 本地 transcript 会话记录 | Return recap setting hangs on the existing transcript session anchor. |
| Tool | 归类为 | inputNeededNotifEnabled pushes a phone notification when input is waiting | 类到实例的层级归类关系，供按类查询其全部实例 |
| inputNeededNotifEnabled pushes a phone notification when input is waiting | 集成 | PushNotification 桌面/手机推送通知工具 | Input-needed notification gate hangs on the existing push-notification tool anchor. |
| SecurityBoundary | 归类为 | disableDeepLinkRegistration suppresses the claude-cli:// OS protocol handler | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableDeepLinkRegistration suppresses the claude-cli:// OS protocol handler | 受边界约束 | 终端 CLI 形态 | Protocol-handler registration boundary hangs on the existing terminal surface anchor. |
| PermissionBoundary | 归类为 | disableDesktopLocalSessions refuses on-device Code sessions for remote-only deployments | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableDesktopLocalSessions refuses on-device Code sessions for remote-only deployments | 受边界约束 | 桌面应用 | On-device desktop session lock hangs on the existing desktop surface anchor. |
| PermissionBoundary | 归类为 | disableBrowserExternalNavigation turns off external browsing in the desktop Browser pane | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableBrowserExternalNavigation turns off external browsing in the desktop Browser pane | 受边界约束 | 桌面应用 | External browser navigation boundary hangs on the existing desktop surface anchor. |
| PermissionBoundary | 归类为 | browserExternalPageTools stops Claude tools from acting on external desktop Browser pages | 类到实例的层级归类关系，供按类查询其全部实例 |
| browserExternalPageTools stops Claude tools from acting on external desktop Browser pages | 受边界约束 | 桌面应用 | Agent tool access to external pages hangs on the existing desktop surface anchor. |
| PermissionBoundary | 归类为 | disableMobileSimulatorTools blocks Claude tools for the desktop iOS Simulator pane | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableMobileSimulatorTools blocks Claude tools for the desktop iOS Simulator pane | 受边界约束 | 桌面应用 | Simulator tool-access boundary hangs on the existing desktop surface anchor. |
| SecurityBoundary | 归类为 | disableRemotePreviewScripts keeps SSH/WSL HTML preview scripts from running | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableRemotePreviewScripts keeps SSH/WSL HTML preview scripts from running | 受边界约束 | 桌面应用 | Remote HTML preview script boundary hangs on the existing desktop surface anchor. |
| --name / -n 会话显示名 | 暴露能力 | 会话命名与生成标题 | CLI 启动标志挂载到会话命名能力 |
| --cloud 云会话派发标志 | 暴露能力 | Cloud session: session kept running on cloud infrastructure after the laptop closes | CLI 标志挂载到云端会话概念 |
| --mcp-config MCP 配置输入标志 | 暴露能力 | Model Context Protocol (MCP) | CLI 配置入口挂载到 MCP 协议 |
| --tmux 工作树 tmux 会话标志 | 暴露能力 | 检查点回溯 Checkpointing | 工作树终端展示挂载到会话检查点锚点 |
| --no-post UltraReview 不回写 PR 标志 | 暴露能力 | Code Review 托管自动 PR 评审服务（无需维护工作流文件） | CI 评审输出边界挂载到代码评审服务 |
| CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD 附加目录记忆加载 | 依赖 | 附加目录 CLAUDE.md 加载开关 | 附加目录记忆加载变量挂载到既有附加目录开关 |
| CLAUDE_CODE_NEW_INIT /init 交互式初始化流程 | 依赖 | AGENTS.md 指令文件 | 初始化流程变量挂载到项目指令文件锚点 |
| Hook 退出码、stdout 与 stderr 决策通道 | 依赖 | Exit code 2 阻塞能力矩阵（按事件区分） | 通用钩子输出通道挂载到退出码矩阵锚点 |
| hookSpecificOutput.worktreePath 钩子返回工作树路径 | 依赖 | PreToolUse 旧版 decision/reason 字段与 hookSpecificOutput 决策格式兼容 | 钩子输出字段挂载到决策格式兼容锚点 |
| hookSpecificOutput.additionalContext 非错误对话上下文 | 依赖 | PreToolUse | 上下文字段挂载到 PreToolUse 钩子锚点 |
| Session | 归类为 | SessionStore resume writes transcript to a temporary config directory | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore resume writes transcript to a temporary config directory | 集成 | SessionStore local-first dual-write: external store mirrors local transcript | Store-resume transcript materializes in a temporary config directory; local copy is removed at run end. |
| AgentSDK | 归类为 | SessionStore subagent transcript discovery falls back to fixed subpath when listSubkeys is absent | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore subagent transcript discovery falls back to fixed subpath when listSubkeys is absent | 依赖 | Subagent transcripts mirrored under subagents/agent-<id> subpath | Subagent transcript discovery uses listSubkeys when implemented and falls back to the fixed subpath otherwise. |
| SecurityBoundary | 归类为 | SessionStore external retention is adapter- or backend-managed, not SDK-deleted | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionStore external retention is adapter- or backend-managed, not SDK-deleted | 受边界约束 | SessionStore retention is adapter-managed; SDK does not delete external transcripts | SDK does not delete store transcripts; backend expiry, lifecycle policy or scheduled cleanup owns external retention. |
| Tool | 归类为 | Custom-tool audio block: TypeScript saves to disk; Python drops the block with a warning | 类到实例的层级归类关系，供按类查询其全部实例 |
| Custom-tool audio block: TypeScript saves to disk; Python drops the block with a warning | 集成 | Tool result content array accepts text, image, audio, resource and resource_link blocks | Audio tool-result blocks have documented TypeScript and Python SDK handling differences. |
| SecurityBoundary | 归类为 | Custom-tool binary resource blob: TypeScript supports blob; Python drops it with a warning | 类到实例的层级归类关系，供按类查询其全部实例 |
| Custom-tool binary resource blob: TypeScript supports blob; Python drops it with a warning | 受边界约束 | Custom-tool resource block blob field carries inline binary resource payload | Python SDK drops binary resource blocks; TypeScript carries base64 resource blob content. |
| SecurityBoundary | 归类为 | Worktree creation in a partial clone requires the starting commit objects to be available | 类到实例的层级归类关系，供按类查询其全部实例 |
| Worktree creation in a partial clone requires the starting commit objects to be available | 受边界约束 | Git worktree 并行隔离会话工作流 | Partial-clone worktree creation can fail when the starting commit objects are not fetched. |
| PermissionBoundary | 归类为 | Claude Code refuses a directory whose Git identity resolves back to the main checkout | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Code refuses a directory whose Git identity resolves back to the main checkout | 受边界约束 | Git worktree 并行隔离会话工作流 | A directory whose Git metadata resolves to the main checkout is refused as an isolated worktree. |
| Session | 归类为 | Worktree binding clearance is recorded in the session transcript | 类到实例的层级归类关系，供按类查询其全部实例 |
| Worktree binding clearance is recorded in the session transcript | 集成 | Git worktree 并行隔离会话工作流 | Clearing a missing worktree binding is recorded in the transcript; suppressed writes defer the clear to a later resume check. |
| autoScrollEnabled 全屏渲染跟随新输出到底部 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| autoScrollEnabled 全屏渲染跟随新输出到底部 | 集成 | 共享项目设置 .claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| autoScrollEnabled 全屏渲染跟随新输出到底部 | 集成 | 项目本地设置 .claude/settings.local.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| autoScrollEnabled 全屏渲染跟随新输出到底部 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| autoUpdatesChannel 后台自动更新与 claude update 跟随的发布通道 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| awsAuthRefresh 自定义命令刷新 Amazon Bedrock 过期凭证 | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| companyAnnouncements 启动时展示组织公告数组 | 集成 | 托管设置 managed-settings.json / MDM / 控制台 | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| copyOnSelect 关闭鼠标选择文本自动复制 | 集成 | ~/.claude.json 客户端自持状态文件（账号/MCP/项目信任/全局配置键） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| diffTool 选择 IDE diff 查看器或终端展示变更 | 集成 | Claude Code IDE / Desktop / Web Surfaces | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| emojiCompletionEnabled 输入框短码表情建议与替换开关 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| footerLinksRegexes 输出 ID 匹配正则生成可点击页脚链接 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| forceLoginGatewayUrl 登录屏幕连接的云网关 URL | 受边界约束 | claude auth login 登录命令（--email/--sso/--console） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| forceLoginMethod 限制 claude.ai、Console 或网关登录类型 | 受边界约束 | claude auth login 登录命令（--email/--sso/--console） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| forceLoginOrgUUID 将 claude.ai 登录固定到组织 UUID | 受边界约束 | claude auth login 登录命令（--email/--sso/--console） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| gcpAuthRefresh 自定义命令刷新 Google Cloud 应用默认凭证 | 集成 | 第三方模型提供商接入（Bedrock / Vertex / Foundry） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| parentSettingsBehavior 嵌入宿主与托管设置的合并或覆盖策略 | 集成 | 宿主嵌入 managedSettings 策略选项（SDK 传入） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| preferredNotifChannel 任务完成或权限等待的通知渠道选择 | 集成 | PushNotification 桌面/手机推送通知工具 | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| prefersReducedMotion 减少或关闭界面动画 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| prStatusFooterEnabled 关闭页脚 PR 评审状态徽章与检查请求 | 集成 | ~/.claude.json 客户端自持状态文件（账号/MCP/项目信任/全局配置键） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| remote.defaultEnvironmentId CLI 云会话默认云环境 ID | 集成 | remoteControlAtStartup 启动时遥控连接开关 | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| respectGitignore @ 文件选择器排除 gitignore 匹配文件 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| showClearContextOnPlanAccept 计划批准菜单显示清除上下文选项 | 集成 | 计划模式与 Worktree 工具 | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| showTurnDuration 回合结束时长消息显示开关 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| spellcheck 输入框已安装拼写检查器下划线标记错词 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| spinnerTipsEnabled 工作时旋转功能提示开关 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| spinnerTipsOverride 追加或替换自定义 spinner 提示 | 集成 | spinnerTipsEnabled 工作时旋转功能提示开关 | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| sshHostCommands 命令来源主机的 Desktop SSH 连接清单 | 集成 | sshConfigs distributes shared Desktop SSH connections to a team | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| syntaxHighlightingDisabled 关闭 diff、代码块与文件预览语法着色 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| terminalProgressBarEnabled 终端标签或任务栏忙碌进度指示开关 | 集成 | 桌面应用 | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| timeZone 界面时间显示时区覆盖 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| voiceEnabled 旧版布尔语音口述开关 | 集成 | 语音口述输入 Tap-mode Voice Dictation | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| wheelScrollAccelerationEnabled 全屏鼠标滚轮滚动加速度开关 | 集成 | 用户级用户设置文件 ~/.claude/settings.json | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| wslInheritsWindowsSettings WSL 读取 Windows 策略链托管设置 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | Official settings-reference configuration mounted to its existing anchor; relation channel: public documentation. |
| Session | 归类为 | Agent-view /fork copies the conversation; the original and copy stay independent | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent-view /fork copies the conversation; the original and copy stay independent | 集成 | Background work carryover, relaunch-only dynamic workflow and stopping monitor boundary | /fork copies the conversation; the two sessions remain independent after the fork. |
| PermissionBoundary | 归类为 | Unforkable launch-flag sessions: replaced prompt or --tools allowlist prevents a partial copy | 类到实例的层级归类关系，供按类查询其全部实例 |
| Unforkable launch-flag sessions: replaced prompt or --tools allowlist prevents a partial copy | 受边界约束 | Agent-view dispatch defaults for permission mode, model, effort, agent, restricted and skip-permissions flags | Sessions launched with flags the copy would not inherit cannot be forked; Claude Code refuses rather than making a partial copy. |
| Capability | 归类为 | Agent-view row icon shape: running process, exited restorable process, sleeping /loop session | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent-view row icon shape: running process, exited restorable process, sleeping /loop session | 集成 | Supervisor roster, daemon log, session state.json, scratch tmp directory and CLAUDE_JOB_DIR storage boundary | Row icon shape distinguishes a running or waiting process, an exited process that can be restarted, and a sleeping /loop session. |
| HookEvent | 归类为 | Agent-view Notification hook: agent_needs_input and agent_completed background-session types | 类到实例的层级归类关系，供按类查询其全部实例 |
| Agent-view Notification hook: agent_needs_input and agent_completed background-session types | 集成 | capability-derived | Agent-view local background sessions fire the Notification hook with agent_needs_input or agent_completed through the configured notification channel. |
| PermissionBoundary | 归类为 | Cross-session unreachable hosts: container versus host, and WSL 2 versus native Windows | 类到实例的层级归类关系，供按类查询其全部实例 |
| Cross-session unreachable hosts: container versus host, and WSL 2 versus native Windows | 受边界约束 | crossSessionInbound accept, hold, refuse controls and held-message approval/expiry rules | A container session and its host cannot message each other; WSL 2 and native Windows sessions on the same computer also cannot reach each other. |
| Channel | 归类为 | Cross-machine and cloud messages are one-way; cloud session replies cannot use SendMessage | 类到实例的层级归类关系，供按类查询其全部实例 |
| Cross-machine and cloud messages are one-way; cloud session replies cannot use SendMessage | 受边界约束 | Cross-session machine transport: local socket/pipe, Remote Control relay or cloud server channel | A cloud or other-machine session cannot use SendMessage to answer a message; the original cloud transcript is read at claude.ai/code, and other-machine replies need Remote Control connected before sending. |
| AgentSDK | 归类为 | SessionSummaryEntry data is opaque SDK-owned state; mtime must share the listSessions clock source | 类到实例的层级归类关系，供按类查询其全部实例 |
| SessionSummaryEntry data is opaque SDK-owned state; mtime must share the listSessions clock source | 受边界约束 | SessionSummaryEntry session metadata with sessionId, mtime and data | Summary entry data is opaque SDK-owned state persisted verbatim; mtime must share a clock source with listSessions mtime values. |
| SecurityBoundary | 归类为 | Monorepo project settings do not inherit from parent directories unlike CLAUDE.md loading | 类到实例的层级归类关系，供按类查询其全部实例 |
| Monorepo project settings do not inherit from parent directories unlike CLAUDE.md loading | 受边界约束 | Monorepo layered CLAUDE.md: root repository rules plus per-package on-demand conventions and claudeMdExcludes | Project .claude/settings.json is not inherited from parent directories the way ancestor CLAUDE.md files are loaded. |
| MemoryFile | 归类为 | Per-directory rules files versus layered CLAUDE.md: path-scoped rules complement directory conventions | 类到实例的层级归类关系，供按类查询其全部实例 |
| Per-directory rules files versus layered CLAUDE.md: path-scoped rules complement directory conventions | 集成 | paths frontmatter 路径作用域规则 | Paths-scoped .claude/rules files complement per-directory CLAUDE.md conventions; rules are scoped by matching file paths rather than directory memory inheritance. |
| Tool | 归类为 | Artifact static page has no backend and cannot perform viewer authentication itself | 类到实例的层级归类关系，供按类查询其全部实例 |
| Artifact static page has no backend and cannot perform viewer authentication itself | 受边界约束 | Artifact published as a private interactive web page rather than terminal text | An artifact is a static page with no backend; it cannot authenticate viewers itself. Hosted internal-tool backend needs belong on separate self-deployed infrastructure. |
| SecurityBoundary | 归类为 | Artifact source file type, source location and 16 MiB rendered-size publish constraints | 类到实例的层级归类关系，供按类查询其全部实例 |
| Artifact source file type, source location and 16 MiB rendered-size publish constraints | 受边界约束 | Artifact 制品发布工具 | Published source must be .html/.htm/.md with valid decoding; a network-host-named path is refused; rendered page must be 16 MiB or smaller. |
| PermissionBoundary | 归类为 | Artifact availability: plan, claude.ai authentication, Anthropic provider, organization policy and supported surface | 类到实例的层级归类关系，供按类查询其全部实例 |
| Artifact availability: plan, claude.ai authentication, Anthropic provider, organization policy and supported surface | 受边界约束 | Artifact 制品发布工具 | Artifact publishing requires an Anthropic API provider, claude.ai-backed session, plan, organization policy and supported surface; API key, gateway token, cloud-provider credentials and excluded providers cannot publish. |
| Capability | 归类为 | enableWorkflows: per-user dynamic workflow on/off setting versus managed disableWorkflows scope | 类到实例的层级归类关系，供按类查询其全部实例 |
| enableWorkflows: per-user dynamic workflow on/off setting versus managed disableWorkflows scope | 集成 | 动态工作流关闭范围：个人 / 托管组织设置 | enableWorkflows turns dynamic workflows on or off for the current user when the plan default differs; disableWorkflows controls the reachable managed-organization scope. |
| PermissionBoundary | 归类为 | disableWorkflows: organization-reachable managed off switch for dynamic workflows and bundled commands | 类到实例的层级归类关系，供按类查询其全部实例 |
| disableWorkflows: organization-reachable managed off switch for dynamic workflows and bundled commands | 受边界约束 | 动态工作流关闭范围：个人 / 托管组织设置 | disableWorkflows turns off dynamic workflows and bundled workflow commands for everyone the settings reach; managed settings deploy the organization-wide off switch. |
| Capability | 归类为 | preferredNotifChannel: terminal bell, desktop app or disabled notification channel selection | 类到实例的层级归类关系，供按类查询其全部实例 |
| preferredNotifChannel: terminal bell, desktop app or disabled notification channel selection | 集成 | capability-derived | preferredNotifChannel selects auto, terminal bell, iTerm2, Kitty, Ghostty, or disabled notification delivery for task completion and waiting permission prompts. |
| PermissionBoundary | 归类为 | forceRemoteSettingsRefresh: fail-closed startup block until server-managed settings are fetched | 类到实例的层级归类关系，供按类查询其全部实例 |
| forceRemoteSettingsRefresh: fail-closed startup block until server-managed settings are fetched | 受边界约束 | Managed settings non-editable deployment source boundary | forceRemoteSettingsRefresh blocks CLI startup until server-managed settings are freshly fetched; fetch failure exits rather than continuing on cached or absent settings. |
| PermissionBoundary | 归类为 | managedSourcesBehavior: first-wins versus merge combination of admin-delivered managed settings sources | 类到实例的层级归类关系，供按类查询其全部实例 |
| managedSourcesBehavior: first-wins versus merge combination of admin-delivered managed settings sources | 受边界约束 | Managed settings non-editable deployment source boundary | managedSourcesBehavior chooses first-wins policy-key source application or merge across every admin source; merge requires lower-ranked sources to be admin-controlled. |
| PermissionBoundary | 归类为 | policyHelper.timeoutMs: policy helper wait in milliseconds before failed-run startup refusal | 类到实例的层级归类关系，供按类查询其全部实例 |
| policyHelper.timeoutMs: policy helper wait in milliseconds before failed-run startup refusal | 集成 | policyHelper: startup executable derives managed session policy | policyHelper.timeoutMs is the helper wait in milliseconds; a timed-out run fails like a non-zero exit and refuses startup. |
| PermissionBoundary | 归类为 | policyHelper.refreshIntervalMs: background interval rerun replacing managed policy on successful refresh | 类到实例的层级归类关系，供按类查询其全部实例 |
| policyHelper.refreshIntervalMs: background interval rerun replacing managed policy on successful refresh | 集成 | policyHelper: startup executable derives managed session policy | policyHelper.refreshIntervalMs reruns the helper in the background on an interval; successful refresh replaces prior managed settings without restart, failures retain the existing policy. |
| Capability | 归类为 | copyFullResponse: /copy skips the picker and copies the full response every time | 类到实例的层级归类关系，供按类查询其全部实例 |
| copyFullResponse: /copy skips the picker and copies the full response every time | 集成 | 桌面应用 | copyFullResponse makes /copy copy the full response without showing the block/full-response picker; it is a global config key ignored in settings.json. |
| Surface | 归类为 | defaultToAgentsView: open agent view for bare claude unless agent view is disabled | 类到实例的层级归类关系，供按类查询其全部实例 |
| defaultToAgentsView: open agent view for bare claude unless agent view is disabled | 集成 | Agent view 默认打开（Open agent view by default） | defaultToAgentsView opens agent view instead of a new conversation when claude runs with no arguments, unless agent view is disabled. |
| Capability | 归类为 | externalEditorContext: previous response as commented context in the Ctrl+G external editor buffer | 类到实例的层级归类关系，供按类查询其全部实例 |
| externalEditorContext: previous response as commented context in the Ctrl+G external editor buffer | 集成 | 桌面应用 | externalEditorContext starts the Ctrl+G external-editor buffer with the previous response as stripped # comment lines; Claude Code keeps the last 50 response lines. |
| Capability | 归类为 | leftArrowOpensAgents: empty-prompt arrow shortcut backgrounds the session and opens agent view | 类到实例的层级归类关系，供按类查询其全部实例 |
| leftArrowOpensAgents: empty-prompt arrow shortcut backgrounds the session and opens agent view | 集成 | Agent view 默认打开（Open agent view by default） | leftArrowOpensAgents enables the empty-prompt ← shortcut to background a terminal session and open agent view; attached-session ← still detaches when off. |
| Session | 归类为 | autoCompactEnabled: automatic near-limit conversation compaction on/off setting | 类到实例的层级归类关系，供按类查询其全部实例 |
| autoCompactEnabled: automatic near-limit conversation compaction on/off setting | 集成 | Automatic compaction runs near the context limit; a full window does not end the session | autoCompactEnabled toggles automatic conversation compaction near the context limit; disabling it also turns idle compaction off. |
| Session | 归类为 | fileCheckpointingEnabled: pre-edit file snapshots enabling /rewind restore | 类到实例的层级归类关系，供按类查询其全部实例 |
| fileCheckpointingEnabled: pre-edit file snapshots enabling /rewind restore | 集成 | 检查点回溯 Checkpointing | fileCheckpointingEnabled snapshots files before each edit so /rewind can restore them; SDK/headless exception requires the documented managed false or SDK enable option. |
| Session | 归类为 | idleCompaction: away-from-keyboard long-conversation compaction and summary-on-next-message | 类到实例的层级归类关系，供按类查询其全部实例 |
| idleCompaction: away-from-keyboard long-conversation compaction and summary-on-next-message | 集成 | Automatic compaction runs near the context limit; a full window does not end the session | idleCompaction compacts a long conversation after leaving; next message sends a summary, subject to interactive session, auto-compact, prompt-cache TTL, token threshold and about-an-hour idle conditions. |
| Tool | 归类为 | Removed taskOutputMaxChars: legacy TaskOutput inline output character limit replaced by Read output file | 类到实例的层级归类关系，供按类查询其全部实例 |
| Removed taskOutputMaxChars: legacy TaskOutput inline output character limit replaced by Read output file | 集成 | TaskOutput 已移除（v2.1.277），后台输出改用 Read 读取输出文件 | taskOutputMaxChars was removed with the TaskOutput tool in v2.1.277; current versions read the background task output file with Read. |
| Capability | 归类为 | Prompt cache invalidated by fast-mode speed toggle; standard and fast caches do not share prefix | Controlled TBox class assignment from official documentation-derived instance. |
| Capability | 归类为 | Prompt cache invalidation boundary for mid-session MCP server connect, disconnect, reconnect or intentional tool removal | Controlled TBox class assignment from official documentation-derived instance. |
| Capability | 归类为 | Editing project-root or user CLAUDE.md mid-session keeps the cached prefix | Controlled TBox class assignment from official documentation-derived instance. |
| Capability | 归类为 | Invoking skills or commands injects a user message and retains the earlier cached prefix | Controlled TBox class assignment from official documentation-derived instance. |
| Capability | 归类为 | Prompt-cache TTL bucket controls resolved by force flag, environment variable, setting and subagent frontmatter order | Controlled TBox class assignment from official documentation-derived instance. |
| Surface | 归类为 | axScreenReader: screen-reader-friendly flat text renderer; tui setting inactive while active | Controlled TBox class assignment from official documentation-derived instance. |
| Capability | 归类为 | fileSuggestion: custom command supplies @ path autocomplete instead of built-in traversal | Controlled TBox class assignment from official documentation-derived instance. |
| Capability | 归类为 | attribution.commit: commit attribution text or empty-string hiding boundary | Controlled TBox class assignment from official documentation-derived instance. |
| Capability | 归类为 | attribution.pr: pull-request description attribution text or empty-string hiding boundary | Controlled TBox class assignment from official documentation-derived instance. |
| PermissionBoundary | 归类为 | attribution.sessionUrl: claude.ai session trailer/link on cloud or Remote Control commits and PRs | Controlled TBox class assignment from official documentation-derived instance. |
| Plugin | 归类为 | disableCommandPluginSources: block marketplace-declared command plugin installation source | Controlled TBox class assignment from official documentation-derived instance. |
| Prompt cache invalidated by fast-mode speed toggle; standard and fast caches do not share prefix | 集成 | Prompt cache retained when changing output style | Official documentation links this public concept to the existing anchor. |
| Prompt cache invalidation boundary for mid-session MCP server connect, disconnect, reconnect or intentional tool removal | 集成 | Prompt cache retained when changing output style | Official documentation links this public concept to the existing anchor. |
| Editing project-root or user CLAUDE.md mid-session keeps the cached prefix | 集成 | Prompt cache retained when changing output style | Official documentation links this public concept to the existing anchor. |
| Invoking skills or commands injects a user message and retains the earlier cached prefix | 集成 | Prompt cache retained when changing output style | Official documentation links this public concept to the existing anchor. |
| Prompt-cache TTL bucket controls resolved by force flag, environment variable, setting and subagent frontmatter order | 集成 | 缓存 TTL 与请求生命周期（Which TTL each request gets） | Official documentation links this public concept to the existing anchor. |
| axScreenReader: screen-reader-friendly flat text renderer; tui setting inactive while active | 集成 | Agent view 附着到会话（Attach to a session） | Official documentation links this public concept to the existing anchor. |
| fileSuggestion: custom command supplies @ path autocomplete instead of built-in traversal | 集成 | ListMcpResourcesTool MCP 资源列表工具 | Official documentation links this public concept to the existing anchor. |
| attribution.commit: commit attribution text or empty-string hiding boundary | 集成 | Git 分支、提交与 PR 协作 | Official documentation links this public concept to the existing anchor. |
| attribution.pr: pull-request description attribution text or empty-string hiding boundary | 集成 | Git 分支、提交与 PR 协作 | Official documentation links this public concept to the existing anchor. |
| attribution.sessionUrl: claude.ai session trailer/link on cloud or Remote Control commits and PRs | 集成 | 工作流：PR 关联会话按 PR 恢复 | Official documentation links this public concept to the existing anchor. |
| disableCommandPluginSources: block marketplace-declared command plugin installation source | 集成 | 可复用技能工作流 | Official documentation links this public concept to the existing anchor. |
| Capability | 归类为 | keybindingFlavor 已废弃按键风味兼容键 | 类到实例的层级归类关系，供按类查询其全部实例 |
| keybindingFlavor 已废弃按键风味兼容键 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 废弃兼容键挂在既有设置优先级栈锚点下；只记录公开配置状态，不记录内部按键实现。 |
| Capability | 归类为 | promptSuggestionEnabled 输入框灰色提示预测开关 | 类到实例的层级归类关系，供按类查询其全部实例 |
| promptSuggestionEnabled 输入框灰色提示预测开关 | 集成 | 设置优先级栈（托管 > 命令行 > 项目本地 > 共享项目 > 用户） | 提示建议开关挂在既有设置优先级栈锚点下；环境变量覆盖边界来自官方文档。 |
| Capability | 归类为 | respondToBashCommands Shell 命令输出是否触发回复 | 类到实例的层级归类关系，供按类查询其全部实例 |
| respondToBashCommands Shell 命令输出是否触发回复 | 集成 | Bash Shell 命令执行工具 | Shell 命令回复行为挂在既有 Bash 工具锚点下。 |
| Capability | 归类为 | terminalTitleFromRename 会话重命名后的终端标签标题开关 | 类到实例的层级归类关系，供按类查询其全部实例 |
| terminalTitleFromRename 会话重命名后的终端标签标题开关 | 暴露接入面 | Terminal CLI 终端命令行形态 | 终端标题展示边界挂在既有 CLI 终端形态锚点下。 |
| Capability | 归类为 | vimInsertModeRemaps Vim 插入模式两键序列映射 | 类到实例的层级归类关系，供按类查询其全部实例 |
| vimInsertModeRemaps Vim 插入模式两键序列映射 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | Vim 按键映射受用户/托管作用域边界约束；挂在既有托管设置锚点下。 |
| Capability | 归类为 | includeCoAuthoredBy 旧版 Git/PR 署名兼容键 | 类到实例的层级归类关系，供按类查询其全部实例 |
| includeCoAuthoredBy 旧版 Git/PR 署名兼容键 | 集成 | Git 分支、提交与 PR 协作 | 旧署名兼容键挂在既有 Git 工作流锚点下；替代关系来自官方设置文档。 |
| PermissionBoundary | 归类为 | permissionExplainerEnabled 已移除权限提示解释开关 | 类到实例的层级归类关系，供按类查询其全部实例 |
| permissionExplainerEnabled 已移除权限提示解释开关 | 受边界约束 | 托管设置 managed-settings.json / MDM / 控制台 | 已移除权限提示能力受托管/全局配置边界约束；只记录公开版本边界。 |
| Capability | 归类为 | teammateDefaultModel 已移除队友默认模型键 | 类到实例的层级归类关系，供按类查询其全部实例 |
| teammateDefaultModel 已移除队友默认模型键 | 依赖 | Teammate 独立队友会话 | 已移除队友模型配置挂在既有队友会话锚点下；当前模型选择规则以官方 Agent Teams 文档为准。 |
| Surface | 归类为 | claudeInChromeDefaultEnabled 默认启用 Chrome 集成开关 | 类到实例的层级归类关系，供按类查询其全部实例 |
| claudeInChromeDefaultEnabled 默认启用 Chrome 集成开关 | 暴露接入面 | Claude in Chrome 浏览器集成 | Chrome 默认开启配置挂在既有 Chrome 集成表面锚点下；模式例外与扩展适用版本来自官方文档。 |
| Session | 归类为 | 2.1.332 压缩摘要在重载、恢复或分叉后不再显示为本人提示 | 类到实例的层级归类关系，供按类查询其全部实例 |
| 2.1.332 压缩摘要在重载、恢复或分叉后不再显示为本人提示 | 集成 | 上下文压缩 Compact | 压缩摘要归属修复挂在既有上下文压缩会话锚点下；来源为官方公开 changelog。 |
| Capability | 归类为 | Execution environments: Local, Cloud and Remote Control | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Code CLI | 暴露能力 | Execution environments: Local, Cloud and Remote Control | Capability anchor: CLI exposes the public execution-environment workflow distinction |
| Surface | 归类为 | Claude Code access interfaces: terminal, desktop, IDE, claude.ai/code, Remote Control, Slack and CI/CD | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Code CLI | 暴露接入面 | Claude Code access interfaces: terminal, desktop, IDE, claude.ai/code, Remote Control, Slack and CI/CD | Surface anchor: CLI product exposes listed access interfaces |
| Session | 归类为 | Session independence: each new session starts a fresh context window | 类到实例的层级归类关系，供按类查询其全部实例 |
| 本地 transcript 会话记录 | 依赖 | Session independence: each new session starts a fresh context window | Session anchor: independent fresh context boundary attaches to transcript-backed session |
| Capability | 归类为 | Project, terminal, Git state, instructions, memory and configured extensions access set | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Code CLI | 暴露能力 | Project, terminal, Git state, instructions, memory and configured extensions access set | Capability anchor: accessible project, terminal, Git state, memory and extension set |
| Capability | 归类为 | Interrupt and steer: Esc cancellation versus queued correction | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Code CLI | 暴露能力 | Interrupt and steer: Esc cancellation versus queued correction | Capability anchor: interactive interrupt and queued correction controls |
| Capability | 归类为 | Delegation guidance: provide context and direction, do not dictate file-by-file steps | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Code CLI | 暴露能力 | Delegation guidance: provide context and direction, do not dictate file-by-file steps | Capability anchor: official delegation guidance attaches to CLI usage workflow |
| SecurityBoundary | 归类为 | Artifact CSP: Google Fonts and five public script CDN hosts; other external images, scripts, stylesheets and fonts blocked | 类到实例的层级归类关系，供按类查询其全部实例 |
| Artifact source file type, source location and 16 MiB rendered-size publish constraints | 受边界约束 | Artifact CSP: Google Fonts and five public script CDN hosts; other external images, scripts, stylesheets and fonts blocked | SecurityBoundary anchor: CSP allowed/blocked external requests attach to artifact publish constraints |
| IntegrationArtifact | 归类为 | Compliance API artifact endpoints: list, version-content retrieve and delete | 类到实例的层级归类关系，供按类查询其全部实例 |
| enableArtifact / disableArtifact Artifact 工具开关 | 集成 | Compliance API artifact endpoints: list, version-content retrieve and delete | IntegrationArtifact anchor: compliance endpoints attach to artifact management surface |
| SecurityBoundary | 归类为 | Artifact viewer sandboxed *.claudeusercontent.com origin and outbound allowlist boundary | 类到实例的层级归类关系，供按类查询其全部实例 |
| Artifact source file type, source location and 16 MiB rendered-size publish constraints | 受边界约束 | Artifact viewer sandboxed *.claudeusercontent.com origin and outbound allowlist boundary | SecurityBoundary anchor: viewer origin and outbound allowlist attaches to artifact publish/view constraints |
| SecurityBoundary | 归类为 | Artifact file download requires declared downloads capability; page scripts cannot self-start data: or blob: downloads | 类到实例的层级归类关系，供按类查询其全部实例 |
| Artifact MCP connector calls for viewer live data | 受边界约束 | Artifact file download requires declared downloads capability; page scripts cannot self-start data: or blob: downloads | SecurityBoundary anchor: declared download capability boundary attaches to artifact live-page capabilities |
| Protocol | 归类为 | Changelog fix: MCP connector server protocol-version change reconnects without duplicate or failed calls | 类到实例的层级归类关系，供按类查询其全部实例 |
| Model Context Protocol (MCP) | 集成 | Changelog fix: MCP connector server protocol-version change reconnects without duplicate or failed calls | Protocol anchor: MCP version-change reconnect fix attaches to MCP protocol |
| Channel | 归类为 | Changelog fix: cloud and Remote Control file upload waits 35 seconds after prior 30-second timeout | 类到实例的层级归类关系，供按类查询其全部实例 |
| Remote Control 跨设备会话遥控 | 集成 | Changelog fix: cloud and Remote Control file upload waits 35 seconds after prior 30-second timeout | Channel anchor: upload timeout fix attaches to Remote Control file delivery channel |
| Capability | 归类为 | Changelog fix: remote session sends scaled-down copy of PNG, JPEG or WebP over 8,000 pixels per side | 类到实例的层级归类关系，供按类查询其全部实例 |
| Remote Control 跨设备会话遥控 | 集成 | Changelog fix: remote session sends scaled-down copy of PNG, JPEG or WebP over 8,000 pixels per side | Capability anchor: remote image scaled-copy fix attaches to Remote Control channel |
| Capability | 归类为 | Changelog fix: headless session no longer reports MCP server needing authentication after one refused successful later call | 类到实例的层级归类关系，供按类查询其全部实例 |
| Model Context Protocol (MCP) | 集成 | Changelog fix: headless session no longer reports MCP server needing authentication after one refused successful later call | Capability anchor: headless MCP authentication state correction attaches to MCP protocol |
| Plugin | 归类为 | Changelog improvement: plain-word marketplace ignore/refusal reason, missing-dependency listing and unfinished install retry | 类到实例的层级归类关系，供按类查询其全部实例 |
| Claude Code CLI | 集成 | Changelog improvement: plain-word marketplace ignore/refusal reason, missing-dependency listing and unfinished install retry | Plugin anchor: marketplace diagnostics and install retry attach to plugin ecosystem surface |
| Capability | 归类为 | Changelog improvement: headless MCP startup retries transient remote connect failure without waiting for slowest server | 类到实例的层级归类关系，供按类查询其全部实例 |
| Model Context Protocol (MCP) | 集成 | Changelog improvement: headless MCP startup retries transient remote connect failure without waiting for slowest server | Capability anchor: headless transient MCP connect retry attaches to MCP protocol |
| Skill | 归类为 | Changelog fix: foreground subagent keeps enabled TaskCreate/Get/Update/List and TodoWrite tracking tools | 类到实例的层级归类关系，供按类查询其全部实例 |
| 子代理编排 | 集成 | Changelog fix: foreground subagent keeps enabled TaskCreate/Get/Update/List and TodoWrite tracking tools | Skill anchor: foreground subagent retained tracking tools attach to subagent capability |
| Capability | 归类为 | Changelog fix: Workflow tool subagent restarted from original prompt after a mid-response stalled connection | 类到实例的层级归类关系，供按类查询其全部实例 |
| 子代理编排 | 集成 | Changelog fix: Workflow tool subagent restarted from original prompt after a mid-response stalled connection | Capability anchor: workflow subagent stalled-connection recovery attaches to subagent capability |
| Capability | 归类为 | loop.md customizes the bare /loop default maintenance prompt | Capability anchor: loop.md default prompt attaches to session /loop scheduling |
| PermissionBoundary | 归类为 | One-shot scheduled reminder may run up to 90 seconds before the :00 or :30 slot | Permission boundary: one-shot cron early-run timing scope |
| PermissionBoundary | 归类为 | Recurring scheduled task expires after 30 days and performs one final firing before deleting itself | Permission boundary: recurring cron expiry and self-deletion scope |
| Capability | 归类为 | availableModels allowlist coverage differs by delivery mechanism across CLI, IDE, desktop, web, mobile, cloud and SDK surfaces | Managed model policy anchor: allowlist surface coverage |
| PermissionBoundary | 归类为 | enforceAvailableModels extends the availableModels allowlist to the Default model option | Managed policy boundary: Default-model allowlist enforcement |
| Capability | 归类为 | Automatic content-based fallback for classifier-flagged requests | Fallback model anchor: separate content-based automatic fallback |
| Capability | 归类为 | Subagent and teammate effort level follows explicit setting, otherwise the main conversation model level | Subagent anchor: explicit versus inherited effort level |
| Capability | 归类为 | Adaptive reasoning chooses thinking per step; fixed thinking budgets are a separate configuration mode | Model service anchor: adaptive reasoning versus fixed thinking budget boundary |
| CLI 会话内 /loop 轮询 | 集成 | loop.md customizes the bare /loop default maintenance prompt | Capability anchor: loop.md default prompt attaches to session /loop scheduling |
| CronCreate 会话内定时任务创建工具 | 受边界约束 | One-shot scheduled reminder may run up to 90 seconds before the :00 or :30 slot | Permission boundary: one-shot cron early-run timing scope |
| CronCreate 会话内定时任务创建工具 | 受边界约束 | Recurring scheduled task expires after 30 days and performs one final firing before deleting itself | Permission boundary: recurring cron expiry and self-deletion scope |
| 托管模型锁定 availableModels / deniedModels | 集成 | availableModels allowlist coverage differs by delivery mechanism across CLI, IDE, desktop, web, mobile, cloud and SDK surfaces | Managed model policy anchor: allowlist surface coverage |
| 托管模型锁定 availableModels / deniedModels | 受边界约束 | enforceAvailableModels extends the availableModels allowlist to the Default model option | Managed policy boundary: Default-model allowlist enforcement |
| fallbackModel 有序回退模型链 | 集成 | Automatic content-based fallback for classifier-flagged requests | Fallback model anchor: separate content-based automatic fallback |
| 子代理编排 | 集成 | Subagent and teammate effort level follows explicit setting, otherwise the main conversation model level | Subagent anchor: explicit versus inherited effort level |
| Claude Model / Managed Model Channel | 集成 | Adaptive reasoning chooses thinking per step; fixed thinking budgets are a separate configuration mode | Model service anchor: adaptive reasoning versus fixed thinking budget boundary |

## 边界规则

| 边界 ID | 名称 | 左侧 | 右侧 | 规则 | 风险 |
| --- | --- | --- | --- | --- | --- |
| B01 | CLI 源码与二进制边界 | anthropics/claude-code 公开仓库、npm 包装层 | Claude Code CLI 编译二进制 / 专有运行逻辑 | 公开仓库可读、可提 Issue；不能假定获得 Fork、修改、再分发权利。 | 把公开仓库误判为开源源码；复制历史泄露片段到自有项目。 |
| B02 | Agent SDK 包装层与专有二进制边界 | Python/TypeScript Agent SDK 仓库包装代码 | Claude Code CLI 二进制、模型服务、Anthropic 商标 | SDK 包装层许可证不得自动扩展到捆绑二进制、模型服务和品牌元素。 | 将 MIT 包装层许可误认为整个 Agent 栈可自由商用和再分发。 |
| B03 | Agent SDK 与 Client SDK 边界 | Agent SDK：代理循环、工具、权限、会话、子代理、MCP | Client SDK：直接 Claude API 访问；工具循环由调用方实现 | 选择架构时不能用 Client SDK 替代完整 Agent harness。 | 低估代理编排、上下文管理和权限闸门的自研成本。 |
| B04 | MCP 客户端与外部工具边界 | Claude Code / Agent SDK 作为 MCP Client | MCP Server、外部数据源、内部工单或自定义工具 | 通过 Resources/Tools/Prompts 等标准对象交换上下文与动作；权限和敏感数据由双方策略控制。 | 过度授权 MCP Server 访问仓库密钥、用户隐私或生产系统。 |
| B05 | CI Runner 与模型服务边界 | GitHub Runner / 自托管 Runner、仓库权限、触发用户身份 | Anthropic API、Bedrock、Vertex AI、Foundry 模型端点 | 按最小权限授予仓库读写；API Key/OAuth/身份联邦按所选认证方式保管；限制机器人触发循环。 | 泄漏静态密钥；机器人循环触发；CI 任务越权改代码或评论。 |
| B06 | 模型权重与可自托管边界 | Claude Code CLI、SDK、Action、MCP 等应用层组件 | Claude 模型权重与托管模型服务 | 模型权重未公开；Claude Code 不能脱离模型 API 或合规模型通道完全自托管。 | 规划纯本地离线部署时忽略模型授权和网络依赖。 |
| B07 | 许可证过渡边界（MCP） | 历史 MIT 代码与旧 SDK 版本 | 新 Apache-2.0 代码、规范贡献、CC-BY-4.0 文档 | 未取得再许可同意的旧代码仍保留 MIT；新增贡献按项目 LICENSE 过渡规则处理。 | 混用许可证导致依赖审计错误或再分发不合规。 |
| B08 | 社区逆向来源收录红线 | 社区文章/泄露镜像/逆向仓库中讨论到的主题名称与公开结论 | 内部源码结构、未公开算法实现、密钥/签名常量、绕过步骤、未发布模型代号细节 | 社区来源标记 unverified-community-source；只记主题、边界与可信度；可核实关系才连线；细节缺失不可追溯则不入库；不把推测写成官方事实 | 混淆官方公开能力与内部传闻；引用未核实条目导致判断错误；收录受限实现细节带来合规风险 |
| B09 | 公开文档证据边界（AI 工具生态） | 本体收录的厂商、模型、代理、协议、SDK、产品形态、公开能力和来源链接 | 未公开内部实现、私有提示词、权重细节、训练数据、闭源架构、未发布路线图和未经官方文档证实的性能排名 | 每条生态实例必须保留官方公开文档来源；摘要只陈述文档可支持的产品形态、接入面、协议兼容和公开能力；兼容协议不得被解释为服务条款或许可证等价。 | 把协议兼容、模型选择或厂商目录位置误写成官方认证、性能背书、开源授权或排名推荐；混入私有实现和未公开路线图。 |
