"""S-DN scoping estimate (FLOAT; never a certificate).  For the two families of thm:tl5-dn (chapters/87-ten-l5.md), the
constants of def:tl5-dn-constants and the number eps_s of eq:tl5-hf-eps, evaluated on a grid of B cap M_sigma at the
reference generators (Y = Yhat, and at the corners of a tube of radius rho in (p, q) for L), on G0's double-precision
global interpolant of a seed (copied to lib/; tables read from S/g0, read only) or on the exact seed.  Then the largest
eps for which every inequality of thm:tl5-dn holds, with eps_* taken as 1, and the s_* that the text's route
eps <= eps_s s_* would need.  A weight lam on (p, q) (|Y| = max(|r|, |z|, |p|/lam, |q|/lam)) is scanned as well: that is
a text not written (a sharpened sec:tl5-dn); lam = 1 is the text as it stands.

Usage: python3 -I dnconst.py CASE SOURCE [NU NV NT]   CASE in 1A, 1D, 2D (seed, region); SOURCE in g0, seed."""
import sys, math, json
import numpy as np
HERE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rsdn/work'
sys.path.insert(0, HERE + '/lib')
from jets import Jet, compose_chart, basis          # noqa: E402
import sources as S0                                 # noqa: E402

CASE, SRC = sys.argv[1], sys.argv[2]
NU, NV, NT = (int(a) for a in sys.argv[3:6]) if len(sys.argv) > 5 else (48, 33, 25)
SEED = int(CASE[0])
USTAR = -2.0 if CASE[1] == 'A' else -1.1
VSTAR, KAP, KAPP = 3.5, 0.01, 0.01
U_M, V_M = USTAR - KAPP * (VSTAR - 0.5), VSTAR - KAP * (USTAR + 10)
N = 3
RHO = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-3


def grid():
    a = 1.0 / 500
    xi = np.linspace(math.asinh(-9 / a), math.asinh((U_M + 1) / a), NU)
    U = -1 + a * np.sinh(xi)
    U[0] = -10.0
    return U, np.linspace(0.5, V_M, NV), np.linspace(0.0, math.pi / 2, NT)


def trig_jet(TH3, ph):
    """jet in variable 2 of cos(2 theta + ph)"""
    idx, pos, _, fact = basis(N)
    c = np.zeros((len(idx),) + TH3.shape)
    for k in range(N + 1):
        c[pos[(0, 0, k)]] = 2.0 ** k * np.cos(2 * TH3 + ph + k * math.pi / 2) / math.factorial(k)
    return Jet(c, N)


def to_theta(J, TH3):
    """a jet in (u, v, x) at x = cos 2 theta, re-expressed as a jet in (u, v, theta)"""
    idx, pos, _, fact = basis(N)
    Fd = {a: J.c[pos[a]] * fact[pos[a]] for a in idx}
    z = np.zeros(TH3.shape)
    return compose_chart(Fd, Jet.var(0, z, N), Jet.var(1, z, N), trig_jet(TH3, 0.0), N)


def fields(U, V, TH):
    Xg = np.cos(2 * TH)
    if SRC == 'seed':
        U3, V3, X3 = np.meshgrid(U, V, Xg, indexing='ij')
        return S0.seed(U3, V3, X3, N), U3
    Z = np.load(HERE + '/g0/' + ('appC_R528_264_40_48.npz' if SEED == 1 else 'appC2_R528_264_40_48.npz'))
    ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
    tg = np.clip((np.arcsinh((U + 1) / ch.a) - ch.xa) / ch.h - 1, -1, 1)
    sg = (2 * V - (ch.va + ch.vb)) / (ch.vb - ch.va)
    F, U3, V3, X3 = S0.approx_from_cheb({k: Z[k] for k in ('R', 'm', 'n', 'W', 's')}, ch, tg, sg, Xg, N)
    return F, U3


# ---------------------------------------------------------------- value-level geometry of a jet of the metric
def christ(g, dg):
    """g[a,b,...], dg[c,a,b,...] -> Gamma[m,a,b,...]"""
    gi = np.moveaxis(np.linalg.inv(np.moveaxis(g, (0, 1), (-2, -1))), (-2, -1), (0, 1))
    T = np.einsum('anb...->nab...', dg) + np.einsum('bna...->nab...', dg) - dg      # [n,a,b] = d_a g_nb + d_b g_na - d_n g_ab
    return 0.5 * np.einsum('mn...,nab...->mab...', gi, T), gi


