# RR32 — referee findings

**Unit.** RR32 = Ch 38, `chapters/46-s27-nonlinear.md`, lines 1–2173 (the file has 2172 newline-terminated lines;
every line was read, in order, and most sections a second time).

**Files read, with md5 (line numbers below refer to these versions).**

| file | md5 | read |
|---|---|---|
| chapters/46-s27-nonlinear.md | 35edc8bbf16111bb0d3603cd38e71582 | 1–2173, in full |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | in full |
| BRIEF-RR.md | 0d7c848d6551a8aee25fcf8b6b5d3a4c | in full |
| chapters/24-s05-dynamics.md | abecb1c6d11d31d3ab4355fc1457ef14 | cited statements only (l. 42, lem:ii-b-1-1, sec:ii-b-7, def:ii-c-3-1, lem:ii-c-3-2 and proof, Ω_*) |
| chapters/26-s07-energy.md | 2a1fb9ba24ca49141801283b0550ea60 | cited statements only |
| chapters/27-s08-iota-normal.md | b3c0e02799f923bc7b0e28991131d57c | lem:ii-f-1-3, lem:ii-f-1-4 |
| chapters/29-s10-nash-moser.md | d032171d882683f9e46c0377c0d1adf0 | thm:ii-g-2-1, rem:s10-right-inverses, sec:ii-g-3-1 (T1)–(T3), prop:ii-g-3-1, rem:ii-g-3-2 |
| chapters/30-s11-myers-perry.md | e3d05d7617c4551d2d517d571febb6bf | lem:iii-b-3-7 and its proof, eq:iii-b-3-6, prop:iii-b-3-6, lem:s11-ks-domain |
| chapters/32-s13-gauge-potential.md | b45d98ea75680b7a1b484a9bf4fabf87 | prop:tf-gauge-explicit, prop:iii-d1-4-1 |
| chapters/33-s14-constraint-damping.md | 8c40a5e302ab2a442d800e2765028360 | eq:iv4-0-1 |
| chapters/36-s17-null-infinity.md | d0a0f00b2ac0277e80e68380d2ab373f | lem:iii-c-3-2, lem:iii-c-1-3, eq:iii-c-1-2/-3 |
| chapters/40-s21-parameters.md | 5d16c47e351684da58bfcbf1174e9a54 | cited statements only |
| chapters/41-s22-kerr-face.md | 2b7a7be9fae684d7c26199b8c7fbeebf | def:iii-i10-1-3 |
| chapters/45-s26-exterior.md | 1fa105a6b446c54cf74acfc937e5e9a6 | lem:iii-c1-1-1, thm:iv2-2-4, thm:iv2-3-1, thm:iii-c1-3-1, cor:iv2-4-1, lem:iii-c2-1-1, thm:iii-c2-3-1 |
| chapters/71-explicit-constants.md | d20a4a1cdd862000326dafc2955ba20c | prop:uc-data-order |

Nothing under notes/, proofs/, STATUS.md, OPEN-WORK.md or pipeline/ was read or run.

