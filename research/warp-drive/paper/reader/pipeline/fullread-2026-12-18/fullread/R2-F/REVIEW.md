# R2-F: second reading of RR05 (Ch 12) and RR15 (Ch 21)

- Reader: the second reader for batch F, under BRIEF-RR2.md (md5 aa9d85e75675496d48db9b5e0c1b4ddc).
- Start: Fri Dec 18 06:42:03 UTC 2026. Review written from Fri Dec 18 06:59:18 UTC 2026 (both from `date -u`).
- Sources, P = research/warp-drive/paper/reader/, md5 at start and again before writing (unchanged):
  - chapters/21-s02-spectral-high.md e45967d8ccbbdebe011df02980dae224 (Ch 12; the md5 RR05 read);
  - chapters/30-s11-myers-perry.md e3d05d7617c4551d2d517d571febb6bf (Ch 21; the md5 RR15 read);
  - chapters/70-resolvent-bounds.md 23c461bb66c899dfdae79e4604659ac1 (Ch 48, for RR05-m2's consequence);
  - chapters/20-s01, 22-s03, 29-s10, 32-s13, 34-s15, 37-s18, 38-s19, 43-s24, 65-harmonic: grep and the lines around
    each use of the labels involved, only.
- Line numbers below are those of the source files, not of a patched copy.

## Verdicts

- **RR05: CONFIRMED WITH CHANGES.** All six findings stand at their grades. The repair of m2 is moved into the
  statement of part (3) (the statement of (5) and Ch 48 read ν′ from the statement, not the proof). The repair of
  m3 is replaced by a one-line repair that does not weaken the proposition. Two own patches: one in Ch 48
  (outside the unit, the consequence the launch message asked about) and one in Remark i-b-relation.
- **RR15: CONFIRMED WITH CHANGES.** Both findings stand at their grades. The m1 patch is extended so that every
  entry of the list names its chart (the unlabelled ρ_+ entry is wrong in two charts if read there).

## RR05 (Ch 12, 21-s02-spectral-high.md)

### RR05-m1 (m): ν in Theorem (1), Prop 8-1 (b) and Prop 5-3. CONFIRMED; patches kept as they are.

- The family is defined only for |z| ∈ [½, 2] (line 57). Secs. i-b-4 to i-b-7 work on compact Z inside that annulus
  (line 624), and every statement Prop 8-1 calls on is stated for such Z: Props 5-2, 5-3, 5-5, 7-1, 7-2, Cor 7-3
  (line 1671: "Z as in [[sec:i-b-4]]"; line 1751: "z ∈ Z").
- |z_0 + iν| ≤ 2 holds exactly for ν ≤ √3 (r2f_rr05.py, exact). So line 196 ("For ν ≥ 0"), line 1790 ("For ν ≥ ν_1")
  and line 1031 ("ν_1 > 0") reach z at which the family is not defined.
- The repair is correct and costs nothing. I searched every chapter for every use of thm:i-b-1-3, its equations
  (i-b-1-6, i-b-1-7, i-b-1-8), prop:i-b-8-1, prop:i-b-8-2, eq:i-b-8-1, eq:i-b-8-3, eq:i-b-8-chain and prop:i-b-5-3.
  - No chapter outside Ch 12 cites part (1), part (2) or part (4) as a result. 29-s10:1107 cites the proof of (4)
    for a technique only.
  - Every other use is of (3) or (5): 20-s01:1419–1422, 22-s03:1293, 29-s10:1117, 1133, 1140, 1154, 1471, 1483,
    32-s13:577, 582, 674, 1023, 1027, 34-s15:881, 37-s18:706 and 788–790, 38-s19:956–958, 43-s24:279,
    65-harmonic:458–460, 70-resolvent-bounds:888, 916, 1659.
  - (3) and (5) need part (1) only at ν = 2ν′. Once ν′ ≤ √3/2 (m2) that is ν ≤ √3.
  - 37-s18:706 and 29-s10:1131 use real σ only, where z = ±1.
  - The one use of Prop 8-1 outside Ch 12 is Ch 48's Lemma rb-absorption (c), which needs part (b) at ν = 2ν′ ≤ √3
    once ν′ ≤ √3/2 (see m2).
  - Inside Ch 12: (4) inherits the range of (1), (5) uses (4) at ν = 2ν′, and Prop 5-3 is used only in Prop 8-1 (a),
    with ν_1 small.
  - So no use needs ν > √3.
- Own finding RR05-r2-2 (n) is the consequence of this repair in Remark i-b-relation (below).

### RR05-m2 (m): the proof of (3) needs ν′ ≤ √3/2. CONFIRMED; repair MODIFIED.

- Lines 1871–1873: "Otherwise |Re σ| ≥ |σ|√(1 − ν′²) and Im σ < ν′|σ| ≤ 2ν′|Re σ|". The second inequality needs
  √(1 − ν′²) ≥ ½, that is ν′ ≤ √3/2. The same holds for "½|σ| ≤ h⁻¹" at line 1926.
- On the case Im σ < ν′|σ|, write t := Im σ/|σ| ∈ [0, ν′). Then Im z = t/√(1 − t²) and |z| = 1/√(1 − t²), both
  increasing in t. So the supremum of Im z is ν′/√(1 − ν′²), and it is at most 2ν′ exactly when ν′ ≤ √3/2.
- The referee's counterexample is right, in exact arithmetic:
  - σ = √1164 + 94i has |σ|² = 10000 and Im σ = 94 < 95 = (19/20)|σ|;
  - Im z = 94/√1164 > 19/10, since 94² = 8836 > 3.61 · 1164;
  - Im z > √3 and |z|² = 10000/1164 > 4.
- The counterexample is invariant under σ ↦ λσ, so it exists beyond any C_0. Every ν′ ∈ (√3/2, 1) fails in the same
  way (r2f_rr05.py).
- The grade is right. ν′ is a free choice, and every use downstream is satisfied by ν′ ≤ √3/2 (the list under m1).
- **Why the repair moves.** The referee's patch fixes ν′ inside the proof. But ν′ appears in the statement:
  - (5), lines 215–216, reads "h := |Re σ|⁻¹ if Im σ < ν′|σ|" with ν′ from (2), and (2) says "For ν′ > 0" (line 203);
  - Ch 48 reads it from the statement and takes ν′ ∈ (0, 1);
  - read with ν′ ≥ 1, (5) is not even meaningful at σ ∈ iℝ, where Re σ = 0.

  So the restriction belongs in the statement. In the final set:
  - (3) opens "Fix ν′ ∈ (0, √3/2] in (2)" and states the split by ν′ that (5) and line 1871 already use;
  - the proof of (3) opens "As ν′ ≤ √3/2, √(1 − ν′²) ≥ ½."

  This weakens nothing that is used.
- **Ch 48 (the question in the launch message): its use survives, with one patch (own finding RR05-r2-1, m).**
  - The text, 70-resolvent-bounds.md:1552–1566 (Lemma rb-absorption (c)), sets C_0 := h_1⁻¹(1 − ν′²)^(−1/2), "where
    ν′ ∈ (0, 1) is the constant of [[thm:i-b-1-3]] (2) used in [[sec:i-b-8-4]]".
  - Its proof needs the chain eq:i-b-8-chain at z = hσ, with C and h_c the constants of Prop 8-1 (a)–(c). For
    ν′ ∈ (√3/2, 1), z leaves z_0 + i[0, 2ν′] (the ν at which sec. 8-4 takes part (b)) and reaches Im z > √3, |z| > 2.
    At ν′ = 19/20, some |σ| ≥ C_0 gives Im z > √3 (r2f_rr05.py). So as printed it rests on the broken step, and on
    Prop 8-1 (b) outside the range m1 establishes.
  - With ν′ ≤ √3/2 every step holds, and nothing is lost: the constants only improve, C_0 ≤ 2h_1⁻¹ and
    (1 − ν′²)^(−(1−δ)/2) ≤ 2. I checked this on 400 exact samples: h < h_1, z ∈ z_0 + i[0, 2ν′] and |z| ≤ 2.
  - No other statement uses the range. lem:rb-absorption is cited only in the chapter's overview (70:25), and
    eq:rb-high-energy nowhere outside its lemma (grep of every chapter).
  - Grade m: a parameter range wider than the one its source proves, closed by narrowing it at no cost.
  - Patch RR05-r2-1: "ν′ ∈ (0, 1)" → "ν′ ∈ (0, √3/2]" at 70:1555.
  - This file belongs to unit RR38, which has no patches yet. **The coordinator should carry RR05-r2-1 to RR38's set,
    or keep it here, but not both.**

### RR05-m3 (m): the consequence of Prop 6-7 for ϵ ≥ γ_+ − γ_−. CONFIRMED; repair REPLACED.

- The hypothesis γ_− < β < γ_+ < β′ (line 1570) fails for β = γ_− + ϵ once ϵ ≥ γ_+ − γ_−, so the consequence (lines
  1575–1576, 1599–1600) and Thm 6-8 (line 1604; its proof at 1612–1619) are not covered as written. The grade is right.
- The referee's repair (restrict ϵ, and add a monotonicity sentence to the proof of Thm 6-8) is correct. But the
  proof of Prop 6-7 never uses β < γ_+:
  - (a) uses Prop 6-4, which needs β > γ_−, and Prop 6-1 at Im z = hβ′, which needs β′ > γ_+;
  - (b) and (c) use only β < β′.
- So the simpler repair is to drop that hypothesis. Patch RR05-m3 (final): "Let γ_− < β < γ_+ < β′." → "Let
  γ_− < β < β′ with β′ > γ_+." This is the range [Hin26c, Lemma 9.33] takes, as the referee reports from the source.
  - The consequence then holds as stated, for every ϵ > 0.
  - Thm 6-8 needs no change.
  - The one other use, Ch 48's κ_Γ = 2^(−3/2) for β = γ_− + ϵ, β′ = γ_+ + ϵ (70:1612), is unaffected.
- Exact checks (r2f_rr05.py):
  - the identity (β′ − η)/(β′ − β) = δ_Γ(η − ϵ) on [β, β′] holds for every ϵ > 0;
  - the referee's alternative argument also holds: β := γ_− + ϵ′, β′ := γ_+ + ϵ gives an exponent ≤ δ_Γ(η − ϵ).
- The referee's two m3 patches are not in the final set. They are not wrong, but superseded.

### RR05-m4 (m): Lemma 6-9's "with forward replaced by backward". CONFIRMED; patch kept.

- V := ςH with ς = ϵ_♭z_0 is defined per 𝐏 ∈ {P, P*} (lines 1251–1264): "the future field z_0H for P, the past field
  for P*".
- The one use, Thm 6-8 (ii) (lines 1633–1638), checks the forward V-flowout in the ♮ notation of the operator at
  hand, so for P* it is forward along the past field. That is right, because (P*)⁻¹ = (P⁻¹)* carries wavefront
  forward along its own V. The lemma's parenthetical reverses it a second time.
- The lemma's proof (cor:i-b-4-6 along the 𝐏″-field from the elliptic set of the absorption) is that of the patched
  statement.
- The patch is correct and changes nothing else.

### RR05-n1 (n): Lemma 6-0 (c), "a scalar". CONFIRMED; patches kept.

- From eq. i-b-1-3 at Re z = z_0, the change of h⁻¹ Im_h P is h⁻¹ Op_h(Im G_z) plus (Im z)(Re_h T − h⁻¹ Op_h(τ_1)).
- I checked this exactly in a 3 × 3 model, with a non-standard fibre inner product and both z_0. The extra term is not
  a multiple of Id.
- Only its size O(Im z) is used: Prop 6-1 works "up to O(Im z)", and in Prop 6-4's range Im z = O(h).

### RR05-n2 (n): sec. 9's "two arguments by contradiction". CONFIRMED; patch kept.

- Part (a) of the proof of Prop 6-7 absorbs directly. The absorbed term is h^M‖u‖_(−M𝟏), and ‖u‖_(−M𝟏) ≤ h^M‖u‖ in
  L².
- The only argument by contradiction in the chapter is Prop 6-4's (grep for "contradict" and "subsequence": lines
  1419–1488).