def dchrist(g, dg, ddg):
    """d_c Gamma^m_ab from the 2-jet: ddg[c,e,a,b] = d_c d_e g_ab"""
    G, gi = christ(g, dg)
    dgi = -np.einsum('mk...,ckl...,ln...->cmn...', gi, dg, gi)
    T = np.einsum('anb...->nab...', dg) + np.einsum('bna...->nab...', dg) - dg
    dT = (np.einsum('canb...->cnab...', ddg) + np.einsum('cbna...->cnab...', ddg) - ddg)
    return G, 0.5 * (np.einsum('cmn...,nab...->cmab...', dgi, T) + np.einsum('mn...,cnab...->cmab...', gi, dT))


def Jmat(G, dG, p, q):
    """D_Y F at (p, q), from Gamma[m,a,b] and dG[c,m,a,b] in (t, r, z); returns rows (F3, F4) x cols (r, z, p, q)"""
    one = np.ones_like(p)
    Xd = np.stack([one, p, q])
    Q = np.einsum('mab...,a...,b...->m...', G, Xd, Xd)
    dQ = [2 * np.einsum('mb...,b...->m...', G[:, k, :], Xd) for k in (1, 2)]          # d_p Q, d_q Q
    dQx = [np.einsum('mab...,a...,b...->m...', dG[k], Xd, Xd) for k in (1, 2)]        # d_r Q, d_z Q
    J = np.zeros((2, 4) + p.shape)
    for col in (0, 1):
        J[0, col] = -dQx[col][1] + p * dQx[col][0]
        J[1, col] = -dQx[col][2] + q * dQx[col][0]
    J[0, 2] = -dQ[0][1] + Q[0] + p * dQ[0][0]; J[0, 3] = -dQ[1][1] + p * dQ[1][0]
    J[1, 2] = -dQ[0][2] + q * dQ[0][0];         J[1, 3] = -dQ[1][2] + Q[0] + q * dQ[1][0]
    return J


def Fvec(G, p, q):
    one = np.ones_like(p)
    Xd = np.stack([one, p, q])
    Q = np.einsum('mab...,a...,b...->m...', G, Xd, Xd)
    return np.stack([-Q[1] + p * Q[0], -Q[2] + q * Q[0]])


def Nmap(gg):
    C = gg[0, 0] - gg[0, 2] ** 2 / gg[2, 2]
    Bt = gg[0, 1] - gg[1, 2] * gg[0, 2] / gg[2, 2]
    p0 = -C / (2 * Bt)
    return np.stack([p0, -(gg[0, 2] + p0 * gg[1, 2]) / gg[2, 2]])


COMPS = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


