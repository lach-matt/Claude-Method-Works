#!/usr/bin/env python3
"""tieprint_908: own sums beside the print search TIEPRINT-908 (item 908). Stdlib only.
--selftest runs p1..p16; --mutants runs a broken copy of each, which has to fail. --numbers prints the numbers used."""
import sys, math
from fractions import Fraction as F
M = None                      # name of the broken copy in force
def mut(name, good, bad): return bad if M == name else good
def xi(D): return F(D-2, 4*(D-1))

def p1():   # the number, forced by both terms of a change of ruler (2610.16954, eq. 7)
    ok = []
    for D in range(3, 12):
        w = F(D-2, 2); x = mut('p1', xi(D), F(1, 6))
        ok.append(w - 2*x*(D-1) == 0 and x*(D-1)*(D-2) == w*w)
    return all(ok) and [xi(D) for D in (4,5,6,7,8,10)] == [F(1,6),F(3,16),F(1,5),F(5,24),F(3,14),F(2,9)]

def p2():   # any size-field on a flat shape, thick or thin, in time too: the field feels none of it
    # with a = box(O)/O, b = (dO)^2/O^2 free numbers; phi = O^-(D-2)/2 chi
    for D in (5, 6, 8, 10):
        p = F(D-2, 2); x = mut('p2', xi(D), xi(D)+F(1,126))
        for a, b in ((F(3,7), F(-2,5)), (F(-9,4), F(11,3)), (F(1), F(0)), (F(0), F(1))):
            lap = p*a + p*(p-1)*b                      # box(O^p)/O^p
            R = -2*(D-1)*(a-b) - (D-1)*(D-2)*b         # O^2 R
            if lap + x*R != 0: return False
    return True

def p3():   # four sheets crossing square: S = 1 + sum k_j|z_j|, O = 1/S; bulk part and each spike apart
    D = mut('p3', 8, 7); x = F(3, 14); p = F(6, 2)
    ks = (F(1, 9), F(5), F(5), F(5)); S = F(13, 4); K = sum(k*k for k in ks)
    bulk = p*(p+1)*K/S**2 + x*(-(D-1)*D*K/S**2)
    spikes = [-2*p*k/S + x*4*(D-1)*k/S for k in ks]
    return bulk == 0 and all(s == 0 for s in spikes)

def p4():   # crossing at a slant: four corners of angle al leave 2pi-4al; R has 2 x that; 0903.0133: 8 xi (pi/2-al)
    for al in (0.7, 1.1, math.pi/2):
        lost = 2*math.pi - mut('p4', 4, 3)*al
        if abs(2*lost - 8*(math.pi/2-al)) > 1e-12: return False
    return abs(8*float(F(1,5))*(math.pi/2-1.1)) > 0.7

def p5():   # five directions, partner by halves (hep-ph/0003129, eq. 45): c = 0 is just 3/16, spike in
    R = (F(-20), F(8)); want = (F(3,16)*R[0], F(3,16)*R[1])
    hits = [c for c in (F(n, 4) for n in range(-12, 13)) for s in (1, -1)
            if (c*c + s*c - F(15,4), F(3,2) - s*c) == want]
    bulkonly = sorted({c for c in (F(n,4) for n in range(-12,13)) for s in (1,-1) if c*c+s*c-F(15,4) == want[0]})
    return set(hits) == {mut('p5', F(0), F(1,2))} and bulkonly == [F(-1), F(0), F(1)]

def p6():   # list of bent bulks: the number as a mass, -D(D-2)/4, and as energy D/2 or D/2-1
    m = {D: xi(D)*(-D*(D-1)) for D in range(4, 9)}
    good = m == {4: F(-2), 5: F(-15,4), 6: F(-6), 7: F(-35,4), 8: F(-12)}
    e = all(E*(E-(D-1)) == m[D] for D in m for E in (F(D,2), F(D,2)-1))
    seven = [-8, 0, 40, 16, 12, 72, 112] + [4*(d-1)*(d+2) for d in range(3,9)] + [4*(d+1)*(d-2) for d in range(1,9)]
    return good and e and mut('p6', F(-35,4), F(-8)) not in seven and 3 in (F(8,2)-1,) and F(8,2) == 4

def p7():   # flat space seen from a bent bulk of p with a round face of q, both as large as the bend
    hit = []
    for q in range(0, 9):
        if all(xi(p+q)*(q*(q-1)-p*(p-1)) == F(-p*(p-2), 4) for p in range(3, 12)): hit.append(q)
    return hit == mut('p7', [0, 2], [0, 1]) and xi(10)*(2-56) == -12 and xi(10)-xi(8) == F(1, 126)

