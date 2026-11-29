#!/usr/bin/env python3
"""Round85 (05 phase): add official-doc concepts not yet mounted in the ABox.

Scope: Claude Code public documentation pages uncovered by the existing diff
(GitHub rules interaction, Approvals/Review/Steward troubleshooting flows,
gateway AWS/GCP reference architecture, gateway spend-limit Admin API,
auto-mode classifier eligibility, Anthropic-managed Claude Models on Google
Cloud, install/login diagnostic checks, usage-based cost management).

Deduplicated against instance ID, label and relation triple on the disk JSON
before write-back. Only anchored concepts are added; no TBox changes.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

BASE = "https://code.claude.com/docs/en"

# (id, class, label, summary, anchor, relation, note, source_url)
entries = [
    (
        "doc_approvals_github_rules_interaction",
        "PermissionBoundary",
        "Approvals 策略与 GitHub 分支规则交互：required reviews、CODEOWNERS、merge queue 与放宽策略的权限",
        "Claude Approvals 检查与 GitHub 自身评审规则共同决定合并：必读 required reviews 与 CODEOWNERS 如何计数 Claude 的审批评审；auto-merge 与 merge queue 下无人操作可合并的情形；以及谁能编辑策略文件、停止要求检查或引导分类器答案。策略只在 GitHub 把该检查设为必需时才阻断合并。",
        "doc_claude_approvals_check",
        "constrained_by",
        "Approvals policy versus GitHub branch rules, CODEOWNERS and merge queue",
        f"{BASE}/approvals-github-rules",
    ),
    (
        "doc_approvals_troubleshooting_flow",
        "CIIntegration",
        "Claude Approvals 排障流程：检查未出现、线程解决后仍不通过、策略文件被拒与分类器无答案",
        "Approvals 排障按顺序核对：PR 与策略文件是否生效、检查是否因 GitHub IP 允许列表缺失而未出现；评审线程解决后检查仍不通过；Approvals 通过但 GitHub 仍阻断合并；策略文件被拒的拒绝消息；分类器未给出答案或其定义被拒绝。",
        "doc_claude_approvals_check",
        "integrates_with",
        "Approvals troubleshooting decision flow",
        f"{BASE}/approvals-troubleshooting",
    ),
    (
        "doc_gateway_aws_deployment_architecture",
        "IntegrationArtifact",
        "Claude apps 网关 AWS 参考架构：内部 ALB、ECS Fargate/EKS、ECR、私有子网 RDS PostgreSQL、Secrets Manager 与 Bedrock IAM 角色",
        "官方 AWS 部署参考：网关作为网络内私有 HTTPS 端点；内部 Application Load Balancer 在 443 面向企业网络，网关服务在 8080；容器运行于 ECS on Fargate 或 EKS Deployment；镜像存于 Amazon ECR；会话状态存私有子网、不公开的 Amazon RDS for PostgreSQL；JWT 签名密钥、OIDC 客户端密钥与 Postgres URL 存 AWS Secrets Manager；Bedrock 请求经任务角色或 IRSA 绑定的 IAM 角色发起，开发者机器不落模型凭证。",
        "doc_deployment_aws_bedrock_platform",
        "integrates_with",
        "Gateway AWS reference architecture components",
        f"{BASE}/claude-apps-gateway-on-aws",
    ),
    (
        "doc_gateway_gcp_deployment_architecture",
        "IntegrationArtifact",
        "Claude apps 网关 Google Cloud 参考架构：Cloud Run（linux/amd64）、Artifact Registry、Cloud SQL PostgreSQL、服务账号 IAM 与 Private Services Access",
        "官方 GCP 部署参考：启用所需 API；创建服务账号并授予 IAM；镜像构建推送至 Artifact Registry（Cloud Run 要求 linux/amd64，--provenance=false 避免被拒绝的 buildx OCI 索引）；预置 Cloud SQL for PostgreSQL；VPC 一次性配置 Private Services Access；网关配置写入 gateway.yaml。",
        "doc_deployment_gcp_agent_platform",
        "integrates_with",
        "Gateway GCP reference architecture components",
        f"{BASE}/claude-apps-gateway-on-gcp",
    ),
    (
        "doc_gateway_spend_limit_admin_api",
        "Capability",
        "网关花费限额 Admin API：spend_limits 端点、scope/amount/period、429 超限强制与限额解析顺序",
        "网关通过 admin: 块在 /v1/organizations/spend_limits 提供 Admin API；限额不写在 gateway.yaml，而由 POST 按 {scope, amount, period} 创建或替换。scope 为 user（OIDC sub）、rbac_group（IdP 组）或 organization；amount 为美分整数字符串，null 表示不限额，0 为零限额阻断全部请求；period 为 daily/weekly/monthly，各周期独立强制。超限请求返回 429、error.type billing_error、x-should-retry: false 并带 retry-after。有效限额按用户覆盖、组最严限制、组织默认、不限额顺序解析；admin.group_limit_mode: max 可翻转多组平局裁决为最宽松。",
        "doc_gateway_required_listen_config",
        "integrates_with",
        "Gateway spend-limit Admin API and enforcement",
        f"{BASE}/claude-apps-gateway-spend-limits",
    ),
    (
        "doc_auto_mode_classifier_server_eligibility",
        "PermissionBoundary",
        "Auto mode 服务端分类器资格：网关透传 beta 头与 safeguards、保留 safeguard_results；不可用时关闭服务端分类器请求",
        "Auto mode 分类器在动作运行前检查 shell 命令与网络请求；服务端检查开启时随会话自身模型请求一并完成且不收费。资格失效时 Claude Code 改用本地分类器请求并计入账号 token 用量，首个待检查动作被挂起直到应答。网关需原样转发 anthropic-beta 头与 safeguards body 字段（成对出现；Bedrock InvokeModel 格式以 anthropic_beta body 字段替代头），响应不得丢弃字段或改写工具调用 ID，并保留 safeguard_results。已知网关无法提供服务端检查时，可用 CLAUDE_CODE_AUTO_MODE_SERVER=0 在会话启动前停止请求。",
        "feat_server_classifier_default",
        "constrained_by",
        "Auto mode server-side classifier eligibility and gateway passthrough",
        f"{BASE}/auto-mode-classifier-billing",
    ),
    (
        "doc_gcp_anthropic_managed_model_service",
        "ModelService",
        "Claude Models on Google Cloud（Anthropic managed）：经 Google Cloud 项目访问的托管 Claude API，ADC/服务账号、roles/claude.user、workspace ID 与 Marketplace 计费",
        "该服务是 Anthropic 运行、经用户 Google Cloud 项目访问的 Claude API；区别于 Google 管理的 Agent Platform（原 Vertex AI）。前置：账号设置完成的 Google Cloud 项目；运行 Claude Code 的每个 Google 账号或服务账号获 roles/claude.user；项目 ID 与以 wrkspc_ 开头的 workspace ID；账号登录可用 gcloud CLI。",
        "model_service_claude",
        "integrates_with",
        "Anthropic-managed Claude Models on Google Cloud offering",
        f"{BASE}/claude-models-on-google-cloud-anthropic-managed",
    ),
    (
        "doc_code_review_troubleshooting_flow",
        "CIIntegration",
        "Code Review 排障：check-run 标题进度、跳过/超时/预算拒绝、缺失内联 findings 与 REVIEW.md/仓库设置问题",
        "排障从 PR 上的 Claude Code Review check run 标题入手：queued/in progress 等待完成；found no issues 表示未发表 findings；skipped — no new changes 与 not repeated — earlier findings still open 表示自动评审未随最新 push 运行，可评论 @claude review 再次触发；failed 或 timed-out 可重新触发；declined 的检查摘要若命名预算或花费限额，按 Review 限额与组织额度路径排查。其余分支：未显示为内联评论的缺失 findings、REVIEW.md 相关问题、仓库未加入 Add a repository 或测试 PR 上无 check run 的设置问题。",
        "review_org_wide_coverage_eligibility",
        "integrates_with",
        "Code Review troubleshooting check-run flow",
        f"{BASE}/code-review-troubleshooting",
    ),
    (
        "doc_pr_steward_troubleshooting_start_conditions",
        "CodingAgent",
        "PR Steward 未启动排障：draft/fork/bot/无写权限/禁用标记/并发 watch、Manual 或 Off 设置与排除账号、评论原因分类及 auto-fix 不可用",
        "PR Steward 未在 PR 启动时先看其评论：无评论则核对跳过条件——draft PR、来自 fork 或由 bot 打开、作者缺仓库写权限、描述含 <!-- claude-pr-steward-disable --> 标记、另一 Claude 会话（如开启 auto-fix 的云端会话）正在 watch；设置侧仓库 Manual 或本人 Off/Only when tagged、队友选项关闭、仓库或作者 GitHub 账号被组织排除。其余覆盖 Steward 可启动前与停止/暂停时的评论原因，以及 auto-fix 不可用与设置阶段消息。",
        "doc_steward_repository_start_option_modes",
        "integrates_with",
        "PR Steward non-start skip conditions and troubleshooting comments",
        f"{BASE}/pr-steward-troubleshooting",
    ),
    (
        "doc_install_login_troubleshooting_diagnostic_checks",
        "Capability",
        "安装与登录排障诊断：网络连通性、PATH、冲突安装、目录权限与二进制可执行性；安装脚本返回 HTML 错误类别",
        "安装失败或无法登录时按症状匹配修复：command not found 与 PATH、本地原生安装目录未入 PATH、where.exe 找不到文件的冲突安装核对、shell 配置目录权限；诊断检查覆盖网络连通性、PATH、冲突安装、目录权限与二进制可执行性。安装脚本返回 HTML 的错误按 Bash/Zsh 首行引用或 PowerShell 解析报错归类；另覆盖 curl 连接/写入失败、Linux 低内存安装被 Killed、EACCES 目录权限、TLS/SSL 与证书吊销检查、版本获取失败、更新下载中断与发布校验失败等类别。",
        "cli_cmd_doctor",
        "integrates_with",
        "Install and login troubleshooting diagnostic checks",
        f"{BASE}/troubleshoot-install",
    ),
    (
        "doc_costs_usage_command_organization_management",
        "Capability",
        "成本管理：/usage 会话 token 与提示缓存统计、计划用量分解、修复建议快捷项、用量额度支出与组织级成本管理",
        "Claude Code 按 API token 消耗计费；/usage 的 Session 块展示当前会话 token 用量（API 用户相关；Pro/Max/Ultra 订阅者看计划用量条、活动统计与用量分解）。本地美元估算按列表价计算，modelPricing 表生效时采用组织合同费率；Session 总量随 /clear 重置。提示缓存行汇总请求数、缓存服务输入 token 占比、缓存未命中与当前是否 warm。其余覆盖用量额度支出核对、/usage 请求失败处理，以及组织级成本管理与上下文管理、模型选择、扩展思考设置、预处理 hooks 等降本手段。",
        "improvement_usage_memory_many_sessions",
        "integrates_with",
        "Usage-based cost tracking and organization cost management",
        f"{BASE}/costs",
    ),
]

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}
existing_triples = {
    (r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]
}

rel_label_map = {r["id"]: r["label"] for r in ont["ontology"]["relation_types"]}

new_entries = []
skipped_anchors = set()
for eid, cls, label, summary, anchor, relation, note, source_url in entries:
    if eid in existing or label in labels:
        continue
    if anchor not in existing:
        skipped_anchors.add(anchor)
        continue
    triple = (eid, relation, anchor)
    if triple in existing_triples:
        continue
    new_entries.append((eid, cls, label, summary, anchor, relation, note, source_url))

for eid, cls, label, summary, anchor, relation, note, source_url in new_entries:
    ont["instances"].append(
        {
            "id": eid,
            "class": cls,
            "label": label,
            "license_status": "official-documentation-entry",
            "permissions": "概念与边界以官方公开文档为准；不代表开放源码或服务条款授权。",
            "summary": summary,
            "sources": [source_url],
            "attributes": {
                "origin": "official-public-docs",
                "page": source_url,
            },
        }
    )
    ont["relations"].append(
        {
            "source_id": eid,
            "source_label": label,
            "relation": relation,
            "relation_label": rel_label_map.get(relation, relation),
            "target_id": anchor,
            "target_label": existing[anchor]["label"],
            "channel_or_note": note,
        }
    )

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(
    f"added={len(new_entries)} relations={len(ont['relations'])} "
    f"instances={len(ont['instances'])} missing_anchors={sorted(skipped_anchors)}"
)
