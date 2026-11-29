import json, re, sys, os
PATH='claude_code_ontology.json'
o=json.load(open(PATH,encoding='utf-8'))
existing={i['id'] for i in o['instances']}
rel_trip={(r['source_id'],r['relation'],r['target_id']) for r in o['relations']}

# (id, var, anchor, summary_cn, relation)
ITEMS=[
 ('env_stream_idle_timeout_ms','CLAUDE_STREAM_IDLE_TIMEOUT_MS','session_compact',
  '环境变量：事件级与字节级流式空闲看门狗关闭停滞连接前的空闲超时（毫秒）；显式设置下限 300000（5 分钟），更低值被静默钳制，以吸收扩展思考停顿与代理缓冲。','integrates_with'),
 ('env_retry_watchdog_usage_limit_recheck_ms','CLAUDE_CODE_RETRY_WATCHDOG_USAGE_LIMIT_RECHECK_MS','session_compact',
  '环境变量：CLAUDE_CODE_RETRY_WATCHDOG 等待用量限额重置期间，两次“限额是否已解除”检查之间的最小间隔（毫秒）；检查到解除即立即发出请求。','integrates_with'),
 ('env_bash_default_timeout_ms','BASH_DEFAULT_TIMEOUT_MS','tool_bash',
  '环境变量：前台 Bash/PowerShell 工具命令默认超时（毫秒，默认 120000 / 2 分钟）；非值守会话中高于后台默认时限的值会替换后台默认时限。','integrates_with'),
 ('env_bash_max_timeout_ms','BASH_MAX_TIMEOUT_MS','tool_bash',
  '环境变量：模型可为前台 Bash/PowerShell 工具命令设定的最大超时（毫秒，默认 600000 / 10 分钟）；有效上限取该值与 BASH_DEFAULT_TIMEOUT_MS 的较大者。','integrates_with'),
 ('env_glob_timeout_seconds','CLAUDE_CODE_GLOB_TIMEOUT_SECONDS','tool_bash',
  '环境变量：Glob 与 Grep 工具搜索超时（秒）；多数平台默认 20 秒，WSL 默认 60 秒。','integrates_with'),
 ('env_glob_no_ignore','CLAUDE_CODE_GLOB_NO_IGNORE','tool_bash',
  '环境变量：设为 false 使 Glob 工具尊重 .gitignore 规则；默认 Glob 返回全部匹配文件（含被 gitignore 的文件）；不影响 @ 文件自动补全（另有 respectGitignore 设置）。','integrates_with'),
 ('env_glob_hidden','CLAUDE_CODE_GLOB_HIDDEN','tool_bash',
  '环境变量：设为 false 使 Glob 结果排除点文件；默认包含点文件；不影响 @ 文件自动补全、ls、Grep 或 Read。','integrates_with'),
 ('mcp_env_connect_timeout_ms','MCP_CONNECT_TIMEOUT_MS','tool_mcp_resources',
  '环境变量：阻塞式 MCP 启动在快照工具列表前等待连接批次的时长（毫秒，默认 5000）；仅当 MCP_CONNECTION_NONBLOCKING=0 或服务器标记 alwaysLoad: true 时适用；超期服务器在后台继续连接。','integrates_with'),
 ('mcp_env_server_connection_batch_size','MCP_SERVER_CONNECTION_BATCH_SIZE','tool_mcp_resources',
  '环境变量：启动期并行连接的本地 MCP 服务器（stdio）最大数量（默认 3）。','integrates_with'),
 ('mcp_env_remote_server_connection_batch_size','MCP_REMOTE_SERVER_CONNECTION_BATCH_SIZE','tool_mcp_resources',
  '环境变量：启动期并行连接的远程 MCP 服务器（HTTP/SSE）最大数量（默认 20）。','integrates_with'),
 ('mcp_env_discovery_cache','MCP_DISCOVERY_CACHE','tool_mcp_resources',
  '环境变量：开关 MCP 发现缓存；开启后先前使用过的远程 HTTP/SSE 服务器可显示缓存状态，并在首次工具调用时而非启动时连接；默认关闭，除非灰度已为账号开启。','integrates_with'),
 ('mcp_env_discovery_cache_ttl_s','MCP_DISCOVERY_CACHE_TTL_S','tool_mcp_resources',
  '环境变量：未刷新即复用发现缓存条目的秒数（默认 900）；启动时条目超龄仍可复用但后台刷新；超过 MCP_DISCOVERY_CACHE_MAX_STALE_S 后丢弃。','integrates_with'),
 ('mcp_env_discovery_cache_max_stale_s','MCP_DISCOVERY_CACHE_MAX_STALE_S','tool_mcp_resources',
  '环境变量：发现缓存条目最大年龄（秒，默认 14400 / 4 小时）；超龄条目在启动时丢弃并像缓存关闭时一样在启动期连接；取值上限 7 天。','integrates_with'),
 ('mcp_env_tool_timeout','MCP_TOOL_TIMEOUT','tool_mcp_resources',
  '环境变量：MCP 工具执行超时（毫秒，默认 100000000，约 28 小时）；HTTP/SSE/claude.ai 连接器服务器每个请求默认另有 60 秒超时，需把本变量或单服务器超时设到 60000 以上才能提高该请求限额。','integrates_with'),
 ('mcp_env_protocol_negotiation','MCP_PROTOCOL_NEGOTIATION','tool_mcp_resources',
  '环境变量：仅 v2 MCP 客户端运行时使用，控制是否探测服务器的 MCP 协议修订 2026-07-28；legacy 保持所有服务器旧握手，auto 探测支持该版本的服务器类型；未设置时探测但可能跳过部分类型。','integrates_with'),
 ('mcp_env_sdk_generation','MCP_SDK_GENERATION','tool_mcp_resources',
  '环境变量：固定本进程连接 MCP 服务器所使用的 MCP 客户端运行时代际：v1（基于 MCP TypeScript SDK 1.x）或 v2（基于 MCP TypeScript SDK 2.0）；未设置时默认使用 v2。','integrates_with'),
 ('otel_env_log_assistant_responses','OTEL_LOG_ASSISTANT_RESPONSES','tool_mcp_resources',
  '环境变量：设为 1 在 assistant_response OpenTelemetry 日志事件中包含模型响应文本；未设置时沿用 OTEL_LOG_USER_PROMPTS 的取值；设为 0 即使开启用户提示日志也保留响应脱敏。','integrates_with'),
 ('otel_env_log_tool_content','OTEL_LOG_TOOL_CONTENT','tool_mcp_resources',
  '环境变量：设为 1 在 tool.output OpenTelemetry span 事件中包含工具内容；span 属性在各自闸门下携带工具内容；需要 tracing；默认关闭以保护敏感数据。','integrates_with'),
 ('otel_env_log_tool_details','OTEL_LOG_TOOL_DETAILS','tool_mcp_resources',
  '环境变量：设为 1 在 OpenTelemetry 中纳入工具输入参数、MCP 服务器名、用户编写的工作流名、工具失败原始错误串、api_refusal 事件的拒绝类别，以及成本与 token 指标上的真实代理/技能/插件/MCP 服务器名等细节。','integrates_with'),
 ('otel_env_log_user_prompts','OTEL_LOG_USER_PROMPTS','tool_mcp_resources',
  '环境变量：设为 1 在 OpenTelemetry 追踪与日志中包含用户提示文本；默认关闭（提示被脱敏）；可在 shell、用户设置或托管设置中配置。','integrates_with'),
 ('otel_env_metrics_include_repository','OTEL_METRICS_INCLUDE_REPOSITORY','tool_mcp_resources',
  '环境变量：设为 true 用 vcs.* 属性为 OpenTelemetry 指标与事件标注会话仓库（默认排除）；需 Claude Code v2.1.269 或更高版本。','integrates_with'),
 ('otel_env_metrics_include_session_id','OTEL_METRICS_INCLUDE_SESSION_ID','tool_mcp_resources',
  '环境变量：设为 false 将会话 ID 从指标与事件属性中排除（默认包含）。','integrates_with'),
 ('otel_env_metrics_include_version','OTEL_METRICS_INCLUDE_VERSION','tool_mcp_resources',
  '环境变量：设为 true 在指标与事件属性中包含 Claude Code 版本（默认排除）。','integrates_with'),
 ('otel_env_resource_include_host','OTEL_RESOURCE_INCLUDE_HOST','tool_mcp_resources',
  '环境变量：设为 1 将机器名与 ID 作为 host.name、host.id 加入 OpenTelemetry 资源属性（默认排除）；需 Claude Code v2.1.326 或更高版本。','integrates_with'),
 ('env_max_subagent_spawn_depth','CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH','tool_subagent_handback',
  '环境变量：主对话之下允许的子代理层级数量（默认 3）；默认时子代理可再派生自己的子代理，第三层子代理不能继续派生；设 1 关闭嵌套。','integrates_with'),
 ('env_subagent_effort','CLAUDE_CODE_SUBAGENT_EFFORT','tool_subagent_handback',
  '环境变量：子代理与工作流代理的默认 effort 级别：low、medium、high、xhigh 或 max；不适用于 fork、forked 技能或队友；需 Claude Code v2.1.315 或更高版本。','integrates_with'),
 ('env_plugin_dirs','CLAUDE_CODE_PLUGIN_DIRS','tool_plugin_skill',
  '环境变量：为本会话加载的插件目录，每个目录按 --plugin-dir 标志的方式加载；Unix 用 :、Windows 用 ; 分隔多个路径；须为绝对路径或以 ~ 开头，相对路径被跳过；需 Claude Code v2.1.28x 版本。','integrates_with'),
 ('env_plugin_keep_marketplace_on_failure','CLAUDE_CODE_PLUGIN_KEEP_MARKETPLACE_ON_FAILURE','tool_plugin_skill',
  '环境变量：设为 1 在插件市场刷新无法连通或认证远程时，跳过重新克隆并继续使用既有市场检出；适用于离线或气调环境（重新克隆会同样失败）。','integrates_with'),
 ('env_plugin_seed_dir','CLAUDE_CODE_PLUGIN_SEED_DIR','tool_plugin_skill',
  '环境变量：一个或多个只读插件种子目录路径（Unix :、Windows ; 分隔）；用于把预置插件目录打包进容器镜像；Claude Code 启动时从这些目录注册市场并使用预缓存插件。','integrates_with'),
 ('env_disable_prompt_caching_haiku','DISABLE_PROMPT_CACHING_HAIKU','tool_subagent_handback',
  '环境变量：设为 1 为默认 Haiku 模型（无论其在何处运行）关闭提示缓存。','integrates_with'),
 ('env_disable_prompt_caching','DISABLE_PROMPT_CACHING','tool_subagent_handback',
  '环境变量：设为 1 为所有模型关闭提示缓存；优先级高于按模型分别设置的开关。','integrates_with'),
]

added_i=0; added_r=0
new_instances=[]; new_relations=[]
for eid,var,anchor,summary,rel in ITEMS:
    if eid in existing: continue
    inst={'id':eid,'class':'Capability','label':f'{var} {summary.split("：")[0]}',
          'license_status':'configuration-documentation','summary':summary}
    new_instances.append(inst); existing.add(eid)
    trip=(eid,rel,anchor)
    if trip not in rel_trip:
        new_relations.append({'source_id':eid,'source_label':inst['label'],'relation':rel,
            'relation_label':'集成','target_id':anchor,'channel_or_note':'env-vars documentation'})
        rel_trip.add(trip)
    added_i+=1

# merge on disk latest (re-read right before write)
o2=json.load(open(PATH,encoding='utf-8'))
have={i['id'] for i in o2['instances']}
for inst in new_instances:
    if inst['id'] not in have: o2['instances'].append(inst)
have_trip={(r['source_id'],r['relation'],r['target_id']) for r in o2['relations']}
for rel in new_relations:
    if (rel['source_id'],rel['relation'],rel['target_id']) not in have_trip:
        o2['relations'].append(rel)

json.dump(o2,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('instances added',len(new_instances),'relations added',len(new_relations))
