"""CW-002: is the long-interval Raychaudhuri residual a conditioning artifact? Measured on the EXACT reference solution.

Uses natario_caustics.py (exact sympy Christoffels and Riemann, DOP853 at rtol 1e-12; J, C, H accurate to ~1e-13) on the
collaboration fixture (start (0,-5,0.8,0.6), +x, v 0.2, R 5) and evaluates, on uniform grids h = 0.1, 0.05, 0.025:
  * the centred-difference Raychaudhuri residual  dtheta/dl + theta^2/2 + sigma^2 - omega^2 + R_kk  (theta = tr C J^-1);
  * the Jacobi residual  |(J_{i+1} - 2 J_i + J_{i-1})/h^2 - H J_i|, regular through caustics;
  * the relative Raychaudhuri residual excluding samples within m*h of a caustic root.
Run from this directory: python3 raychaudhuri_conditioning.py"""
import sys, io, contextlib, numpy as np
buf = io.StringIO(); g = {}
with contextlib.redirect_stdout(buf):
    sys.argv = ["natario_caustics.py"]
    try: exec(open("natario_caustics.py").read(), g)
    except SystemExit: pass
sol, g_fn, riemann = g['sol'], g['g_fn'], g['riemann']
def sample(l):
    s = sol.sol(l); p, k = s[0:4], s[4:8]; e = (s[8:12], s[12:16]); xi = (s[16:20], s[24:28]); V = (s[20:24], s[28:32])
    gm = np.array(g_fn(*p[1:4]))
    J = np.array([[e[a] @ gm @ xi[b] for b in range(2)] for a in range(2)])
    C = np.array([[e[a] @ gm @ V[b] for b in range(2)] for a in range(2)])
    Rl = np.einsum("am,mbcd->abcd", gm, riemann(p))
    H = np.array([[np.einsum("a,abcd,b,c,d->", e[i], Rl, k, k, e[j]) for j in range(2)] for i in range(2)])
    return J, C, H
roots = (6.9337348284, 7.1284157286)
for h in (0.1, 0.05, 0.025):
    lam = np.arange(0.0, 16.0 + 1e-12, h)
    S = [sample(l) for l in lam]
    theta, sig2, om2, rkk, Js, Hs = [], [], [], [], [], []
    for J, C, H in S:
        B = C @ np.linalg.inv(J)
        theta.append(np.trace(B)); sig2.append(0.5*(B[0,0]-B[1,1])**2 + 0.5*(B[0,1]+B[1,0])**2)
        om2.append(2*(0.5*(B[0,1]-B[1,0]))**2); rkk.append(-np.trace(H)); Js.append(J); Hs.append(H)
    rR = []; rJ = []; dist = []
    for i in range(1, len(lam)-1):
        rR.append(abs((theta[i+1]-theta[i-1])/(2*h) + 0.5*theta[i]**2 + sig2[i] - om2[i] + rkk[i]))
        rJ.append(np.abs((Js[i+1]-2*Js[i]+Js[i-1])/h**2 - Hs[i] @ Js[i]).max())
        dist.append(min(abs(lam[i]-r) for r in roots))
    rR, rJ, dist = map(np.array, (rR, rJ, dist))
    far = dist > 0.5
    print(f"h={h:5}: max Raychaudhuri residual {rR.max():.2e} "
          f"(nearest sample to a root {dist[rR.argmax()]:.3f});"
          f" away from roots (>0.5) {rR[far].max():.2e};  max Jacobi residual |J''-HJ| {rJ.max():.2e}")
print("relative residual (residual / max(|theta'|, theta^2/2, sigma^2, omega^2, |Rkk|)),"
      " excluding samples within m*h of a root:")
for h in (0.1, 0.05, 0.025):
    lam = np.arange(0.0, 16.0 + 1e-12, h)
    S = [sample(l) for l in lam]
    th=[]; s2=[]; o2=[]; rk=[]
    for J, C, H in S:
        B = C @ np.linalg.inv(J); th.append(np.trace(B)); s2.append(0.5*(B[0,0]-B[1,1])**2+0.5*(B[0,1]+B[1,0])**2)
        o2.append(2*(0.5*(B[0,1]-B[1,0]))**2); rk.append(-np.trace(H))
    out=[]
    for m in (2, 5, 10):
        rel=[]
        for i in range(1,len(lam)-1):
            d=min(abs(lam[i]-r) for r in roots)
            if d < m*h: continue
            td=(th[i+1]-th[i-1])/(2*h); res=abs(td+0.5*th[i]**2+s2[i]-o2[i]+rk[i])
            rel.append(res/max(abs(td),0.5*th[i]**2,s2[i],o2[i],abs(rk[i])))
        out.append(f"d>{m}h: {max(rel):.2e}")
    print(f"  h={h:5}: " + "   ".join(out))
