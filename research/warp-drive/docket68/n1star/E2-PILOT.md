# E2-PILOT -- E2 at one operator: □ on 5D Tangherlini, harmonic by harmonic, with explicit constants
*[Item 1033, which light is meant here. No sum here relies on light. Elsewhere the word means a ray or a cone at
light's pace. «photon sphere» is where a ray can circle the hole: geometry, no light needed. (`LIGHTKINDS-1033.md`)]*

Status: written (D350); section 3b added (D355) and verified (verifier 165, D356); section 3c added (D359), read by
verifier 167 (D362); section 3d (the band, computed) added (D371); section 3e (Lemma E2.8, a Morawetz bound for every
l ≥ 1 and every real σ, D379; read by verifier 175, D382) added; section 3f (Lemma E2.9 and the certificate:
every l ≥ 1, D384; read by verifier 176, D385: decimals rounded outward) added; section 3g (Lemma E2.8′, l = 0
certified, D387) added; section 3h (off the real axis, D394) added; section 3i (Corollary E2.11, one derivative, D404)
added; sections 1-3, 3d, 3g, 3h and 3i to be read.
Check scripts: `checks/e2pilot5.py` P1-P4 (computed), all pass, every control fails; the band: `checks/e2band5.py`;
E2.8: `checks/e2morawetz5.py` M1-M3; E2.9 and the certificate: `checks/e2certify5.py` C1-C5; l = 0:
`checks/e2lzero5.py` Z1-Z5; off the axis: `checks/e2cplx5.py` J1-J4; one derivative: `checks/e2h1_5.py` H1-H2.

EFFECTIVE-CONSTANTS.md section 5 (E2) asks, at Tangherlini, for certified lower bounds at each harmonic up to an
explicit cut-off and explicit coercivity beyond it, to replace the N1 constants at b_0; it calls E2 at one operator
"the first real test". The operator taken here is the one of III.D Proposition 6.2 (PART-III-D-GAUGEPOT.md:360), the
scalar wave operator □ on five-dimensional Schwarzschild-Tangherlini, whose proof of injectivity for Im σ ≥ 0, σ ≠ 0
goes harmonic by harmonic through an ODE fact (lines 378-389) and gives no number. This note makes that step
quantitative where it can be done by inequality alone, and says exactly what remains.

## 1. The radial problem

Mass μ, f := 1 − μ/r², r_* with dr_*/dr = 1/f (r_* → −∞ at the horizon r = √μ, r_* ~ r at infinity). For φ =
r^(−3/2) Φ(r_*) Y_l e^(−iσt), Y_l a harmonic of S³ with −ΔY_l = l(l+2) Y_l, □φ = g becomes

    −Φ'' + V_l Φ − σ² Φ = G,     V_l = f ((l(l+2) + 3/4)/r² + 9μ/(4r⁴)),     ' := d/dr_*,                    (1.1)

with G the corresponding component of the source times f r^(3/2) (computed, P1). V_l > 0 on r > √μ, V_l → 0
exponentially at the horizon and like (l(l+2) + 3/4)/r_*² at infinity, and

    I_l := ∫ V_l dr_* = ∫_(√μ)^∞ ((l(l+2) + 3/4)/r² + 9μ/(4r⁴)) dr = (l(l+2) + 3/2)/√μ                          (1.2)

(computed, P1). For each σ the solution space of the homogeneous equation (1.1) is spanned near each end by the
asymptotic solutions e^(±iσ r_*)(1 + o(1)), V_l being integrable in r_* at both ends (Volterra iteration, as in
III.D Proposition 6.2's proof). Let u_h be the solution with u_h = e^(−iσ r_*)(1 + o(1)) as r_* → −∞ (regular across
the future horizon) and u_∞ the one with u_∞ = e^(iσ r_*)(1 + o(1)) as r_* → ∞ (outgoing).

## 2. Off the real axis: uniform in l

**Lemma E2.1.** For Im σ > 0 and every l, the outgoing resolvent R_l(σ) of (1.1) on L²(dr_*) satisfies

    ‖R_l(σ)‖ ≤ 1/dist(σ², [0, ∞)),

that is ≤ 1/(2|Re σ| Im σ) when |Re σ| ≥ Im σ, and ≤ 1/|σ|² when |Re σ| < Im σ.

*Proof.* For Im σ > 0 the solution Φ = R_l(σ)G decays exponentially at both ends with Φ' (it is a multiple of u_h
near the horizon and of u_∞ near infinity, both e^(∓iσ r_*)-decaying), so pairing (1.1) with Φ̄ and integrating has no
boundary terms: ∫(|Φ'|² + V_l|Φ|²) − σ² ∫|Φ|² = ∫ G Φ̄. With V_l ≥ 0 the left side is ⟨(H − σ²)Φ, Φ⟩, H = −∂² + V_l ≥ 0
self-adjoint on L²(dr_*), so ‖Φ‖ ≤ ‖G‖/dist(σ², spec H) ≤ ‖G‖/dist(σ², [0, ∞)). The two cases are the distance of
σ² = (Re σ)² − (Im σ)² + 2i Re σ Im σ from the half-line: |Im σ²| if Re σ² ≥ 0, |σ²| otherwise. ∎

This is the trivial half of E2 and is uniform in l; it degenerates as Im σ → 0, where the content of Proposition 6.2
lies.

## 3. On the real axis: every harmonic, explicitly

**Lemma E2.2 (flux).** For real σ ≠ 0 write u_h = A e^(−iσ r_*) + B e^(iσ r_*) + o(1) as r_* → ∞. Then |A|² = 1 + |B|²,
and the Wronskian W := u_h u_∞' − u_h' u_∞ equals 2iσA. So |W| ≥ 2|σ|.

*Proof.* V_l is real, so Im(ū u') is constant for every solution u. For u_h it is −σ at −∞ and −σ|A|² + σ|B|² at +∞
(the cross terms give a real number, whose imaginary part is 0). W is constant; at +∞, with u_∞ = e^(iσ r_*), W =
(A e^(−iσ r_*) + B e^(iσ r_*)) iσ e^(iσ r_*) − (−iσA e^(−iσ r_*) + iσB e^(iσ r_*)) e^(iσ r_*) = 2iσA. ∎

**Lemma E2.3 (growth through the barrier).** For a solution u of the homogeneous equation and real σ ≠ 0 put E :=
|u'|² + σ²|u|². Then |E'| ≤ (V_l/|σ|) E. Hence

    |u_∞(r_*)|² ≤ 2 exp(|σ|⁻¹ ∫_(r_*)^∞ V_l),     |u_h(r_*)|² ≤ 2 exp(|σ|⁻¹ ∫_(−∞)^(r_*) V_l).

*Proof.* E' = 2Re(ū' u'') + 2σ² Re(ū u') = 2(V_l − σ²) Re(ū' u) + 2σ² Re(ū u') = 2V_l Re(ū' u), and 2|ū' u| ≤
|u'|²/|σ| + |σ||u|² = E/|σ|. Gronwall from the end where E → 2σ² (u_∞ at +∞, u_h at −∞), and σ²|u|² ≤ E. ∎

**Proposition E2.4 (the outgoing resolvent at harmonic l, real σ).** For real σ ≠ 0, every l and G ∈ L² with
compact support, the solution of (1.1) that is u_h-like at the horizon and outgoing at infinity is Φ(x) = ∫ K_l(x, y)
G(y) dy with K_l(x, y) = −u_h(min(x, y)) u_∞(max(x, y))/W (the minus sign because (1.1) is −Φ'' + (V_l − σ²)Φ = G;
corrected D352, a review finding; only |K_l| enters below) and

    |K_l(x, y)| ≤ |σ|⁻¹ exp(I_l/(2|σ|)),     I_l = (l(l+2) + 3/2)/√μ.

So for χ the indicator of an r_*-interval of length Λ, ‖χ R_l(σ) χ‖_(L²(dr_*) → L²(dr_*)) ≤ (Λ/|σ|) exp(I_l/(2|σ|)).

*Proof.* Variation of constants: with Φ := −W⁻¹(u_∞(x) ∫_(−∞)^x u_h G + u_h(x) ∫_x^∞ u_∞ G), Φ'' = (V_l − σ²)Φ − G,
and Φ has the two end behaviours; W ≠ 0 by Lemma E2.2. Lemma E2.3 at min(x, y) ≤ max(x, y): |u_h(min)|
|u_∞(max)| ≤ 2 exp((2|σ|)⁻¹(∫_(−∞)^(min) V_l + ∫_(max)^∞ V_l)) ≤ 2 exp(I_l/(2|σ|)), and |W| ≥ 2|σ|. The operator bound is
the Hilbert-Schmidt bound of a kernel bounded by that constant on a square of side Λ. ∎

This is III.D Proposition 6.2's injectivity at real σ, harmonic by harmonic, with a constant: the first N1 step of the
record turned into a number, by inequality alone. P2 checks the lemma's three ingredients against numerical solutions
for l ≤ 6 at four values of σ (it does not prove them).

## 3b. Uniformly in l (E2.5, D355)

Take σ > 0 (σ < 0 is the complex conjugate), an r_*-interval I = [α, β], and write q := V_l − σ², N := |u|² and
Q := Re(ū u') = N'/2 for a solution u of the homogeneous equation, so that Q' = |u'|² + qN.

**Lemma E2.5a (an energy monotone on each side of the barrier).** Put H := |u'|² + (σ² − V_l)|u|². Then H' = −V_l' N.
So H(u_h) ≤ 2σ² on every interval (−∞, t] on which V_l is non-decreasing, and H(u_∞) ≤ 2σ² on every [t, ∞) on which
V_l is non-increasing.

*Proof.* H' = 2Re(ū' u'') − 2qQ − V_l'N, and 2Re(ū' u'') = 2qQ. At the end where each is normalised, u_h ~ e^(−iσ r_*)
and u_∞ ~ e^(iσ r_*) together with their derivatives (the Volterra equation of section 1 and its derivative, whose
remainders are bounded by the tails of ∫V_l), and V_l → 0, so H → 2σ². ∎

For μ = 1, with L := l(l + 2) and g := (L + 3/4)/r² + 9/(4r⁴), one has −4g/r ≤ g' ≤ −2g/r, so V_l' = f'g + fg' (in r)
lies between (g/r³)(6 − 4r²) and (g/r³)(4 − 2r²): V_l increases in r for r² < 3/2 and decreases for r² > 2, for every l.

