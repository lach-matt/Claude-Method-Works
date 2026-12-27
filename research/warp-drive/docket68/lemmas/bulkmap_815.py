#!/usr/bin/env python3
"""bulkmap_815.py -- the regions of the bulk in numbers, and where we sit (item 815).  Page: BULKMAP-815.md.

The bulk is 638's shape, at rest: every length of ours is 1/Omega as long there and every clock runs at 1/Omega,
Omega = 1 + |z|/l + (|w1| + |w2| + |w3|)/a.  z is the depth, w1..w3 lie along the three walls; both sides of each count.
s is a distance by a ruler straight out along one direction: s = l ln(1 + z/l), or a ln(1 + w/a).  Exact unless marked.
Read from the record: l at both ends; a = 1.53 to 6 l5 (BOUNCE-8D-727); r_h (the README's hole); the most heat the sky
allows the bulk (CHECK-805, C5, a READ limit).  Run: python3 bulkmap_815.py [--selftest | --mutants | --table]
"""
import math, sys
from fractions import Fraction as Fr
from itertools import product

HB, G, C, KB = 1.054571817e-34, 6.6743e-11, 299792458.0, 1.380649e-23
LP2 = HB * G / C**3
ELL = (0.667e-9, 10.607e-6)
RH = (8.5e-18, 2.1e-16)
TB = (9.5e-14, 7.3e-16)
HUB = 1.65e26                     # m, c over the last growth rate of a sky of dark energy only (recalled)
M = {}                            # mutants switch one thing each


def l5(l): return (LP2 * l) ** (1 / 3)
def walls(l): return 1.53 * l5(l), 6 * l5(l)
def gravity(om): return om ** (-M.get('gpow', 2))              # own strength of gravity at a plane there, over ours
def om_of(s, reach): return math.exp(s / reach)
def depth_for(g, reach): return reach * math.log(1 / g) / M.get('two', 2)
def share_axis(s, reach): return 1 - math.exp(-2 * s / reach)  # share of the full wave nearer than s, one direction
def share_all(om):
    """share of the full wave where the depth factor is under om, all four directions together (density S^3/(1+S)^6)"""
    x = 1 / om
    return 1 - x**2 * (10 - 20 * x + 15 * x**2 - M.get('last', 4) * x**3)
def l8(l, a): return (LP2 * M.get('room', 2) * l * a**3 / 15) ** (1 / 6)
def cross58(a): return a * (2 / 15) ** (1 / 3)                 # where eight and five directions agree
def face_fed(l, T): return l * math.log(HB * C / (M.get('pi', math.pi) * KB * l * T))
def face_dark(l): return l * math.log(2 * HUB / l)
def light_near_face(s, sf, l): return math.tanh(2 * (sf - s) / l)       # shared marks, d = sf - s over a warm face
def half_light(sf, l): return sf - l * math.log(M.get('hl', 3)) / 4               # by a ruler: light goes as tanh(2 d/l)
def places():
    out = {}
    for p in product((-1, 0, 1), repeat=M.get('dirs', 4)):
        n = sum(x != 0 for x in p); out[n] = out.get(n, 0) + 1
    return out
def rooms():
    n = {}
    for p in product((0, 1), repeat=4): n[sum(p)] = n.get(sum(p), 0) + 1
    return n


def pieces(ns=(1, 1, 1, 1)):
    """regions cut out by n1, n2, n3, n4 parallel sheets in the four hidden directions: a sheet or a gap in each"""
    return math.prod(2 * n + 1 for n in ns), math.prod(ns), math.prod(n + 1 for n in ns)
def kinds():
    """the 81 by (off our plane?, how many walls it is off): how many of each, and how many directions it has"""
    out = {}
    for p in product((-1, 0, 1), repeat=M.get('dirs', 4)):
        k = (int(p[0] != 0), sum(x != 0 for x in p[1:])); out[k] = out.get(k, 0) + 1
    return out
def own_bend(off, k, l, a):
    """a region's own inward bend, 1/m^2: the slope of Omega along the directions left open in it, squared"""
    h = 1e-6
    grad = ([(1 + h) - 1] if off else []) + [(1 + h) - 1] * k          # d Omega in reaches
    reach = ([l] if off else []) + [a] * k
    return sum((g / h / r) ** M.get('bend', 2) for g, r in zip(grad, reach))
