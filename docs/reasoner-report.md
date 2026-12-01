# 本体推理报告

本报告由纯 Python 规则推理模块生成；不调用 LLM、模型 API、向量服务或 GPU。

## 规模与结论

| 项目 | 数值 |
| --- | --- |
| 实例 | 5635 |
| 原始关系 | 11495 |
| 边界规则 | 9 |
| TBox 类 | 32 |
| TBox 关系 | 14 |
| 错误 | 10 |
| 警告 | 10935 |
| 重复关系 | 0 |
| 规则推导关系 | 590 |

## 类层级闭包

| 类 | 祖先类 |
| --- | --- |
| APISurface | DeliveryProduct, Product |
| AgentAction | PluginSkill, SoftwareArtifact |
| AgentSDK | IntegrationArtifact, SoftwareArtifact |
| CIIntegration | IntegrationArtifact, SoftwareArtifact |
| Capability | CapabilityRoot |
| CapabilityRoot | — |
| Channel | InteractionProtocol, Protocol |
| ClientSDK | IntegrationArtifact, SoftwareArtifact |
| CodingAgent | DeliveryProduct, Product |
| DeliveryProduct | — |
| HookEvent | PluginSkill, SoftwareArtifact |
| IntegrationArtifact | SoftwareArtifact |
| InteractionProtocol | — |
| MemoryContext | Capability, CapabilityRoot |
| MemoryFile | Capability, CapabilityRoot, MemoryContext |
| ModelService | Capability, CapabilityRoot |
| PermissionBoundary | SecurityBoundary, TrustBoundary |
| PermissionMode | PermissionBoundary, SecurityBoundary, TrustBoundary |
| Plugin | PluginSkill, SoftwareArtifact |
| PluginSkill | SoftwareArtifact |
| Product | DeliveryProduct |
| Protocol | InteractionProtocol |
| RepositoryArtifact | SoftwareArtifact |
| SDKImplementation | IntegrationArtifact, SoftwareArtifact |
| SecurityBoundary | TrustBoundary |
| Session | Capability, CapabilityRoot, MemoryContext |
| Skill | PluginSkill, SoftwareArtifact |
| SoftwareArtifact | — |
| Surface | DeliveryProduct, Product |
| Tool | Capability, CapabilityRoot |
| TrustBoundary | — |
| Vendor | — |

## 错误

| 代码 | 说明 |
| --- | --- |
| instance-of-class-unknown | Unknown TBox class edge source doc_mod_api_ui_status |
| instance-of-target-missing | Instance edge target Capability does not exist |
| instance-of-class-unknown | Unknown TBox class edge source doc_mod_api_model_fork |
| instance-of-target-missing | Instance edge target Capability does not exist |
| instance-of-class-unknown | Unknown TBox class edge source doc_mod_api_process_spawn |
| instance-of-target-missing | Instance edge target Capability does not exist |
| instance-of-class-unknown | Unknown TBox class edge source doc_mod_api_theme_set |
| instance-of-target-missing | Instance edge target Capability does not exist |
| instance-of-class-unknown | Unknown TBox class edge source doc_mod_api_theme_clear |
| instance-of-target-missing | Instance edge target Capability does not exist |

## 域值域警告

