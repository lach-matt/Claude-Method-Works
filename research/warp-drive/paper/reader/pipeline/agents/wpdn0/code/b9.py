"""b9.py -- WP-DN0 task B9 on the pilot (s2A): route R against B-SOLV's transport hierarchy (route D), FLOAT.

    python3 b9.py <case_pilot.pkl> <s2A_hier.bin> <b3_pilot.pkl> <b5_pilot.pkl> <out.pkl>

The hierarchy (jets.cpp, s2A_hier.bin: the development's v-jets a_q, q = 4..K-1, at the solver's xi-nodes -- 17
Lobatto nodes per column -- and x_k = cos(pi k/80), double-double) is FLOAT data, so every comparison here is FLOAT
(arithmetic in arb at 192 bits, the inputs rounded).  Checks:
 (1) the carried jets of the printed integers (caseio.py's reading, the pilot layout and blend) against the hierarchy at
     jetcheck.py's sample (B-SOLV validation/jets_s2A.txt, jetcheck_p30.out): the order-4 and order-5 maxima must
     reproduce, which ties this module's reading of the integers to B-SOLV's;
 (2) the levels of G^R, G^s on N0 (blended, u in [-10, -2]) and of the hierarchy's own order-4 R, s;
 (3) the corner data: the hierarchy's a_4(xi0, x) of m, n (n1_series) against eq:cone-data's
     h(x) (lam/2) r_s^-3/2 (pi/3)^4 cos, sin(1/(2 lam)) used by b2.py;
 (4) D1's d_v^3 h (J4 transported by the ODE, the integrating factor integrated numerically, Upsilon_3 from
     E = 4!(hierarchy - carried) at order 4) against D3 (a) with (3.6) in the closed form (3.5) from the carried G;
 (5) S3, S4 (the generated formulas route R uses) evaluated on the hierarchy's jets (the development is vacuum, so both
     must vanish to the hierarchy's accuracy) and on the carried jets (route R's S4, against b3's enclosures);
 (6) route R's enclosures of |Pi|_k, |Phi4|_k (b5.py) against FLOAT values of Pi (D1 from the jets) and Phi4 ((3.5)
     with the FLOAT S4 of the carried jets and the corner) at the nodes.
"""
import os, sys, struct, pickle, time, math
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb, arb_mat
import seed, caseio, tm

PREC = 192
FN = ('R', 'm', 'n', 'W', 's')
COMPS = ['uu', 'uv', 'vv', 'ux', 'vx', 'xx', '11', '22']


def read_hier(fn):
    """as bsio.read_hier (B-SOLV): per node (side, col, xi parts, array (K-4, 5, NX, NW))"""
    with open(fn, 'rb') as f:
        assert f.read(6) == b'BSOLH1'
        nA, NX, NW, K, nn = struct.unpack('<iiiii', f.read(20))
        nodes = []
        for _ in range(nn):
            sd, c = struct.unpack('<ii', f.read(8))
            xi = np.frombuffer(f.read(8*NW), dtype='<f8')
            arr = np.frombuffer(f.read((K - 4)*5*NX*8*NW), dtype='<f8').reshape(K - 4, 5, NX, NW)
            nodes.append((sd, c, xi, arr))
    return dict(nA=nA, NX=NX, K=K, NW=NW, nodes=nodes)


def ddv(parts):
    return sum((arb(float(p)) for p in parts), arb(0))


def fmax(a, b):
    return a if a >= b else b


def af(x):
    return float(x.mid())


def Phi(s):
    if s <= 0:
        return arb(0)
    if s >= 1:
        return arb(1)
    q = 1/s - 1/(1 - s)
    return 1/(1 + q.exp())


def Phip(s):
    if s <= 0 or s >= 1:
        return arb(0)
    q = 1/s - 1/(1 - s)
    e = q.exp()
    return (1/(s*s) + 1/((1 - s)*(1 - s)))*e/((1 + e)*(1 + e))


