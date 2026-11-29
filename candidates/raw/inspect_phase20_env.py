import json, re, pathlib
root = pathlib.Path('/home/user/Doubao/chats/38456989767971842/claude-code-resources')
o = json.load(open(root / 'claude_code_ontology.json', encoding='utf-8'))
text = {}
for i in o['instances']:
    parts = [i.get('id',''), i.get('label',''), i.get('summary','')]
    parts += i.get('sources', []) if isinstance(i.get('sources'), list) else []
    text[i['id']] = ' '.join(parts).lower()
html = (root / 'candidates/raw/round141_env-vars.html').read_text(encoding='utf-8', errors='ignore')
vars = sorted(set(re.findall(r'\b(?:ANTHROPIC_[A-Z0-9_]+|CLAUDE_CODE_[A-Z0-9_]+)\b', html)))
missing = []
for v in vars:
    low = v.lower()
    if not any(low in t for t in text.values()):
        missing.append(v)
print('total', len(vars), 'missing', len(missing))
for v in missing:
    print(v)