### Own findings, RR05

- **RR05-r2-1 (m)**, 70-resolvent-bounds.md:1555: Ch 48's range ν′ ∈ (0, 1). See m2 above; patch in the final set.
- **RR05-r2-2 (n)**, 21-s02-spectral-high.md:227–228: "The statement differs from [Hin26c, Theorem 9.16] in dimension
  4 + 1 in three points."
  - Once m1 restricts (1) to ν ≤ √3, the statement differs in a fourth point. The remark itself says, at line 236,
    that the source asserts (1) "for z ∈ ±1 + i[0, ν]".
  - Patch: "in three points." → "in four points. Part (1) takes ν ≤ √3, so that z stays in the family of
    [[sec:i-b-1-3]]." (rewrapped).
  - This applies only together with RR05-m1.

### Local look around the m sites (nothing further found)

- Lines 186–240: Theorem i-b-1-3 and the two remarks.
- Lines 1025–1060: Prop 5-3, with its thresholds.
- Lines 1525–1665:
  - Lemma 6-5;
  - the three lines lemma;
  - Prop 6-7 (a)–(c): the rectangle, A_1 ≤ A, Λ = log σ_0, the exponent 2 − t = 1 + (β′ − η)/(β′ − β);
  - Thm 6-8 (i)–(ii): K_f, the flowout off Γ(c/2), v = (P′)⁻¹f_u − (P′ − iz_0Q̃)⁻¹f_u;
  - Lemma 6-9's remainder bookkeeping (O(h^∞)‖f‖_(−M𝟏) is right, since GX ∈ h^∞Ψ^(−∞)).
