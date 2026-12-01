import re, html, json, glob

ont = json.load(open('claude_code_ontology.json'))
inst = ont['instances']
blob = {i['id']: (' '.join([i.get('label', ''), i.get('name', ''), i.get('summary', ''),
                            i.get('description', ''), i['id']])).lower() for i in inst}

CSS = re.compile(r'^--(accent|bg|gray|background|banner|assistant|always|spinner|border|text|panel|mod|shadow|radius|scroll|content|sidebar|modal|sheet|status|footer|header|tab|button|input|code|checkbox|chip|kicker|switch|tooltip|tree|line|link|icon|dim|muted|error|warn|success|brand|pro|secondary|main|editor|menu|card|hover|focus|width|height|spacing|padding|margin|font|size|color|opacity|z-index|box|radius|scroll-mt)')

for f in sorted(glob.glob('/tmp/cc_*.html')):
    t = open(f, encoding='utf-8', errors='ignore').read()
    plain = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    plain = re.sub(r'\s+', ' ', plain)
    toks = set(re.findall(r'--[a-z0-9][a-z0-9-]+', plain))
    miss = [x for x in sorted(toks) if not CSS.match(x) and not any(x.lower() in b for b in blob.values())]
    if miss:
        print('==', f.split('/')[-1], len(miss))
        for m in miss:
            print('    ', m)
