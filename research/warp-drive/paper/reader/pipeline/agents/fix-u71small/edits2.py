import sys
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-U71-small.md"
s = open(P, encoding="utf-8").read()
E = []
def ed(old, new): E.append((old, new))

ed("""regularity of its seminorm. So every order is at most D_*""", """regularity of its seminorm. So every order is at most D_*""")
ed("""X_12 = 51,246,486,662,857,739,996,772 exceeds R_base. The convention "h small" of [[sec:iii-i7-1]], which
[[sec:iii-i8-1]] and [[sec:iii-i9-1]] keep, and so do the base points of [[ch:s22]], and the convention "q small" of
[[sec:iii-i14-1]] each fix one order for all their uses: the largest of the orders that those uses ask. The uses lie
in the bases, at the levels and in Steps 4′ and 4, and each asks an order that (a)–(d) bound, by (F1) at the
regularity of its seminorm.""",
"""X_12 = 51,246,486,662,857,739,996,772 exceeds R_base. The convention "h small" of [[sec:iii-i7-1]], kept in
[[sec:iii-i8-1]], in [[sec:iii-i9-1]] and so at the base points of [[ch:s22]], and the convention "q small" of
[[sec:iii-i14-1]] each fix one order for all their uses: the largest of the orders that those uses ask. The uses lie
in the bases, at the levels and in Steps 4′ and 4, and each asks an order that (a)–(d) bound, by (F1) at the
regularity of its seminorm.""")

# Placement intro
ed("""changes from the largest of the losses of the three results to the largest of their d's, which [[prop:uc-d-small]]
bounds, and the following sentences of [[ch:explicit-constants]] change with it.""",
"""changes from the largest of the losses of the three results to the largest of their d's, which [[prop:uc-d-small]]
bounds, and the following sentences of [[ch:explicit-constants]] change with it; [[rem:uc-missing]] gains one sentence
(text 14).""")

# Replacement 1 (n6)
ed("""[[thm:ii-g-2-1]] is applied in the proof of [[thm:iii-k-3-2]] with N_NM = 21d_NM + 6, where d_NM is the largest of
the d's of [[lem:iii-k-2-2]], [[lem:iii-k-2-3]] and [[prop:iii-j2-4-3]]. Each of these is at least the loss of the
estimate of its result, that of [[lem:iii-k-2-3]], a construction, accounted by [[def:ec-accounted-loss]] and the other
two as their proofs fix them, and at least the orders at which its proof asks U small; for [[lem:iii-k-2-3]] these
contain d_* + D + d_Φ, with d_* of [[lem:iii-j2-2-3]], D the d of [[thm:iii-j2-4-1]] and d_Φ the loss of U ↦ Φ(U)
([[prop:uc-d-small]]). As (iii) of [[thm:ii-g-2-1]] asks [[eq:ii-g-2-4]] of the right inverse of [[lem:iii-k-2-3]],
whose loss is that of [[eq:iii-j2-4-2]], d_NM ≥ d_acc ([[thm:loss-d]]).""",
"""[[thm:ii-g-2-1]] is applied in the proof of [[thm:iii-k-3-2]] with N_NM = 21d_NM + 6, where d_NM is the largest of
the d's of [[lem:iii-k-2-2]], [[lem:iii-k-2-3]] and [[prop:iii-j2-4-3]], as [[prop:uc-d-small]] fixes them. Each of
these is at least the loss of the estimate of its result, that of [[lem:iii-k-2-3]], a construction, accounted by
[[def:ec-accounted-loss]] and the other two as their proofs fix them, and at least the orders at which its proof asks U
small; for [[lem:iii-k-2-3]] these include the order d′_0 ≥ d_* + D + d_Φ of its proof, with d_* of [[lem:iii-j2-2-3]],
D the d of [[thm:iii-j2-4-1]] and d_Φ the loss of U ↦ Φ(U). As (iii) of [[thm:ii-g-2-1]] asks [[eq:ii-g-2-4]] of the
right inverse of [[lem:iii-k-2-3]], whose loss is that of [[eq:iii-j2-4-2]], d_NM ≥ d_acc ([[thm:loss-d]]).""")

