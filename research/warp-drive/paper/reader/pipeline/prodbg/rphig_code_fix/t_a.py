"""PHI-G test (a) on the complete small case tB2 (reader/rule/cfg/tB2.cfg, run here into S/phig/tB2):
 a1. exact: the integers of case.txt, as the polynomial G_ij of eq:appc-fields in the element chart, reproduce rule's
     node values Gamma (the element files elem_00..02.bin) at the exact Chebyshev nodes t_a = -cos(pi a/N_t),
     sigma_b = -cos(pi b/N_s), x_k = cos(pi k/M_e), to within the rounding of z (1/2 10^-p per coefficient) -- in arb at
     300 bits, so a failure of any convention (axis order, node orientation, field order, block/element map) shows;
 a2. rigorous: prodbg's enclosures over thin cells around nodes (the jets of cell_jets, order 3, Taylor-model order 3)
     contain rule's value there: R_s + (v - 1/2)^4 Gamma for R and W, (v - 1/2)^4 Gamma for m, n, s, at nodes off the
     strips (where chi_i psi_j = 1), with R_s from an mpmath solve (float, 50 digits); at every sampled node, also the
     mpmath value of the full blended g-hat (prodfl.value_mp, float);
 a3. the digests' spot values: R_s(xi0, 1/2) and R_s(first node of cell (0, 0)) against mpmath and against prodbg's
     seed enclosure on a thin cell containing the point; the digests' S1, S2, S0 (10^p G at the corners and centre)
     against prodbg's own-polynomial enclosure on thin cells there."""
import sys, os, time, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fractions import Fraction as Fr
import prodbg as PB
import prodfl as PF
import elemfile as EF
from prodbg import TK, BJ, arb, ctx
import mpmath as mp

D = PB.HERE + '/tB2'
ok_all = True
res = {}
ctx.prec = 300
case = PB.Case(D + '/case.txt', PB.HERE + '/tB2.cfg', '1A', digests=D + '/digests.txt', keep_ints=True)
print('case', case.case_sha, 'blocks', len(case.blocks), '(digests: per-block sha256, nonzero, S1, S2, S0, z000.. and the case sha agree)')
els = sorted(case.el)                     # config order = (i, j) ascending; e = index
G = {}
for s in range(3):
    fn = D + '/elem_%02d.bin' % s
    sha = EF.sha256_file(fn)
    assert sha == open(fn + '.sha256').read()[:64], 'sha'
    r = EF.scan(fn, want_all=True)
    assert r['digest'] == case.cfg['digest'] and r['seg'] == s and r['order_ok'] and r['trailing'] == 0
    print('elem_%02d: sha256 ok, header digest = parameter digest, %d records, counts %s' % (s, r['nrec'], r['counts']))
    for (e, a, b), v in r['recs'].items():
        assert (e, a, b) not in G
        G[(e, a, b)] = (v, r['nxe'][e])
for e, (i, j) in enumerate(els):
    E = case.el[(i, j)]
    assert sum(1 for k in G if k[0] == e) == (E['Nt'] + 1) * (E['Ns'] + 1), 'element %d: nodes missing' % e

