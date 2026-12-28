#!/usr/bin/env python3
"""Sums that test claims in print on wrapped holes (item 886). stdlib only, cgs.
   python3 stars_886.py | --selftest | --mutants"""
import math, sys
P = dict(G=6.6743e-8, c=2.99792458e10, sun=1.989e33, sig=5.670374e-5, a=7.565733e-15, au=1.495979e13,
         yr=3.15576e7, kap=0.34, kapT=0.40, eta=0.1, k=1.380649e-16, me=9.10938e-28,
         Tpow=4, wind=2.0, conv=9 / (16 * math.sqrt(2) * math.pi), H0=70.0, Om=0.3, depth=2.0)

def s1(p):   # the face: light 10^44.4 erg/s at 5000 K (2606.06575, sec. 3.3: 10^16.4 cm, 1500 au)
    R = math.sqrt(10**44.4 / (4 * math.pi * p['sig'] * 5000.0**p['Tpow']))
    return dict(R_cm=R, R_au=R / p['au'])
def s2(p):   # weight of the whole if light holds it up (2606.06575 eq. 5: 1.2e38 a sun, so opacity 0.40; 2e6 suns)
    return dict(M_whole=10**44.4 * p['kapT'] / (4 * math.pi * p['G'] * p['c'] * p['sun']))
def s3(p):   # the weighed dot: limit of 5.0e7 suns (paper 7.6e45), share of its weight that its light bears
    L = 4 * math.pi * p['G'] * 10**7.7 * p['sun'] * p['c'] / p['kap']   # 0.34, hydrogen with helium: their 7.6e45
    return dict(L_limit=L, share_lo=0.01, share_hi=0.02, L_seen=0.02 * L)
def s4(p):   # is a dot red by depth? face against the edge of the hole, z there, weight that would put the edge there
    R = s1(p)['R_cm']; rs = lambda m: p['depth'] * p['G'] * m * p['sun'] / p['c']**2
    return dict(face_over_edge=R / rs(2e6), z_at_face=1 / math.sqrt(1 - rs(2e6) / R) - 1, M_for_edge=R / rs(1.0))
def s5(p):   # heat near the hole: law of 2610.08964 eq. 1, rho = conv L/(eta (GM)^1.5) r^-0.5, p = 2GM rho/3r
    M = 1e6; L = 10**44.4; GM = p['G'] * M * p['sun']; r = 6 * GM / p['c']**2
    rho = p['conv'] * L / (p['eta'] * GM**1.5) / math.sqrt(r); pr = 2 * GM * rho / (3 * r)
    T = (3 * pr / p['a'])**0.25
    eps = 1e8 * (T / 1e9)**8                      # photo-neutrinos, erg/g/s: recalled rate, light gas
    return dict(T=T, rho=rho, sun_over_T=1.57e7 / T, nu_share=eps * 1e6 * p['sun'] / L,
                pair_exp=2 * p['me'] * p['c']**2 / (p['k'] * T))
def age(z, p):  # flat universe, yr
    H = p['H0'] * 1e5 / 3.0857e24; OL = 1 - p['Om']
    return 2 / (3 * H * math.sqrt(OL)) * math.asinh(math.sqrt(OL / p['Om']) * (1 + z)**-1.5) / p['yr']
def s6(p):   # how many places have had a dot: 6e-5 per Mpc^3 seen from z 8 to 4, each lasting 20 to 46 Myr
    dt = age(4, p) - age(8, p)
    return dict(dt_Myr=dt / 1e6, n_hi=6e-5 * dt / 20e6, n_lo=6e-5 * dt / 46e6)
def s7(p):   # growth inside a wrap: M_hole/M_whole = t/t0 (2405.00084 eq. 23, 24: 23 to 46 Myr to 0.6)
    t0 = p['eta'] * p['kap'] * p['c'] / (4 * math.pi * p['G']) / p['yr'] / 1e6
    return dict(t0_Myr=t0, t_lo=0.6 * t0, t_hi=1.2 * t0)
def s8(p):   # least wrap that can carry the power, 2 L r/v^3 (2505.06965 eq. 12: 70 suns)
    v = math.sqrt(2 * p['G'] * 1e7 * p['sun'] / 1e16)
    return dict(M_min=p['wind'] * 1e45 * 1e16 / v**3 / p['sun'])
