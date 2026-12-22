"""R-WP-Z: seedr.seed_tmk outward at the corners and edges of the chart (FLOAT reference: my own longdouble bisection
for R_s, independent of seedr and sources.seed).  R_s decreases in u and increases in v, and u(t) increases, so over a
box the true range is [R_s(u(t_hi), v(s_lo)), R_s(u(t_lo), v(s_hi))]; the enclosure must contain it.  Also: a box that
reaches u = -1 must refuse (assert), not return a number."""
import sys, os
import numpy as np
S_ = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
CODE = os.path.join(S_, 'rwpz', 'run', 'code')
sys.path.insert(0, CODE); sys.path.insert(0, os.path.join(CODE, 'eng'))
import seedr as SR, tmk as TK, cells as CL
TK.set_order(3)
sys.path.insert(0, os.path.join(S_, 'rwpz', 'mine'))
CH = CL.CHART
print('chart: xa %.6f h %.6f a %.4f v [%g, %g]; u(-1) = %.6f, u(1) = %.6f' % (CH.xa, CH.h, CH.a, CH.va, CH.vb,
      -1 + CH.a * np.sinh(CH.xa), -1 + CH.a * np.sinh(CH.xa + 2 * CH.h)))
def Rseed(u, v):
    u = np.asarray(u, np.longdouble); v = np.asarray(v, np.longdouble)
    H = v - 2 * u + np.log((u + 1) / (u - 1))
    lo = np.full(H.shape, 1 + np.longdouble(1e-15)); hi = np.full(H.shape, np.longdouble(80))
    for _ in range(200):
        mid = (lo + hi) / 2
        G = 2 * mid + np.log((mid - 1) / (mid + 1))
        lo = np.where(G < H, mid, lo); hi = np.where(G < H, hi, mid)
    return (lo + hi) / 2
uo = lambda t: -1 + CH.a * np.sinh(CH.xa + (np.longdouble(t) + 1) * CH.h)
vo = lambda s: (np.longdouble(s) * (CH.vb - CH.va) + CH.va + CH.vb) / 2
def enclose(tl, th, sl, sh):
    c = np.array([[0.5 * (tl + th), 0.5 * (sl + sh), -0.5]]); h = np.array([[0.5 * (th - tl), 0.5 * (sh - sl), 2.0 ** -10]])
    t, s, x = [TK.var(c[:, i], h[:, i], i) for i in range(3)]
    Ut = ((t + 1.0) * CH.h + CH.xa).sinh() * CH.a + (-1.0)
    Vt = (s * (CH.vb - CH.va) + (CH.va + CH.vb)) / 2.0
    R, info = SR.seed_tmk(Ut, Vt)
    return float(R.lower()[0]), float(R.upper()[0]), info
bad = 0; n = 0
for k in (1, 2, 3, 4, 6, 8, 12, 16, 20):
    w = 2.0 ** -k
    for (tc, sc) in ((1, -1), (1, 1), (-1, -1), (-1, 1), (0, 0)):   # corners of the chart (t = 1 is u = -1.1), and the centre
        tl, th = (1 - 2 * w, 1.0) if tc == 1 else ((-1.0, -1 + 2 * w) if tc == -1 else (-w, w))
        sl, sh = (1 - 2 * w, 1.0) if sc == 1 else ((-1.0, -1 + 2 * w) if sc == -1 else (-w, w))
        try:
            lo, hi, info = enclose(tl, th, sl, sh)
        except AssertionError as e:
            print('k=%2d t[%+.6f,%+.6f] s[%+.6f,%+.6f]  refused (%s)' % (k, tl, th, sl, sh, e)); continue
        tmin, tmax = Rseed(uo(th), vo(sl)), Rseed(uo(tl), vo(sh))
        ok = lo <= tmin and tmax <= hi
        # control: the box shifted by two widths in t must NOT hold this box's true range (the test can fail)
        n += 1; bad += not ok
        print('k=%2d t[%+.6f,%+.6f] s[%+.6f,%+.6f]  R_s in [%.12f, %.12f]  encl [%.12f, %.12f]  holds %s  slack lo %.1e hi %.1e res %.1e'
              % (k, tl, th, sl, sh, tmin, tmax, lo, hi, ok, float(tmin) - lo, hi - float(tmax), info['res']))
# control: a box whose range is wrong by a hair is caught by the same comparison
lo, hi, _ = enclose(1 - 2 * 2.0 ** -12, 1.0, -1.0, -1 + 2 * 2.0 ** -12)
tmin_shift = Rseed(uo(1 - 6 * 2.0 ** -12), vo(-1.0))     # R_s at a point outside the box (u lower): larger than the box's max
print('control: R_s outside the box (%.12f) lies above the enclosure (%.12f): %s' % (tmin_shift, hi, float(tmin_shift) > hi))
# fail-safe: a box reaching u = -1
tm1 = (0 - CH.xa) / CH.h - 1
for tl, th in ((tm1 - 2.0 ** -8, tm1 + 2.0 ** -8), (tm1 - 2.0 ** -20, tm1 - 2.0 ** -30)):
    try:
        r = enclose(tl, th, -0.5, -0.4); print('box t[%.9f, %.9f] (u up to %.3e): returned %s  <-- NOT fail-safe' % (tl, th, float(uo(th)), r[:2]))
    except AssertionError as e:
        print('box t[%.9f, %.9f] (u up to %.3e): refused (%s)' % (tl, th, float(uo(th)), e))
print('seed_tmk outward at the edges: %d of %d boxes hold the true range' % (n - bad, n))
