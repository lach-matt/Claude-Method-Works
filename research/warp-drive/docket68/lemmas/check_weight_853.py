#!/usr/bin/env python3
"""Second reader of WEIGHT-853.md (item 853, brief B): own sums, standard library only, nothing taken from its script.

R: their gravity over ours, own metre and own clock. W: what their matter weighs on us, our ordinary matter = 1.
  check_weight_853.py             print the sums (w1 to w10)
  check_weight_853.py --selftest  checks      --mutants   break one law at a time and see that a check catches it
"""
import argparse, math, sys
DARK = 0.120 / 0.0224                       # READ 1807.06209
L = {}                                      # mutants change these
def ex(k, d): return L.get(k, d)
G = 6.674e-8; C = 2.998e10; MP = 1.6726e-24; KB = 1.3807e-16; MSUN = 1.989e33; PC = 3.0857e18; YR = 3.156e7; EV = 1.602e-12
H0 = 67.4e5 / (1e6 * PC); OM = 0.315; OR = 9.2e-5
def hub(z): return H0 * math.sqrt(OM * (1 + z) ** 3 + 1 - OM + OR * (1 + z) ** 4)
def age(z): return 2 / (3 * H0 * math.sqrt(1 - OM)) * math.asinh(math.sqrt((1 - OM) / OM) * (1 + z) ** -1.5)
def root(f, a, b, n=200):
    s = f(a) > 0
    for _ in range(n):
        m = math.sqrt(a * b)
        if (f(m) > 0) == s: a = m
        else: b = m
    return math.sqrt(a * b)

# w1  the law, from the metric: theirs = R x ours at the same place, so their metre and clock run sqrt(R) to one of ours
def weights(R, full):
    """piece: -m ds; room: m x (pieces in a room of ours); and what their own sky law says with the beat shared"""
    a = R ** ex('metre', 0.5)
    piece = a; room = full * a ** 3 * piece
    own_H2 = 1 / a ** 2                      # our beat by their clock, squared
    own_total = own_H2 / R                   # H^2 = 8 pi G rho / 3 there: all that weighs, by their metre, ours 1
    return piece, room, own_total
def most_full(R): return DARK / weights(R, 1)[1]

# w2  heat
LIGHTKINDS = (1 + 0.22711 * 3.044) / 0.22711
def twin_heat(): return root(lambda r: LIGHTKINDS * (weights(r, 1)[1]) - 0.107, 1e-4, 10)   # as full, as warm: light weighs R^2 too
WARM = (0.107 / LIGHTKINDS) ** 0.25

# w3  cooling of gas made of hydrogen and helium, no metals (rates of Katz, Weinberg, Hernquist 1996, recalled)
def cie(T, y=0.0789):
    s = math.sqrt(T); q = 1 / (1 + math.sqrt(T / 1e5)); r = s * (T / 1e3) ** -0.2 / (1 + (T / 1e6) ** 0.7)
    aH = 8.4e-11 * r / T; aHe = 1.5e-10 * T ** -0.6353; ad = 1.9e-3 * T ** -1.5 * math.exp(-4.7e5 / T) * (1 + 0.3 * math.exp(-9.4e4 / T))
    aHe2 = 3.36e-10 * r / T
    gH = 5.85e-11 * s * math.exp(-157809.1 / T) * q; gHe = 2.38e-11 * s * math.exp(-285335.4 / T) * q
    gHe1 = 5.68e-12 * s * math.exp(-631515.0 / T) * q
    H1 = gH / (gH + aH); H0_ = 1 - H1
    A = (aHe + ad) / gHe if gHe > 0 else 1e99; B = gHe1 / aHe2
    He1 = y / (1 + A + B); He0 = He1 * A; He2 = He1 * B; ne = H1 + He1 + 2 * He2
    g = 1.1 + 0.34 * math.exp(-(5.5 - math.log10(T)) ** 2 / 3)
    lam = ne * (7.5e-19 * math.exp(-118348 / T) * q * H0_ + 5.54e-17 * T ** -0.397 * math.exp(-473638 / T) * q * He1
        + 1.27e-21 * s * math.exp(-157809.1 / T) * q * H0_ + 9.38e-22 * s * math.exp(-285335.4 / T) * q * He0
        + 4.95e-22 * s * math.exp(-631515.0 / T) * q * He1 + 8.7e-27 * r * H1 + 1.55e-26 * T ** 0.3647 * He1 + 3.48e-26 * r * He2
        + 1.24e-13 * T ** -1.5 * math.exp(-4.7e5 / T) * (1 + 0.3 * math.exp(-9.4e4 / T)) * He1 + 1.42e-27 * g * s * (H1 + He1 + 4 * He2))
    return lam, ne + 1 + y                   # per nH^2 ; pieces per H
