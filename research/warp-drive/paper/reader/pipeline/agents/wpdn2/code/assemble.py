#!/usr/bin/env python3
"""WP-DN2: assemble the PROVED route over N1 = [1/2, 7/2] x [-1, 1] for (1, D_A).

Inputs: the hat prep (ghatr.py --prep), the node outputs (devr.py --mode node, every i in 0..n-1 exactly once) and the
box outputs (devr.py --mode box, every ib in 0..nb-1 exactly once), all from the same code, seed, N, K.
1. field errors: for each v-step k, quantity q, x-jet f:  delta = cheb.sup_enclose(node sups, n, M, rho, deg)
   with M = max over boxes of the box sup of (dev - seed)^(f) (0 for W, Wv, where dev = seed on N1);
2. norms on cells (step k) x (x-cell): regular forms of norms.py with the hat enclosed crudely (seed part over the
   step from the fixed seed module's R_s(-10, v), G-part by the absolute sums of the prep) and every field error a
   ball [-delta, delta];
3. eps0, eps1 = maxima; K1bar <= Kfrak + max dK (norms.dK); Y1, xi1 by lem:tl5-xt-gauge (c); (9.1) in full and
   simplified, (X), (T) (the chapter's bound of its left side on N1), eta_H (S-DATA-LEMMAS D6, fixed);
4. labels: PROVED only when the cover is complete (all nodes, all boxes, the box cover checked) and every input
   carries md5 bindings; otherwise SLICE (a computation on part of the cover, not a proof).
Usage: assemble.py --run DIR --prep PREP.pkl --n 190 --nb 32 --rho 2 --out FILE [--slice]
"""
import argparse, glob, hashlib, json, os, pickle, sys, time
from fractions import Fraction as Fr
from flint import arb, acb, ctx
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'ext'))
import cheb, norms, ghatr
from norms import D1
import devr

KFRAK = {1: arb('0.1038'), 2: arb('0.09194')}
KAPPA = arb(1) / 100
QUANTS = ['R', 'Rv', 'Ru', 'm', 'mv', 'n', 'nv', 's', 'sv', 'su', 'Pu', 'Qu', 'W', 'Wv', 'Wu']


def md5(p):
    return ghatr.md5(p)


def ub(a):
    return cheb.ub(a)


def pm(u):
    return arb(0, ub(arb(u)))


def load(run, n, nb, slice_ok):
    nodes, boxes = {}, {}
    for p in sorted(glob.glob(os.path.join(run, 'node_*.json'))):
        d = json.load(open(p))
        i = d['meta']['i']
        if d['meta']['n'] != n:
            continue
        if i in nodes:
            raise SystemExit('node %d twice' % i)
        nodes[i] = (p, d)
    for p in sorted(glob.glob(os.path.join(run, 'box_*.json'))):
        d = json.load(open(p))
        ib = d['meta']['ib']
        if d['meta']['nb'] != nb:
            continue
        if ib in boxes:
            raise SystemExit('box %d twice' % ib)
        boxes[ib] = (p, d)
    complete = len(nodes) == n and len(boxes) == nb and set(nodes) == set(range(n)) and set(boxes) == set(range(nb))
    if not complete and not slice_ok:
        raise SystemExit('cover incomplete: %d/%d nodes, %d/%d boxes (use --slice for a partial assembly)'
                         % (len(nodes), n, len(boxes), nb))
    return nodes, boxes, complete


def consistent(nodes, boxes):
    keys = ('seed', 'code_md5', 'eqs_md5', 'K', 'prec')
    ref = None
    for p, d in list(nodes.values()) + list(boxes.values()):
        m = {k: d['meta'][k] for k in keys}
        if ref is None:
            ref = m
        elif m != ref:
            raise SystemExit('inconsistent outputs: %s vs %s (%s)' % (m, ref, p))
        if d['meta'].get('zero_trunc'):
            raise SystemExit('a negative-control output (zero truncation) is in the run: %s' % p)
        if d['steps'][-1]['b'] != '7/2' or len(d['steps']) != len(devr.grid()):
            raise SystemExit('incomplete development: %s' % p)
    hats = set(d['meta']['hat']['prep_md5'] for p, d in nodes.values())
    if len(hats) > 1:
        raise SystemExit('nodes from different hat preps')
    return ref, hats.pop() if hats else None