def bary_D(t):
    n = len(t)
    w = []
    for j in range(n):
        p = arb(1)
        for k in range(n):
            if k != j:
                p *= (t[j] - t[k])
        w.append(1/p)
    D = arb_mat(n, n)
    for i in range(n):
        s = arb(0)
        for j in range(n):
            if i != j:
                D[i, j] = (w[j]/w[i])/(t[i] - t[j])
                s += D[i, j]
        D[i, i] = -s
    return D


def cum_int_matrix(t):
    """Q[i, j] = int_{t_0}^{t_i} l_j(t) dt (Lagrange basis on nodes t), by the monomial Vandermonde"""
    n = len(t)
    V = arb_mat(n, n)
    for i in range(n):
        p = arb(1)
        for k in range(n):
            V[i, k] = p
            p *= t[i]
    Vi = V.inv()
    I = arb_mat(n, n)          # I[i, k] = int_{t0}^{ti} t^k
    for i in range(n):
        for k in range(n):
            I[i, k] = (t[i]**(k + 1) - t[0]**(k + 1))/(k + 1)
    return I*Vi


def main():
    pkl, hierfn, b3fn, b5fn, outfn = sys.argv[1:6]
    t0 = time.process_time()
    seed.set_prec(PREC)
    case = tm.Case('pilot', pkl)
    L = case.L
    H = read_hier(hierfn)
    nA, NX, K = H['nA'], H['NX'], H['K']
    M = NX - 1
    print('hierarchy: nA %d NX %d K %d nodes %d; case Nt %d M %d MX %d' % (nA, NX, K, len(H['nodes']), case.Nt, case.M,
                                                                        case.MX), flush=True)
    lam = 1/arb(10).sqrt()
    xi0 = seed.xi_of_u(-10)
    xis = seed.xi_of_u(-2)
    cut, d = tm.A(L['cuts'][0]), tm.A(L['d'])
    # x-node matrices (row convention: values = coeffs * Xm)
    Xm = arb_mat(case.MX, NX)
    for k in range(case.MX):
        for j in range(NX):
            Xm[k, j] = (arb.pi()*k*j/M).cos()
    xn = [(arb.pi()*j/M).cos() for j in range(NX)]
    # values -> Chebyshev coefficients (DCT-I), NX x NX, then d/dx, back
    Cv = arb_mat(NX, NX)
    for kk in range(NX):
        for n in range(NX):
            wk = arb(1)/2 if kk in (0, M) else arb(1)
            wn = arb(1)/2 if n in (0, M) else arb(1)
            Cv[kk, n] = 2*wk*wn*(arb.pi()*n*kk/M).cos()/M
    Xv = arb_mat(NX, NX)
    for n in range(NX):
        for j in range(NX):
            Xv[n, j] = (arb.pi()*n*j/M).cos()
    Dxv = Cv*tm.dx_matrix(NX)*Xv              # values -> values of d/dx (spectral, on the 81 nodes)
    # ---- the nodes (both sides, file order), with their columns
    nodes = H['nodes']
    xi_of = [ddv(nd[2]) for nd in nodes]
    # ---- carried values at every node, per element (unblended) and blended
    def elem_rows(i, xs, deriv=False):
        m_, h_ = case.L['mh'][i - 1]
        m_, h_ = tm.A(m_), tm.A(h_)
        T = arb_mat(len(xs), case.Nt + 1)
        for r, xv in enumerate(xs):
            t = (xv - m_)/h_
            Tv = [arb(1), t]
            Uv = [arb(1), 2*t]
            for a in range(1, case.Nt):
                Tv.append(2*t*Tv[a] - Tv[a - 1])
                Uv.append(2*t*Uv[a] - Uv[a - 1])
            for a in range(case.Nt + 1):
                T[r, a] = (a*Uv[a - 1]/h_ if a > 0 else arb(0)) if deriv else Tv[a]
        return T
    nN = len(nodes)
    box = {i: (tm.A(L['xi'][i - 1][0]), tm.A(L['xi'][i - 1][1])) for i in (1, 2)}
    # element 2 is evaluated a little past its box (FLOAT extrapolation of its polynomial): only for the nodes beyond
    # u* of the side-0 column that straddles xi*, which enter the spectral integrals of that column
    ext = {1: (box[1][0], box[1][1]), 2: (box[2][0], box[2][1] + arb(1)/4)}
    inbox = {i: [r for r in range(nN) if ext[i][0] <= xi_of[r] and xi_of[r] <= ext[i][1]] for i in (1, 2)}
    G = {}          # (i, F, kind) -> arb_mat (rows of inbox[i]) x NX ; kind: 'v0', 'v1', 't' (d_xi), 'v0x', 'v1x', 't x'
    for i in (1, 2):
        xs = [xi_of[r] for r in inbox[i]]
        T0 = elem_rows(i, xs)
        T1 = elem_rows(i, xs, deriv=True)
        for F in FN:
            C0, den = case.Cmat(i, F, 0)
            C1, _ = case.Cmat(i, F, 1)
            hv = tm.A(L['hv'])
            P0 = T0*C0*(1/arb(den))
            P1 = T0*C1*(1/(arb(den)*hv))
            Pt = T1*C0*(1/arb(den))
            Dm = tm.dx_matrix(case.MX)
            G[(i, F, 'v0')] = P0*Xm
            G[(i, F, 'v1')] = P1*Xm
            G[(i, F, 'xi')] = Pt*Xm
            G[(i, F, 'v0x')] = P0*Dm*Xm
            G[(i, F, 'v1x')] = P1*Dm*Xm
            G[(i, F, 'xix')] = Pt*Dm*Xm
            G[(i, F, 'v0xx')] = P0*Dm*Dm*Xm
            G[(i, F, 'v0xxx')] = P0*Dm*Dm*Dm*Xm
        print('element', i, 'carried values at', len(xs), 'nodes (cpu %.0f s)' % (time.process_time() - t0), flush=True)
    pos = {i: {r: q for q, r in enumerate(inbox[i])} for i in (1, 2)}

    BL = {}

    def blend(r):
        if r not in BL:
            xv = xi_of[r]
            s = (xv - cut + d)/(2*d)
            ph = Phi(s)
            BL[r] = ({1: 1 - ph, 2: ph}, Phip(s), 1/(((seed.u_of_xi(xv) + 1)**2 + seed.A_XI**2).sqrt()))
        return BL[r]

    def carried(r, F, kind, k):
        """blended carried jet at node r, x-node k; kinds v0, v1, v0x, v1x, v0xx, v0xxx, u (d_u), ux (d_u d_x)"""
        chi, pp, xiu = blend(r)
        tot = arb(0)
        if kind in ('u', 'ux'):
            sub = 'xi' if kind == 'u' else 'xix'
            for i in (1, 2):
                if chi[i] != 0:
                    tot += chi[i]*G[(i, F, sub)][pos[i][r], k]*xiu
            if pp != 0:
                sub0 = 'v0' if kind == 'u' else 'v0x'
                tot += pp/(2*d)*xiu*(G[(2, F, sub0)][pos[2][r], k] - G[(1, F, sub0)][pos[1][r], k])
            return tot
        for i in (1, 2):
            if chi[i] != 0:
                tot += chi[i]*G[(i, F, kind)][pos[i][r], k]
        return tot

    # ---- (1) jetcheck's sample
    xlo, xhi = af(xi0), af(xis)
    use = {1: (xlo, af(cut + d)), 2: (af(cut - d), xhi)}
    worst = {}
    for i in (1, 2):
        a0, a1 = use[i]
        sel = [r for r in range(nN) if a0 + 0.06 < af(xi_of[r]) < a1 - 0.06]
        for r in sel[::4]:
            for Fi, F in enumerate(FN):
                for j in (0, 1):
                    for kx in range(0, M + 1, 8):
                        val = G[(i, F, 'v%d' % j)][pos[i][r], kx]
                        ref = ddv(nodes[r][3][j, Fi, kx])
                        w = worst.setdefault((4 + j, F), [arb(0), arb(0)])
                        w[0] = fmax(w[0], abs(val - ref).upper())
                        w[1] = fmax(w[1], abs(ref).upper())
    ref_p30 = {(4, 'R'): 1.18e-28, (4, 'W'): 1.91e-28, (4, 'm'): 3.06e-28, (4, 'n'): 2.13e-28, (4, 's'): 1.79e-28,
               (5, 'R'): 1.02e-26, (5, 'W'): 1.11e-26, (5, 'm'): 5.59e-26, (5, 'n'): 3.42e-26, (5, 's'): 1.42e-26}
    res = dict(jetcheck={})
    print('(1) carried - hierarchy at jetcheck.py\'s sample (B-SOLV jetcheck_p30.out in brackets):')
    for key in sorted(worst):
        dv_, sv = af(worst[key][0]), af(worst[key][1])
        res['jetcheck'][key] = (dv_, sv, ref_p30.get(key))
        print('   order %d %s: max |carried - hierarchy| = %.3e (max |a| = %.2e)  [%.2e]' % (key[0], key[1], dv_, sv,
                                                                                         ref_p30.get(key, float('nan'))))
    # ---- side-0 nodes on N0 between u = -10 and u* = -2, by column
    cols = {}
    for r, nd in enumerate(nodes):
        if nd[0] == 0:
            cols.setdefault(nd[1], []).append(r)
    colkeys = sorted(cols)
    print('side 0: %d columns of %s nodes' % (len(colkeys), sorted({len(v) for v in cols.values()})), flush=True)
    nall = len(colkeys)
    colkeys = [c for c in colkeys if min(af(xi_of[r]) for r in cols[c]) <= af(xis)]     # columns reaching u <= u*
    print('side 0: %d of %d columns reach u <= u*; the last spans xi %.4f .. %.4f (xi* %.4f)'
          % (len(colkeys), nall, min(af(xi_of[r]) for r in cols[colkeys[-1]]), max(af(xi_of[r]) for r in cols[colkeys[-1]]),
             af(xis)), flush=True)
    assert all(max(af(xi_of[r]) for r in cols[c]) <= af(ext[2][1]) for c in colkeys), 'a needed node lies past the extension'
    # ---- seed at the side-0 nodes
    Sd = {}
    for c in colkeys:
        for r in cols[c]:
            Sd[r] = seed.seed(seed.u_of_xi(xi_of[r]))
    on = lambda r: xi_of[r] <= xis
    # ---- (2) levels
    lv = {'GR': arb(0), 'Gs': arb(0), 'hR': arb(0), 'hs': arb(0), 'hW': arb(0)}
    for c in colkeys:
        for r in cols[c]:
            if not on(r):
                continue
            for k in range(NX):
                lv['GR'] = fmax(lv['GR'], abs(carried(r, 'R', 'v0', k)).upper())
                lv['Gs'] = fmax(lv['Gs'], abs(carried(r, 's', 'v0', k)).upper())
                lv['hR'] = fmax(lv['hR'], abs(ddv(nodes[r][3][0, 0, k])).upper())
                lv['hs'] = fmax(lv['hs'], abs(ddv(nodes[r][3][0, 4, k])).upper())
                lv['hW'] = fmax(lv['hW'], abs(ddv(nodes[r][3][0, 3, k])).upper())
    res['levels'] = {k: af(v) for k, v in lv.items()}
    print('(2) on N0, u in [-10, -2]: max |G^R| = %.3e, max |G^s| = %.3e (carried, p = 30 integers, blended);'
          ' hierarchy order 4: max |R| = %.3e, |s| = %.3e, |W| = %.3e' % tuple(res['levels'][k] for k in
                                                                          ('GR', 'Gs', 'hR', 'hs', 'hW')), flush=True)
    # ---- (3) corner data
    r0 = cols[colkeys[0]][0]
    rs = Sd[r0].R
    print('    first side-0 node: xi = %s, xi0 = %s' % (xi_of[r0].str(20), xi0.str(20)))
    Kfac = lam/2*rs**(arb(-3)/2)*(arb.pi()/3)**4
    cd = arb(0)
    for k in range(NX):
        hx = (2/(1 + xn[k]**2)).sqrt()
        for Fi, trig in ((1, (1/(2*lam)).cos()), (2, (1/(2*lam)).sin())):
            cd = fmax(cd, abs(ddv(nodes[r0][3][0, Fi, k]) - hx*Kfac*trig).upper())
    res['corner_data'] = af(cd)
    print('(3) corner: max_x |hierarchy a_4(xi0, x) - eq:cone-data rho^N| over m, n = %.3e' % af(cd), flush=True)
    # ---- (4) D1 against D3 (a) with (3.6), cumulative along side 0
    rows4 = []
    stat = dict(dvv=arb(0), dvx=arb(0), vv=arb(0), vx=arb(0), dvv0=arb(0), dvx0=arb(0))
    carryI = {k: dict(L=arb(0), Lx=arb(0), I1=arb(0), I1h=arb(0), I2=arb(0), I2h=arb(0), I3=arb(0), I4=arb(0))
              for k in range(NX)}
    Pi_float = {}
    for c in colkeys:
        rr = cols[c]
        xs = [xi_of[r] for r in rr]
        hc = (xs[-1] - xs[0])/2
        tt = [(xv - xs[0])/hc - 1 for xv in xs]
        Q = cum_int_matrix(tt)
        S_ = [Sd[r] for r in rr]
        dud = [seed.A_XI*xv.cosh() for xv in xs]
        fa = [(S.a - S.lam)*du for S, du in zip(S_, dud)]
        fx = [(S.a - S.dRu/S.R)*du for S, du in zip(S_, dud)]
        for k in range(NX):
            GR = [carried(r, 'R', 'v0', k) for r in rr]
            Gs = [carried(r, 's', 'v0', k) for r in rr]
            hR = [ddv(nodes[r][3][0, 0, k]) for r in rr]
            hs = [ddv(nodes[r][3][0, 4, k]) for r in rr]
            st = carryI[k]
            Lam = [st['L'] + hc*sum((Q[a, b]*fa[b] for b in range(len(rr))), arb(0)) for a in range(len(rr))]
            Lamx = [st['Lx'] + hc*sum((Q[a, b]*fx[b] for b in range(len(rr))), arb(0)) for a in range(len(rr))]
            # D1: J^u = -e^Lam int e^-Lam Om2 Ups^u du, Om2 Ups^u = gamma E/4 = 36 (R'_4 - G^R)/R ; Pi_vv = 4 Om2 J^u
            g1 = [(-Lam[b]).exp()*36*(hR[b] - GR[b])/S_[b].R*dud[b] for b in range(len(rr))]
            g1h = [(-Lam[b]).exp()*36*(-GR[b])/S_[b].R*dud[b] for b in range(len(rr))]
            # D1 vx: Jt = e^Lamx int e^-Lamx 12 (G^s - s'_4) du ; Pi_vx = -R^2 Jt/4
            g2 = [(-Lamx[b]).exp()*12*(Gs[b] - hs[b])*dud[b] for b in range(len(rr))]
            g2h = [(-Lamx[b]).exp()*12*Gs[b]*dud[b] for b in range(len(rr))]
            # D3 closed forms: Pi_vv = 144 R^-3/2 int R^1/2 Om2 G^R du ; Pi_vx = -3 R^-1/2 int R^5/2 G^s du
            g3 = [S.R.sqrt()*S.Om2*g*du for S, g, du in zip(S_, GR, dud)]
            g4 = [S.R**(arb(5)/2)*g*du for S, g, du in zip(S_, Gs, dud)]
            cum = {}
            for nm, gg in (('I1', g1), ('I1h', g1h), ('I2', g2), ('I2h', g2h), ('I3', g3), ('I4', g4)):
                cum[nm] = [st[nm] + hc*sum((Q[a, b]*gg[b] for b in range(len(rr))), arb(0)) for a in range(len(rr))]
            for a, r in enumerate(rr):
                S = S_[a]
                if not on(r):
                    continue
                vv1 = -4*S.Om2*Lam[a].exp()*cum['I1'][a]
                vv1h = -4*S.Om2*Lam[a].exp()*cum['I1h'][a]
                vx1 = -S.R*S.R/4*Lamx[a].exp()*cum['I2'][a]
                vx1h = -S.R*S.R/4*Lamx[a].exp()*cum['I2h'][a]
                vv3 = 144*S.R**(arb(-3)/2)*cum['I3'][a]
                vx3 = -3/S.R.sqrt()*cum['I4'][a]
                stat['dvv'] = fmax(stat['dvv'], abs(vv1 - vv3).upper())
                stat['dvx'] = fmax(stat['dvx'], abs(vx1 - vx3).upper())
                stat['dvv0'] = fmax(stat['dvv0'], abs(vv1h - vv3).upper())
                stat['dvx0'] = fmax(stat['dvx0'], abs(vx1h - vx3).upper())
                stat['vv'] = fmax(stat['vv'], abs(vv3).upper())
                stat['vx'] = fmax(stat['vx'], abs(vx3).upper())
                Pi_float[(r, k)] = (vv1, vx1)
            for nm in ('I1', 'I1h', 'I2', 'I2h', 'I3', 'I4'):
                st[nm] = cum[nm][-1]
            st['L'], st['Lx'] = Lam[-1], Lamx[-1]
    res['D1_vs_D3'] = {k: af(v) for k, v in stat.items()}
    print('(4) Pi on N0 (u <= -2), max over nodes: |Pi_vv| = %.3e, |Pi_vx| = %.3e;  D1 (E from the hierarchy) - D3 '
          '(3.6): vv %.3e, vx %.3e;  with the hierarchy\'s R, s order 4 set to 0: vv %.3e, vx %.3e'
          % tuple(af(stat[k]) for k in ('vv', 'vx', 'dvv', 'dvx', 'dvv0', 'dvx0')), flush=True)
    # ---- (5) S3, S4 on the hierarchy's jets and on the carried jets
    S3T, S4T = tm.terms('S3N'), tm.terms('S4N')
    B3 = pickle.load(open(b3fn, 'rb'))
    boxes = [(Fr(*b['lo']), Fr(*b['hi']), b) for b in B3['boxes']]
    hres = dict(S3=arb(0), S3scale=arb(0), S4=arb(0), S4scale=arb(0), S4c=arb(0), ratio=arb(0), S4diff=arb(0))
    S4c_at = {}
    for c in colkeys:
        rr = cols[c]
        xs = [xi_of[r] for r in rr]
        hc = (xs[-1] - xs[0])/2
        tt = [(xv - xs[0])/hc - 1 for xv in xs]
        Dt = bary_D(tt)
        # hierarchy jets on this column: (F, order) -> arb_mat (nA x NX)
        HJ = {}
        for Fi, F in enumerate(FN):
            for q in (0, 1):
                Mq = arb_mat(len(rr), NX)
                for a, r in enumerate(rr):
                    for k in range(NX):
                        Mq[a, k] = ddv(nodes[r][3][q, Fi, k])
                HJ[(F, q, 'x0')] = Mq
                HJ[(F, q, 'x1')] = Mq*Dxv
            HJ[(F, 0, 'u')] = Dt*HJ[(F, 0, 'x0')]*(1/hc)          # d_xi; times dxi/du below
        for a, r in enumerate(rr):
            if not on(r):
                continue
            S = Sd[r]
            xiu = 1/(((S.u + 1)**2 + seed.A_XI**2).sqrt())
            # sub-box of b3 containing the node
            bx = None
            for (lo, hi, b) in boxes:
                if tm.A(lo) <= xi_of[r] and xi_of[r] <= tm.A(hi):
                    bx = b
                    break
            CO = {}
            for T, key in ((S3T, 'S3'), (S4T, 'S4')):
                for comp, lst in T.items():
                    CO[(key, comp)] = [fn(S.R, S.u, arb(0)) for (jet, q, fn) in lst]
            for k in range(NX):
                x = xn[k]

                def jet_h(F, iv, iu, ix):
                    if iu == 1:
                        return HJ[(F, 0, 'u')][a, k]*xiu
                    return HJ[(F, iv, 'x%d' % ix)][a, k]

                def jet_c(F, iv, iu, ix):
                    if iu == 1:
                        return carried(r, F, 'u' if ix == 0 else 'ux', k)
                    return carried(r, F, 'v%d' % iv + ('x' * ix), k)
                for T, key in ((S3T, 'S3'), (S4T, 'S4')):
                    for comp, lst in T.items():
                        vh = arb(0)
                        sc = arb(0)
                        vc = arb(0)
                        for (jet, q, fn), co0 in zip(lst, CO[(key, comp)]):
                            F, iv, iu, ix = tm.parse_jet(jet)
                            co = co0*x**q
                            th = co*jet_h(F, iv, iu, ix)
                            vh += th
                            sc += abs(th)
                            if key == 'S4':
                                vc += co*jet_c(F, iv, iu, ix)
                        hres[key] = fmax(hres[key], abs(vh).upper())
                        hres[key + 'scale'] = fmax(hres[key + 'scale'], sc.upper())
                        if key == 'S4':
                            hres['S4c'] = fmax(hres['S4c'], abs(vc).upper())
                            hres['S4diff'] = fmax(hres['S4diff'], abs(vc - vh).upper())
                            S4c_at[(r, k, comp)] = vc
                            if bx is not None and bx['kind'] == 'pure':
                                encl = arb(bx['S4'][(comp, 0)][0][0])*arb(2)**bx['S4'][(comp, 0)][0][1]
                                if encl != 0:
                                    hres['ratio'] = fmax(hres['ratio'], (abs(vc)/encl).upper())
        print('   column', c, 'done (cpu %.0f s)' % (time.process_time() - t0), flush=True)
    res['S_on_hierarchy'] = {k: af(v) for k, v in hres.items()}
    print('(5) on the hierarchy\'s jets: max |S3| = %.3e (term scale %.3e), max |S4| = %.3e (term scale %.3e);'
          ' carried: max |S4| = %.3e, max |S4[carried] - S4[hier]| = %.3e; max |S4[carried]|/b3 enclosure = %.3f'
          % tuple(af(hres[k]) for k in ('S3', 'S3scale', 'S4', 'S4scale', 'S4c', 'S4diff', 'ratio')), flush=True)
    # ---- (6) route R's enclosures (b5) against FLOAT k-norms at the nodes
    B5 = pickle.load(open(b5fn, 'rb'))
    rows5 = B5['rows']

    def b5row(u):
        for rw in rows5:
            if rw['u'][0] - 1e-9 <= u <= rw['u'][1] + 1e-9:
                return rw
        return None
    worstPi = 0.0
    for (r, k), (vv, vx) in Pi_float.items():
        rw = b5row(af(Sd[r].u))
        if rw is None:
            continue
        nf = seed.knorm2({'vv': vv, 'vx': vx}, Sd[r].u, xn[k], Sd[r]).sqrt()
        bd = arb(rw['Pi'][0])*arb(2)**rw['Pi'][1]
        if bd != 0:
            worstPi = max(worstPi, af(nf/bd))
    res['Pi_float_over_b5'] = worstPi
    print('(6) max over nodes of |Pi|_k (FLOAT, D1 from the jets) / b5 enclosure of |Pi|_k: %.3e (must be <= 1)' % worstPi)
    res.update(case_md5=caseio.md5(pkl), hier_md5=caseio.md5(hierfn), b3_md5=caseio.md5(b3fn), b5_md5=caseio.md5(b5fn),
               gen_n0_md5=caseio.md5(os.path.join(HERE, 'gen_n0.py')))
    pickle.dump(res, open(outfn, 'wb'))
    print('wrote', outfn, 'cpu %.1f s' % (time.process_time() - t0))
    print([l.strip() for l in open('/proc/self/status') if l.startswith('VmHWM')])


if __name__ == '__main__':
    main()