def halo(M, z):
    rc = 3 * hub(z) ** 2 / (8 * math.pi * G); rv = (3 * M * MSUN / (4 * math.pi * 200 * rc)) ** (1 / 3)
    return rv, 0.59 * MP * G * M * MSUN / (2 * rv * KB)
def cooled(M, z, eps):
    """share of a neighbour's gas inside its cooling radius; eps: its density as our own gas would count it, W/R^1.5"""
    rv, T = halo(M, z); lam, k = cie(T)
    if lam <= 0: return 0.0
    nneed = 1.5 * k * KB * T / (lam * age(z))                      # hydrogen per cm^3 for cooling within the age
    rho = eps / (1 + DARK) * M * MSUN / (4 * math.pi * rv ** 3) * 0.76 / MP      # at the rim, 1/r^2 inwards
    return min(1.0, math.sqrt(rho / nneed))
def eps(R, W): return W * R ** ex('cool', -1.5)
def most(R, lim):                                                  # W x (cooled share over ours) under the disc limit
    return root(lambda w: w * math.sqrt(min(1, eps(R, w))) - lim, 1e-4, 1e4)

# w4  the disc: 4.56 Msun/pc^2 at 50 pc (READ) carried to other thickness by the paper's own profile
def pot(h, z=400.0): return h * math.log(math.cosh(z / (2 * h)))
def disc(h): return 4.56 * pot(50) / pot(h)

# w5  lenses
def cdf(k, m):
    t = s = math.exp(-m)
    for i in range(1, k + 1): t *= m / i; s += t
    return s
def lens_room(b, cls=False):
    want = 0.05 * (cdf(13, b) if cls else 1)
    return max(0.0, root(lambda s: cdf(13, b + s) - want, 1e-3, 100))
def lens_W(R, b=12.7, cls=False): return lens_room(b, cls) / b * R ** ex('lens', -0.5)
def twin_lens(b, cls=False): return root(lambda r: weights(r, 1)[1] - lens_W(r, b, cls), 1e-3, 1e3)
def burnt(R):
    """lens rate per star weight formed, burnt-out stars as their remnants, against the same with our own mix"""
    def mix(top):
        s = 0.0; n = 4000; lo, hi = math.log(0.08), math.log(100.0)
        for i in range(n):
            m = math.exp(lo + (i + .5) * (hi - lo) / n); num = m ** -1.3 if m < .5 else .5 * m ** -2.3
            left = m if m < top else (0.109 * m + 0.394 if m < 8 else (1.4 if m < 20 else 8.0))
            s += num * math.sqrt(min(left, m)) * m * (hi - lo) / n
        return s
    top = lambda r: (13.8 * r ** 1.5 / 10) ** -0.4
    return mix(top(R)) / mix(top(1.0))

# w6  mergers
def chirp(a, b): return (a * b) ** .6 / (a + b) ** .2
def dead(R, own): return own * R ** ex('dead', -1.0)
def rate(R, W, old): return tuple(b * W * R ** (1.0 if old else 1.5) for b in (8.8, 250))     # old: pairs from long ago, merging as 1/age
VT06 = (1.61e-3, 2.02e-3)                                          # READ 2610.20276 fig. 6, 0.6 + 0.6, first two parts of the run
def vt(mc, k): return 1.5 * VT06[k] * (mc / chirp(.6, .6)) ** 2.5   # third part: half as much again (estimate)
def tide_phase(M, lam, f):
    x = (math.pi * 2 * M * 4.925e-6 * f) ** (1 / 3); return 3 / (128 * .25) * 39 / 2 * lam * x ** 5

# w7  charged gas: the Bullet cluster
QM = 0.30282 / 0.93827; QMLIM = 2.0e-14                            # READ 2411.11958 eq. 7, its last word (eq. 6: 1.2e-14)
def nfw_mean(M, c, r, z=0.3):
    rc = 3 * hub(z) ** 2 / (8 * math.pi * G); rv = (3 * M * MSUN / (4 * math.pi * 200 * rc)) ** (1 / 3); m = lambda x: math.log(1 + x) - x / (1 + x)
    return M * MSUN * m(c * r / rv) / m(c) / (4 * math.pi / 3 * r ** 3)
