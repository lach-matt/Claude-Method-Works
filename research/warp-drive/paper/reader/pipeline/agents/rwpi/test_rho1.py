"""R-WP-I: is "rho_1 >= 3 fails check (ii)" a floor of lem:appc-analytic (ii) as stated (a rectangle containing H,
lem:appc-newton's Re R > 3/2), or an artefact of the H cover of side 0.08?  Element (2,1) of row 1DA, box as s5own.
FLOAT parts are labelled; the analytic_checks calls are WP-I's own (ball arithmetic)."""
import sys, os, math, cmath, time
import numpy as np
CODE = sys.argv[1]
sys.path.insert(0, CODE)
import s5own, s5layout, cert
from flint import arb, acb, fmpq
from fractions import Fraction as Fr

s5layout.use_row('1DA')
L = s5layout.layout()
i, j = 1, 0
box = s5layout.box_B(i, j)
mx, hx = L['xi'][i]; mv, hv = L['v'][j]
tc, th, sc, sh = (Fr(q) for q in box)
print('element (2,1): xi box', mx, hx, 'v box', mv, hv, 'sub', tc, th, sc, sh, flush=True)
A = lambda q: arb(fmpq(q.numerator, q.denominator))
bx = (A(mx) + A(hx) * A(tc), A(hx) * A(th), A(mv) + A(hv) * A(sc), A(hv) * A(sh))


def rect(rho, n=24):
    """the rectangle analytic_checks forms (lines 522-539 of cert.py, ball arithmetic)"""
    mx_a, hx_a, mv_a, hv_a = bx
    a_ch = arb(fmpq(1, 500))
    Ks = []
    for tb in cert.filled_boxes(rho[0], n):
        xi = mx_a + hx_a * tb
        u = -1 + a_ch * xi.sinh()
        Ks.append(-2 * u + ((u + 1) / (u - 1)).log())
    Vs = [mv_a + hv_a * sb for sb in cert.filled_boxes(rho[1], n)]
    return (min(float(k.real.lower()) for k in Ks) + min(float(w.real.lower()) for w in Vs),
            max(float(k.real.upper()) for k in Ks) + max(float(w.real.upper()) for w in Vs),
            min(float(k.imag.lower()) for k in Ks) + min(float(w.imag.lower()) for w in Vs),
            max(float(k.imag.upper()) for k in Ks) + max(float(w.imag.upper()) for w in Vs))


def root(h):
    """FLOAT: R with 2R + log((R-1)/(R+1)) = h, Re R > 1 branch (Newton as in cert._krawczyk's start)"""
    r = h / 2 + 0.6
    for _ in range(100):
        g = 2 * r + np.log((r - 1) / (r + 1))
        r = r - (g - h) / (2 * r * r / (r * r - 1))
    return r


def image_min(rho, m=1500):
    """FLOAT: least Re R over H(tau1, tau2), tau on the boundary ellipses (Re R is harmonic in each tau, so its least
    value over the filled polyellipse is taken on the distinguished boundary)"""
    th_ = np.linspace(0, 2 * np.pi, m, endpoint=False)
    w1 = rho[0] * np.exp(1j * th_); t1 = (w1 + 1 / w1) / 2
    w2 = rho[1] * np.exp(1j * th_); t2 = (w2 + 1 / w2) / 2
    xi = float(mx) + float(hx) * (float(tc) + float(th) * t1)
    u = -1 + np.sinh(xi) / 500
    K = -2 * u + np.log((u + 1) / (u - 1))
    V = float(mv) + float(hv) * (float(sc) + float(sh) * t2)
    best = 1e9; arg = None
    for k in range(m):
        R = root(K[k] + V)
        q = np.argmin(R.real)
        if R.real[q] < best:
            best = R.real[q]; arg = (K[k] + V[q], t1[k], t2[q])
    return best, arg


def rect_min(rc, m=400):
    """FLOAT: least Re R over the rectangle rc (grid m x m, edges included)"""
    xr = np.linspace(rc[0], rc[1], m); xi_ = np.linspace(rc[2], rc[3], m)
    Hg = xr[:, None] + 1j * xi_[None, :]
    R = root(Hg)
    q = np.unravel_index(np.argmin(R.real), R.shape)
    return R.real[q], Hg[q]


for rho, nH in [((2.6, 1.65, 1.38), 0.08), ((2.8, 1.65, 1.38), 0.08), ((3.0, 1.65, 1.38), 0.08), ((3.0, 1.65, 1.38), 0.02),
                ((3.0, 1.5, 1.38), 0.08)]:
    t0 = time.process_time()
    rc = rect(rho)
    rm, hm = rect_min(rc)
    im, ia = image_min(rho)
    try:
        rmin, cnt, Hr = cert.analytic_checks(bx, rho, n=24, nH=nH)
        res = 'PASS r_s %.4f (%d H-rectangles)' % (rmin, cnt)
    except Exception as ex:
        res = 'FAIL %s: %s' % (type(ex).__name__, ex)
    print('rho %s nH %g: rectangle Re H [%.3f, %.3f], Im H [%.3f, %.3f]; FLOAT least Re R on the rectangle %.4f at H = %s;'
          ' FLOAT least Re R on the image of H %.4f at H = %s; analytic_checks: %s; cpu %.1f s' % (
              rho, nH, rc[0], rc[1], rc[2], rc[3], rm, np.round(hm, 3), im, np.round(ia[0], 3), res, time.process_time() - t0),
          flush=True)

# largest rho_1 at rho_2 = 1.65 for which each least Re R stays above 3/2 (FLOAT, bisection)
for name, fn in [('rectangle', lambda r1: rect_min(rect((r1, 1.65, 1.38)), 200)[0]), ('image', lambda r1: image_min((r1, 1.65, 1.38), 600)[0])]:
    lo, hi = 2.0, 4.0
    for _ in range(14):
        mid = (lo + hi) / 2
        if fn(mid) > 1.5:
            lo = mid
        else:
            hi = mid
    print('FLOAT: at rho_2 = 1.65 the least Re R over the %s stays above 3/2 up to rho_1 = %.3f' % (name, lo), flush=True)