# ---------------------------------------------------------------------------------------------------- a1
print('\n(a1) exact: G_ij(nodes) - Gamma, arb 300 bits')
pi = arb.pi()
worst = 0.0
for e, (i, j) in enumerate(els):
    E = case.el[(i, j)]; Nt, Ns, Me = E['Nt'], E['Ns'], E['Me']
    Tt = [[(pi * n * (Nt - a) / Nt).cos() for a in range(Nt + 1)] for n in range(Nt + 1)]
    Ts = [[(pi * m * (Ns - b) / Ns).cos() for b in range(Ns + 1)] for m in range(Ns + 1)]
    Tx = [[(pi * l * k / Me).cos() for k in range(Me + 1)] for l in range(Me + 1)]
    for fi, f in enumerate(PB.FIELDS):
        blk = case.blocks[(i, j, f)]; Z = blk['z']; p = blk['p']
        ncoef = int(np.count_nonzero(Z != 0))
        bound = arb(ncoef) / 2 / arb(10) ** p
        # contract x, then sigma, then t (exact ints -> arb)
        Zx = [[[sum((arb(int(Z[n, m, l])) * Tx[l][k] for l in range(Me + 1) if Z[n, m, l]), arb(0)) for k in range(Me + 1)]
               for m in range(Ns + 1)] for n in range(Nt + 1)]
        Zs = [[[sum((Ts[m][b] * Zx[n][m][k] for m in range(Ns + 1)), arb(0)) for k in range(Me + 1)] for b in range(Ns + 1)]
              for n in range(Nt + 1)]
        mx = arb(0); bad = 0
        for a in range(Nt + 1):
            for b in range(Ns + 1):
                v, nxe = G[(e, a, b)]
                assert nxe == Me + 1
                for k in range(Me + 1):
                    g = sum((Tt[n][a] * Zs[n][b][k] for n in range(Nt + 1)), arb(0)) / arb(10) ** p
                    gam = arb(v[fi * nxe + k]) / arb(2) ** 320
                    d = abs(g - gam)
                    if d > mx:
                        mx = d
                    if not (d <= bound):
                        bad += 1
        rel = float((mx / bound).upper())
        worst = max(worst, rel)
        print('  element (%d,%d) %s: max |G - Gamma| <= %.3e; bound n_coef/2 10^-p = %.3e (%d coefficients); ratio %.3f; over the bound: %d'
              % (i, j, f, float(mx.upper()), float(bound.mid()), ncoef, rel, bad))
        ok_all &= bad == 0
res['a1_worst_ratio'] = worst
print('  a1 worst ratio to the bound: %.4f -> %s' % (worst, 'PASS' if worst <= 1 else 'FAIL'))


# ---------------------------------------------------------------------------------------------------- a2
def u_of(E, t):
    return -1 + PF.mp.sinh(PF.mp.mpf(E['m'].numerator) / E['m'].denominator + PF.mp.mpf(E['h'].numerator) / E['h'].denominator * t) / 500


def in_strip(case, i, j, xi, v):
    """False only where chi_i psi_j = 1 for sure: xi in [c_(i-1) + d, c_i - d] and v in [c'_(j-1) + d', c'_j - d'] (the
    region's ends for the first and last element), with margins 1e-9 inward; True elsewhere (strips, and the parts of
    B_ij outside U_ij, where the element's weight is below 1 or 0)"""
    L = PB.LAYOUTS[case.lay]
    cx = [-1e9] + [float(c) for c in L['c']] + [1e9]; d = float(L['d'])
    cv = [-1e9] + [float(c) for c in PB.VLAY['c']] + [1e9]; dv = float(PB.VLAY['d'])
    inside = (cx[i - 1] + d + 1e-9 <= xi <= cx[i] - d - 1e-9) and (cv[j - 1] + dv + 1e-9 <= v <= cv[j] - dv - 1e-9)
    return not inside