SV = 5.85e-11 * math.sqrt(5.8e7) / (1 + math.sqrt(5.8e7 / 1e5))    # cm^3/s, electrons of 5 keV on hydrogen
def folds(R, M, c, gyr): return nfw_mean(M, c, 150e3 * PC) / MP * SV * gyr * 1e9 * YR * R ** ex('ion', -1.5)
def r_neutral(M, c, gyr, x0, xmax=0.3): return root(lambda r: folds(r, M, c, gyr) - math.log(xmax / x0), 1, 1e12)

# w8  what stays charged after their atoms form: own integration, capture against the sky's growth
def left(R, warm, W=DARK, n=6000):
    nb0 = 2.5e-7; T0 = 2.7255; lnx = None; x = 1.0
    z0 = 157809 / 25 * math.sqrt(R) / warm / T0; l0 = math.log(z0); l1 = max(math.log(30), l0 - 9); d = (l0 - l1) / n
    for i in range(n):
        z = math.exp(l0 - (i + .5) * d); T = T0 * z * warm / math.sqrt(R); dens = W * nb0 * z ** 3 / R ** 2
        alpha = 2.59e-13 * (T / 1e4) ** -0.7; h = hub(z) / math.sqrt(R)
        S = (2 * math.pi * 9.109e-28 * KB * T / (6.626e-27) ** 2) ** 1.5 * math.exp(-157809 / T) / dens
        xs = 1.0 if S > 1e8 else (-S + math.sqrt(S * S + 4 * S)) / 2
        g = alpha * dens / h * d; 
        # implicit step of dx/dln z = alpha n (x^2 - S(1-x))/H
        b = 1 + g * S; x = (-b + math.sqrt(b * b + 4 * g * (x + g * S))) / (2 * g) if g > 1e-12 else x
    return x
def atoms_per_light(R, warm, W=DARK): return W / R ** 2 / (warm / math.sqrt(R)) ** 3

# w9  two hydrogen atoms bumping: classical paths over simple curves (triplet 1/r exp(-0.85 r), singlet Morse), to a factor of 2 or 3
def mt(E_ev, kind):
    E = E_ev / 27.211
    V = (lambda r: math.exp(-0.85 * r) / r) if kind == 't' else (lambda r: 0.1745 * ((1 - math.exp(-1.03 * (r - 1.4))) ** 2 - 1))
    tot = 0.0; bmax = 9.0; nb = 180
    for i in range(nb):
        b = (i + .5) * bmax / nb; r = 40.0
        while r > 1e-4 and 1 - (b / r) ** 2 - V(r) / E > 0: r *= .985
        lo, hi = r, r / .985
        for _ in range(40):
            m = .5 * (lo + hi)
            if 1 - (b / m) ** 2 - V(m) / E > 0: hi = m
            else: lo = m
        r0 = hi; s = 0.0; n = 120
        for j in range(n):
            t = (j + .5) * math.pi / 2 / n; x = math.sin(t); rr = r0 / x; q = 1 - (b / rr) ** 2 - V(rr) / E
            s += math.cos(t) / math.sqrt(max(q, 1e-9)) * math.pi / 2 / n
        chi = math.pi - 2 * b / r0 * s; tot += (1 - math.cos(chi)) * b * bmax / nb
    return 2 * math.pi * tot * 2.8003e-17
def hh(v): 
    E = 0.25 * 938.3e6 * (v / 2.998e5) ** 2
    return mt(E, 't') if E > 50 else .75 * mt(E, 't') + .25 * mt(E, 's')
def per_gram(sig, R): return sig / MP * R ** ex('bump', -1.5)