def beat(om):
    """shared seconds light takes to cross a universe's own Planck length at depth factor om, over ours"""
    ln = 1 / om                                                       # own Planck length by own metre, from share of wave
    light = om ** (-M.get('lp', 1))                                    # own metres covered in one shared second
    return ln / light


def num_share(om, n=200000):
    """the same share by plain sums (Simpson), as a check of the closed form"""
    S = om - 1; h = S / n
    f = lambda s: s**3 / (1 + s)**6
    t = f(0) + f(S) + 4 * sum(f((2*i-1)*h) for i in range(1, n//2+1)) + 2 * sum(f(2*i*h) for i in range(1, n//2))
    return 20 * t * h / 3


def checks():
    out = []
    def ck(k, ok, say): out.append((k, bool(ok), say))
    ck('m1', all(abs(share_all(o) - num_share(o, 20000)) < 1e-6 for o in (1.2, 2**.5, 2, 5)),
       'share of the full wave where gravity is over a half, a quarter: %.3f, %.3f' % (share_all(2**.5), share_all(2)))
    ck('m2', all(abs(gravity(om_of(depth_for(g, 1), 1)) - g) < 1e-12 for g in (.5, .1, .01)),
       'gravity a half, a tenth, a hundredth at %.2f, %.2f, %.2f reaches' % tuple(depth_for(g, 1) for g in (.5, .1, .01)))
    ck('m3', all(abs(walls(l)[0] / l5(l) - 1.53) < 1e-9 for l in ELL) and 4.8e-27 < l8(ELL[0], walls(ELL[0])[0]) < 5.0e-27
       and 2.4e-25 < l8(ELL[1], walls(ELL[1])[1]) < 2.5e-25,
       'a %.1e to %.1e, %.1e to %.1e m; l8 %.1e to %.1e, %.1e to %.1e m' % (*walls(ELL[0]), *walls(ELL[1]),
        *(l8(ELL[0], a) for a in walls(ELL[0])), *(l8(ELL[1], a) for a in walls(ELL[1]))))
    sf = [face_fed(l, T) for l, T in zip(ELL, TB)]
    ck('m4', abs(sf[0] / ELL[0] - 43.9) < .15 and abs(sf[1] / ELL[1] - 39.1) < .15,
       'face at the most heat: %.1f, %.1f l down = %.1e, %.1e m' % (sf[0]/ELL[0], sf[1]/ELL[1], *sf))
    hl = [half_light(s, l) for s, l in zip(sf, ELL)]
    ck('m5', all(abs(light_near_face(h, s, l) - .5) < 1e-9 for h, s, l in zip(hl, sf, ELL)),
       'light half as fast by the shared clock %.3f l above that face (bulk at rest with heat)' % ((sf[0]-hl[0])/ELL[0]))
    fd = [face_dark(l) for l in ELL]
    ck('m6', abs(fd[0] - 5.5e-8) < 1e-9 and abs(fd[1] - 7.7e-4) < 1e-5, 'face with dark energy only: %.1e, %.1e m' % tuple(fd))
    ck('m7', places() == {0: 1, 1: 8, 2: 24, 3: 32, 4: 16} and rooms() == {0: 1, 1: 4, 2: 6, 3: 4, 4: 1},
       'places one to four steps off 8, 24, 32, 16; rooms round us 16 = 1 + 4 + 6 + 4 + 1')
    ck('m8', all(RH[i] / walls(ELL[i])[1] > 2e8 and RH[i] / ELL[i] < 2e-8 for i in (0, 1)),
       'the corridor over the walls reach %.0e to %.0e, %.0e to %.0e; over l %.0e, %.0e' % (RH[0]/walls(ELL[0])[1],
        RH[0]/walls(ELL[0])[0], RH[1]/walls(ELL[1])[1], RH[1]/walls(ELL[1])[0], RH[0]/ELL[0], RH[1]/ELL[1]))
    ck('m9', abs(float(1 - Fr(1, 4)) - share_axis(math.log(2), 1)) < 1e-12 and abs(share_axis(1, 1) - .8647) < 1e-4,
       'one direction alone: three quarters of the wave within z = l (0.69 l by ruler), 0.865 within one l by ruler')
    ck('m10', all(abs(beat(o) - 1) < 1e-12 for o in (1.1, 2, 50)),
       'light crosses each own Planck length in the same shared beat, at every depth and along every wall (814)')
    kd = kinds()
    ck('m11', sum(kd.values()) == 81 and len(kd) == 8 and kd[(0, 0)] == 1 and kd[(1, 0)] == 2 and kd[(0, 1)] == 6
       and kd[(1, 1)] == 12 and kd[(0, 2)] == 12 and kd[(1, 2)] == 24 and kd[(0, 3)] == 8 and kd[(1, 3)] == 16,
       '81 regions in 8 kinds: ' + ', '.join('%d of %d directions' % (n, 4 + a + b) for (a, b), n in sorted(kd.items(), key=lambda t: sum(t[0]))))
    l, a = ELL[0], walls(ELL[0])[0]
    ck('m12', all(abs(own_bend(o, k, l, a) / (o / l**2 + k / a**2) - 1) < 1e-5 for o in (0, 1) for k in range(4) if o or k),
       'own inward bend 1/l^2 if off our plane, and 1/a^2 more for each wall it is off; nought at our place')
    ck('m13', pieces() == (81, 1, 16) and pieces((2, 1, 1, 1)) == (135, 2, 24) and pieces((3, 3, 3, 3)) == (2401, 81, 256)
       and [math.comb(4, k) * 2**(4 - k) for k in range(5)] == [16, 32, 24, 8, 1] and 2**4 == 16,
       'one more plane 135 regions, 2 places; all eight neighbours 2,401 and 81; a closed box 16 + 32 + 24 + 8 + 1 = 81')
    lean = lambda n: (sum(math.comb(n, k) for k in range(5)), math.comb(n - 1, 4), math.comb(n, 4))
    ck('m14', lean(4) == (16, 0, 1) and lean(5) == (31, 1, 5), 'leaning sheets: five are the fewest that shut a room: 31 rooms, 1 shut, 5 places')
    return out


MUT = {'gpow': 3, 'two': 1, 'last': 5, 'room': 4, 'pi': 1.0, 'hl': 2, 'dirs': 3, 'bend': 1, 'lp': 2}


def table():
    for i, l in enumerate(ELL):
        a0, a1 = walls(l)
        print('l = %.3g m' % l)
        for n, v in [('l_P', LP2**.5), ('l8 low', l8(l, a0)), ('l8 high', l8(l, a1)), ('a low', a0), ('a high', a1),
                     ('8/5 border low', cross58(a0)), ('8/5 border high', cross58(a1)), ('hole r_h', RH[i]),
                     ('plane beside, at most 2 r_h', 2*RH[i]), ('half gravity, depth', depth_for(.5, l)),
                     ('half gravity, wall low', depth_for(.5, a0)), ('half gravity, wall high', depth_for(.5, a1)),
                     ('l', l), ('1 % gravity', depth_for(.01, l)), ('10 l', 10*l), ('half light', half_light(face_fed(l, TB[i]), l)),
                     ('face, most heat', face_fed(l, TB[i])), ('face, dark energy only', face_dark(l))]:
            print('  %-28s %.2e m   %9.3g l' % (n, v, v / l))
    for o in (2**.5, 2, 10**.5, 10):
        print('  gravity over %.3g : %.4f of the full wave' % (gravity(o), share_all(o)))


def main(a):
    if '--table' in a: return table() or 0
    if '--mutants' in a:
        n = 0
        for k, v in MUT.items():
            M.clear(); M[k] = v
            try: bad = [c for c, ok, _ in checks() if not ok]
            except Exception as e: bad = [type(e).__name__]
            n += bool(bad); print('mutant', k, 'caught by' if bad else 'NOT CAUGHT', bad)
        M.clear(); print('%d of %d mutants caught' % (n, len(MUT))); return n != len(MUT)
    r = checks()
    for k, ok, s in r: print(k, 'ok ' if ok else 'BAD', s)
    print('%d of %d checks pass' % (sum(x[1] for x in r), len(r))); return not all(x[1] for x in r)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
