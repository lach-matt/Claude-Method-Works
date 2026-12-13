# The edits to proofs/P-APPC2.md, as exact (old, new) pairs; applied here to a copy only.
EDITS = [
# 1. marker lem-tl5-cip-axis (lines 136-139)
("""because 2P + Q = (1 + x)m and P + 2Q = (1 − x)n vanish at x = −1 and x = 1 and b = (1 − x²)s
([[pending:lem-tl5-cip-axis]]); its form is the double-null form, and the invariances hold for every metric of the
class. (b) Each correction is (v − 1/2)^κ times a smooth function, and m, n, s vanish for the seed. (c) is the
definition. ∎""",
"""because 2P + Q = (1 + x)m and P + 2Q = (1 − x)n vanish at x = −1 and x = 1 and b = (1 − x²)s
([[lem:tl5-cip-fields]], in the coordinates (u, v)); its form is the double-null form, and the invariances hold for
every metric of the class. (b) Each correction is (v − 1/2)^κ times a smooth function, and m, n, s vanish for the
seed. (c) is the definition. ∎"""),
# 2. marker appc-evolution-identity (lines 693-698): the remark reduced to its last two sentences
("""**Remark {#rem:appc-rhs-origin}** (What the sequence evaluates.) In exact arithmetic, with exact jets of a metric of the
class, X_R, X_m, X_n, X_W and X_s are the values of ∂_u∂_vR, ∂_u∂_vm, ∂_u∂_vn, ∂_u∂_vW and ∂_v²s determined by the five
equations f̃_11 − f̃_xx = 0, f̃_22 − f̃_xx = 0, f̃_xx = 0, f̃_ln = 0 and f̃_lx = 0 of [[eq:appc-regular]], the first two
divided by 1 + x and 1 − x, which divide them as polynomials [[pending:appc-evolution-identity]]. This is why a fixed
point of the cell maps approximates the solution of the characteristic problem. Neither the definition of ĝ nor its
certificate uses it.""",
"""**Remark {#rem:appc-rhs-origin}** (What the sequence evaluates.) The rule follows the characteristic problem through
(c), whose outputs X_R, X_m, X_n, X_W and X_s stand for ∂_u∂_vR, ∂_u∂_vm, ∂_u∂_vn, ∂_u∂_vW and ∂_v²s; this is why a
fixed point of the cell maps approximates the solution of the characteristic problem. Neither the definition of ĝ nor
its certificate uses it."""),
# 3. marker ref-ieee-754 (line 716)
("""defined these are the operations of the binary64 format of the IEEE standard [[pending:ref-ieee-754]], with rounding to""",
"""defined these are the operations of the binary64 format of the IEEE standard [IEEE19], with rounding to"""),
# 4. marker ref-fips-180-4 (line 871)
("""of the Secure Hash Standard [[pending:ref-fips-180-4]] applied to the sequence of its character numbers, one byte per""",
"""of the Secure Hash Standard [NIST15] applied to the sequence of its character numbers, one byte per"""),
# 5. markers lem-tl5-f3-residual and lem-tl5-l7-rates (lines 1207-1211)
("""every quantity that argument uses: the derivatives in (u, v, x) follow by [[eq:tl5-chain]] with the element's chart, and
the Lie derivatives of Ric(ĝ) along the commutation fields of the level-K estimate, weighted by μ^(|I|/2), are explicit
combinations of these derivatives, of f_ab themselves and of the fields' jets, as [[pending:lem-tl5-f3-residual]] states.
With the weight φ of the weighted norm, whose rates are those of [[pending:lem-tl5-l7-rates]], the target of element (i,
j) is""",
"""every quantity that argument uses: the derivatives in (u, v, x) follow by [[eq:tl5-chain]] with the element's chart, and
the Lie derivatives of Ric(ĝ) along the commutation fields of the level-K estimate, weighted by μ^(|I|/2), are bounded
on U_ij by explicit combinations of the suprema over U_ij of these derivatives and of the fields' jets
([[lem:tl5-hf-residual]], whose hypothesis on the f̃_ab holds by [[lem:appc-regular]]). With the weight φ of the
weighted norm, φ = Φ_o(τ₁) + Φ_i(τ₂) of [[prop:tl5-hf-linear]] for its admissible rates a_o, a_i ([[def:tl5-hf-norm]];
at level four those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfpsi4]]), the target of element (i, j) is"""),
]

REFS=[("- [IK03] A. Ishibashi, H. Kodama, *Stability of higher-dimensional Schwarzschild black holes*, Prog. Theor. Phys. 110",
"""- [IEEE19] Microprocessor Standards Committee of the IEEE Computer Society, *IEEE Standard for Floating-Point
  Arithmetic*, IEEE Std 754-2019 (revision of IEEE Std 754-2008), IEEE, Piscataway, NJ (2019).
  doi:10.1109/IEEESTD.2019.8766229"""),
("- [Poi02] E. Poisson, *A reformulation of the Barrabès–Israel null-shell formalism*, preprint (2002).",
"""- [NIST15] National Institute of Standards and Technology, *Secure Hash Standard (SHS)*, Federal Information
  Processing Standards Publication 180-4, U.S. Department of Commerce, Gaithersburg, MD (2015).
  doi:10.6028/NIST.FIPS.180-4""")]
