#!/usr/bin/env python3
"""Phase 20 round 305: add closed official self-hosted runner configuration env vars."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
JSON_PATH = ROOT / "claude_code_ontology.json"
ANCHOR = "cli_cmd_self_hosted_runner"
ANCHOR_LABEL = "claude self-hosted-runner 自托管环境注册进程"

REFERENCE = "https://code.claude.com/docs/en/self-hosted-environments-reference"
CONFIGURATION = "https://code.claude.com/docs/en/self-hosted-environments-configuration"

new_instances = [
    {
        "id": "env_runner_client_label",
        "class": "Capability",
        "label": "SELF_HOSTED_RUNNER_CLIENT_LABEL / --client-label Runner 注册标签环境变量",
        "license_status": "configuration-documentation",
        "summary": "官方自托管 Runner 参考：--client-label 对应环境变量 SELF_HOSTED_RUNNER_CLIENT_LABEL；Runner 注册时上报该标签，并作为 claude_code_self_hosted_runner_info 指标的 client_label 标签；默认取主机 hostname。仅注册标识，不含凭证；需 Claude Code v2.1.248 或更高版本。",
        "sources": [REFERENCE],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "runner-registration-client-label",
            "env": "SELF_HOSTED_RUNNER_CLIENT_LABEL",
            "flag": "--client-label",
        },
    },
    {
        "id": "env_runner_fetch_server_progress_cap_ms",
        "class": "Capability",
        "label": "CLAUDE_RUNNER_FETCH_SERVER_PROGRESS_CAP_MS Git 抓取首数据等待上限",
        "license_status": "configuration-documentation",
        "summary": "Runner git fetch 每次尝试等待服务器首批数据的毫秒上限；默认 600000ms；0 或 off 关闭该等待，无数据两分钟后截断；其余整数值钳制在 120000–1800000ms（2 至 30 分钟）；需 Claude Code v2.1.295 或更高版本。",
        "sources": [REFERENCE],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "runner-git-fetch-progress-wait-cap",
            "env": "CLAUDE_RUNNER_FETCH_SERVER_PROGRESS_CAP_MS",
        },
    },
    {
        "id": "env_runner_checkout_path",
        "class": "Capability",
        "label": "CLAUDE_RUNNER_CHECKOUT_PATH checkout 钩子工作树绝对路径",
        "license_status": "configuration-documentation",
        "summary": "checkout 生命周期钩子必须把工作树留在该绝对路径；会话仓库目录命名为 <repo-owner>-<repo>；钩子返回后 Runner 校验路径内含 .git；物化非 Git 来源时配合 CLAUDE_RUNNER_SKIP_GIT_VERIFY。",
        "sources": [CONFIGURATION],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "runner-checkout-hook-working-tree-path",
            "env": "CLAUDE_RUNNER_CHECKOUT_PATH",
        },
    },
    {
        "id": "env_runner_skip_git_verify",
        "class": "Capability",
        "label": "CLAUDE_RUNNER_SKIP_GIT_VERIFY 跳过 checkout 后 .git 存在性校验",
        "license_status": "configuration-documentation",
        "summary": "置 1 时跳过 checkout 钩子运行后的 .git 目录存在性检查，用于钩子物化非 Git 来源（如 Perforce、解包 tarball）；基于 Git 的工作分支创建与结果推送流程仍要求 Git 检出。",
        "sources": [REFERENCE],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "runner-checkout-skip-git-presence-verify",
            "env": "CLAUDE_RUNNER_SKIP_GIT_VERIFY",
        },
    },
    {
        "id": "env_runner_base_dir",
        "class": "Capability",
        "label": "SELF_HOSTED_RUNNER_BASE_DIR / --base-dir Runner 检出与会话工作目录根",
        "license_status": "configuration-documentation",
        "summary": "仓库检出与每会话工作目录所在根目录；Runner 需对该路径或其父目录具备写权限，并在启动时创建该目录；同一环境内所有 Runner 应使用相同值；Windows 不受支持作为 Runner 主机。",
        "sources": [REFERENCE],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "runner-checkout-base-directory",
            "env": "SELF_HOSTED_RUNNER_BASE_DIR",
            "flag": "--base-dir",
        },
    },
]

notes = {
    "env_runner_client_label": "Runner 注册上报标签配置",
    "env_runner_fetch_server_progress_cap_ms": "Runner Git 抓取首数据等待超时配置",
    "env_runner_checkout_path": "checkout 钩子工作树落盘路径配置",
    "env_runner_skip_git_verify": "checkout 后 Git 存在性校验跳过边界配置",
    "env_runner_base_dir": "Runner 检出与会话工作目录根配置",
}

data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in data["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

added_inst, added_rel = 0, 0
for inst in new_instances:
    if inst["id"] in existing_ids:
        print("skip duplicate instance", inst["id"])
        continue
    data["instances"].append(inst)
    existing_ids.add(inst["id"])
    added_inst += 1
    triple = (inst["id"], "integrates_with", ANCHOR)
    if triple in existing_triples:
        print("skip duplicate relation", triple)
        continue
    data["relations"].append({
        "source_id": inst["id"],
        "source_label": inst["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": ANCHOR,
        "target_label": ANCHOR_LABEL,
        "channel_or_note": notes[inst["id"]],
    })
    existing_triples.add(triple)
    added_rel += 1

JSON_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("added instances:", added_inst, "added relations:", added_rel)
print("total instances:", len(data["instances"]), "total relations:", len(data["relations"]))