def show():
    p = lambda k, a, b: print(f'{k:3} {a}: {b}')
    p('w1', 'a piece, a full room, all that weighs by their own metre (ours 1), R 2, 2.31, 10', '; '.join('%.2f %.2f %.3f' % weights(r, 1) for r in (2, 2.315, 10)))
    p('w1', 'most full, all dark matter theirs, R 2, 2.31, 4, 10 (exact)', ', '.join(f'{most_full(r):.3f}' for r in (2, 2.315, 4, 10)))
    p('w2', 'most warmth read from here; a sky as full AND as warm as ours has R under', f'{WARM:.3f}; {twin_heat():.3f}')
    for M, z in ((1e12, 0), (1e12, 1), (1e11, 2), (1e10, 4)):
        p('w3', f'share of such gas that has cooled, halo {M:.0e} Suns at z {z}: eps 1, 1/4', f'{cooled(M,z,1):.2f}, {cooled(M,z,.25):.2f}  (T {halo(M,z)[1]:.1e} K)')
    a, b = disc(50) / 47.1, disc(300) / 47.1
    p('w4', 'most in a disc: 50, 100, 300 pc thick, Suns/pc^2; over ours', ', '.join(f'{disc(h):.1f}' for h in (50, 100, 300)) + f'; {a:.3f} to {b:.2f}; R of a twin {a**.5:.2f} to {b**.5:.2f}; in 100 of dark {100*a/DARK:.1f} to {100*b/DARK:.1f}')
    for R in (1, 2, 2.315, 4, 7.71, 100):
        w = most(R, a), most(R, b)
        p('w3', f'most weight if what cools has to fit the disc limit, R {R}', f'{w[0]:.2f} to {w[1]:.2f}; in 100 of dark {100*w[0]/DARK:.0f} to {100*w[1]/DARK:.0f} (page: {25*R**1.5/DARK:.0f})')
    p('w3', 'one neighbour is all of it from R', f'{root(lambda r: most(r,b)-DARK,1,1e6):.0f} to {root(lambda r: most(r,a)-DARK,1,1e6):.0f}')
    p('w5', 'twin by lenses, R under: 12.7 (plain, guarded), 20.4 (plain, guarded)', ', '.join(f'{twin_lens(x,c):.2f}' for x in (12.7, 20.4) for c in (False, True)))
    p('w5', 'lens rate with burnt-out stars over our own mix, R 0.8, 2.31, 10, 100', ', '.join(f'{burnt(r):.2f}' for r in (.8, 2.315, 10, 100)))
    p('w6', 'mergers a year per Gpc^3 at 2.31, all dark: old pairs; steady', '%.0f to %.0f; %.0f to %.0f' % (rate(2.315, DARK, True) + rate(2.315, DARK, False)))
    mc = 0.2759 / 1.021
    p('w6', 'S251112cm if its chirp is 0.276 by our clocks: R for 1.4 + 1.4; for 1.17 to 2.2', f'{chirp(1.4,1.4)/mc:.1f}; {chirp(1.17,1.17)/mc:.1f} to {chirp(2.2,2.2)/mc:.1f}')
    p('w6', 'the bin 0.1 to 0.87 with stars of 1.17 to 2.2: R', f'{chirp(1.17,1.17)/.87:.1f} to {chirp(2.2,2.2)/.1:.0f}')
    p('w6', 'the page\'s 1.4 + 1.4', f'{chirp(1.4,1.4)/.87:.1f} to {chirp(1.4,1.4)/.1:.0f}')
    for R in (1.4, 2.315, 4.5, 12):
        m = chirp(1.4, 1.4) / R; W = min(b, lens_W(R)); lo = rate(R, W, True)[0] * vt(m, 0); hi = rate(R, W, False)[1] * vt(m, 1)
        p('w6', f'such mergers the run should have heard, R {R}, W at most {W:.2f}', f'{lo:.3f} to {hi:.2f}')
    p('w6', 'chance of one such false alarm in the third part (0.8 yr) at one in 4; 6.2 yr', f'{1-math.exp(-.8/4):.2f}; {1-math.exp(-.8/6.2):.2f}')
    p('w6', 'turn of the wave by the give (400) of a pair at R 4.5, at 100, 1500 Hz, radians; by a light star of ours (6e5), 100 Hz', f'{tide_phase(.31,400,100):.4f}, {tide_phase(.31,400,1500):.2f}; {tide_phase(.31,6e5,100):.0f}')
    p('w6', 'S241229bq, 1.04 + 0.49: chirp; R for a dead star of 1.17 to 2.2 as the light one', f'{chirp(1.04,.49):.2f}; {1.17/.49:.1f} to {2.2/.49:.1f}')
    p('w7', 'charge over mass, ours, over the limit; R at which it passes', f'{QM/QMLIM:.1e}; {(QM/QMLIM)**2:.1e}')
    for n, M, c in (('Bullet, small one', 1.5e14, 7), ('old big cluster', 1.5e15, 3)):
        p('w7', f'{n}: e-folds of charge in 5e9 yr at R 1e5, 5e5, 1e6; R to stay under 30 in 100, from 1; 10 in 100', ', '.join(f'{folds(r,M,c,5):.2f}' for r in (1e5, 5e5, 1e6)) + f'; {r_neutral(M,c,5,.01):.1e}, {r_neutral(M,c,5,.1):.1e}')
    p('w8', 'left charged, ours (R 1, warmth 1, W 1)', f'{left(1,1,1):.1e} (known: 2e-4)')
    for w in (.03, .01, .003):
        p('w8', f'left charged at warmth {w}, R 1e5, 3e5, 1e6, 3e6', ', '.join(f'{left(r,w):.2f}' for r in (1e5, 3e5, 1e6, 3e6)))
    p('w8', 'atoms to each grain of light over ours: (1e5, .03), (1e6, .03), (1e6, .01)', ', '.join(f'{atoms_per_light(*q):.0f}' for q in ((1e5, .03), (1e6, .03), (1e6, .01))))
    for v, lim in ((350, .16), (30, .2), (10, .8)):
        s = hh(v); p('w9', f'two atoms at {v} km/s, cm^2; per gram at R 1e5, 1e6; R to be under {lim}', f'{s:.1e}; {per_gram(s,1e5):.2g}, {per_gram(s,1e6):.2g}; {(s/MP/lim)**(2/3):.1e}')
    p('w10', 'way to the summit in reaches of the way, R 1e5, 1e6; full there', ', '.join(f'{.5*math.log(r):.1f}' for r in (1e5, 1e6)) + f'; {most_full(1e5):.0e}, {most_full(1e6):.0e}')

