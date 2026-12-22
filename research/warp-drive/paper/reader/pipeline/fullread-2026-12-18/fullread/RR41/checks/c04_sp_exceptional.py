"""RR41 check c04: lem:sp-exceptional and the arithmetic of lem:sp-roots, cor:sp-lstar (71-explicit-constants.md).
Exact rationals (fractions) and sympy for the polynomial identities; inputs are the pi_k of sec:tab-a-sextic and
eq:is-c-int, both quoted in the chapter."""
from fractions import Fraction as F
import sympy as sp

ok = True
def chk(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

i, k = sp.symbols("iota kappa")
pis = [64*k**3 + 2322999247*k**2 + 5157998188999183*k + 1536019389993366000000,
       -255998991*k**2 - 3218988513000625*k - 2047993994985531001634,
       -192*k**2 + 319992327003268*k + 895982956005094002579,
       511997982*k - 127994763015010999375,
       192*k - 319994650002515,
       -255998991, -64]
Pl = sp.expand(sum(c * i**n for n, c in enumerate(pis)) / (64 * sp.Integer(10)**18))
coeffs = sp.Poly(Pl, k).all_coeffs()[::-1]  # c_0, c_1, c_2, c_3
c0, c1, c2, c3 = [sp.expand(c) for c in coeffs]
E18 = sp.Rational(1, 10**18)
chk("c_3 = 1e-18", c3 == E18)
chk("c_2 as printed", sp.expand(c2 - E18 * (-3*i**2 - sp.Rational(255998991, 64)*i + sp.Rational(2322999247, 64))) == 0)
chk("c_1 as printed", sp.expand(c1 - E18 * (3*i**4 + sp.Rational(255998991, 32)*i**3 + sp.Rational(79998081750817, 16)*i**2
                                           - sp.Rational(3218988513000625, 64)*i + sp.Rational(5157998188999183, 64))) == 0)
h = sp.Rational(1, 10**6)
Cpoly = (-102400*i**3 - 307198795200*i**2 - 204794385598692800*i + 409605307200000000) / (102400 * sp.Integer(10)**12)
P0 = -(i - 2) * Cpoly
chk("c_0 = (-h(i-1)^2 - (i-3)) P_0 with P_0 = -(i-2)C, C from eq:is-c-int", sp.expand(c0 - (-h*(i - 1)**2 - (i - 3)) * P0) == 0)
chk("3218988513000625 = 5^4 * 5150381620801", 3218988513000625 == 5**4 * 5150381620801 and 5150381620801 % 5 != 0)

def vp(x, p):
    x = sp.Rational(x)
    if x == 0: return None
    n, d = x.p, x.q; v = 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v
# coefficient valuations
c1c = [E18*3, E18*sp.Rational(255998991, 32), E18*sp.Rational(79998081750817, 16), -E18*sp.Rational(3218988513000625, 64),
       E18*sp.Rational(5157998188999183, 64)]
c2c = [-3*E18, -E18*sp.Rational(255998991, 64), E18*sp.Rational(2322999247, 64)]
chk("v_2 of c_1 coefficients -18,-23,-22,-24,-24", [vp(c, 2) for c in c1c] == [-18, -23, -22, -24, -24])
chk("v_5 of c_1 coefficients -18,-18,-18,-14,-18", [vp(c, 5) for c in c1c] == [-18, -18, -18, -14, -18])
chk("v_2, v_5 of c_2 coefficients", [vp(c, 2) for c in c2c] == [-18, -24, -24] and [vp(c, 5) for c in c2c] == [-18, -18, -18])

printed = {
    F(5, 2): (102382116069206441391, 2**12 * 10**17),
    F(7, 2): (-184309587192075727923, 2**13 * 10**16),
    F(9, 2): (-7679697448702749433821, 2**12 * 10**17),
    F(25099, 10000): (1019224980784674272031997531559760391559271, 4 * 10**42),
    F(35099, 10000): (-9299228494721864136714649149276457696950729, 4 * 10**42),
    F(45099, 10000): (-76091116104307206847501599126784137785460729, 4 * 10**42),
    F(251, 100): (4077667112282805096193344619959, 16 * 10**30),
    F(351, 100): (-37209137195213265101596444677141, 16 * 10**30),
    F(451, 100): (-304408877927380731996608663774241, 16 * 10**30),
    F(63, 25): (126728556223578619714117857, 5**11 * 10**19),
    F(88, 25): (-2346368372779440282518355711, 5**10 * 10**20),
    F(113, 25): (-2356501507010040363609315267, 5**13 * 10**17),
}
sig = [F(0), F(99, 10000), F(1, 100), F(1, 50)]
Q = sorted(b + s for b in (F(5, 2), F(7, 2), F(9, 2)) for s in sig)
chk("Q has twelve numbers and they are the printed arguments", len(set(Q)) == 12 and set(Q) == set(printed))
for q in Q:
    val = c0.subs(i, sp.Rational(q.numerator, q.denominator))
    n, d = printed[q]
    chk(f"c_0({q}) as printed", sp.Rational(n, d) == val)
chk("numerators odd in the first nine, prime to 5 in the last three",
    all(printed[q][0] % 2 for q in Q if q.denominator in (2, 10000, 100)) and
    all(printed[q][0] % 5 for q in Q if q.denominator == 25))
rows = [((F(5, 2), F(7, 2), F(9, 2)), 2, -1, -29, -26, -25), ((F(25099, 10000), F(35099, 10000), F(45099, 10000)), 2, -4, -44, -35, -28),
        ((F(251, 100), F(351, 100), F(451, 100)), 2, -2, -34, -29, -26), ((F(63, 25), F(88, 25), F(113, 25)), 5, -2, -30, -26, -22)]
for qs, p, vq, v0, v1, v2 in rows:
    good = True
    for q in qs:
        qq = sp.Rational(q.numerator, q.denominator)
        good &= vp(qq, p) == vq and vp(c0.subs(i, qq), p) == v0
        lb1 = min(vp(c, p) + (4 - j) * vq for j, c in enumerate(c1c))
        lb2 = min(vp(c, p) + (2 - j) * vq for j, c in enumerate(c2c))
        good &= lb1 == v1 and lb2 == v2
        # actual valuations are at least the bounds
        good &= vp(c1.subs(i, qq), p) >= v1 and vp(c2.subs(i, qq), p) >= v2
        good &= v0 < min(v1, v2, -18)
    chk(f"table row p={p}, v(q)={vq}: v(c0)={v0}, bounds {v1}, {v2}; c0 least", good)
# vector type and lem:sp-roots arithmetic
chk("500002^2 = 250002000004 < 250002000009 < 500003^2", 500002**2 == 250002000004 and 500003**2 > 250002000009)
chk("500004^2 - 250002000000 = 2000016; 1414^2 = 1999396 <= 2000016 < 1415^2 = 2002225",
    500004**2 - 250002000000 == 2000016 and 1414**2 == 1999396 and 1415**2 == 2002225)
chk("vector type: (q + 499999)^2 not an integer for q in Q", all((q + 499999)**2 != int((q + 499999)**2) for q in Q))
chk("distance of 3/2 + sigma_Y from Z at least 12/25", min(min(F(3, 2) + s - 1, 2 - F(3, 2) - s) for s in sig) == F(12, 25))
# cor:sp-lstar (d)
chk("(500002 + 4e-6)^2 < 250002000009", (500002 + F(4, 10**6))**2 < 250002000009)
# lem:sp-roots (c): x at l = 134, 135, 136, 172 and Delta values (from prop:is-mult context: Delta(x) = x^2 - 1715x/8 + c)
for l, xs in ((134, "0.018224"), (135, "0.018495"), (136, "0.018768"), (172, "0.029928")):
    chk(f"x = h l(l+2) at l = {l} is {xs}", F(l * (l + 2), 10**6) == F(xs))
print("ALL PASS" if ok else "SOME FAIL")