- Lines 1780–1930:
  - Prop 8-1 (a)–(c) (β := ½γ_− > γ_−);
  - the proof of (3);
  - the proof of (5) (a)–(c): the h powers h^(−k′)h⁻²h^(k′+1) = h⁻¹ and h² · h^(−1−δ) = h^(1−δ) ≤ (2/|σ|)^(1−δ), and
    the exponent (l + 1)(−1 + δ) + l ≤ −1 + (j + 1)δ.
- One remark, not a finding:
  - In Thm 6-8 the list "h < h_0, ϵ > 0" puts h_0 before ϵ, while Prop 6-7's h_0 depends on ϵ.
  - The gap between the two thresholds is covered by eq:i-b-6-6, whose h⁻² loss is absorbed into C_ϵ for h bounded
    below.
  - Prop 8-1 fixes ϵ first.
  - So nothing changes.

## RR15 (Ch 21, 30-s11-myers-perry.md)

### RR15-m1 (m): Lemma iii-b-3-5 (c), "the other coordinates fixed". CONFIRMED; patch CORRECTED.

- I pulled every coordinate of every chart of eq. iii-b-2-2 (lines 595–603) back under t ↦ t − T, exactly
  (r2f_rr15.py).
- The printed list (lines 800–803) is right in four charts and wrong in three:
  - near I₀ ∩ ℐ⁺, ρ_I ↦ ρ_I(1 + ρ₀T_m);
  - near ℐ⁺ ∩ ι⁺, ρ_I ↦ ρ_I(1 − ρ_+T_m);
  - near the interior of ι⁺, v ↦ v − ρ_+T_m.
