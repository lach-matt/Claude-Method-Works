#!/usr/bin/env python3
"""WP-DN1: selftest of dev_n1.py (B4), with negative controls.
 (1) amp = 0 (the seed): the development on N1 must be the seed's, checked against B1 (WP-DN0's seed.py, the copy in
     S/wpdn1/b1/): R = R_s(-10, v), d_uR = dRu, d_uW = dWu, rho = dRu, d_u beta = 0, and E3 = E1 = r-form = 0.
 (2) amp = 1, seed 1, x = 0.3, to v = 1.5: rho (quadrature of lem:tl5-xt-rho (b)) = R (g1_u + g2_u + g3_u)/6 (direct
     Ricci, lem:tl5-cip-jets (b)); E3 = Ric_vx = 0 with the regular shift equation (eq:tl5-cip-shift); r-form = 0
     (eq:cone-w); E1 = Ric_vv = 0 (eq:cone-raychaudhuri).
 Controls: (a) E3 re-evaluated with the shift scaled by 1 + 1e-30 must be nonzero; (b) B1 at v + 1e-10 must disagree with
 the amp = 0 development; (c) rho against R_u with g1_u scaled by 1 + 1e-30 must disagree.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', 'b1'))
from flint import arb, ctx
import dev_n1


def U(a):
    """exact upper bound of |a| (arb max() keeps the first of two overlapping balls)"""
    a = abs(a)
    return a.mid() + a.rad()


def UM(xs):
    m = arb(0)
    for a in xs:
        u = U(a)
        if u > m:
            m = u
    return m
import seed as B1


def main():
    lines, ok = [], True

    def chk(name, cond):
        nonlocal ok
        ok = ok and bool(cond)
        lines.append('%s %s' % ('PASS' if cond else 'FAIL', name))

    def nchk(name, cond):
        nonlocal ok
        ok = ok and (not cond)
        lines.append('%s %s' % ('PASS (control detected)' if not cond else 'FAIL (control not detected)', name))

    E = dev_n1.load_eqs()
    funcs = dev_n1.build(E)
    t0 = time.process_time()
    # (1) amp = 0
    run = dev_n1.Run(1, '0.3', 40, '0.05', 4, 1, 0)
    out = run.run(funcs, '1.5')
    B1.set_prec(256)
    worst = {k: arb(0) for k in ('R', 'Ru', 'Wu', 'rho', 'bu', 'E3', 'E1', 'rform')}
    for rec in out:
        sd = B1.seed(-10, rec['v'])
        diffs = {'R': rec['R'][0] - sd.R, 'Ru': rec['Ru'][0] - sd.dRu, 'Wu': rec['Wu'][0] - sd.dWu,
                 'rho': rec['rho'][0] - sd.dRu, 'bu': rec['bu'][0], 'E3': rec['E3'][0], 'E1': rec['E1'][0],
                 'rform': rec['rform'][0]}
        for k, d in diffs.items():
            worst[k] = UM([worst[k], d])
    for k, w in worst.items():
        chk('amp = 0, seed limit vs B1: max |%s - seed| over %d rows = %s < 1e-55' % (k, len(out), w.str(3, radius=False)),
            w < 1e-55)
    last = out[-1]
    sd2 = B1.seed(-10, last['v'] + arb('1e-10'))
    nchk('control (b): B1 at v + 1e-10 agrees with the development (R) to 1e-55', U(last['R'][0] - sd2.R) < 1e-55)
    # (2) amp = 1
    run1 = dev_n1.Run(1, '0.3', 40, '0.05', 4, 1, 1)
    out1 = run1.run(funcs, '1.5')
    w = {k: arb(0) for k in ('rho-Ru', 'E3', 'E1', 'rform')}
    for rec in out1:
        for j in range(min(len(rec['rho']), len(rec['Ru']))):
            w['rho-Ru'] = UM([w['rho-Ru'], rec['rho'][j] - rec['Ru'][j]])
        for k in ('E3', 'E1', 'rform'):
            for c in rec[k]:
                w[k] = UM([w[k], c])
    for k, v in w.items():
        chk('amp = 1 (seed 1, x = 0.3, v <= 1.5): max |%s| over rows and x-jet orders = %s < 1e-60'
            % (k, v.str(3, radius=False)), v < 1e-60)
    # controls (a), (c): re-evaluate the checks on perturbed inputs at the last row
    rec = out1[-1]
    Ru_bad = rec['R'][0] * (rec['g1u'][0] * (1 + arb('1e-30')) + rec['g2u'][0] + rec['g3u'][0]) / 6
    nchk('control (c): rho = R_u with g1_u scaled by 1 + 1e-30 (to 1e-60)', U(rec['rho'][0] - Ru_bad) < 1e-60)
    # (a): E3 is linear-affine in the shift's derivatives; evaluate it with b scaled through the lambdified function
    f, names = funcs['E3']
    # rebuild the inputs of E3 from the last step's series at v = 1.5 (x-jet value), with beta scaled
    run_e = dev_n1.Run(1, '0.3', 40, '0.05', 4, 1, 1)
    captured = {}
    orig_call = dev_n1.call

    def call_cap(funcs_, k, D):
        if k == 'E3':
            captured['D'] = dict(D)
        return orig_call(funcs_, k, D)
    dev_n1.call = call_cap
    run_e.run(funcs, '1.0')
    dev_n1.call = orig_call
    D = captured['D']
    good = f(*[D[n] for n in names])
    scale = 1 + arb('1e-30')
    bad = f(*[(D[n] * scale if n.startswith('b') else D[n]) for n in names])
    g0 = UM(good.c[0].coeffs())
    b0 = UM(bad.c[0].coeffs())
    chk('E3 on the stored step inputs = 0 (max coeff %s < 1e-60)' % g0.str(3, radius=False), g0 < 1e-60)
    nchk('control (a): E3 with beta scaled by 1 + 1e-30 vanishes to 1e-60 (got %s)' % b0.str(3, radius=False),
         b0 < 1e-60)
    lines.append('cpu %.1f s' % (time.process_time() - t0))
    print('\n'.join(lines))
    print('SELFTEST', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
