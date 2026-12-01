import re, html, json, glob, os
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
blob='\n'.join((i['id']+' '+i['label']+' '+(i.get('summary') or '')).lower() for i in o['instances'])
def clean(t):
    t=html.unescape(re.sub('<[^>]+>',' ',t))
    return re.sub(r'\s+',' ',t).strip()
for f in sorted(glob.glob('candidates/raw/round191/*.html')):
    raw=open(f,encoding='utf-8').read()
    raw=re.sub(r'<script.*?</script>|<style.*?</style>',' ',raw,flags=re.S)
    heads=[]
    for m in re.finditer(r'<h([234])[^>]*>(.*?)</h\1>',raw,re.S):
        h=clean(m.group(2))
        if h and len(h)>3: heads.append(h)
    miss=[]
    for h in heads:
        key=h.lower()
        if key not in blob and not any(w in key for w in ['overview','prerequisite','installation','get started','next steps','on this page']):
            miss.append(h)
    print('\n==',os.path.basename(f),'==')
    for h in miss[:30]: print(' -',h[:110])
