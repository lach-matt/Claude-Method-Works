import sys
P = sys.argv[1]          # P-CLD.md path
root = sys.argv[2]       # scratch reader dir
L = open(P, encoding='utf-8').read().split('\n')
def rng(a, b): return L[a-1:b]
items = [
 ('81', (423,456), (7,410)),
 ('81', (462,463), (467,469)),
 ('81', (473,476), (480,484)),
 ('81', (488,519), (523,528)),
 ('81', (532,533), (537,538)),
 ('81', (542,543), (547,548)),
 ('81', (552,564), (568,581)),
 ('83', (585,586), (590,591)),
 ('81', (598,598), (602,602)),
 ('81', (606,607), (611,617)),
 ('81', (621,622), (626,628)),
]
files = {'81': root+'/chapters/81-class-system.md', '83': root+'/chapters/83-localised-data.md'}
text = {k: open(v, encoding='utf-8').read().split('\n') for k, v in files.items()}
for n, (ch, o, nw) in enumerate(items, 1):
    old = rng(*o); new = rng(*nw)
    t = text[ch]
    hits = [i for i in range(len(t)-len(old)+1) if t[i:i+len(old)] == old]
    print('item', n, 'ch', ch, 'old lines', len(old), 'hits', [h+1 for h in hits], 'new lines', len(new))
    if len(hits) != 1: print('  FIRST OLD:', old[0][:100]); continue
    i = hits[0]
    text[ch] = t[:i] + new + t[i+len(old):]
for k, v in files.items():
    open(v, 'w', encoding='utf-8').write('\n'.join(text[k]))
