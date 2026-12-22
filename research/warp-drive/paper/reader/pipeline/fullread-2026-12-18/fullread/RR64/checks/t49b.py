# RR64 check: the sign tables of sec:tab-t49 (brackets of D, the cubics S(k, .), 3 <= k <= 51), exact arithmetic.
import re
from fractions import Fraction
import flint
TAB = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
L = open(TAB, encoding='utf-8').read().split('\n')
def num(s): return int(s.replace('−', '-').replace(' ', ''))
def parse_block(lo, hi, pat):
    out = {}; cur = None
    for n in range(lo-1, hi):
        t = L[n]; m = re.match(pat, t)
        if m: cur = m.group(1); out[cur] = m.group(2)
        elif cur and re.match(r'^\s{8,}[−0-9]', t): out[cur] += ' ' + t.strip()
        else: cur = None
    return {a: num(b) for a, b in out.items()}
D = parse_block(2256, 2300, r'^\s+𝔡_(\d) = (.*)$')
S = parse_block(2302, 2360, r'^\s+s_\((\d+,\d)\) = (.*)$')
Dp = flint.fmpz_poly([D[str(j)] for j in range(10)])
def lead(v, d=4):
    sgn = '-' if v < 0 else ''
    a = abs(v); s = str(a); e = len(s) - 1
    return f"{sgn}{s[0]}.{s[1:1+d]}e{e}"   # truncated leading digits
def sup(t):
    tr = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
    m = re.match(r'(−?)(\d)\.(\d+)…·10(.*)$', t.strip())
    return f"{'-' if m.group(1) else ''}{m.group(2)}.{m.group(3)}e{m.group(4).translate(tr)}"
bad = 0
for n in range(2263, 2302):
    m = re.match(r'^\| (\d+) \| (.*?) \| (.*?) \|$', L[n-1])
    if not m: continue
    nn = int(m.group(1)); a = Dp(nn); b = Dp(nn+1)
    ok = lead(a) == sup(m.group(2)) and lead(b) == sup(m.group(3))
    print('D bracket', nn, lead(a), lead(b), 'printed', sup(m.group(2)), sup(m.group(3)), 'OK' if ok else 'MISMATCH')
    bad += not ok
# real roots of D
rts = flint.acb_poly([D[str(j)] for j in range(10)]).roots()
flint.ctx.dps = 40
for r in sorted(rts, key=lambda z: float(z.real.mid())):
    print('root of D:', r.real.str(25), ' imag', r.imag.str(5))
# ---- cubics
tab = {}
for n in range(2364, 2416):
    m = re.match(r'^\| (\d+) \| ([−+]{4}) \| (\d+) \| (.*?) \| (.*?) \| ([−+]) \| ([\d.]+) \|$', L[n-1])
    if m: tab[int(m.group(1))] = m.groups()[1:]
print('cubic rows parsed:', len(tab))
for kk in range(3, 52):
    c = [sum(v*kk**int(a.split(',')[0]) for a, v in S.items() if int(a.split(',')[1]) == b) for b in range(4)]
    sg = ''.join('−' if c[b] < 0 else '+' for b in (3, 2, 1, 0))
    p = flint.fmpz_poly(c)
    # unique positive real root? count sign changes, discriminant
    a3, a2, a1, a0 = c[3], c[2], c[1], c[0]
    disc = 18*a3*a2*a1*a0 - 4*a2**3*a0 + a2**2*a1**2 - 4*a3*a1**3 - 27*a3**2*a0**2
    ds = '+' if disc > 0 else '−'
    roots = [r for r in flint.acb_poly(c).roots() if r.imag.contains(0)]
    real = sorted(float(r.real.mid()) for r in roots)
    pos = [r for r in roots if r.real > 0]
    rt = pos[0].real if pos else None
    # l_k: largest l with l(l+2) < root
    import math
    x = float(rt.mid())
    l = int((math.isqrt(int(x)+1)) - 1)
    while (l+1)*(l+3) < x: l += 1
    while l*(l+2) > x: l -= 1
    v1 = p(l*(l+2)); v2 = p((l+1)*(l+3))
    pr = tab[kk]
    ok = (sg == pr[0] and str(l) == pr[1] and lead(v1) == sup(pr[2]) and lead(v2) == sup(pr[3]) and ds == pr[4])
    rs = rt.str(12, radius=False)
    print(kk, sg, l, lead(v1), lead(v2), ds, rs, '| printed', pr[0], pr[1], sup(pr[2]), sup(pr[3]), pr[4], pr[5], 'OK' if ok else 'MISMATCH', 'nreal', len(real))
    bad += not ok
print('mismatches:', bad)
# ---- the printed roots to ten significant digits
import mpmath as mp
mp.mp.dps = 40
badr = 0
for kk in range(3, 52):
    c = [sum(v*kk**int(a.split(',')[0]) for a, v in S.items() if int(a.split(',')[1]) == b) for b in range(4)]
    rr = [r for r in mp.polyroots([c[3], c[2], c[1], c[0]], maxsteps=200, extraprec=200) if abs(mp.im(r)) < 1e-20 and mp.re(r) > 0]
    r = mp.re(rr[0]); pr = tab[kk][5]
    nd = len(pr.replace('.', ''))
    ok = mp.nstr(r, nd) == pr or abs(r - mp.mpf(pr)) <= mp.mpf(10)**(len(str(int(r))) - 10)/2
    if not ok: badr += 1; print('root mismatch', kk, mp.nstr(r, 15), pr)
print('cubic root mismatches (10 digits):', badr)