def deltas(nodes, boxes, n, rho, deg, nsteps):
    """delta[k][q][f] (exact arb upper bounds) and the box majorants M[k][q][f]"""
    out, Ms = [], []
    for k in range(nsteps):
        dk, mk = {}, {}
        for q in QUANTS:
            L = min(len(d['steps'][k]['e'][q]) for p, d in nodes.values())
            dk[q], mk[q] = [], []
            for f in range(L):
                vals = [None] * n
                for i, (p, d) in nodes.items():
                    vals[i] = arb(d['steps'][k]['e'][q][f])
                if q in ('W', 'Wv'):
                    M = arb(0)
                else:
                    M = arb(0)
                    for p, d in boxes.values():
                        qs = d['steps'][k]['qsup'][q]
                        if f >= len(qs):
                            M = None
                            break
                        u = ub(arb(qs[f]))
                        M = M if u < M else u
                if M is None:
                    dk[q].append(None)
                    mk[q].append(None)
                    continue
                if any(v is None for v in vals):
                    dk[q].append(None)
                else:
                    dk[q].append(cheb.sup_enclose(vals, n, M, rho, deg[q] - (f if q not in ('Pu', 'Qu') else 0)))
                mk[q].append(M)
            out.append(dk) if False else None
        out.append(dk)
        Ms.append(mk)
    return out, Ms


def hat_cell(prep_d, a, b, xc, seedmod):
    """crude enclosures of ghat's fields on the cell [a, b] x xc (xc an arb ball in [-1, 1])"""
    cb = ghatr.cell_bounds(prep_d, a, b)
    vb = devr.Q(a).union(devr.Q(b))
    r = seedmod.Rs(-10, vb)
    f = 1 - 1 / (r * r)
    f10 = 1 - arb(1) / 100
    w = vb - arb(1) / 2
    w4, dw4 = w * w * w * w, 4 * w * w * w
    G = lambda F, k: arb(0, cb[F][k])
    def fld(F, s0, su, sv):
        return D1(s0 + w4 * G(F, 'G'), [su + w4 * G(F, 'Gu'), sv + dw4 * G(F, 'G') + w4 * G(F, 'Gv'), w4 * G(F, 'Gx')])
    R = fld('R', r, -f / f10, f / 2)
    Ws = (f / (2 * f10)).log() / 2
    W = fld('W', Ws, (arb(1) / 1000 - 1 / (r * r * r)) / f10, 1 / (2 * r * r * r))
    m, n_, s = fld('m', 0, 0, 0), fld('n', 0, 0, 0), fld('s', 0, 0, 0)
    Pu = (2 * (1 + xc) * m.g[0] - (1 - xc) * n_.g[0]) / 3
    Qu = (2 * (1 - xc) * n_.g[0] - (1 + xc) * m.g[0]) / 3
    P, Qq = norms.build_PQ(m, n_, (Pu, Qu), xc)
    return {'R': R, 'P': P, 'Q': Qq, 'W': W, 's': s}, r


