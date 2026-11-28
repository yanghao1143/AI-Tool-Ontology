# 本体推理报告

本报告由纯 Python 规则推理模块生成；不调用 LLM、模型 API、向量服务或 GPU。

## 规模与结论

| 项目 | 数值 |
| --- | --- |
| 实例 | 1827 |
| 原始关系 | 3400 |
| 边界规则 | 9 |
| TBox 类 | 26 |
| TBox 关系 | 14 |
| 错误 | 0 |
| 警告 | 3629 |
| 重复关系 | 0 |
| 规则推导关系 | 410 |

## 类层级闭包

| 类 | 祖先类 |
| --- | --- |
| APISurface | Product |
| AgentSDK | IntegrationArtifact, RepositoryArtifact |
| CIIntegration | IntegrationArtifact, RepositoryArtifact |
| Capability | — |
| Channel | Protocol |
| ClientSDK | IntegrationArtifact, RepositoryArtifact |
| CodingAgent | Product |
| HookEvent | PluginSkill, RepositoryArtifact |
| IntegrationArtifact | RepositoryArtifact |
| MemoryContext | Capability |
| MemoryFile | Capability, MemoryContext |
| ModelService | Capability |
| PermissionBoundary | SecurityBoundary |
| PermissionMode | PermissionBoundary, SecurityBoundary |
| Plugin | PluginSkill, RepositoryArtifact |
| PluginSkill | RepositoryArtifact |
| Product | — |
| Protocol | — |
| RepositoryArtifact | — |
| SDKImplementation | IntegrationArtifact, RepositoryArtifact |
| SecurityBoundary | — |
| Session | Capability, MemoryContext |
| Skill | PluginSkill, RepositoryArtifact |
| Surface | Product |
| Tool | Capability |
| Vendor | RepositoryArtifact |

## 错误

无阻断错误。

## 域值域警告

