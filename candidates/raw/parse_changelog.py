import re, html, json

h = open('candidates/raw/changelog_phase00_round100.md', encoding='utf-8').read()
ont = json.load(open('claude_code_ontology.json', encoding='utf-8'))
existing_ids = {i['id'] for i in ont['instances']}
existing_labels = {i.get('label', '').lower() for i in ont['instances']}

# Extract Update blocks by label
blocks = re.findall(r'Update,\{label:`(2\.1\.\d+)`,description:`([^`]*)`,id:`([^`]*)`,children:\[(.*?)\]\}\)', h)
print('blocks parsed', len(blocks))
for label, date, slug, body in blocks[:4]:
    # list item children text
    items = re.findall(r'_jsx\(_components\.li,\{children:(.*?)\}\)', body)
    print('\n==', label, date, 'items', len(items))
    for it in items:
        txt = html.unescape(re.sub(r'`', '', re.sub(r'_jsx\([^)]*\)', '', it)))
        txt = re.sub(r'\s+', ' ', txt).strip()
        print(' -', txt[:180])
