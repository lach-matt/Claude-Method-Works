import re, sys, json
src = open(sys.argv[1], encoding='utf-8').read().split('\n')
a = src.index('### Chapter 33')
b = src.index('### Chapter 23')
items = []
cur = None
i = a
while i < b:
    l = src[i]
    m = re.match(r'^\*\*(C33-\d+)\.', l)
    if m:
        cur = {'name': m.group(1), 'line': i + 1, 'blocks': [], 'head': l}
        items.append(cur)
    if l.strip() == '```text' and cur is not None:
        j = i + 1
        while src[j].strip() != '```':
            j += 1
        cur['blocks'].append('\n'.join(src[i+1:j]))
        i = j + 1
        continue
    i += 1
for it in items:
    print(it['name'], it['line'], len(it['blocks']), it['head'][:90])
json.dump({'items': items, 'sec': '\n'.join(src[0:575])}, open(sys.argv[2], 'w'), ensure_ascii=False)
