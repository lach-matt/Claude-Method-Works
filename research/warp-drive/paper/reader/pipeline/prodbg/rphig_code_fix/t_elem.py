"""PHI-G: segment 0's real element file (S/prodprep/run_s1A/out/elem_00.bin), read-only through mmap (never copied):
 1. its sha256 against elem_00.bin.sha256;
 2. its header: format, the parameter digest against the digest of the configuration (a copy, S/phig/s1A.cfg), computed
    here from the canonical string and by `rule params`, and the segment number;
 3. record counts per element against the nodes segment 0 owns (rule.cpp setup_elements: node a of element e is owned by
    the first column i with xi_a <= XB[i+1]; segment 0 = columns 0-15), NXe = M_e + 1 = 185, the (e, a, b) order, no
    trailing bytes;
 4. node values against the conventions of NOTES.md task 1 (FLOAT checks, labelled as such):
    (a) smoothness in x and in sigma: the Chebyshev-Lobatto coefficients of Gamma along k (x_k = cos(pi k/M_e)) and
        along b (sigma_b = -cos(pi b/N_s)) decay (a wrong node order or field interleave would not);
    (b) Gamma against the provisional background of PHI-C (g0/appC_R528_264_40_48.npz, global chart, full fields):
        (F_prov - F_seed)/(v - 1/2)^4 at the node, seed by mpmath."""
import sys, os, time, json, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from numpy.polynomial import chebyshev as Ch
from fractions import Fraction as Fr
import prodbg as PB
import prodfl as PF
import elemfile as EF
from prodbg import arb, ctx
import mpmath as mp

S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
FN = S + '/prodprep/run_s1A/out/elem_00.bin'
CFG = PB.HERE + '/s1A.cfg'
out = {}
T0 = time.process_time()
sha = EF.sha256_file(FN)
want = open(FN + '.sha256').read().split()[0]
print('1. sha256 %s; .sha256 file %s: %s (%.1f CPU-s)' % (sha, want, 'agree' if sha == want else 'DISAGREE', time.process_time() - T0))
out['sha_ok'] = sha == want
cfg = PB.parse_cfg(CFG)
rp = subprocess.run([S + '/prodprep/build/rule', 'params', CFG], capture_output=True, text=True).stdout
rdig = rp.strip().split()[-1]
canon_ok = rp.split('---')[0] == cfg['canon']
print('2. parameter digest: python %s, rule params %s, canonical strings identical: %s' % (cfg['digest'], rdig, canon_ok))
# which nodes segment 0 owns (exact enough in arb: every comparison is decided by more than 1e-60)
ctx.prec = 300
xi0 = -(arb(4500).asinh()); xe = PB.arb_q(cfg['xi_e']); nc = cfg['nc']
XB = [xi0 + (xe - xi0) * i / nc for i in range(nc + 1)]
seg0 = cfg['segs'][0]
expect = {}; margin = None
for e, E in enumerate(cfg['el']):
    xlo, xhi = E['box'][0], E['box'][1]
    m, h = PB.arb_q((xlo + xhi) / 2), PB.arb_q((xhi - xlo) / 2)
    own = []
    for a in range(E['Nt'] + 1):
        xn = m - h * (arb.pi() * a / E['Nt']).cos()
        col = nc - 1
        for i in range(nc):
            dlt = XB[i + 1] - xn
            mg = abs(dlt)
            margin = mg if margin is None or mg < margin else margin
            if dlt >= 0:
                col = i; break
        if seg0[0] <= col < seg0[1]:
            own.append(a)
    expect[e] = own
print('   segment 0 owns xi-nodes: %s; least |XB - xi_a| met in the decisions: %.3e' % (
    {e: '%d..%d (%d)' % (min(v), max(v), len(v)) for e, v in expect.items()}, float(margin.lower())))
T1 = time.process_time()
picks = {(0, 40, b) for b in range(137)} | {(0, 80, 68), (2, 10, 68), (1, 40, 30), (3, 20, 100), (0, 0, 0), (0, 86, 136)}
r = EF.scan(FN, keep=lambda e, a, b: (e, a, b) in picks)
print('3. header: digest %s (= parameter digest: %s), seg %d, records %d; scan %.1f CPU-s' % (
    r['digest'], r['digest'] == cfg['digest'] == rdig, r['seg'], r['nrec'], time.process_time() - T1))
ok3 = r['digest'] == cfg['digest'] == rdig and r['seg'] == 0 and r['order_ok'] and r['trailing'] == 0
for e, E in enumerate(cfg['el']):
    got = r['ab'].get(e, set())
    exp = {(a, b) for a in expect[e] for b in range(E['Ns'] + 1)}
    print('   element %d (%d,%d): %d records, expected %d (%d xi-nodes x %d v-nodes), the same (a, b): %s, NXe %d' % (
        e, E['i'], E['j'], r['counts'].get(e, 0), len(exp), len(expect[e]), E['Ns'] + 1, got == exp, r['nxe'].get(e, -1)))
    ok3 &= got == exp and r['nxe'].get(e) == 185
