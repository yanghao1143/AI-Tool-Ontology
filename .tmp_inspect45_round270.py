import json, re, html, pathlib, urllib.request, urllib.parse, collections, sys

root = pathlib.Path('.')
D = json.load(open(root/'claude_code_ontology.json'))
T = json.load(open(root/'tbox_definition.json'))

def norm_url(u):
    if not u: return ''
    p = urllib.parse.urlsplit(u)
    return urllib.parse.urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip('/'), '', ''))

sources = set()
labels = []
for x in D['instances']:
    labels.append(x['label'].lower())
    for s in x.get('sources', []):
        sources.add(norm_url(s))

overview = (root/'candidates/raw/phase45_round270/overview.html').read_text(errors='ignore')
links = sorted(set('/docs/en/' + p for p in re.findall(r'href="/docs/en/([^"?#]+)', overview)))
missing = []
for path in links:
    url = 'https://code.claude.com' + path
    if norm_url(url) not in sources:
        missing.append((path, url))
print('LINKS', len(links), 'MISSING_URL', len(missing))
for p,u in missing: print('MISS', p)

# Fetch missing pages and extract headings/title
for p,u in missing:
    try:
        with urllib.request.urlopen(u, timeout=15) as r:
            body = r.read().decode('utf-8', errors='ignore')
    except Exception as e:
        print('FETCH_FAIL', p, e); continue
    title = re.search(r'<title>(.*?)</title>', body, re.S|re.I)
    heads = re.findall(r'<h[123][^>]*>(.*?)</h[123]>', body, re.S|re.I)
    clean = [html.unescape(re.sub(r'<[^>]+>','',h)).strip() for h in heads]
    clean = [h for h in clean if h]
    print('\nPAGE', p, 'TITLE', html.unescape(re.sub(r'<[^>]+>','',title.group(1))).strip() if title else '')
    for h in clean[:20]: print('  H', h[:140])

# Changelog latest section: parse version headings and list text near 2.1.332
ch = (root/'candidates/raw/phase45_round270/changelog.html').read_text(errors='ignore')
# strip tags for text chunks
text = html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>', ' ', ch, flags=re.S|re.I))
text = re.sub(r'<[^>]+>', '\n', text)
lines = [re.sub(r'\s+', ' ', x).strip() for x in text.splitlines()]
lines = [x for x in lines if x]
idx = [i for i,x in enumerate(lines) if '2.1.332' in x]
print('\nCHANGELOG_332_LINES', idx[:5])
for i in idx[:1]:
    for x in lines[max(0,i-2):i+35]: print('CL', x[:180])

# Existing label keyword match for changelog phrases
print('\nTBOX', len(T['classes']), len(T['relation_types']), len(T['standard_terms']), len(T['alignments']), len(T['validation_rules']))
