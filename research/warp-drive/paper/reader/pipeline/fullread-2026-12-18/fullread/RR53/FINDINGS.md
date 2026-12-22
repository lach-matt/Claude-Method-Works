# RR53 — Chapter 55, "The boundary at equality, II: the very edge and the dips"

**Unit.** RR53, chapter 55.

**File read in full.** `chapters/85-equality-edge.md`, md5 8e28ca86409286827f7d17805feda083, lines 1–2160
(2159 lines and a final newline). I read every line in order.

**Other files consulted, only to check cited statements.**
- `chapters/84-equality-layer.md`, md5 f4307748848ad0a5cfe05d050d67b1f3. Lines 27–29, 51–64, 243, 275–320, 358–400,
  422–470, 506–560, 619–640, 745–760, 822–835, 881–900, 950, 1042–1110, 1160–1191, 1202–1240 and 1282–1300.
- `chapters/07-data.md`, md5 9180c9f3274c3a6318e9e69419f3b391, lines 203–225.
- `STYLE.md`, md5 991a0b238a9ae05b937fe81a2a2d67a4, read before writing the patches.

**Times.** Started Fri Dec 18 07:11:36 UTC 2026. Ended Fri Dec 18 07:48 UTC 2026.

**Checked by computation.** Each script below is in `checks/`, runs as it stands, and has its output saved next to it
as `cNN_output.txt`.

- **c01_constraint_data.py** (sympy 1.14). Checks the data components and Γ_R in lem:edge-constraint (v), and parts (c)
  and (d) of lem:edge-characteristic. All agree.
- **c02_seed_rows.py** (sympy). Starts from the seed metric g0° with μ0 general. It derives R_X = −½□ + 𝔚 and
  D_X = div − ½ d tr on a one-harmonic tensor, and from them every row of Q and q printed in step (3) of
  lem:edge-next-family. All seven printed rows agree. It also checks the curvature components listed in step (2).
- **c03_next_family.py** (sympy). Needs the rows that c02 writes, so run c02 first. It runs the recursion (R) from
  c_(1,0) to c_(4,0) with μ0 = m² general, solving every transport exactly and re-checking it.
  - All 36 displayed intermediates agree: c_(2,0), c_(3,0), (Q c_(2,0))_v, the rows of Q c_(3,0), [D_X H_3]_(0,r), I, J,
    G′, G(r0), G(1), t1–t4 and the 1260 identity.
  - The result c_(4,0),vv(√μ0) = A μ0^(−9/4) ω_k (α4 − k β4) holds at general μ0.
  - Step (7) holds in exact rationals: the polynomial identity, 𝔭 at 1.80644 and at 1.80645, the enclosure of
    (366ρ*² − 153ρ* − 934)/420, and ρ* = 1.8064439….
- **c04_numbers.py** (python-flint 0.9 arb balls and exact fractions; sympy for eq:edge-a). It checks 78 numerical claims:
  - thm:edge-past: arcsin(1/4) and cos 0.253;
  - lem:edge-a, including eq:edge-a and eq:edge-log rederived from eq:edge-envelope;
  - lem:edge-disc, prop:edge-envelope, cor:edge-envelope and rem:edge-envelope-limits;
  - cor:l-24-envelopes, prop:l-24-transition, rem:l-24-sharp and cor:l-24-period;
  - λ_h(1/10) and λ_h(1/2) in prop:edge-dips;
  - every number in prop:edge-lambda-25: 44!, the bound on B_44, and E_H ≥ 6282.03, also evaluated directly as
    6282.21.

  All hold.
- **c05_margin.py** (sympy). Checks the algebra of lem:l-24-margin: eq:l-24-m0, eq:l-24-dm0, eq:l-24-split and the
  bounds on b_1, b_2 and p². It also checks eq:l-24-margin-bounds at 2000 random admissible points. All hold.
