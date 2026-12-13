"""Re-solve the inequalities of thm:tl5-dn (D10-D12) in log space from the constants stored by dnconst.py, at lam = 1
(the text as it stands) with the constant rate L T and with the time-dependent rate int L, without a search floor.
FLOAT, as the constants are.  Usage: python3 -I solve.py r_*.json"""
import json, math, sys
KAP = KAPP = 0.01; VSTAR = 3.5


def solve(r, key, mode):
    ustar = -2.0 if r['case'][1] == 'A' else -1.1
    rho = r['rho']
    fam = {}
    for nm in ('out', 'in'):
        c = dict(r[nm][key]); x = r[nm]
        c.update(T=x['T'], M1=x['M1'], b_min=x['b_min'], b_inf=x['b_inf'], Jhat_inv=x['Jhat_inv'])
        fam[nm] = c

    def logetas(c, le):          # natural logs of eta0, eta1 (eps = e^le; Lambda2 eps T ignored when eps is tiny)
        T = c['T']; LT = c['L'] * T if mode == 'const' else c['Lint']
        eps = math.exp(le) if le > -700 else 0.0
        l0 = math.log(c['Lambda0'] + c['Lambda1'] * T) + le + LT
        a = 2 * (c['Lambda0p'] * c['M1'] + c['Lambda0']) * math.exp(le - l0) + T * c['Jhat'] * (c['Lambda2'] * math.exp(le - l0) + c['L2'])
        l1 = l0 + math.log(a) + LT + c['Lambda2'] * eps * T
        return l0, l1

    def ok(le):
        conds = []
        for nm in ('out', 'in'):
            c = fam[nm]; l0, l1 = logetas(c, le)
            conds += [l0 < math.log(rho), l1 + math.log(c['Jhat_inv']) <= math.log(0.5),
                      l1 + math.log(1 + 2 * (c['Jhat'] + 1) / c['b_min']) <= math.log(0.5)]
        l0o, _ = logetas(fam['out'], le); l0i, l1i = logetas(fam['in'], le)
        e0o, e0i, e1i = (math.exp(min(x, 50)) for x in (l0o, l0i, l1i))
        e2i = e0i + 2 * (fam['in']['b_inf'] + 1) * e1i / fam['in']['b_min']
        eta = max(KAPP * (VSTAR - 0.5) + e0o, KAP * (ustar + 10) + 3 * e0i)
        return all(conds) and e2i * e0o < 0.5 and eta < min(ustar + 10, VSTAR - 0.5) and le <= 0
    lo, hi = -5000.0, 0.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    l10 = lo / math.log(10)
    return l10, l10 - math.log10(r['eps_s'])


for fn in sys.argv[1:]:
    r = json.load(open(fn))
    out = [r['case'], r['source']]
    for key, mode in (('at_lam1', 'const'), ('at_lam1', 'int'), ('at_lam_best', 'int')):
        le, ls = solve(r, key, mode)
        out.append('%s/%s: log10 eps_max %.2f, log10 s_req %.2f' % (key, mode, le, ls))
    print(' | '.join(out))