def p8():   # Einstein's law with the size taken out: g = f^(4/(D-2)) h
    D = 8; e = F(4, D-2); c = F(4*(D-1), D-2)
    slope_over_bend = 1/c                              # f^2 R + c (df)^2 : tie 1/c, sign turned over
    pw = lambda n: e*F(n, 2)                           # a sheet of n directions
    m2 = F(D*(D-1), D-1)                               # -R/(D-1) with R = -D(D-1)
    lam = F(-(D-1)*(D-2), 2); R = F(-D*(D-1)); q = 2*F(D, D-2)
    m2b = -(R - lam*q*(q-1))/c * mut('p8', -1, 1)      # by the second slope of the power
    return slope_over_bend == F(3,14) and c == F(14,3) and (pw(8), pw(7), pw(4)) == (F(8,3), F(7,3), F(4,3)) \
        and m2 == 8 and m2b == 8 and R == q*lam

def p9():   # a pull on itself without a ruler: power 2D/(D-2), whole only in 3, 4, 6
    whole = [D for D in range(3, 40) if F(2*D, D-2).denominator == 1]
    return whole == mut('p9', [3, 4, 6], [3, 4, 6, 8]) and F(16, 6) == F(8, 3) and 8 - 3*3 == -1

def p10():  # a mismatch m f^2 on a sheet of n directions: strength grows (+), stays (0), fades (-) at long range
    d = {n: n - 2*F(6, 2) for n in (7, 6, 5, 4)}
    k, mu = 1e-3, 1.0
    # own matching at the spike: 1 + r = t, ik t - ik(1-r) = mu t
    t = 1/(1 + 1j*mu/(2*k)) if M != 'p10' else 1/(1 + 1j*mu*k/2)
    left = 1j*k*t - 1j*k*(1-(t-1))
    return d == {7: 1, 6: 0, 5: -1, 4: -2} and abs(left - mu*t) < 1e-12 and abs(t)**2 < 1e-5

def _besk(nu2, x):   # K_nu(x) for real nu^2 (nu may be imaginary): integral of e^(-x cosh t) cosh(nu t)
    s = 0.0; h = 0.002; T = math.acosh(1 + 60/x)
    n = int(T/h)
    for i in range(n+1):
        t = i*h; w = 0.5 if i in (0, n) else 1.0
        c = math.cosh(math.sqrt(nu2)*t) if nu2 >= 0 else math.cos(math.sqrt(-nu2)*t)
        s += w*math.exp(-x*(math.cosh(t)-1))*c
    return s*h*math.exp(-x) if x < 700 else 0.0

def _slope(nu2, kap):   # d ln(sqrt(x) K_nu(kap x)) at x = 1
    e = 1e-4; f = lambda x: 0.5*math.log(x) + math.log(_besk(nu2, kap*x))
    return (f(1+e)-f(1-e))/(2*e)

def p11():  # one sheet, eight directions: a hair more than 3/14 and a wave runs away; at or under it none
    def crosses(eps):       # 2 psi'/psi = 28 eps for some kappa > 0 ?
        nu2 = 0.25 - 56*eps
        s = [_slope(nu2, k) - 14*eps for k in (1e-4, 1e-3, 1e-2, 0.1, 1.0, 4.0)]
        return any(a > 0 > b for a, b in zip(s, s[1:]))
    e = mut('p11', 1/1000, -1/1000)
    # for every eps > 0: slope at kappa -> 0 is 1/2 - nu = 56 eps + ..., more than the 14 eps asked; far out it is -kappa
    small = all(0.5 - math.sqrt(0.25-56*x) > 14*x for x in (1e-12, 1e-6, 1e-3, 4e-3))
    held = abs(_slope(0.25 + 12, 1e-3) - 14*(-3/14)) < 1e-3        # tie nought: a weightless wave is held
    return crosses(e) and crosses(1e-4) and not crosses(-1/1000) and not crosses(-0.1) and small and held

