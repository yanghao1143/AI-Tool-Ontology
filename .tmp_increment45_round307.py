import json, os, re, sys

ROOT = '/home/user/Doubao/chats/38456989767971842/claude-code-resources'
ONTP = os.path.join(ROOT, 'claude_code_ontology.json')
REF = 'https://code.claude.com/docs/en/self-hosted-environments-reference'
ANCHOR = 'cli_cmd_self_hosted_runner'

# Re-read latest disk JSON (concurrency-safe merge).
with open(ONTP, encoding='utf-8') as f:
    ont = json.load(f)

inst = ont['instances']
rels = ont['relations']
existing_ids = {i['id'] for i in inst}
existing_triples = {(r['source_id'], r['relation'], r['target_id']) for r in rels}

RUNNER_TERM = {
    'standard_label': '能力', 'english_id': 'Capability',
    'aliases': ['runner configuration', 'self-hosted runner flag']
}

def make(iid, label, summary, env, flag, concept, boundary_note=None):
    rec = {
        'id': iid,
        'class': 'Capability',
        'label': label,
        'license_status': 'configuration-documentation',
        'summary': summary,
        'sources': [REF],
        'attributes': {
            'origin': 'official-public-docs',
            'concept': concept,
            'env': env,
            'flag': flag,
        },
    }
    if boundary_note:
        rec['attributes']['boundary_note'] = boundary_note
    return rec

# Each: id, label, summary, env, flag, concept, boundary
new_defs = [
    make(
        'env_runner_drain_grace_sec',
        'SELF_HOSTED_RUNNER_DRAIN_GRACE_MS / --drain-grace-sec Runner 排空宽限时长',
        '收到停机信号或到达退役时间后，在活动会话结束前控制 Runner 退出时机：0 立即退出不再轮询更多会话；正值为会话完成后的排空宽限。要求先抬高主机 stop timeout；需 Claude Code v2.1.238 或更高版本。仅配置项，不含会话或凭证内容。',
        'SELF_HOSTED_RUNNER_DRAIN_GRACE_MS', '--drain-grace-sec', 'runner-shutdown-drain-grace'),
    make(
        'env_runner_session_stop_grace_sec',
        'SELF_HOSTED_RUNNER_SESSION_STOP_GRACE_MS / --session-stop-grace-sec Runner 会话进程退出宽限',
        '会话结束后等待 Claude 子进程干净退出再强杀的时长（默认 5 秒）；子进程自身的 SessionEnd hook 需要更多时间时应抬高该值；需 Claude Code v2.1.295 或更高版本。',
        'SELF_HOSTED_RUNNER_SESSION_STOP_GRACE_MS', '--session-stop-grace-sec', 'runner-session-stop-grace'),
    make(
        'env_runner_defer_shutdown_max_min',
        'SELF_HOSTED_RUNNER_DEFER_SHUTDOWN_MAX_MS / --defer-shutdown-max-min Runner 首轮信号延迟排空上限',
        '首个 SIGTERM/SIGINT 到来时继续服务已挂载会话而非立即排空，在该上限（分钟，默认 0）之后释放仍挂载的会话并退出；需先抬高主机 stop timeout。',
        'SELF_HOSTED_RUNNER_DEFER_SHUTDOWN_MAX_MS', '--defer-shutdown-max-min', 'runner-deferred-shutdown-max'),
    make(
        'env_runner_lock_to_account',
        'SELF_HOSTED_RUNNER_LOCK_TO_ACCOUNT / --lock-to-account Runner 启动预锁定账号',
        '启动时把 Runner 预锁定到特定账号，而非在首个会话时锁定；接受组织内的邮箱地址或用户 ID；预锁定 Runner 不会自动拾取其他账号的会话。',
        'SELF_HOSTED_RUNNER_LOCK_TO_ACCOUNT', '--lock-to-account', 'runner-account-lock'),
    make(
        'env_runner_post_session_hook_timeout_sec',
        'SELF_HOSTED_RUNNER_POST_SESSION_HOOK_TIMEOUT_MS / --post-session-hook-timeout-sec Runner 会话后 Hook 超时预算',
        '每次会话结束（含 Runner 停机）时 post-session hook 的执行时间预算（默认 60 秒）；需 Claude Code v2.1.311 或更高版本。',
        'SELF_HOSTED_RUNNER_POST_SESSION_HOOK_TIMEOUT_MS', '--post-session-hook-timeout-sec', 'runner-post-session-hook-timeout'),
    make(
        'env_runner_server_auto_mode_lists',
        'SELF_HOSTED_RUNNER_SERVER_AUTO_MODE_LISTS / --server-auto-mode-lists 服务端自动模式规则列表选择',
        '控制随会话由控制平面下发的 auto mode 分类器规则列表可到达会话的范围：all、no-allow 或 none；非法值在启动时停止 Runner；需 Claude Code v2.1.295 或更高版本。',
        'SELF_HOSTED_RUNNER_SERVER_AUTO_MODE_LISTS', '--server-auto-mode-lists', 'runner-server-auto-mode-lists'),
    make(
        'env_runner_hold_idle_file',
        'SELF_HOSTED_RUNNER_HOLD_IDLE_FILE / --hold-idle-file Runner 空闲会话保持文件',
        '主机持续改动该文件以在 Runner 上保持一个空闲会话（配合 --max-hold-min 使用）；需 Claude Code v2.1.311 或更高版本。',
        'SELF_HOSTED_RUNNER_HOLD_IDLE_FILE', '--hold-idle-file', 'runner-idle-session-hold-file'),
    make(
        'env_runner_max_hold_min',
        'SELF_HOSTED_RUNNER_MAX_HOLD_MS / --max-hold-min Runner 空闲会话保持上限',
        '配合 --hold-idle-file，空闲 N 分钟后仍释放被保持会话（默认 1440 分钟）；取值等于或低于 --release-idle-session-min 时不保持任何内容，0 关闭保持；需 Claude Code v2.1.311 或更高版本。',
        'SELF_HOSTED_RUNNER_MAX_HOLD_MS', '--max-hold-min', 'runner-idle-hold-max'),
    make(
        'env_runner_retire_at',
        'SELF_HOSTED_RUNNER_RETIRE_AT / --retire-at Runner 绝对时间戳退役',
        '在指定 Unix 秒级时间戳退役 Runner，供在已知时刻终止 Runner 的基础设施使用；生命周期章节描述释放顺序与余量估算；早于 2001 或晚于 5138 年的取值被标志拒绝并被环境变量忽略。',
        'SELF_HOSTED_RUNNER_RETIRE_AT', '--retire-at', 'runner-scheduled-retire'),
    make(
        'env_runner_git_host_rewrite',
        '--git-host-rewrite Runner 克隆前 Git HTTPS 主机名改写（split-horizon DNS）',
        '克隆前把 https://<from>/... 源 URL 改写为 https://<to>/...，用于 split-horizon DNS；仅命令行标志、不可重复；无对应环境变量。',
        None, '--git-host-rewrite', 'runner-git-host-rewrite'),
    make(
        'env_runner_git_ssh_rewrite',
        '--git-ssh-rewrite Runner 克隆前 Git SSH 主机改写（SSH-only 主机）',
        '克隆前把 https://<host>/... 源 URL 改写为 git@<host>:...，用于仅支持 SSH 的 Git 主机；仅命令行标志、不可重复；无对应环境变量。',
        None, '--git-ssh-rewrite', 'runner-git-ssh-rewrite'),
    make(
        'doc_runner_pool_secret_file_deprecated',
        '--pool-secret-file / SELF_HOSTED_RUNNER_POOL_SECRET 旧版 Runner 池密钥文件路径（已弃用边界）',
        '旧版标志与环境变量仍可用，但会向 stderr 打印弃用提示；与 SELF_HOSTED_RUNNER_ENVIRONMENT_SECRET 区分：后者直接携带密钥值而非文件路径；早于 2.1.216 的 preview-program Runner 构建只识别旧名称。边界：仅记录配置退役状态，不收录任何密钥值或文件内容。',
        'SELF_HOSTED_RUNNER_POOL_SECRET', '--pool-secret-file', 'runner-deprecated-pool-secret-file',
        boundary_note='deprecated configuration; credential value and file contents excluded from ontology'),
    make(
        'doc_runner_debug_token_dir_boundary',
        '--debug-token-dir / SELF_HOSTED_RUNNER_DEBUG_TOKEN_DIR Runner 调试令牌落盘目录（生产禁用边界）',
        '把 live token 写入磁盘供检查；仅调试用途，生产环境禁用。边界：本体只记录该调试开关存在及其禁用边界，不记录任何 token 值、令牌常量或目录下凭证。',
        'SELF_HOSTED_RUNNER_DEBUG_TOKEN_DIR', '--debug-token-dir', 'runner-debug-token-dir',
        boundary_note='diagnostic-only, production forbidden; token values and constants excluded'),
]