- The grade is right. The missing factors are 1 + O(ρ) since T_m ∈ ρC^∞ (ρ = ρ₀ρ_I and ρ_Iρ_+ there), v is not a
  defining function, and the conclusion stands.
- The referee's patch is correct. It leaves the entry "ρ_+ ↦ ρ_+(1 − ρ_+T_m)⁻¹" unlabelled while the new entries name
  their charts. That entry holds only near ℐ⁺ ∩ ι⁺: in the two charts where ρ_+ = 1/|x| it is fixed, and the entry
  read there is false (checked).
- The final patch therefore names the chart of every entry: ρ₀ and ρ_I near I₀ ∩ ℐ⁺, ρ_+ and ρ_I near ℐ⁺ ∩ ι⁺, v near
  the interior of ι⁺, with the other entries as printed. The same lines are rewrapped.
- This is the referee's repair with one label added, kept under the id RR15-m1. I count the unlabelled entry as an n
  folded into it, not as a separate patch.

### RR15-n1 (n): Step 3 of Lemma iii-a-3-2, the sign. CONFIRMED; patch kept.

- (x∂_x − y∂_y)(ψu) = ψ(x∂_x − y∂_y)u − yψ′u, with a negative control on the printed +.
- The factor 1 − χ may be inserted, since χ ∈ C_c^∞([0, ¾)) (line 1657) vanishes on supp ψ′ ⊂ (¾, 1).

### Local look (nothing further found)

