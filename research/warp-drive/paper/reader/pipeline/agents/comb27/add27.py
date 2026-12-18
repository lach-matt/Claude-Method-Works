"""COMB27 attribution (computed, from the records): the 2 x 2 of (levers of rounds 26-27 off/on) x (DZ-FIX2's per-point
patch dz1pt,ztpt,dz2,zfr off/on), in each configuration, at level four, every cell re-optimised by the rule.
ZSC: base = the pins' record (pgrd25 ZSC in D_A, scopeh ZS in D*), patch = _PSC here (D_A) or dzfix ZSC_PTG (D*),
     levers = _LSC here, both = _XSC here.
ZSY: base = pgrd25 ZSY, patch = _PSY here, levers = round 27's _MA (pgrd27), both = _XSY here.
For f/10 and rho/10 (log10): the gains of each factor alone, of both, and the interaction = both - patch - levers
(0: the gains add; < 0: they overlap; > 0: they reinforce)."""
import json, os
D0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
def fr(fn):
    if not os.path.exists(D0 + fn): return None
    J = json.load(open(D0 + fn)); v = J[list(J)[0]]['rule']['1|-']; return (v[1] - 1, v[2] - 1)
for s, u, nm in (('1', '-2.0', '(1, D_A)'), ('2', '-2.0', '(2, D_A)'), ('1', '-1.1', '(1, D*)'), ('2', '-1.1', '(2, D*)')):
    c = 's%s_4_%s_vq_dDK' % (s, u)
    cells = {'ZSC': (('pgrd25/levelV_%s_ZSC.json' % c) if u == '-2.0' else ('scopeh/levelV_%s_ZS.json' % c),
                     ('comb27/levelV_%s_PSC.json' % c) if u == '-2.0' else ('dzfix/levelV_%s_ZSC_PTG.json' % c),
                     'comb27/levelV_%s_LSC.json' % c, 'comb27/levelV_%s_XSC.json' % c),
             'ZSY': ('pgrd25/levelV_%s_ZSY.json' % c, 'comb27/levelV_%s_PSY.json' % c, 'pgrd27/levelV_%s_MA.json' % c,
                     'comb27/levelV_%s_XSY.json' % c)}
    for cf, (b, p, l, x) in cells.items():
        B, P, L, X = fr(b), fr(p), fr(l), fr(x)
        out = []
        for i, q in ((0, 'f'), (1, 'rho')):
            g = lambda Y: (Y[i] - B[i]) if (Y and B) else None
            gp, gl, gx = g(P), g(L), g(X)
            it = (gx - gp - gl) if None not in (gp, gl, gx) else None
            fmt = lambda z: ' n/a  ' if z is None else '%+.5f' % z
            out.append('%s: patch %s levers %s both %s interaction %s' % (q, fmt(gp), fmt(gl), fmt(gx), fmt(it)))
        print('%-9s %s base %s | %s' % (nm, cf, 'f/10 %.5f rho/10 %.5f' % B if B else 'n/a', ' || '.join(out)))
