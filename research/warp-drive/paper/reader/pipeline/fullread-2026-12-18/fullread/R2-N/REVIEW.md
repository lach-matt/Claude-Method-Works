# R2-N: second reading of RR18

## Verdict

- **RR18 (Ch 24 part 1, 33-s14-constraint-damping.md lines 1–1220): CONFIRMED WITH CHANGES.**
  - Every finding stands, at the referee's grade.
  - m2's account needs one correction, and its patch is extended to the definition it left open.
  - One n of my own is folded into the corrected M1a patch.
  - patches.final.json has nine entries; patches.json had six.

## Header

- Reader: second reader, batch N. Start Fri Dec 18 07:06:52 UTC 2026; end Fri Dec 18 07:36:34 UTC 2026 (both from
  `date -u`).
- Files read, with md5s. P = research/warp-drive/paper/reader/; the line numbers refer to these versions.
  - P/chapters/33-s14-constraint-damping.md 8c40a5e302ab2a442d800e2765028360: lines 1–140, 140–420, 500–600,
    700–840, 1030–1140 and 1205–1214, plus the lines that cite prop:np-10-13 at 2514 and 3094.
  - P/chapters/30-s11-myers-perry.md e3d05d7617c4551d2d517d571febb6bf: lines 623–660, 773–860 and 1020–1075.
  - P/chapters/34-s15-linearised.md 86555dcd5b63c36b3c3266b8c7e14a3d: lines 88–175, 270–280 and 207–215.
  - P/chapters/36-s17-null-infinity.md d0a0f00b2ac0277e80e68380d2ab373f: lines 352–400, 440–446 and 1728–1742.
  - P/chapters/46-s27-nonlinear.md 35edc8bbf16111bb0d3603cd38e71582: lines 1780–1792 and 1998–2012.
  - P/chapters/70-resolvent-bounds.md 23c461bb66c899dfdae79e4604659ac1: lines 876–890 and 1740–1750.
  - P/chapters/62-interior.md ea14d88b7c1c530aeb2f2e2e161f656a: lines 58–68.
  - P/chapters/20-s01-spectral-bounded.md 37499aa40d743710c92a3076922886c2: lines 80–112.
  - P/chapters/32-s13-gauge-potential.md, 38-s19-forward-cone.md, 45-s26-exterior.md and 71-explicit-constants.md: only
    the lines that cite def:iii-b-6-1 or c_C, read in context.
  - The referee's files: RR18/FINDINGS.md 9119319eba6eacee45566a3d09901254 and RR18/patches.json
    8ffbe81f5c72100c0577415e85395252.
- I did not read P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md or P/pipeline/, nor method/, drive/, extracted/ or
  recovered/.
- Tools: Python 3.13.18 and sympy 1.14.0, exact arithmetic throughout. The paper's own tools (assemble.py --check and
  lint.py --chapters) ran on a temporary copy only.

## Per-finding verdicts

### RR18-M1 (M): CONFIRMED, grade M; the patch is right and complete

- prop:np-10-13 (i), 33-s14:346–348, takes e ∈ [0, 1) (line 339) and says that with the trace weight 1 the symbol has
  the form with e′ = (3e − 1)/2 < 0, "for which B is indefinite".
- The value of e′ is right. With m_tr = 1 and D = 5 the coefficient in the proof of lem:s14-box-c is
  −1 + (3/2)(1 − e) = −e′, which is prop:np-10-12 (i).
- The rest of the sentence holds only for e < 1/3. B(c, c) = −e′G(c) has the sign of e′ because G(c) < 0, and
  B = g⁻¹ is positive on c^⊥. So B is:
  - indefinite for e < 1/3;
  - degenerate at e = 1/3;
  - positive definite on (1/3, 1).
- My script r2_np1013_i.py checks this exactly at e = 1/102400, 1/4, 1/3, 1/2 and 9/10.
- The statement is false on a range it claims, so the grade is M. Nothing elsewhere in the text repairs it: the
  companion statement prop:np-10-12 (iv) carries e ∈ [0, 1/3) (line 195), but np-10-13 (i) does not.
