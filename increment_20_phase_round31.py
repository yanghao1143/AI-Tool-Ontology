#!/usr/bin/env python3
"""20-minute phase round 31: add verified Agent SDK hosting and deployment entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_SDK_HOSTING = "https://code.claude.com/docs/en/agent-sdk/hosting"
DOC_SDK_SECURE_DEPLOYMENT = "https://code.claude.com/docs/en/agent-sdk/secure-deployment"

NEW = [
    {
        "id": "doc_sdk_hosting_subprocess_one_session_one_cli_process",
        "class": "AgentSDK",
        "label": "Agent SDK hosting subprocess: one session maps to one supervised claude CLI process",
        "summary": "官方 Agent SDK hosting 文档：调用 query() 时 SDK 派生独立 claude CLI 进程并经 stdio 通信；该子进程拥有 shell、工作目录与本地 JSONL 会话记录。N 个并发会话对应 N 个子进程、各自进程树与转录文件；默认继承应用工作目录，会话可在 options.cwd 指定独立目录。",
        "sources": [DOC_SDK_HOSTING],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "bundles",
        "note": "子进程托管模型挂在既有 SessionStore 适配器锚点下；stdio、cwd 与转录归属来自官方 hosting 页面。",
        "attributes": {"transport": "stdio", "subprocesses_per_concurrent_session": 1},
    },
    {
        "id": "doc_sdk_hosting_ephemeral_task_container_session",
        "class": "Session",
        "label": "Agent SDK ephemeral hosting: one container per task, destroyed on completion; TASK_PROMPT and max-turn error boundary",
        "summary": "官方 hosting 文档：临时模式为每个用户任务创建容器，任务完成后销毁；适合一次性排查修复、票据抽取、翻译与媒体转换。一次性入口读取 TASK_PROMPT 环境变量、调用 SDK 后退出；达到 turn 上限时结果消息 subtype 为 error_max_turns，query() 在产出该消息后抛出错误。",
        "sources": [DOC_SDK_HOSTING],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "临时容器会话模式挂在既有 SessionStore 锚点下；任务入口、环境变量与 turn 上限错误语义来自官方页面。",
        "attributes": {"container_lifecycle": "destroyed on completion", "task_prompt_env": "TASK_PROMPT", "max_turn_error_subtype": "error_max_turns"},
    },
    {
        "id": "doc_sdk_hosting_long_running_persistent_session_query",
        "class": "Session",
        "label": "Agent SDK long-running hosting: persistent container, active session bound to long-lived query and subprocess",
        "summary": "官方 hosting 文档：长期模式运行持久容器实例，常容纳多个 SDK 进程，服务自主操作、内容服务或高流量消息流；容器暴露 HTTP/WebSocket 端点，把每个活跃会话映射到长生命周期 query 及其后端子进程。TypeScript 用 streamInput 追加回合，startup/prewarm 预热；Python 用 ClaudeSDKClient 跨回合保持会话。",
        "sources": [DOC_SDK_HOSTING],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "持久会话托管模式挂在既有 SessionStore 锚点下；SDK 专用保持会话 API 名称来自官方 hosting 页面。",
        "attributes": {"transport_endpoints": ["HTTP", "WebSocket"]},
    },
    {
        "id": "doc_sdk_hosting_hybrid_sessionstore_required_spin_down",
        "class": "SecurityBoundary",
        "label": "Agent SDK hybrid hosting requires SessionStore; idle container spin-down without store loses transcript",
        "summary": "官方 hosting 文档：混合模式临时容器启动时从 SessionStore 恢复、更新写回，适合多次交互且空闲等待的会话；空闲期容器缩容、用户返回时重启。未配置 SessionStore 直接关闭容器会丢失转录，因此该存储对混合模式是必需而非可选；模式以会话 ID 配合共享存储 resume 恢复。",
        "sources": [DOC_SDK_HOSTING],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "constrained_by",
        "note": "混合托管存储必需边界挂在既有 SessionStore 锚点下；空闲缩容与转录丢失条件来自官方页面。",
        "attributes": {"session_store_required": True, "resume_key": "session ID"},
    },
    {
        "id": "doc_sdk_hosting_multi_agent_container_per_agent_cwd_settings_isolation",
        "class": "Capability",
        "label": "Agent SDK multi-agent container: separate per-agent working directory and isolated settings loading",
        "summary": "官方 hosting 文档：多代理容器在同一容器内运行多个 SDK 子进程，适合需要在共享环境密切协作的模拟；每个代理应有独立工作目录以避免互相覆盖文件，并隔离设置加载，防止各代理的 CLAUDE.md 跨代理泄漏。具体隔离选项归入多租户隔离边界。",
        "sources": [DOC_SDK_HOSTING],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "同容器多代理目录与设置隔离挂在既有 SessionStore 锚点下；跨代理 CLAUDE.md 泄漏边界来自官方页面。",
        "attributes": {"isolation_dimensions": ["working directory", "settings loading"]},
    },
    {
        "id": "doc_deployment_security_boundary_credential_proxy_outside_agent",
        "class": "SecurityBoundary",
        "label": "Secure deployment security boundary: sensitive credentials sit outside the agent trust boundary; proxy injects them",
        "summary": "官方 secure-deployment 文档：安全边界分隔不同信任级别组件；高安全部署可把凭证等敏感资源放在代理所在边界之外。代理环境出问题时边界外资源仍受保护。可在代理环境外运行代理注入请求凭证；代理能调用 API，但不直接看到凭证本身，适用于多租户或处理不可信内容。",
        "sources": [DOC_SDK_SECURE_DEPLOYMENT],
        "anchor": "boundary_permission_sandbox",
        "relation": "constrained_by",
        "note": "凭证外置与代理注入边界挂在既有权限沙箱边界锚点下；条目不记录内部密钥格式或绕过步骤。",
        "attributes": {"credential_location": "outside agent boundary", "agent_credential_visibility": False},
    },
    {
        "id": "doc_deployment_least_privilege_filesystem_network_credentials_capabilities",
        "class": "Capability",
        "label": "Secure deployment least privilege: restrict filesystem, network, credentials and dropped Linux capabilities to task needs",
        "summary": "官方 secure-deployment 文档：按需限制代理能力；文件系统只挂载所需目录并优先只读，网络经代理限制到特定端点，凭证由代理注入而非直接暴露，容器中丢弃不需要的 Linux capabilities。条目只记录公开原则与资源类别，不展开内部实现或凭证格式。",
        "sources": [DOC_SDK_SECURE_DEPLOYMENT],
        "anchor": "boundary_permission_sandbox",
        "relation": "integrates_with",
        "note": "最小权限资源类别挂在既有权限沙箱边界锚点下；文件系统、网络、凭证与 capabilities 分类来自官方页面。",
        "attributes": {"restricted_resources": ["filesystem", "network", "credentials", "Linux capabilities"]},
    },
    {
        "id": "doc_deployment_defense_in_depth_layered_controls_proxy_validation",
        "class": "SecurityBoundary",
        "label": "Secure deployment defense in depth: combine container isolation, network, filesystem controls and proxy request validation",
        "summary": "官方 secure-deployment 文档：高安全环境分层叠加多重控制；可选容器隔离、网络限制、文件系统控制与代理处请求验证。组合取决于威胁模型与运维要求；纵深防御不能替代边界隔离、最小权限或模型自身评估。",
        "sources": [DOC_SDK_SECURE_DEPLOYMENT],
        "anchor": "boundary_permission_sandbox",
        "relation": "constrained_by",
        "note": "分层防御边界挂在既有权限沙箱锚点下；控制类别与依赖威胁模型的约束来自官方页面。",
        "attributes": {"controls": ["container isolation", "network restrictions", "filesystem controls", "proxy request validation"]},
    },
    {
        "id": "doc_deployment_sandbox_runtime_shared_host_kernel_isolation_boundary",
        "class": "SecurityBoundary",
        "label": "Sandbox runtime shares host kernel with processes; kernel-level isolation requires gVisor or a separate VM",
        "summary": "官方 secure-deployment 文档：与 VM 不同，沙箱运行时进程共享宿主内核；内核漏洞理论上可能导致逃逸。若威胁模型需要内核级隔离，应使用 gVisor 或独立 VM。sandbox-runtime 在 OS 层强制文件系统与网络限制；网络连接绕过内置代理时失败。",
        "sources": [DOC_SDK_SECURE_DEPLOYMENT],
        "anchor": "doc_sandbox_runtime_package",
        "relation": "constrained_by",
        "note": "宿主内核共享与内核级隔离选项挂在既有 sandbox-runtime 制品锚点下；绕过代理失败条件来自官方页面。",
        "attributes": {"kernel_isolation_required_options": ["gVisor", "separate VM"]},
    },
    {
        "id": "doc_deployment_container_hardening_cap_drop_read_only_network_pids_memory_cpu",
        "class": "Capability",
        "label": "Hardened container controls: dropped capabilities, no-new-privileges, seccomp, read-only root, tmpfs, network, memory, CPU and PID limits",
        "summary": "官方 secure-deployment 文档：Linux 命名空间提供容器隔离，容器内有独立文件系统、进程树与网络视图但共享宿主内核；加固示例包括 --cap-drop ALL、no-new-privileges、seccomp 配置、只读根文件系统、临时文件系统、关闭网络、内存/CPU/PID 限制与非特权用户。条目记录公开 Docker 加固选项类别。",
        "sources": [DOC_SDK_SECURE_DEPLOYMENT],
        "anchor": "doc_sandbox_runtime_package",
        "relation": "integrates_with",
        "note": "容器加固控制类别挂在既有 sandbox-runtime 锚点下；命令选项只作为公开隔离边界，不写入执行步骤或内部常量。",
        "attributes": {"controls": ["dropped capabilities", "no-new-privileges", "seccomp", "read-only root", "tmpfs", "network policy", "memory", "CPU", "PID limit"]},
    },
    {
        "id": "doc_deployment_gvisor_userspace_syscall_intercept_kernel_attack_surface",
        "class": "SecurityBoundary",
        "label": "gVisor intercepts syscalls in userspace to reduce host-kernel attack surface; VMs remain another isolation tier",
        "summary": "官方 secure-deployment 文档：标准容器内系统调用直达宿主内核；gVisor 在用户空间拦截系统调用并实现兼容层，多数 syscall 不触及真实内核。代理运行恶意代码时需先突破 gVisor 用户空间实现，真实内核访问受限。文档同时列出 CPU、简单 syscall、文件 I/O 开销差异；Firecracker/QEMU VM 为更强隔离方案。",
        "sources": [DOC_SDK_SECURE_DEPLOYMENT],
        "anchor": "doc_sandbox_runtime_package",
        "relation": "constrained_by",
        "note": "gVisor 用户空间系统调用拦截边界挂在既有 sandbox-runtime 锚点下；VM 隔离层级与性能开销来自官方页面。",
        "attributes": {"userspace_syscall_interception": True, "vm_options": ["Firecracker", "QEMU"]},
    },
    {
        "id": "doc_deployment_multi_tenant_setting_sources_memory_config_dir_cwd_egress",
        "class": "SecurityBoundary",
        "label": "Shared-container tenant isolation: setting sources, auto memory, per-tenant config directory, cwd and egress rules",
        "summary": "官方 hosting 多租户隔离文档：共享容器默认从文件系统读取设置与 CLAUDE.md，可能把一个租户上下文泄漏到另一租户会话。隔离可清空 settingSources/setting_sources、禁用 Auto Memory、把 CLAUDE_CONFIG_DIR 指向租户目录、使用每次 query 的独立 cwd，并在代理施加按租户出站规则。受代理 compromise 后不能借其他租户出站策略外泄数据。",
        "sources": [DOC_SDK_HOSTING],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "constrained_by",
        "note": "共享容器租户隔离边界挂在既有 SessionStore 锚点下；设置来源、记忆、配置目录、cwd 与出站规则均来自官方页面。",
        "attributes": {"isolation_dimensions": ["setting sources", "auto memory", "config directory", "working directory", "egress rules"]},
    },
    {
        "id": "doc_sdk_hosting_local_disk_state_transcripts_memory_files_artifacts",
        "class": "Capability",
        "label": "SDK local disk state: transcripts, CLAUDE.md memory files and working-directory artifacts do not survive container restart or move",
        "summary": "官方 hosting 文档：三类代理状态默认位于容器文件系统：会话转录位于 ~/.claude/projects/ 或 CLAUDE_CONFIG_DIR/projects/，CLAUDE.md 记忆文件位于用户层或会话工作目录，工作目录制品位于会话工作目录；容器重启、缩容或迁移节点后这些默认状态不存活。跨主机持久化转录需 SessionStore；记忆文件与制品另需挂载卷或对象存储同步策略。",
        "sources": [DOC_SDK_HOSTING],
        "anchor": "doc_sdk_sessionstore_external_adapter",
        "relation": "integrates_with",
        "note": "本地磁盘状态存活边界挂在既有 SessionStore 锚点下；三类状态、丢失条件与额外持久化策略来自官方页面。",
        "attributes": {"state_kinds": ["session transcripts", "CLAUDE.md memory files", "working-directory artifacts"]},
    },
    {
        "id": "doc_sdk_container_runtime_language_binary_pinned_to_sdk_version",
        "class": "AgentSDK",
        "label": "Container runtime needs Python 3.10+ or Node.js 18.14; bundled native CLI binary is pinned to SDK package version",
        "summary": "官方 hosting 文档：容器需 SDK 语言运行时：Python SDK 需要 Python 3.10+，TypeScript SDK 需要 Node.js 18.14+。多数安装同时捆绑原生 Claude Code 二进制，派生 CLI 无需另装 Node；捆绑二进制钉在 SDK 包版本，更新 SDK 即更新 CLI。SDK 遵循 semver，补丁持续采纳，minor 升级前查看对应 SDK changelog。",
        "sources": [DOC_SDK_HOSTING],
        "anchor": "sdk_quickstart_runtime_prerequisites",
        "relation": "integrates_with",
        "note": "运行时与捆绑二进制版本边界挂在既有 SDK 前置条件锚点下；Python/Node 版本与二进制钉版规则来自官方页面。",
        "attributes": {"python_runtime": "3.10+", "node_runtime": "18.14+", "binary_pinned_to": "SDK package version"},
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}
    added_i = added_r = 0

    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor: {entry['anchor']}")
        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "official-doc-derived",
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": entry.get("attributes", {}),
        }
        instances[entry["id"]] = inst
        added_i += 1

        type_key = (f"class:{entry['class']}", "instance_of", entry["id"])
        if type_key not in relations:
            data["relations"].append({
                "source_id": f"class:{entry['class']}",
                "source_label": entry["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": entry["id"],
                "target_label": inst["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })
            relations.add(type_key)
            added_r += 1

        rel_key = (entry["id"], entry["relation"], entry["anchor"])
        if rel_key not in relations:
            data["relations"].append({
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": relation_labels.get(entry["relation"], entry["relation"]),
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            })
            relations.add(rel_key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
