#!/usr/bin/env python3
"""EDGEPRINT-914: own sums and counts for the literature page. --selftest, --mutants. Own code; mpmath only."""
import sys, os, csv
from math import sqrt, acos, degrees, log, pi
import mpmath as mp
mp.mp.dps = 60
HERE = os.path.dirname(os.path.abspath(__file__))
C = 299792458.0; PC = 3.0856775814913673e16; MPC = 1e6*PC; AU = 1.495978707e11; GN = 6.6743e-11; MSUN = 1.98841e30
HBARC_EVM = 1.973269804e-7
# the hint paper's own best fit; OR with three light neutrinos
H0 = 68.3e3/MPC; OM, OR = 0.300, 9.0e-5; OL = 1-OM-OR
ELL = 10.607e-6
HINT, DH = 0.9920, 0.0025
MUT = None
def m(tag, good, bad): return bad if MUT == tag else good

def share(ratio): return 1/ratio - 1                         # 1/G adds: 1/G_sky = 1/G_lab (1+eps)
def hub(z): return H0*sqrt(OM*(1+z)**3 + OR*(1+z)**4 + OL)

def gamma_from_tensors(a2):
    """Light against slow things from the exchange T.T' - x T T': x=1/2 no weight, x=1/3 with weight; a2 = strength."""
    x0, x1 = 0.5, m('p3', 1/3, 0.5)
    # slow source, slow probe: T00 only; slow source, light probe: traceless, T00' and Tzz' (probe energy 1)
    slow = (1-x0) + a2*(1-x1)
    light = (1-0*x0) + a2*(1-0*x1)
    # with a2=0: slow 1/2, light 1 -> ratio 2 = (1+gamma)
    return light/slow - 1

def g_of_p(p, lL, lR, MLR):                                   # one plane, unlike bulks, both sides held; MLR = MR^3/ML^3
    f = lambda q: mp.besselk(1, q)/mp.besselk(2, q)
    return 1/(p*(f(p*lL) + MLR*f(p*lR)))

def grow(ratio):                                              # delta ~ a^n in a sky of dust, ratio = G_clump / G_sky
    return (-1 + sqrt(1 + 24*ratio))/4

def p1():
    e = share(m('p1', HINT, 1.0080)); n = 1/e
    lo, hi = 1/share(HINT-DH), 1/share(HINT+DH)
    # built up again: two places with 1/G = 1 and 1/n
    back = 1/(1 + 1/n)
    return abs(e-0.00806) < 2e-5 and abs(n-124) < 0.5 and 94 < lo < 95.5 and 180 < hi < 183 and abs(back
        -HINT) < 1e-12, (e, n, lo, hi)
def p2():
    th = degrees(acos(sqrt(m('p2', HINT, HINT**6))))
    lo, hi = degrees(acos(sqrt(HINT+DH))), degrees(acos(sqrt(HINT-DH)))
    return abs(th-5.13) < 0.01 and th < 15 and 4.2 < lo < 4.3 and 5.8 < hi < 5.9, (th, lo, hi)
def p3():
    a2 = share(HINT)*3/4                                       # lab pull seen plain: G_sky (1 + 4 a2/3)
    g = gamma_from_tensors(a2) - 1
    printed = (3+2*a2)/(3+4*a2) - 1                            # 2101.08791, eq 57, near by
    err = (2.1e-5 - g)/2.3e-5
    return abs(g-printed) < 1e-12 and abs(g+0.0040) < 5e-5 and 174 < err < 177, (g, printed, err)
def p4():
    lim95 = 2.1e-5 - m('p4', 1.96, 0.5)*2.3e-5; a2 = -3*lim95/2/(1+2*lim95); a = sqrt(a2) if a2 > 0 else 0
    one = 2.1e-5 - 2.3e-5; a1 = sqrt(-3*one/2)
    return abs(a-6.0e-3) < 1e-4 and abs(a1-1.7e-3) < 5e-5 and 160 < share(HINT)/(4*a2/3) < 175, (a, a1,
        share(HINT)/(4*a2/3) if a2 else 0)
def p5():
    lam = sqrt(share(HINT))*3.43e13*1e3*m('p5', 1, 1e3)
    return abs(lam/PC-0.0998) < 0.001 and 2.0e4 < lam/AU < 2.1e4, (lam/PC, lam/AU)
def p6():
    rS = 2*GN*5.9722e24/C**2; a = 3.844e8
    mm = 4/(3*pi)*1e-11*sqrt(rS/a**m('p6', 3, 2)); ev = mm*HBARC_EVM; full = 1/mm/MPC
    two = 1e20*1e3/MPC*share(HINT)**0.75
    return 0.9e-32 < ev < 1.2e-32 and 550 < full < 660 and 4.4 < full*share(HINT) < 5.4 and 0.07 < two < 0.1, (ev,
        full, full*share(HINT), two)
def p7():
    h1 = C/hub(m('p7', 1090, 10))/MPC; now = 1/0.01            # largest clumps that the fit reads: k = 0.01 per Mpc
    return 0.19 < h1 < 0.22 and 450 < now/h1 < 530, (h1, now/h1, C/H0/MPC)
def p8():
    com = lambda z: C*(1+z)/hub(z)/MPC
    a, b = com(1090), com(OM/OR-1)
    return 210 < a < 235 and 95 < b < 115 and com(m('p8', 1e6, 0)) < 1, (a, b, com(1e6))
