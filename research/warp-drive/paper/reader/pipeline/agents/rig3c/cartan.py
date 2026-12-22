"""RIG-COND candidate (a): |R^| by the frame (Cartan) route, in BJet arithmetic over any coefficient arithmetic of the API
(Ball, TMK).  Frame kp = (d_u + b d_x)/(sqrt2 e^W), km = d_v/(sqrt2 e^W), e2 = d_x/sqrt(Gx), e3 = d_phi1/sqrt(g33),
e4 = d_phi2/sqrt(g44); structure functions C^D_AB = theta^D([e_A, e_B]); Koszul: Gam_CAB = 1/2 (C_CAB - C_BAC - C_ABC)
(Gam^C_AB = theta^C(nabla_A e_B)); R^A_BCD = e_C(Gam^A_DB) - e_D(Gam^A_CB) + Gam^A_CE Gam^E_DB - Gam^A_DE Gam^E_CB
- C^E_CD Gam^A_EB.  Order-2 jets of the fields give order-1 jets of Gam and the curvature's value.  e2 carries
sqrt(1 - x^2): the cells must stay off the axes (as in rhat).  Returns the components in the basis (kp, km, e2, e3, e4)
and S = sum c^w R^2 as in rnew."""
import numpy as np
import bjet as BJ

ETA = np.array([[0, -1, 0, 0, 0], [-1, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]], float)


def run(F, X, K3, terms=False):
    """F: dict of BJet (order 2); X: BJet of x; K3: the constant 1/3 in the arithmetic (exact enclosure).  Returns the
    list of lower frame components R_ABCD (A < B, C < D pairs, the 19 non-zero ones as in rfrm.KEYS order) and, if
    terms, the Frobenius sizes of the three groups (e(Gam), Gam Gam, C Gam)."""
    import rfrm
    R, m, n, W, s = F['R'], F['m'], F['n'], F['W'], F['s']
    P = ((X + 1.0) * m * 2.0 - (1.0 - X) * n) * K3
    Q = ((1.0 - X) * n * 2.0 - (X + 1.0) * m) * K3
    w = 1.0 - X * X
    emW = (-W).exp()
    # frame vectors on (u, v, x): components as BJets (None = 0)
    half = 0.5
    # 1/sqrt2 e^-W = sqrt(e^-2W / 2)
    a = ((-W) * 2.0).exp() * half
    a = a.sqrt()
    ePQ = (P + Q).exp()
    sw = w.sqrt()
    e2x = sw * ePQ * R.recip() * 2.0                         # 1/sqrt(Gx)
    g33 = R * R * (X + 1.0) * (P * 2.0).exp() * half
    g44 = R * R * (1.0 - X) * (Q * 2.0).exp() * half
    e3 = g33.sqrt().recip(); e4 = g44.sqrt().recip()
    b = w * s
    vec = [{0: a, 2: a * b}, {1: a}, {2: e2x}, {3: e3}, {4: e4}]
    # coframe theta^D_mu
    th = [{0: a.recip()}, {1: a.recip()}, {2: e2x.recip(), 0: -(e2x.recip() * b)}, {3: g33.sqrt()}, {4: g44.sqrt()}]
    def apply(Av, f):
        """e_A(f) for a BJet f (order N) -> order N - 1"""
        out = None
        for mu, comp in Av.items():
            if mu > 2: continue
            t = comp.trunc(f.N - 1) * f.d(mu)
            out = t if out is None else out + t
        return out
    N = R.N
    def trunc(f, k): return f.trunc(k)
    # brackets [e_A, e_B]^mu, order N - 1
    C = {}
    for A_ in range(5):
        for B_ in range(A_ + 1, 5):
            br = {}
            for mu in range(5):
                t = None
                if mu in vec[B_]:
                    x1 = apply(vec[A_], vec[B_][mu])
                    if x1 is not None: t = x1
                if mu in vec[A_]:
                    x2 = apply(vec[B_], vec[A_][mu])
                    if x2 is not None: t = (-x2) if t is None else t - x2
                if t is not None: br[mu] = t
            for D_ in range(5):
                acc = None
                for mu, comp in br.items():
                    if mu in th[D_]:
                        tt = th[D_][mu].trunc(N - 1) * comp
                        acc = tt if acc is None else acc + tt
                if acc is not None:
                    C[(D_, A_, B_)] = acc; C[(D_, B_, A_)] = -acc
    def Cl(D_, A_, B_):
        """C_DAB = eta_DE C^E_AB"""
        out = None
        for E_ in range(5):
            if ETA[D_, E_] != 0 and (E_, A_, B_) in C:
                t = C[(E_, A_, B_)] * float(ETA[D_, E_])
                out = t if out is None else out + t
        return out
    Gl = {}
    for C_ in range(5):
        for A_ in range(5):
            for B_ in range(5):
                parts = [(Cl(C_, A_, B_), 1.0), (Cl(B_, A_, C_), -1.0), (Cl(A_, B_, C_), -1.0)]
                acc = None
                for p, sg in parts:
                    if p is None: continue
                    t = p * (0.5 * sg)
                    acc = t if acc is None else acc + t
                if acc is not None: Gl[(C_, A_, B_)] = acc
    Gu = {}
    for (C_, A_, B_), v in Gl.items():
        for E_ in range(5):
            if ETA[E_, C_] != 0:                              # eta^-1 = eta
                t = v * float(ETA[E_, C_])
                Gu[(E_, A_, B_)] = t if (E_, A_, B_) not in Gu else Gu[(E_, A_, B_)] + t
    def g0(f): return f.trunc(0)
    groups = [None, None, None]
    out = []
    for (P1, P2) in rfrm.KEYS:
        A_, B_ = P1; C_, D_ = P2
        # R_ABCD = eta_AA' R^A'_BCD
        tot = None; gs = [None, None, None]
        for A2 in range(5):
            if ETA[A_, A2] == 0: continue
            sgn = float(ETA[A_, A2])
            t1 = []
            if (A2, D_, B_) in Gu:
                y = apply(vec[C_], Gu[(A2, D_, B_)]); t1.append(y) if y is not None else None
            if (A2, C_, B_) in Gu:
                y = apply(vec[D_], Gu[(A2, C_, B_)]); t1.append(-y) if y is not None else None
            t2 = []
            for E_ in range(5):
                if (A2, C_, E_) in Gu and (E_, D_, B_) in Gu: t2.append(g0(Gu[(A2, C_, E_)]) * g0(Gu[(E_, D_, B_)]))
                if (A2, D_, E_) in Gu and (E_, C_, B_) in Gu: t2.append(-(g0(Gu[(A2, D_, E_)]) * g0(Gu[(E_, C_, B_)])))
            t3 = []
            for E_ in range(5):
                if (E_, C_, D_) in C and (A2, E_, B_) in Gu: t3.append(-(g0(C[(E_, C_, D_)]) * g0(Gu[(A2, E_, B_)])))
            for gi, tl in enumerate((t1, t2, t3)):
                for t in tl:
                    t = t * sgn
                    gs[gi] = t if gs[gi] is None else gs[gi] + t
        for gi in range(3):
            if gs[gi] is not None:
                tot = gs[gi] if tot is None else tot + gs[gi]
        out.append((tot, gs))
    return out