def main():
    U, V, TH = grid()
    Fx, U3 = fields(U, V, TH)
    TH3 = np.broadcast_to(TH[None, None, :], U3.shape).copy()
    F = {k: to_theta(Fx[k], TH3) for k in Fx}
    xj, s2 = trig_jet(TH3, 0.0), trig_jet(TH3, -math.pi / 2)
    PQ = ((1 + xj) * F['m'] + (1 - xj) * F['n']) * (1.0 / 3)
    gam = F['R'] * F['R'] * (PQ * (-2.0)).exp()
    om2 = (F['W'] * 2.0).exp()
    w = s2 * F['s'] * 0.5                           # theta-hat = d theta + w du, so b^theta = -w
    zero = Jet.const(np.zeros(U3.shape), N)
    gj = [[gam * w * w, om2 * (-2.0), gam * w], [om2 * (-2.0), zero, zero], [gam * w, zero, gam]]
    # values of d^alpha g, |alpha| <= 3, in (u, v, theta)
    idx, pos, _, fact = basis(N)

    def D(J, a):
        return J.c[pos[a]] * fact[pos[a]]
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]

    def add(*ks):
        a = [0, 0, 0]
        for k in ks:
            a[k] += 1
        return tuple(a)
    g = np.array([[D(gj[a][b], (0, 0, 0)) for b in range(3)] for a in range(3)])
    dg = np.array([[[D(gj[a][b], add(c)) for b in range(3)] for a in range(3)] for c in range(3)])
    ddg = np.array([[[[D(gj[a][b], add(c, d)) for b in range(3)] for a in range(3)] for d in range(3)] for c in range(3)])
    d3g = np.array([[[[[D(gj[a][b], add(c, d, f)) for b in range(3)] for a in range(3)] for f in range(3)]
                     for d in range(3)] for c in range(3)])
    G, dG = dchrist(g, dg, ddg)
    # second derivatives of Gamma by a central difference of dchrist in the 3-jet (exact to rounding: dchrist is
    # polynomial of degree <= 3 in the jet along the shift direction; use the derivative identity instead)
    # d_e (d_c Gamma) from the jet: shift the jet by the derivative in direction e
    ddG = np.zeros((3,) + dG.shape)
    hstep = 1e-5
    for k in range(3):
        _, dGp = dchrist(g + hstep * dg[k], dg + hstep * ddg[k], ddg + hstep * d3g[k])
        _, dGm = dchrist(g - hstep * dg[k], dg - hstep * ddg[k], ddg - hstep * d3g[k])
        ddG[k] = (dGp - dGm) / (2 * hstep)
    om = np.sqrt(g[0, 1] / -2.0)
    beta = -w.c[0]
    res = {'case': CASE, 'source': SRC, 'grid': [NU, NV, NT], 'u_m': U_M, 'v_m': V_M, 'rho': RHO}
    res['R_S'] = float(F['R'].c[0][0, 0, 0]); res['Omega2_S'] = float(om[0, 0, 0] ** 2)
    res['R_max_B'] = float(F['R'].c[0].max()); res['Omega2_min_B'] = float((om ** 2).min())
    res['beta_max'] = float(np.abs(beta).max())

    # ---------------------------------------------------------- eps_s, the k-norms of lem:tl5-hf-conversions (b)
    c_u = (1 - 1 / U3 ** 2) / 2
    e3 = np.stack([np.ones_like(om), np.zeros_like(om), beta]); e4 = np.stack([np.zeros_like(om), np.ones_like(om), np.zeros_like(om)])
    E0 = (e4 + c_u * e3) / (2 * np.sqrt(c_u) * om)

    def knorm(Vc):
        gVV = np.einsum('ab...,a...,b...->...', g, Vc, Vc)
        gE = np.einsum('ab...,a...,b...->...', g, E0, Vc)
        return np.sqrt(np.maximum(gVV + 2 * gE ** 2, 0.0))
    Eb = [np.stack([np.full(om.shape, float(i == m)) for i in range(3)]) for m in range(3)]
    nus = [knorm(Eb[m]) for m in range(3)]
    nu = np.maximum.reduce(nus)
    Gs = np.maximum.reduce([knorm(G[:, l, m]) for l in range(3) for m in range(3)])
    Gsp = np.maximum.reduce([knorm(dG[k][:, l, m] + np.einsum('s...,ns...->n...', G[:, l, m], G[:, k, :]))
                             for k in range(3) for l in range(3) for m in range(3)])
    eps_s = np.maximum.reduce([nu ** 2, nu ** 3 + 2 * nu * Gs, nu ** 4 + 5 * nu ** 2 * Gs + 2 * nu * Gsp + 2 * Gs ** 2])
    i = np.unravel_index(np.argmax(eps_s), eps_s.shape)
    res.update(eps_s=float(eps_s.max()), eps_s_at=[float(U[i[0]]), float(V[i[1]]), float(TH[i[2]])],
               nu_u=float(nus[0].max()), nu_v=float(nus[1].max()), nu_theta=float(nus[2].max()),
               Gam_s=float(Gs.max()), Gam_s_prime=float(Gsp.max()))

    # ---------------------------------------------------------- the two families
    fams = {'out': dict(perm=[1, 0, 2], T=V_M - 0.5, t0ax=1),
            'in': dict(perm=[0, 1, 2], T=U_M + 10, t0ax=0)}
    lams = np.array(sorted(list(np.exp(np.linspace(math.log(1e-2), math.log(3.0), 61))) + [1.0]))
    for name, fm in fams.items():
        p_ = fm['perm']
        Gp = G[np.ix_(p_, p_, p_)]; dGp = dG[np.ix_(p_, p_, p_, p_)]; ddGp = ddG[np.ix_(p_, p_, p_, p_, p_)]
        gp = g[np.ix_(p_, p_)]; dgp = dg[np.ix_(p_, p_, p_)]; ddgp = ddg[np.ix_(p_, p_, p_, p_)]
        q0 = beta if name == 'in' else np.zeros_like(beta)
        p0 = np.zeros_like(q0)
        # D_Y F at Yhat (cross-check: jets vs value-level) and at the tube corners
        J0 = Jmat(Gp, dGp, p0, q0)
        Jc = [Jmat(Gp, dGp, p0 + sp * RHO, q0 + sq * RHO) for sp in (-1, 1) for sq in (-1, 1)]
        # second derivatives in Y at Yhat: differentiate Jmat in (r, z) by ddG, in (p, q) analytically by differences
        H = np.zeros((2, 4, 4) + q0.shape)
        for k, col in ((1, 0), (2, 1)):
            # d/dr or d/dz of J: replace (G, dG) by (dG[k], ddG[k]) -- J is linear in (G, dG)
            H[:, col, :] = Jmat(dGp[k], ddGp[k], p0, q0) - Jmat(np.zeros_like(Gp), np.zeros_like(dGp), p0, q0)
        hh = 1e-4
        for col, (dp, dq) in ((2, (hh, 0)), (3, (0, hh))):
            H[:, col, :] = (Jmat(Gp, dGp, p0 + dp, q0 + dq) - Jmat(Gp, dGp, p0 - dp, q0 - dq)) / (2 * hh)
        # Lambda_1: dF/d j1 at Yhat (6 + 18 components), exact by central differences (F is smooth in j1)
        h = 1e-6
        cols1 = []
        for (a, b) in COMPS:
            gpl = gp.copy(); gmi = gp.copy()
            for (x, y) in {(a, b), (b, a)}:
                gpl[x, y] += h; gmi[x, y] -= h
            cols1.append((Fvec(christ(gpl, dgp)[0], p0, q0) - Fvec(christ(gmi, dgp)[0], p0, q0)) / (2 * h))
        for cc in range(3):
            for (a, b) in COMPS:
                dpl = dgp.copy(); dmi = dgp.copy()
                for (x, y) in {(a, b), (b, a)}:
                    dpl[cc, x, y] += h; dmi[cc, x, y] -= h
                cols1.append((Fvec(christ(gp, dpl)[0], p0, q0) - Fvec(christ(gp, dmi)[0], p0, q0)) / (2 * h))
        D1 = np.stack(cols1, axis=1)                                       # (2, 24, grid)
        # Lambda_2: d G/d j2 (6 + 18 + 36 components), G = D_Y F through the 2-jet
        def Gmat(gg, dgg, ddgg):
            Gx, dGx = dchrist(gg, dgg, ddgg)
            return Jmat(Gx, dGx, p0, q0)
        cols2 = []
        for (a, b) in COMPS:
            gpl = gp.copy(); gmi = gp.copy()
            for (x, y) in {(a, b), (b, a)}:
                gpl[x, y] += h; gmi[x, y] -= h
            cols2.append((Gmat(gpl, dgp, ddgp) - Gmat(gmi, dgp, ddgp)) / (2 * h))
        for cc in range(3):
            for (a, b) in COMPS:
                dpl = dgp.copy(); dmi = dgp.copy()
                for (x, y) in {(a, b), (b, a)}:
                    dpl[cc, x, y] += h; dmi[cc, x, y] -= h
                cols2.append((Gmat(gp, dpl, ddgp) - Gmat(gp, dmi, ddgp)) / (2 * h))
        for (c1, c2) in COMPS:
            for (a, b) in COMPS:
                dpl = ddgp.copy(); dmi = ddgp.copy()
                for (x1, y1) in {(c1, c2), (c2, c1)}:
                    for (x, y) in {(a, b), (b, a)}:
                        dpl[x1, y1, x, y] += h; dmi[x1, y1, x, y] -= h
                cols2.append((Gmat(gp, dgp, dpl) - Gmat(gp, dgp, dmi)) / (2 * h))
        D2 = np.stack(cols2, axis=2)                                       # (2, 4, 60, grid)
        # Lambda_0, Lambda_0', M_1 on {t = t0}
        sl = [slice(None)] * 3; sl[fm['t0ax']] = slice(0, 1); sl = tuple(sl)
        g0 = gp[(slice(None), slice(None)) + sl]
        cols0 = []
        for (a, b) in COMPS:
            gpl = g0.copy(); gmi = g0.copy()
            for (x, y) in {(a, b), (b, a)}:
                gpl[x, y] += h; gmi[x, y] -= h
            cols0.append((Nmap(gpl) - Nmap(gmi)) / (2 * h))
        DN = np.stack(cols0, axis=1)
        h2 = 1e-4
        DN2 = np.zeros((2, 6, 6) + g0.shape[2:])
        for k1, (a1, b1) in enumerate(COMPS):
            for k2, (a2, b2) in enumerate(COMPS):
                vals = []
                for s1, s2_ in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                    gg = g0.copy()
                    for (x, y) in {(a1, b1), (b1, a1)}:
                        gg[x, y] += s1 * h2
                    for (x, y) in {(a2, b2), (b2, a2)}:
                        gg[x, y] += s2_ * h2
                    vals.append(Nmap(gg))
                DN2[:, k1, k2] = (vals[0] - vals[1] - vals[2] + vals[3]) / (4 * h2 * h2)
        nh = Nmap(g0)
        fm['N_check'] = [float(np.abs(nh[0]).max()), float(np.abs(nh[1] - q0[sl]).max())]
        fm['M1'] = float(np.abs(dgp[1:][(slice(None),) * 3 + sl]).max())
        # reference generators
        if name == 'out':
            Jh = Jhi = bmin = 1.0; binf = 0.0
            Zrow4 = None
        else:
            dbz = -w.d(2).c[0]; dbr = -w.d(1).c[0]
            zz = np.tile(TH[None, :], (len(V), 1)); bz = np.ones_like(zz); cz = np.zeros_like(zz)
            Jh = 1.0; Jhi = 1.0; bmin = 1.0; Zrow4 = 0.0

            def interp(A, iu, z):
                return np.array([np.interp(z[j], TH, A[iu, j]) for j in range(len(V))])
            for iu in range(len(U) - 1):
                du = U[iu + 1] - U[iu]
                b0, bz0, br0 = interp(beta, iu, zz), interp(dbz, iu, zz), interp(dbr, iu, zz)
                zpred = zz + du * b0
                b1, bz1, br1 = interp(beta, iu + 1, zpred), interp(dbz, iu + 1, zpred), interp(dbr, iu + 1, zpred)
                zz = zz + 0.5 * du * (b0 + b1)
                bz_new = bz * np.exp(0.5 * du * (bz0 + bz1))
                cz = cz + 0.5 * du * ((br0 + bz0 * cz) + (br1 + bz1 * cz))
                bz = bz_new
                r4 = np.abs(br1 + bz1 * cz) + np.abs(bz1 * bz)
                Zrow4 = max(Zrow4, float(r4.max()))
                Jh = max(Jh, float((np.abs(cz) + np.abs(bz)).max()))
                bmin = min(bmin, float(bz.min()))
                Jhi = max(Jhi, float(((np.abs(cz) + 1) / bz).max()))
            binf = float(np.abs(beta).max())
        fm.update(T=fm['T'], b_min=bmin, b_inf=binf, Jhat_inv=Jhi)
        # norms as functions of the weight lam; rows/cols of Y are (r, z, p, q) with weights (1, 1, 1/lam, 1/lam)
        tab = []
        for lam in lams:
            wv = np.array([1.0, 1.0, 1 / lam, 1 / lam])
            fac = np.array([1 / lam, 1 / lam, 1.0, 1.0]).reshape((1, 4) + (1,) * q0.ndim)

            def opn(Jrows):          # rows F3, F4 carry weight 1/lam; rows r, z have entry 1 at p, q, i.e. lam
                return max(lam, float((np.abs(Jrows) * fac).sum(axis=1).max()))
            Jall = [J0] + [Jmat(Gp, dGp, p0 + sp * RHO * lam, q0 + sq * RHO * lam) for sp in (-1, 1) for sq in (-1, 1)]
            Lc = max(opn(Jx) for Jx in Jall)
            Lpt = np.maximum.reduce([(np.abs(Jx) * fac).sum(axis=1).max(axis=0) for Jx in Jall])
            other = tuple(a for a in range(3) if a != fm['t0ax'])
            Lt = np.maximum(lam, Lpt.max(axis=other))
            tgrid = V if name == 'out' else U
            Lint = float(np.trapezoid(Lt, tgrid))
            wcol = wv.reshape((1, 4, 1) + (1,) * q0.ndim) * wv.reshape((1, 1, 4) + (1,) * q0.ndim)
            L2 = float((np.abs(H) * (wv[2] / wcol)).sum(axis=(1, 2)).max())
            L0 = float(np.abs(DN).sum(axis=1).max()) / lam
            L0p = float(np.abs(DN2).sum(axis=(1, 2)).max()) / lam
            L1 = float(np.abs(D1).sum(axis=1).max()) / lam
            L2j = float((np.abs(D2) * (wv[2] / wv.reshape((1, 4, 1) + (1,) * q0.ndim))).sum(axis=(1, 2)).max())
            if name == 'out':
                Jw = 1.0
            else:
                Jw = max(Jh, Zrow4 / lam)
            tab.append(dict(lam=float(lam), L=Lc, Lint=Lint, L2=L2, Lambda0=L0, Lambda0p=L0p, Lambda1=L1, Lambda2=L2j, Jhat=Jw))
        fm['by_lam'] = tab
        fm['L_axis_lam1'] = max(1.0, float(np.abs(J0).sum(axis=1).max()))
        fm['L_rows34_lam1'] = float(np.abs(J0).sum(axis=1).max())
        res[name] = {k: v for k, v in fm.items() if k not in ('perm',)}

    # ---------------------------------------------------------- the largest eps with every inequality of thm:tl5-dn
    MODE = {'m': 'const'}

    def etas(c, eps):
        T = c['T']
        LT = c['L'] * T if MODE['m'] == 'const' else c['Lint']
        e0 = (c['Lambda0'] + c['Lambda1'] * T) * eps * math.exp(min(LT, 700.0))
        e1 = (2 * (c['Lambda0p'] * c['M1'] + c['Lambda0']) * eps + T * c['Jhat'] * (c['Lambda2'] * eps + c['L2'] * e0)) \
            * math.exp(min(LT + c['Lambda2'] * eps * T, 700.0))
        e2 = e0 + 2 * (c['b_inf'] + 1) * e1 / c['b_min']
        return e0, e1, e2

    def ok(co, ci, eps):
        out = []
        for c in (co, ci):
            e0, e1, e2 = etas(c, eps)
            out += [e0 < RHO, c['Jhat_inv'] * e1 <= 0.5, e1 * (1 + 2 * (c['Jhat'] + 1) / c['b_min']) <= 0.5]
        e0o = etas(co, eps)[0]; e0i, _, e2i = etas(ci, eps)
        eta = max(KAPP * (VSTAR - 0.5) + e0o, KAP * (USTAR + 10) + 3 * e0i)
        return all(out) and e2i * e0o < 0.5 and eta < min(USTAR + 10, VSTAR - 0.5) and eps <= 1.0

    for mode in ('const', 'int'):
        MODE['m'] = mode
        best = []
        for k, lam in enumerate(lams):
            co = dict(res['out']['by_lam'][k]); co.update(T=res['out']['T'], M1=res['out']['M1'], b_min=1.0, b_inf=0.0, Jhat_inv=1.0)
            ci = dict(res['in']['by_lam'][k]); ci.update(T=res['in']['T'], M1=res['in']['M1'], b_min=res['in']['b_min'],
                                                        b_inf=res['in']['b_inf'], Jhat_inv=res['in']['Jhat_inv'])
            lo, hi = -80.0, 0.0
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                if ok(co, ci, math.exp(mid)):
                    lo = mid
                else:
                    hi = mid
            eps_max = math.exp(lo)
            # which inequality binds: the eta_1 ones or eta_0 < rho
            e0o, e1o, _ = etas(co, eps_max); e0i, e1i, _ = etas(ci, eps_max)
            best.append(dict(lam=float(lam), eps_max=eps_max, s_req=eps_max / res['eps_s'], eta0_out=e0o, eta1_out=e1o,
                             eta0_in=e0i, eta1_in=e1i))
        res['lam1_' + mode] = min(best, key=lambda b: abs(b['lam'] - 1.0))
        res['lam_best_' + mode] = max(best, key=lambda b: b['eps_max'])
        res['scan_' + mode] = [(b['lam'], b['eps_max']) for b in best[::6]]
    for nm in ('out', 'in'):
        t1 = min(res[nm]['by_lam'], key=lambda b: abs(b['lam'] - 1.0))
        tb = min(res[nm]['by_lam'], key=lambda b: abs(b['lam'] - res['lam_best_int']['lam']))
        res[nm]['at_lam1'] = t1; res[nm]['at_lam_best'] = tb
        del res[nm]['by_lam']
    print(json.dumps(res, indent=1, default=float))


main()