| 代码 | 说明 |
| --- | --- |
| relation-domain-mismatch | doc_analytics_team_enterprise_dashboard (Capability) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | doc_marketplace_host_size_timeout_redirect_security_boundary (SecurityBoundary) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | plugin_marketplace (Plugin) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | doc_permission_prompt_comment (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_agent_message (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | cap_workflow_list_run_pointer_and_stop_fix (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_workflow (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | sched_cloud (Capability) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | model_service_claude (ModelService) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | entry_2_1_331_doctor_api_connectivity_section (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | cli_cmd_doctor (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_sdk_session_store_append_required_method (AgentSDK) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | feat_mcp_serve_agent_list (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | mcp_code_as_server (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | session_resume (Session) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_script_json (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_sdk_custom_tool_in_process_server (AgentSDK) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | fix_artifact_design_system_file_list_retained (Tool) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | fix_artifact_org_design_system_missing (Tool) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | improvement_permissions_refuse_unskippable_rule (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | tool_schedule_notify (Capability) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | cap_code_mode (Capability) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | doc_hook_session_start_persist_env_file (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | cap_skills_hooks_memory (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | entry_2_1_316_review_findings_severity_card (Capability) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | cli_cmd_agents_view (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_list_agents (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | sdk_cap_permissions (AgentSDK) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | doc_todo_create_output (AgentSDK) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | doc_sdk_todo_lifecycle_and_progress_watch (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | sa_auto_compact_window_field (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_compact (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | setting_plans_directory (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | perm_plan (PermissionMode) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | cfg_project_local (Capability) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | setting_remote_startup (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | chan_remote_control (Product) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | entry_runner_registration_lifecycle_metrics (CIIntegration) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | cmd_setup_vertex_wizard (ModelService) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | env_google_cloud_workspace (Capability) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | fix_interrupted_reply_duplicate_message (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_transcript (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | wf_research_delegation_recipe (Skill) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | wf_delegate_research_subagents (Skill) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_stream_partial_structured_output_unvalidated_chunks (AgentSDK) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | adoption_communications_prompt_templates (IntegrationArtifact) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | skill_workflow (Skill) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_sdk_ts_fork_session (AgentSDK) as delegates_to source does not match TBox domain CodingAgent |
| relation-range-mismatch | session_branch (Session) as delegates_to target does not match TBox range Product |
| relation-domain-mismatch | boundary_network (SecurityBoundary) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | doc_legal_security_vulnerability_reporting_hackerone_boundary (SecurityBoundary) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | wf_notes_vault (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | mem_claude_md (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | claude_code_action (CIIntegration) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | entry_2_1_332_upgrade_offer_omitted_model_admin_available_list (ModelService) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | provider_mantle (ModelService) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | entry_2_1_332_desktop_ignores_short_auto_compact_window_setting (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | surface_desktop (Surface) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | feat_stream_json_startup_deferred_mcp_arrive_later (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_script_json (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | setting_repo_key_trust_gate (Capability) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | env_nonstreaming_timeout_retries (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_compact (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | cap_fork_subagent_permission_mode_inherited (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | entry_2_1_332_resumed_session_early_messages_notice (Session) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_resume (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | cap_subagents (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | env_subagent_max_spawn_depth (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_hook_io_exit_code_contract (HookEvent) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | hook_decision_output_format_compat (HookEvent) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | mem_env_additional_dirs_claude_md (MemoryFile) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | doc_env_automount_roots_skip (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_plugin_uninstall_keep_data_boundary (Plugin) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | doc_plugin_install_scope_user_project_local (Plugin) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | skill_disallowed_tools (Skill) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | setting_file_checkpointing_enabled (Session) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_checkpoint (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | fix_remote_control_off_explanation_missing_list (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | chan_remote_control (Product) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | feat_mods (Capability) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | doc_mod_tool_offer_event (HookEvent) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | feat_mods (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | hook_pretooluse_serialize_block (HookEvent) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | hook_pre_tool_use (HookEvent) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | entry_2_1_332_self_hosted_runner_fixed_configure_git_sometimes_reporting_a_hung_git_ (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | feat_auto_mode_default_start (PermissionMode) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | fix_sandbox_temp_disk_full_command_start (SecurityBoundary) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | doc_mod_tool_call_pending_approval (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | entry_2_1_332_runner_configure_git_hung_git_version_path (CIIntegration) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | improve_model_switch_preserve_effort (ModelService) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | set_model_settings (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | entry_2_1_332_cyber_verification_access_tier (Surface) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | surface_desktop (Surface) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | mcp_managed_config (Capability) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | doc_cloud_env_setup_script_cache (IntegrationArtifact) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | feat_cloud_session_first_turn_mcp (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | entry_2_1_332_fixed_temp_folders_piling_up_in_claude_plugins_cache_when_a_downloaded (Plugin) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | entry_2_1_289_plugin_marketplace_sparse_git_subdir_http_fix (Plugin) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | entry_2_1_332_cjk_prompt_suggestion_filter (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_slack_retired_replacement_plans (Channel) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | doc_web_cloud_session_parallel_repo_clone_non_steered_tasks (Product) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_auth_credential_resolution_order (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | doc_auth_api_key_helper_timing_boundary (SecurityBoundary) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | env_custom_request_headers (Capability) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | model_service_claude (ModelService) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | setting_deny_instead_prompting (PermissionMode) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | doc_approvals_builtin_code_review_classifier (CIIntegration) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | entry_2_1_332_cloud_scheduled_task_rename_terms (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | feat_cloud_scheduled_task_rename (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | setting_emoji_completion_enabled (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | settings_user (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | cap_subagents (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | env_max_agentic_turns (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | mcp_wait_tool (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_mcp_wait (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_checkpoint_guide_summary_preserves_files_and_transcript (Session) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | checkpoint_rewind_actions (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | feat_mods (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | doc_mod_events_hook_next_retry_answer (HookEvent) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | fix_auth_status_console_api_key_label (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | cli_cmd_auth_login (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | settings_cloud_repo_keys (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | settings_cloud_session_scope (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | setting_strict_plugin_only_customization_mcp (SecurityBoundary) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | doc_mobile_dispatch_message_task_boundary (Channel) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | chan_dispatch (Product) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | entry_2_1_332_cloud_session_mid_session_repo_skills_plugins_claude_md (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | feat_cloud_session_first_turn_mcp (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | entry_2_1_332_plugin_installed_json_invalid_record_recovery (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_plugin_skill (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_goal_evaluator_small_fast_model_no_tools (Capability) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | bp_goal_condition (Capability) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | mcp_server_scope (Protocol) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | mcp_scope_project_file (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_team_file_ownership_conflict_boundary (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | team_task_list (Capability) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | doc_tool_search_catalog_context_budget (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_tool_search (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_sdk_python_rename_session (AgentSDK) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | agent_sdk_python (AgentSDK) as exposes source does not match TBox domain Product |
| relation-range-mismatch | doc_sdk_file_checkpoint_rewind_method (AgentSDK) as exposes target does not match TBox range Capability |
| relation-domain-mismatch | doc_plugin_unused_recently_threshold_local_machine_signal (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | plugin_cost_usage_measurement (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | session_held_message_always_deliver (Session) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_picker (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | fix_telemetry_variable_startup_notice (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | settings_managed (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | cli_restricted_mode (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | tool_suggest_plugin_install (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | plugin_bundle (Plugin) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | fix_notebook_edit_cell_attachment_refused (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_notebook_edit (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | otel_desktop_service_name (IntegrationArtifact) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | doc_sdk_session_store_adapter_retention_boundary (SecurityBoundary) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | doc_sdk_sessionstore_external_adapter (AgentSDK) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | chan_permission_relay (Capability) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | fix_ssh_passphrase_new_host_prompt_worktree_teleport (SecurityBoundary) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | doc_session_plaintext_jsonl_transcript_disk_record (Session) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | entry_2_1_332_empty_session_background_transcript_load (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | team_mailbox (Capability) as communicates_with source does not match TBox domain Product |
| relation-range-mismatch | team_teammate (Capability) as communicates_with target does not match TBox range Product |
| relation-domain-mismatch | sdk_cap_permissions (AgentSDK) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | doc_sdk_can_use_tool_shadowed_warning (PermissionBoundary) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | mem_agents_md (MemoryFile) as connects_via source does not match TBox domain Product |
| relation-range-mismatch | mem_claude_md (Capability) as connects_via target does not match TBox range Protocol |
| relation-domain-mismatch | doc_network_proxy_authorization_source (SecurityBoundary) as constrained_by source does not match TBox domain Product |
| relation-domain-mismatch | sdk_genai_csharp (ClientSDK) as depends_on source does not match TBox domain Product |
| relation-range-mismatch | model_gemini_series (ModelService) as depends_on target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | skill_effort_override (Skill) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | model_service_claude (ModelService) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | setting_policy_helper_timeout_ms (PermissionBoundary) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | setting_policy_helper_executable (PermissionBoundary) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_sdk_session_store_relational_document_adapter (RepositoryArtifact) as depends_on source does not match TBox domain Product |
| relation-domain-mismatch | doc_settings_team_shared_personal_boundary (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | settings_project_local (Capability) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | doc_perm_shell_redirection_target_check (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | tool_file_edit (Capability) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | fix_code_mode_resume_last_reply_after_script_stop (Session) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | session_resume (Session) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | tool_search_files (Capability) as exposes source does not match TBox domain Product |
| relation-domain-mismatch | doc_agent_view_configuration_flag_propagation_boundary (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | surface_vscode (Surface) as exposes target does not match TBox range Capability |
| relation-domain-mismatch | fix_bare_session_login_credential_hint (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | cli_cmd_auth_login (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | setting_copy_on_select (MemoryFile) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | settings_state_dotclaude (MemoryFile) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | feat_subagent_omit_claude_md (Capability) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | sa_agent_definition (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | env_ax_prepark_ms (IntegrationArtifact) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | settings_env_var_pair (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | agent_sdk_python (AgentSDK) as exposes source does not match TBox domain Product |
| relation-range-mismatch | doc_sdk_python_text_block (AgentSDK) as exposes target does not match TBox range Capability |
| relation-domain-mismatch | sdk_stream_response (AgentSDK) as integrates_with source does not match TBox domain Product |
| relation-domain-mismatch | doc_settings_broken_file_error_warning_modes (PermissionBoundary) as constrained_by source does not match TBox domain Product |
| relation-range-mismatch | settings_strict_json (Capability) as constrained_by target does not match TBox range SecurityBoundary |
| relation-domain-mismatch | improvement_glob_parallel_windows_many_cores (Tool) as integrates_with source does not match TBox domain Product |
| relation-range-mismatch | tool_glob (Tool) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-range-mismatch | cap_subagents (Capability) as integrates_with target does not match TBox range IntegrationArtifact |
| relation-domain-mismatch | doc_claude_approvals_policy_file (RepositoryArtifact) as constrained_by source does not match TBox domain Product |
仅展示前 200 条；完整明细见 `reasoner_report.json`。

## 规则推导样例

| 来源 | 关系 | 目标 | 规则 |
| --- | --- | --- | --- |
| ByteDance · Doubao / Volcengine Ark | offers | Doubao Model Service on Volcengine Ark | vendor-offers-model-service |
| OpenAI | offers | OpenAI Realtime 语音模型系列（GPT-Realtime / GPT-Live-1） | vendor-offers-model-service |
| Alibaba Cloud Model Studio · Qwen | offers | Qwen3 Open-Weight Model Series | vendor-offers-model-service |
| Alibaba Cloud Model Studio · Qwen | offers | Qwen Model Service on DashScope / Model Studio | vendor-offers-model-service |
| Alibaba Cloud Model Studio · Qwen | offers | Qwen-VL Multimodal Model Family | vendor-offers-model-service |
| MiniMax | offers | MiniMax M-Series Model Service | vendor-offers-model-service |
| xAI · Grok | offers | xAI Grok Model Service | vendor-offers-model-service |
| Meta AI · Llama | offers | Meta Llama Model Service | vendor-offers-model-service |
| Cohere | offers | Cohere Model Service | vendor-offers-model-service |
| Tencent Cloud · Hunyuan | offers | Tencent Hunyuan Model Service | vendor-offers-model-service |
| Mistral AI | offers | Mistral AI Model Service | vendor-offers-model-service |
| Google AI / Gemini | offers | Google Gemini Model Service | vendor-offers-model-service |
| Amazon Web Services · Bedrock / Nova | offers | Amazon Bedrock / Nova Model Service | vendor-offers-model-service |
| Moonshot AI · Kimi | offers | Kimi Model Service | vendor-offers-model-service |
| OpenAI | offers | OpenAI GPT / Codex Model Service | vendor-offers-model-service |
| Zhipu AI · GLM | offers | GLM Model Service on Zhipu Open Platform | vendor-offers-model-service |
| Anthropic | offers | Claude Model / Managed Model Channel | vendor-offers-model-service |
| DeepSeek | offers | DeepSeek Model Service | vendor-offers-model-service |
| Google AI / Gemini | offers | Nano Banana image generation/editing family | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini Embedding model family | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini Robotics ER embodied reasoning model | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini Deep Research agentic model | vendor-offers-model-service |
| Google AI / Gemini | offers | Antigravity managed agent model | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini Live API audio model family | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini TTS text-to-speech model family | vendor-offers-model-service |
| OpenAI | offers | OpenAI GPT-5 Model Series | vendor-offers-model-service |
| OpenAI | offers | OpenAI Embedding Model Service | vendor-offers-model-service |
| OpenAI | offers | OpenAI Image Generation Model Service (DALL·E family) | vendor-offers-model-service |
| Alibaba Cloud Model Studio · Qwen | offers | Qwen Embedding & Rerank Model Family (DashScope / Model Studio) | vendor-offers-model-service |
| Alibaba Cloud Model Studio · Qwen | offers | Qwen-Audio Speech Model Family (ASR / TTS / Realtime Speech-to-Speech) | vendor-offers-model-service |
| Alibaba Cloud Model Studio · Qwen | offers | Qwen Omni Multimodal Model Family (Text / Image / Audio / Video) | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini 2.5 Pro model family | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini 2.5 Flash model family | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini 2.5 Flash-Lite model family | vendor-offers-model-service |
| OpenAI | offers | OpenAI o3 Reasoning Model Series | vendor-offers-model-service |
| OpenAI | offers | OpenAI o4-mini Reasoning Model | vendor-offers-model-service |
| OpenAI | offers | OpenAI gpt-oss Open-Weight Reasoning Models | vendor-offers-model-service |
| Microsoft Foundry default model moved to Sonnet 5.5; deploy claude-sonnet-5-5 or set ANTHROPIC_DEFAULT_SONNET_MODEL (2.1.332) | offers | Claude Model / Managed Model Channel | vendor-offers-model-service |
| --model default and Default pick step to older unavailable model; auto mode steps only to an available model (2.1.332) | offers | Claude Model / Managed Model Channel | vendor-offers-model-service |
| Claude apps gateway error names unavailable model ID rejected by Bedrock; gateway log records sent ID (2.1.331) | offers | Claude Model / Managed Model Channel | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini 3 Flash model family | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini 3.1 Pro model family | vendor-offers-model-service |
| Alibaba Cloud Model Studio · Qwen | offers | Qwen3-Coder Open-Weight Code Model Series (QwenLM) | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini 3.5 Flash model family | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini 3.5 Flash-Lite model family | vendor-offers-model-service |
| OpenAI | offers | OpenAI o1 Reasoning Model Series（o1 / o1-pro 推理模型） | vendor-offers-model-service |
| OpenAI | offers | OpenAI Speech-to-Text Transcription Models（gpt-4o-transcribe / gpt-4o-mini-transcribe / whisper-1） | vendor-offers-model-service |
| OpenAI | offers | OpenAI Text-to-Speech Model（gpt-4o-mini-tts） | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini Transcribe speech-to-text model family | vendor-offers-model-service |
| Google AI / Gemini | offers | Gemini Live Translate real-time speech-to-speech translation model | vendor-offers-model-service |
