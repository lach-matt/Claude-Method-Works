## The checks

### 1. Spec against text, quantity by quantity

| quantity | text | program | agrees |
|---|---|---|---|
| element sets 𝔅 | def:appc-layouts C:47 rule, sec:appc-box C:1072; layout B of (1, D_A) | s5layout from the rule; P1 holds all four rows against B-SOLV's boxes; (2,1)'s 𝔅 rechecked by hand | yes |
| components | 8: ll, ln, nn, lx, nx, xx, 11, 22; lx, nx over √w | regform.regular_components, unchanged | yes |
| orders | |α| ≤ K = 4 for B^Ξ, ≤ 3 for B^ϱ (eq:appc-certificate C:1202) | K = 4 default; B_rho l.127, B_Xi l.128 | yes (K unchecked: m2) |
| own bound | prop:appc-element-bound C:1143: (Σ|c^(α)| + E_α)/(t_h^α₁σ_h^α₂) | Σ|c|·ΠT^(α_d)(1) in place of Σ|c^(α)|, larger and valid | yes (wording: n8) |
| E_α | eq:appc-ealpha: 16M Σ_d S^(>N_d)(α_d) Π_(d′≠d) S(α_d′) | s5own.tails l.319–327, then /(t_h^α₁σ_h^α₂)·(1 + 10⁻¹²) | yes |
| M and (i)–(iii) | lem:appc-majorant C:1103, lem:appc-analytic C:1088–1102 | cert3's majorant body verbatim; cert.analytic_checks unchanged | yes |
| overlaps | prop:appc-overlap C:1185, one Λ per strip, max over strips | s5ovl region + agg; strips = transition zones of the regions | yes |
| μ | 10⁻⁵ for (1, D_A) (C:1277) | from the row (P9) | yes |
| targets | ϱ_ij = ϱ_t/(2𝒢^ϱ_ij), ϱ_t = 10^−20.47; f_ij = f·e^(φ_ij/2) ≥ f, f = 10^−20.62 (eq:appc-target C:1216, C:1252–1254) | targets.txt; s5sum margin = log ϱ_t − log 2𝒢^ϱ − log B^ϱ, and f − log B^Ξ | yes |

### 2. The code, its departures from B-SOLV, rounding, precision

- **Files.** `md5sum -c` passes on all 22 files of code.md5 (b5ed7893…). The reused files are byte-identical to the
  repository's solver/ and to S/bsolv/napp1B. The two verbatim blocks are where the report says (cert3 l.86–136 at
  s5own l.262–312, md5 90052fbd; overlapK l.279–367 at s5ovl l.150–238, md5 04a11474), and reassembly from parts gives
  a9c12df5 and a7f01a73.
- **Departures 1–7 (report §2).** Each is sound, and each keeps an enclosure of the quantity the text defines:
  - node values in balls at 192 bits from the exact integers;
  - the (σ, x) transform in balls;
  - the t transform in float64 with |error| ≤ γ(|D1||MID|) + |D1|r_max, γ = 2(N₁ + 4)2⁻⁵², then
    (|C| + E)(1 + 2⁻⁵⁰);
  - majorant sums in balls from exact matrices;
  - strip coefficients by exact re-expansion in balls;
  - binding by digest and canonical re-serialisation;
  - chunked resume with a refusal of any changed parameter.
  γ is generous: it also covers the float conversion of the midpoints and of D1.
- **Outward rounding.** I followed every number from the integers to the certificate. The bounds are upper bounds
  throughout: t_h and σ_h are rounded down before dividing (finish l.596–640), and the published values carry
  (1 + 10⁻¹²). Two float steps are not rounded outward, and both are covered by that factor or negligible (n6).
- **256 bits.** @@R320@@

### 3. ρ, N and tol3

