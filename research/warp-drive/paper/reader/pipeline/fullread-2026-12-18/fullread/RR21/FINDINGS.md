# RR21 — findings

## Header

- **Unit:** RR21, Chapter 25, `chapters/34-s15-linearised.md`, lines 1–1957 as listed in UNITS.tsv. The file has
  1956 lines. **All 1956 lines were read, in order.**
- **Brief:** `BRIEF-RR.md`, md5 0d7c848d6551a8aee25fcf8b6b5d3a4c.
- **Files read, with md5 at the start of the read** (P = research/warp-drive/paper/reader/):
  - P/chapters/34-s15-linearised.md, 86555dcd5b63c36b3c3266b8c7e14a3d, lines 1–1956 (the unit, all of it).
  - P/STYLE.md, 991a0b238a9ae05b937fe81a2a2d67a4 (house style for the patches).
  - P/chapters/32-s13-gauge-potential.md, b45d98ea75680b7a1b484a9bf4fabf87. Read for the cited statements only:
    lem iii-d-4-1, eq iii-d-4-2, eq s13-dets, prop iii-d3-3-1, prop tf-gauge-explicit, eq tf-lambda.
  - P/chapters/33-s14-constraint-damping.md, 8c40a5e302ab2a442d800e2765028360. Read for the cited statements only:
    thm iii-e-1-1, sec iv4-0, eq iv4-0-1, prop iii-e-3-1, lem iii-e1-2-2, lem iii-e1-2-3, prop iii-e1-3-1,
    thm t49-uniform.
  - P/chapters/30-s11-myers-perry.md, e3d05d7617c4551d2d517d571febb6bf. Read for lem iii-b-6-2 and eq iii-b-6-5.
  - P/chapters/98-references.md, 41ba2c4769ed902240c1cd372849abb1. Grep only, for [Hin26], [KI03], [Hin24b].
  - Every [[label]] in the unit resolves to a definition.
  - I read nothing under P/notes/ or P/proofs/, and not P/STATUS.md or P/OPEN-WORK.md. I used no program under
    P/pipeline/.
- **Cited literature, read by identifier through alphaXiv:**
  - [KI03] = Kodama–Ishibashi, hep-th/0305147v3.
  - [Hin26] = arXiv:2606.28253v2. Section 8, the introduction pp. 17–19, footnote 78 (p. 155), and
    §11 pp. 259–299.
- **Start:** Fri Dec 18 06:03:28 UTC 2026. A context break came at 06:25:09; I resumed from my own notes.
- **End:** Fri Dec 18 06:46:45 UTC 2026.
- **Earlier partial work:** a referee began this unit on 2026-12-13 and was stopped by a pause, leaving scripts in
  RR21/checks/. I read each script and ran it myself before relying on it. static_scalar_converse.py was not run: it
  only prints, and static_scalar_necessity.py replaces it.
- **Tools:**
  - Python 3.13.18 (the bare `python3` here).
  - sympy 1.14.0 for all algebra, with exact rationals.
  - mpmath 1.3.0 and python-flint 0.9.0, available for numbers. The numbers checked here are exact, so neither was
    needed.
  - Every script runs as it stands with `python3 <script>` from RR21/checks/. Logs are in RR21/logs/.

### What was checked by computation (script → what it settles)

