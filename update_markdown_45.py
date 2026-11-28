#!/usr/bin/env python3
"""Sync the retained 45-minute increment into the relations-boundaries Markdown page."""
import json
from pathlib import Path

root = Path('.')
data = json.loads((root / 'claude_code_ontology.json').read_text(encoding='utf-8'))
md_path = root / 'site/docs/relations-boundaries.md'
md = md_path.read_text(encoding='utf-8')

keep = {
    'perm_network_share_add_dir_mapping',
    'settings_reload_timing_configchange_managed_schedule',
    'perm_webfetch_rule_sandbox_domain_split',
    'settings_invalid_entry_warning_strict_fallback',
}
by = {i['id']: i for i in data['instances']}

def esc(value):
    return str(value).replace('|', '\\|').replace('\n', ' ')

instance_rows = []
for iid in keep:
    i = by[iid]
    instance_rows.append(
        f"| {i['id']} | {esc(i['label'])} | {esc(i['license_status'])} | {esc(i['summary'])} |"
    )

relation_rows = []
for r in data['relations']:
    if r['source_id'] in keep and r['relation'] != 'instance_of' and r['channel_or_note'] not in md:
        relation_rows.append(
            f"| {esc(r['source_label'])} | {esc(r['relation_label'])} | {esc(r['target_label'])} | {esc(r['channel_or_note'])} |"
        )

lines = md.splitlines()
out = []
in_core = False
in_tool = False
core_done = False
tool_done = False
def row_id(row):
    return row.split('|')[1].strip()

core_ids = {'perm_network_share_add_dir_mapping', 'settings_reload_timing_configchange_managed_schedule', 'settings_invalid_entry_warning_strict_fallback'}
core_rows = [r for r in instance_rows if row_id(r) in core_ids and row_id(r) not in md]
tool_row = next((r for r in instance_rows if row_id(r) == 'perm_webfetch_rule_sandbox_domain_split' and row_id(r) not in md), None)

for line in lines:
    if line.startswith('本体当前规模：'):
        class_count = len({i['class'] for i in data['instances']})
        line = (f"本体当前规模：**{class_count}** 个类、**{len(data['instances'])}** 个实例、"
                f"**{len(data['relations'])}** 条关系、**{len(data['boundaries'])}** 条边界规则。")

    if line == '## 核心能力':
        in_core = True
    elif line == '## Tool':
        in_tool = True
    elif line.startswith('## '):
        if in_core and not core_done:
            out.extend(core_rows)
            core_done = True
        if in_tool and not tool_done and tool_row:
            out.append(tool_row)
            tool_done = True
        in_core = False
        in_tool = False

    out.append(line)

md = '\n'.join(out) + '\n'
if relation_rows:
    marker = '## 边界规则'
    md = md.replace(marker, '\n'.join(relation_rows) + '\n\n' + marker)

md_path.write_text(md, encoding='utf-8')
print('instance rows', len(instance_rows), 'relation rows', len(relation_rows))
