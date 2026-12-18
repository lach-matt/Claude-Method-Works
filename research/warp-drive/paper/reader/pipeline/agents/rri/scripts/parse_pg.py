import re, sys, json
src = open(sys.argv[1], encoding='utf-8').read().split('\n')
hdr = re.compile(sys.argv[3])
secs = []
cur = None
i = 0
while i < len(src):
    l = src[i]
    if l.startswith('#'):
        m = hdr.match(l)
        if m:
            cur = {'name': m.group(1), 'line': i + 1, 'blocks': []}
            secs.append(cur)
        elif l.startswith('## ') or l.startswith('### '):
            cur = None
    if l.strip() == '```text' and cur is not None:
        j = i + 1
        while src[j].strip() != '```':
            j += 1
        cur['blocks'].append('\n'.join(src[i+1:j]))
        i = j + 1
        continue
    i += 1
for s in secs:
    print(s['name'], s['line'], len(s['blocks']))
json.dump(secs, open(sys.argv[2], 'w'), ensure_ascii=False)
