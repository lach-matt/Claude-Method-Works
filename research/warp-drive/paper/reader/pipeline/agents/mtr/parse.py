import re, json, sys
P = open('proofs/P-TR.md', encoding='utf-8').read().split('\n')
start = P.index('### Placement')
cw = P.index('### Crosswalk rows')
pl = P[start:cw]
# find item starts
items = {}
idx = [i for i, l in enumerate(pl) if re.match(r'^\*\d+\. ', l)]
idx.append(len(pl))
for a, b in zip(idx, idx[1:]):
    n = int(re.match(r'^\*(\d+)\. ', pl[a]).group(1))
    block = pl[a:b]
    # header lines until line ending with 'Old:'
    oi = [i for i, l in enumerate(block) if l.endswith('Old:')]
    ni = [i for i, l in enumerate(block) if l == 'New:']
    if not oi:
        items[n] = None; continue
    assert len(oi) == 1 and len(ni) == 1, (n, oi, ni)
    o, nn = oi[0], ni[0]
    assert block[o+1] == '' and block[nn-1] == '' and block[nn+1] == ''
    old = block[o+2:nn-1]
    new = block[nn+2:]
    while new and new[-1] == '': new.pop()
    assert '' not in old and '' not in new, n
    items[n] = (old, new)
json.dump({k: v for k, v in items.items()}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for k, v in items.items():
    print(k, None if v is None else (len(v[0]), len(v[1])))
