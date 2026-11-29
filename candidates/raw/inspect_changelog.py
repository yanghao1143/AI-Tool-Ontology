import re, html, json

h = open('candidates/raw/changelog_phase00_round100.md', encoding='utf-8').read()
for m in re.finditer(r'2\.1\.33[0-9]', h):
    s = max(0, m.start()-120); e = min(len(h), m.end()+120)
    print(repr(html.unescape(re.sub(r'\s+', ' ', h[s:e]))[:240]))
    print('---')