- Every use of prop:np-10-13, in every chapter (grep for the label: twenty in 33-s14, one in 62-interior):
  - 33-s14:106 is the only use of the weight-1 clause. It applies the clause at e_C = 1/102400 < 1/3, where the
    clause holds.
  - The uses of (i) at the weight 2/3 need only B > 0 for e > 0, B-self-adjointness, the characteristic polynomial and
    the negativity criterion, always at e = e_C or for e ∈ (0, 1). They are at 33-s14:538, 822, 1046, 1066–1067,
    1328, 2514 and 3094, and at 62-interior:64.
  - The uses of (ii)–(iii) are at 33-s14:520, 542, 545, 605, 633, 777, 1368, 2629, 2642 and 2757.
  - The patch weakens none of these.
- Patches:
  - RR18-M1b is kept as it is.
  - RR18-M1a is kept with the same content, but enlarged to cover lines 346–348, because my n1 (below) changes the
    same three lines and two patches cannot share them.

### RR18-m1 (m): CONFIRMED, grade m

- 33-s14:123 refers to sec:iii-b-3-1, whose time is the ingoing Kerr–Schild time:
  - 30-s11:659, eq:iii-b-3-2, gives g^KS = η + H(dt + ℓ_A)², and ℓ₀ = d|x| at A = 0;
  - eq:s14-tang, the metric of prop:np-10-14, is also ingoing: η + (m/r²)(dt + dr)², checked in r2_m2_time.py (a).
- The outgoing form, which the sentence means, is that of sec:iii-b-3-2:
  - eq:iii-b-3-3 and eq:iii-b-3-4, 30-s11:777 and 787;
  - its pull-back is checked in r2_m2_time.py (b).
- The conclusion, a change of O(m₀|x|⁻³) d|x|, is right. This is a wrong reference that a reader can recover, so m.
  The patch is right.

### RR18-m2 (m): MODIFIED; grade m stands, the account is corrected, and the open question is settled

- **Correction.** FINDINGS says that sec:iii-e-1 "at present does not state" the difference c_C − c̄_C ∈ ρ³C^∞. It
  does, at 33-s14:83–85: "c_C differs from the model's |x|⁻¹(dt̄ − v_C d|x|) by ρ³C^∞". Both lem:iv4-1-2
  (33-s14:1103–1104) and lem:iii-f-2-1 (34-s15:134) cite it there.
- **What is wrong.** The hypothesis at 33-s14:37–38 asks for c_C = |x|⁻¹(dt − v_C d|x|) exactly for large |x|, and
  thm:iii-e-1-1 (line 56) applies the operator to a c_C that does not meet it. The referee's patch for line 38 is right.
- **Settled: def:iii-b-6-1 is stated at 30-s11-myers-perry.md:1029–1032.** It asks for the same exact equality, and
  the c_C actually used does not meet it.
  - The c of prop:np-10-14 is written in the ingoing time of eq:s14-tang. Placed on M by Φ_(m₀) of eq:iii-b-3-3, so
    that it stands to g_(b₀) as c stands to g^KS_(m₀), it is, for |x| ≥ 3r₀:

        c_C = |x|⁻¹(dt − v_C d|x|) + a_C d|x|,     a_C = 2m₀|x|⁻¹(|x|² − m₀)⁻¹ = 2m₀ρ³(1 − m₀ρ²)⁻¹.

  - a_C vanishes nowhere, so the exact clause fails at every large |x|.
  - Taken through the static time, as 33-s14:121–124 argues, the term is m₀|x|⁻¹(|x|² − m₀)⁻¹ d|x|. It is in the same
    class.
  - Either way the correction is a function of |x| alone in |x|⁻³C^∞, times d|x|.
  - r2_m2_time.py (c) checks all of this.
- **Grade: m, not M.** No proof uses the exact equality. Every citation of def:iii-b-6-1 that concerns c_C, and every
  passage in the other chapters that states c_C's form near infinity, was read: 32-s13:60, 122, 1371 and 1641;
  34-s15:134 and 274; 36-s17:359, 397 and 443; 45-s26:589, 1515 and 1788; 46-s27:1137, 1783 and 2003; 70:881 and
  1745; 71:509. Each needs only one of four things:
  - (a) that c_C is stationary, smooth and in |x|⁻¹C^∞;
  - (b) that c_C − c̄_C ∈ ρ³C^∞;
  - (c) that the c_C used is radial (46-s27:2005, 70:881, 36-s17:397);
  - (d) the model c̄_C alone (36-s17:359, 34-s15:274).
  Moreover the model of the later chapters is not exact either. With t̄ = t_* + |x| and eq:iii-b-3-6, c̄_C differs from
  |x|⁻¹(dt − v_C d|x|) by −8m₀|x|⁻³ d|x| (r2_m2_time.py (d)). So every comparison of an operator with its model
  already absorbs a term of this class, and c_C − c̄_C ∈ ρ³C^∞ holds with or without the exact clause. 70:1745
  already works with c_C − r⁻¹(dt − v_C dr) = O(r⁻³)dr. The defect is in the wording of the definition and of two
  restatements, and one phrase in each closes it.