| Script | What it settles |
|---|---|
| `sbar_spectrum.py` | det(ν − S̄) for eq iii-f-3-1 factors as printed. Every eigenvalue is ≥ 0, and min spec S̄ = 0 (lem iii-f-3-1). |
| `horizon_K.py` | eq iii-f2-1-1, the horizon subprincipal factorisation det(ν − K), and the threshold ϑ_L read from it (lem iii-f2-1-1). |
| `trapped_phi.py` | The values of Φ on the trapped set, monomial by monomial (prop iii-f-4-1). |
| `indicial.py` | The indicial determinants by type (s0, s1, s2, v1, v2, t2), the gauge-condition coefficient, and the indicial solutions at 0 (prop iii-f1-2-3, lem iii-f1-2-5). |
| `ki_potentials.py` | The KI03 master potentials and exponents at n = 3, K = 1, Λ = 0, m₀ = 2M, and the tensor and vector exponents used in thm s15-ki. |
| `low_sectors.py` + `tangherlini.py` | lem s15-low (a)–(c): the Einstein tensor, its linearisation, and the corollary. |
| `delta_gamma.py` | Every listed component of δΓ for h of lem s15-low (b), lines 994–998. The unlisted ones vanish, and δΓ^a_(aμ) = ½∂_μ tr h. |
| `static_scalar.py` | The static scalar flow eq iii-f3-3-1 satisfies f(fΦ′)′ = V_S Φ. r²V_S → κ + 3/4, with exponents l + 3/2 and −l − 1/2. |
| `static_scalar_necessity.py` | The converse taken from KI03 (S0) in Step 3 of thm iii-f3-3-1. For static scalar type with f_a = H_T = 0, D Ric = 0 forces f_tr = 0, and then the flow eq iii-f3-3-1 uniquely (symbolic κ and S(χ)). |
| `flux_pairings.py` | On Minkowski R^(1+4): eq s15-p0p1, the divergence forms (a)–(c), the sphere moments 2π²R³ and (π²/2)R⁵δ_ij, the representatives (mass, rotation, boost pair), the five fluxes, the 11×11 determinant 3π²((3π²/2)m)⁴(2π²m)⁶, prop np-10-34-iv (a)–(d), the bracket step of lem iii-f4-4-1 (2), the arithmetic of rem s15-window, and the 4+1 values 8πṀ, 8πJ̇, 4πM(q·c) with M = 3πm/8 and J = πma/4. |
| `z0_coincidence.py` | RR21-n2: at z = 0, 2 − ι^Υ_(sl,l+2) = −l and 1 + ι^Υ_(sl,l+1) = l + 2. The other two ι-entries meet bounds only, and for z ∈ (0, ½] nothing meets. |
| `make_patches.py` | Writes patches.json. It checks that each `old` occurs exactly once and that every spliced line is ≤ 120 characters (all PASS). |

## Counts

| Grade | Count |
|---|---|
| M | 0 |
| m | 0 |
| n | 3 |

## Findings

### RR21-n1 (n) — the normalisation of the quoted [Hin26] values

- **Where:** 34-s15-linearised.md:1798–1800.
- **Quote:** "The values of [Hin26] ([Hin24b]'s normalisation 2L, and dt for the s0 dual state) are −16πṁ_K,
  −16πm_K(q · ȧ) and 8πm_K(q · c), m_K the Kerr mass; in each dimension the three are ∓8π times the mass and angular
  momentum and 4π times the mass times the centre of mass, in the normalisations used."
- **What is wrong:** "In each dimension … in the normalisations used" does not hold for the values just quoted. In
  [Hin26]'s normalisation 2L, the values are −16π times the mass and 8π times the mass times the centre of mass. The
  pattern ∓8π / ∓8π / 4π holds only with L normalised as in this chapter:
  - in 3 + 1, after halving [Hin26]'s values;
  - in 4 + 1, the values here are 3π²ṁ = 8πṀ, 2π²m⟨Ȧ, A′⟩_F = 8πJ̇ and (3π²/2)m q·c = 4πM(q·c), with M = 3πm/8
    and J = πma/4.

  A reader who takes the sentence at its word would expect −8πṁ_K in [Hin26] and find −16πṁ_K. No result depends on
  the sentence.
- **Evidence:**
  - flux_pairings.py: the 4+1 values and their conversion to 8πṀ, 8πJ̇, 4πM(q·c).
  - [Hin26, Lemma 8.12] prints −16πṁ, −16πm(q·ȧ) and 8πm(q·c).
  - A hand computation in 3 + 1 with normalisation L and dual state −dt gives 8πṁ, which is half of [Hin26]'s value.
- **Repair (local, in patches.json):**
  - old: "mass times the centre of mass, in the normalisations used."
  - new: "mass times the centre of mass, with L normalised as here; in the normalisation 2L of [Hin26] they are twice
    these."

### RR21-n2 (n) — "the first and third pairs" is undefined

