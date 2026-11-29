import json, re, pathlib
from bs4 import BeautifulSoup
root = pathlib.Path('/home/user/Doubao/chats/38456989767971842/claude-code-resources')
o = json.load(open(root/'claude_code_ontology.json', encoding='utf-8'))
text = []
for i in o['instances']:
    parts = [i.get('id',''), i.get('label',''), i.get('summary','')]
    parts += i.get('sources', []) if isinstance(i.get('sources'), list) else []
    text.append(' '.join(parts).lower())
html = (root/'candidates/raw/round141_settings.html').read_text(encoding='utf-8', errors='ignore')
soup = BeautifulSoup(html, 'html.parser')
keys = set()
for code in soup.find_all('code'):
    t = code.get_text(' ', strip=True)
    if re.fullmatch(r'[a-zA-Z][a-zA-Z0-9]*(?:\.[a-zA-Z0-9]+)+', t) and len(t) < 80:
        keys.add(t)
missing = []
for k in sorted(keys):
    if not any(k.lower() in t for t in text):
        missing.append(k)
print('setting keys', len(keys), 'missing', len(missing))
for k in missing: print(k)