def dl_cell(dk, xc):
    g = lambda q, f=0: pm(dk[q][f])
    X = D1(xc, [0, 0, 1])
    dR = D1(g('R'), [g('Ru'), g('Rv'), g('R', 1)])
    dm = D1(g('m'), [0, g('mv'), g('m', 1)])
    dn = D1(g('n'), [0, g('nv'), g('n', 1)])
    dP = (2 * (1 + X) * dm - (1 - X) * dn) / 3
    dQ = (2 * (1 - X) * dn - (1 + X) * dm) / 3
    dP.g[0], dQ.g[0] = g('Pu'), g('Qu')
    dW = D1(g('W'), [g('Wu'), g('Wv'), g('W', 1)])
    ds = D1(g('s'), [g('su'), g('sv'), g('s', 1)])
    return {'R': dR, 'P': dP, 'Q': dQ, 'W': dW, 's': ds}, g('m'), g('n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', required=True)
    ap.add_argument('--prep', required=True)
    ap.add_argument('--n', type=int, default=190)
    ap.add_argument('--nb', type=int, default=32)
    ap.add_argument('--rho', default='2')
    ap.add_argument('--ncell', type=int, default=8)
    ap.add_argument('--slice', action='store_true')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    ctx.prec = 256
    import seed as seedmod
    seedmod.set_prec(256)
    t0 = time.process_time()
    nodes, boxes, complete = load(a.run, a.n, a.nb, a.slice)
    ref, prep_md5 = consistent(nodes, boxes)
    if prep_md5 is not None and prep_md5 != md5(a.prep):
        raise SystemExit('nodes were run against another hat prep')
    prep_d = pickle.load(open(a.prep, 'rb'))
    seed_no = ref['seed']
    rho = devr.Q(a.rho)
    # hat x-degrees (every block's M), the P_u/Q_u products have one more
    Me = max(v[3] for v in prep_d['meta']['blocks'].values())
    deg = {q: Me for q in QUANTS}
    deg['Pu'] = deg['Qu'] = Me + 1
    if Me + 1 > a.n - 1:
        raise SystemExit('n = %d too small for hat degree %d (+1)' % (a.n, Me))
    # box cover
    boxes_b = {}
    for ib, (p, d) in boxes.items():
        c, rad = devr.box_center_radius(a.rho, a.nb, ib)
        boxes_b[ib] = acb(arb(c.real.mid(), rad), arb(c.imag.mid(), rad))
    cover = None
    if len(boxes_b) == a.nb:
        cover = cheb.cover_check(boxes_b, rho, a.nb)[0]
    steps = devr.grid()
    nst = len(steps)
    if a.slice:
        # a slice: the node sups that exist, the box majorants that exist (not a proof)
        n_eff = a.n
        fill = {}
        for k in range(nst):
            pass
    dl_tab, M_tab = deltas_slice(nodes, boxes, a.n, rho, deg, nst) if a.slice else deltas(nodes, boxes, a.n, rho, deg, nst)
    # norms on cells
    e0max = e1max = dKmax = arb(0)
    where = {}
    cells = []
    for k, (va, vb) in enumerate(steps):
        dk = dl_tab[k]
        for j in range(a.ncell):
            xc = (arb(-1) + arb(2) * j / a.ncell).union(arb(-1) + arb(2) * (j + 1) / a.ncell)
            hat, r = hat_cell(prep_d, va, vb, xc, seedmod)
            dl, dm, dn = dl_cell(dk, xc)
            e0s, e1s = norms.eps_sq(hat, dl, dm, dn, xc)
            e0, e1 = ub(norms.sqrt_nonneg(e0s)), ub(norms.sqrt_nonneg(e1s))
            dK_ = ub(norms.dK(hat, dl, xc))
            cells.append((k, j, e0.str(5), e1.str(5), dK_.str(5)))
            if e0 > e0max:
                e0max, where['eps0'] = e0, (k, j)
            if e1 > e1max:
                e1max, where['eps1'] = e1, (k, j)
            if dK_ > dKmax:
                dKmax, where['dK'] = dK_, (k, j)
    eps0, eps1 = e0max, e1max
    # constants: e_-^2, e_+^2 from r_s and r_e (W increasing in r on N1), the chapter's brackets checked
    rs = arb(nodes[min(nodes)][1]['meta']['rs']) if nodes else devr.r_s_newton()
    re_ = arb(nodes[min(nodes)][1]['meta']['r_e']) if nodes else None
    f10 = 1 - arb(1) / 100
    em2 = (1 - 1 / (rs * rs)) / (2 * f10)
    ep2 = (1 - 1 / (re_ * re_)) / (2 * f10)
    consts = {'r_s': rs.str(20), 'r_e': re_.str(20),
              'r_s in (10.24756039, 10.24756040)': bool(rs > arb('10.24756039') and rs < arb('10.24756040')),
              'r_e in (11.73508635, 11.73508636)': bool(re_ > arb('11.73508635') and re_ < arb('11.73508636')),
              'e_-^2 >= 0.500241': bool(em2 >= arb('0.500241')), 'e_+^2 <= 0.501384': bool(ep2 <= arb('0.501384'))}
    em = em2.sqrt()
    Kbar = KFRAK[seed_no] + dKmax
    vs = arb(3)
    Y1 = ub(arb(3) / 2 * (1 + 2 * eps0) * (arb(5).sqrt() + 2 * eps0) * ep2 * eps1)
    xi1 = ub(Y1 * vs * (Kbar * vs).exp())
    lhs91 = ub(2 * eps0 + arb('4.996') * vs * (Kbar * vs).exp() * eps1)
    lhs91s = ub(2 * eps0 + arb('20.9') * eps1)
    Omin = (em2 / (1 + eps0)).sqrt()
    X_lhs, X_rhs = xi1, arb(2).sqrt() * Omin
    T_lhs = ub(2 * eps0 + arb(2).sqrt() * (1 - eps0).rsqrt() * xi1 / em)
    etaH = ub(2 * eps0 / (f10 / 2) + arb(2).sqrt() * xi1 / (em * (1 - eps0).sqrt()))
    status = 'PROVED' if (complete and cover) else 'SLICE (partial cover: a computation, not a proof)'
    res = {
        'status': status, 'complete_cover': complete, 'box_cover_checked': cover,
        'nodes': len(nodes), 'boxes': len(boxes), 'n': a.n, 'nb': a.nb, 'rho': a.rho, 'Lambda_n_bound': 2 * a.n,
        'hat_degree_M': Me, 'eps0': eps0.str(6), 'eps1': eps1.str(6), 'argmax': where,
        'Kfrak': KFRAK[seed_no].str(6), 'dK_max': dKmax.str(6), 'K1bar': ub(Kbar).str(8),
        'K1bar <= 0.11': bool(Kbar <= arb('0.11')), 'constants': consts,
        'Y1 (c) route': Y1.str(6), 'xi1': xi1.str(6),
        '(9.1) lhs': lhs91.str(6), '(9.1) holds': bool(lhs91 < KAPPA), 'eps0 <= 1/8': bool(eps0 <= arb(1) / 8),
        '(9.1) simplified lhs': lhs91s.str(6), '(9.1) simplified holds': bool(lhs91s < KAPPA and Kbar <= arb('0.11')),
        '(X)': {'xi1': X_lhs.str(6), 'sqrt2 min Omega_hat >=': ub(-X_rhs).str(6) if False else (X_rhs.mid() - X_rhs.rad()).str(8),
                'holds': bool(X_lhs < X_rhs)},
        '(T) lhs on N1': T_lhs.str(6), '(T) holds': bool(T_lhs < KAPPA),
        'eta_H': etaH.str(6), 'eta_H < 1': bool(etaH < 1),
        'delta_max': {q: max((ub(arb(dl_tab[k][q][f])) for k in range(nst) for f in range(len(dl_tab[k][q]))
                              if dl_tab[k][q][f] is not None), default=arb(0)).str(5) for q in QUANTS},
        'M_max': {q: max((ub(arb(M_tab[k][q][f])) for k in range(nst) for f in range(len(M_tab[k][q]))
                          if M_tab[k][q][f] is not None), default=arb(0)).str(5) for q in QUANTS},
        'cells': cells, 'cpu': time.process_time() - t0,
    }
    code = {f: md5(os.path.join(HERE, f)) for f in sorted(os.listdir(HERE)) if f.endswith(('.py', '.sh', '.pkl'))}
    res['bindings'] = {'case.txt': prep_d['meta']['case_md5'], 'digests.txt': prep_d['meta']['digests_md5'],
                       'seed module (ext/seed.py)': md5(os.path.join(HERE, 'ext', 'seed.py')),
                       'hat prep': md5(a.prep), 'code': code,
                       'dev code (devr.py) of the outputs': ref['code_md5'], 'equations (ricci_sym.pkl)': ref['eqs_md5'],
                       'outputs': {os.path.basename(p): md5(p) for p, d in list(nodes.values()) + list(boxes.values())}}
    tmp = a.out + '.tmp'
    json.dump(res, open(tmp, 'w'), indent=1)
    os.replace(tmp, a.out)
    for k in ('status', 'eps0', 'eps1', 'K1bar', '(9.1) lhs', '(9.1) holds', '(9.1) simplified lhs', '(X)',
              '(T) lhs on N1', 'eta_H'):
        print(k, res[k])


