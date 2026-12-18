import sys
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-U71-small.md"
s = open(P, encoding="utf-8").read()
E = []
def ed(old, new):
    E.append((old, new))

# m6: the definition of a base (lines 19-21)
ed("""A *base* is [[prop:iii-i8-4-1]] at a level in (2, 3) for a background of K⁺-order at least a♭_K, with its forward
solution. By [[lem:cs-iterations]] (b), with the count of Step 1 in the proof of [[lem:cs-rest]], a base with all its
rounds, steps and windows charged is charged at most R_base along every chain.""",
"""A *base* is [[prop:iii-i8-4-1]], with its forward solution, at a level in (2, 3) that it reaches from its α_0 by one
level step without transition face round, for a background of K⁺-order at least a♭_K. The bases used are that of
Step 1 of the proof of [[thm:iii-i14-3-1]] at α_1, at b also in [[prop:iii-i15-2-5]]; that of the proof of
[[thm:iii-i11-4-1]] at the α′ of [[def:cs-choices]] (f); and those of the proofs of [[lem:iii-i11-3-3]] and
[[lem:iii-i13-2-3]], whose admissible α′ we take below 2 + ε_g − 2ε, with one level step from an admissible
α_0 ∈ (2, α′), as those proofs and that of [[prop:iii-i8-4-1]] allow. Each of these levels is below
τ_0 = 2 + ε_g − 2ε, so its level step has no transition face round ((6) of Step 1 in the proof of [[lem:cs-rest]]). By
[[lem:cs-iterations]] (b), with the count of Step 1 in the proof of [[lem:cs-rest]], a base with all its rounds, steps
and windows charged is charged at most R_base along every chain.""")

# n1 support: upward closure of the order
ed("""than one positive number and ‖β‖_(j+D) is less than another, D being the d of [[thm:iii-j2-4-1]]. As the norms are
non-decreasing in the order and d_0 = d_* + D ([[lem:iii-j2-2-3]]), every condition of order at most d_* holds on the
ball ‖β‖_(d_0) < δ_𝔹 of [[thm:iii-j2-4-1]] once δ_𝔹 is small.""",
"""than one positive number and ‖β‖_(j+D) is less than another, D being the d of [[thm:iii-j2-4-1]]. As the norms are
non-decreasing in the order, a condition of order j has order j′ for every j′ ≥ j; and as d_0 = d_* + D
([[lem:iii-j2-2-3]]), every condition of order at most d_* holds on the ball ‖β‖_(d_0) < δ_𝔹 of [[thm:iii-j2-4-1]]
once δ_𝔹 is small.""")

# n1: (c) and (d) of the statement
ed("""point with parameter b ∈ ℬ̄_* included ([[prop:iii-i15-2-8]], [[prop:iii-i15-2-12]]), have order at most
2R_base + 16;""",
"""point with parameter b ∈ ℬ̄_* included ([[prop:iii-i15-2-8]], [[prop:iii-i15-2-12]]), have order 2R_base + 16;""")
ed("""of [[thm:iii-i14-3-1]] and [[prop:iii-i15-2-5]] has order at most ρ + 14, or ρ + R_base + 16 when it is read at a
reference point (0, p⃗_b) with b ≠ b₀;""",
"""of [[thm:iii-i14-3-1]] and [[prop:iii-i15-2-5]] has order ρ + 14, or ρ + R_base + 16 when it is read at a reference
point (0, p⃗_b) with b ≠ b₀;""")

# n2: (F1)
ed("""‖w − w′‖_j ≤ C_j‖β − β′‖_(j+5), h_tot(p⃗) being smooth in p⃗ and h_(b,rem)(q) linear in q and smooth in b, and
‖w_s‖_j ≤ C_j(‖β‖_(j+5) + ‖β′‖_(j+5)), this gives [[eq:uc-small-diff]].""",
"""‖w − w′‖_j ≤ C_j‖β − β′‖_(j+5), with C_j depending on a bound for ‖q′‖_(𝒬^(j+5)), as h_(b,rem)(q) is linear in q and
smooth in b and h_tot(p⃗) is smooth in p⃗, and ‖w_s‖_j ≤ C_j(‖β‖_(j+5) + ‖β′‖_(j+5)), this gives [[eq:uc-small-diff]].""")

