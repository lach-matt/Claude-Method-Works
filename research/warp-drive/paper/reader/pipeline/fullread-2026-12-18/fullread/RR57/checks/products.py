#!/usr/bin/env python3
"""RR57 checks: the counting in lem:tl5-hfg-quadratic (forms), lem:tl5-hfg-linfty (low levels) and
lem:tl5-hfg-products (eq:tl5-hfg-count, (*), the choice of Phi_1, Phi_2), by enumerating every
multiset of solution factors a monomial can have: factors H, h, Psi_C, DPsi_C, DDPsi_C carrying
disjoint letters of I (|I| = n) and at most two derivatives D in all, q >= 2 factors (q <= 4 here;
further factors only add order-0 factors H, h).  Exits 1 on a failure."""
import itertools

DER = {"H": 0, "h": 0, "P": 0, "D": 1, "DD": 2}
def order(f):
    t, c = f
    return {"H": 0, "h": 0, "P": c, "D": c + 1, "DD": c + 2}[t]
def lE(f):   # the level of the energy bounding the factor at a point, (*)
    t, c = f
    return {"H": 0, "h": 0, "P": c - 1, "D": c, "DD": c + 1}[t]
def lP(f):
    return order(f) + 2
def factors(n):
    out = [("H", 0), ("h", 0)]
    for c in range(0, n + 1):
        for t in ("D", "DD"):
            out.append((t, c))
        if c >= 1:
            out.append(("P", c))
    return out

def monomials(n):
    F = factors(n)
    for q in (2, 3, 4):
        for combo in itertools.combinations_with_replacement(F, q):
            if sum(c for _, c in combo) > n:                 # disjoint letters of I
                continue
            if sum(DER[t] for t, _ in combo) > 2:            # at most two derivatives D
                continue
            if any(order(f) > n + 1 for f in combo):         # excludes the subtracted DDPsi_I
                continue
            yield combo

def low(f, N):
    t, c = f
    return {"H": True, "h": True, "P": c <= N - 2, "D": c <= N - 3, "DD": c <= N - 4}[t]

fails = 0
def check(name, cond):
    global fails
    if not cond:
        fails += 1
        print("FAIL", name)

for N in range(4, 10):
    mP = min(1, N - 4)
    for n in range(0, N + 1):
        for mono in monomials(n):
            ords = [order(f) for f in mono]
            check(f"orders add up to <= n+2 (N={N}, n={n}, {mono})", sum(ords) <= n + 2)
            high = [f for f in mono if order(f) >= N - 1]
            if N >= 5:
                check(f"at most one high factor (N={N}, {mono})", len(high) <= 1)
            if len(high) >= 2:
                # N = 4: the two-high monomials are those of p_M, with the rest H or h
                assert N == 4
                hs = sorted(high)
                rest = list(mono)
                for f in high:
                    rest.remove(f)
                check(f"N=4 two-high classification {mono}",
                      n == 4 and (hs == [("D", 2), ("D", 2)] or hs == [("DD", 1), ("P", 3)])
                      and all(t in ("H", "h") for t, _ in rest))
                continue                                      # not a monomial of N^L_I
            dd = [f for f in mono if f[0] == "DD"]
            check("at most one second derivative", len(dd) <= 1)
            # the choice of Phi_2 and Phi_1
            if high:
                P2 = high[0]
            elif dd:
                P2 = dd[0]
            else:
                P2 = max(mono, key=order)
            rest = list(mono); rest.remove(P2)
            nondd = [f for f in rest if f[0] != "DD"]
            for P1 in (nondd if nondd else rest):           # every admissible choice of Phi_1
                o1, o2 = order(P1), order(P2)
                check(f"count {mono}", lP(P1) + lE(P2) <= n + 3 and lE(P2) <= n)
                check(f"Phi_1 low {mono}", low(P1, N))
                if P1[0] == "DD":
                    check(f"Phi_1 = DD forces q = 2, Phi_2 = Psi_C, |C| >= N-1, |B| <= m_P {mono}",
                          len(mono) == 2 and P2[0] == "P" and P2[1] >= N - 1 and P1[1] <= mP)
                # (*) applies to Phi_2: D^2 Psi_C with |C| <= N-1, Psi_C and DPsi_C with |C| <= N
                t, c = P2
                check(f"(*) domain {mono}", (t != "DD" or c <= N - 1) and (t not in ("P", "D") or c <= N))
                # the mu-exponents: n - lP - lE >= -3, n - lE >= 0
                check(f"mu powers {mono}", n - lP(P1) - lE(P2) >= -3 and n - lE(P2) >= 0)
    # lem:tl5-hfg-linfty, second order at low levels: |J| <= |B| <= m <= N-4
    for m in range(0, N - 3):
        for B in range(0, m + 1):
            for J in range(0, B + 1):
                for mono in monomials(J):
                    if sum(order(f) >= N - 1 for f in mono) >= 2:
                        continue
                    top = max(mono, key=order)
                    o = order(top)
                    t, c = top
                    inlist = {"H": True, "h": True, "P": c <= N - 2, "D": c <= N - 3, "DD": c <= m}[t]
                    check(f"low level: largest factor in s_g^(m), weight >= mu^((|B|+4)/2) N={N} {mono}",
                          o <= B + 1 and inlist and o + 2 <= B + 4)
                    check("all factors low", all(low(f, N) for f in mono))
    # rem:tl5-hfg-powers: D Psi_B . D Psi_B' with |B| <= N-3 gives exactly n+3
    for n in range(0, N + 1):
        for b in range(0, min(n, N - 3) + 1):
            check("exact n+3", lP(("D", b)) + lE(("D", n - b)) == n + 3)

print("failures:", fails)
raise SystemExit(1 if fails else 0)