| 代码 | 说明 |
| --- | --- |
| relation-range-mismatch | claude_code_ide_extensions (Product) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | model_service_claude (ModelService) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | claude_code_cli (Product) as bundles source does not match TBox domain IntegrationArtifact |
| relation-domain-mismatch | npm_claude_code (RepositoryArtifact) as bundles source does not match TBox domain IntegrationArtifact |
| relation-range-mismatch | claude_code_cli (Product) as bundles target does not match TBox range RepositoryArtifact |
| relation-range-mismatch | claude_code_cli (Product) as implements target does not match TBox range Protocol |
| relation-range-mismatch | claude_code_cli (Product) as bundles target does not match TBox range RepositoryArtifact |
| relation-domain-mismatch | agent_sdk_python (AgentSDK) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | model_service_claude (ModelService) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | agent_sdk_python (AgentSDK) as connects_via source does not match TBox domain Product |
| relation-domain-mismatch | agent_sdk_python (AgentSDK) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | claude_code_cli (Product) as implements target does not match TBox range Protocol |
| relation-range-mismatch | claude_code_cli (Product) as bundles target does not match TBox range RepositoryArtifact |
| relation-domain-mismatch | agent_sdk_typescript (AgentSDK) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | model_service_claude (ModelService) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | agent_sdk_typescript (AgentSDK) as connects_via source does not match TBox domain Product |
| relation-domain-mismatch | agent_sdk_typescript (AgentSDK) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | client_sdk_python_typescript (ClientSDK) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | model_service_claude (ModelService) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | client_sdk_python_typescript (ClientSDK) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | model_service_claude (ModelService) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | client_sdk_python_typescript (ClientSDK) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | agent_sdk_python (AgentSDK) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | agent_sdk_typescript (AgentSDK) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | claude_code_action (CIIntegration) as delegates_to source does not match TBox domain CodingAgent |
| relation-domain-mismatch | claude_code_action (CIIntegration) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | model_service_claude (ModelService) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | claude_code_action (CIIntegration) as connects_via source does not match TBox domain Product |
| relation-domain-mismatch | claude_code_action (CIIntegration) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | claude_code_action (CIIntegration) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | claude_code_action (CIIntegration) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | repo_claude_code (RepositoryArtifact) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | boundary_license (SecurityBoundary) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | boundary_permission_sandbox (SecurityBoundary) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | mem_claude_md (Capability) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | mem_auto_memory (Capability) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | ctx_session_transcript (Capability) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | mem_claude_md (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | ctx_compact_clear (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | ctx_session_transcript (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_file_read (Capability) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | ctx_session_transcript (Capability) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_file_edit (Capability) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | tool_shell (Capability) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | tool_search_files (Capability) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | tool_web (Capability) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | tool_agent_message (Capability) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | tool_mcp_resources (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | mcp_protocol (Protocol) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | hook_lifecycle (Capability) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | mem_claude_md (Capability) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | mem_auto_memory (Capability) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | surface_terminal (Surface) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | surface_vscode (Surface) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | surface_jetbrains (Surface) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | surface_desktop (Surface) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | surface_web (Surface) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | session_transcript (Session) as delegates_to source does not match TBox domain CodingAgent |
| relation-range-mismatch | session_resume (Session) as delegates_to target does not match TBox range Product |
| relation-domain-mismatch | session_branch (Session) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | session_transcript (Session) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | session_compact (Session) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | ctx_session_transcript (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | session_clear (Session) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | ctx_session_transcript (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | perm_manual (PermissionMode) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | hook_pre_tool_use (HookEvent) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | perm_auto (PermissionMode) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | hook_permission (HookEvent) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | perm_plan (PermissionMode) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | hook_session_start (HookEvent) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_transcript (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | hook_pre_tool_use (HookEvent) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_agent_message (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | hook_post_tool_use (HookEvent) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_monitor (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | skill_workflow (Skill) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | plugin_bundle (Plugin) as bundles source does not match TBox domain IntegrationArtifact |
| relation-domain-mismatch | plugin_bundle (Plugin) as bundles source does not match TBox domain IntegrationArtifact |
| relation-range-mismatch | hook_lifecycle (Capability) as bundles target does not match TBox range RepositoryArtifact |
| relation-domain-mismatch | mem_agents_md (MemoryFile) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | mem_claude_md (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | mem_local_md (MemoryFile) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | mem_claude_md (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | mem_topic_file (MemoryFile) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | mem_auto_memory (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | tool_artifact (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_schedule_notify (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_ask_user (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_agent_message (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_lsp (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_file_read (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_monitor (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_shell (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_task (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_agent_message (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_workflow (Tool) as delegates_to source does not match TBox domain CodingAgent |
| relation-range-mismatch | cap_subagents (Capability) as delegates_to target does not match TBox range Product |
| relation-domain-mismatch | tool_cron_remote (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_schedule_notify (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_send_message (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_agent_message (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_list_agents (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_agent_message (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_mcp_wait (Tool) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | tool_mcp_resources (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | claude_code_action (CIIntegration) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | sched_cloud (Capability) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | model_service_claude (ModelService) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | sched_desktop (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | sched_loop (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | action_interactive (Capability) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | action_automation (Capability) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | tool_list_mcp_resources (Tool) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | tool_mcp_resources (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | tool_read_mcp_resource (Tool) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | tool_mcp_resources (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | tool_report_findings (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_agent_message (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_schedule_wakeup (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | sched_loop (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_search_plugins (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_search_skills (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_subagent_handback (Tool) as delegates_to source does not match TBox domain CodingAgent |
| relation-range-mismatch | cap_subagents (Capability) as delegates_to target does not match TBox range Product |
| relation-domain-mismatch | tool_task_get (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_task (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_task_output (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_task (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_tool_search (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_mcp_resources (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_end_conversation (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | hook_lifecycle (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | perm_bypass (PermissionMode) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | hook_user_prompt (HookEvent) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | hook_lifecycle (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | hook_file_changed (HookEvent) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_file_read (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | hook_pre_skill_shell (HookEvent) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | claude_code_cli (Product) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | claude_code_cli (Product) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_enter_worktree (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plan_worktree (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_exit_worktree (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plan_worktree (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_enter_worktree (Tool) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | cap_git_workflow (Capability) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_repl (Tool) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | tool_send_feedback (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_agent_message (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_send_user_file (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_artifact (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_share_onboarding (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_suggest_plugin (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_suggest_skills (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | model_service_claude (ModelService) as depends_on target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | claude_code_cli (Product) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_bash (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_monitor (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_bash (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_agent_message (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_glob (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | cap_codebase_understanding (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_grep (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | cap_codebase_understanding (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_list_plugins (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_list_skills (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_push_notification (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_schedule_notify (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_skill_exec (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_task_create (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_task (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_task_list (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_task (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_task_stop (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_task (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_task_update (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_task (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_todo_write (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_task (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | settings_user (Capability) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | mem_claude_md (Capability) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | settings_project_shared (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | settings_project_local (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | settings_precedence (Capability) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | tool_power_shell (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_bash (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_notebook_edit (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_file_edit (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_propose_skills (Tool) as integrates_with source does not match TBox domain Product |
仅展示前 200 条；完整明细见 `reasoner_report.json`。

## 规则推导样例

| 来源 | 关系 | 目标 | 规则 |
| --- | --- | --- | --- |
| OpenAI | offers | OpenAI GPT / Codex Model Service | vendor-offers-model-service |
| Anthropic | offers | Claude Model / Managed Model Channel | vendor-offers-model-service |
| Google AI / Gemini | offers | Google Gemini Model Service | vendor-offers-model-service |
| Moonshot AI · Kimi | offers | Kimi Model Service | vendor-offers-model-service |
| Alibaba Cloud Model Studio · Qwen | offers | Qwen Model Service on DashScope / Model Studio | vendor-offers-model-service |
| DeepSeek | offers | DeepSeek Model Service | vendor-offers-model-service |
| Zhipu AI · GLM | offers | GLM Model Service on Zhipu Open Platform | vendor-offers-model-service |
| Tencent Cloud · Hunyuan | offers | Tencent Hunyuan Model Service | vendor-offers-model-service |
| MiniMax | offers | MiniMax M-Series Model Service | vendor-offers-model-service |
| ByteDance · Doubao / Volcengine Ark | offers | Doubao Model Service on Volcengine Ark | vendor-offers-model-service |
| Meta AI · Llama | offers | Meta Llama Model Service | vendor-offers-model-service |
| Mistral AI | offers | Mistral AI Model Service | vendor-offers-model-service |
| xAI · Grok | offers | xAI Grok Model Service | vendor-offers-model-service |
| Cohere | offers | Cohere Model Service | vendor-offers-model-service |
| Amazon Web Services · Bedrock / Nova | offers | Amazon Bedrock / Nova Model Service | vendor-offers-model-service |
| OpenAI GPT / Codex Model Service | communicates_with | OpenAI Codex Agent Surfaces | agent-uses-model-backend |
| Google Gemini Model Service | communicates_with | Gemini CLI | agent-uses-model-backend |
| Managed Agents 托管代理 | communicates_with | Agent SDK / CLI / Client SDK / Managed Agents 选型比较 | agent-uses-model-backend |
| Claude Code CLI | integrates_with | MCP TypeScript SDK | agent-uses-protocol-implementation |
| Claude Code CLI | integrates_with | MCP Python SDK | agent-uses-protocol-implementation |
| Claude Code CLI | integrates_with | MCP client runtime v1 and v2 selection by SDK generation and protocol revision | agent-uses-protocol-implementation |
| Claude Code CLI | integrates_with | MCP server author task capability negotiation in _meta clientCapabilities | agent-uses-protocol-implementation |
| Claude Agent SDK (Python wrapper) | integrates_with | MCP TypeScript SDK | agent-uses-protocol-implementation |
| Claude Agent SDK (Python wrapper) | integrates_with | MCP Python SDK | agent-uses-protocol-implementation |
| Claude Agent SDK (Python wrapper) | integrates_with | MCP client runtime v1 and v2 selection by SDK generation and protocol revision | agent-uses-protocol-implementation |
| Claude Agent SDK (Python wrapper) | integrates_with | MCP server author task capability negotiation in _meta clientCapabilities | agent-uses-protocol-implementation |
| Claude Agent SDK (TypeScript) | integrates_with | MCP TypeScript SDK | agent-uses-protocol-implementation |
| Claude Agent SDK (TypeScript) | integrates_with | MCP Python SDK | agent-uses-protocol-implementation |
| Claude Agent SDK (TypeScript) | integrates_with | MCP client runtime v1 and v2 selection by SDK generation and protocol revision | agent-uses-protocol-implementation |
| Claude Agent SDK (TypeScript) | integrates_with | MCP server author task capability negotiation in _meta clientCapabilities | agent-uses-protocol-implementation |
| anthropics/claude-code-action | integrates_with | MCP TypeScript SDK | agent-uses-protocol-implementation |
| anthropics/claude-code-action | integrates_with | MCP Python SDK | agent-uses-protocol-implementation |
| anthropics/claude-code-action | integrates_with | MCP client runtime v1 and v2 selection by SDK generation and protocol revision | agent-uses-protocol-implementation |
| anthropics/claude-code-action | integrates_with | MCP server author task capability negotiation in _meta clientCapabilities | agent-uses-protocol-implementation |
| Channels 事件接入通道 | integrates_with | MCP TypeScript SDK | agent-uses-protocol-implementation |
| Channels 事件接入通道 | integrates_with | MCP Python SDK | agent-uses-protocol-implementation |
| Channels 事件接入通道 | integrates_with | MCP client runtime v1 and v2 selection by SDK generation and protocol revision | agent-uses-protocol-implementation |
| Channels 事件接入通道 | integrates_with | MCP server author task capability negotiation in _meta clientCapabilities | agent-uses-protocol-implementation |
| CLI 子进程调用模式（-p / JSON 输出） | integrates_with | MCP TypeScript SDK | agent-uses-protocol-implementation |
| CLI 子进程调用模式（-p / JSON 输出） | integrates_with | MCP Python SDK | agent-uses-protocol-implementation |
| CLI 子进程调用模式（-p / JSON 输出） | integrates_with | MCP client runtime v1 and v2 selection by SDK generation and protocol revision | agent-uses-protocol-implementation |
| CLI 子进程调用模式（-p / JSON 输出） | integrates_with | MCP server author task capability negotiation in _meta clientCapabilities | agent-uses-protocol-implementation |
| MCP 断线通知与自动重连放弃提示 | integrates_with | MCP TypeScript SDK | agent-uses-protocol-implementation |
| MCP 断线通知与自动重连放弃提示 | integrates_with | MCP Python SDK | agent-uses-protocol-implementation |
| MCP 断线通知与自动重连放弃提示 | integrates_with | MCP client runtime v1 and v2 selection by SDK generation and protocol revision | agent-uses-protocol-implementation |
| MCP 断线通知与自动重连放弃提示 | integrates_with | MCP server author task capability negotiation in _meta clientCapabilities | agent-uses-protocol-implementation |
| MCP stdio 本地进程传输 | integrates_with | MCP TypeScript SDK | agent-uses-protocol-implementation |
| MCP stdio 本地进程传输 | integrates_with | MCP Python SDK | agent-uses-protocol-implementation |
| MCP stdio 本地进程传输 | integrates_with | MCP client runtime v1 and v2 selection by SDK generation and protocol revision | agent-uses-protocol-implementation |
| MCP stdio 本地进程传输 | integrates_with | MCP server author task capability negotiation in _meta clientCapabilities | agent-uses-protocol-implementation |