- **(2,1) on the production.** ρ best = (2.6, 1.65, 1.38): M = 8.317·10⁸, r_s = 1.524, q_R = 0.1385,
  N = (124, 244, 388), 11.91M nodes (WP-I's scan, reread from its scan_21.json).
- **tol3 = 10⁻²⁸.** This is the bound on every scaled tail E_α/(t_h^α₁σ_h^α₂) of order ≤ 3 (choose_N l.330–345). It sits
  5.2 decades below the lowest ϱ_ij in force (ϱ_21 = 1.689·10⁻²³), so the tails are a negligible share of B^ϱ. A target
  within about a decade of it would need a rerun of that element's own part, as the report says.
- **The ρ₁ ≥ 3 failure** is a real floor of check (ii) as the text states it (one rectangle), not an artefact of the H
  cover, and it already starts at ρ₁ = 2.8 (m5).

### 4. Reproductions (all in S/rwpi/, all jobs under the run rules)

| what | result | log |
|---|---|---|
| selftest, on a copy of the code | 34 of 34 PASS; 601 s wall, 74.6 CPU-s, VmHWM 70.1 MB (report: 609 s, 76.6 CPU-s, 69.8 MB) | test/selftest_r.log |
| Λ of (2,1) on region 4, from WP-I's own region_4.json (copy, md5 6340ba75) | @@OVLW@@ | test/ovl_w.log |
| region 4 recomputed at 320 bits, and Λ of (2,1) on it | @@R320SHORT@@ | test/region320.log, test/ovl320.log |
| P2 on pieces I chose: elements (1,2) and (2,2) of the mini at ρ = (2.2, 1.8, 1.5), N = (14, 18, 16), chunk 3, s5own against cert3.certify | @@P2B@@ | p2b.log |
| a break caught: s5own.py l.615 reads main[ab][α₁, α₂, α₃] instead of [α₃, α₂, α₁] (code_breakA) | @@BREAKA@@ | test/selftest_breakA.log |
| a break the original tests miss: B^ϱ over |α| ≤ 2 (code_breakB, built on code_fix) | @@BREAKB@@ | test/selftest_breakB.log |
| the fixed code's selftest | @@FIX@@ | test/selftest_fix.log |

### 5. The 𝒢^ϱ records, ϱ_ij per element, and the coordinator's message (a)

See "Settled figures" below. The message's figures are right, and the report's §8 item 3 was wrong (m4). The records
are G^ρ formed in each element's own chart t, σ (PHI-G l.107–125 and 215–225; p1A's "layout 1A" is def:appc-layouts'
(1, D_A) row, layout B in B-SOLV's naming), which is what eq:appc-target asks for. step.sh gphi
reads store/gphi/el_i_j.npz only (step.sh l.37–46). The meta of each npz names the .gf.json it was written from, with
that file's md5: 495c3c6b for (1,2), 8ef3d38a for (2,1) and 6c039371 for (2,2). (1,1) carries no gf entry; it is the
record of 2026-12-12 08:54 kept under policy A. So step.sh takes exactly the records in force. It never reads the older
partial gphi/el_1_2.json, el_2_1.json or el_2_2.json, nor any file outside store/gphi. The three records WP-I copied at
02:06 into run/out/gphi/ are byte-identical to the store's current ones, and (2,2) will be copied at the first gphi
step.

### 6. The remaining overlaps; η₀ and δ_w

- **Overlaps.** The production's v-strip is measured: Λ₃ = 6.30·10⁻²⁷ for (2,1), 3.4 decades below ϱ_21. The ξ-strip and
  the corners are measured by the run. On the reference at the same p they are 2.41·10⁻²⁶ / 9.86·10⁻²⁶ (ξ-strip,
  (2,1) / (2,2)) and 9.16·10⁻²⁸ / 7.87·10⁻²⁸ (corners). These are fixed by p: 2.85 decades below ϱ_21 and 2.55 below
  ϱ_22, and further below the larger ϱ_11 and ϱ_12. The report's §8 item 6 is right: only a target near 10⁻²⁵ would make them bind, and only p lowers them.
- **η₀ and δ_w.** lem:appc-closing (C:1286–1320) needs ϱ ≤ ϱ^♯/10 and 𝒮 ≤ s_ℵε^♯/10, which the certificates give.
  δ_w ≤ ε^♯, η₀ ≤ η₀^♯ and the rates (b) are conditions on the data (C:1316–1320), not certificates. The report's §1.5
  and §8 item 7 say exactly this. Neither is computed by S5, and no package is named for η₀.

### 7. The tilted domain

Every U_ij of (1, D_A) meets D^κ (C:1217–1222): for example (2,2) near u = −3, v = 2.5 and (1,1) near u = −6, v = 1. So
every element needs targets, as the report assumes. Had one not met it, S5 would only have asked more than needed.

### 8. Costs and memory (D* not checked, by decision)

- **Cost.** 125 t-nodes × 61.7 CPU-s = 7,712 CPU-s for (2,1)'s node pass. The table sums to 34,708 CPU-s:
  16,480 on core A and 18,228 on core B (report: ~34,700, ~16,500, ~18,200). That is about 4.6 h and 5.1 h of wall time
  on free cores, and about eight times longer under the present load.
- **Memory.** Node pass VmHWM 1.01 GB; regions 0.36 GB (the corner region about twice that, estimated). The step.sh guard
  is VmRSS 2.4 GB. step.sh sets no ulimit -v; my brief's 2.5 GB virtual limit was not WP-I's rule, and the node pass's
  virtual size was not measured.
- **Disk.** An own part keeps 769 MB of chunks until own_ij.json is written. There are 8.3 GB free on /.
- **D\*: not checked, by decision.** The author's second entry of 2026-12-13 (notes/DECISIONS.md l.100–126) certifies
  thm:tl5-beyond for (1, D_A) alone and stops the D* preparation. The coordinator therefore dropped from this review
  the per-candidate-p costs of (2, D*) and (1, D*) and the node-pass memory change for (1, D*). The report's §5 figures
  on them stand as WP-I wrote them, unreviewed. Nothing about S5's run on (1, D_A) depends on them.

### 9. The run procedure, beside p1A and s1C_r

- **Reads.** step.sh gphi reads only S/wpdp/runs/p1A/store/gphi/el_[12]_[12].npz and their .sha256 files. It copies them
  with cp -p into S/wpi/run/out/gphi/ and checks them with sha256sum -c there. It writes nothing under S/wpdp/ and takes
  or touches no claim, STOP file or lock of p1A.
- **Copy race.** One cp copies the npz and then its .sha256, and p1A renames the npz and then its .sha256 (atomic_savez,
  wpd.py l.76–90). A copy taken between the two renames gives a mismatched pair and is refused (exit 2). Only a
  consistent pair passes, and an older consistent pair is a looser record, never a wrong one.
- **Other paths.** No script or program signals a process (the selftest's "kills" are simulated with files), and none
  writes outside S/wpi/run/out/. step.sh's only rm is
  an own part's chunk directory after its own_ij.json exists. case.txt and digests.txt are opened read only.
  S/bsolv/s1C_r is named nowhere.
- **Gaps.** n3, n4 and n9.

### 10. Pending markers

The report's §7 is right:
- computational-appc-spot: the last bullet of the (1, D_A) entry;
- computational-appc-1a: jointly, the ⟨to be entered⟩ slot needing ϱ_ij, f_ij, p1A's 𝒢^ϱ_ij and WP-E's φ_ij (but see n7);
- computational-appc-parameters: the (1, D_A) part, conditional on positive margins.
computational-appc-targets, -2d and -1d stay open.

### 11. The report's facts against the files

Right:
- every md5 in §2 and the code.md5 digest;
- 10 positive and 24 negative controls, 34 in all;
- the selftest figures;
- the scan costs;
- 61.7 CPU-s per t-node and 123.3 per chunk;
- the node-pass VmHWM of 1,008–1,014 MB;
- chunk size 12,199,918 B;
- region 4 at 289.6 CPU-s, 359 MB and 28,919 B;
- the Λ table of §4.3;
- the records' sha256 prefixes;
- the cost sums.
Wrong or stale: §8 items 3–5 (m4–m6), l.241–242 (m7), l.116 (m8), §4.3–4.4 (n1).