- **Where:** 34-s15-linearised.md:487–488.
- **Quote:** "(at z = 0 the first and third pairs would meet, which is why z > 0 is assumed)"
- **What is wrong:** The two chains before the quote list roots and bounds together, and no "pairs" are named, so a
  reader cannot tell which entries meet. At z = 0, Q_l has roots l(l + 1) and (l + 1)(l + 2), so ι^Υ_(sl,l+1) = l + 1
  and ι^Υ_(sl,l+2) = l + 2. Two root coincidences follow:
  - 2 − ι^Υ_(sl,l+2) = −l, which is the coincidence z > 0 is needed to avoid;
  - 1 + ι^Υ_(sl,l+1) = l + 2, likewise.

  The other two ι-entries, 2 − ι^Υ_(sl,l+1) = 1 − l and 1 + ι^Υ_(sl,l+2) = l + 3, meet chain bounds, not roots. The
  conclusion (z > 0 is needed) is right.
- **Evidence:** z0_coincidence.py checks l = 2 to 39 exactly, and confirms that for z = 1/100 and ½ (l = 2, 3, 10)
  each ι stays inside (l + j, l + j + ¼).
- **Repair (local, in patches.json):**
  - old: "(at z = 0 the first and third pairs⏎would meet, which is why z > 0 is assumed). "
  - new: "(at z = 0, 2 − ι^Υ_(sl,l+2)⏎would meet −l and 1 + ι^Υ_(sl,l+1) would meet l + 2, which is why z > 0 is
    assumed).⏎"

### RR21-n3 (n) — the hypothesis of [Hin26, footnote 78] is misattributed

- **Where:** 34-s15-linearised.md:815–816, and again at 1952–1953 in Remark (b).
- **Quotes:**
  - Lines 815–816: "2, the threshold s > 5/2 of [Hin26, footnote 78], is its value without the damping (γ_C = 0)."
  - Lines 1952–1953: "(b) The threshold s > 5/2 of [Hin26, footnote 78] is that of the operator without constraint
    damping; [[lem:iii-f2-1-1]] gives the threshold with it."
- **What is wrong:** [Hin26, footnote 78] (p. 155) reads: "s > 5/2 works when γ^Υ_(H+) = 0, and thus s ≥ 3 works also
  for all small γ^Υ_(H+)."
  - The condition there is on the horizon gauge modification γ_(Υ,H). It says nothing about constraint damping.
  - [Hin26] keeps the damping on throughout ((1 − e_C)(1 − v_C)γ_C > 100, §11, p. 218).
  - So [Hin26]'s 5/2 is a sufficient threshold for the damped operator, not the threshold of an undamped one.
  - The chapter's own formula agrees with this. With y = 0, ϑ_L = max(0, 2 − 2x) ≤ 2 for every x ≥ 0, so s > 5/2
    works whatever the damping. The value 2 is attained exactly at x = 0.

  The numbers in the chapter are right. Only the reading of the source is off, and it could lead a reader to think
  [Hin26] works without damping. Lemma iii-f2-1-1 itself is unaffected (horizon_K.py confirms eq iii-f2-1-1).
- **Evidence:** the footnote text, read from arXiv:2606.28253v2 by identifier; horizon_K.py; and the max-formula at
  line 813.
- **Repair (local, two entries under this id in patches.json):**
  - Site 1:
    - old: "2, the threshold s > 5/2 of [Hin26, footnote⏎78], is its value without the damping (γ_C = 0). "
    - new: "2 is its value without the⏎damping (γ_C = 0), which gives the s > 5/2 of [Hin26, footnote 78], stated
      there for γ_(Υ,H) = 0.⏎"
  - Site 2:
    - old: "(b) The threshold s > 5/2 of [Hin26, footnote 78] is that of the operator without constraint
      damping;⏎[[lem:iii-f2-1-1]] gives the threshold with it. "
    - new: "(b) [Hin26, footnote 78] takes s > 5/2, stated there for γ_(Υ,H) = 0; here this is the threshold⏎without
      constraint damping, and [[lem:iii-f2-1-1]] gives the lower threshold with it.⏎"

  (⏎ marks a line break. patches.json holds the exact strings.)

## Hardest steps checked and found right

- **The indicial roots and the factorisation det N_L (prop iii-f1-2-3).** Root lists by type, the chain bounds from
  eq iii-d-4-2, the simple root 0 at s0 and s2 only, the v1 root −2 − 2γ_Cv_C < −101 (γ_Cv_C = h⁻¹/2 ≥ 5×10⁵), and
  ε_ind ≤ δ_50 ≈ 1.94×10⁻⁸ at (e_Υ, γ_Υ) = (1/100, 1/100). The monotonicity of ι^Υ in z through Q_l was also checked.
