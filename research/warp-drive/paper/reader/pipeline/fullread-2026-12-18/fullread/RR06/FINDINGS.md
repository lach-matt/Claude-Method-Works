# RR06: referee report, Chapter 13 (low energies, dimension 4 + 1)

## Header

- Unit: RR06, Ch 13, `chapters/22-s03-spectral-low.md`, all lines (the unit row says 1-1427; `wc -l` gives 1426).
  Every line was read.
- Files read, with md5 at start and at end (unchanged):
  - `chapters/22-s03-spectral-low.md`  2314990bf513d377f8209b171aa14935, lines 1-1426 (the unit)
  - `chapters/20-s01-spectral-bounded.md`  37499aa40d743710c92a3076922886c2, lines 30-290, 431-449, 653-670,
    741-800, 985-1003, 1054-1110, 1175-1234, 1326-1717 (every statement this chapter cites)
  - `chapters/21-s02-spectral-high.md`  e45967d8ccbbdebe011df02980dae224, statement of thm:i-b-1-3 (from line 192)
  - `chapters/95-standard-results.md`  8060f7c5ec3f4d858cfd4281fd01d3e2, lines 1-12, 1339-1400 (RS1 VI.14, DLMF)
  - `chapters/98-references.md`  41ba2c4769ed902240c1cd372849abb1, entries DLMF, Hin26c, RS1
  - `STYLE.md`  991a0b238a9ae05b937fe81a2a2d67a4
  - Cited literature: [Hin26c] = arXiv:2606.28008v1, read by identifier through the alphaXiv reader (arxiv.org itself
    is refused by the proxy): printed pages 1, 52, 59-62, 157, 194-200 (eq. (3.44)-(3.47), Lemma 3.11, Def. 3.12,
    Theorems 9.36, 9.38, 9.41, Corollaries 9.39, 9.43, Proposition 9.40, Remark 9.42, eqs. (9.107)-(9.123)).
    Only the identifier and section/equation numbers were sent.
- Not read, per the brief: notes/, proofs/, STATUS.md, OPEN-WORK.md, pipeline/, any earlier reading.
- Start: Fri Dec 18 06:03:25 UTC 2026. End: Fri Dec 18 06:29:20 UTC 2026 (both by `date -u`).
- Computation (scripts in `checks/`, each runnable as it stands, each prints label: True/False and ends with ALL):
  - `c01_radial_operators.py` (sympy 1.14; inherited from the paused referee, read and re-run here, all True):
    Δ_e = ρ²(−(ρ∂_ρ)² + 2ρ∂_ρ + Δ_S) and its roots {−ℓ, ℓ+2}; r³|dr| = ρ⁻⁴|dρ/ρ|; the conjugation
    e^(−isr)(Δ_e − s²)e^(isr) = Δ_e − 2is(∂_r + 3/(2r)) = N_tf(s); Bessel substitution of order ℓ+1; eq. (3-5).
  - `c02_symbolic.py` (sympy 1.14, exact): Lemma 2-4 expansion; the adjoint indicial symbols at ∞ (I(2 − ῑ)^†) and
    at ztf (J(−ῑ)^†, I(ῑ + 2)^†) with non-commuting matrix coefficients; Prop 5-3 factorisation, roots and gap (0, 2);
    Remark (2) densities; Def 4-1 weight shift q ↦ q − 2; Lemma 6-2 (a) ς-powers and (c) G_(ςσ0) scaling; Θ_± and
    7/8; Lemma 5-5 adjoint (D − κ)^* = D − κ − 3i/r̂ (total-derivative identity); Remark (4) in full (adjoint of
    ρ̂∂_ρ̂ for ρ̂^(−n)dρ̂/ρ̂, both conjugations, the full middle term −2iρ̂(2ρ̂∂_ρ̂ − 2n + 3), the coefficient −2i, the
    cancellation of ±4, remaining ρ̂-term 2iρ̂(n − 2)); Lemma 6-3 and Lemma 6-5 scalings; (ρ∂_ρ)^* = −ρ∂_ρ + 4 for
    ρ⁻⁵dρ. All True.
  - `c03_numeric.py` (mpmath 1.3, 50 digits): Lemma 5-4 (a) radial ODE for f_1, f_2 (ℓ = 0, 1, 3; θ = 0, 0.7, 2.5);
    (b) the constants c_j and the O(r̂^(−5/2)) remainder (ν = 1, 2, 3, 5); (c) exponential rates at θ = 1; (d) and
    DLMF (10.7.7) small-r̂ size; Remark s03-sharp (r̂|H_1^(1)(r̂)| bounded on (0, 2]); θ_1 = 2 arcsin ¼ ≈ 0.5054 < π/4;
    the Cauchy disc angle π/6; (K1) (i)-(ii) on random samples (orientation only); the two numerical facts behind
    RR06-n1 and RR06-n2. All True.
  - `c04_patches.py`: writes `patches.json` and checks that each old string occurs once and that every patched line
    has at most 120 characters. True.
  - Everything else (all proof steps listed below) by hand.

