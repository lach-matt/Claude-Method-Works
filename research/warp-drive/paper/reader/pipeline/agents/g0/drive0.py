"""level-0 rates by LP for a given geometry; zeroth-order weights from a parametrised family, optimised"""
import numpy as np, time
from scipy.optimize import minimize
import lemmaF as LF

TS = np.exp(np.linspace(np.log(1e-4), np.log(1e4), 49))

def weights(par, U, V, R):
    """z_L = exp(p0) * (R/R0)^p2 * exp(-p4 (v - 1/2)), z_Lb = exp(p1) * (R)^p3 * ... ; derivatives by finite formulas"""
    k_i, k_o, e_i, e_o, l_v, l_u = par
    zL = np.exp(k_i) * R ** (-e_i) * np.exp(-l_v * (V - 0.5))
    zLb = np.exp(k_o) * R ** (-e_o) * np.exp(-l_u * (U + 10))
    return zL, zLb

def rates_for(geo, U, V, R, Rv, Ru, par, full=False):
    zL, zLb = weights(par, U, V, R)
    k_i, k_o, e_i, e_o, l_v, l_u = par
    dv_zL = zL * (-e_i * Rv / R - l_v)       # d_v z_L  (z_L depends on R(u,v) and v)
    du_zLb = zLb * (-e_o * Ru / R - l_u)
    B, Eo, Ei = LF.assemble(geo, zL.ravel(), zLb.ravel(), dv_zL.ravel(), du_zLb.ravel(), full=full)
    ar = LF.ray_rates(B, Eo, Ei, TS)
    return ar.reshape((len(TS),) + U.shape)

def solve(geo, U, V, R, Rv, Ru, par, u, v, full=False):
    ar = rates_for(geo, U, V, R, Rv, Ru, par, full).max(axis=3)      # sup over x
    a_o, a_i, A, B = LF.lp_rates(ar, TS, u, v)
    return A, B, a_o, a_i, ar

def optimise(geo, U, V, R, Rv, Ru, u, v, full=False, par0=None, iters=60):
    if par0 is None:
        par0 = np.array([0.0, 0.0, 2.0, 2.0, 0.0, 0.0])
    cache = {}
    def obj(p):
        try:
            A, B, *_ = solve(geo, U, V, R, Rv, Ru, p, u, v, full)
            return A + B
        except Exception as e:
            return 1e9
    res = minimize(obj, par0, method='Nelder-Mead', options={'maxfev': iters, 'xatol': 1e-2, 'fatol': 1e-3})
    return res.x, res.fun