- **c06_dips_numbers.py** (mpmath 1.3, 60 digits). Recomputes rem:edge-dips-numbers with N = 9 and M* = 26, using
  B_26 computed by Taylor-mode derivatives (log10 B_26 = 66.837) and I_ϕ = 0.133086. Nine of the ten printed values
  agree exactly. The tenth is −82949.48 against the printed −82950, a rounding difference. No proof uses these values.

Everything else was checked by hand: lemmas 1–90, kernel, s⁻¹, two signs, localisation, resummation, thm:edge-past,
past levels, characteristic, ingoing, prop:edge-horizon-value, prop:l-26, lem:edge-rho-star, thm:very-edge, the envelope
recursion, thm:l-24 and its proof, prop:edge-dips, rem:edge-thresholds and lem:edge-layer-constants.

**Counts.** M: 0. m: 1. n: 1.

## Findings

### RR53-m1 (m) — 85-equality-edge.md:848–849

> of size env^(N−1)(λ + 1/κ_(N−2))(1 + O(ϵ′)) against |T + i|⁻¹ env^(N−1) for the bracket, and |T + i|/κ_(N−2) ≤ 2/κ +
> 4λ, so it is O(λ + 1/κ) relative for every T

**What is wrong.** This is the paragraph "At c_N = 1" in the proof of lem:edge-constraint. The next family is given the
size env^(N−1)(λ + 1/κ_(N−2)) and compared with the bracket, which has size |T + i|⁻¹ env^(N−1). The 1/κ_(N−2) part
gives the stated O(1/κ + λ). The λ part gives relative size λ|T + i| ≥ λT = λ²κ_(N−1), and that is not O(λ + 1/κ) when
T ≫ 1. Large T is exactly the regime the paragraph is written for ("|Ξ| … → 0 for large T").

As written, then, the bound does not give "O(λ + 1/κ) relative for every T". The conclusion is true, but it needs the
sharper size of the φ_1 term. By lem:edge-sinv (a), s⁻¹(φ_1 env^(N−1)) has size env^(N−1)|κ_(N−1) + i/λ|⁻¹, which is
env^(N−1) λ/|T + i|, up to a commutator that is O(λ) relative. Against the bracket this is O(λ) relative for every T.
No result changes.

**Evidence.** T = λκ_(N−1), so κ_(N−1) + i/λ = (T + i)/λ. With the printed size, the ratio is
(λ + 1/κ_(N−2))|T + i| ≥ λT. For example, λκ = 10³ makes λT ≈ 10³λ, while λ + 1/κ = λ(1 + 10⁻³).

**Repair** (local, in patches.json). Replace "(λ + 1/κ_(N−2))(1 + O(ϵ′)) against" with
"(λ/|T + i| + 1/κ_(N−2))(1 + O(ϵ′)), as |κ_(N−1) + i/λ| = |T + i|/λ, against", and reflow lines 848–850.

### RR53-n1 (n) — 85-equality-edge.md:938

> made; and ê the rest, every term of which is O((1/κ + λ)|B_s|)

**What is wrong.** The symbol ê is defined twice:
- eq:edge-sigma (line 915) defines ê := E_S/(λ³ A d env), the remainder after σ = ν(1 + 2iT0)𝟙 − Γ_R i^N Ξ Λ + ê. It has
  the bound of line 919 and is the ê that thm:very-edge uses ("Use σ, Λ, ê of [[eq:edge-sigma]]").
- Step (1) of prop:l-26 reuses ê for a different remainder: σ = A_s + B_s + ê, where A_s and B_s are the exact stage
  sum and the exact Ξ_ex term. This ê has the different bound O((1/κ + λ)|B_s|).

lem:edge-rho-star (lines 1202–1213) uses the second meaning. Each use can be decided from its context, and no conclusion
changes, but the bounds of the two meanings differ, which can mislead.

**Repair** (local, in patches.json). Insert "(here and in [[lem:edge-rho-star]], not the ê of [[eq:edge-sigma]])" after
"ê the rest", and reflow lines 938–940.

## Hardest steps checked and found right