def p12():  # the quantum sum breaks it in eight: number of the one-number field, two ways (1209.3424, eq. 4.7, 4.9)
    # way 1: -int_0^1 prod_{i=0..3}(i^2 - t^2)
    pol = [F(1)]
    for i in range(4):
        new = [F(0)]*(len(pol)+2)
        for j, c in enumerate(pol): new[j] += c*i*i; new[j+2] -= c
        pol = new
    a8 = -sum(c/(j+1) for j, c in enumerate(pol))
    # way 2: zeta(0) on the ball's face of eight directions, eigenvalues v^2 - 1/4, v = n + 7/2
    # multiplicity (2n+7)(n+6)!/(7! n!) = 2v (v^2-1/4)(v^2-9/4)(v^2-25/4)/7!
    q = [F(1)]
    for r in (F(1,4), F(9,4), F(25,4)):
        q = [ (q[j-1] if j else 0) - r*(q[j] if j < len(q) else 0) for j in range(len(q)+1)]
    B = _bern(9)
    def hz(n, x):           # zeta_H(-n, x) = -B_{n+1}(x)/(n+1)
        N = n+1; return -sum(math.comb(N, i)*B[i]*x**(N-i) for i in range(N+1))/N
    z0 = sum(F(2, 5040)*c*(hz(2*j+1, F(7,2)) + mut('p12', 1, 0)*F(1,4)**(j+1)/(2*(j+1))) for j, c in enumerate(q))
    return a8 == F(184, 45) and abs(z0) == F(23, 113400) and a8/(math.factorial(8)*24) == F(23, 5443200)

def _bern(n):
    B = [F(1)]
    for m in range(1, n+1): B.append(-sum(math.comb(m+1, k)*B[k] for k in range(m))/(m+1))
    return B

def p13():  # the gap of two sheets as a field (hep-th/0207029, eq. 52, 58; hep-th/0012248, eq. 15): our four's 1/6
    O = F(2, 7); Psi = 1-O*O; w = F(3,2)*Psi/(1-Psi)
    kin = w/Psi*(2*O)**2                                # (dO)^2 with plus sign beside O^2 R
    return kin == 6 and 1/kin == mut('p13', xi(4), xi(8)) and F(2, 12) == xi(4) and xi(7) == F(5, 24)

def p14():  # half-turn rules: sixteen by sixteen, alike 136 = 1+9+126, unlike 120 = 36+84; pair term with D-2 slopes
    s, a = 16*17//2, 16*15//2
    C = math.comb
    return s == C(9,0)+C(9,1)+C(9,4) and a == mut('p14', C(9,2), C(9,1))+C(9,3) and [D-2 for D in (4, 8)] == [2, 6]

def p15():  # data: the least-ruler tie 1/6 on our plane, 2004.14349 eq. 2.7, 2.9 with N < 1.000018
    N = 1.000018; s2 = 18*N*N*(N*N-1)/(1+3*N*N); Fv = N*N - s2/6; Fs = mut('p15', -math.sqrt(s2)/3, -math.sqrt(s2))
    g = -Fs**2/(Fv+2*Fs**2)
    return abs(g + 1.8e-5) < 1e-6 and abs(math.sqrt(s2) - 0.0127) < 1e-4

def nums():
    lP, l = 1.616255e-35, 10.607e-6; l5 = (lP*lP*l)**(1/3); out = []
    for f in (1.5, 6):
        a = f*l5; G8G = 2*l*a**3/15; l8 = (G8G*lP*lP)**(1/6); L = 1/math.sqrt(1/l**2+3/a**2)
        r = 52e-6; ratio = G8G/r**4; lim = 6.7e-6*(1e-3/r)**4
        anom = (23/113400)/(32*math.pi**4/105)          # trace x L^8
        bend = 8*21/(8*math.pi)                         # trace of what bends the bulk, x l8^6 L^2
        out.append((f, a, l8, L, ratio, lim, anom/bend*(l8/L)**6))
    return out

def p16():  # sizes: pull of a bulk field of this kind on our plane, as strong in the bulk as gravity; and p12's break
    n = nums(); hi = n[1]
    if M == 'p16': return hi[4] > hi[5]
    return 1e-62 < hi[4] < 1e-60 and 0.8 < hi[5] < 1.0 and 1e-9 < hi[6] < 1e-7 and \
        1e-7 < n[0][6] < 1e-5 and 2e-25 < hi[2] < 2.6e-25

T = [p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11,p12,p13,p14,p15,p16]
def main():
    global M
    if '--numbers' in sys.argv:
        for x in nums(): print('a=%.1f l5=%.2e m  l8=%.2e  L=%.2e  pull/gravity at 52um=%.1e (limit %.2f)  '
            'break=%.1e' % x)
        return 0
    if '--mutants' in sys.argv:
        bad = 0
        for t in T:
            M = t.__name__
            try: r = t()
            except Exception: r = False
            print(M, 'caught' if not r else 'MISSED'); bad += bool(r)
        return 1 if bad else 0
    bad = 0
    note = {l[4:l.index('(')]: l.split('#', 1)[1].strip() for l in open(__file__, encoding='utf-8')
            if l.startswith('def p') and '#' in l}
    for t in T:
        r = t(); print(t.__name__, 'ok' if r else 'FAIL', '-', note.get(t.__name__, '')); bad += (not r)
    return 1 if bad else 0
if __name__ == '__main__': sys.exit(main())