**Times (date -u).** Start 2026-12-18 06:46:27 UTC; end 2026-12-18 07:14 UTC (as printed by `date -u` when this
file was closed; the session was interrupted once by a context compaction, and the wall clock reported here is
the container's).

**Checked by computation** (Python 3.13.18; sympy 1.14.0 exact; python-flint 0.9.0 arb and mpmath 1.3.0 for
enclosures; numpy 2.5.3 for orientation only). Scripts in `checks/`, each runnable alone, all exit 0:

- `c01_background.py` (sympy): the Kerr–Schild inverse metric in the (t_*, r) frame, g⁻¹(dt_*, dt_*) = −16u(1 − 2u)²,
  g⁻¹(dt_*, dr) = −1 + 8u(1 − u), g⁻¹(dr, dr) = 1 − u (ll. 921–923); the expansion at l. 61; l. 346; the signs on
  u ≤ 1/16 and the three-term decomposition (l. 926); F ≥ r/4 (l. 87).
- `c02_timelike_margins.py` (exact rationals; random exact draws): lem:s27-below near ℐ⁺ (ρ ≤ 1/16, A ∈ [5/8, 1],
  B ≤ 1/128, −½ + 6/24 = −¼); lem:iii-k-6-1 margins (3/74, 5/2, 49/4, 37/2, the chain ≤ −1/(2r)); lem:iii-k-6-2
  (5ε = ¼, sum ⅓, g⁻¹(dt, dt) ≤ −⅔, |V^x|² ≤ (5/3)(V^t)²); the band c′ of prop:iii-k-1-2 (−⅔ + 4c′ + 2c′² < 0).
- `c03_cover_and_inclusions.py`: the levels T̂, T_ι, T_K; c₁ = 1/8, c₀ = 1/64; the existence of ν (R_ν ≤ 8R₈); the
  inclusions of lem:s27-cover (8/5 r₁, 17/16, 32/17, u ≤ 1/25, t_IVP ≥ r/4), f′ > 0 in (e); C′ ≥ 8R₁/3 and the slab
  margin; 8m₀/(16R₁) = R₁/2.
- `c04_local_theory.py` (sympy): the interpolation exponents and q ≥ |δ| + 3 ⟺ |γ| + |δ| ≤ s + 1 of (L); the energy
  estimate and the energy identity; lem:iii-k-4-1 in dimension 5 (w = 0); principal symbol of δ_gG_gδ*_g.
- `c05_constants.py` (fractions, arb): N_ex = 153, k₂ = 308, d_1 = 22d + 292 + L_P; s_C at h_* = 10⁻⁶; Λ_tf(¼, ½) =
  41/64 and Λ_tf(1/100, 1/100) = 250248044601/2475062500000000 < 1.0111·10⁻⁴ (arb enclosure), with Λ_tf(1, ½) = 22/3
  showing the bound on γ is needed; the exponent of cor:s27-rate.
- `c06_curves.py` (sympy): lem:iv3-1-1 (a)–(b), the ray and fixed-|x| curves, their causal type, c_♮ = 4/(R_K + 2).
- `c07_vector_V.py` (sympy, mpmath): RR32-n1 (below); lem:s27-boost-move exponential bounds and the composite.
- `c08_patches.py`: builds `patches.json` and checks that each old string occurs exactly once and every new or
  changed line is at most 120 characters.

**Counts.** M: 0. m: 0. n: 4.

---

## Findings

### RR32-n1 (n) — 46-s27-nonlinear.md:885 (restated at l. 981)

> (ii) V := t∂_t + r∂_r is future timelike for g on Ω_(1/2) ∩ {r ≥ R_V};

**What is wrong.** The time coordinate in V is not the one in force. The chapter fixes "the coordinates are the
(t, x) of [[sec:iii-b-2]]" (l. 379), and l. 916–917 stresses "(t is not the t_* + r of [[lem:ii-c-3-2]])". The proof
of (ii) (l. 904: "As in the proof of [[lem:ii-c-3-2]] and in [[sec:ii-b-7]]: ḡ(V, V) = −t_*² − 2t_*r") uses
t = t_* + r, the identification of 24-s05 l. 42 under which sec:ii-b-7 (l. 505–506) defines V. With the Kerr–Schild t
of sec:iii-b-2, t = t_* + r − C′ + 8m₀r⁻¹, the statement is false.

**Evidence.** `checks/c07_vector_V.py`: for V′ := t∂_t + r∂_r with the Kerr–Schild t, g_(b₀)(V′, V′) has leading
term 2(C′ − t_*)r as r → ∞; at m₀ = 1, C′ = 8/3, t_* = ½, r = 1000 it is ≈ 4312.67 > 0. So V′ is spacelike on
{½ ≤ t_* < C′} near ℐ⁺, a part of Ω_(1/2) ∩ {r ≥ R_V} whenever C′ > ½ (e.g. at m₀ = 1, where C′ ≥ 8R₁/3 = 8/3 by l. 597–598). With t = t_* + r,
ḡ(V, V) = −t_*² − 2t_*r (checked), and the proof is right. The only use (l. 981, in the (t_*, r) frame) reads it with
t = t_* + r, so no conclusion changes; the slip is misleading because it contradicts the chapter's declared t.

**Repair** (in patches.json). "(ii) V := t∂_t + r∂_r is future timelike …" → "(ii) V := t∂_t + r∂_r, with
t := t_* + r as in [[sec:ii-b-7]], is future timelike for g on Ω_(1/2) ∩ {r ≥ R_V};".

### RR32-n2 (n) — 46-s27-nonlinear.md:1235

> The first component is defined on Ω_* ∩ {t^♭_* ≤ T̂ + 2} ⊂ 𝒟_(−S,−S⁰), and extended by 0.

**What is wrong.** The inclusion, on which the definition of Ψ rests (and which prop:iii-k-4-2, l. 1635–1638, and
thm:iii-k-4-3 (5), l. 1674–1690, use again), is asserted without argument here; the argument appears only some 240
lines later, inside the *Supports* paragraph of the proof of lem:iii-k-2-3 (l. 1480–1483), for the set {t^♭_* > ¾}.

**Evidence.** The inclusion is true: 𝒟_(S,S⁰) = φ_(S,S⁰)⁻¹({t_IVP ≥ 0}) ∩ {t^♭_* ≤ T̂ + 2} (l. 227); on Ω_*,
t_IVP = t_* + F ≥ t_* ≥ t^♭_* ≥ 1 (F ≥ 0, l. 83; t^♭_* ≤ t_*), and t_IVP ≥ 1 + r/4 for r ≥ R_6 ([[eq:s27-f]]);
φ_(−S,−S⁰) is the identity on {r ≤ 5R₁} and moves t_IVP by at most C(|S| + |S⁰|)r ([[lem:s27-boost-move]]). So
t_IVP ∘ φ_(−S,−S⁰) ≥ 1 − C(|S| + |S⁰|)R_6 > 0 on {r ≤ R_6} and ≥ 1 + (¼ − C(|S| + |S⁰|))r > 0 beyond, for
|S| + |S⁰| small. A gap closed in one sentence, stated later in the chapter: graded n.

**Repair** (in patches.json). Append to the sentence: "; the inclusion holds for |S| + |S⁰| small, as
t_IVP ≥ t_* ≥ t^♭_* ≥ 1 on Ω_* and t_IVP ≥ 1 + r/4 for r ≥ R_6 ([[eq:s27-f]]), while φ_(−S,−S⁰) moves t_IVP by at
most C(|S| + |S⁰|)r, and not at all on {r ≤ 5R₁} ([[lem:s27-boost-move]])."

### RR32-n3 (n) — 46-s27-nonlinear.md:82–83, 141–143, 327–328 (also 347, 1026, 1055, 1164)

> By [[lem:iii-b-3-7]] (b), ψ_IVP = ψ on [r_♭, 5R₁]
> and 0 ≤ ψ_IVP′ ≤ ψ′ beyond, so F ≥ 0, F′ ≥ 0 and F = 0 on [r_♭, 5R₁]; so t_* ≤ t_IVP.

> For g_(b₀), dt_IVP is past timelike
> ([[lem:iii-b-3-7]] (b)), so Σ^IVP is spacelike

**What is wrong.** The cited statement (30-s11 l. 839–842) gives ψ_IVP = ψ on [r_♭, 5R₁], ψ_IVP constant on
[R₃, ∞), and "dt_IVP is timelike for every g_b"; it states neither 0 ≤ ψ_IVP′ ≤ ψ′ on [5R₁, ∞) (the basis of F ≥ 0,
F′ ≥ 0, t_* ≤ t_IVP, used throughout the chapter) nor that dt_IVP is *past* timelike (used at l. 327–328, 347, 1026, 1055, 1164).

**Evidence.** Both are true. The monotonicity is what the proof of lem:iii-b-3-7 (b) constructs (ψ_IVP′ = ψ′ on
[r_♭, 5R₁], 0 ≤ ψ_IVP′ ≤ ψ′ on [5R₁, ∞), ψ_IVP′ = 0 on [R₃, ∞)). The time orientation follows by continuity: dt_IVP is
timelike on the connected set {|x| ≥ r_♭} and equals dt_* on {|x| ≤ 5R₁}, where dt_* is past timelike
([[lem:ii-b-1-1]]). The reference is right in substance and the reader can recover both facts; graded n.

**Repair** (in patches.json, at the first sites). l. 82–83: "By [[lem:iii-b-3-7]] (b)," → "By [[lem:iii-b-3-7]] (b) and
its proof," (rewrapped); l. 143: "([[lem:iii-b-3-7]] (b); ψ′ = …" → "([[lem:iii-b-3-7]] (b) and its proof; ψ′ = …";
l. 327–328: "dt_IVP is past timelike ([[lem:iii-b-3-7]] (b)), so Σ^IVP is spacelike" → "dt_IVP is timelike
([[lem:iii-b-3-7]] (b)), and past timelike by continuity, as it equals dt_* on {r ≤ 5R₁} ([[lem:ii-b-1-1]]); so Σ^IVP
is spacelike". The later sites then follow from l. 327–328. Alternatively, add "past" and the monotonicity of
ψ_IVP to the statement of lem:iii-b-3-7 (b) in its own chapter (outside this unit).

### RR32-n4 (n) — 46-s27-nonlinear.md:160

> |t_IVP(ψ_(S⁰)(q)) − t_IVP(p)|, |r(ψ_(S⁰)(q)) − r(p)| ≤ C|S⁰|r(q) + C|S|r(p) ≤ C′(|S| + |S⁰|)r(p);

**What is wrong.** C′ is used as a generic constant, but in this section C′ is the fixed constant of
[[eq:iii-b-3-6]] (l. 33; ψ(r) = r − C′ + 8m₀r⁻¹ at l. 84), which appears in the same proof's neighbourhood. The
inequality is right with an explicit constant.

**Evidence.** r(q) ≤ (1 + C)r(p) (l. 158), so C|S⁰|r(q) + C|S|r(p) ≤ C(1 + C)(|S| + |S⁰|)r(p)
(`checks/c07_vector_V.py`, composite).

**Repair** (in patches.json). "≤ C′(|S| + |S⁰|)r(p);" → "≤ C(1 + C)(|S| + |S⁰|)r(p);".

---

## Hardest steps checked and found right

- (L) the local theory on compact sets (sec:s27-local): reduction to a symmetric hyperbolic system, the energy
  estimate and identity, the tame product and interpolation exponents, the induction to the tame bound.
- lem:s27-gluing (pasting across spacelike hypersurfaces) and its use in the *Gluing* step of prop:iii-k-1-2.
- lem:s27-cover (a)–(e), including the domain-of-dependence property of 𝔒⁻ and the inclusions with their constants.
- lem:s27-below (i)–(iv), lem:iii-k-6-1 (a)–(c) and lem:iii-k-6-2 (the Neumann-series bound, |V^x| ≤ 2V^t): every
  numerical margin re-derived exactly.
- prop:iii-k-1-2's proof: exterior, forward and backward parts, gluing, uniqueness on 𝒟° ∪ W_ν, the band c′, and the
  constraint propagation (2) with the backward set X.
- lem:iv3-1-1 and c_♮; thm:iv3-2-1 (the cover O₁…O₄ and eq:iv3-2-q); thm:iv3-2-2 (the d = 7 right inverse from the
  d = 4 loss of thm:iv2-2-4).
- lem:iii-k-2-2 and lem:iii-k-2-3: the Θ_j bookkeeping, the 2C_mε₀ bound, the supports via lem:ii-f-1-3 and
  lem:iii-k-6-1 with c = 7/8, T = T̂ + 2.
- thm:iii-k-3-2: the scales c₁ = 1/8, c₀ = 1/64, (T1)–(T3) for t = t^♭_* − T̂ with ρ_I^(1/2) at ℓ = ½, and
  d_1 = 22d + 292 + L_P against prop:uc-data-order.
- prop:iii-k-4-2: κ supported in {t^♭_* ≥ T̂ + c₀/4}, the normal-derivative lemma lem:iii-k-4-1 (checked in
  dimension 5), principal symbol ½g⁻¹(ζ, ζ).
- def:vi-c-admissible, prop:vi-c-adm-exist, thm:vi-c-2-1: Λ_tf ≤ 41/64 and the value at (1/100, 1/100) by arb.
- sec:s27-class ((ℝ⁴)^G = 0, 𝔰𝔬(4)^G = 0, lem:vii-0-1), prop:vii-3-2 (Haar averaging, Π of norm at most 1), and the
  exponent of cor:s27-rate.

Considered and not reported: r^♮ at l. 262 (defined in the adjacent cited lem:ii-c-3-2); the reuse of U at l. 591
(it is the U of eq:iii-c-1-3); "bounded multiples" at l. 1044 (the frames have smooth inverses, lem:iii-c-1-3);
"Λ_tf < 1 whenever e_Υ ≤ ½" at l. 1745 (γ_Υ ≤ ¼ is supplied by (AP0) in the same sentence).

No lines were left unread.
