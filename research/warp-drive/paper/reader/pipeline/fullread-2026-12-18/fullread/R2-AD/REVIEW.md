# R2-AD — second reading of batch AD

Batch AD has one unit, RR36. Its brief is BRIEF-RR2.md (md5 aa9d85e7…). The referee's files are
FINDINGS.md (md5 9c53e021…), patches.json (md5 069aae3b…, 4 entries) and checks/. Started Fri Dec 18 08:02:55 UTC 2026;
written Fri Dec 18 08:18:50 UTC 2026 (`date -u`).

| Unit | Verdict |
|---|---|
| RR36 (Ch 45, 64-rw-gauge.md 1–1148; Ch 46, 65-harmonic-structure.md 1–1170) | **CONFIRMED WITH CHANGES** |

Both findings stand, with the referee's grades. The one change is that the RR36-m1 patch now says why the limit of the
strip iteration is T^aΦ. The three RR36-n1 entries are kept as written.

Files read, by md5, which matches the referee's:

- P/chapters/64-rw-gauge.md, b113d33a2184cdc02c12231bb1ed0ec8:
  - lines 1–60;
  - 525–540;
  - 598–734 (thm:rw-hkw, lem:rw-hkw-field, lem:rwg-cone);
  - 886–1148 (sec:rw-uniform to the end).
- P/chapters/65-harmonic-structure.md, d12c0fb06c1336a1f6df356dac138c75:
  - lines 1–135 and 176–186;
  - every line with a bare t: 330–340, 434–442, 484–490, 552–560, 574–586, 655–675, 768–778, 812–830.
- Cited statements:
  - 30-s11-myers-perry.md 770–800: eq:iii-b-3-3, lem:iii-b-3-5;
  - 32-s13-gauge-potential.md 1040–1062: eq:iii-d1-2-1;
  - 32-s13-gauge-potential.md 1154–1200: prop:np-10-15;
  - 90-scope.md 160–180.
- P/STYLE.md §2–4. I also read the code of assemble.py and lint.py, but ran them only on copies.

The source files are unchanged. Their md5s were measured again at the end, and git status is clean under the edition.

## RR36

### RR36-m1 (m), 64-rw-gauge.md:1020–1021, thm:rwg-1, proof, Step 5 — CONFIRMED; grade m right; patch COMPLETED

**The finding is right.**

- Step 2 (64:980–990) proves the bound sup_Q|g| (M|𝒰 − 𝒰_1|𝒱)^n/(n!)², with M = sup_Q|𝔠|. It proves it only on
  bounded rectangles Q = [𝒰_−, 𝒰_+] × [0, 𝒱_+].
- It also proves it only for the data of [[eq:rwg-goursat]]: g on {𝒱 = 0} and 0 on {𝒰 = 𝒰_1}.
- On the strip u_0 ≤ u ≤ u_(τ_1), 𝒰 runs over [−e^(−u_0/r_h), 𝒰_1] and 𝒱 over (0, ∞). There M is finite and positive,
  and the sum of the bounds is sup|g| I_0(2(M|𝒰 − 𝒰_1|𝒱)^(1/2)), which is unbounded in 𝒱.
  - The check below gives log10 of this sum at the far end of the strip: 1.2 × 10⁴ at v = 20 r_h, 5.8 × 10¹² at
    v = 60 r_h, 6.2 × 10²⁵ at v = 120 r_h.
- T^aΦ has nonzero data on 𝒰 = 𝒰_1 (TΦ = A there, by Step 3). So Step 2 neither applies to T^aΦ nor gives any bound
  on the strip.
- The finiteness of ∫∫|𝔠| that the text proves just before is the right input, but for the integrated iteration, not
  for Step 2's bound.
- The conclusion is true, and the gap closes in two sentences. So the grade is m, not M.

**The three things the coordinator asked me to check.**

1. *∫∫|𝔠| is finite on the strip under the theorem's hypotheses: τ_1 ≥ 0 and l even, l ≥ 2.*
   - |𝔠| d𝒰 d𝒱 = (1/4)|V| du dv. Exact: 𝔠 · (−𝒰𝒱)/r_h² = −V/4, with dU dV = (−𝒰𝒱/r_h²) du dv and −𝒰𝒱 = F(r).
   - At fixed u, dv = (2/f) dr. So ∫∫|𝔠| = (1/2)(u_(τ_1) − u_0)∫_(r_h)^∞ (|V|/f) dr, with u_(τ_1) − u_0 = τ_1.
   - V_S ≥ 0 on r ≥ r_h for every k² ≥ 8. The cubic 4H²r²W_S in ς ∈ [0, 1], with k² = 8 + κ, has the Bernstein
     coefficients (κ + 5)²(4κ + 35), 2(κ + 5)(κ + 11)(2κ + 7), (κ + 11)(4κ² + 37κ + 83) and 4(κ + 11)(κ² + 10κ + 37).
     All four are positive for κ ≥ 0, and H ≥ 5.
   - So |V| = V, and the printed (1/4)∫∫V du dv is ∫∫|𝔠|. The same holds for |𝔠| in Step 3 (64:1004).
   - W_S is continuous on [r_h, ∞), with r²W_S → k² + 3/4 and value (k² − 9) + 48/(k² + 3) at the horizon. So
     ∫_(r_h)^∞ W_S dr < ∞ for each l. At l = 2, r_h = 1 it is 5.5, so I = 5.5 for τ_1 = 2.
