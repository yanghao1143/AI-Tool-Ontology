import re, json

ont = json.load(open('claude_code_ontology.json'))
inst = ont['instances']
rels = ont['relations']

# Build per-instance joined text blob
blob = {}
for i in inst:
    parts = [i.get('id', ''), i.get('label', ''), i.get('name', ''),
             i.get('summary', ''), i.get('description', '')]
    blob[i['id']] = ' '.join(str(x) for x in parts if x).lower()

# existing CLI flag / env var ids
flag_ids = [i['id'] for i in inst if re.match(r'(cli_flag|env_)', i['id'])]
print('existing cli/env nodes:', len(flag_ids))

candidates = {
    '--drain-wait-sec': 'runner drain wait seconds',
    '--hook-concurrency': 'hook concurrency limit',
    '--kill-session-after-min': 'kill session after minutes',
    '--max-hold-min': 'max hold minutes',
    '--release-idle-session-min': 'release idle session minutes',
    '--shutdown-drain-sec': 'shutdown drain seconds',
    '--hold-idle-file': 'hold idle file',
    '--client-id': 'client id',
    '--client-secret': 'client secret',
    '--retire-at': 'retire at',
    '--use-anthropic-git-proxy': 'use anthropic git proxy',
}

for token, desc in candidates.items():
    needle = token.lstrip('-').lower()
    hit = [fid for fid in flag_ids if needle in blob[fid]]
    print(token, '->', hit if hit else 'NOT FOUND')

# Check env var naming nodes for proxy / drain / idle
for iid in flag_ids:
    b = blob[iid]
    if any(w in b for w in ['drain', 'idle', 'hook_concurrency', 'hook-concurrency', 'kill-session', 'release-idle', 'client-label']):
        print(' existing:', iid, '|', inst[[x['id'] for x in inst].index(iid)].get('label', '')[:60])
