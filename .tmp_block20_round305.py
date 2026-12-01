import re, html, os
h = open('/tmp/cc_changelog.html', encoding='utf-8', errors='ignore').read()
a = h.find('2.1.332')
b = h.find('2.1.331', a)
block = h[a:b]
# code tags
code = sorted(set(re.findall(r'<code[^>]*>(.*?)</code>', block, re.S)))
code = [html.unescape(re.sub('<[^>]+>', '', c)).strip() for c in code]
print('code-tag tokens:', len(code))
for c in code[:80]:
    print(' *', c[:120])
text = html.unescape(re.sub('<[^>]+>', ' ', block))
text = re.sub(r'\s+', ' ', text)
print('\n--- block text first 1800 chars ---')
print(text[:1800])