2. *The integrated iteration converges uniformly on the strip.* I checked this by hand.
   - Write Ψ_d := Ψ(𝒰, 0) + Ψ(𝒰_1, 𝒱) − Ψ(𝒰_1, 0), with |Ψ_d| ≤ C = 3 sup|data|. Let μ = |𝔠| d𝒰 d𝒱 and
     R(p) = [𝒰, 𝒰_1] × [0, 𝒱]. R(p) is a rectangle of Step 2's form, and it lies in the strip.
   - The n-th increment at p is at most C μ^n(chains q_n ≼ … ≼ q_1 ≼ p), where q ≼ q′ means q ∈ R(q′).
   - A μ^n-null set aside, the points of an n-tuple are distinct, and at most one ordering of them is a chain. So the
     chain set has measure at most μ(R(p))^n/n! ≤ I^n/n!, with I = ∫∫_strip|𝔠|.
   - Each iterate is continuous, and the M-test gives uniform convergence to a bounded solution, with
     |limit| ≤ C e^I.
3. *It gives the bound Step 5 uses.* Two more facts are needed.
   - The limit is T^aΦ.
     - T^aΦ is smooth and satisfies ∂_𝒰∂_𝒱(T^aΦ) = 𝔠T^aΦ. I checked [𝒱∂_𝒱 − 𝒰∂_𝒰, ∂_𝒰∂_𝒱] = 0 by hand, and
       𝔠 depends on 𝒰𝒱 only.
     - So T^aΦ satisfies the integral equation on every R(p). On a compact rectangle the solution is unique: the
       difference of two solutions obeys Step 2's bound with zero data.
     - The referee's patch leaves this step implicit, so the final patch states it.
   - Step 5 then uses sup_strip|T^aΦ| < ∞ once, in (1/4)∫_(u_0)^(u_(τ_1)) VT^aΦ du′ = O(r⁻²) at large v (64:1023–1026).
     - At fixed v, r over u ∈ [u_0, u_(τ_1)] stays within τ_1/2 + o(1) of r(u_0, v), because r_* = (v − u)/2.
     - So V ≤ Cr(u_0, v)⁻² there, and the bound suffices. The data are bounded:
       - on {𝒱 = 0}, T^aΦ = (−𝒰∂_𝒰/r_h)^a g, a polynomial on a compact 𝒰-interval;
       - on {𝒰 = 𝒰_1}, it is Φ_a = c_a + O(1/r), and smooth down to 𝒱 = 0.

**Orientation check (floating point, not evidence).** This is the Goursat problem on the strip in (u, v), with r_h = 1,
l = 2, τ_1 = 2, α = 1, β = 0 and v from −40 to v_max.

- sup|Φ| is 3.36, 3.93 and 4.08 for v_max = 20, 60 and 120. sup|TΦ| is 5.17, 6.23 and 6.53.
- Both are bounded and far under C e^I, which is 635 and 734.
- Step 2's bound diverges, as quoted above.
- TΦ solved from the data the patch names agrees with (∂_u + ∂_v)Φ by differences to 8 × 10⁻⁴, the scheme's error.
  With the horizon datum of the wrong sign the discrepancy is 10.0. So the comparison can fail.

**Every later use of thm:rwg-1.** I grepped [[thm:rwg-1]] across chapters/.