- **The spectrum of S̄ (lem iii-f-3-1)**, the trapped-set grading Φ (prop iii-f-4-1), and the horizon threshold
  det(ν − K) (lem iii-f2-1-1).
- **thm s15-ki against KI03 (hep-th/0305147v3).**
  - Every equation and page cited was checked: (2.4) p. 4, (5.1) p. 13, (5.3)–(5.17) pp. 13–15, (2.7)–(2.24)
    pp. 5–7, (3.1)–(3.12) pp. 8–9, (4.1)–(4.3) p. 11.
  - The potentials Q, Q_X, Q_Y, V_T, V_V, F, X_a, Φ, H at n = 3, K = 1, Λ = 0 agree.
  - The Z̃ form at ω = 0 from (2.24a) agrees.
- **The low sectors (lem s15-low) and the δΓ list.**
- **The static scalar flow in both directions (thm iii-f3-3-1, Step 3).** The forward direction and the converse,
  which needs elimination of second derivatives among the tt, rr and trace equations.
- **The pairings at infinity as fluxes (eq s15-p0p1, (a)–(c))**, the representatives (KS − static =
  δ*(−2r⁻¹dt), the boost pair with P_0h = 0 = P_1h + P_0h̆), the five fluxes, and the block-triangular 11×11 matrix
  with its determinant.
- **ℓ♯ (sec iii-f4-4).** Its convergence with boundary terms O(R^(1−C_0)), and the b-independence of c(V, W).
- **lem iii-f4-4-1 (2).** The normalisation of h^(≤2) matches prop iii-d3-3-1 (2). The images of ad_(εE12) and
  ad_(εE13) span 𝔰𝔬(4). The leading term 2mρ³(dt_* + 2d|x|) = 2m|x|⁻⁴(dt̄ + d|x|) agrees with eq iii-e1-2-2.
- **prop iii-f4-5-1, Steps 1–4.** In Step 4, α_C + 2 ∈ [−C_0, −1) is possible since C_0 > 1, and η = 0 follows from
  thm iii-e-1-1 (2).
- **lem iii-f4-3-1 (1)–(4) with its proof**: the excesses, the gauge and time-origin changes, and the ℒ_X δ̄*ζ
  argument.
- **rem s15-window.**
  - The order α − μ (+ j) agrees with [Hin26, (1.23), p. 17] and (1.27)–(1.29).
  - ⌊2 − α⌋ = 0 companions for α ∈ (1, 2].
  - The root lists at s2, v2 and t2 agree with prop iii-f1-2-3, and −3 is not a root there.
  - The demand u = O(t_*^(−2−ϵ)) with sources O(t_*^(−4−ϵ)) agrees with [Hin26, Cor. 11.66, (11.148), Rem. 11.60].
- **Remarks on [Hin26].**
  - (a): G² = Id holds only in 3 + 1, and G⁻¹ = Id − ⅓g tr in 4 + 1.
  - (c) is confirmed against [Hin26]. Step 2 of the proof of Prop. 8.14 prints "−8πm a(V_1) = v_b" where (8.33)
    with (8.35) gives +8πm a(V_1) = v_b, and (8.35) prints λ_(b,s1) where λ_(b,v1) is meant.
  - [Hin26, Lemma 8.12] prints the three values as the chapter quotes them.
- **Hypotheses of cited results**, each checked against its source:
  - (C1)–(C4′) against thm iii-e-1-1 (3);
  - thm t49-uniform (h ≤ 10⁻⁶, z ≤ ½);
  - prop tf-gauge-explicit (Λ_tf ≤ 41/64 at e ≤ ½, γ ≤ ¼);
  - prop iii-e-3-1 and prop iii-e1-3-1 (weights);
  - cor iii-f3-4-2 (2), used in Step 3 of prop iii-f4-5-1 with ε_Υ ∈ (0, ½).

## Not verified

- The page citation [Hin26, p. 273] (line 1943). The claim it supports was verified on other pages: pp. 263, 279 and
  294 (Corollary 11.66). Page 273 itself was not retrieved.

## Lines not reached

None. Lines 1–1956 were all read.
