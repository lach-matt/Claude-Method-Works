"""GN1 (i) on chapter 83's background: tau = vhat - R restricted to the faces, the face sections, and the
widths near the corner time.  Two-null-dust equations (lem:two-dust-equations):
  R R_uv = -(e^{2s} + 2 R_u R_v),  s_uv = 3 (e^{2s} + 2 R_u R_v)/(2 R^2),
cone data (sec:bg-data): e^{2s} = 1/2 on both cones, R=5, R_u=-0.47, R_v=1/2 at the corner,
R_vv = -A/(3R^2) on C_out, R_uu = -B/(3R^2) on C_in.  vhat' = -e^{2s}/R_u(0,v) on C_out (advanced time)."""
import numpy as np
from scipy.integrate import solve_ivp

def beta(w):
    w = np.asarray(w, float); out = np.zeros_like(w)
    m = np.abs(w) < 1; out[m] = np.exp(1 - 1/(1 - w[m]**2)); return out
bump = lambda x, a, c: beta((2*x - a - c)/(c - a))
A = lambda v: 3.6*bump(v, 3, 4.5); Bp = lambda u: 1.7*bump(u, 5.7, 7.2)
e2s = 0.5
# C_out: y = (R, R_v, R_u, vhat)
def fout(v, y):
    R, Rv, Ru, vh = y
    return [Rv, -A(v)/(3*R**2), -(e2s + 2*Ru*Rv)/R, -e2s/Ru]
so = solve_ivp(fout, [0, 8], [5, 0.5, -0.47, 0], rtol=1e-11, atol=1e-12, dense_output=True, max_step=0.01)
# C_in: z = (R, R_u, R_v)
def fin(u, z):
    R, Ru, Rv = z
    return [Ru, -Bp(u)/(3*R**2), -(e2s + 2*Ru*Rv)/R]
si = solve_ivp(fin, [0, 9.5], [5, -0.47, 0.5], rtol=1e-11, atol=1e-12, dense_output=True, max_step=0.01,
               events=lambda u, z: z[0] - 0.7)
vv = np.linspace(0, 8, 8001); Ro, Rvo, Ruo, vho = so.sol(vv)
tau_out = vho - Ro
dtau_dv = -e2s/Ruo - Rvo
print('C_out: min R_u = %.4f, max R_u = %.4f (R_u<0 needed)' % (Ruo.min(), Ruo.max()))
print('C_out: min dtau/dv = %.5f on v in [0,8] (>0: tau|C_out is strictly increasing in v)' % dtau_dv.min())
f_out = -2/e2s*Ruo*Rvo
print('C_out: dR/dvhat = f/2 check, max |R_v/vhat\' - f/2| = %.2e' % np.max(np.abs(Rvo/(-e2s/Ruo) - f_out/2)))
uu = np.linspace(0, si.t[-1], 4001); Ri, Rui, Rvi = si.sol(uu)
print('C_in: R reaches 0.7 at u = %.4f; max R_u = %.4f (<0)' % (si.t[-1], Rui.max()))
print('C_in: tau = -R(u,0); R(5.7,0)=%.5f, R(7.2,0)=%.5f, R(7.5,0)=%.5f' % tuple(si.sol([5.7, 7.2, 7.5])[0]))
# widths near the corner time: S_out(tau) radius R_out, S_in(tau) radius R_in = -tau
for dt in [1e-1, 1e-2, 1e-3]:
    t = -5 + dt
    i = np.argmin(np.abs(tau_out - t)); Rout = Ro[i]
    print('  tau - tau_c = %.0e: R_out - R_in = %.6f  (ratio %.4f)' % (dt, Rout - (-t), (Rout + t)/dt))
print('tau on C_out at v = 4.5, 5, 6, 8:', [round(float(np.interp(x, vv, tau_out)), 4) for x in (4.5, 5, 6, 8)])
np.save('cone_out.npy', np.vstack([vv, Ro, Rvo, Ruo, vho]))
np.save('cone_in.npy', np.vstack([uu, Ri, Rui, Rvi]))