def p9():
    zb = lambda s: ELL/s                                       # plane at depth-mark zb in the bent bulk, sky's size s
    # own ruler: s = ELL/zb
    held = lambda s: mp.quad(lambda z: (ELL/z)**3, [zb(s), 10*zb(s), 1e3*zb(s), 1e6*zb(s)])/(s**2)
    keep = held(1)/held(0.01)
    zed = 150*MPC
    beyond = lambda s: (ELL**3/(2*zed**2))/(s**m('p9', 2, 0))/(ELL/2)
    grow_ = beyond(1/1091)/beyond(1.0)
    depth = lambda s: ELL*log(zed*s/ELL)
    return abs(keep-1) < 1e-6 and abs(grow_-1091**2) < 1 and 67 < depth(1)/ELL < 69 and 6.9e-4 < depth(1) < 7.5e-4 and \
        abs((depth(1)-depth(1/1091))/ELL-log(1091)) < 1e-9, (float(keep), grow_, depth(1)/ELL, depth(1))
def p10():
    lL, lR, e = mp.mpf(1), mp.mpf(10)**9, share(HINT); MLR = e*lL/lR*m('p10', 1, 10)
    near, far = g_of_p(mp.mpf(10)**-4, lL, lR, MLR), g_of_p(mp.mpf(10)**-13, lL, lR, MLR)
    q = (far*mp.mpf(10)**-26)/(near*mp.mpf(10)**-8)
    # the sky's law on such a plane: sum M^3 sqrt(1/l^2+H^2) - sum M^3/l = rho/6
    def sky(H): s = lambda l: mp.sqrt(1/l**2+H**2)-1/l; return (H**2*lL/2)/(s(lL)+MLR*s(lR))
    late, early = sky(mp.mpf(10)**-13), sky(mp.mpf(10)**-5)
    need = e*ELL/(100*MPC)
    return abs(q-HINT) < 1e-4 and abs(late-HINT) < 1e-4 and abs(early-1) < 1e-5 and 2e-32 < need < 4e-32, (float(q),
        float(late), float(early), need)
def p11():
    l, r = 1e3, 1e59; mev = sqrt((1/l)*(2/r)*m('p11', 1, 1e4))
    L = 150*MPC; need = 1/(ELL*(1/L)**2)*1.0                   # own-gravity length needed for reach L at spacing l
    return 1e-31 < mev < 2e-31 and 1e54 < need < 1e55, (mev, need)
def p12():
    g = 2e-10; s = 0.13; slope = 0.002*g/(m('p12', s, s**6)*C**2)*(C/H0)
    return 0.003 < slope < 0.007, (slope,)
def p13():
    n = grow(m('p13', 1/HINT, HINT)); og = 1-1/HINT
    return abs(n-(1-3*og/5)) < 2e-5 and abs(1091**(n-1)-1.035) < 0.002 and abs(grow(1)-1) < 1e-12, (n, 1091**(n-1))
def p14():
    d = (m('p14', 1.011, 1.11)-HINT)/0.018
    return 1.0 < d < 1.1, (d,)
def p15():
    Ol = 0.0103; f = lambda rho: (sqrt(rho+Ol)-sqrt(Ol))**2/rho
    now = f(1+2*sqrt(Ol)); then = f((hub(1090)/H0)**2)*m('p15', 1, 0.99)
    return abs(now-0.831) < 0.002 and 5e-6 < 1-then < 2e-5, (now, 1-then)
def p16():
    fr = OR*1091/(OM+OR*1091); x = (1-HINT)/fr*m('p16', 1, 3)
    return 0.03 < x < 0.035 and x < 0.060, (fr, x)
def p17():
    r = ((1/HINT-1)/(1/HINT+1))**m('p17', 2, 1)
    return abs(r-1.61e-5) < 2e-7, (r,)
def p18():
    d = 1-HINT**m('p18', 0.5, 2)
    return abs(d-0.0040) < 1e-4, (d,)
def p19():
    # weight at the other place counts too: G_sky (1+x) with x = its weight over ours
    x = share(HINT)*m('p19', 1, 0.1); return abs(HINT*(1+x)-1) < 1e-12, (x,)
def p21():
    # a neighbour R times as strong whose wave joins ours far off; and the bulk's own weight, fading as size^-7 in 8
    # directions
    two = 1/(1+1/m('p21', 2.0, 200.0)); ratio = (3.7e8/1090)**3; th = degrees(acos(sqrt(two)))
    return abs(two-2/3) < 1e-12 and 35 < th < 35.5 and 3e16 < ratio < 5e16, (two, th, ratio)
def p20():
    rows = list(csv.DictReader(open(os.path.join(HERE, "..", 'EDGEPRINT-914.tsv')), delimiter='\t'))
    n = len(rows); rd = sum(r['label'] == 'READ' for r in rows); ex = sum(r['label'] == 'extract' for r in rows)
    y26 = sum(r['date'].startswith('2026') for r in rows); ids = len({r['id'] for r in rows})
    want = (62, 54, 8, 20)
    got = (n, rd, ex, y26) if MUT != 'p20' else (n+1, rd, ex, y26)
    return got == want and rd+ex == n and ids == n, got
CH = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15, p16, p17, p18, p19, p20, p21]
def main():
    global MUT
    if '--mutants' in sys.argv:
        k = 0
        for f in CH:
            MUT = f.__name__
            try: ok = f()[0]
            except Exception: ok = False
            k += (not ok); print(f.__name__, 'caught' if not ok else 'MISSED')
        print(k, 'of', len(CH), 'caught'); sys.exit(k != len(CH))
    good = 0
    for f in CH:
        ok, v = f(); good += bool(ok); print(f.__name__, 'ok ' if ok else 'BAD', ' '.join('%.6g' % float(x) for x in v))
    print(good, 'of', len(CH), 'ok'); sys.exit(good != len(CH))
if __name__ == '__main__': main()