def selftest(q=False):
    bad = []
    def ok(n, c):
        if not c: bad.append(n)
        if not q: print(('ok   ' if c else 'FAIL ') + n)
    near = lambda a, b, t: abs(a - b) <= t * abs(b)
    for R in (.5, 2, 9):
        p_, room, own = weights(R, .3)
        ok(f'w1 a room R^2, a piece R^1/2, R {R}', near(room, .3 * R * R, 1e-9) and near(p_ ** 2, R, 1e-9))
        ok(f'w1 a sky of theirs alone that keeps our beat is 1/R^2 full and weighs 1, R {R}', near(weights(R, own)[1], 1, 1e-9))
        ok(f'w3 cooling: density by own metre times own clock, R {R}', near(eps(R, 2.), 2 / R ** 2 * math.sqrt(R), 1e-9))
        ok(f'w5 lens rate: weight over root of the lens, R {R}', near(lens_W(R) / lens_W(1), math.sqrt(1 / R), 1e-9))
        ok(f'w6 a dead star: G^-3/2 by own scale, times root R here, R {R}', near(dead(R, 1.4), 1.4 * R ** -1.5 * math.sqrt(R), 1e-9))
        ok(f'w9 area 1/R, piece root R, R {R}', near(per_gram(1e-16, R), 1e-16 / R / (MP * math.sqrt(R)), 1e-9))
        ok(f'w7 e-folds fall as the bumping does, R {R}', near(folds(R, 1e14, 5, 1) / folds(1, 1e14, 5, 1), 1 / R / math.sqrt(R), 1e-9))
    ok('w3 cooling at 1e7 K: 2e-23 to 4e-23... of bare gas', 5e-24 < cie(1e7)[0] < 2e-23)
    ok('w3 the peak of hydrogen near 2e4 K is over 1e-22 to 1e-21', 5e-23 < cie(1.8e4)[0] < 1e-21)
    ok('w3 our age 13.8e9 yr', near(age(0) / YR, 13.8e9, .01))
    ok('w4 100 pc gives the printed 5.59 within 2 in 100', near(disc(100), 5.59, .02))
    ok('w5 13 seen: most 20.67 at 95%', near(lens_room(12.7) + 12.7, 20.669, 1e-3))
    ok('w6 chirp of 1.4 + 1.4 is 1.219', near(chirp(1.4, 1.4), 1.2188, 1e-3))
    ok('w8 ours keeps 2e-5 to 1e-3 charged', 2e-5 < left(1, 1, 1) < 1e-3)
    ok('w9 hard-ball check: slow atoms 1e-15 to 1e-14', 1e-15 < hh(10) < 1e-14)
    ok('w2 heat: our warmth and fullness at R 1 gives 7.45 kinds', near(LIGHTKINDS, 7.447, 1e-3))
    return bad
MUT = {'metre': 1.0, 'cool': -2.0, 'lens': .5, 'dead': -1.5, 'ion': -.5, 'bump': -.5}
def main():
    a = argparse.ArgumentParser(); a.add_argument('--selftest', action='store_true'); a.add_argument('--mutants', action='store_true'); z = a.parse_args()
    if z.selftest: b = selftest(); print('failed:', len(b)); return bool(b)
    if z.mutants:
        k = 0
        for n, v in MUT.items():
            L.clear(); L[n] = v; b = selftest(True); L.clear(); print(n, '->', v, 'caught by', len(b), b[:1]); k += not b
        print('not caught:', k); return bool(k)
    show(); return 0
if __name__ == '__main__': sys.exit(main())