print('   order (e, a, b) strictly increasing: %s; trailing bytes %d; longest value %d bytes -> %s' % (
    r['order_ok'], r['trailing'], r['maxlen'], 'PASS' if ok3 else 'FAIL'))
out['struct_ok'] = bool(ok3); out['counts'] = r['counts']

# 4a smoothness
print('4a. (float) decay of the Chebyshev-Lobatto coefficients of Gamma, element (1,1), a = 40')
NX = 185; Me = 184; Ns = 136


def lobatto_coef(vals):
    """coefficients c_n of the interpolant at x_k = cos(pi k/M) (k = 0..M) of the values (DCT-I), floats"""
    M = len(vals) - 1
    k = np.arange(M + 1); w = np.ones(M + 1); w[0] = w[-1] = 0.5
    C = np.cos(np.pi * np.outer(np.arange(M + 1), k) / M)
    c = (2.0 / M) * C @ (w * vals); c[0] /= 2; c[-1] /= 2
    return c


rec = r['recs'][(0, 40, 68)]
for fi, f in enumerate(EF.FIELDS):
    v = np.array([float(Fr(rec[fi * NX + k], 1 << 320)) for k in range(NX)])
    c = lobatto_coef(v)
    print('   %s along x (b = 68): |c_0| %.3e, max |c_n| n in 20-39: %.2e, 60-99: %.2e, 140-184: %.2e' % (
        f, abs(c[0]), np.abs(c[20:40]).max(), np.abs(c[60:100]).max(), np.abs(c[140:]).max()))
for fi, f in enumerate(EF.FIELDS):
    v = np.array([float(Fr(r['recs'][(0, 40, b)][fi * NX + 7], 1 << 320)) for b in range(Ns + 1)])
    c = lobatto_coef(v[::-1])           # sigma_b = -cos(pi b/N_s): reversed, the order of cos(pi k/N_s)
    print('   %s along sigma (k = 7): |c_0| %.3e, max |c_n| n in 20-39: %.2e, 60-99: %.2e, 110-136: %.2e' % (
        f, abs(c[0]), np.abs(c[20:40]).max(), np.abs(c[60:100]).max(), np.abs(c[110:]).max()))

# 4b against the provisional background
print('4b. (float) Gamma against (F_prov - F_seed)/(v - 1/2)^4 of the provisional table (g0/appC_R528_264_40_48.npz)')
Z = np.load(S + '/g0/appC_R528_264_40_48.npz')
chart = PB.CL.CHART
res4b = []
for (e, a, b) in sorted(picks - {(0, 40, bb) for bb in range(137)} | {(0, 40, 68)}):
    if b == 0:
        continue                       # v = 1/2: Gamma is the limit there, (v - 1/2)^-4 has no float meaning
    E = cfg['el'][e]
    xlo, xhi, vlo, vhi = E['box']
    with mp.workdps(40):
        q = lambda F_: mp.mpf(F_.numerator) / F_.denominator
        xi = q((xlo + xhi) / 2) - q((xhi - xlo) / 2) * mp.cos(mp.pi * a / E['Nt'])
        v = q((vlo + vhi) / 2) - q((vhi - vlo) / 2) * mp.cos(mp.pi * b / E['Ns'])
        u = -1 + mp.sinh(xi) / 500
        Rs, Ws = PF.seed_mp(u, v)
        e4 = float((v - mp.mpf(1) / 2) ** 4)
    tg = (float(xi) - chart.xa) / chart.h - 1.0; sg = (2 * float(v) - chart.va - chart.vb) / (chart.vb - chart.va)
    xs = np.cos(np.pi * np.arange(NX) / Me)
    rec = r['recs'][(e, a, b)]
    line = []
    for fi, f in enumerate(EF.FIELDS):
        C = Z[f]
        Ct = np.tensordot(Ch.chebvander(np.array([tg]), C.shape[0] - 1)[0], C, axes=(0, 0))
        Cs = np.tensordot(Ch.chebvander(np.array([sg]), C.shape[1] - 1)[0], Ct, axes=(0, 0))
        Fp = Ch.chebvander(xs, C.shape[2] - 1) @ Cs
        base = float(Rs) if f == 'R' else float(Ws) if f == 'W' else 0.0
        Gp = (Fp - base) / e4
        G = np.array([float(Fr(rec[fi * NX + k], 1 << 320)) for k in range(NX)])
        dmax = float(np.max(np.abs(G - Gp))); scale = float(np.max(np.abs(G)))
        line.append('%s %.2e/%.2e' % (f, dmax, scale))
        res4b.append(dict(e=e, a=a, b=b, f=f, maxdiff=dmax, scale=scale))
    print('   element %d (%d,%d) node a %d b %d (xi %.5f, v %.5f): max_k |Gamma - Gamma_prov| / max_k |Gamma|: %s' % (
        e, E['i'], E['j'], a, b, float(xi), float(v), ', '.join(line)))
out['res4b'] = res4b
out['cpu'] = time.process_time() - T0
print('total %.1f CPU-s' % out['cpu'])
json.dump(out, open(PB.HERE + '/t_elem.json', 'w'), indent=1, default=str)