- **lem:edge-next-family, in full.** I derived the Q and q rows independently from g0°'s Christoffel symbols and
  curvature, ran the recursion from c_(1,0) to c_(4,0) at general μ0, and checked the μ0^(−9/4) scaling. α4, β4,
  β4(ρ*) = 0, the identity of step (7) and the enclosure −0.038203 < (366ρ*² − 153ρ* − 934)/420 < −0.038174 all
  hold, so δ_* > 0.03817 μ0^(−9/4).
- **Step (2) of lem:edge-next-family.** Checked by hand: the decomposition T = 𝕊(𝔲) + T_tt, div 𝕊(𝔲) = (2/3)d((Δ + 3)𝔲),
  d = ω_k Y, d_1 = ω_(1,k) Y′, and the vanishing of the vv component of the T_tt part.
- **lem:edge-localisation.** The tilted conormal, the (Δ_x) steps, the coverage induction and the constant
  C = 13 C_2 C_B².
- **lem:edge-resummation.** Σλ^j H_j^∞ = λ(s − B)⁻¹ s H_1, the telescoping to λ A I_M Q b_M, and b_2,vv = −ν_∞ d.
- **lem:edge-constraint (ii)–(v).** The induction for the x_j, the Ξ formula and its expansion, and the data components
  and Γ_R (c01).
- **prop:l-26 and thm:very-edge.** Every margin in the phase and derivative bounds (5/24 > 1/5, |ε| ≤ πλ𝔩/5,
  λκ ≤ c_t/(400πC)), the three cases, and c_N = 1/2 ⟺ ρ0² = 2N − 1.
- **sec:edge-envelope.** The recursion on complex discs (44/27, 15/(216·27) < 1/388), R_k ∈ [a − 1/140, R_0],
  c_R = 12/5 and 21/10, h(1/200) = 2.13990 > 2.13951, and eq:edge-decay (√3/(60J) < 1/2).
- **thm:l-24.**
  - lem:l-24-margin (c05), and the constants 0.8970489, 0.93712894 and 0.992238995.
  - The increments (a) and (b): λ^(15/8) m0, λ^(N−1−δ−1/8) m0 and λ^(N−5.5−1/8) m0, each below πλκ m0/8 for N ≥ 9.
  - The sign at both ends of the band: R ≥ (6√μ0|ν|/A) λ^(−δ) from |d| ≥ 8/3 (lem:layer-angular), and R ≤ Cλ^δ.
- **prop:edge-dips and prop:edge-lambda-25.**
  - The bump bookkeeping: J_n′ ends before bump n − 1 begins.
  - m0 ≥ (2A²/(27μ0)) h_n² s_n⁻¹ I_ϕ.
  - The ratio exponent N − 8.4 − δ, and λ_h(δ).
  - E_H ≥ 6282.03, from B_44 ≥ 44! 88^44 e^(−7744/175).

**Cross-references checked against their sources:**
- lem:layer-angular (|d| ≥ 8/3);
- lem:layer-inverse;
- lem:layer-seed-operators (𝒯 rows and Pol), lem:layer-pol-plus, prop:layer-linear (β_2, H_2, H_3, ν) and
  prop:layer-structure;
- lem:layer-flat (b)–(d), lem:layer-remainder-weak and lem:layer-remainder-past (M_P = 2N_P + 8);
- cor:layer-interpolation-band (eq:layer-cost-margin, m ≥ 84c) and cor:layer-expansion (the β_Φ bound);
- prop:layer-regions (iii), sec:layer-past (N_P = K + 4 + ⌈4β0⌉);
- lem:constraints-evolution (p = 3r³/(r² + μ0)²).

All are used as stated and within their hypotheses.

**Opened for form only, not against their sources:** prop:exact-correction, lem:linear-evolution, prop:far-region,
prop:near-region, lem:layer-energy-null, lem:layer-null-pointwise, thm:std-bh-embedding, lem:stage-data,
prop:mean-mass, thm:past-approximant, lem:energy, lem:past-domain and thm:uniform-existence.

**Not reproduced.** rem:edge-very-edge-numbers and rem:l-24-numbers. Both are numerical observations that no proof uses.

**Lines not reached.** None.
