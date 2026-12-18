import re, sys, json
src = open(sys.argv[1], encoding='utf-8').read().split('\n')
blocks = []
i = 0
while i < len(src):
    if src[i].strip() == '```text':
        j = i + 1
        while src[j].strip() != '```':
            j += 1
        blocks.append((i + 2, j, '\n'.join(src[i+1:j])))
        i = j + 1
    else:
        i += 1
for k, (a, b, t) in enumerate(blocks):
    print(k, a, b, len(t.split('\n')))
json.dump([t for _, _, t in blocks], open(sys.argv[2], 'w'), ensure_ascii=False)