# n3: (F2)
ed("""(A_β − A_β′)u, and is needed at the order ρ + 2, ρ the regularity of the seminorm. By the induction in the proof of""",
"""(A_β − A_β′)u, at a rotating b also through (L_(b₀) − L_b)u, whose coefficients are O(|b − b₀|), and is needed at the
order ρ + 2, ρ the regularity of the seminorm. By the induction in the proof of""")

# chapter 40 repair: the second seminorms in (c)
ed("""base map, from the forcing at the order of the seminorm plus 2 + R_base. So these norms are needed at regularities at
most 2R_base + 2. The bounds of (i) of [[prop:iii-i8-4-1]] and of [[lem:iii-i7-2-5]] (c) enter the conditions only as
bounds of solutions and parameters by the data of the step, which (F2) supplies. In these norms the proofs ask: bounds
of background terms by ‖h‖ + |p⃗ − p⃗_b| (or by ‖h‖), as in [[lem:iii-i8-2-6]] (b), [[lem:s21-motions-at-b]],
[[lem:iii-i15-2-7]] and (1) of the proof of [[prop:iii-i15-2-12]]; the counts""",
"""base map, from the forcing at the order of the seminorm plus 2 + R_base. So these norms are needed at regularities at
most 2R_base + 2. The bounds of (i) of [[prop:iii-i8-4-1]] and of (2) of the proof of [[prop:iii-i15-2-12]] are taken
in second norms, ‖·‖^+_(𝒴(α)) of [[sec:iii-i8-1]] and ‖·‖^+_𝒴, whose regularity exceeds that of a norm above by at most
2 + R_base: 2 for the count of Step 0, and R_base for the base map that bounds the solution. So they too are needed at
regularities at most 2R_base + 2. These bounds, and those of [[lem:iii-i7-2-5]] (c), enter the conditions only as
bounds of solutions and parameters by the data of the step, which (F2) supplies. In these norms, the second ones
included, the proofs ask: bounds of background terms by ‖h‖ + |p⃗ − p⃗_b| (or by ‖h‖), as in [[lem:iii-i8-2-6]] (b),
[[lem:s21-motions-at-b]], [[lem:iii-i15-2-7]] and (1) of the proof of [[prop:iii-i15-2-12]], and with ‖q‖ added in the
bound by which the proof of [[prop:iii-i15-2-5]] obtains [[eq:s25-motions-small]]; the counts""")

# n4
ed("""‖h‖ + |p⃗| of the direct bounds is such a bound, |p⃗| ≥ |b − b₀| being made small by the choice of ℬ_*, a condition on a
component of p⃗; R_q and Δ_q are bounded by C‖q‖ in this way ([[lem:iii-i14-2-3]], [[lem:iii-i14-2-4]]), q being a""",
"""‖h‖ + |p⃗| of the direct bounds is such a bound, as |p⃗| ≤ ‖β‖_0, its component |b − b₀| being also made small by the
choice of ℬ_*; R_q and Δ_q are bounded by C‖q‖ in this way ([[lem:iii-i14-2-3]], [[lem:iii-i14-2-4]]), q being a""")

# m2, m3, n7: (e)
ed("""*(e)* The orders of (a)–(c) are at most 2R_base + 16 = 2,871,940,942,598,941,194,134, which is less than T_12. Those of
(d) are at most ρ + 14 < T_12 + 14, and ρ + R_base + 16 ≤ C_lev + I_lev + R_base + 5 < T_12 + 14, as
X_12 = 51,246,486,662,857,739,996,772 exceeds R_base. So every order is at most D_*, and so is their largest, d_*. The
order m of the proof of [[lem:iii-k-2-3]] is the regularity ρ of the seminorm in which the proof of [[lem:iii-j2-2-3]]
asks R_j → 0, and that condition has the order m + 14 by (d); so m + 14 ≤ d_*. The integer:""",
"""*(e)* The orders of (a)–(c) are at most 2R_base + 16 = 2,871,940,942,598,941,194,134, which is less than T_12. Those of
(d) are at most ρ + 14 < T_12 + 14, or ρ + R_base + 16. Of the conditions of (d), one read at a reference point
(0, p⃗_b) with b ≠ b₀ occurs only at a level, where ρ ≤ C_lev − 11 + I_lev: Step 4′ is a step of [[thm:iii-i14-3-1]],
at b₀, and at a rotating b [[prop:iii-i15-2-5]] has no Step 4′ ([[sec:s23-base-points]]), its rotation coordinates
being the A_b read at the levels. So ρ + R_base + 16 ≤ C_lev + I_lev + R_base + 5 < T_12 + 14, as
X_12 = 51,246,486,662,857,739,996,772 exceeds R_base. The convention "h small" of [[sec:iii-i7-1]], which
[[sec:iii-i8-1]] and [[sec:iii-i9-1]] keep, and so do the base points of [[ch:s22]], and the convention "q small" of
[[sec:iii-i14-1]] each fix one order for all their uses: the largest of the orders that those uses ask. The uses lie
in the bases, at the levels and in Steps 4′ and 4, and each asks an order that (a)–(d) bound, by (F1) at the
regularity of its seminorm. So every order is at most D_*, and so is their largest, d_*. The order m of the proof of
[[lem:iii-k-2-3]] is the largest regularity ρ of the seminorms in which the proof of [[lem:iii-j2-2-3]] asks R_j → 0,
and the condition asked in that seminorm has an order at least m + 14 by (c) and (d); so m + 14 ≤ d_*. The integer:""")