**Lemma E2.5b (the signs at the ends of I).** Let t_1 < α and t_2 > β be points with q(t_1) = q(t_2) = 0 and q ≥ 0 on
[t_1, t_2], with V_l non-decreasing on (−∞, t_1] and non-increasing on [t_2, ∞). Put A_− := ∫_(t_1)^α q^(1/2) dr_*,
A_+ := ∫_β^(t_2) q^(1/2) dr_*, and for t < t_1 < t_2 < t' with V_l(t) < σ² and V_l(t') < σ²

    B_−(t) := (2σ²/(σ² − V_l(t)))^(1/2) + √2 σ (t_1 − t),     B_+(t') := (2σ²/(σ² − V_l(t')))^(1/2) + √2 σ (t' − t_2).

Then Q(u_h)(α) ≥ 2σA_− − √2 σ B_−(t) and Q(u_∞)(β) ≤ √2 σ B_+(t') − 2σA_+.

*Proof* (u_h; u_∞ is the mirror image, with flux Im(ū_∞ u_∞') = +σ). On (−∞, t_1], σ² − V_l ≥ 0 and H ≤ 2σ² give
|u'|² ≤ 2σ² and (σ² − V_l)N ≤ 2σ²; and, N being positive because the flux is not zero, |(N^(1/2))'| = |Q|/N^(1/2) ≤
|u'| ≤ √2 σ. So N(t_1)^(1/2) ≤ B_−(t), while
|u'(t_1)|² = H(t_1) ≤ 2σ², and |Q(t_1)| ≤ N^(1/2)|u'| ≤ √2 σ B_−(t). On [t_1, α], |u'| ≥ |Im(ū u')|/|u| = σ N^(−1/2)
(Lemma E2.2's flux), so Q' ≥ σ²/N + qN ≥ 2σ q^(1/2). Integrate from t_1 to α. ∎

**Proposition E2.5.** If κ_I² := min_I q > 0, Q(u_h)(α) ≥ 0 and Q(u_∞)(β) ≤ 0 (by Lemma E2.5b it suffices that
A_− ≥ B_−(t)/√2 and A_+ ≥ B_+(t')/√2 for some t, t'), then ‖χ_I R_l(σ) χ_I‖_(L²(dr_*) → L²(dr_*)) ≤ 1/κ_I².

*Proof.* For G supported in I, Φ = R_l(σ)G is c_h u_h on (−∞, α] and c_∞ u_∞ on [β, ∞) (Proposition E2.4's formula).
Pairing −Φ'' + qΦ = G with Φ̄ over I: ∫_I (|Φ'|² + q|Φ|²) = Re ∫_I GΦ̄ + |c_∞|² Q(u_∞)(β) − |c_h|² Q(u_h)(α) ≤ ‖G‖ ‖Φ‖_I,
and the left side is at least κ_I² ‖Φ‖_I². ∎

**Corollary E2.6 (closed form; μ = 1, I the r_*-interval of r ∈ [1.2, 4]).** Let c := (15/16)(L + 3/4). The hypotheses
of Proposition E2.5 hold, and so ‖χ_I R_l(σ) χ_I‖ ≤ 1/((15/256)(L + 3/4) − σ²), whenever

- (i) (15/256)(L + 3/4) > σ² and (0.21/1.4641)(L + 3/4) > σ²;
- (ii) 0.32727 (0.120523 (L + 3/4) − σ²)^(1/2) > (2 + 1.1248 σ)/√2;
- (iii) c^(1/2) > 8σ and (√3/2) c^(1/2) ln(c^(1/2)/(8σ)) > (2 + 0.79217 (L + 1)^(1/2))/√2.

Each of (i)-(iii), once true, stays true as l grows. So with l_0(σ) the least l at which they hold, the bound holds
for every l ≥ l_0(σ). It equals (256/15)/(L + 3/4 − (256/15)σ²), asymptotically 17.07/L.

*Proof.* (i): min over [1.2, 4] of f/r² is f(4)/16 = 15/256 (f/r² rises to r = √2 and falls after), and V_l(1.1) ≥
(L + 3/4)f(1.1)/1.21 > σ², so t_1 lies at r < 1.1; t_2 lies at r > 4. (ii): on [1.1, 1.2], 1/f ≥ 1/f(1.2) = 3.2727 and
V_l ≥ (L + 3/4)f(1.1)/1.44, so A_− ≥ 0.32727(0.120523(L + 3/4) − σ²)^(1/2). Take t where V_l = σ²/2: on (1, 1.1],
d ln V_l/dr_* ≥ (6 − 4r²)/r³ ≥ 0.87152, so t_1 − t ≤ ln 2/0.87152 and B_−(t) ≤ 2 + 1.1248σ. (iii): for r ≥ 4, 1/f ≥ 1
and V_l ≥ c/r²; on [4, ρ], ρ := c^(1/2)/(2σ), q ≥ (3/4)c/r², so A_+ ≥ (√3/2)c^(1/2) ln(ρ/4). Take t' where V_l = σ²/2:
for r ≥ 4, |d ln V_l/dr_*| ≥ (2/r)(1 − 2/r²) ≥ 1.75/r and V_l ≤ (L + 1)/r², so r(t') ≤ (2(L + 1))^(1/2)/σ, t' − t_2 ≤
(ln 2/1.75) r(t') and B_+(t') ≤ 2 + 0.79217(L + 1)^(1/2). Monotonicity: the left sides of (i)-(ii) increase with L and
their right sides do not. Divide (iii) by (L + 3/4)^(1/2): the left side becomes (√3/2)(15/16)^(1/2) ln(c^(1/2)/(8σ)),
which increases, and the right side becomes (2(L + 3/4)^(−1/2) + 0.79217((L + 1)/(L + 3/4))^(1/2))/√2, which
decreases. ∎

**Computed (P3).** The closed form gives l_0 = 14, 19, 50 at σ = 0.3, 1, 3. Evaluating Proposition E2.5's conditions
by quadrature (A_±, and B_± minimised over sample points) gives them from l = 3, 7, 18 up to the closed-form l_0, and
the closed form gives them beyond. Against the numerical kernels of section 4 the end signs hold. The bound is within a
factor 2 of the measured norm (ratios 1.3 to 1.9). The rows (0.3, 8), (1, 8) and (1, 16) lie below the proved l_0;
there the bound rests on the hypotheses as computed by quadrature:

| σ | l | ‖χ_I R_l χ_I‖ (computed) | 1/κ_I² |
|---|---|---|---|
| 0.3 | 8, 16, 32 | 0.121, 0.0399, 0.0120 | 0.215, 0.0594, 0.0157 |
| 1.0 | 8, 16, 32 | 0.139, 0.0415, 0.0122 | 0.267, 0.0628, 0.0159 |
| 3.0 | 32 | 0.0135 | 0.0182 |

Control: 1/(4κ_I²) falls below the measured norm somewhere.

## 3c. Above the barrier (E2.7, D359)

**Lemma E2.7.** For every l, V_l has one maximum and no other critical point. If σ is real and σ² > V_max := max V_l,
then |u_h|² ≤ 2σ²/(σ² − V_max) and |u_∞|² ≤ 2σ²/(σ² − V_max) everywhere. Hence, for an r_*-interval I of length Λ,

    ‖χ_I R_l(σ) χ_I‖ ≤ Λ |σ|/(σ² − V_max).

*Proof.* With a := L + 3/4, b := 9/4 (μ = 1) and y := 1/r², r³V_l' (in r) is −2a + 4(a − b)y + 6by². That is a convex
quadratic with a negative value at y = 0, so it changes sign once on (0, 1): V_l rises, then falls.
- *Where V_l rises,* H = |u'|² + (σ² − V_l)|u|² is non-increasing (Lemma E2.5a), so H(u_h) ≤ 2σ² up to the peak.
- *Where V_l falls,* G := H/(σ² − V_l) satisfies G' = V_l'|u'|²/(σ² − V_l)² ≤ 0, because H' = −V_l'N and
  H − (σ² − V_l)N = |u'|².
- *So* on both sides N ≤ G ≤ 2σ²/(σ² − V_max) for u_h, and the mirror argument gives the same for u_∞.
- *The kernel* is then |K_l| ≤ |u_h||u_∞|/|W| ≤ σ/(σ² − V_max), since |W| ≥ 2σ, and the Hilbert–Schmidt bound on a
  square of side Λ follows. ∎

**Computed (P4).** One sign change of V_l' for l ≤ 40. On I (Λ = 3.74), against the numerical kernels: σ = 1, l = 0:
1.89 ≤ 7.57; σ = 3, l = 0, …, 4: 0.41, 0.42, 0.45, 0.51, 0.67 ≤ 1.32, 1.45, 1.72, 2.35, 4.44. Control: a tenth of the
bound fails. So above the barrier the constant is polynomial: Proposition E2.4's exp(I_l/(2σ)) is needed only for the
l with V_max ≥ σ² below l_0(σ): 5 ≤ l < 50 at σ = 3, by the proved thresholds. Of these, 12 ≤ l < 50 have κ_I² > 0 and
lack only the end signs; 5 ≤ l < 12 are those whose barrier top lies above σ² without covering I.

## 3d. The band between the two bounds, computed (D371)

At σ = 3, E2.7 covers l ≤ 4 (σ² > max V_l) and E2.5 covers l ≥ 50 (closed form), or l ≥ 18 by quadrature (computed).
For 5 ≤ l ≤ 17 only Proposition E2.4's constant holds, up to e^54. `checks/e2band5.py` computes the band with P2's
solver (r ∈ [1.2, 4], 161-point kernel; output `checks/e2band5_s3.out`, l = 0-25). Labels: computed, not certified.

| l | max V_l | κ_I² | ‖χ_I R χ_I‖ | 1/κ_I² | \|W\|/(2σ) | max \|u_h\|² on I |
|---|---|---|---|---|---|---|
| 4 | 6.47 | −7.54 | 0.672 | - | 1.01 | 2.22 |
| 5 | 9.22 | −6.90 | 1.132 | - | 1.46 | 11.6 |
| 6 | 12.47 | −6.14 | 0.983 | - | 10.4 | 737 |
| 8 | 20.47 | −4.26 | 0.725 | - | 1.42 × 10³ | 1.39 × 10⁷ |
| 11 | 36.22 | −0.57 | 0.287 | - | 4.72 × 10⁶ | 9.18 × 10¹³ |
| 12 | 42.47 | 0.90 | 0.193 | 1.116 | 8.29 × 10⁷ | 1.15 × 10¹⁶ |
| 17 | 81.22 | 9.98 | 0.0551 | 0.1002 | 3.74 × 10¹⁴ | 7.17 × 10²⁵ |
| 25 | 169.22 | 30.60 | 0.0225 | 0.0327 | 2.39 × 10²⁶ | 5.29 × 10⁴⁰ |

What it shows (computed):

- The norm peaks at l = 5, at 1.132: the harmonic whose barrier top, 9.22, is nearest σ² = 9, the trapping energy of
  this harmonic. It is at most 1.132 for every l ≤ 25, and falls like about 1/(l(l + 2)) beyond the band.
- Where E2.5's quantity applies (κ_I² > 0, l ≥ 12), the computed norm is below 1/κ_I² at every l, including
  12 ≤ l ≤ 17, where the proof's end-sign conditions fail. So a sharper Lemma E2.5b is consistent with the numbers.
- For 5 ≤ l ≤ 11 the barrier does not cover I (κ_I² ≤ 0). There max |u_h|² grows to 10¹⁴, but |W|/(2σ) grows in step,
  and the kernel u_h(x_<) u_∞(x_>)/W stays O(1).

**What a bound for the band must use (proposed, not proved).** Proposition E2.4 used only |W| ≥ 2|σ|. That is the only
place the e^54 enters. W = 2iσA, with |A|² = 1 + |B|² the transmission factor, and A carries the whole tunnelling
growth through the forbidden region F = {V_l > σ²}.

- A bound O(1) would bound |u_h(x)| above by |A| times the decay e^(−∫_x^(x_2) κ), with κ := (V_l − σ²)^(1/2), on F and
  to its right, and |u_∞(y)| by its mirror.
- Then for x ≤ y the kernel is at most e^(−∫_x^y κ) up to constants.
- On F, N = |u|² is convex (N″ = 2|u′|² + 2(V − σ²)N ≥ 0). With the energy H′ = −V′N and the flux this should give
  the two bounds without WKB asymptotics, as Lemma E2.5a does at the ends of I.
- Writing it, as Lemma E2.8, is the next step for the band.

## 3e. A Morawetz bound for every harmonic l ≥ 1 and every real σ (E2.8, D379)

**Lemma E2.8.** Let φ be smooth and increasing, with φ(±∞) = ±1 and φ′, φ″ → 0 at ±∞, and put w := −φV_l′ − ½φ‴
(derivatives in r_*). Suppose w ≥ 0 on ℝ, and let m′ := min_I φ′, M′ := max_I φ′ and w_I := min_I w > 0. For real
σ ≠ 0 and f ∈ L²(I), let u := R_l(σ)f be the outgoing solution, u ~ c_± e^(±iσr_*) at ±∞. Then

    2 ∫ φ′|u′|² + ∫ w|u|² = Re ∫ f (2φū′ + φ′ū) + 2σ²(|c_+|² + |c_−|²),                                   (3.4)

    ‖χ_I R_l(σ) χ_I‖ ≤ B_l(σ) := ((2/m′ + (M′ + 2|σ|)²/w_I)/w_I)^(1/2).

*Proof.*

- Multiply −u″ + (V_l − σ²)u = f by 2φū′ + φ′ū, take real parts and integrate. The integrand on the right of (3.4)
  minus the one on the left is an exact derivative (M1, exact). Its limits at ±∞ give −2σ²(φ(∞)|c_+|² −
  φ(−∞)|c_−|²) = −2σ²(|c_+|² + |c_−|²), since V_l → 0 and u′ ∓ iσu → 0 there. That is (3.4).
- The flux identity σ(|c_+|² + |c_−|²) = −Im ∫ f ū bounds the last term by 2|σ| ‖f‖ ‖u‖_I.
- Both integrands on the left are ≥ 0, so drop them off I. With X := ‖u′‖_I, Y := ‖u‖_I and |φ| ≤ 1,
  2m′X² + w_I Y² ≤ ‖f‖ (2X + (M′ + 2|σ|) Y).
- By Cauchy-Schwarz, (2m′X² + w_I Y²)^(1/2) ≤ ‖f‖ (2/m′ + (M′ + 2|σ|)²/w_I)^(1/2), and Y ≤ B_l(σ) ‖f‖. ∎

**Instantiated (`checks/e2morawetz5.py` M1-M3; M1 exact, M2-M3 computed in floating point, not certified).**

- Take φ := tanh((r_* − x_p)/s), x_p the peak of V_l. Then −φV_l′ ≥ 0, since V_l rises and then falls (E2.7), and
  −½φ‴ = s^(−3) > 0 at the peak.
- Near the horizon V_l′ decays like e^(2r_*) and φ‴ like e^(2r_*/s), so w ≥ 0 needs s ≤ 1; at s = 1 it is a
  comparison of constants, which s = 1 passes at l = 1 (verifier 175). The control s = 1.5 fails.
- Beyond the grid (r_* < −59 or r_* > 120) the tails are asymptotic. On the left, the ratio of ½|φ‴| to −φV_l′ is
  K e^(2r_*(1/s − 1))(1 + O(e^(2r_*))), which decreases to 0 for s < 1; the instrument checks it is at most 1 and
  decreasing on [−59, −20]. On the right, −φV_l′ ~ 2a/r_*³ against |φ‴| ~ e^(−2r_*/s).
- At l = 0, no s in [0.2, 0.98] gives w ≥ 0. For 1 ≤ l ≤ 30, s = 0.98 does; for l ≥ 6 the minimum of w on I is at the
  peak, w_I = s^(−3) = 1.0625.

| l | 1 | 2 | 3 | 4 | 5 | 6 | 10 | 17 | 25 |
|---|---|---|---|---|---|---|---|---|---|
| B_l(3) | 253 | 53.3 | 35.5 | 26.6 | 21.35 | 19.5 | 19.3 | 19.2 | 19.2 |
| computed norm (`checks/e2band5_s3.out`) | 0.423 | 0.451 | 0.508 | 0.672 | 1.132 | 0.983 | 0.421 | 0.0551 | 0.0225 |

At the other frequencies of section 4's table (B_l(σ) against the computed norm):

| l | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| σ = 0.3 | 132 / 1.66 | 43.4 / 0.79 | 24.3 / 0.33 | 18.3 / 0.12 | 18.1 / 0.040 |
| σ = 1 | 155 / 3.00 | 44.9 / 1.96 | 24.6 / 0.55 | 18.4 / 0.14 | 18.3 / 0.042 |

For l ≥ 6, B_l(1) ≈ 18.3 and B_l(10) ≈ 26.8 (`--table 30`). A hundredth of B_5(3) is below the computed norm, so the
comparison is not vacuous. The selftest checks l ≤ 25 at σ = 3; `--table` extends the constants to l = 30.

What it gives:

- *The band.* For 5 ≤ l ≤ 17 at σ = 3, where only Proposition E2.4's e^54 held, B ≤ 21.3. That is within a factor of
  about 19 of the computed norm at the barrier-top harmonic l = 5. At large l the bound is loose by up to about 10³.
  There E2.5's 1/κ_I² is the better one where it is a bound: proved from l_0(σ) (50 at σ = 3), and by quadrature from
  18 (computed); at 12 ≤ l ≤ 17 it is not a bound (section 3d).
- *In σ.* B_l is uniform on compact sets of real σ ≠ 0, and grows linearly in |σ|. As σ → 0 it stays bounded,
  B_l(0+) = ((2/m′ + M′²/w_I)/w_I)^(1/2): 126 at l = 1, about 18.1 for l ≥ 6. It does not degenerate at the
  barrier-top energy σ² = max V_l of a single harmonic.
- *In l.* For 6 ≤ l ≤ 30 the constants are nearly constant: they depend on l only through x_p, which tends to the
  photon sphere. Beyond l = 30 this is expected, as −φV_l′ grows like l², but the instrument does not compute it;
  verifier 175's scans at l = 60, 100 and 200 also give w ≥ 0.
- *With E2.5 and E2.7,* every harmonic 1 ≤ l ≤ 30 now has an explicit bound at every real σ ≠ 0 (computed
  constants), and every l ≥ l_0(σ) one by E2.5 (proved). At σ = 3 that leaves 31 ≤ l ≤ 49 with Proposition E2.4's
  constant, or E2.5 by quadrature from l = 18 (computed). A proof of w ≥ 0 for large l, with a finite check below
  it, would close that gap (verifier 175's A1); Lemma E2.9 closes it (section 3f, D384). For l = 0, E2.7 holds for
  σ² > max V_0 and Proposition E2.4 otherwise.

What it does not give:

- a certificate: w ≥ 0 and the constants are checked on a grid, and an interval-arithmetic check per l is a finite
  step (answered in section 3f, D384);
- l = 0, and l > 30 in the instrument (l > 30 answered in section 3f, l = 0 in section 3g);
- a good constant: B is dominated by the cut-off term 2/m′, where m′ = φ′ at the end r = 4 of I is about 0.0058. As
  σ → 0 that term is almost all of B_l² w_I, and m′ decays like e^(−2Λ/s) as I lengthens, so the bound is
  exponentially poor in the length of I;
- uniformity in σ: B_l grows linearly in |σ|, the price of bounding the flux term 2σ²(|c_+|² + |c_−|²) by
  2|σ|‖f‖‖u‖_I, not a trapping effect; the constants are nearly uniform in l;
- the record's norms (section 4), or Im σ > 0.

## 3f. Every harmonic l ≥ 1, certified (E2.9, D384)

E2.8 needs only w ≥ 0 on ℝ for some multiplier; its centre need not be the peak of V_l. Fix it at the photon sphere.

**Lemma E2.9.** Let φ_* := tanh((r_* − x_*)/s), x_* := r_*(√2), and write V_l = aU + bQ with U := f/r², Q := f/r⁴,
a = l(l + 2) + 3/4, b = 9/4. Then, with y = 1/r² and derivatives in r_*,

    U′ = (2f/r³)(2y − 1),    Q′ = (2f/r³) y(3y − 2),    w_l := −φ_*V_l′ − ½φ_*‴ = w_1 + (a − a_1)(−φ_*U′),

and −φ_*U′ ≥ 0 on ℝ. So w_l ≥ w_1 for every l ≥ 1, and min_I w_l ≥ min_I w_(l_0) for every l ≥ l_0. As m′ and M′ do
not depend on l, B_l(σ) ≤ B_(l_0)(σ) for every l ≥ l_0.

*Proof.* U = (1 − y)y and Q = (1 − y)y², with dy/dr = −2/r³ and d/dr_* = f d/dr, give U′ and Q′. U′ changes sign
exactly at y = ½, that is r = √2, where φ_* does, and the two have opposite signs on each side. w_l is affine in a with
slope −φ_*U′. ∎

**Certified (`checks/e2certify5.py` C1-C5; interval arithmetic, mpmath.iv at 30 digits, with outward rounding).** s =
49/50.

- *C1.* w_1 ≥ 0 on r_* ∈ [x(t = −120), x(r = 120)], t := ln(r − 1), by adaptive bisection in t (445 enclosures
  evaluated, 223 pieces accepted): every accepted piece's enclosure of w_1 has a non-negative lower end, and the
  pieces cover the range exactly, their endpoints carried at the intervals' own 103 bits. Away from the centre, sech²
  is computed from e^(−2|z|), as 1 − tanh² cancels below 30 digits there.
- *C2, the tails.* Below that range, ½|φ_*‴| ≤ (8/s³)e^(2z) and −φ_*V_1′ ≥ tanh|z_L| C e^(2r_*), with
  C = 8(a + b)(1 − 6e_L)e^(−2r_L)/r_L⁵ (using a ≥ b, true at l = 1). So the ratio is at most K e^(2r_*(1/s − 1)),
  which decreases toward the horizon as s < 1; at the left end it is ≤ 0.03913. Above the range, the ratio is at most
  (8/s³)e^(−2z)(r_* + d_R)³/(2a c_R tanh z_R), decreasing once r_* + d_R > 3s/2; at the right end it is
  ≤ 2.61 × 10⁻¹⁰⁰. With E2.9, w_l ≥ 0 on ℝ for every l ≥ 1.
- *C3, C5, the constants.* m′ ≥ 0.005793 (an end of I) and M′ ≤ 1/s = 1.02041. Certified lower bounds for min_I w_l,
  with φ_* (C3) or with φ centred at a float near V_l's own peak (C5, certified the same way, w_l ≥ 0 on ℝ included),
  give the upper bounds below, every decimal rounded outward from the enclosure (upper bounds up, lower bounds down,
  D385). For l ≥ 6 the row is E2.9's bound with l_0 = 6, min_I w_6 ≥ 1.0610. At l = 1 the photon-sphere centre gives
  only min_I w_1 ≥ 2.645 × 10⁻⁵ from C3's 2000 fixed pieces, coarse where w_1 is small (point values put the minimum
  near 1.5 × 10⁻³ at r ≈ 2.19), so B_1(3) ≤ 2.66 × 10⁵ there; the peak centre (C5) gives the row below. At l = 2-5
  C3 is the better of the two.

| l | multiplier | B_l(0+) | B_l(1) | B_l(3) | B_l(10) |
|---|---|---|---|---|---|
| 1 | peak (C5) | 129.7 | 160.4 | 264.5 | 708.9 |
| 2 | φ_* (C3) | 40.03 | 42.09 | 51.12 | 104.2 |
| 3 | φ_* (C3) | 29.61 | 30.46 | 34.39 | 60.62 |
| 4 | φ_* (C3) | 23.54 | 23.97 | 26.02 | 40.96 |
| 5 | φ_* (C3) | 19.55 | 19.80 | 20.99 | 30.30 |
| every l ≥ 6 | φ_* (C3, E2.9) | 18.07 | 18.27 | 19.22 | 26.80 |

D384 printed this table, m′ and the left ratio rounded to nearest, which put some printed bounds below the certified
ones (m′ ≥ 0.005794 against 0.0057939…, B_6(3) ≤ 19.21 against 19.2122…); verifier 176 found it (D385).

At every real σ ≠ 0, B_l(σ) ≤ ((2/m′ + (M′ + 2|σ|)²/w_l)/w_l)^(1/2) with these certified m′, M′ and w_l.

- *C4, controls.* With the centre moved to r = 1.6, −φU′ < 0 at r = 1.5, so the monotonicity fails. With s = 3/2 the
  left tail's exponent 2(1/s − 1) is negative, so the bound grows toward the horizon. And C1's bisection itself fails
  where it must: at l = 0 with φ_* (w_0 ≤ −0.01125 at t = 0.8, certified) and at l = 1 with s = 3/2 (w_1 ≤ −0.004912
  at t = −8).

What this gives: for every harmonic l ≥ 1 and every real σ ≠ 0, an explicit bound for ‖χ_I R_l(σ) χ_I‖, certified,
and uniform in l ≥ 6. In particular E2.8's "1 ≤ l ≤ 30, computed" (section 3e) becomes "every l ≥ 1, certified", and
the band at σ = 3 has the certified bound 20.99 for 5 ≤ l ≤ 17.

What it does not give:

- l = 0: with the photon-sphere centre w_0 < 0 near r ≈ 3.2 (w_0 ≤ −0.01125 at t = 0.8, certified), where −½φ_*‴ < 0
  and a = 3/4 makes −φ_*V_0′ too small to absorb it; the left tail's proof also needs a ≥ b, false there; and every
  peak-centred s failed too (section 3e); answered in section 3g, which adds a Lagrangian term to the multiplier;
- constants away from I = {r ∈ [1.2, 4]} and s = 49/50: both are fixed here;
- a sharp constant: the cut-off term 2/m′ still dominates, and the growth in |σ| is the flux step's (section 3e);
- the correctness of mpmath.iv itself, which the certificate assumes;
- the record's norms (section 4), or Im σ > 0.

## 3g. The harmonic l = 0, certified (E2.8′, D387)

No tanh multiplier tried gives w_0 ≥ 0 (sections 3e-3f), so the multiplier takes one more term.

**Lemma E2.8′.** Let φ be as in Lemma E2.8, and let q ∈ C² with q ≥ 0 and q, q′ → 0 at ±∞. For u the outgoing solution
of −u″ + (V − σ²)u = f, f ∈ L²(I), σ real and nonzero,

    2 ∫ (φ′ − q)|u′|² + ∫ W_q |u|² + 2σ² ∫ q|u|² = Re ∫ f (2φū′ + (φ′ − 2q)ū) + 2σ²(|c_+|² + |c_−|²),
    W_q := −φV′ − ½φ‴ + q″ − 2qV.

If φ′ − q ≥ 0 and W_q ≥ 0 on ℝ, and m′ := min_I (φ′ − q) > 0 and w_I := min_I W_q > 0, then
‖χ_I R(σ) χ_I‖ ≤ ((2/m′ + (M′ + 2|σ|)²/w_I)/w_I)^(1/2), with M′ := max_I |φ′ − 2q|.

*Proof.* The identity is E2.8's with −2qū added to the multiplier. The added term contributes
Re ∫ f(−2qū) = −2∫ q|u′|² + ∫ q″|u|² − 2∫ q(V − σ²)|u|², by two integrations by parts. Its boundary terms
q(|u|²)′ − q′|u|² vanish at ±∞ because q, q′ → 0 and u and u′ are bounded. The flux identity
σ(|c_+|² + |c_−|²) = −Im ∫ f ū is unchanged. On the left, the σ²q term is nonnegative and is dropped, and the
integrands outside I are nonnegative. The pairing on the right is at most ‖f‖(2‖u′‖_I + M′‖u‖_I). So E2.8's algebra
applies with m′, M′ and w_I as defined. ∎

**Certified (`checks/e2lzero5.py` Z1-Z5; interval arithmetic as in section 3f).**

- *The multiplier.* φ = tanh((r_* − x_c)/s), s = 49/50, x_c = r_*(√2) − 3/10. q = Σ_k c_k sech²((r_* − x_k)/κ_k) is a
  sum of 43 bumps. The x_k lie on a lattice of 1/4 about the photon sphere, κ_k ∈ {3/10, 1/2, 9/10}·s, and the
  c_k ≥ 0 are rounded to four digits.
  - The c_k came from a linear program over that dictionary: maximise min_I W_q subject to W_q ≥ φ′/30 and q ≤ φ′/2 on
    a grid.
  - The certificate checks this q, not the program.
  - Each κ_k < s, so q decays faster than φ′ at both ends.
- *Z1.* The identity, as an exact derivative (sympy). With q″ entering at −1 it fails.
- *Z2.* W_q ≥ 0 (4669 enclosures) and φ′ − q ≥ 0 (155 enclosures) on t ∈ [−120, ln 119], by adaptive bisection.
- *Z3, the tails.*
  - *Below the range.* Every bump is past its inflection, so q″ ≥ 0, and W_q ≥ −φV′(1 − ρ_3 − ρ_q).
    - ρ_3 ≤ K e^(2r_*(1/s − 1)) as in section 3f. Its V′ bound now uses a(2y − 1) + by(3y − 2) ≥ (a + b) − e(4a + 8b),
      which holds for every a, b > 0; section 3f's a ≥ b fails at l = 0.
    - ρ_q := 2qV/(−φV′) is at most a sum of exponentials, each increasing in r_*.
    - Certified: ρ_3 + ρ_q ≤ 0.145 at the end of the range, and q/φ′ ≤ 2.32 × 10⁻⁶ (increasing in r_*).
  - *Above it.* ρ_3 + ρ_q ≤ 7.03 × 10⁻¹⁰⁰ and q/φ′ ≤ 1.32 × 10⁻¹⁷, both decreasing in r_*.
- *Z4, the constants.* Over 2000 pieces of I: min_I W_q ≥ 0.02886, m′ ≥ 0.002580, M′ ≤ 0.3809. So
  B_0(0+) ≤ 164.5, B_0(1) ≤ 183.5, B_0(3) ≤ 275.2 and B_0(10) ≤ 725.0. B is computed from the enclosures, not from
  the four-digit constants, which give the slightly larger 275.218 at σ = 3 (verifier 177, D391).
- *Z5, controls.* Without q, w_0 ≤ −0.1775 at t = −0.04 (certified). With q″ entering at −1, the bisection fails and
  W ≤ −0.490 at t = −0.12.

What this gives: with section 3f, every harmonic l ≥ 0 has a certified bound for ‖χ_I R_l(σ) χ_I‖ at every real σ ≠ 0.
B_0(3) ≤ 275.2, and the l ≥ 1 bounds are section 3f's. The same Lagrangian term with an asymmetric φ (width s_L < 1
toward the horizon, wider outside) gives B_1(3) ≈ 86 against 264.5 (computed, not certified, D387).

What it does not give: a sharp constant (m′ is small, so the cut-off term dominates as before); constants away from
I and s = 49/50; and the record's norms (section 4) or Im σ > 0.

## 3h. Off the real axis (E2.10, D394)

**Lemma E2.10.** Let σ have Im σ > 0, write σ² = a + ib, and let φ, q be as in Lemma E2.8′ (q = 0 is Lemma E2.8).
Then the bounds of sections 3e-3g hold with 2|σ| replaced by 4|σ| + 2 max q:

    ‖χ_I R(σ) χ_I‖ ≤ B⁺(σ) := ((2/m′ + (M′ + 4|σ| + 2 max q)²/w_I)/w_I)^(1/2),

with the same m′, M′ and w_I. When q = 0 (every l ≥ 1), or when a ≥ 0, the term 2 max q may be dropped (D398).

*Proof.* For Im σ > 0 the outgoing solution u = R(σ)f, f ∈ L²(I), decays exponentially at both ends, so every
boundary term vanishes and there is no flux term.
- *The identity.* The identity of E2.8′, computed with complex σ² (`checks/e2cplx5.py` J1, exact), is

      2∫(φ′ − q)|u′|² + ∫W_q|u|² + 2a∫q|u|² = Re∫f(2φū′ + (φ′ − 2q)ū) − 2b∫φ Im(u ū′).

- *The energy identity* (J2) integrates to ∫fū = ‖u′‖² + ∫V|u|² − σ²‖u‖², norms over ℝ. Its imaginary part gives
  |b|‖u‖² ≤ ‖f‖‖u‖_I. Its real part, with V ≥ 0, gives ‖u′‖² ≤ ‖f‖‖u‖_I + a₊‖u‖², a₊ := max(a, 0).
- *The new term.* Since |φ| ≤ 1, |2b∫φ Im(u ū′)| ≤ 2|b|‖u‖‖u′‖. This is at most
  2|b|‖u‖(‖f‖‖u‖_I)^(1/2) + 2|b| a₊^(1/2)‖u‖², hence at most 2(|b|^(1/2) + a₊^(1/2))‖f‖‖u‖_I. Here
  |b|^(1/2) = (2|Re σ| Im σ)^(1/2) ≤ |σ| and a₊^(1/2) ≤ |Re σ| ≤ |σ|, so the term is at most 4|σ|‖f‖‖u‖_I.
- *The q-term.* If a ≥ 0, 2a∫q|u|² ≥ 0 and is dropped. If a < 0, the real part of the energy identity gives
  |a|‖u‖² ≤ ‖f‖‖u‖_I, so the term, moved to the right, is at most 2 max q ‖f‖‖u‖_I (D398).
- *The rest.* The rest is E2.8's algebra, with 4|σ| + 2 max q where the flux step gave 2|σ|. ∎

So the real-axis bounds are stable under Im σ > 0: B⁺ is continuous in σ and bounded on compact sets of
{Im σ ≥ 0, σ ≠ 0}, for every l ≥ 0. At l = 0, max q ≤ Σ_k c_k = 0.6500188621 for section 3g's 43 bumps (sech² ≤ 1).
As Im σ → 0 the constant tends to B⁺, not to B; the factor 2 is the price of bounding the b-term by global norms.
Lemma E2.1's degeneration as Im σ → 0 is not needed.

*Computed (J3; floating point, not certified).* At l = 1 and σ = 3 + iη, by finite differences on r_* ∈ [−80, 120],
the cut-off norm is 0.297, 0.224, 0.145, 0.081 at η = 0.25, 0.5, 1, 2. That is below B⁺ (451-528, with C5's l = 1
constants recomputed), and below the self-adjoint bound 1/|Im σ²| (0.667-0.083), an independent check of the solver.
At η = 0.25 a twice finer grid changes it by 3 × 10⁻⁵ (0.29717 → 0.29714; D402). On the real axis the computed norm
at σ = 3 is 0.42 (section 4's table). At l = 0 (J4, D398) the norm is 0.183, 0.594 and 0.224 at σ = 1 + 2i, 0.5 + i
(a < 0) and 2 + i (a > 0). That is below B⁺ with section 3g's certified constants and Σ c_k (269-403; at 2 + i, B⁺
without the q-term, 362.3, as the lemma allows there, D402), and below 1/dist(σ², [0, ∞)).

## 3i. One derivative, uniformly in l (E2.11, D404)

The identity (3.4) bounds more than ‖u‖_I: its left side holds ‖u′‖_I, and by Lemma E2.9's split it holds the
angular part too, with a weight that vanishes at the photon sphere.

**Corollary E2.11 (deduced).** Let l ≥ 1, σ ≠ 0 real, f ∈ L²(I) and u = R_l(σ)f. Put ψ := −φ_*U′ ≥ 0 (Lemma E2.9),
which vanishes on ℝ only at the photon sphere r = √2, to second order. Let B_l(σ) be any bound of ‖χ_I R_l(σ) χ_I‖
(section 3f's table), m′, M′ those of φ_*, and a = l(l + 2) + 3/4, a_1 = 15/4. Then

    ‖u′‖_I ≤ X_l(σ) ‖f‖,                 X_l := (1 + (1 + 2m′(M′ + 2|σ|) B_l)^(1/2)) / (2m′),
    (a − a_1) ∫_I ψ |u|² ≤ K_l(σ) ‖f‖²,   K_l := 2X_l + (M′ + 2|σ|) B_l.                                      (3.9)

For Im σ > 0 the same holds with 4|σ| for 2|σ| (Lemma E2.10). At l = 1, where a = a_1, the angular part is
3‖u‖²_I ≤ 3B_1²‖f‖² directly.

*Proof.* Take φ = φ_* in (3.4). By Lemma E2.9, w_l = w_1 + (a − a_1)ψ, and w_1 ≥ 0 on ℝ (C1-C2). Dropping the
non-negative integrands off I, and w_1 on I, leaves 2m′X² + (a − a_1)∫_I ψ|u|² ≤ ‖f‖(2X + (M′ + 2|σ|)Y), with
X := ‖u′‖_I and Y := ‖u‖_I ≤ B_l‖f‖ (any valid bound for Y serves, whichever multiplier gave it). So 2m′X² − 2‖f‖X −
(M′ + 2|σ|)B_l‖f‖² ≤ 0, which gives X ≤ X_l‖f‖, and then the second bound. Off the axis, Lemma E2.10's form of (3.4)
has the same left side and the right side with 4|σ|. ∎

**Computed (`checks/e2h1_5.py` H1-H2).**

- *H1 (exact, square roots rounded up).* At σ = 3 and every l ≥ 6, from C3's m′ ≥ 0.005793, M′ ≤ 1.02041 and
  min_I w_6 ≥ 1.0610: B_6 ≤ 19.214, ‖u′‖_I ≤ 224.5‖f‖, and l(l + 2)∫_I ψ|u|² ≤ a K/(a − a_1) ≤ 632.6‖f‖² (the
  largest over l ≥ 6 is at l = 6, as a/(a − a_1) decreases).
- *H2 (floating point, not certified).* At l = 6 and σ = 3 + 0.25i the operator norms of f ↦ u′|_I and of
  f ↦ (aψ)^(1/2) u|_I, from e2cplx5's finite-difference resolvent, are 0.752 and 0.795, against the bounds with 4|σ|,
  265.4 and 29.7; u′ by a forward difference gives 0.7545, an independent derivative (D405). ψ on I lies in
  [0, 0.073], vanishing at √2 ∈ I; 1.3 × 10⁻⁵ is its minimum on the grid.
- *Control.* Centred 0.3 off the photon sphere, ψ takes negative values (down to −5.2 × 10⁻³), so the split
  w_l ≥ w_1, and with it the bound uniform in l, fails.
- *H3, every l at σ = 3 (exact, D409).* With section 3f's certified B_l(3), in the table below. The angular bound A_l
  is l(l + 2)K_l/(a − a_1) for l ≥ 2, and 3B_1² at l = 1, where a = a_1. C_l² := X_l² + A_l.

  | l | 1 | 2 | 3 | 4 | 5 | ≥ 6 |
  |---|---|---|---|---|---|---|
  | B_l(3) | 264.5 | 51.12 | 34.39 | 26.02 | 20.99 | 19.22 |
  | X_l (‖u′‖_I/‖f‖ ≤) | 495.9 | 282.4 | 254.6 | 238.7 | 228.4 | 224.5 |
  | A_l | 209,881 | 1,478 | 939 | 755 | 661 | 623 |
  | C_l² | 455,746 | 81,191 | 65,709 | 57,723 | 52,794 | 51,017 |

  Summed over the harmonics, which are orthogonal on S³, for f with no l = 0 harmonic (then u has none):
  ‖∂_(r_*) u‖²_I + Σ_l l(l + 2)∫_I ψ|u_l|² ≤ C²‖f‖² with C ≤ 675.1 at σ = 3, the angular part unweighted at l = 1.
  The constant is set by l = 1, where B_1 is large. Corollary E2.11 is for l ≥ 1 (restriction added D413, verifier
  181); Corollary E2.11′ below gives l = 0. The table's entries are upper bounds rounded up (D413; before, several were
  rounded to nearest and sat below the exact value, e.g. X_1 495.8 < 495.848).

**Corollary E2.11′ (l = 0; deduced, D416).** Lemma E2.8′'s identity has 2∫(φ′ − q)|u′|² on its left, with φ′ − q ≥ 0
and W_q ≥ 0 on ℝ (certified, Z2). So E2.11's algebra, with the flux term as in E2.8′, gives

    ‖u′‖_I ≤ X_0(σ) ‖f‖,     X_0 := (1 + (1 + 2m′_0(M′_0 + 2|σ|) B_0)^(1/2)) / (2m′_0),

with m′_0 := min_I (φ′ − q) and M′_0 := max_I |φ′ − 2q|, section 3g's m′ and M′. There is no angular part at l = 0.
Off the axis, Lemma E2.10's form gives the same with 4|σ| + 2 max q, and the q-term may be dropped where
Re σ² ≥ 0. D413's sentence that section 3g's multiplier gives no X_0 is withdrawn: its identity carries the
derivative term as E2.8's does.

- *H4 (exact, `checks/e2h1_5.py`).* At σ = 3, from Z4's m′ ≥ 0.002580, M′ ≤ 0.3809 and B_0(3) ≤ 275.2,
  X_0(3) ≤ 808.6. So, over every l ≥ 0, ‖∂_(r_*) u‖²_I + Σ_l l(l + 2)∫_I ψ|u_l|² ≤ C²‖f‖² with C ≤ 808.6, set by
  l = 0 (675.1 over l ≥ 1).
- *Computed (floating point, not certified).* At σ = 3 + 0.25i the norm of f ↦ u′|_I at l = 0 is 0.846, against the
  bound 1264.5 with 4|σ| and B_0⁺.

**Corollary E2.12 (on the band 0 < |σ| ≤ 3; deduced, with `checks/e2h1_5.py` H5, D424).** The multipliers of Lemmas
E2.8, E2.8′ and E2.9 do not depend on σ, by their construction there; H5 evaluates the resulting bounds and does not
test this. So neither do m′, M′ and w_I, and every bound above, B_l, X_l, A_l and C_l, is an explicit function that
increases with |σ|.
- So for real 0 < |σ| ≤ 3 the summed estimate holds with the constant at σ = 3: ‖∂_(r_*) u‖²_I + Σ_l l(l + 2)∫_I
  ψ|u_l|² ≤ C²‖f‖², with C ≤ 808.6. For l = 0-5 only B_l(3) is used at every σ (B_0 by Z4, B_1-B_5 by section 3f),
  which E2.8's and E2.8′'s formulas allow since they increase with |σ|. So the C(σ) below are upper bounds, not the
  sharpest the formulas give.
- The constant stays finite as σ → 0⁺. H5 gives C(σ) ≤ 528.3, 557.6, 599.5, 714.6 and 808.6 at σ = 0.01, 0.5, 1, 2
  and 3.
- *Without the weight (D431; `checks/e2h1_5.py` H6, exact).* On the band the photon sphere costs only the constant.
  For l ≥ l_0(σ), the least l at which Corollary E2.6's (i)-(iii) hold, its closed form bounds B_l and lies below B_6;
  below l_0 the certified B_l(3) (l ≤ 5) and B_6(σ) serve. Summed over the harmonics,
      ‖∂_(r_*) u‖²_I + Σ_l l(l + 2) ‖u_l‖²_I ≤ max_l (X_l² + l(l + 2) B_l²) ‖f‖²,
  and over l ≥ l_0 the maximum is at l_0, both terms decreasing in L there. H6 gives l_0 = 12, 16, 19, 33 and 50 and
  the constant 528.3, 557.6, 599.5, 714.6 and 986.4 at σ = 0.01, 0.5, 1, 2 and 3, the same as with ψ for σ ≤ 2 and
  set at σ = 3 by l = 49, the last harmonic below l_0. It increases with σ (B_6, l_0 and E2.6's bound all do), so the
  unweighted H¹ constant on I is at most 986.4 for real 0 < |σ| ≤ 3. Control: with B_6 alone, l(l + 2) B_6² grows
  without bound (3.8 × 10⁶ at l = 100, 5.9 × 10⁷ at l = 400).
  - Labels: H6 computed (exact, outward rounded; E2.6's conditions at 40 digits), the band deduced as for E2.12.
- Off the axis Lemma E2.10's form holds with 4|σ| + 2 max q in place of 2|σ|, and is increasing in the same way.
- This is uniformity on a compact band, as the record's Proposition 6.2 needs, but in the cut-off H¹ norm only, not in
  the record's norms (section 4).
- *Asymmetric multipliers (D460; `checks/e2asym5.py` A1-A5, computed in floating point, not certified).* The constant
  808.6 is set by l = 0 through m′ ≥ 0.002580 (Z4): the symmetric tanh of width 49/50 is nearly flat at the outer end of
  I. Take φ = tanh(g), g′ = 1/s(r_*), with the width rising smoothly from s_L = 49/50 toward the horizon (what the tail
  needs) to s_R outside, centred at x_* so that φ still changes sign where U′ does.
  - l = 1, s_R = 2: m′ = 0.0619, M′ = 0.713, w_I = 0.0720; B_1(3) = 95.6, X_1(3) = 80.5 and C_1 = 184.2 (the certified
    symmetric ones 264.5, 495.9 and 675.1).
  - l = 0, s_R = 2, with q from section 3g's linear program (q ≤ 0.7φ′): m′ = 0.0601, B_0(3) = 225.2, X_0(3) = 117.3
    (against 808.6). With the centre at x_* − 0.3 the program finds no q in its dictionary for an outer width of 1.5 or
    more: w_0 falls short of φ′/30 on the horizon side, r_* in [−20.4, −1.0] (ρ_3 = 1.50 at r_* = −10, against 1.05 for
    the multiplier used), beyond the reach of bumps at x_* ± 3; the outer tail plays no part (verifier 197, D462).
  - As in section 3f, w_l = w_1 + (a − a_1)(−φU′) ≥ w_1 with this φ, so it serves every l ≥ 1 with l-independent m′ and
    M′: C_l = 62.1, 58.1, 56.4, 55.6 and 55.1 for l = 2-6 (l ≥ 6 bounded by l = 6 as above). The angular weight changes
    with φ: ψ = −φU′ is 0.64-0.94 times section 3i's ψ_* on I, so these C_l bound a weaker norm; in ψ_*'s, dividing A_l
    by 0.638, C_2-C_6 are at most 65.0 (D462).
  - So at σ = 3 the summed constant would be 184.2, set by l = 1, against 808.6, in either weight (D462) (284.9 with the
    certified C_l for l ≥ 2). The multipliers do not depend on σ, so the band 0 < |σ| ≤ 3 would carry the same constant,
    deduced as for E2.12 and not re-checked.
  - Controls: the symmetric multipliers reproduce B_1(3) = 254.6 (certified 264.5), X_1(3) = 483.4 (495.9) and X_0(3) =
    801.5 (808.6). The grid runs from ln(r − 1) = −60 to r = 120 and the tails beyond it are not checked; certification
    by interval arithmetic as in sections 3f-3g is the next step.
  - *Certified for l ≥ 1 (D466; `checks/e2asymcert5.py` K0-K4, interval arithmetic).* With the width interpolated
    harmonically, g′ = 1/s_R + (1/s_L − 1/s_R)(1 − σ(z)), so that g has a closed form, s_L = 49/50, s_R = 2, κ = 1/2 and
    the centre at x_*: w_1 ≥ 0 on t ∈ [−120, ln 119] by bisection (377 enclosures), the tails by explicit bounds (left
    ratio ≤ 0.0842, decreasing toward the horizon; right ≤ 4.6 × 10⁻⁴⁷); on I, m′ ≥ 0.05298 and M′ ≤ 0.7930; B_1(3) ≤
    93.96, X_1(3) ≤ 87.62, C_1 ≤ 184.82, and C_l ≤ 64.18 for every l ≥ 2. So over l ≥ 1 the summed constant at σ = 3 is
    certified ≤ 184.82, against 675.1, in this multiplier's angular weight; the band 0 < |σ| ≤ 3 follows as for E2.12. l
    = 0 is D473's. Verified by verifier 200 (D469): the closed forms exact (sympy), the bisection pieces and the tails
    overlapping with no gap, both tail bounds proofs, and every l ≥ 2 covered (w_l ≥ w_6 on I, B, X and K decreasing in
    w_I, and l(l + 2)/(a − a_1) decreasing, so C_l ≤ C_6 = 48.41 for l ≥ 6); K4 now also shows the tail bounds and the
    constants step failing where they should. The comparison with 675.1 is like for like at l = 1 only: for l ≥ 2 the
    weight is −φU′, not ψ_*; D477 certifies ψ_*'s version.
  - *l = 0 certified (D473; `checks/e2asymlzero5.py` L1-L5, interval arithmetic).* D466's φ with Lemma E2.8′'s Lagrangian
    term, q a sum of 37 sech² bumps (x_k − x_* on a lattice of 1/4 in [−3, 3], κ_k ∈ {3/10, 1/2, 9/10}·s_L, each below
    s_L, so q decays faster than φ′ at both ends; c_k rounded to four digits from a linear program, and the certificate
    checks this q, not the program). W_q ≥ 0 (4309 enclosures) and φ′ − q ≥ 0 (101) on t ∈ [−120, ln 119], by bisection;
    the tails by explicit bounds, every bump past its inflection (left ρ_3 + ρ_q ≤ 0.1684 and q/φ′ ≤ 9.31 × 10⁻⁷, with
    section 3g's V′ bound for every a, b > 0; right ≤ 2.28 × 10⁻⁴⁶ and 2.25 × 10⁻⁷², all monotone). On I, w_I ≥ 0.01775,
    m′ ≥ 0.05142 and M′ ≤ 0.3201, so B_0(3) ≤ 359.01 and X_0(3) ≤ 158.57 (the program's grid gives 129.7; the enclosure
    over 2000 pieces is coarser). Controls: without q, w_0 ≤ −0.0219 at t = −3.9; with q″ entering at −1 the bisection
    fails and W_q ≤ −0.188 at t = −0.18; the left tail does not certify at t = −3. So one multiplier, with q at l = 0
    alone, certifies every harmonic l ≥ 0, and the summed H¹ constant at σ = 3 over every l ≥ 0 is ≤ 184.82, set by l =
    1, against 808.6 (set by l = 0) before; like for like at l = 0 and 1, and for l ≥ 2 in −φU′'s weight and, by D477, in
    ψ_*'s. Verified by verifier 203 (D478): every tail inequality re-derived (tail_right's V′ bound needs only a > 0, so
    it holds at l = 0, where a < b), q″ ≥ 0 on the whole of each tail (0.66 > atanh(1/√3)), no gap between bisection and
    tails, and 60-300-digit sampling inside every bound; five stated bounds had been rounded to nearest, not outward, and
    are corrected here (every check now prints its bounds rounded outward), C_1 is recomputed rather than entered, and
    the right tail checks tanh g_R, c_R > 0.
  - *In section 3i's weight (D477; `checks/e2asympsi5.py` P1-P3, interval arithmetic).* U′ cancels in ψ/ψ_* = φ/φ_*,
    and both vanish at x_* with the sign of r_* − x_*: away from x_* the ratio is enclosed by interval division, and
    within |z| < 1/20 of it (z = (r_* − x_*)/s) by (tanh G/G)·s·min g′, the mean value theorem giving g/z. Over 2000
    pieces of I, refined where needed, ψ/ψ_* ≥ 0.712 (floating point: 0.7134 at r = 1.70, the bound within 0.01 of it
    there; D462's 0.638 was the linear-width multiplier's). So (a − a_1)∫_I ψ_*|u|² ≤ (K_l/0.712)‖f‖², and in ψ_*'s
    weight C*_l ≤ 66.029, 53.523, 51.07, 49.974, 49.391 for l = 2-6, every l ≥ 6 bounded by l = 6; C_1 (its angular
    part unweighted) and D473's X_0 are unchanged. So the summed H¹ constant at σ = 3 over every l ≥ 0 is ≤ 184.82 in
    section 3i's own weight, against 808.6. Control: with φ_* centred at x_* + 3/10 the ratio changes sign on I.

What it gives: per harmonic, the cut-off resolvent maps L²(I) to the norm ‖u′‖_I + (l(l + 2)∫_I ψ|u|²)^(1/2), with
explicit constants uniform in l ≥ 6 at each σ (and for 1 ≤ l ≤ 5 from the table's B_l). Summed over the harmonics,
which are orthogonal on S³, that is a bound for ‖∂_(r_*) u‖ and the angular gradient weighted by ψ on I × S³.

What it does not give:

- the angular derivative without the weight: ψ vanishes at the photon sphere, where trapping costs any estimate
  uniform in σ a loss (E4) [on the band 0 < |σ| ≤ 3 it costs only the constant, 986.4 against 808.6: D431];
- good constants: X_l is dominated by 1/m′, as B_l is (section 3e); an asymmetric multiplier lowers the summed constant
  at σ = 3 to 184.82 over every l ≥ 0, certified (D466, D473), in section 3i's angular weight too (D477);
- the record's norms beyond H¹ on I: the variable-order b-Sobolev spaces near the horizon and at infinity (E2-E4).

## 3j. Large σ, harmonic by harmonic (D486, corrected D493)

Section 4 records the gap at large σ: the measured norm max_l ‖χ_I R_l(σ) χ_I‖ falls like (a + b log σ)/σ (D444), while
Lemma E2.8's constant, maximised over l with section 3e's symmetric multipliers, grows like 63σ, its sup at l = 1 (D452,
D456). Two observations close most of it (`checks/e2trap5.py` T1-T5; computed, not certified).

- *The low harmonics lie above the barrier.* When σ² > max V_l, Lemma E2.7 (section 3c, proved) gives Λ|σ|/(σ² − max
  V_l), Λ = 3.7435 the length of I in r_*, which falls like Λ/|σ| at fixed l: at σ = 3 it is 1.446 at l = 1, against
  E2.8's 253 (93.96 with D466's multiplier). So at each σ, E2.8 is needed only near and above the trapped harmonic, the
  first l with max V_l > σ². max V_l is exact: in y = 1/r², V_l = (1 − y)(a y + b y²) and dV_l/dy = 0 is a quadratic (a =
  l(l + 2) + 3/4, b = 9/4).
- *At the trapped harmonic E2.8 needs a narrow core.* With φ centred at x_* = r_*(√2), where U′ = 0 for U = f/r² (V_l =
  aU + W, W = (9/4)f/r⁴), w_I ≤ w(x_*) = −φ‴(x_*)/2, which for the symmetric tanh of width s is 1/s³; so B_l ≥ (M′ +
  2|σ|)/w_I ≥ 2|σ|s³ grows like |σ| at fixed s. w ≥ 0 allows s to shrink as l grows (V_l″ at the peak grows like l²), but
  a narrow symmetric tanh is flat at the ends of I, where φ′ is of order e^(−2d/s) at distance d from x_*, and 2/m′
  enters B. A narrow core with wide flanks keeps both: φ = tanh g with g′ = 1/s_R + (1/s_L − 1/s_R)/(1 + e^z) + β
  sech²((r_* − x_*)/κ), z = (r_* − x_*)/κ_s, and g in closed form, g = (r_* − x_*)/s_R − (1/s_L − 1/s_R)κ_s(ln(1 +
  e^(−z)) − ln 2) + βκ tanh((r_* − x_*)/κ). β = 0 is D466's multiplier; s_L = 49/50 and κ_s = 1/2 as there; the core
  width is s_c = 1/g′(x_*) and κ = k s_c. The family searched: 30 core widths on a geometric grid from 0.02 to the
  flanks' own, k ∈ {1/2, 1, 2, 4}, s_R ∈ {1.5, 2, 3, 4, 6}, and section 3e's 40 symmetric widths, 645 multipliers.
- *Monotone in l.* With this centre −φU′ ≥ 0 everywhere (φ and U′ change sign together at x_*), so w_l = (−φW′ − φ‴/2) +
  a(−φU′) increases with l: a multiplier admissible at l (w ≥ 0 on ℝ) is admissible at every larger l, w_I does not
  decrease, and m′, M′ do not change. So B*_l(σ), the best over the family, is nonincreasing in l, and every l > 212 is
  bounded by B*_212 (at most 0.871 of the sup at every σ scanned). Admissibility is checked as in section 3e: w ≥ 0 on
  the grid for r_* ∈ (−30, 120), the horizon tail by the ratio test on (−60, −20).

| σ | trapped l | B* there | section 3e's (D452) | sup over l ≥ 0 of min(E2.7, B*) | at l | measured max (D444) | ratio |
|---|---|---|---|---|---|---|---|
| 3 | 5 | 10.98 | 21.35 | 10.98 | 5 | 1.132 | 9.70 |
| 6 | 11 | 5.846 | 21.9 | 5.846 | 11 | 0.618 | 9.46 |
| 12 | 23 | 3.573 | 27.2 | 3.755 | 22 | 0.336 | 11.2 |
| 24 | 47 | 2.313 | 35.3 | 2.362 | 46 | 0.181 | 13.0 |
| 48 | 95 | 1.475 | 47.7 | 1.512 | 93 | 0.0972 | 15.6 |
| 96 | 191 | 0.9717 | 66.8 | 0.9886 | 188 | 0.0519 | 19.0 |

- Over σ ∈ [3, 96] in steps of 0.01 the sup is at most 11.35 (at σ = 3.2), σ^(1/2) times it lies in [9.68, 20.3], and its
  log-log slope over [12, 96] is −0.63. So, uniformly in l ≥ 0 (l = 0 by E2.7, since max V_0 = 0.5054 < σ²), the cut-off
  resolvent bound falls with σ on this range, roughly like σ^(−0.6), where section 3e's grew like 63σ; it is 9.5 to 19
  times the measured maximum, against 224 to 1.2 × 10⁵. Where the sup is not at the trapped harmonic it lies one to four
  harmonics below it, where E2.7's bound and B* cross, moving further below as σ grows (over the 9,301 σ scanned: at the
  trapped harmonic for 206, one to four below it for 1,619, 2,693, 3,441 and 1,342; D493, verifier 207). I's ends, r =
  1.2 and 4, are grid points since D493; before, m′ and w_I missed r = 4 and the printed bounds were low by up to 2 ×
  10⁻⁴ relative.
- The best cores narrow from s_c = 1.02 at l = 5 to 0.177 at l = 191, s_c l^(1/2) from 2.18 to 2.45 (the best constant at
  exponent −1/2 is 2.32), with κ = s_c at the six trapped harmonics (17 of the 44 multipliers that set the bound
  somewhere in the scan have κ = s_c/2). They sit well inside the admissible range (a_l at least 3.78 times the least a
  admitting them; at σ = 96 cores down to s_c ≈ 0.11 are admissible): the width is set by B's balance of w_I against m′,
  not by w ≥ 0. Widening the flanks from s_R ≤ 3 to s_R ≤ 6 lowered the sup at the six σ by at most 5.6 % (the trapped
  harmonic's B* by 6.2 % at σ = 48; over the scan the sup by up to 6.2 % and a single B*_l by up to 8.9 %); the best s_R
  is 4 or 6 (the grid's edge at σ = 24 and 48). With s_c of order l^(−1/2), w_I is of order l^(3/2) and B of order
  σ^(−1/2) + σ^(−3/4) at the trapped harmonic, which suggests σ^(−1/2) beyond the range computed (deduced from the
  scaling at the trapped harmonic, not computed; the sup sits up to four harmonics below it, and at σ = 96 the 2/m′ term
  is still 41 % of B²).
- Controls: T1 reproduces e2morawetz5's best symmetric bound at l = 5, σ = 3 (21.346; 21.341 with this file's multiplier
  and potential, centred at the exact peak); a core of width 0.05 fails w ≥ 0 at l = 5 (min w = −4.75 × 10³); and every
  bound exceeds the computed norm (e2high5) at (l, σ) = (5, 3), (11, 6), (23, 12) and (47, 24), and the measured maxima
  (D444).
- *Certified at σ = 3 (D497; `checks/e2trapcert5.py` C0-C5, interval arithmetic).* With l = 5's multiplier (s_L = 49/50,
  s_R = 4, κ_s = 1/2, s_c = 1.0174 rational and κ = s_c, so β = 0.34769; the certificate checks this multiplier, not the
  program's float): w_5 ≥ 0 on t ∈ [−120, ln 119] by bisection (187 enclosures); the tails by e2asymcert5's bounds with
  the core's terms added (left ratio ≤ 0.01581, decreasing toward the horizon; right ≤ 5.21 × 10⁻²³, decreasing outward);
  −φU′ ≥ 0 on ℝ, so the multiplier is admissible for every l ≥ 5 and B_l(3) ≤ B_5(3); on I over 8000 pieces m′ ≥
  0.052674, M′ ≤ 1.01, min_I w_5 ≥ 0.81423, so B_5(3) ≤ 10.989; and Lemma E2.7 for l ≤ 4 with max V_l exact, at most
  1.3221, 1.4463, 1.7217, 2.3512 and 4.4422 (max V_5 ≥ 9.22089 > 9). So, certified: at σ = 3, ‖χ_I R_l(3) χ_I‖ ≤ 10.989
  for every l ≥ 0, where the best certified bounds on the same quantity had been 275.2 at l = 0 (section 3g, D387; D497
  cited 359.01, D473's, which is not the least; verifier 214, D501) and 93.96 at l = 1 (D466). Re-certified independently
  in ball arithmetic (verifier 214, D501: Arb, with φ′ and φ‴ by automatic differentiation rather than the closed forms,
  200,000 pieces on I): w_5 ≥ 0 on the bisection range, the l = 1 control failing, and m′ ≥ 0.052740, M′ ≤ 1.009823,
  min_I w_5 ≥ 0.814548, so B_5(3) ≤ 10.9825; the computed norms at σ = 3 (1.13 at l = 5, 0.41 at l = 0, 0.67 at l = 4)
  lie below every bound, B_5(3) being about 9.7 times the norm at l = 5. For l ≥ 5 the same bound holds at every 0 < |σ|
  ≤ 3 (B_5 increases with |σ|); for l ≤ 4 at smaller |σ| E2.7 does not apply. Controls: the bisection fails at l = 1, and
  the tail bounds exceed 1 at t = −2 and r = 2.5.
- *Certified at σ = 6, 12, 24, 48 and 96 (D503; `checks/e2trapcert5.py SIGMA`, the same checks).* At each σ one
  multiplier, e2trap5's best at the least harmonic l_1 it is used from (s_L = 49/50, κ_s = 1/2, κ = s_c, s_c rational to
  four digits), is certified admissible at l_1 by bisection and tail bounds and so for every l ≥ l_1 by the monotonicity
  above, and Lemma E2.7 covers every l < l_1, each below the barrier: l_1 = 11, 22, 46, 93, 188 with s_R = 4, 4, 4, 6, 4
  and s_c = 0.6575, 0.4914, 0.3673, 0.2467, 0.1774. So, certified: ‖χ_I R_l(σ) χ_I‖ ≤ 5.8726, 3.7719, 2.3724, 1.5222 and
  0.99697 for every l ≥ 0 at σ = 6, 12, 24, 48 and 96, against section 3j's floating-point 5.846, 3.755, 2.362, 1.512,
  0.9886 (the 8000-piece enclosure on I costs 0.4 to 0.9 %, the rational s_c under 0.1 %: an Arb certificate of the same
  multipliers by verifier 216 gives 5.84669, 3.75548, 2.36242, 1.51284 and 0.98870, D505), with E2.7 at most 4.0613,
  1.9720, 1.9206, 1.2697 and 0.94628 below l_1, B_(l_1) setting each bound. At σ ≥ 12, l_1 lies below the barrier (max
  V_22 = 132.5 < 144): E2.7 would apply there too, but E2.8's bound is the smaller. The right-tail control moves inward
  as l_1 grows (r = 2, then 1.6), the tail bound improving with a. The left tail's bound is below 1 at every control
  point inside its hypotheses from σ = 24 (D505, verifier 216: the t = −1 printed there lay outside them, the flank's g >
  0 and 1 − 6e^t < 0, and its ratio was a product of two negative factors), so from σ = 24 the left control is instead C2
  rerun with s_L = 51/50, which fails on its exponent. C1 needs 95 to 141 enclosures, under 2 s; a whole run takes about
  15 s. The computed cut-off norms at σ = 6 to 96 lie 9.5 to 36 times below these bounds (verifier 216, e2high5).
- *Certified on the whole band 3 ≤ σ ≤ 96 (D506, corrected D511; `checks/e2trapband5.py` B1-B3).* The certificate's
  pieces are of two kinds: those that do not involve σ (admissibility at l_1, C1-C3, and m′, M′, w_I on I) and two
  explicit functions of σ, B_(l_1)(σ) = ((2/m′ + (M′ + 2σ)²/w_I)/w_I)^(1/2), increasing, and E2.7's Λσ/(σ² − max V_l),
  decreasing where σ² > max V_l and increasing in l. So a multiplier certified at l_1 bounds every σ in [σ_a, σ_b] with
  max V_(l_1−1) < σ_a² by max(E2.7(l_1 − 1, σ_a), B_(l_1)(σ_b)), for every l ≥ 0. B1 certifies one multiplier at every
  l_1 = 5, …, 190 (e2trap5's best at l_1 within the core-and-flank subfamily, at the frequency at which l_1's barrier
  top is σ²; 95 to 187 enclosures each, 187 at l_1 = 5); B2 cuts [3, 96] into 1860 intervals of width 1/20 and takes on
  each the least such bound over the eight largest admissible l_1. So, certified: for every 3 ≤ σ ≤ 96 and every l ≥ 0,
  ‖χ_I R_l(σ) χ_I‖ ≤ 11.477, the largest on [3.2, 3.25] (l_1 = 5), where section 3j's floating-point sup is 11.35 (at σ
  = 3.2); at σ = 6, …, 96 the band bound is D503's, and at σ = 3 the interval [3, 3.05] gives 11.086 (D497's point value
  is 10.989). B3: at every 0.1 of [3, 96] it lies above e2trap5's floating-point sup, by a factor 1.001 to 1.188 (on the
  full 0.01 grid also everywhere, 1.001 to 1.265; verifier 217). That is expected, not necessary: the float sup is not a
  bound, and verifier 217's tighter Arb constants fall below it at 441 of 9,301 grid points, by at most 0.009 %. The run
  predates D505's guard on the left tail's hypotheses, which holds for every multiplier here (verifier 217 re-ran all
  186): it involves only the flank's g, between −60.86 and −60.81 at t = −120, whatever s_c. Verifier 217 re-certified
  the band independently in Arb, sup 11.4635 on [3.2, 3.25]. With sections 3f-3g (0 < |σ| ≤ 3, where the constant is
  275.2, set by l = 0 in section 3g) this bounds every real 0 < |σ| ≤ 96, the bounds being even in σ; 47 minutes.
- *Certified to σ = 192 (D528; `checks/e2trapband5.py 384 0.05 192`, saved as `checks/e2trapband5_192.out`).* The same
  certificate with l_1 up to 384 and the band [3, 192]. B1 certifies a multiplier at every l_1 = 5, …, 384 (at the
  printed l_1 = 20, 40, …, 380: 93 to 145 enclosures, m′ ≥ 0.01823 to 0.02902, w_I ≥ 8.36 to 731.1); B2 cuts [3, 192]
  into 3780 intervals of width 1/20 and bounds every one; B3: at every 0.1 of [3, 192] the bound lies above e2trap5's
  floating-point sup, by a factor 1.0010 to 1.1882. So, certified: for every 3 ≤ σ ≤ 192 and every l ≥ 0, ‖χ_I R_l(σ)
  χ_I‖ ≤ 11.477, still the largest on [3.2, 3.25] (l_1 = 5); on [3, 96] the values of D506 at the printed points and the
  sup, and on the intervals ending at σ = 128, 160 and 192, 0.83951, 0.73083 and 0.66429 (l_1 = 251, 314, 378). σ^(1/2)
  times the bound falls from 9.77 at σ = 96 to 9.20 at σ = 192, so between them it decays about as σ^(−0.59) (two
  points, not a law). With sections 3f-3g this bounds every real 0 < |σ| ≤ 192; 98 minutes, the certificate itself 5905
  s. (Corrected D532, verifier 228: 731.2 had rounded a lower bound up; the intervals on [3, 96] were compared with
  D506's at the printed points only. Verifier 228 re-certified [191.95, 192] at l_1 = 378 and [127.95, 128] at l_1 = 251
  in Arb, 0.66382 and 0.83904, the tails not re-derived.)
- *Certified to σ = 384 (D567; `checks/e2trapband5.py 768 0.05 384`, saved as `checks/e2trapband5_384.out`).* The same
  certificate with l_1 up to 768 and the band [3, 384]. B1 certifies a multiplier at every l_1 = 5, …, 768 (at the
  printed l_1 = 20, 40, …, 760: 93 to 145 enclosures, m′ ≥ 0.017499 to 0.029022, w_I ≥ 8.3643 to 2095.4); B2 cuts [3,
  384] into 7620 intervals of width 1/20 and bounds every one; B3 (computed, not part of the certificate): at every 0.1
  of [3, 384] the bound lies above e2trap5's floating-point sup, by a factor 1.0010 to 1.2294 (1.0010 to 1.1882 on [3,
  192], D528). So, certified by B1 and B2: for every 3 ≤ σ ≤ 384 and every l ≥ 0, ‖χ_I R_l(σ) χ_I‖ ≤ 11.477, still the
  largest on [3.2, 3.25] (l_1 = 5); at the printed σ = 3, …, 192 the values of D528's run, unchanged (B1's multipliers
  at l_1 ≤ 384 are the same, being chosen at each l_1 alone). The run prints its intervals only up to σ = 192;
  `checks/e2bandtop5.py` recomputes single intervals the way B2 does, certifying only the l_1 they use (the admissible
  table's rows do not depend on the other l), and reproduces 0.66429 at σ = 192 (l_1 = 378, P0). On the intervals ending
  at σ = 256, 320 and 384 it gives 0.56257, 0.49119 and 0.47635 (l_1 = 505, 632, 760; P1). At σ = 320 and 384 the least
  is at the lowest of B2's eight l_1; with the 24 largest admissible l_1 (P2, saved as `checks/e2bandtop5_24.out`) σ =
  256 and 320 are unchanged (l_1 = 632 again at 320) and σ = 384 falls to 0.43792 (l_1 = 759), certified as the rest:
  B2's window binds in value at 384 only (corrected D574, verifier 248). σ^(1/2) times the bound is 9.20, 9.00, 8.79 and
  8.58 at σ = 192, 256, 320 and 384 (the last with the wider window; 9.33 with B2's), so between 192 and 384 the bound
  decays about as σ^(-0.60), as between 96 and 192 (D528; two points, not a law). Measured beside it
  (`checks/e2meas5.py`, e2high5's cutoff_norm over the 13 harmonics around the first trapped one, as its H3; computed,
  not certified): the max is 0.0519376 at σ = 96 (l = 191), 0.0399913 at σ = 128 (l = 255) and 0.0326365 at σ = 160 (l =
  319, D574), σ times it 4.986, 5.119 and 5.222; the band's interval bound is 19.2, 21.0 and 22.4 times these, the ratio
  still growing. With sections 3f-3g this bounds every real 0 < |σ| ≤ 384; 194 minutes, the certificate itself 11651 s.
- *The H¹ constants on the band (D581; `checks/e2h1band5.py` W1-W3, exact, saved as `checks/e2h1band5.out`).* Corollary
  E2.11 (section 3i) takes any valid bound of ‖χ_I R_l(σ) χ_I‖, with m′ ≥ 0.005793 and M′ ≤ 1.02041 those of φ_*
  (e2certify5 C3) and, at l = 0, m0′ ≥ 0.002580 and M0′ ≤ 0.3809 (e2h1_5 H4), none depending on σ or l; so the band's
  certified bound, valid for every l ≥ 0, gives the constants on [3, 384] with no new multiplier. W1, the control,
  reproduces H1's ‖u′‖_I ≤ 224.5‖f‖ from B_6 ≤ 19.214 and H4's X_0 ≤ 808.6 from B_0 ≤ 275.2, at σ = 3. W2: on the
  printed intervals of the band, [3, 3.05] at σ = 3 and [σ − 1/20, σ] after (corrected D586, verifier 253: [2.95, 3] was
  stated at σ = 3, where X = 205.4 and C = 420.3 held at the point σ = 3 only), ‖u′‖_I ≤ X‖f‖ for every l ≥ 1 with X =
  205.8 on [3, 3.05], 241.5 at 96 and 277.5 at 384 (B = 11.086, 0.99697, 0.43792 there), the angular bound A (l(l +
  2)K/(a − a_1) ≤ 8K/5 for l ≥ 2, 3B² at l = 1) 784.7, 1081 and 1427 there, X and A least on [5.95, 6] (204.9, 777.9),
  not at an end, and the summed constant, ‖d_r* u‖_I² + Σ_l l(l + 2)∫_I ψ|u_l|² ≤ C²‖f‖², set by l = 0: C = X_0 = 420.7
  on [3, 3.05], 467.2 at 96, 514.4 at 384. W3: uniformly on 3 ≤ σ ≤ 384 with B ≤ 11.477, X ≤ 963.4 and C = X_0 ≤ 1516,
  each increasing in σ and B by its closed form (deduced; W3's grid check is an illustration, and W2 now checks each row
  against W3 and C = X_0, D586). Real σ only (Lemma E2.10's 4|σ| for Im σ > 0 not taken); between the printed points
  only the uniform bound is certified, the band's interval values not being saved.

What it does not give:

- (done, D506, D528 and D567: every σ in [3, 96], then in [3, 192], then in [3, 384], is certified, above) a certificate
  between the sampled frequencies: at σ = 3, 6, 12, 24, 48 and 96 the bound is certified (D497, D503); between them it
  is computed on a grid of step 0.01 only (T3). An interval [σ_a, σ_b] needs no new kind of check: admissibility does
  not involve σ, B_(l_1)(σ) increases with |σ|, and E2.7's Λσ/(σ² − max V_l) decreases with σ where it applies, so
  max(E2.7 at σ_a for every l < l_1, B_(l_1)(σ_b)) bounds every σ in it once every l < l_1 has max V_l < σ_a² (deduced;
  run by B2 since D506, corrected D574);
- σ > 384 (to 384, D567, above); (done, D581) the H¹ constants of section 3i on the band, above;
- the measured (a + b log σ)/σ: the certified bound is still 9.5 to 22 times above it, and the ratio grows with σ from σ
  = 6 on: 9.79, 9.50, 11.24, 13.11, 15.66, 19.20 at σ = 3, 6, 12, 24, 48, 96, 20.99 at 128 and 22.39 at 160 (D567, D574;
  the 9.70, 9.46, 11.2, 13.0, 15.6, 19.0 printed here before are e2trap5's float sup over the measured, not the
  certified bound: corrected D574, verifier 248).

## 4. What remains for E2 at this operator

- **Uniformity in l (E2.5): done for real σ on a fixed interval (section 3b, D355).** exp(I_l/(2|σ|)) grows like
  exp(l²/(2|σ|√μ)). The reason is that Proposition E2.4 uses only |W| ≥ 2|σ|. W = 2iσA grows by the same tunnelling
  factor as the solutions, so E2.4 throws away the kernel's decay off the diagonal. Proposition E2.5 and Corollary E2.6
  replace it, for l ≥ l_0(σ), by 1/((15/256)(L + 3/4) − σ²), asymptotically 17.07/L. They rest on Lemma E2.5a's
  monotone energy and the flux.
  - *Above the barrier* (σ² > max V_l) Lemma E2.7 gives the polynomial Λσ/(σ² − max V_l) (section 3c, D359).
  - *The other harmonics, l < l_0(σ) with max V_l ≥ σ²,* kept Proposition E2.4's constant, which is finite but
    astronomically large, until Lemma E2.8 (section 3e, D379) gave 1 ≤ l ≤ 30 an explicit one (at σ = 3: 253 at l = 1,
    53.3, 35.5, 26.6 at l = 2-4, about 19-21 from l = 5; section 3e's table; constants computed; D452), and Lemma E2.9
    with its certificate (section 3f, D384) every l ≥ 1 (certified: 20.99 for 5 ≤ l ≤ 17 at σ = 3, 19.22 for every l ≥
    6), and Lemma E2.8′ (section 3g, D387) l = 0 (certified: 275.2 at σ = 3). Section 3d computes their actual norms at σ
    = 3, at most 1.132 (D371). Below the proved l_0 = 50 at σ = 3 it reaches e^417 at l = 49 (e^54 at l = 17, just below
    the threshold 18 that quadrature gives, which is computed, not proved).
  - *Two kinds of l below l_0* (for Proposition E2.5's route; both are now covered by certificates, every l ≥ 1 by Lemma
    E2.9's, section 3f, and l = 0, which lies below l_0 when σ < 0.711 (max V_0 = 0.5054), by Lemma E2.8′'s, section 3g;
    so they bear only on E2.5's sharper constants; D444, D453).
    - Where κ_I² > 0 (from l = 12 at σ = 3, by (i)), only the end signs are missing; a sharper Lemma E2.5b would cover
      them.
    - Where κ_I² ≤ 0, the barrier does not cover I. Proposition E2.5 cannot apply there, and those l need another
      argument (Lemma E2.9 is one).
  - *On a compact band of σ* every closed-form threshold is monotone in σ. Take the band's largest σ for l_0 and for the
    bound 1/κ_I², and its smallest for Proposition E2.4.
- **What a uniform bound must reach (measured, D352).** The actual cut-off norms, from the numerical u_h, u_∞ of P2 on
  the r_*-interval of r ∈ [1.2, 4] (length 3.74), discretised kernel at 161 points:

  | σ | l = 0 | 1 | 2 | 4 | 8 | 16 | 32 |
  |---|---|---|---|---|---|---|---|
  | 0.3 | 4.75 | 1.66 | 0.79 | 0.33 | 0.12 | 0.040 | 0.012 |
  | 1.0 | 1.89 | 3.00 | 1.96 | 0.55 | 0.14 | 0.042 | 0.012 |
  | 3.0 | 0.41 | 0.42 | 0.45 | 0.67 | 0.73 | 0.065 | 0.014 |

  They fall like about 12/(l(l + 2)) once the barrier covers the interval, roughly 1/min V_l there, while Proposition
  E2.4's bound is 10⁶⁰ at (σ, l) = (0.3, 8) and overflows beyond. The missing ingredient was a lower bound on how fast
  u_h grows through the barrier. Section 3b supplies the part of it that is needed: the signs of (|u_h|²)' and
  (|u_∞|²)' at the ends of I, from the WKB energy and the flux. Labels: computed (the table); section 3b proved.
- **Near σ = 0 and large |σ|.** The bounds of sections 3b-3c degenerate as σ → 0 (the record's I.C low-energy analysis),
  while E2.8 stays bounded there for every l ≥ 1 in this cut-off norm (certified, section 3f), and E2.8′ for l = 0
  (certified, section 3g). Uniformly in l, they degenerate at the trapping energies σ² ≈ max V_l for large σ (the photon
  sphere; E4), and E2.8 at a fixed multiplier grows linearly in |σ| (with E2.7 above the barrier and E2.8's multiplier
  chosen per harmonic, the sup over l falls with σ: section 3j, D486).
- **Large σ: what a uniform bound must reach there (measured, D444; `checks/e2high5.py` H1-H4).** The actual norm ‖χ_I
  R_l(σ) χ_I‖, maximised over l, is 1.132, 0.618, 0.336, 0.181, 0.0972 and 0.0519 at σ = 3, 6, 12, 24, 48 and 96,
  attained at l = 5, 11, 23, 47, 95 and 191: in every case the harmonic whose barrier top max V_l is the first above σ²
  (σ²/max V_l from 0.976 to 1.0000), the one trapped at the photon sphere. (Every l up to 3σ + 4 is scanned at σ ≤ 6 and
  was at σ ≤ 24 in a first run; above that the 13 harmonics around the trapped one.)
  - σ times the maximum is 3.396, 3.708, 4.026, 4.344, 4.665 and 4.986: at these σ, σ · max = a + b log σ with a = 2.887
    and b = 0.459, residuals at most 0.004. The fit holds at the sampled σ, not as a function of σ (D453): over σ the
    maximum oscillates with a period of about 1/2, the spacing of the barrier tops, and the six σ = 3 · 2^k all fall at
    one phase of it (σ²/max V_l from 0.976 to 1.0000). A scan of σ over [11.50, 12.55] in steps of 0.05 gives σ · max
    from 3.752 to 4.112, peaks 0.068 above the fit and troughs 0.26 below, so near σ = 12 the sup lies about 1.7 % above
    it. The upper envelope appears to share the slope b, with intercept about 2.955, but only that one cycle was scanned
    finely. So, up to that oscillation, the norm falls like (a + b log σ)/σ, a logarithmic loss and not a power; Lemma
    E2.8's proved constant (at σ = 3, 253 at l = 1 and 19-21 from l = 5, section 3e's table; D456) instead grows like |σ|
    (section 3e and the next bullet but one).
  - For a fixed harmonic the worst σ lies just below its barrier top (σ²/max V_l = 0.94, 0.978, 0.978, 0.9975 for l = 8,
    16, 32, 64; for l = 4 at the scanned window's lower edge, 0.90, so possibly lower), with σ times the norm 3.62, 3.93,
    4.18 and 4.53: 0.013 to 0.067 above the fit, on its upper envelope rather than on the fit (H4; D453).
  - *Against Lemma E2.8 (D452, corrected D456; `checks/e2high5.py --vs-e28`).* E2.8's bound, its multiplier width the
    best of the instrument's 40 in [0.2, 0.98] at each σ (`checks/e2morawetz5.py`), has its sup over 1 ≤ l ≤ 12 at l = 1,
    where w_I is smallest: 253, 429, 800, 1554, 3068 and 6099 at σ = 3, 6, 12, 24, 48 and 96. B/σ runs from 84 down to
    64, about 63σ at large σ, and the sup is 224 to 1.2 × 10⁵ times the measured maximum at the sampled σ (between them
    the maximum oscillates, D453, moving these ratios by a few per cent). At l = 1 the best width sits at the grid's
    edge: widths 0.99 to 0.999 pass the instrument's own admissibility tests and give 175 at σ = 3 and 4073 at σ = 96,
    about 42σ (verifier 195). At the trapped harmonic it gives 21.35, 21.9, 27.2, 35.3, 47.7 and 66.8, 19 to 1300 times
    the measured norm; at σ = 24, 48 and 96 the trapped l (47, 95, 191) lies beyond section 3e's computed range l ≤ 30,
    so those three are E2.8's formula with w ≥ 0 checked on the grid, not covered by 3e's statement. So the proved
    constant's growth in σ comes from the low harmonics, where the measured norms are small (l = 1: 0.423, 0.0498 and
    0.0124 at σ = 3, 24 and 96, so B_1 is 598 to 4.9 × 10⁵ times l = 1's own norm), not from trapping.
  - *Harmonic by harmonic (D486, corrected D493; section 3j; `checks/e2trap5.py`).* With Lemma E2.7 for every harmonic
    above the barrier and E2.8 with core-and-flank multipliers near and above the trapped one, the sup over every l ≥ 0
    is 10.98, 5.846, 3.755, 2.362, 1.512 and 0.9886 at σ = 3, 6, 12, 24, 48 and 96, at most 11.35 over [3, 96] and
    falling roughly like σ^(−0.6): 9.5 to 19 times the measured maximum, against 224 to 1.2 × 10⁵. Certified since: at
    the six σ (D497, D503) and on the whole band, ‖χ_I R_l(σ) χ_I‖ ≤ 11.477 for every 3 ≤ σ ≤ 96 and every l (D506,
    `checks/e2trapband5.py`), and on to σ = 192 and then σ = 384 with the same constant (D528, D567), with the
    one-derivative constants of section 3i on that band (D581).
  - Method: u_h and u_∞ by the Riccati equation for their log-derivatives where each is a single WKB wave, by the linear
    equation past the barrier peak, the kernel in logarithms, its norm by power iteration on its semiseparable structure,
    at least 40 grid points per wavelength. Controls: D352's σ = 3 row reproduced (0.4094, 0.4229, 0.451, 0.6719, 0.7251,
    0.0652, 0.0135); twice the grid at a tighter tolerance changes the norm by at most 7 × 10⁻⁴ relative (H2); the
    Wronskian is constant to 10⁻¹⁰. Computed, not certified; the scaling law is a fit over 3 ≤ σ ≤ 96, not a bound.
- **The record's norms.** Proposition 6.2 is stated on the variable-order b-Sobolev spaces X_σ, Y_σ of the extended
  domain through the horizon; passing from L²(dr_*) per harmonic to them needs the elliptic and propagation constants of
  I.A-I.B made explicit (E2-E4). One step is made: H¹ on I, with the angular derivative weighted by ψ, which vanishes
  at the photon sphere, uniformly in l (Corollary E2.11, section 3i, D404).
- **Im σ > 0 near the axis: done for the cut-off norm (section 3h, D394, D398).** Lemma E2.1 degenerates as
  Im σ → 0. Lemma E2.10 shows the Morawetz bounds stable under Im σ > 0 for every l ≥ 0: with 4|σ| for 2|σ| when
  l ≥ 1, and with 4|σ| + 2Σ c_k at l = 0.

## 5. Labels and sources

Proved here by inequality (Lemmas E2.1-E2.3, Proposition E2.4; Lemmas E2.5a-b, Proposition E2.5, Corollary E2.6; Lemma
E2.7; Lemma E2.8 given w ≥ 0; Lemma E2.9; Lemma E2.8′ given W_q ≥ 0; Lemma E2.10; Corollary E2.11); computed (P1: (1.1),
(1.2); P2: numerical illustration, scipy solve_ivp at rtol 10⁻¹¹ with the outgoing data started from the exact solution
of the inverse-square tail; P3: Corollary E2.6's thresholds, Proposition E2.5's conditions by quadrature, and the bound
against the numerical kernels; P4: unimodality for l ≤ 40, and Lemma E2.7 against the numerical kernels on I;
`checks/e2morawetz5.py` M1: identity (3.4) as an exact derivative, sympy; M2-M3: w ≥ 0 and the constants on a grid, and
B_l(3) against the computed norms, floating point, not certified); certified (`checks/e2certify5.py` C1-C5: w ≥ 0 on ℝ
for every l ≥ 1 by Lemma E2.9, and the constants, by interval arithmetic with explicit tail bounds; `checks/e2lzero5.py`
Z1-Z5: l = 0 by Lemma E2.8′, the same way; `checks/e2asymcert5.py` K0-K4 and `checks/e2asymlzero5.py` L1-L5: the
asymmetric multiplier at every l ≥ 1 and at l = 0, the same way; `checks/e2cplx5.py` J1-J2 exact, J3-J4 floating point;
`checks/e2h1_5.py` H1 exact, H2 floating point). Sources: PART-III-D-GAUGEPOT.md Proposition 6.2 and its proof (the ODE
fact); EFFECTIVE-CONSTANTS.md section 5 (E2).