# Replacement 2 (line count; n6)
ed("""*2. In [[thm:loss-d]],* replace the three lines from""", """*2. In [[thm:loss-d]],* replace the four lines from""")
ed("""[[def:ec-accounted-loss]], and d_NM the loss with which the proof of [[thm:iii-k-3-2]] applies the Nash–Moser theorem
[[thm:ii-g-2-1]]: the largest of the d's of [[lem:iii-k-2-2]], [[lem:iii-k-2-3]] and [[prop:iii-j2-4-3]], each at least
the loss of its estimate, that of [[lem:iii-k-2-3]] accounted by [[def:ec-accounted-loss]], and the orders at which its
proof asks U small ([[prop:uc-d-small]]). Then [[thm:iii-j2-4-1]] and [[thm:iii-j2-4-2]] hold with d = d_acc,
[[thm:ii-g-2-1]] is applied at the regularity N_NM = 21d_NM + 6, d_NM ≥ d_acc, and:""",
"""[[def:ec-accounted-loss]], and d_NM the loss with which the proof of [[thm:iii-k-3-2]] applies the Nash–Moser theorem
[[thm:ii-g-2-1]]: the largest of the d's of [[lem:iii-k-2-2]], [[lem:iii-k-2-3]] and [[prop:iii-j2-4-3]] that
[[prop:uc-d-small]] fixes, each at least the loss of its estimate, that of [[lem:iii-k-2-3]] accounted by
[[def:ec-accounted-loss]], and the orders at which its proof asks U small. Then [[thm:iii-j2-4-1]] and [[thm:iii-j2-4-2]]
hold with d = d_acc, [[thm:ii-g-2-1]] is applied at the regularity N_NM = 21d_NM + 6, d_NM ≥ d_acc, and:""")

# Replacement 3 (n5)
ed("""the index sets. At the computational point [[thm:uc-integer]] evaluates every number of steps and every such count, and
[[prop:uc-d-small]] the orders at which the proof of [[thm:iii-k-3-2]] asks U small: d_acc and d_NM are at most an
integer below 1.57157 × 10⁵⁰, and N_NM at most one below 3.30029 × 10⁵¹.""",
"""the index sets. At the computational point [[thm:uc-integer]] evaluates every number of steps and every such count, and
[[lem:uc-small-orders]] and [[prop:uc-d-small]] the orders at which the proof of [[thm:iii-k-3-2]] asks U small: d_acc
and d_NM are at most an integer below 1.57157 × 10⁵⁰, and N_NM at most one below 3.30029 × 10⁵¹.""")

# Replacement 6 (n5)
ed("""at most 62N_Λ + 10 < 1.04·10¹⁵ ([[lem:uc-phi-loss]], [[lem:uc-lambda]]), that of [[lem:iii-k-2-3]] satisfies
[[eq:ec-upper]] in the form of [[lem:uc-dr]], and [[prop:uc-d-small]] bounds the orders at which these results ask U
small, and with them d_NM ([[thm:uc-integer]]). Given ε_K, the explicit part""",
"""at most 62N_Λ + 10 < 1.04·10¹⁵ ([[lem:uc-phi-loss]], [[lem:uc-lambda]]), that of [[lem:iii-k-2-3]] satisfies
[[eq:ec-upper]] in the form of [[lem:uc-dr]], and [[lem:uc-small-orders]] and [[prop:uc-d-small]] bound the orders at
which these results ask U small, and with them d_NM ([[thm:uc-integer]]). Given ε_K, the explicit part""")

# Replacement 13 (n6) and new replacement 14 (m4)
ed("""products ([[def:uc-choice]], [[def:cs-choices]]), d_acc and d_NM, the latter the d of [[thm:iii-k-3-2]] with the orders
at which it asks U small ([[prop:uc-d-small]]), are at most an integer below 1.57157 × 10⁵⁰, and N_NM at most one below
3.30029 × 10⁵¹ ([[thm:uc-integer]]). That parameter point lies outside the set on which [[thm:settling]]""",
"""products ([[def:uc-choice]], [[def:cs-choices]]), d_acc and d_NM, the latter the d of [[thm:iii-k-3-2]], at least the
orders at which its lemmas ask U small ([[prop:uc-d-small]]), are at most an integer below 1.57157 × 10⁵⁰, and N_NM at
most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). That parameter point lies outside the set on which [[thm:settling]]

*14. In [[rem:uc-missing]],* replace its last line, "the logarithmic orders that the level steps produce, which this
paper bounds only by k̄(λ) ([[rem:cs-sharpness]]).", by:

the logarithmic orders that the level steps produce, which this paper bounds only by k̄(λ) ([[rem:cs-sharpness]]). The
bound for d_NM rests in addition on the orders of the smallness conditions, which [[lem:uc-small-orders]] bounds for
the fixed seminorms of its (d), and [[rem:uc-small-reading]] for the larger ones that [[sec:iii-i8-1]] describes
([[prop:uc-d-small]]).""")

for old, new in E:
    n = s.count(old)
    if n != 1:
        print("COUNT", n, "for:", old[:90]); sys.exit(1)
    s = s.replace(old, new)
open(P, "w", encoding="utf-8").write(s)
print("applied", len(E))
