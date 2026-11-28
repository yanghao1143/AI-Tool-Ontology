#!/usr/bin/env python3
"""45-minute phase round: add verified official SDK loop, runner, network and worktree concepts."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en"

NEW = [
    {
        "id": "doc_sdk_agent_loop_message_types",
        "class": "AgentSDK",
        "label": "SDK agent loop message types（System/Assistant/User/Stream/Result）",
        "summary": "官方 Agent SDK agent-loop 文档：循环按 SystemMessage、AssistantMessage、UserMessage、StreamEvent 与 ResultMessage 输出；ResultMessage 标记循环结束并携带最终结果、用量、成本与会话标识。",
        "sources": [f"{DOC}/agent-sdk/agent-loop"],
        "anchor": "sdk_cap_sessions",
        "relation": "integrates_with",
        "note": "消息类型归属 SDK 会话循环接口。",
    },
    {
        "id": "doc_sdk_max_turns_limit",
        "class": "AgentSDK",
        "label": "SDK max_turns / maxTurns 循环回合上限",
        "summary": "官方文档：max_turns（Python）或 maxTurns（TypeScript）限制代理循环；带工具调用的每个回合加最终纯文本响应一回合，超限后循环以结果或限制状态结束。",
        "sources": [f"{DOC}/agent-sdk/agent-loop"],
        "anchor": "sdk_cap_sessions",
        "relation": "constrained_by",
        "note": "回合上限约束 SDK 代理循环长度。",
    },
    {
        "id": "doc_sdk_stream_event_partial_messages",
        "class": "AgentSDK",
        "label": "StreamEvent 与 include_partial_messages / includePartialMessages",
        "summary": "官方文档：开启部分消息后 SDK 输出 StreamEvent，承载原始 API 流式事件与文本/工具输入片段；未开启时不输出该实时流事件。",
        "sources": [f"{DOC}/agent-sdk/agent-loop"],
        "anchor": "sdk_stream_response",
        "relation": "integrates_with",
        "note": "部分消息开关接入 SDK 流式响应接口。",
    },
    {
        "id": "doc_sdk_result_message_limit_subtype",
        "class": "AgentSDK",
        "label": "ResultMessage subtype：成功、限额与任务结束状态",
        "summary": "官方文档：ResultMessage 的 subtype 区分任务成功、命中回合/预算限制或其他结束状态；调用方应检查 ResultMessage 获取输出、成本与是否触限，而不是只读取最后一条 AssistantMessage。",
        "sources": [f"{DOC}/agent-sdk/agent-loop"],
        "anchor": "sdk_cap_sessions",
        "relation": "integrates_with",
        "note": "结束状态子类型挂到 SDK 会话结果模型。",
    },
    {
        "id": "doc_sdk_cost_subagent_scope_split",
        "class": "AgentSDK",
        "label": "成本/用量字段对子代理开销的统计口径",
        "summary": "官方成本追踪文档：顶层 usage 只统计主代理循环，不含子代理；total_cost_usd 与 modelUsage/model_usage 计入子代理请求并按模型拆分；该口径属于 SDK 客户端估算，不是权威账单。",
        "sources": [f"{DOC}/agent-sdk/cost-tracking"],
        "anchor": "sdk_cost_usage_track",
        "relation": "integrates_with",
        "note": "子代理成本拆分规则挂到 SDK 成本追踪能力。",
    },
    {
        "id": "doc_sdk_cost_budget_call_scope",
        "class": "AgentSDK",
        "label": "maxBudgetUsd / max_budget_usd 仅统计当前 query 调用",
        "summary": "官方文档：预算上限只计入当前 query 调用自身花费；恢复会话时带回的历史累计花费不计入该上限，/clear 后预算按重置后的新会话计数。",
        "sources": [f"{DOC}/agent-sdk/cost-tracking"],
        "anchor": "sdk_cost_usage_track",
        "relation": "constrained_by",
        "note": "预算边界限定单次 SDK 调用成本范围。",
    },
    {
        "id": "doc_self_hosted_checkout_lifecycle_hook",
        "class": "HookEvent",
        "label": "自托管 Runner checkout 生命周期钩子",
        "summary": "官方自托管配置文档：checkout 钩子在会话取得仓库检出时运行，可处理检出目录、Git 凭证与失败状态；钩子失败会影响会话启动流程。",
        "sources": [f"{DOC}/self-hosted-environments-configuration"],
        "anchor": "cli_cmd_self_hosted_runner",
        "relation": "delegates_to",
        "note": "Runner 把仓库检出阶段委派给 checkout 生命周期钩子。",
    },
    {
        "id": "doc_self_hosted_post_session_lifecycle_hook",
        "class": "HookEvent",
        "label": "自托管 Runner post-session 生命周期钩子",
        "summary": "官方自托管配置文档：post-session 钩子在会话结束后运行，用于收尾、状态推送或清理；Runner 为该钩子提供独立超时预算，钩子与会话进程隔离。",
        "sources": [f"{DOC}/self-hosted-environments-configuration"],
        "anchor": "cli_cmd_self_hosted_runner",
        "relation": "delegates_to",
        "note": "Runner 将会话后收尾委派给 post-session 钩子。",
    },
    {
        "id": "doc_self_hosted_runner_idle_release_policy",
        "class": "Capability",
        "label": "Runner 空闲会话释放与待机退出策略",
        "summary": "官方自托管参考：release-idle-session-min 在回合结束或会话等待用户后释放空闲槽位；exit-if-unused-min 让未接到任务的待机 Runner 退出；kill-session-after-min 作为卡死会话的最长墙钟上限。",
        "sources": [f"{DOC}/self-hosted-environments-reference"],
        "anchor": "cli_cmd_self_hosted_runner",
        "relation": "integrates_with",
        "note": "空闲回收与寿命上限属于 Runner 调度策略。",
    },
    {
        "id": "doc_self_hosted_runner_health_metrics",
        "class": "IntegrationArtifact",
        "label": "Runner /healthz 与 /metrics 健康和指标端点",
        "summary": "官方参考文档：Runner 与编排器在 health-port（默认 8080）提供健康检查与 Prometheus 指标；端口设为 0 可关闭。只记录公开端点职责，不推断内部指标实现。",
        "sources": [f"{DOC}/self-hosted-environments-reference"],
        "anchor": "cli_cmd_self_hosted_runner",
        "relation": "exposes",
        "note": "Runner 对外暴露健康检查与指标采集端点。",
    },
    {
        "id": "doc_self_hosted_mcp_first_turn_wait",
        "class": "Capability",
        "label": "自托管会话首轮等待 MCP Server 就绪配置",
        "summary": "官方自托管配置文档：会话可配置在首个回合前等待 MCP 服务器完成连接；与默认不阻塞 alwaysLoad:false 服务器的云会话行为分开建模。",
        "sources": [f"{DOC}/self-hosted-environments-configuration"],
        "anchor": "feat_cloud_session_first_turn_mcp",
        "relation": "integrates_with",
        "note": "首轮 MCP 等待规则挂到既有 MCP 连接行为锚点。",
    },
    {
        "id": "doc_network_egress_default_deny",
        "class": "SecurityBoundary",
        "label": "自托管部署默认拒绝出站网络访问",
        "summary": "官方部署文档：加固后的自托管环境采用 default-deny egress，只放行显式允许的域名、代理或服务；未列入规则的外部连接不能假设可访问。",
        "sources": [f"{DOC}/self-hosted-environments-deploy"],
        "anchor": "boundary_network",
        "relation": "constrained_by",
        "note": "默认拒绝出站规则属于网络边界约束。",
    },
    {
        "id": "doc_network_proxy_authorization_source",
        "class": "SecurityBoundary",
        "label": "出站代理授权来源：命令或文件，禁止持久化明文凭证",
        "summary": "官方部署文档：Runner 通过 proxy-authorization-command 或 proxy-authorization-file 获取代理授权；凭证由部署环境提供，条目只记录授权来源边界，不收录令牌值。",
        "sources": [f"{DOC}/self-hosted-environments-deploy"],
        "anchor": "boundary_network",
        "relation": "constrained_by",
        "note": "代理授权受网络凭证边界约束。",
    },
    {
        "id": "doc_cloud_env_setup_script_cache",
        "class": "IntegrationArtifact",
        "label": "云环境 Setup script 与会话缓存边界",
        "summary": "官方云环境文档：setup script 在环境初始化时安装依赖并受环境缓存影响；脚本要求、缓存命中与 SessionStart Hook 安装依赖的用法分开记录。",
        "sources": [f"{DOC}/cloud-environments"],
        "anchor": "feat_cloud_session_first_turn_mcp",
        "relation": "integrates_with",
        "note": "云环境初始化脚本归入会话环境准备制品。",
    },
    {
        "id": "doc_worktree_transcript_follows_checkout",
        "class": "Session",
        "label": "Worktree 会话 transcript 随检出目录迁移",
        "summary": "官方 worktree 文档：Claude 进入或退出由 Git 创建的 worktree 时，会话记录跟随新的工作目录；恢复隔离在 worktree 的会话前，Runner/客户端会核验其仍是独立检出。",
        "sources": [f"{DOC}/worktrees"],
        "anchor": "tool_enter_worktree",
        "relation": "integrates_with",
        "note": "转录位置跟随 EnterWorktree 创建的工作树会话。",
    },
    {
        "id": "doc_worktree_git_redirect_block",
        "class": "PermissionBoundary",
        "label": "隔离 Worktree 阻止重定向 Git 命令回主检出",
        "summary": "官方 worktree 文档：隔离会话中，Bash 或 Monitor 通过 git -C、--git-dir、GIT_DIR 或 GI 变量把 Git 重定向回主检出的命令会被拦截；文件编辑主检出同样受限。",
        "sources": [f"{DOC}/worktrees"],
        "anchor": "tool_enter_worktree",
        "relation": "constrained_by",
        "note": "Git 重定向隔离规则约束 Worktree 会话工具调用。",
    },
]

def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    added_i = added_r = 0
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}

    for e in NEW:
        if e["id"] in instances:
            continue
        if e["anchor"] not in instances:
            raise SystemExit(f"missing anchor {e['anchor']}")
        inst = {
            "id": e["id"],
            "class": e["class"],
            "label": e["label"],
            "license_status": "official-public-documentation-entry",
            "summary": e["summary"],
            "sources": e["sources"],
            "attributes": {"origin": "official-public-docs", "topic": e["id"]},
        }
        instances[e["id"]] = inst
        added_i += 1
        key = (e["id"], e["relation"], e["anchor"])
        if key not in relations:
            data["relations"].append({
                "source_id": e["id"],
                "source_label": inst["label"],
                "relation": e["relation"],
                "relation_label": relation_labels[e["relation"]],
                "target_id": e["anchor"],
                "target_label": instances[e["anchor"]]["label"],
                "channel_or_note": e["note"],
            })
            relations.add(key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")

if __name__ == "__main__":
    main()