def s9(p):   # breathing time of the lensed dot: 2000 au, 1.9e6 suns; numbers 0.91 and 3.10 from 2512.17997
    t = math.sqrt((2000 * p['au'])**3 / (p['G'] * 1.9e6 * p['sun'])) / p['yr']
    return dict(tau=t, P1=2 * math.pi * t / 0.91, P2=2 * math.pi * t / 3.10, seen_lo=80 / 5.3, seen_hi=130 / 5.3)
def s10(p):  # old small holes: n M/rho_dm for 1e-5..1e-4 per Mpc^3, 1e3..1e4 suns (2612.23169: 0.3 to 30 e-12)
    return dict(f_lo=1e-5 * 1e3 / 3.3e10, f_hi=1e-4 * 1e4 / 3.3e10)
def s11(p):  # old magnetism: 0.1 nG asked (1901.01434) over the least measured, 2e-17 G (BORN-675)
    return dict(ratio=1e-10 / 2e-17)
S = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]

def checks(p):
    r = {f.__name__: f(p) for f in S}; near = lambda x, y, e: abs(x / y - 1) < e
    return [
        ('face 10^16.4 cm', near(r['s1']['R_cm'], 10**16.4, 0.08)),
        ('face about 1500 au', near(r['s1']['R_au'], 1500, 0.08)),
        ('whole 2e6 suns', near(r['s2']['M_whole'], 2e6, 0.03)),
        ('limit 7.6e45', near(r['s3']['L_limit'], 7.6e45, 0.05)),
        ('face over 1e4 edges wide', 3.5e4 < r['s4']['face_over_edge'] < 4.5e4),
        ('no redness by depth', 1.0e-5 < r['s4']['z_at_face'] < 1.5e-5),
        ('heart cooler than the sun\'s', 7 < r['s5']['sun_over_T'] < 11),
        ('their eq. 1 re-derived: 4 pi r^2 eta p c_s = L', near(
            4 * math.pi * (6 * P['G'] * 1e6 * P['sun'] / P['c']**2)**2 *
            0.1 * (2 / 3 * P['c']**2 / 6 * r['s5']['rho']) * math.sqrt(8 / 54) * P['c'], 10**44.4, 1e-6)),
        ('neutrinos nil', r['s5']['nu_share'] < 1e-18 and r['s5']['pair_exp'] > 1e3),
        ('z 8 to 4 takes 0.9 Gyr', near(r['s6']['dt_Myr'], 900, 0.03)),
        ('t0 is 39 Myr (2507.09085 eq. 8)', near(r['s7']['t0_Myr'], 39, 0.03)),
        ('23 to 46 Myr', near(r['s7']['t_lo'], 23, 0.03) and near(r['s7']['t_hi'], 46, 0.03)),
        ('least wrap 70 suns', near(r['s8']['M_min'], 70, 0.08)),
        ('breath: overtone 15 to 30 yr', 15 < r['s9']['P2'] < 30),
        ('tau of 2512.17997 class, 10 yr', near(r['s9']['tau'], 10.3, 0.03)),
        ('old holes 0.3 to 30 e-12', near(r['s10']['f_lo'], 0.3e-12, 0.05) and near(r['s10']['f_hi'], 30e-12, 0.05)),
        ('magnetism 5e6 short', near(r['s11']['ratio'], 5e6, 1e-6))]
MUT = [('G', 1.2), ('c', 0.8), ('sun', 1.3), ('sig', 0.5), ('a', 0.1), ('au', 1.2), ('yr', 1.2), ('kap', 1.3),
       ('kapT', 1.4), ('eta', 2.0), ('Tpow', 0.75), ('wind', 0.5), ('conv', 0.5), ('H0', 1.2), ('Om', 1.4),
       ('depth', 0.5), ('k', 1e3)]
if __name__ == '__main__':
    if '--mutants' in sys.argv:
        if not all(ok for _, ok in checks(P)): sys.exit('the sums themselves fail: mutants say nothing')
        bad = 0
        for key, f in MUT:
            q = dict(P); q[key] = P[key] * f; hit = [n for n, ok in checks(q) if not ok]; bad += not hit
            print('caught ' if hit else 'MISSED ', key, 'x', f, '->', hit[:2])
        print(len(MUT) - bad, 'of', len(MUT), 'caught'); sys.exit(bool(bad))
    if '--selftest' in sys.argv:
        c = checks(P)
        for n, ok in c: print('ok  ' if ok else 'FAIL', n)
        print(sum(ok for _, ok in c), 'of', len(c)); sys.exit(not all(ok for _, ok in c))
    for f in S: print(f.__name__, {k: float('%.4g' % v) for k, v in f(P).items()})