## Counts

- M: 0
- m: 1
- n: 2

## Findings

### RR06-m1 (m) — 22-s03-spectral-low.md:463-464

Quoted: "*Cokernel*: an element of 𝒴_0^* annihilating the range annihilates P̂(0)C_c^∞(X̄°), so it solves
P̂(0)^(*h)v = 0 and lies in 𝒳_0^*; conversely use Green's formula. ∎"

What is wrong. 𝒴_0^* = Ḣ_b^(1−s,−α−2) consists of distributions supported in X̄, and 𝒳_0^* (eq. (3-1)) asks for
P̂(0)^(*h)v ∈ Ḣ_b^(−s,−α) with P̂(0)^(*h)v taken as a supported distribution. Testing only against P̂(0)φ with
φ ∈ C_c^∞(X̄°), the open interior {r > r_0} (the same notation as in Chapter 11, where C_c^∞(X̄°) ⊂ 𝒳^*_σ at
line 1520 of 20-s01), gives P̂(0)^(*h)v = 0 on {r > r_0} only; it does not exclude a part of P̂(0)^(*h)v supported on
the artificial boundary ∂_♯X (for instance from a jump of v at r = r_0). So the inclusion "annihilator ⊂ kernel on
𝒳_0^*" of Theorem 3-1 (1) is not proved by the sentence as written. Nothing false follows: the right test class is at
hand and is the one used elsewhere.

Evidence. Chapter 11, sec. i-a-7-3 (20-s01 lines 1517-1518), proves the same statement at σ ≠ 0 with
C_c^∞(ℝ⁴)|_X̄ ⊂ 𝒳_σ, and this chapter's own proof of Theorem 6-4 (3) (lines 1227-1228) tests with
u ∈ C_c^∞(ℝ⁴)|_X and [[lem:i-a-6-1]] (d) to get the identity "as a supported distribution". C_c^∞(ℝ⁴)|_X̄ lies in
𝒳_0 (compactly supported, smooth up to ∂_♯X, mapped by P̂(0) into C_c^∞(ℝ⁴)|_X̄ ⊂ 𝒴_0). The statement is used in
Cor 6-6 (W is "the annihilator of its range") and in the proof of Theorem 6-4 (5).

Repair (local; in patches.json): replace "annihilating the range annihilates P̂(0)C_c^∞(X̄°), so it solves
P̂(0)^(*h)v = 0 and lies in 𝒳_0^*; conversely use" by "annihilating the range annihilates P̂(0)φ for every
φ ∈ C_c^∞(ℝ⁴)|_X̄, which lies in 𝒳_0, so by [[lem:i-a-6-1]] (d) / it solves P̂(0)^(*h)v = 0 as a supported
distribution and lies in 𝒳_0^*; conversely use" (two lines).

