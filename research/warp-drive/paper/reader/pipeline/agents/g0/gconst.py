"""G (computed estimate) from named ingredients, pointwise on a grid:
  C_S3(R)^2 = S(R)/(pi^2 R^3),  S(R) = sum_n (2n+1)/(2 (1 + 4n(n+1)/R^2)^2)   [T^2-invariant H^2 -> L^infty on the round
           leaf of radius R, with Kato-Simon domination for tensors]
  C_S(p)  = sqrt(2) C_S3(R) * (1 + K_rec + K_rec^2) * (1 + sqrt(3)/lambda_M) * max(1, (2 Omega^2 z_Lb)^(-1/2))
           [v-trace with zero data on N0; (1 - Delta) -> two angular Gamma-derivatives; recovery of nabla, nabla^2;
            the zeroth-order flux weight for the undifferentiated factor]
  c_NL    = c_Q * 2^3,  c_Q = 9  [quadratic contractions of the reduced Ricci operator in an orthonormal frame, times the
           Leibniz count of three commutations]
  rate perturbation per unit amplitude: gamma = c_NL C_S (per unit proper time of e0), converted to coordinate rates
  Omega gamma/sqrt(c) (per u) and sqrt(c) Omega gamma (per v), as for an isotropic bulk term.
  S_NL  = int du sup_v (Omega/sqrt c) C_S + int dv sup_u (sqrt c Omega) C_S      (single domain:  G = c_NL S_NL)
  S_FNL = int du e^{phi(u,v*)/2} sup_v(...) + int dv e^{phi(u*,v)/2} sup_u(...)   (weighted)"""
import numpy as np

def S_of_R(R, nmax=4000):
    n = np.arange(nmax)[:, None]
    return np.sum((2 * n + 1) / (2 * (1 + 4 * n * (n + 1) / R[None] ** 2) ** 2), axis=0)

def gq(u, v, O2, c, R, Krec, lamM, zLb, a_o=None, a_i=None, cQ=9.0):
    """arrays of shape (nu, nv) (x already maxed/min'ed); returns dict"""
    O = np.sqrt(O2)
    CS3 = np.sqrt(S_of_R(R.ravel()).reshape(R.shape) / (np.pi ** 2 * R ** 3))
    CS = np.sqrt(2) * CS3 * (1 + Krec + Krec ** 2) * (1 + np.sqrt(3) / lamM) * np.maximum(1, (2 * O2 * zLb) ** -0.5)
    cNL = cQ * 8
    fu = (O / np.sqrt(c) * CS).max(axis=1); fv = (np.sqrt(c) * O * CS).max(axis=0)
    SNL = np.trapezoid(fu, u) + np.trapezoid(fv, v)
    out = dict(CSmax=CS.max(), CSmed=np.median(CS), cNL=cNL, SNL=SNL, G=cNL * SNL)
    if a_o is not None:
        A = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(u))])
        B = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(v))])
        SF = np.trapezoid(np.exp((A + B[-1]) / 2) * fu, u) + np.trapezoid(np.exp((A[-1] + B) / 2) * fv, v)
        out.update(SFNL=SF, F2=2 * np.exp(A[-1] + B[-1]))
    return out