added_inst, added_rel = [], []
for rec in new_defs:
    if rec['id'] in existing_ids:
        continue
    # triple dedupe: instance_of class
    inst_triple = (rec['id'], 'instance_of', 'class:Capability')
    edge_triple = (rec['id'], 'integrates_with', ANCHOR)
    inst.append(rec); added_inst.append(rec['id'])
    if inst_triple not in existing_triples:
        rels.append({
            'source_id': rec['id'],
            'source_label': rec['label'],
            'relation': 'instance_of',
            'relation_label': '属于类',
            'target_id': 'class:Capability',
            'target_label': 'Capability',
            'channel_or_note': 'TBox Capability class; official self-hosted runner configuration documented in public reference',
        })
        existing_triples.add(inst_triple); added_rel.append(inst_triple)
    if edge_triple not in existing_triples:
        rels.append({
            'source_id': rec['id'],
            'source_label': rec['label'],
            'relation': 'integrates_with',
            'relation_label': '集成',
            'target_id': ANCHOR,
            'target_label': 'claude self-hosted-runner 自托管环境注册进程',
            'channel_or_note': 'Official self-hosted runner configuration flag/env mounted to the runner process',
        })
        existing_triples.add(edge_triple); added_rel.append(edge_triple)

with open(ONTP, 'w', encoding='utf-8') as f:
    json.dump(ont, f, ensure_ascii=False, indent=2)

print('added instances:', len(added_inst))
for i in added_inst: print('  +', i)
print('added relations:', len(added_rel))
print('totals -> instances:', len(ont['instances']), 'relations:', len(ont['relations']))