### RR06-n1 (n) — 22-s03-spectral-low.md:761-762

Quoted: "f_1 and f_2 are independent because on the ray ph z = θ their leading terms e^(±iz) in [DLMF,
(10.17.5)–(10.17.6)] are, e^(2iz) not tending to a constant."

What is wrong. For θ ∈ (0, π), |e^(2iz)| = e^(−2|z| sin θ) → 0 on the ray, so e^(2iz) does tend to a constant, 0.
The argument needs: a dependence c_1f_1 + c_2f_2 = 0 with (c_1, c_2) ≠ 0 forces both c_j ≠ 0 (neither f_j vanishes
identically), hence f_1/f_2 equal to a nonzero constant, while f_1/f_2 ∼ e^(2iz)e^(−i(νπ+π/2)) tends to 0
(θ ∈ (0, π)) or oscillates (θ = 0). The conclusion (independence) is right.

Evidence. `checks/c03_numeric.py`: |e^(2iz)| < 10⁻⁵ at |z| = 50 on ph z = 0.3 and 1.5.

Repair (local; in patches.json): "tending to a constant. (b) The remainders" → "tending to a constant ≠ 0. (b) The
remainders".

### RR06-n2 (n) — 22-s03-spectral-low.md:923 and 969-970

Quoted: "(d1) ‖u‖_((s;k),(𝗋,l,q−η),ς) ≤ ‖u‖_((s;k),(𝗋,l,q),ς);" and, in the proof, "(d1): ς^(η−q) ≤ ς^(−q), and the
order q − η − l at ztf is weaker than q − l."

What is wrong. The inequality is stated with constant 1, but the ztf part of the norm is the b-norm of Definition 2-1,
‖v‖² = Σ_(k≥⌊t_0⌋) e^(2ck)‖v_k‖², applied to (1 − φ_∞)S_ς(χ_∂u), which is supported in {r̂ ≤ 2}, i.e.
t = −log r̂ ≥ −log 2, so the sum starts at k = −1. On that term lowering the weight by η multiplies e^(2ck) by
e^(2η) > 1; for u with S_ς(χ_∂u) supported in {1 < r̂ < 2} (where ψ_(−1) ≠ 0) the left side exceeds the right side.
The inequality holds with C = e^η ≤ e. Every use (Step 1 (ii) of the proof of Theorem 6-4 (1), the first term in its
Step 2, and the adjoint run) already carries a constant C, and the lemma's preamble allows constants independent of ς,
so no conclusion changes.

Evidence. Definition 2-1 (line 144-146), φ_∞ (line 539), Definition 4-1 (line 544); `checks/c03_numeric.py` checks
⌊−log 2⌋ = −1 and e^(2(c−η)(−1)) > e^(2c(−1)).

Repair (local; in patches.json, two entries with this id): line 923 "≤ ‖u‖_((s;k),(𝗋,l,q),ς);" → "≤
C‖u‖_((s;k),(𝗋,l,q),ς);", and in the proof "than q − l. (d2) is (a)." → "than q − l, up to the factor e^η that the
term k = −1 of [[def:i-c-2-1]] can carry, as the support / reaches r̂ = 2. (d2) is (a)." (two lines).

## Hardest steps checked and found right

- Theorem 3-1 (1): the interior chain at σ = 0 (σ = 0 is allowed in prop:i-a-4-2, whose set 𝒟 is a compact subset of
  {Im σ ≥ 0}); the b-elliptic and normal-operator estimates near ∂X with the absorption through Lemma 2-2 (g); the
  adjoint ρ⁻²P̂(0)^(*h) = H⁻¹ρ²(P⁽⁰⁾)^(†_b)ρ⁻²H, its Mellin symbol (3-5) and roots 2 − μ̄ (sympy, matrix coefficients);
  the weight −α on P̂(0)^(*h)v; Green's formula near ∂X by density.