- Lemma iii-b-3-5 (a), (b): T_m = 2m^(1/2) artanh(m^(1/2)/ϱ) and its odd series. The pulled-back (t, |x|) block, using
  f/(|x|² − m) = |x|⁻². The inverse and the time translation on {|x| ≤ 2R₁}. The bundle map, with T_m′ ∈ ρ²C^∞.
- Step 3 of Lemma iii-a-3-2:
  - the solution formula ∫_y^1 f(xy/s, s) ds/s, checked symbolically on a test polynomial;
  - the Cauchy–Schwarz chain: ∫_y^1 s^(β−1) ds ≤ |β|⁻¹y^β, the substitution t = xy/s, and ∫_t^2 x^(β−1) dx ≤ |β|⁻¹t^β;
  - (1 − ψ)u^♭ = (1 − ψ)(1 − χ)u^♭, and (xy)^(−α) commutes with x∂_x − y∂_y.

## Patches (step 3 of the brief)

- RR05/patches.final.json, 12 entries:
  - RR05-m1 ×3, m4, n1 ×2, n2: the referee's, unchanged;
  - RR05-m2 ×2: statement and proof of (3), replacing the referee's one;
  - RR05-m3 ×1: replacing the referee's two;
  - RR05-r2-1: Ch 48;
  - RR05-r2-2: the remark.
- RR15/patches.final.json, 2 entries: RR15-m1 corrected, RR15-n1 unchanged.
- Checks on every entry:
  - each old string occurs exactly once (the coordinator's chkpatch.py: 12/12 and 2/2 OK);
  - no new line exceeds 120 characters (the long lines of each patched file are exactly those of the source);
  - no file or program names and no code; every [[label]] resolves.
- Applied to copies of P/ (R2-F/tmpF-RR05, tmpF-RR15, tmpF-both; sequential application, each old unique at its
  turn), and assemble.py --check and lint.py --chapters were run inside each copy:
  - labels 5511, problems 0;
  - 62 files, 0 hits.
- The referee's own sets were applied the same way (tmp-RR05, tmp-RR15): also 0 problems and 0 hits.
- The diff of the patched copy against P is in checks/final_diff.txt.

## Checks run and tools

Python 3.13.18, sympy 1.14.0, mpmath 1.3.0; every job at nice 19 with the brief's limits.

**Referee's scripts, all run, all pass:**
- RR05 c01, c02, c03, c04, c05, c06.
- RR15 mp_coords.py (11 checks), indicial_roots.py (94), patch_check.py.

**What each referee script tests:**
- **c06 (m1, m2).** Exact, and it can fail. Its "ν′ ≤ √3/2" direction is a sample over ν′ = 0.01, …, 0.86, but the
  claim is the one-line equivalence I prove exactly.
- **c04 (d) (m3).** Tests the identity and the failing range exactly, with sampled ϵ.
- **c01, last check (n1).** Exact with rational matrices, and it can fail. Its (d) is numerical sampling (578 roots),
  orientation only.
- **c03.** Grid checks for the inequalities it names, orientation only. The algebraic identities in it are exact.
- **c05.** Compares an exact expansion with numerical derivatives to 10⁻³⁹. That is adequate for an identity, though
  not a proof.
- **mp_coords (c).** Exact, and it can fail. It covers the three wrong charts but not the four right ones, which my
  check adds. Its boost check is numerical at |x| = 10⁸ and is orientation only (it bears on no finding).

**Mine, in R2-F/checks:**
- **r2f_rr05.py (20 checks, exact).** Covers:
  - m1;
  - m2: the supremum by monotonicity, the exact counterexample and its scaling, the failure for every ν′ in
    (√3/2, 1);
  - Ch 48 (c): with ν′ ≤ √3/2, and as printed;
  - m3: the identity, the alternative argument, monotonicity;
  - n1: the 3 × 3 model, with a negative control.
- **r2f_rr15.py (all charts exact).** Includes negative controls on the printed list, the ρ_+ entry, the Leibniz sign,
  and the solution formula.
- **make_finals.py** writes the two final sets; **applycheck.py** applies them to a copy. Outputs: r2f_rr05.out,
  r2f_rr15.out, final_diff.txt.
- Nothing was written in the repository. No network was used for the paper's text.