print('\n(a2) rigorous enclosures on thin cells around nodes contain rule\'s values (seed by mpmath, float)')
TK.set_order(3)
random.seed(7)
g24 = 2.0 ** -24
nodes_checked = 0; strip_checked = 0; fails = []
mp.mp.dps = 50
maxrad = {k: 0.0 for k in PB.FIELDS}
for e, (i, j) in enumerate(els):
    E = case.el[(i, j)]; Nt, Ns, Me = E['Nt'], E['Ns'], E['Me']
    bg = case.bg(i, j)
    allnodes = [(a, b, k) for a in range(Nt + 1) for b in range(Ns + 1) for k in range(Me + 1)]
    pick = random.sample(allnodes, 48)
    cells = []
    for (a, b, k) in pick:
        t = -math.cos(math.pi * a / Nt); s = -math.cos(math.pi * b / Ns); x = math.cos(math.pi * k / Me)
        cs = [round(q / g24) * g24 for q in (t, s, x)]
        cells.append([[c - g24, c + g24] for c in cs])
    cells = np.array(cells)
    t0 = time.process_time()
    F, (Ut, Vt, X) = bg.cell_jets(cells, 3)
    cpu = time.process_time() - t0
    nstrip_e = 0
    for q, (a, b, k) in enumerate(pick):
        tq = -mp.cos(mp.pi * a / Nt); sq = -mp.cos(mp.pi * b / Ns); xq = mp.cos(mp.pi * k / Me)
        u = u_of(E, tq); v = mp.mpf(E['mv'].numerator) / E['mv'].denominator + mp.mpf(E['hv'].numerator) / E['hv'].denominator * sq
        xi = float(mp.asinh((u + 1) * 500))
        full = PF.value_mp(case, u, v, xq)
        vals, nxe = G[(e, a, b)]
        strip = in_strip(case, i, j, xi, float(v))
        if not strip:
            Rs, Ws = PF.seed_mp(u, v)
            e4 = (v - mp.mpf(1) / 2) ** 4
            ref = {}
            for fi, f in enumerate(PB.FIELDS):
                gam = mp.mpf(vals[fi * nxe + k]) / mp.mpf(2) ** 320
                ref[f] = (Rs if f == 'R' else Ws if f == 'W' else 0) + e4 * gam
        for f in PB.FIELDS:
            B = F[f].c[0][q].to_ball()
            lo, hi = float(B.mid) - float(B.rad), float(B.mid) + float(B.rad)
            maxrad[f] = max(maxrad[f], float(B.rad))
            tests = [('full', full[f])] + ([] if strip else [('rule', ref[f])])
            for nm, val in tests:
                vf = float(val)
                if not (lo - 1e-14 * abs(vf) <= vf <= hi + 1e-14 * abs(vf)):
                    fails.append((i, j, a, b, k, f, nm, vf, lo, hi))
        nodes_checked += 1; strip_checked += strip; nstrip_e += strip
    print('  element (%d,%d): 48 nodes (%d on strips), cell_jets %.2f CPU-s, diag %s' % (i, j, nstrip_e, cpu, bg.diag))
print('  %d nodes, %d on strips; largest enclosure radius per field (incl. the 2^-24 cell variation): %s' % (nodes_checked, strip_checked, {k: '%.2e' % v for k, v in maxrad.items()}))
print('  failures: %d (against the full g-hat: %d, against rule\'s Gamma: %d) %s' % (len(fails), sum(f[6] == 'full' for f in fails), sum(f[6] == 'rule' for f in fails), fails[:5]))
ok_all &= not fails
res['a2_nodes'] = nodes_checked; res['a2_fails'] = len(fails)

# ---------------------------------------------------------------------------------------------------- a3
print('\n(a3) spot values of digests.txt')
sp = case.digests['spot']
xi0 = -mp.asinh(4500)
Rs_x0, _ = PF.seed_mp(mp.mpf(-10), mp.mpf(1) / 2)
spot1 = mp.mpf(sp['Rs(xi0,1/2)']) / mp.mpf(2) ** 320
print('  Rs(xi0,1/2): rule %s, mpmath %s, diff %.2e' % (mp.nstr(spot1, 20), mp.nstr(Rs_x0, 20), float(abs(spot1 - Rs_x0))))
cfg = case.cfg
hv0 = (mp.mpf(cfg['v_e'].numerator) / cfg['v_e'].denominator - mp.mpf(1) / 2) / (2 * cfg['nr'])
TR0 = mp.cos(2 * cfg['pv'] * mp.pi / (2 * cfg['pv'] + 1))
v_first = mp.mpf(1) / 2 + hv0 * (TR0 + 1)
Rs_f, _ = PF.seed_mp(mp.mpf(-10), v_first)
spot2 = mp.mpf(sp['Rs(first node of cell (0,0))']) / mp.mpf(2) ** 320
print('  Rs(first node of cell (0,0)) (xi0, v = 1/2 + hv0 (1 + cos(2 p_v pi/(2 p_v + 1)))): rule %s, mpmath %s, diff %.2e'
      % (mp.nstr(spot2, 20), mp.nstr(Rs_f, 20), float(abs(spot2 - Rs_f))))
