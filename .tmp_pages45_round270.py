import json, re, html, pathlib, urllib.parse
root=pathlib.Path('.')
D=json.load(open(root/'claude_code_ontology.json'))
labels=[x['label'].lower() for x in D['instances']]
ids=[x['id'].lower() for x in D['instances']]
for f in sorted((root/'candidates/raw/phase45_round270/pages').iterdir()):
    h=f.read_text(errors='ignore')
    title=re.search(r'<title>(.*?)</title>',h,re.S|re.I)
    heads=re.findall(r'<h[123][^>]*>(.*?)</h[123]>',h,re.S|re.I)
    heads=[html.unescape(re.sub('<[^>]+>','',x)).strip() for x in heads]
    heads=[x for x in heads if x]
    print('\n###',f.name,'TITLE',html.unescape(re.sub('<[^>]+>','',title.group(1))).strip() if title else '')
    for x in heads[:25]: print('-',x[:150])