- 64:23 (the chapter's summary);
- 64:537 (the weights are attained);
- 64:1062–1063 (the family makes the leaf-volume integral of thm:rwg-2 (a) infinite, and the weights of (c) cannot
  be raised);
- 64:1127 (sharpness, with thm:rwg-2-prime);
- 90-scope.md:170.

Each uses the statement: a family with I_(XΨ)(Σ_0) < ∞ for every product X of T and the rotations, and the growth (ii)
on C_(τ_1). The 𝒟 of thm:rwg-2 (X ∈ {1, T, T², Ω, TΩ, Ω²}) and the 𝒟′ of thm:rwg-2-prime (T^aΩ^b, a ≤ 2, b ≤ 4) are
covered by "all orders". The repair supplies the missing bound and leaves the statement as it was, so no use is
weakened.

**Other steps of thm:rwg-1, rechecked in passing, all right.**

- Step 1: −𝒰𝒱 = e^(2r_*/r_h) = F(r), F′ and F(0) = −1. 𝔠 in both printed forms. The orbit metric −f du dv and
  4∂_u∂_vΦ + VΦ = 0.
- Step 3: r_h²T², the jets, ∂_rTΦ = 0, 2f∂_rT²Φ = −VA, ∫_0^∞|𝔠(𝒰_1, 𝒱)|d𝒱 and the affine formula for B.
- Step 4: c_A. Expanding r^(−1/2)(ς/f − 2 + 12ς/H) over (r² − m₀)(𝔭r² + 6m₀) gives −(2𝔭r⁴ − 3𝔭m₀r² − 6m₀²), as
  printed. Also the angular block −Ar^(−1/2)Sδ_ij and the A = 0 frame components.
- Step 5: the recursion ∂_rΦ_(a+1) = (1/2)∂_r(f∂_rΦ_a) − (1/2)r⁻²qΦ_a, and the energies on C_0 through lem:rwg-cone.
  The constant C_1 = 9/(2f_1) + 8 is right: the left side is at most max(4/f_1, 2(k² + 9/2)/(k² − 6)) Ě/‖𝒴‖².

### RR36-n1 (n), 65-harmonic-structure.md:60, 102–106 — CONFIRMED; grade n right; patches correct, kept as written

- **dt_s is the edition's own name for the static time.**
  - It is introduced at 64-rw-gauge.md:45–48: "t_s := v − r_* … t_s is the static time … The letter t without index is
    kept for the coordinate of [[sec:iii-b-3]]".
  - Ch 46 keeps "Everything of [[sec:rw-setting]]" (65:31).
  - The same name is used at 30-s11-myers-perry.md:741 and 31-s12-mp-dynamics.md:77. Ch 45 itself writes
    "the static chart (t_s, r)" and "their ∂_t is ∂_(t_s)" (64:587, 672, 678).
- **Under that convention, lines 60 and 106 are false as written.**
  - The t of sec:iii-b-3 is t = v + T_(m₀)(r) − r (64:38, 30-s11:777). So dt = dv + (T′ − 1)dr, with
    T′ = −2χ_∞m₀/(r² − m₀).
  - Then r⁻²dt + r_hr⁻³f⁻¹dr − W* = ∓r_h² dr/(r²(r² − r_h²)): − on r ≥ 3R₁, + on r ≤ 2R₁. On r ≤ 2R₁, which
    contains the horizon, it is singular at r_h.
  - Also (∂_v)^♭ ≠ −f dt, and d(t − t_s)/dr = ∓r_h²/(r² − r_h²) ≠ 0.
  - With t_s, all four identities of the patched lines hold exactly:
    - the second form of W*;
    - (∂_v)^♭ = −f dt_s;
    - −f dt_s = −dt_s + m₀r⁻²dt_s;
    - dt_s + r_h³r⁻³f⁻¹dr = m₀W* − (∂_v)^♭.
    So does the smoothness condition b_3 = r_h³(a_0 + a_2r_h⁻²).
  - The source of the letter is eq:iii-d1-2-1 and prop:np-10-15, where t is the static time (32-s13:1055, 1182). The
    text "dt = dv − f⁻¹dr" at 65:103 lets a reader recover it, and no conclusion changes. So the grade is n.
- **The other bare t in Ch 46.**
  - 65:129 and 181, "in the static chart f⁻¹∂_t² − f∂_r²". Here t is meant as the static time. The formula is true in
    either reading: ∂_t at fixed x and ∂_(t_s) at fixed r are both the Killing field ∂_v (64:42, 300), and "the static
    chart" fixes ∂_r. Not reported, no patch.
  - 65:337. ∂_t is the Killing field, the same in either reading.
  - 65:438–531, 577 and 584. t is a dummy real variable: the argument of B, the convolution variable, t_* renamed in an
    integral, and a(t_*).
  - 65:558, 660, 671, 758, 772–775, 815 and 828–829. These are sec:iii-b-3's t (c_Υ = |x|⁻¹dt, supp χ_K ⊂ {|x| < t/2},
    𝔩 = dt − d|x|, the Cartesian frame, η).
  - No other bare t lies within 20 lines of the patched sites (40–126).
- **The patch changes nothing else.**
  - Removing "(∂_t)^♭ =" at 106 drops a true identity, since (∂_t)^♭ = (∂_v)^♭ in either reading. No line cites it.
  - The uses of lem:gd-r2-9 (65:133, 186, 194, 256, 259, 510, 1006, 1023; 66:45, 393) do not depend on the letter.

### The line-count remark

As the coordinator said, I ignored the referee's note that the files have one line fewer than the unit rows.

### Own findings

None graded M, m or n. Looked at and not reported:

- 64:1031, "For τ_1 = 0 the strip is empty." The strip is then the line u = u_0, not an empty set. The meaning (no
  strip argument is needed) is clear, and nothing changes.
- The referee's line "(d_v)^flat = -f dt: True" compares the 1-form −f dv + dr with its own hand-entered components, so
  it cannot fail. The identity it names is true; my exact check confirms it with dt = dt_s.

### The patches

Each patch was validated, and patches.json and patches.final.json were each applied to a temporary copy of chapters/
(with OUTLINE.md, STYLE.md and the two tools). The copy was deleted afterwards.

| id | file | old occurs | longest new / patched line | lint scan | [[refs]] |
|---|---|---|---|---|---|
| RR36-m1 (final) | 64-rw-gauge.md | once | 107 / 110 | 0 hits | none |
| RR36-n1 (line 60) | 65-harmonic-structure.md | once | 57 / 57 | 0 hits | none |
| RR36-n1 (102–103) | 65-harmonic-structure.md | once | 108 / 108 | 0 hits | none |
| RR36-n1 (106) | 65-harmonic-structure.md | once | 113 / 113 | 0 hits | none |

- On the patched copy, assemble.py --check reports labels 5511 and problems 0, and lint.py --chapters reports 62 files
  and 0 hits. The unpatched copy gives the same figures, and so does the referee's patches.json.
- The patch text has no file names, program names or code.
- Negative controls of the validator all fail as they should: a program name in the new text, a reference to an
  undefined label, and a line of 148 characters.

The final RR36-m1 text ends, after "(the iterated integrals run over chains ordered in both 𝒰 and 𝒱)", with:

    …), and its limit is T^aΦ by the uniqueness argument of Step 2 on each
    rectangle; so sup|T^aΦ| < ∞ on the strip.

in place of the referee's "), so sup|T^aΦ| < ∞ on the strip." Everything before it is the referee's text.

### Checks run and tools

All runs used python3 3.13.18 with sympy 1.14.0 and mpmath 1.3.0, at nice 19, one job at a time, under ulimit -v
2.5 GB. The scripts are in S/fullread/R2-AD/checks/.

- **rr36_m1.py** (md5 a337202e…; output rr36_m1.out, 2e84c68a…):
  - sympy, exact:
    - dr_*/dr = 1/f, e^(2r_*/r_h) = F and F′;
    - the two forms of 𝔠;
    - |𝔠| d𝒰 d𝒱 = (1/4)V du dv and dv = (2/f) dr;
    - the Bernstein positivity of V_S;
    - the limits of r²W_S.
  - mpmath at 30 digits: ∫W_S dr = 5.5.
  - Floating-point orientation: the strip solves, Step 2's bound, and a negative control that fails as it should.
- **rr36_n1.py** (md5 0783aeff…; output rr36_n1.out, a4ee5e85…), sympy, exact:
  - every identity of 65:60 and 102–106 with t_s, and its failure with the t of sec:iii-b-3 on both regions;
  - d(t − t_s)/dr ≠ 0.
- **apply_patches.py** (md5 dccb8f04…): the patch tests and the two tool runs on copies. The outputs are
  rr36_apply_ref.out and rr36_apply_final.out.
- **rr36_make_final.py** (md5 08aaca9a…) writes RR36/patches.final.json.
- **The referee's scripts.** I copied them to checks/rr36ref/ and ran the copies. I did not run make_patches.py.
  - ch46_AB.py: residual 0.
  - ch46_ss.py: output identical to the referee's ch46_ss.out (24 s).
  - ch45_ki.py: output identical to the referee's ch45_ki.out (3 min 9 s).
- **Mutants**, to show the referee's checks can fail:
  - mut_ch46_ss.py, with r_h² changed to 2r_h² in A: δW** = 0, r³(dW**)_vr and □W** = r⁻³dv all report False.
  - mut_ch45_ki.py, with 2H changed to 2H + 1 in rF: DRic does not reduce to 0, and both (4) lines report False.

**What the referee's checks test.** They test the hardest steps the referee lists: the reconstruction, prop:np-10-2,
prop:gd-r2-13 and lem:gd-r2-9. They do not test the two findings, which rest on the analysis above.

### Overlap

I searched S/fullread/ and S/pubaudit/ again:

- for JSON and text naming 64-rw-gauge or 65-harmonic-structure;
- for every copy of the two chapter files (196 copies).

What came up:

- No patch file other than RR36's touches either chapter.
- pubaudit/front/work/literal.json lists literal "Theorem N" occurrences in Ch 45 as scan results; none is a patch.
- R2-AC/REVIEW.md and R2-L/REVIEW.md cite 64:160–171 and 65:362, 456 as sites read for their own units; neither
  edits them. R2-L's corrected patch keeps "ϑ_ℋ = 1 at b_0" true, as 65:362 needs.
- All 196 copies are byte-identical to the source.