- **Patches, beyond the referee's RR18-m2, which is kept:**
  - RR18-r2-1 (30-s11:1031–1032, def:iii-b-6-1): "with c_C = |x|⁻¹(dt − v_C d|x|) + a_C(|x|) d|x| for large |x|,
    where a_C ∈ |x|⁻³C^∞", with the next lines reflowed.
    - The correction is radial on purpose. 36-s17:397 cites the definition for rotation invariance of c_C near
      infinity, and a radial correction keeps that citation true; the referee's general class "a term in |x|⁻³C^∞"
      would not.
    - The c_C actually used is radial, so it meets the new definition.
  - RR18-r2-2 (46-s27:2004, (C2)): the list of fixed inputs says the gauge 1-forms "equal |x|⁻¹dt or
    |x|⁻¹(dt − v_C d|x|) for large |x|". That is false for c_C today, whatever happens to the definition. The patch
    aligns it with the definition.
  - RR18-r2-3 (70:882–883): the paraphrase "def:iii-b-6-1 fixes … c_C … for large r, as r⁻¹(dt − v_C dr)" would
    become loose after RR18-r2-1. The patch adds "+ a_C(r) dr" and reflows.
  - These three patches touch the files of RR15 (30-s11), RR32 (46-s27) and RR38 (70). None of those units' patches
    touches these lines. After mine, the following all still apply, each old text occurring once: RR15
    patches.final.json, RR32 patches.json, RR38 patches.json, RR05 patches.final.json, RR23 patches.json and RR19
    patches.json.
- Left as it is: thm:iii-e-1-1 (33-s14:56) and 33-s14:121–124 write the correction as O(m₀|x|⁻³) d|x|. In context it
  is the difference of the differentials of two times that differ by functions of |x|, so a reader sees it is radial
  and in |x|⁻³C^∞. Line 85 states the class.

### RR18-n1 (n): CONFIRMED

- Read literally, ρ_∞⁻¹H_Gρ_∞ = ξf′(r_h), which depends on ξ. β₀ of eq:i-a-1-3 (20-s01:95–98) is ρ_∞⁻¹𝖧ρ_∞ with
  𝖧 = ±ρ_∞H_(G₀).
- The proof (33-s14:804–806) computes the rescaled quantity correctly, and the value 2/r_h stands. c06 checks both
  forms.
- The patch changes nothing else.

### RR18-n2 (n): CONFIRMED

- In the frame dt_*, dx^i, the matrix of S̄^C = h⁻¹M depends on x̂. 33-s14:719 says so of M + 2N, and the proof of
  lem:iv4-1-2 itself allows a change of frame "depending on x̂ alone" (lines 1100–1101).
- The spectrum is constant, and (H2) asks only for S ∈ C^∞(ℝ̄⁴; End). c06 computes M at two directions; the matrices
  differ and the characteristic polynomials agree.
- The patch "independent of t_* and ρ" is right and changes nothing else.

## Own findings

### RR18-r2-n1 (n): prop:np-10-13 (i), 33-s14:346–347, "Hence ℓ(ζ) is negative definite if and only if …" fails at e = 0

- The proposition takes e ∈ [0, 1), but its own proof ("the eigenvalues are real, ℓ(ζ) being B-self-adjoint", line 389)
  needs B > 0, that is e > 0.
- At e = 0, B(½ℓ(ζ)c, c) = ⟨ζ, c⟩G(c) − G(c)⁻¹⟨ζ, c⟩G(c)² = 0 for every ζ. So ℓ(ζ) is never negative definite for B,
  in the sense the chapter uses at line 1066.