ok_all &= abs(spot1 - Rs_x0) < 1e-40 and abs(spot2 - Rs_f) < 1e-40
# seed enclosure on thin cells containing the two points (element (1, 1)'s chart)
E = case.el[(1, 1)]
bg = case.bg(1, 1)
t0 = (xi0 - mp.mpf(E['m'].numerator) / E['m'].denominator) / (mp.mpf(E['h'].numerator) / E['h'].denominator)
cells = []
for vq in (mp.mpf(1) / 2, v_first):
    sq = (vq - mp.mpf(E['mv'].numerator) / E['mv'].denominator) / (mp.mpf(E['hv'].numerator) / E['hv'].denominator)
    cells.append([[round(float(t0) / g24) * g24 - g24, round(float(t0) / g24) * g24 + g24],
                  [round(float(sq) / g24) * g24 - g24, round(float(sq) / g24) * g24 + g24], [0.25, 0.25 + 2 * g24]])
cells = np.array(cells)
t_, s_, x_ = PB.C3.cell_vars(cells)
XI = t_ * PB.qball(E['h']) + PB.qball(E['m'])
Ut = XI.sinh() * PB.qball(PB.A_Q) + (-1.0)
Vt = s_ * PB.qball(E['hv']) + PB.qball(E['mv'])
Rs_T, info = PB.seed_tmk(Ut, Vt)
for q, (nm, spot) in enumerate((('Rs(xi0,1/2)', spot1), ('Rs(first node)', spot2))):
    B = Rs_T[q].to_ball()
    inside = float(B.mid) - float(B.rad) <= float(spot) <= float(B.mid) + float(B.rad)
    print('  %s: prodbg seed enclosure over the thin cell [%.17g +- %.2e] contains rule\'s spot: %s' % (nm, float(B.mid), float(B.rad), inside))
    ok_all &= inside
# S1, S2, S0 = 10^p G at (1,1,1), (-1,-1,-1), (0,0,0): own-polynomial enclosure on thin cells at those corners
print('  S1/S2/S0 (10^p G at t = sigma = x = 1, -1, 0) inside prodbg\'s own-polynomial enclosure on thin cells there:')
for (i, j) in els:
    bg = case.bg(i, j)
    cells = np.array([[[c - g24, c + g24]] * 3 for c in (1.0, -1.0, 0.0)])
    idx = BJ.basis(0)[0]
    shapes = {(k, a): case.blocks[(i, j, k)]['mid'].shape for k in PB.FIELDS for a in idx}
    pre = PB.C3.share_plan(cells, PB._ShapeProxy(shapes), (8, 8, 7), 0)
    line = []
    for f in PB.FIELDS:
        enc = PB.C3.enclose_tmk_shared(PB._OneField({(0, 0, 0): case.C(i, j, f)}), f, (0, 0, 0), cells, pre)
        dg = case.digests['blocks'][(i, j, f)]; p = case.blocks[(i, j, f)]['p']
        for q, key in enumerate(('S1', 'S2', 'S0')):
            val = float(Fr(int(dg[key]), 10 ** p))
            B = enc[q].to_ball()
            inside = float(B.mid) - float(B.rad) <= val <= float(B.mid) + float(B.rad)
            ok_all &= inside
            line.append('%s%s:%s' % (f, key, 'ok' if inside else 'OUT'))
    print('   (%d,%d): %s' % (i, j, ' '.join(line)))
print('\nTEST (a):', 'PASS' if ok_all else 'FAIL')
json.dump(res, open(PB.HERE + '/t_a.json', 'w'))
