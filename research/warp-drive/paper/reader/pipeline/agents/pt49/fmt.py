import pickle
ints, q = pickle.load(open('frakD.pkl','rb'))
S = pickle.load(open('frakS_pi.pkl','rb'))
def grp(n, first_width, width=110, indent='        '):
    sgn = '−' if n < 0 else ''
    d = str(abs(n))
    # groups of 10 from the left? use groups from the right for alignment
    r = len(d) % 10
    groups = ([d[:r]] if r else []) + [d[j:j+10] for j in range(r, len(d), 10)]
    lines = []; cur = sgn
    lim = first_width
    for g in groups:
        add = (g if cur in ('', '−') else ' ' + g)
        if len(cur) + len(add) > lim:
            lines.append(cur); cur = g; lim = width - len(indent)
        else:
            cur += add
    lines.append(cur)
    return lines
out = []
out.append('D table')
for j, a in enumerate(ints):
    deg = 9 - j
    lab = '    𝔡_%d = ' % deg
    ls = grp(a, 110 - len(lab))
    out.append(lab + ls[0])
    for l in ls[1:]: out.append('            ' + l)
out.append('S table')
for (a, b) in sorted(S, key=lambda m: (m[1], -m[0])):
    v = S[(a,b)]
    lab = '    s(%d,%d) = ' % (a, b)
    ls = grp(v, 110 - len(lab))
    out.append(lab + ls[0])
    for l in ls[1:]: out.append('              ' + l)
open('tables.txt','w').write('\n'.join(out))
print(max(len(l) for l in out), len(out))
