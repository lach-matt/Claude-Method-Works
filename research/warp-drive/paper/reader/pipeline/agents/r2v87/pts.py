import re
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
L = open(P, encoding='utf-8').read().split('\n')
def grab(start_marker, ncols):
    i = next(k for k,l in enumerate(L) if l.startswith(start_marker))
    rows = {}
    for l in L[i+1:]:
        m = re.match(r'^\s*(\d+)\s+(\d+):\s+(.*)$', l)
        if m:
            v = [int(t) for t in m.group(3).split()]
            assert len(v) == ncols, (l, len(v))
            rows[(int(m.group(1)), int(m.group(2)))] = v
        elif rows and l.strip() and not m:
            break
    return rows
for mk in ('*First kind (u = 10⁻⁵).*', '*Second kind (u = 10⁻⁷).*'):
    T = grab(mk, 28)
    assert len(T) == 576
    ent = sorted(((v, p, q, r) for (p,q),row in T.items() for r,v in enumerate(row)), reverse=True)
    print(mk, 'entries', len(ent), 'top three', ent[:3])
# widths: per (p,q) one integer
i = next(k for k,l in enumerate(L) if l.startswith('*Widths.*'))
print(L[i][:200]); print(L[i+1][:200]); print(L[i+2][:200]); print(L[i+3][:200])
