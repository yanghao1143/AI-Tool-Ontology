#!/usr/bin/env python3
"""45-minute phase: add official permission/settings concepts not already modeled."""
import json
from pathlib import Path

p = Path('claude_code_ontology.json')
d = json.loads(p.read_text(encoding='utf-8'))
inst = d['instances']
rel = d['relations']
by_id = {i['id']: i for i in inst}
ids = set(by_id)
triples = {(r['source_id'], r['relation'], r['target_id']) for r in rel}

perm_src = 'https://code.claude.com/docs/en/permissions'
settings_src = 'https://code.claude.com/docs/en/settings'

new = [
    {
        'id': 'perm_network_share_add_dir_mapping',
        'class': 'Capability',
        'label': '网络共享目录需先映射为本地路径：Windows 盘符或 macOS/Linux 挂载点',
        'license_status': 'official-public-docs-derived',
        'summary': '读取网络共享目录前需要给共享一个本地路径：Windows 映射驱动器后用 --add-dir 传入盘符；macOS/Linux 先挂载到 /mnt 或 /Volumes，再读取本地挂载路径。',
        'sources': [perm_src],
        'attributes': {'area': 'additional-directories', 'platforms': ['Windows', 'macOS', 'Linux']},
    },
    {
        'id': 'settings_reload_timing_configchange_managed_schedule',
        'class': 'Capability',
        'label': '设置重载时机：直接编辑触发 ConfigChange；托管策略按计划到达；部分键启动时只读一次',
        'license_status': 'official-public-docs-derived',
        'summary': '直接编辑用户/项目/本地设置文件会触发 ConfigChange Hook；MDM 或控制台托管设置按计划到达运行会话；少数敏感配置键只在会话启动时读取，运行中修改不会立即生效。',
        'sources': [settings_src],
        'attributes': {'area': 'settings-reload', 'hook': 'ConfigChange'},
    },
    {
        'id': 'perm_webfetch_rule_sandbox_domain_split',
        'class': 'Tool',
        'label': 'WebFetch 裸规则与 domain 规则区别：domain 规则同时写入沙箱域名清单',
        'license_status': 'official-public-docs-derived',
        'summary': '裸 WebFetch 规则只控制工具调用，不改变沙箱命令可达主机；WebFetch(domain:*) 或具体 domain 规则会同时影响沙箱允许/拒绝域名。Artifact 页面读取另有规则：裸 deny/ask 不覆盖，覆盖 claude.ai 或内容主机的 domain 规则才限制。',
        'sources': [perm_src],
        'attributes': {'area': 'webfetch-permission-rule', 'artifact-read-exception': True},
    },
    {
        'id': 'settings_invalid_entry_warning_strict_fallback',
        'class': 'Capability',
        'label': '设置错误分级：Settings Error 阻断/可修复；Warning 跳过单项；托管非法项回退更严格值',
        'license_status': 'official-public-docs-derived',
        'summary': '无效 JSON 或被 schema 拒绝的值形成 Settings Error；单项规则或未知 Hook 事件只产生 Warning，跳过该项并保留其余设置；托管文档中的非法条目回退到更严格的默认值。',
        'sources': [settings_src],
        'attributes': {'area': 'settings-validation', 'levels': ['error', 'warning', 'managed-strict-fallback']},
    },
]

links = [
    ('perm_network_share_add_dir_mapping', 'integrates_with', 'perm_additional_dirs', '网络共享映射后纳入附加工作目录授权范围'),
    ('perm_network_share_add_dir_mapping', 'integrates_with', 'cli_add_dir', '本地挂载路径通过 --add-dir 传入会话'),
    ('settings_reload_timing_configchange_managed_schedule', 'integrates_with', 'hook_config_change', '直接设置文件编辑触发 ConfigChange Hook'),
    ('settings_reload_timing_configchange_managed_schedule', 'integrates_with', 'settings_managed', '托管 MDM/控制台策略不走文件编辑 Hook，按计划到达会话'),
    ('settings_reload_timing_configchange_managed_schedule', 'integrates_with', 'settings_precedence', '重载时机位于优先级栈之下的运行态生效规则'),
    ('perm_webfetch_rule_sandbox_domain_split', 'integrates_with', 'tool_web_fetch', '规则作用于 WebFetch 工具及其主机访问边界'),
    ('perm_webfetch_rule_sandbox_domain_split', 'constrained_by', 'perm_rule_deny', 'domain 拒绝规则同时限制工具调用与沙箱主机清单'),
    ('settings_invalid_entry_warning_strict_fallback', 'integrates_with', 'settings_strict_json', '严格 JSON 语法错误与单项 Warning 都是设置校验产物'),
    ('settings_invalid_entry_warning_strict_fallback', 'integrates_with', 'settings_managed', '托管非法条目回退严格默认值，不能被用户低层级配置放宽'),
]

added_inst = 0
added_rel = 0
for item in new:
    if item['id'] in ids:
        continue
    inst.append(item)
    ids.add(item['id'])
    by_id[item['id']] = item
    added_inst += 1
    triple = ('class:' + item['class'], 'instance_of', item['id'])
    if triple not in triples:
        rel.append({
            'source_id': 'class:' + item['class'],
            'relation': 'instance_of',
            'relation_label': 'instance of',
            'target_id': item['id'],
            'target_label': item['label'],
            'source_label': item['class'],
            'channel_or_note': '类到实例的层级归类关系，供按类查询其全部实例',
        })
        triples.add(triple)
        added_rel += 1

for sid, prop, tid, note in links:
    if sid not in by_id or tid not in by_id:
        continue
    triple = (sid, prop, tid)
    if triple in triples:
        continue
    si, ti = by_id[sid], by_id[tid]
    rel.append({
        'source_id': sid,
        'relation': prop,
        'relation_label': next((r['label'] for r in d['ontology']['relation_types'] if r['id'] == prop), prop),
        'target_id': tid,
        'target_label': ti['label'],
        'source_label': si['label'],
        'channel_or_note': note,
    })
    triples.add(triple)
    added_rel += 1

p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')
print('added instances', added_inst, 'added relations', added_rel, 'total', len(inst), len(rel), len(d['boundaries']))