- Section 4-1 (c): r̂²N_tf, J(ι) = I(−ι), the ztf adjoint r̂⁻²L^(†_b)r̂² with symbol I(ῑ + 2)^† and roots μ̄ − 2,
  which is the shift −n + 2 of [Hin26c] at n = 4 (checked against Hin26c p. 196).
- Theorem 4-3: the sctf/interior/ztf splitting, the improvement of the error at ztf, the cokernel and the θ-independence
  of the index; Θ_± ⊂ J_± through ±cos θ ≥ 7/8; Cor 5-2 (b) with θ_1 = 2 arcsin ¼ < π/4 and the overlap [θ_1/2, π/4]
  on which the order 𝗋_+ is constant near R_out (by (O2) and the construction of lem:i-a-7-1).
- Lemma 5-4 and Prop 5-3: Bessel reduction, the constants c_j, the decay/growth in (c), the small-r̂ bound (d), the
  three θ-cases of (ii) including the size 2|c_2|r̂^(−1/2) of r̂∂_r̂(e^(−2ir̂)g_2), and (iii) at sctf (𝗋′_0 > −½, Lemma
  5-5 with κ = −2 and κ = 0) and at ztf (q < 2 ≤ 2 + ℓ); Remark s03-sharp (w = g_1Y_0 ∈ 𝒳_(tf,0) for β ≥ 2).
- Definition 6-1 / Lemma 6-2: the ς-bookkeeping in (a), (D_ς)_*𝖵_(G_(σ0)) = ς⁻¹𝖵_(G_(ςσ0)) and the transport of
  (O1)-(O3) in (c), (d2), (d3), (e).
- Lemma 6-3: the four scaled terms, the near-sctf and near-ztf bounds C(ρ_c + ς), and the adjoint error
  (I + ρK)⁻¹[A^(*h_0), ρK] in ρ³Diff_b^1 + σ̄ρ²C^∞.
- Theorem 6-4 (1)-(5): the cut-off supports (ς ≤ ρ_c/8, ρ_c ≤ ρ_c^0), (Z_𝒫) at regularity s + k, the terms (i)-(vi)
  with their weights, q_η = −α − η and q_η^* = η − α inside the gap, the order of absorptions (ρ_c first, then ς, then
  ς^η), the Banach-adjoint bound (6-10), the annihilator argument in (3), the induction (6-11) with Lemma 6-5 and
  Lemma 6-2 (e), and c_(j,k).
- Cor 6-6: separation of K and W by C_c^∞(X°; E) (using eq:i-a-6-2 for W), the invertibility of the augmented 𝒫(0)
  with m_1 = d_1, m_2 = d_0, and index d_1 − d_0 = 0; the index-0 hypothesis at σ ≠ 0 is supplied by thm:i-b-1-3 (3).
- Theorem 7-1: the Neumann series for I^b on the strip, and the contradiction arguments for (Z_𝒫), (TF) and the index.
- Remarks on [Hin26c] (1)-(7), each held against the printed text of arXiv:2606.28008v1: the Mellin sign and
  Lemma 3.11's line Im σ = −(α + 3/2) (pp. 60-61); the density relation printed in (3.46) (the correct factor is
  |σ|^(−3/2−l), and the power cancels in the tf step of Theorem 9.41, p. 198-199); the weight −α − 2 printed in (9.107)
  (p. 194); the middle term printed in the proof of (9.117) (p. 196), recomputed exactly in `c02_symbolic.py`; the
  condition |e^(iθ) ± 1| ≤ ½ printed with 𝗋 = 𝗋_± in Theorem 9.38 (1) (p. 195); the proof of Corollary 9.43 (p. 200),
  where injectivity of the augmented operator at σ = iϵ gives only d_1 ≤ d_0; the slips α_+ for α in the proof of
  Theorem 9.41 (p. 198) and N_tf(P_0, e^(iθ)u) in Theorem 9.38 (3). All as the chapter states them.

No lines were left unread.
