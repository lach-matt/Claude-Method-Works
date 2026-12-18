# Independent check of f_ll for the approximants of def:tl5-approximants, from the paper's own definitions.
import sys, re, math
from fractions import Fraction as Fr
src = sys.argv[1]
lines = open(src, encoding='utf-8').read().split('\n')
# section 2726..10201 (1-based) of 96-tables.md
sec = lines[2725:10201]
tables = {1: {}, 2: {}}
kind = None; cur = None
hdr = re.compile(r'^(R|m|n|W|s), i = (\d+):$')
for ln in sec:
    s = ln.strip()
    if s.startswith('*First table'): kind = 1; cur = None; continue
    if s.startswith('*Second table'): kind = 2; cur = None; continue
    m = hdr.match(s)
    if m and kind:
        cur = (m.group(1), int(m.group(2))); tables[kind][cur] = []; continue
    if cur and s and re.fullmatch(r'[−0-9 ]+', s):
        tables[kind][cur].extend(int(w.replace('−', '-')) for w in s.split())
    elif cur and s:
        cur = None
for k in (1, 2):
    bad = [key for key, v in tables[k].items() if len(v) != 496]
    print('kind', k, 'blocks', len(tables[k]), 'incomplete', bad)
def coeffs(k, F):
    # C[i][j][kk] as integers (x1e-18)
    return [[tables[k][(F, i)][j*16:(j+1)*16] for j in range(31)] for i in range(25)]
def cheb(n, x):
    T = [Fr(1), x]
    for _ in range(2, n+1): T.append(2*x*T[-1] - T[-2])
    return T[:n+1]
def cheb_d(n, x):
    # values, first and second derivatives of T_j at x, exact
    T = [Fr(1), x]; D = [Fr(0), Fr(1)]; DD = [Fr(0), Fr(0)]
    for _ in range(2, n+1):
        T.append(2*x*T[-1] - T[-2]); D.append(2*T[-2] + 2*x*D[-1] - D[-2]); DD.append(4*D[-2] + 2*x*DD[-1] - DD[-2])
    return T[:n+1], D[:n+1], DD[:n+1]
def field(k, F, t, s, x):
    C = coeffs(k, F)
    Tt = cheb(24, t); Ts, Ds, DDs = cheb_d(30, s); Tx = cheb(15, x)
    v = [Fr(0)] * 3
    for i in range(25):
        for j in range(31):
            row = C[i][j]
            inner = sum(row[kk] * Tx[kk] for kk in range(16))
            if inner == 0: continue
            w = Tt[i] * inner
            v[0] += w * Ts[j]; v[1] += w * Ds[j]; v[2] += w * DDs[j]
    return [a * Fr(1, 10**18) for a in v]
def fll_over_rho(k, t, s, x):
    c = Fr(40, 21)
    R, Rs, Rss = field(k, 'R', t, s, x)
    m, ms, mss = field(k, 'm', t, s, x)
    n, ns, nss = field(k, 'n', t, s, x)
    W, Ws, Wss = field(k, 'W', t, s, x)
    Rv, Rvv = c*Rs, c*c*Rss; mv, mvv = c*ms, c*c*mss; nv, nvv = c*ns, c*c*nss; Wv = c*Ws
    Pv = (2*(1+x)*mv - (1-x)*nv)/3; Pvv = (2*(1+x)*mvv - (1-x)*nvv)/3
    Qv = (2*(1-x)*nv - (1+x)*mv)/3; Qvv = (2*(1-x)*nvv - (1+x)*mvv)/3
    lR_v = Rv/R; lR_vv = Rvv/R - Rv*Rv/(R*R)
    zv = lR_v - (Pv + Qv); zvv = lR_vv - (Pvv + Qvv)
    Av = lR_v + Pv; Avv = lR_vv + Pvv
    Bv = lR_v + Qv; Bvv = lR_vv + Qvv
    om = Wv; kz = zv
    NLL = -zvv + 2*om*kz - kz*kz - sum(pvv - 2*om*pv + pv*pv for pv, pvv in ((Av, Avv), (Bv, Bvv)))
    return NLL, R
if __name__ == '__main__':
    from decimal import Decimal, getcontext
    getcontext().prec = 40
    def show(k, t, s, x, label):
        NLL, R = fll_over_rho(k, t, s, x)
        q = NLL * R**4   # f_ll * sqrt(72)
        val = Decimal(q.numerator) / Decimal(q.denominator) / Decimal(72).sqrt()
        print(label, 'kind', k, 'f_ll =', val)
        return val
    t0 = Fr(-23, 24); s23 = Fr(23, 24); x10 = Fr(-21, 32)
    show(1, t0, s23, x10, '(t0,t23,x10)')
    # x6 = -1 + (d6 + d7)/2 is irrational; use a 40-digit rational approximation
    getcontext().prec = 60
    c = Decimal(1) - Decimal(str(math.cos(math.pi/32)))  # float cos is enough to locate the point; refine below
    import mpmath
    mpmath.mp.dps = 50
    d = lambda kk: (1 - mpmath.cos(mpmath.pi/32)) * mpmath.mpf(3)/2**kk if False else (1 - mpmath.cos(mpmath.pi/32)) * (mpmath.mpf(3)/2)**kk
    x6 = -1 + (d(6) + d(7))/2
    x6r = Fr(mpmath.nstr(x6, 45))
    print('x6 =', mpmath.nstr(x6, 25))
    show(1, t0, s23, x6r, '(t0,t23,x6)')
    show(2, t0, s23, x6r, '(t0,t23,x6)')
