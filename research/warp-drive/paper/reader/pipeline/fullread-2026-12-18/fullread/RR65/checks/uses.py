"""Check the arithmetic of the chapter-57 statements that quote the B.9 tables
(87-ten-l5.md:297-302, 334, 343-355, 371, 387-389, 395-402, 410-413, 421-422, 485-493),
in exact rationals with arb only for logs/pi. Prints each claimed inequality and whether it holds.
"""
from fractions import Fraction as Fr
from flint import arb, ctx
ctx.prec = 200

def a(q):
    return arb(q.numerator) / q.denominator if isinstance(q, Fr) else arb(q)

ell = a(Fr(74376298448214712239, 10**20)) + arb("5e-21") * arb("0 +/- 1")
rs = a(Fr(1024756039016491688191, 10**20))
re_ = a(Fr(1173508635912921112668, 10**20))
out = []
def chk(name, lhs, rhs):
    out.append((name, lhs < rhs, lhs.str(8), str(rhs.str(8))))

# table sums (rounded-up values from B.9.6) -> R-bar (lem:cone-ellipse (iv))
for seed, S1, SA, SB, rho, Rbar in ((1, "13.088", "1.9e-9", "9.5e-11", Fr(2), "13.089"),
                                     (2, "12.121", "4.1e-9", "3.5e-11", Fr(3, 2), "12.122")):
    r = a(rho)
    val = arb(S1) + arb(SA) + arb(SB) * (ell * (r + 1 / r) / 2 + ell)
    chk(f"R-bar seed {seed}", val, arb(Rbar))

# Lebesgue constants (I1)
pi = arb.pi()
for n, b in ((30, "3.19"), (40, "3.37"), (64, "3.66")):
    chk(f"Lambda_{n}", 2 / pi * arb(n + 1).log() + 1, arb(b))

# lem:cone-residual-bound
t1 = 4 * arb("192.3") * arb(2) ** -40
chk("4M rho^-n/(rho-1) seed 1 <= 7.0e-10", t1, arb("7.0e-10"))
t2 = 8 * arb("7.878") * (arb(2) / 3) ** 64
chk("8M (2/3)^64 seed 2 <= 3.4e-10", t2, arb("3.4e-10"))
E1 = arb("3.19") * (arb("3.37") * arb("1.5e-8") + arb("7.0e-10"))
E2 = arb("3.19") * (arb("3.66") * arb("7.4e-8") + arb("3.4e-10"))
chk("Ebar seed 1 <= 1.7e-7", E1, arb("1.7e-7"))
chk("Ebar seed 2 <= 8.7e-7", E2, arb("8.7e-7"))

# proof of prop:cone-residual
K1 = arb("1.7e-7") + arb("1.99e-3") * arb("13.089")
K2 = arb("8.7e-7") + arb("8.55e-4") * arb("12.122")
chk("K seed 1 <= 0.0261", K1, arb("0.0261"))
chk("K seed 2 <= 0.0104", K2, arb("0.0104"))
chk("K l <= 0.02 (seed 1)", arb("0.0261") * ell, arb("0.02"))
chk("1 - 2 l K >= 0.96 (as 2lK <= 0.04)", 2 * ell * arb("0.0261"), arb("0.04"))
q = 3 * (1 - 1 / re_ ** 2) ** 2 / (4 * rs)
chk("3(1-r_e^-2)^2/(4 r_s) <= 0.0722", q, arb("0.0722"))
chk("0.0722*1.7e-7 <= 1.3e-8", arb("0.0722") * arb("1.7e-7"), arb("1.3e-8"))
chk("0.0722*8.7e-7 <= 6.3e-8", arb("0.0722") * arb("8.7e-7"), arb("6.3e-8"))
# (c) jumps
chk("max(2.56,2.72)e-8 <= 3.6e-8", arb("2.72e-8"), arb("3.6e-8"))
chk("max(6.85,7.29)e-8 <= 8.5e-8", arb("7.29e-8"), arb("8.5e-8"))

# lem:cone-nodes precision paragraph
chk("1.5e-8 - 1.4439e-8 > 5.6e-10", arb("5.6e-10"), arb("1.5e-8") - arb("1.4439e-8"))
chk("7.4e-8 - 7.3612e-8 > 3.8e-10", arb("3.8e-10"), arb("7.4e-8") - arb("7.3612e-8"))
chk("|G|+4e <= eps_* with e=5e-11 (seed 1)", arb("1.4439e-8") + 4 * arb("5e-11"), arb("1.5e-8"))
chk("|G|+4e <= eps_* with e=5e-11 (seed 2)", arb("7.3612e-8") + 4 * arb("5e-11"), arb("7.4e-8"))
chk("interior: 4.3e-9 + 4e-9 <= 1.5e-8", arb("4.3e-9") + 4 * arb("1e-9"), arb("1.5e-8"))
chk("interior: 2.7e-8 + 4e-9 <= 7.4e-8", arb("2.7e-8") + 4 * arb("1e-9"), arb("7.4e-8"))
chk("margins: 4 * 3e-15 <= 1.3e-14", 4 * arb("3e-15"), arb("1.3e-14"))
# line 334: G1 scales as l^-2
chk("dG1 from l error < 1e-21", 2 * arb("3.1e-2") / arb("0.74") * arb("5e-21"), arb("1e-21"))
chk("r_k error <= 1e-20", arb("5e-21") + arb("5e-21"), arb("1.0000001e-20"))
# Phi' bound (uses R-bar)
for seed, Ab, Rb, dl in ((1, "2.874", "13.089", Fr(1, 4)), (2, "0.6046", "12.122", Fr(1, 12))):
    val = arb(16) / 9 * arb(Ab) ** 2 * (2 * (arb(Rb) + 1) / (ell * a(dl)) + 1)
    chk(f"Phi' <= 2.3e3 seed {seed}", val, arb("2.3e3"))
chk("2.3e3 * 1e-20 < 3e-17", arb("2.3e3") * arb("1e-20"), arb("3e-17"))
# cor:cone-compare
for seed, E, W, D, dD in ((1, "1.7e-7", "1.99e-3", "1.9e-7", "2.6e-7"), (2, "8.7e-7", "8.55e-4", "9.7e-7", "1.3e-6")):
    Dl = arb("1.1064") * arb(E) / (1 - arb("1.1064") * arb(W))
    chk(f"Delta seed {seed} <= {D}", Dl, arb(D))
    chk(f"2l(E+W Delta) seed {seed} <= {dD}", arb("1.4876") * (arb(E) + arb(W) * arb(D)), arb(dD))
chk("2 l^2 <= 1.1064", 2 * ell ** 2, arb("1.1064"))
chk("2 l <= 1.4876", 2 * ell, arb("1.4876"))
for name, ok, l, r in out:
    print(f"{'OK ' if ok else 'FAIL'}  {name}:  {l}  vs  {r}")
print("all hold:", all(o[1] for o in out))