- Yet the criterion holds, for instance at ζ = c, where ⟨c, ζ⟩ = G(c) < 0 and 2⟨c, ζ⟩² > 0.
- Every use is at e = e_C or with e ∈ (0, 1), so no result is affected. At e = e_C, the script finds that the criterion
  and the negativity of the form agree on ten covectors of both signs.
- Patch: inside the corrected RR18-M1a, "Hence, for e > 0, ℓ(ζ) is negative definite if and only if …".
- Evidence: r2_np1013_i.py, part 2.

The local look found nothing else:
- 33-s14:17–58, the setup and theorem around m2;
- 33-s14:95–131, sec:iv4-0 around m1;
- 33-s14:327–410, prop:np-10-13 around M1;
- the statements cited there: prop:np-10-12 (i) and (iv), lem:s14-box-c, eq:s14-lh, def:iii-b-6-1, eq:iii-b-3-3 and
  eq:iii-b-3-4, and prop:np-10-14 (b) and (c).

These were redone by hand: eq:s14-lh and the symbol ℓ from it; the form of B and B(½ℓ(ζ)ω, ω′); the trace and
determinant on span{c, ζ}; ι_w and its value at v = 1/2; and the smoothing ranges of sec:iv4-0 against
prop:np-10-14 (b).

## Checks run

### The referee's scripts

Each was run as it stands at nice 19 with one thread, and each printed all-OK.

- c06_findings.py (5 s):
  - It tests exactly what M1, n1 and n2 claim.
  - It can fail: B at e = 1/2 positive definite refutes the stated range; ρ_∞⁻¹H_Gρ_∞ is computed symbolically from
    G; and the matrix of M is built from the stated values M(dt_*) and M(dr), which I rederived from the formula at
    line 701.
- c01_indicial_families.py (166 s):
  - It computes □^C from its definition on 4 + 1 Minkowski space and compares the result with eq:s14-nl at five values
    of ι. The entries have degree at most 2 in ι, so five values decide the identity.
  - It is a genuine test.
- c03_damping_symbols.py (124 s):
  - It computes S = A + A* from the adjoint for B and |dg|, not from eq:s14-s.
  - The 1-form r⁻¹(dt − v dr) is not closed, so the F term of eq:s14-s is exercised.
- c04_tangherlini.py (163 s), c02_polynomials.py (8 s) and c05_every_h.py (14 s):
  - They mostly recheck the text's own algebra and its numerical bounds exactly; such checks can fail.
  - The root counts in c05 are numerical and serve for orientation only, as the referee says.
- There is no check for m2 in the referee's set. Mine is below.

### My scripts, in R2-N/checks/

- r2_m2_time.py: the time changes and the class of a_C, for m1 and m2. It includes a negative control: an r⁻² term is
  caught. ALL OK.
- r2_np1013_i.py: M1's sign table for B with e′, and the e = 0 failure of the criterion. ALL OK.
- build_final.py writes RR18/patches.final.json from the referee's patches.
- apply_check.py runs the patch checks:
  - each old text occurs once, applied in order;
  - no touched line exceeds 120 characters;
  - every [[label]] resolves;
  - no file or program name appears;
  - the neighbours' patches still apply after mine.
  Its result: 0 bad, and 36 of 36 neighbour patches still apply.
- The coordinator's chkpatch.py on patches.final.json gives 9 patches, 0 bad.
- On a temporary copy with only patches.final.json applied:
  - assemble.py --check: "labels 5511, computations cited 0, problems 0", exit 0;
  - lint.py --chapters: "62 file(s), 5511 label(s) defined, 0 hit(s)", exit 0.

## Final patch set (RR18/patches.final.json)

| id | file | status |
|---|---|---|
| RR18-M1a | 33-s14 | corrected: it also carries r2-n1, over the same three lines |
| RR18-M1b | 33-s14 | as is |
| RR18-m1 | 33-s14 | as is |
| RR18-m2 | 33-s14 | as is |
| RR18-n1 | 33-s14 | as is |
| RR18-n2 | 33-s14 | as is |
| RR18-r2-1 | 30-s11 | new: def:iii-b-6-1 |
| RR18-r2-2 | 46-s27 | new: (C2) |
| RR18-r2-3 | 70-resolvent-bounds | new: the paraphrase of the definition |

No patch in the 33-s14 file overlaps RR19's: theirs begin at line 1928, and mine end at 1095. RR20 has none.
