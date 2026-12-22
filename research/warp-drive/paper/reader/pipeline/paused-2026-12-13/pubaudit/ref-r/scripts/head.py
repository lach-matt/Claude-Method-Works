import sys, json, re
s = open(sys.argv[1]).read()
try:
    d = json.loads(s)
    r = d['results'][0]
    print({k: r.get(k) for k in ('url', 'final_url', 'title', 'author', 'published_date', 'language')})
    t = r.get('text', '')
except Exception as e:
    print('notjson', e)
    t = s
print(t[:1500])
months = 'January|February|March|April|May|June|July|August|September|October|November|December'
pat = r'\b(?:%s)\s+\d{1,2},?\s+20\d\d\b|\b\d{1,2}\s+(?:%s)\s+20\d\d\b' % (months, months)
print('---dates---', sorted(set(re.findall(pat, t)))[:20])
print('---arXiv---', sorted(set(re.findall(r'arXiv:\s*\d{4}\.\d{4,5}', t)))[:10])
