import json, re, html, pathlib
root=pathlib.Path('.')
h=(root/'candidates/raw/phase45_round270/changelog.html').read_text(errors='ignore')
text=html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>',' ',h,flags=re.S|re.I))
text=re.sub(r'<[^>]+>','\n',text)
lines=[re.sub(r'\s+',' ',x).strip() for x in text.splitlines()]
lines=[x for x in lines if x]
occ=[i for i,x in enumerate(lines) if x=='2.1.332']
print('occurrences',occ)
for o in occ:
    nxt=next((i for i,x in enumerate(lines[o+1:],o+1) if re.fullmatch(r'2\.1\.\d+',x)),o+80)
    print('\n--- occurrence',o,'next',nxt,'---')
    for x in lines[o:nxt]: print(x[:220])
# existing 332 IDs
D=json.load(open(root/'claude_code_ontology.json'))
print('\nExisting 332:')
for x in D['instances']:
    if '2_1_332' in x['id']: print(x['id'],'|',x['label'])