def deltas_slice(nodes, boxes, n, rho, deg, nsteps):
    """a slice: node sups only where present; the missing nodes are NOT bounded, so the max over present nodes stands
    in for them (an estimate, labelled SLICE); the majorant is the max over the boxes present"""
    out, Ms = [], []
    for k in range(nsteps):
        dk, mk = {}, {}
        for q in QUANTS:
            L = min(len(d['steps'][k]['e'][q]) for p, d in nodes.values())
            dk[q], mk[q] = [], []
            for f in range(L):
                vmax = arb(0)
                for i, (p, d) in nodes.items():
                    u = ub(arb(d['steps'][k]['e'][q][f]))
                    vmax = vmax if u < vmax else u
                M = arb(0)
                if q not in ('W', 'Wv'):
                    for p, d in boxes.values():
                        qs = d['steps'][k]['qsup'][q]
                        u = ub(arb(qs[f])) if f < len(qs) else arb(0)
                        M = M if u < M else u
                vals = [vmax] * n
                dk[q].append(cheb.sup_enclose(vals, n, M, rho, deg[q] - (f if q not in ('Pu', 'Qu') else 0)))
                mk[q].append(M)
        out.append(dk)
        Ms.append(mk)
    return out, Ms


if __name__ == '__main__':
    main()