# rem:uc-small-reading: the conventions are covered there too
ed("""point (0, p⃗_b). By (F1)–(F3) and the proof of (c) and (d), every order is then at most""",
"""point (0, p⃗_b). By (F1)–(F3) and the proofs of (c)–(e), every order is then at most""")

# m1: prop:uc-d-small names its reading
ed("""[[lem:iii-k-2-3]], with which that proof obtains [[eq:iii-j2-4-1]], and let d_* be the largest of the orders of
[[lem:uc-small-orders]]. Then:""",
"""[[lem:iii-k-2-3]], with which that proof obtains [[eq:iii-j2-4-1]], and let d_* be the largest of the orders of the
smallness conditions named in the proof of [[lem:iii-j2-2-3]], the fixed seminorms being those of
[[lem:uc-small-orders]] (d) or those of [[rem:uc-small-reading]]. Then:""")
ed("""(b) d_NM ≤ D_♭ + D_* + 1,038,326,399,999,940 = 26,192,562,436,216,086,593,489,752,012,524,648,819,225,884,778,644,
so d_NM < 2.6193·10⁴⁹, and N_NM = 21d_NM + 6 ≤ 550,043,811,160,537,818,463,284,792,263,017,625,203,743,580,351,530
< 5.5005·10⁵⁰;

(c) with D′_* of [[rem:uc-small-reading]] in place of D_*, d_NM ≤ D_♭ + D′_* + 1,038,326,399,999,940 =
52,385,124,872,431,314,948,189,146,848,603,890,726,471,509,831,693 < 5.2386·10⁴⁹, and N_NM < 1.10009·10⁵¹;""",
"""(b) for the fixed seminorms of [[lem:uc-small-orders]] (d), d_NM ≤ D_♭ + D_* + 1,038,326,399,999,940 =
26,192,562,436,216,086,593,489,752,012,524,648,819,225,884,778,644, so d_NM < 2.6193·10⁴⁹, and N_NM = 21d_NM + 6 ≤
550,043,811,160,537,818,463,284,792,263,017,625,203,743,580,351,530 < 5.5005·10⁵⁰;

(c) for those of [[rem:uc-small-reading]], d_NM ≤ D_♭ + D′_* + 1,038,326,399,999,940 =
52,385,124,872,431,314,948,189,146,848,603,890,726,471,509,831,693 < 5.2386·10⁴⁹, and N_NM < 1.10009·10⁵¹;""")
ed("""(c) is (b) with D′_*: D_♭ + D′_* =""", """(c) is (b) with D′_* ([[rem:uc-small-reading]]): D_♭ + D′_* =""")

# m5
ed("""of [[lem:uc-phi-loss]]); and through [[cor:iii-i-4-2]] at ℐ⁺, which asks the order 3 of h + h_rem(q) + h_tot(p⃗).""",
"""of [[lem:uc-phi-loss]]); and at ℐ⁺ through [[cor:iii-i-4-2]] for Φ(U) ([[thm:iii-j-2-4]]), which asks the order 3 of
h + h_rem(q) + h_tot(p⃗), and through [[cor:iii-c-5-3]] for Ψ(U) ([[lem:iii-k-2-2]] (c)), whose smallness is read at
an order at most 5 ([[prop:iii-c-4-4]]).""")

for old, new in E:
    n = s.count(old)
    if n != 1:
        print("COUNT", n, "for:", old[:90]); sys.exit(1)
    s = s.replace(old, new)
open(P, "w", encoding="utf-8").write(s)
print("applied", len(E))
