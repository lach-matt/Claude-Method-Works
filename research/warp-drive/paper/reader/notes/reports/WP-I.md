# WP-I: S5, the certificates of Appendix C on the production of case (1, D_A)

Builder WP-I, 2026-12-13, written 05:37 UTC. ⟦R-WP-I: this is the reader's fixed copy (R-WP-I, 2026-12-13); every
change is marked ⟦R-WP-I: …⟧ and listed in S/reader/reviews/R-WP-I.md.⟧ Status: the program is built and tested and the
run is prepared in S/wpi/run/. **The full run has not been started.** S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Text references are to
proofs/P-APPC2.md (C:line) and chapters/87-ten-l5.md (87:line), read by grep and sed ranges.

## Summary

- **What S5 computes.** For each of the four elements (i, j) of layout B of (1, D_A), S5 computes the numbers
  B^(ab)_(ij,α) of eq:appc-certificate (C:1202), for 8 components ab and every |α| ≤ K = 4, each rounded upward.
  - Each number is the element's own part plus the largest overlap term over its strips.
  - The own part is prop:appc-element-bound on the box 𝔅 (C:1143): the interpolant's coefficient sums plus the tail
    E_α. The tail comes from the majorant M on a polyellipse ℰ_ρ, once the checks (i)–(iii) of lem:appc-analytic hold.
  - The overlap term is Λ of prop:appc-overlap on each transition strip (C:1185).
  - From these: B^ϱ_ij = max over |α| ≤ 3, held against ϱ_ij = ϱ_t/(2𝒢^ϱ_ij); and B^Ξ_ij = max of μ^(|α|/2) B over
    |α| ≤ 4 with μ = 10⁻⁵, held against f_ij ≥ f (C:1252–1254, eq:appc-target C:1216).
- **The program** adapts B-SOLV's cert3.py and overlapK.py and reuses their checked routines unchanged:
  - S/wpi/code/, 22 files, code.md5 (md5 b5ed7893d1d2a19540fa9e7538ca77d4);
  - every output is bound to case.txt, digests.txt, every block it read, and the run's case row and p.
  - At the coordinator's request, the case row and p are now run parameters. One program serves (1, D_A), (2, D_A),
    (2, D*) and (1, D*), and a run per candidate p.
- **Selftest: 34 of 34 pass** on the final code (609 s wall, 76.6 CPU-s, 69.8 MB). ⟦R-WP-I: 41 of 41 pass, 76.7 CPU-s,
  VmHWM 70.1 MB on the reader's code_fix, which adds seven controls (§3).⟧ It has 10 positive controls, including
  agreement with B-SOLV's cert3 and overlapK, and 24 negative controls, which must all be refused, among them:
  - a corrupted coefficient;
  - a wrong case digest;
  - a wrong element;
  - a wrong p;
  - another row.
- **Measured on the production:**
  - element (2,1) node pass: 61.7 CPU-s per t-node, 125 t-nodes, peak 1.01 GB, 12.2 MB of chunk file per two
    t-nodes;
  - scan of 24 ρ candidates: 511.5 CPU-s, 386 MB;
  - one strip region (v-strip of (2,1), (2,2)): 289.6 CPU-s, 359 MB;
  - Λ on that strip: 0.5 CPU-s;
  - reduction: ≤ ~30 CPU-s (extrapolated).
- **Full run:** about 35,000 CPU-s (9.6 CPU-h). On two free cores this is about 5.1 h wall; (2,1)'s partial
  certificate arrives after about 2.3 h. No job is above about 1.0 GB, and the two cores together stay near 2 GB.
- **Finding (quantum floor).** The production blocks carry nonzero quantum-level integers far out in σ and x. The
  ρ that B-SOLV sized on the reference tables therefore fail check (iii) on the production. ρ must sit near
  (2.6, 1.65, 1.38), which costs about 12M nodes per element.

## 1. S5 from the text

### 1.1 The elements and their sets (def:appc-layouts C:47, sec:appc-box C:1072, layout B of (1, D_A))

- **Layout B:** n_ξ = n_v = 2, c₁ = −801/100, d = 11/200, c′₁ = 2, d′ = 3/80.
  - ξ-boxes: [−1821/200, −7891/1000] and [−813/100, −3421/500].
  - v-boxes: [1/2, 21231/10000] and [18769/10000, 7171/2000].
- **The use interval U_ij** runs in ξ from ξ₀ = −arsinh 4500 (or c₁ − d) to c₁ + d (or ξ_A = −arsinh 500), and in v
  from 1/2 (or c′₁ − d′) to c′₁ + d′ (or 7/2).
- **𝔅** is U_ij rounded outward to multiples of 1/1000 in (t, σ), times x ∈ [−1, 1] (C:1073).

| element | U_ij (ξ; v) | 𝔅: t; σ | strips (neighbours) |
|---|---|---|---|
| (1,1) | [−9.10498, −7.95500]; [1/2, 163/80] | [−1, 179/200]; [−1, 179/200] | ξ (2,1); v (1,2); corner (2,1),(2,2),(1,2) |
| (1,2) | [−9.10498, −7.95500]; [157/80, 7/2] | [−1, 179/200]; [−9/10, 9/10] | ξ (2,2); v (1,1); corner |
| (2,1) | [−8.06500, −6.90776]; [1/2, 163/80] | [−9/10, 449/500]; [−1, 179/200] | ξ (1,1); v (2,2); corner |
| (2,2) | [−8.06500, −6.90776]; [157/80, 7/2] | [−9/10, 449/500]; [−9/10, 9/10] | ξ (1,2); v (2,1); corner |

The strips form five regions, each computed once:

| region | kind | ξ range | v range | elements |
|---|---|---|---|---|
| 0 | ξ-strip | [−1613/200, −1591/200] | [1/2, 157/80] | (1,1), (2,1) |
| 1 | v-strip | [−1821/200, −1613/200] | [157/80, 163/80] | (1,1), (1,2) |
| 2 | corner | [−1613/200, −1591/200] | [157/80, 163/80] | all four |
| 3 | ξ-strip | [−1613/200, −1591/200] | [163/80, 350007/100000] | (1,2), (2,2) |
| 4 | v-strip | [−1591/200, −863461/125000] | [157/80, 163/80] | (2,1), (2,2) |

Region 4 is layout B's replacement for layout A's 1.65·10⁻¹⁹ floor strip. The strips come from B-SOLV's
overlap.strips, unchanged; their outer ends lie slightly outside U_ij, which is the safe side.

These numbers are checked two ways:
- `s5layout.boxes_by_rule()` forms every box from the rule of def:appc-layouts (midpoint to the nearest 1/1000, or
  1/10000 in v, ties to even; h the least multiple with (9/10)h ≥ the half-width; first boxes from ⌊ξ₀⌋ and 1/2). The
  printed boxes follow from the rule for **all four case rows**.
- `check_against_bsolv()` checks layout, cuts, u* and boxes against B-SOLV's rep.layout and cert.use_region for each
  row.

### 1.2 The own part (prop:appc-element-bound C:1143, with lem:appc-analytic C:1088, lem:appc-majorant C:1103, lem:appc-coefficients and eq:appc-ealpha C:1123)

**What is computed.** For the element's F_ij (χ_iψ_j → 1, C:1074) and g_ab(τ) = f̃_ab(F_ij) on 𝔅:

    sup_𝔅 |∂_t^α₁ ∂_σ^α₂ ∂_x^α₃ f̃_ab| ≤ (Σ|c^(ab,α)| + E_α)/(t_h^α₁ σ_h^α₂)   for all ab, |α| ≤ 4.

⟦R-WP-I: the program does not form the coefficients c^(ab,α) of the derivative. It uses
Σ|c^(ab,α)| ≤ Σ_k |c_k^(ab)| T_k1^(α₁)(1) T_k2^(α₂)(1) T_k3^(α₃)(1) (s5own.reduce_own l.428 and l.445, as cert3 does),
which is larger and valid, since |T_k^(m)| ≤ T_k^(m)(1) on [−1, 1]. The bound is therefore the right-hand side above
with this majorant in place of Σ|c^(ab,α)|.⟧

- **Components.** The 8 components are ll, ln, nn, lx, nx, xx, 11, 22, with lx and nx divided by √w (regform).
- **c.** c is the exact discrete Chebyshev transform of the values g_ab at the Chebyshev–Lobatto nodes of 𝔅
  (C:1154–1156).
- **E_α.** E_α = 16M Σ_d S_d^(>N_d)(α_d) ∏_(d′≠d) S_d′(α_d′), with M ≥ max_ab sup_ℰρ |g_ab| from lem:appc-majorant.
- **Majorant inputs.** These are the weighted coefficient sums of Q^F = (v − 1/2)⁴ G^F re-expanded on 𝔅 (and of its
  derivatives), the chart factors on a covering of E_ρ₁, the seed bounds from r_s, s_S and q_W, and so on.
- **Checks before M is used:**
  - (i) a covering of E_ρ₁ on which cosh ξ, Re((u + 1)/(u − 1)) and Re u + 1 have the required signs;
  - (ii) a covering of the H-rectangle by rectangles on which interval Newton (lem:appc-newton) contracts, giving
    r_s;
  - (iii) q_R < r_s, where q_R is the weighted coefficient sum of Q^R.

**Arithmetic.** Ball arithmetic (python-flint arb) throughout:
- node values at 192 bits, from the integers z of case.txt (exact) by C:1158–1161;
- the (σ, x) transform in balls;
- the t transform in float64 with a rigorous bound (§2, change 2);
- the majorant's sums in balls from exact rational re-expansion matrices;
- every published number rounded upward.

**Parameters, and how each is chosen:**
- **ρ.** Candidates are scanned. For each candidate, the scan computes (i)–(iii), M and the least N that meets the
  tail tolerance. The run takes the passing candidate with the fewest nodes ("rho best"; plan.tsv lists 20
  candidates per element). For (2,1) on the production the best is (2.6, 1.65, 1.38): M = 8.317·10⁸, r_s = 1.524,
  q_R = 0.1385.
- **N.** The least N with every tail E_α of order ≤ 3 below tol3. For (2,1): N = (124, 244, 388), 11.91M nodes.
- **Tail tolerance tol3 = 10⁻²⁸.** The text fixes no tolerance; it requires only B ≤ the targets. 10⁻²⁸ sits about
  1.8 decades below the lowest ϱ_ij now foreseen:
  - 10^(−20.47 − 2.30) = 10^−22.77 at (2,1) with p1A's 2𝒢^ϱ_21;
  - about 10^−26.2 if the maxlev case lowers the targets by 2.8 decades. ⟦R-WP-I: from the figures here,
    10^(−22.77 − 2.8) = 10^−25.57; the source of 10^−26.2 is not given. tol3 stays at least 1.8 decades below
    either.⟧
- **Changing tol3.** Each further decade costs about 6 % more nodes (measured on the (2,1) scan's choose_N). The
  certificates do not depend on the targets (SCOPE-W), so changing a target needs no rerun. Only a target within
  about a decade of tol3 would call for one: lower tol3 in plan.tsv and rerun "own" for that element (reader point
  m6). The order-4 tails are reported and included in B^Ξ, where μ² = 10⁻¹⁰ weights them.

**Written out.** RUNDIR/own_ij.json records:
- the binding and the element;
- 𝔅;
- ρ, N and the node count;
- the precision;
- M with its inputs, r_s, q_R, s_S, q_W;
- the coverings of (i) and (ii): the number of H-rectangles and their side, and the t-cover;
- per ab and α: the interpolant sum, E_α and the radius share;
- the bound by order;
- the code md5s and the resources.

Together with the overlap file, this is "the parameters of each element's certificate" that sec:appc-spot asks for
(C:1356, with sec:appc-outcomes C:1255–1257).

### 1.3 The overlaps (prop:appc-overlap C:1185, lem:appc-lipschitz, eq:appc-delta)

**What is computed.** Λ_ab := Σ_q L_q D_q on each strip of the element, for the (K + 2)-jets, so that derivatives up
to K = 4 are covered.
- **D_q** comes from Leibniz's rule. It uses the φ_k of lem:appc-pou (a) with (1/(2d))^k and (1/(2d′))^k, the
  derivatives of (v − 1/2)⁴, and the coefficient sums of the derivatives of G^F_(i′j′) − G^F_ij. Both polynomials are
  re-expanded exactly on the strip (lem:appc-reexpand), in balls at 256 bits.
- **L_q** is taken over the convex hull of the jets of F_ij + θδF on the strip.
- Away from the strips δF = 0 and Λ = 0.

**Written out.**
- region_k.json: the |coefficient| bounds of each member's G and of each neighbouring pair's difference, bound to the
  run.
- ovl_ij.json: for each of the element's strips, Λ per (ab, β), Λ by order, max|δF| and the lower bound of Re R.

### 1.4 The certificate and the targets (eq:appc-certificate C:1202, sec:appc-outcomes C:1252–1254, eq:appc-target C:1216)

**What s5sum computes:**
- B^(ab)_(ij,α) = own^(ab)_α + max over the element's strips of Λ^(ab)_α, rounded upward to 3 significant digits by
  exact decimal arithmetic;
- B^ϱ_ij = max over ab and |α| ≤ 3 ("formed with 1 in place of μ and k₀ = 3", C:1228);
- B^Ξ_ij = max over ab and |α| ≤ 4 of μ^(|α|/2) B, with μ = 10⁻⁵ (C:1277).

**What they are held against:**
- B^ϱ_ij against ϱ_ij = ϱ_t/(2𝒢^ϱ_ij). 2𝒢^ϱ_ij is read from p1A's element records (store/gphi/el_i_j.npz, key Grho),
  each checked against its .sha256 file. ⟦R-WP-I: with the reader's s5sum.py (S/rwpi/code_fix/), each record must
  also be p1A's G^ρ record of its own element (meta kind gphi, element), at μ = 1 over |J| ≤ 3 (mu 1, kmax ≥ 3), for
  this case (background prod:<case sha256>), with Grho at least every 𝒢^Φ_J it holds; the four records now held
  pass, (2,2)'s included. s5sum also refuses an own or overlap file without K = 4 and the 35 orders |α| ≤ 4.⟧
- B^Ξ_ij against f, which is a lower bound of f_ij = f e^(φ_ij/2) since φ_ij ≥ 0. φ_ij is WP-E's.

**The margins as printed** by s5sum are log₁₀ ϱ_ij − log₁₀ B^ϱ_ij, and log₁₀ f − log₁₀ B^Ξ_ij as a lower bound.

**Written out:**
- certificates.json and certificates.txt, with every B, both margins, the 2𝒢^ϱ records with their sha256, and the
  coverage statement;
- partial_21.json and partial_21.txt, element (2,1) alone, marked partial.

The ϱ_ij from p1A's records (as read: 2G^ρ = 21.11, 11.18 and 200.65):
- (1,1): 10^−21.79;
- (1,2): 10^−21.52;
- (2,1): 10^−22.77;
- (2,2): p1A has not yet written it (05:36 UTC). ⟦R-WP-I: written at 06:14:11 UTC (store/gphi/el_2_2.npz, sha256
  459bf2eb…, G^ρ ≤ 48.6703, after WP-GF's fix): 2G^ρ = 97.34 = 10^1.9883, ϱ_22 = 10^−22.46 (3.48·10⁻²³). Exact
  logarithms of the four: ϱ_11 = 10^−21.7945, ϱ_12 = 10^−21.5186, ϱ_21 = 10^−22.7724 (1.689·10⁻²³),
  ϱ_22 = 10^−22.4583.⟧

### 1.5 What S5 does not compute

- **η₀.** SCOPE-R (row I) and WPH (§6 item 5) put "η₀ < 𝔰₁ on the data" beside S5. The text does not.
  - eq:appc-certificate is the family B^(ab)_(ij,α) only.
  - lem:appc-closing (C:1288–1292) takes η₀ ≤ η₀^♯ as a separate hypothesis on the data. That η₀ is the one of
    lem:tl5-hf-linfty (87:4485): the derivatives of h = g − ĝ of order ≤ N on N₀ ∩ Q.
  - Appendix C names no procedure for it. It needs its own specification and computation (§8).
- **δ_w ≤ ε^♯** is likewise a condition on the data, not a certificate.

## 2. The program (S/wpi/code/)

| file | md5 | role |
|---|---|---|
| s5case.py | 4eee49f05633132c61cfeccf03af5d4f | binding: case.txt and digests.txt sha256, block digest, canonical re-serialisation, sums; run row, p, degrees |
| s5layout.py | 0289a4880c114387cc40be2482ad40cf | the four case rows of def:appc-layouts, U_ij, 𝔅, strips, regions; rule and B-SOLV checks |
| s5own.py | a9c12df5892d0baa24744fed315b7856 | own part: scan (ρ candidates), run (node pass, chunks, resume), reduce |
| s5ovl.py | a7f01a7351f67f609caaa94fe80a0982 | overlaps: region (strip re-expansion), agg (Λ per strip of an element) |
| s5sum.py | f9a4cecddef5ee5934060352e6299b34 | certificates, coverage and binding checks, targets, p1A records, partial reading |
| s5guard.py | 091496d8d5bdfbb08981bd89b30db38c | VmRSS guard (exit 70 above S5_MEM_LIMIT_MB = 2400), usage |
| s5selftest.py | fcd076774e10818425987276d8bb3c1e | the selftest |
| s5mini.py | d7b8d0f872b259b68fa58273f60f0418 | the mini case (production blocks truncated to degrees (10, 10, 12)) |
| parts/s5own_head.py, s5own_tail.py | 03ee7e056e95c9f5065163c638b71acb, 85226d870506d01605caa73273ab5ef6 | s5own.py = head + cert3 lines 86–136 + tail |
| parts/cert3_majorant_86_136.txt | 90052fbd5688fb43d2296703950c2743 | B-SOLV cert3.py lines 86–136, verbatim |
| parts/s5ovl_head.py, s5ovl_tail.py | f1dc8db991f5a7fb7d9fa74e47526f0a, 03ca17fba9d6e8cf02caae599563006f | s5ovl.py = head + overlapK lines 279–367 + tail |
| parts/overlapK_body_279_367.txt | 04a11474c2f222eb8d02bdc821d96bf0 | B-SOLV overlapK.py lines 279–367, verbatim |
| reused/cert3.py, overlapK.py, certsum.py | fe911320bad40fbd85cd4178daf05b3b, b8b93c5918f10c072c676b4b46934f8d, 6abf0aee078e5da16018f48c3996323d | B-SOLV, unchanged (the selftest's references) |
| reused/napp1B/cert.py, majorant.py, overlap.py, regform.py, rep.py | f697ac5907556d502765188e65bb905a, 9b7381566cfa06e2486e07dc1187cea5, c31f08061d79120653d067a2e7a94aa4, d480bda0cfca3f5ee2798c5224153471, 2b8706fc64af47f7bf266ca8a3a729bd | B-SOLV's N-APP1 routines, unchanged |

- code.md5 lists all 22 files; its own md5 is b5ed7893d1d2a19540fa9e7538ca77d4. A run step refuses to start if any
  file differs.
- Reassembly: `cat parts/s5own_head.py parts/cert3_majorant_86_136.txt parts/s5own_tail.py > s5own.py`, and the same
  for s5ovl.py with overlapK_body_279_367.txt.
- Everything runs as `python3 -I -B` (3.13, python-flint 0.9.0).
- ⟦R-WP-I: the reader's S/rwpi/code_fix/ changes two files and nothing the computation uses: s5sum.py
  (3d0df08e10feed422060345abb492049) binds each p1A record by its meta (kind, element, μ, kmax, background = this
  case) and refuses an own or overlap file whose K or α list is not |α| ≤ 4; s5selftest.py
  (bec518783dcb97f5cf99309cb6a17471) adds P4c and N5c–N5f, N7a–N7b. Its code.md5 is 3c365a8b1446fb97d671e99822e905f0.
  s5own's and s5ovl's code_md5s do not include s5sum.py, so no part already computed is invalidated.⟧

**Reused unchanged:**
- cert.seed_jets, node_jets, residual_at, analytic_checks, filled_boxes, Ssum, Tl1, lobatto, affine_matrix;
- majorant.Maj; regform.regular_components; cert3's majorant body after its sums;
- overlapK's MI, DM, dmexp, seed_bounds, series_p, coef_bounds, PHI and its Λ loop;
- overlap.strips; rep.layout.

**Changes against B-SOLV, each justified by the text.** sec:appc-box allows "every number used is either exact or an
interval that contains the exact value".
1. **Node values.** The values of G^F and its nine derivatives at the nodes are formed directly as
   Σ z T_a^(d1)(t_l) T_b^(d2)(σ_l) T_k^(d3)(x_l) 10^−p in balls, at the node's own point. cert3.prepare instead
   re-expanded the integers on 𝔅 and differentiated them exactly. Same polynomial, same point, so the same value.
   C:1158 asks only that the jets be "exact rational combinations of the integers z evaluated at the nodes", here
   enclosed.
2. **The (σ, x) and t transforms.** The (σ, x) transform is done in balls per t-node, as in cert3. Its results are
   stored as float64 midpoints with, per (ab, t-node), the largest radius r_max. The t transform is then a float64
   product, bounded rigorously: |Σ_l D1_kl x_l − fl(D1·MID)_k| ≤ γ(|D1|·|MID|)_k + (|D1|·r_max)_k, with
   γ = 2(N1 + 4)2⁻⁵². The coefficients stay enclosures of the exact transform (C:1154–1156). Chunks of two t-nodes go
   to disk, so a job resumes, and no node values are held in memory.
3. **Majorant sums.** The weighted coefficient sums for the majorant are formed in balls, one t-row at a time, from
   the exact re-expansion matrices (lem:appc-reexpand), the exact derivative matrices and the exact multiplication by
   α + βτ₂. Each |c| is taken as |mid| + rad. This gives the same inputs as lem:appc-majorant, as upper bounds.
4. **Strip coefficients.** The strip coefficients are formed by the exact re-expansion that prop:appc-overlap names
   ("exact by lem:appc-reexpand"), one t-row at a time at 256 bits. overlapK instead evaluated each polynomial at the
   strip's Lobatto points and transformed, which is the same numbers in exact arithmetic. A region shared by several
   elements is re-expanded once.
5. **Binding.** case.txt and digests.txt are checked against the expected sha256 (PROD-PREP's 51bac7e8…d235d3,
   c96e8a09…42601).
   - For each block, its sha256 is checked against digests.txt.
   - The integers parsed from it must re-serialise to the same bytes (def:appc-canonical), so the digest binds the
     integers used.
   - The nonzero count, the sums S₁, S₂, S₀ (eq:appc-sums) and z₀₀₀, z₁₀₀, z₀₁₀, z₀₀₁ are checked on the file.
     ⟦R-WP-I: on the integer matrix actually used (s5own.check_matrix), only the nonzero count, S₁ and z₀₀₀ are
     checked again, and only for the own part; the regions use the integers read_block parsed and checked.⟧
   - Every output records case, digests, each block's digest and the run record. Every later step refuses an output
     bound to anything else.
6. **Case row and p as run parameters** (coordinator, after the author's decision of 2026-12-13).
   - run.json must name "row" (1DA, 2DA, 2Ds, 1Ds) and an integer "p".
   - The row fixes the layout (def:appc-layouts), u* (eq:appc-regions), μ (C:1277) and the text's (N_t, N_s), M and
     targets (sec:appc-parameters C:816–824, the table C:1259–1261).
   - `Case.set_run` refuses unless every block header carries that p and (N_t, N_s) and an admitted M_e, and the
     blocks are exactly the five fields of each element of the row's layout.
   - The binding carries run = {row, p, NtNs, M}.
   - The residual is seed-independent: λ̂ enters only the rule's cone data (C:19, 203, 284–286). B-SOLV's cert.py
     therefore serves both seeds.
7. **Resumability and coverage.**
   - A chunk is written to part_*.npz and renamed. A part file left by a kill is removed at the next start.
   - A resume with another ρ, N, box, precision, chunking, case or run is refused.
   - A scan caches its sums per field.
   - The reduction refuses unless the chunk files cover the t-nodes exactly once.
   - s5sum refuses unless each element has one own part and one overlap file, the overlap file holds each of the
     element's strips once and nothing else, and no file names an element outside the layout.

## 3. Selftest (s5selftest.py, on the mini case; test/selftest3.log)

**34 of 34 passed:** 609 s wall, 76.6 CPU-s, VmHWM 69.8 MB, on exactly the code of code.md5. The mini run is bound
to row 1DA with p = 52 and the mini's degrees.

**Positive controls:**

| control | what it shows | result |
|---|---|---|
| P1 | for all four rows, the printed boxes follow def:appc-layouts' rule, and layout and boxes equal B-SOLV's | pass |
| P2 | own part = B-SOLV's cert3.certify on the same integers, N and ρ | M rel 1.1·10⁻¹⁴; bounds within 1.9·10⁻⁶ and never below cert3's |
| P3 | Λ = overlapK on every strip | rel 2.4·10⁻¹⁵ |
| P4 | the whole pipeline: 4 own parts, 5 regions, 4 aggregations, s5sum; coverage | pass |
| P4b | the partial reading of (2,1) = its part of the full set | pass |
| P5 | a run interrupted, with a chunk cut off mid-write left behind, then resumed = uninterrupted | pass |
| P6 | a run on a scan's sums (ρ best) = a run forming them | pass |
| P7 | 2𝒢^ϱ read from p1A's records | pass |
| P8 | a scan killed after two fields resumes from its cache = uninterrupted | pass |
| P9 | every output bound to row and p; μ and the targets from the row | pass |

**Negative controls**, all refused:

| group | what is tried |
|---|---|
| N1 corrupted coefficient | case digest (a); block digest with a matching case line (b); a coefficient altered in memory (c, d) |
| N2 wrong case digest | the production digest expected for the mini (a); an output bound to another case (b); a scan bound to another case (c) |
| N3 wrong element | a block read at another element's offset (a); (1,2)'s own file in (1,1)'s place (b); the same with its element field edited (c); element (3,1) (d); a partial reading of (3,1) (e) |
| N4 coverage | a strip missing (a); a resume with another N (b); a strip repeated (c); a partial reading without its overlap file (d); a t-node covered twice (e) |
| N5 p1A records | 2𝒢^ϱ given twice (a); a record altered (b) |
| N6 run parameters | p = 53 against blocks at p = 52 (a); other degrees (b); no p (c); outputs of row 1DA read under row 2DA (d); an output bound to p = 53 (e) |

⟦R-WP-I: no control above checks that B^ϱ and B^Ξ are formed as eq:appc-certificate defines them from the own and
overlap parts: a copy with B^ϱ taken over |α| ≤ 2 passes all 34. The reader's S/rwpi/code_fix/s5selftest.py adds P4c
(both recomputed from the files by definition), N5c–N5f (p1A records of another case, under another element's name, at
μ = 1/2, over |J| ≤ 2) and N7a–N7b (own or overlap file with K = 3), and P7 reads records rebound to the mini case. On
code_fix: 41 of 41 pass, 76.7 CPU-s, VmHWM 70.1 MB (S/rwpi/test/selftest_fix.log). On the copy with B^ϱ over |α| ≤ 2
(S/rwpi/code_breakB/), 40 of 41 pass and only P4c fails (test/selftest_breakB.log).⟧

## 4. Test measurements on the production (S/wpi/test/; CPU-s from inside the jobs)

All jobs ran at nice 19 under load 12.6, taking about 12 % of a core, so wall times are about 8 × CPU.

### 4.1 Scans of (2,1)

**First scan: every candidate failed.** It tried B-SOLV's kind of ρ: (2.3, 2.0, 1.4), (2.3, 2.4, 1.45), (2.3, 2.2,
1.45), (2.0, 2.0, 1.4), (2.5, 2.0, 1.5) and (2.3, 2.0, 1.6). Each failed check (iii): q_R ranged from 2.28 to 10¹¹
against r_s ≈ 1.6. Cost 420.7 CPU-s, 389 MB. ⟦R-WP-I: five of the six; (2.0, 2.0, 1.4) stopped on a float overflow
("math range error") before q_R was formed and was not tried again (scan_21_v1.json).⟧

**Why: the quantum floor** (FLOAT diagnostics test/diag_tail.py and diag_rho.py, 18 CPU-s).
- The production blocks carry nonzero integers of a few quanta (|c| ~ 10⁻⁵²) out to σ-degree 136 and x-degree 158.
  The support of (2,1)'s five blocks is t ≤ 65–72, σ ≤ 122–136, x ≤ 146–158. That is well past where the true
  coefficients reach the quantum: their decay is about 0.71 decade per degree in t, 0.37–0.45 in σ and 0.31–0.33 in
  x.
- A coefficient of one quantum at (b, k) weighs 10⁻⁵² ρ₂^b ρ₃^k, so the weighted sums have a cliff near
  ρ₂^136 ρ₃^150 ~ 10⁵².
- B-SOLV's ρ (2.3–2.5, 1.6–2.4, 1.4–1.45) were sized on the M = 124 reference tables, which have no such floor.
- So ρ₂ and ρ₃ must stay inside the cliff, and N₂ and N₃ grow.

**Second scan, 24 candidates** (test/prod/scan_21.json): 511.5 CPU-s, VmHWM 386 MB. Of that, about 430 CPU-s went to
the sums, which are shared across candidates, and about 3.4 CPU-s per candidate.
- Every ρ₁ = 3.0 and 3.4 candidate fails (ii): interval Newton for the seed does not contract on the H cover of side
  0.08.
- Every ρ₁ = 2.6 candidate passes:

| ρ | M | N | nodes |
|---|---|---|---|
| (2.6, 1.75, 1.30) | 1.578·10⁹ | (124, 218, 484) | 13.28M |
| (2.6, 1.70, 1.35) | 1.272·10⁹ | (124, 230, 418) | 12.10M |
| (2.6, 1.65, 1.35) | 6.145·10⁸ | (124, 244, 416) | 12.77M |
| **(2.6, 1.65, 1.38)** | **8.317·10⁸** | **(124, 244, 388)** | **11.91M** (r_s 1.524, q_R 0.1385) |
| (2.6, 1.60, 1.40) | 5.058·10⁸ | (124, 260, 368) | 12.04M |

(and three others between 12.2M and 12.7M). The second scan's first attempt was killed by another process's OOM; see
§9.

### 4.2 Node pass of (2,1)

Run with --rho best, so ρ = (2.6, 1.65, 1.38), N = (124, 244, 388), 125 t-nodes.
- Two partial runs wrote three chunks. The second run, resumed under the final binding code, logged chunk 2..3 at
  129.7 and chunk 4..5 at 253.0 CPU-s cumulative.
- **One chunk of two t-nodes costs 123.3 CPU-s, i.e. 61.7 per t-node.** Setup (five blocks read and checked, M from
  the scan's sums) is about 6 CPU-s.
- VmHWM 1,008–1,014 MB, reached in the first chunk and flat afterwards.
- Chunk file 12,199,918 bytes.
- **Element node pass: 125 × 61.7 ≈ 7,710 CPU-s, 63 chunk files, 769 MB.**
- A benchmark on synthetic inputs (test/bench_split.py) gives 0.18 ms per node for jets and residual and 3–5 ns per
  ball mult-add. That accounts for about 24 s of the 61.7. The real integers (up to ~10⁵² beside single quanta) and
  the Python-level handling take the rest.

### 4.3 Strip region 4 and Λ on it

- **Region 4** (the v-strip of (2,1) and (2,2)): 289.6 CPU-s (about 58 per field), VmHWM 359 MB, output 29 KB, bound to
  the run. ⟦R-WP-I: region_4.json was written at 05:22 by s5ovl.py md5 e0199044, which the final a7f01a73 changes
  only in a docstring (05:23); the file records e0199044 in its code field. No step compares a file's recorded code
  md5s with code.md5 (step.sh checks the code before it runs), so this is a note on provenance; the file is a test
  record and does not enter the run. The reader reproduced the Λ table below bit for bit from a copy of this file
  (S/rwpi/test/ovl_w.log). Recomputed at 320 bits, region 4 gives the same float64 bound in all 840 BG and 420 BD
  entries, and the same Λ (S/rwpi/test/region320.log, ovl320.log), so 256 bits is adequate here.⟧
- **Λ on (2,1)'s strip there:** 0.5 CPU-s, 55 MB. max|δF| = 2.96·10⁻⁴⁷. Λ by order (with Re R ≥ 2.76):

| order | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Λ | 6.18·10⁻³⁷ | 1.60·10⁻³³ | 3.42·10⁻³⁰ | 6.30·10⁻²⁷ | 1.02·10⁻²³ |

  Layout B's v-strip is therefore far below the targets. The ξ-strip and the corner (regions 0, 2, 3) are measured by
  the run. B-SOLV's F1 found Λ₃ ≈ 1.16·10⁻²⁵ on the interior ξ-strip of the reference.

### 4.4 Reduction

- Synthetic chunks at the production's N₂ and N₃ with 30 t-nodes: 1.6 CPU-s, 159 MB.
- A full element should take about 15–30 CPU-s and about 0.6 GB, inside the own job.

**Test CPU in all:** about 2,000 CPU-s, within the three CPU-hours allowed. S/wpi now holds 3.7 MB; the test chunk
files were deleted. ⟦R-WP-I: 3.7 MB was measured before the last selftest; S/wpi held 7,852,054 bytes (7.9 MB) when
the reader measured it.⟧

## 5. The full run: cost, memory, split; the 11.6 GB

**Cost of (1, D_A),** taking each element like (2,1); the scans decide ρ and N, and the other elements may differ by
±15 %:

| step | CPU-s | peak memory |
|---|---|---|
| scan, per element (20 candidates) | ~500 | 0.39 GB |
| own part, per element (setup + node pass + reduction) | ~7,740 | 1.01 GB |
| region, two members (×4) | ~290 each | 0.36 GB |
| region, corner (4 members, 6 pairs) | ~580 (estimated) | ~0.5–0.7 GB (estimated) |
| aggregation, per element | ~2 | small |
| sum and partial | seconds | small |
| **total** | **~34,700 (9.6 CPU-h)** | |

**Split on two cores** (run/core_A.sh and core_B.sh, one job at a time each):
- **Core A:** scan 21, own 21, partial 21, scan 11, own 11: about 16,500 CPU-s.
- **Core B:** regions 4, 2, 0, agg 21, partial 21, regions 1, 3, the other aggregations, then scan 22, own 22, scan
  12, own 12: about 18,200 CPU-s.
- **Wall time on two free cores:** about 4.6 h for A and 5.1 h for B. The certificate of (2,1) alone, which decides the
  re-pin row, is ready after about 2.3 h. It takes longer while other jobs share the cores.
- **Memory:** no job exceeds about 1.0 GB, so both cores together stay near 2 GB, well inside what the machine has once
  s1C_r's 2.3 GB is free. Each job is guarded at 2.4 GB and runs at oom_score_adj 800.
- **Disk:** an own part keeps 769 MB of chunks until its own_ij.json is written, and is then cleaned. Two in flight
  need about 1.6 GB.

**Why B-SOLV's post-processing needed ~11.6 GB, and the design around it.**
- B-SOLV's report (notes/reports/B-SOLV.md l.497) says: "the exact derivative arrays of the p = 52 table, re-expanded
  to the 9/10 use box, needed > 11 GB (≈ 50M integers of ≈ 280 digits)".
  - cert3.prepare re-expanded each field's integers on 𝔅 exactly and differentiated them: 10 derivative names × 5
    fields of exact rational arrays over the whole block.
  - It then held the weighted-sum arrays beside them.
  - overlapK.strip_coeffs_signed held several full 2.66M-entry ball arrays.
  - B-SOLV worked around it by certifying (2,2) on the element box in two σ-halves (cert3split.py).
- S5 forms no re-expanded integer arrays:
  - node values are evaluated directly from the integer matrices (change 1);
  - each t-node's (σ, x) transform goes to a 12 MB chunk file as float64 with its radius, and the t transform is a
    float64 product with a rigorous bound (change 2);
  - the majorant's sums and the strip coefficients are formed one t-row at a time in balls (changes 3 and 4).
- Measured result: 1.01 GB for the own part.
- (Correction, from the coordinator: the 11.5 GB process that set off the OOM kills at 02:21 UTC on 2026-12-13 was
  K3-DEC's uncapped model script, not B-SOLV's cert3. B-SOLV's own > 11 GB, quoted above, is a separate fact.)

**One S5 run per candidate p on a D* production** (author's decision of 2026-12-13: DECISIONS.md, SCOPE-W C7).
⟦R-WP-I: not checked, by decision: the later entry of the same day (notes/DECISIONS.md l.100–126) certifies
thm:tl5-beyond for (1, D_A) alone and stops the D* preparation, superseding the D* clauses of this entry. The D* costs
and the memory change below stand as WP-I wrote them, unreviewed.⟧ Estimated, not measured. Each candidate p is a full
S5 run: scans, own parts, regions, aggregations and sum. The integers differ with p, so nothing is shared between
candidates but the layout. Scaling the measured (1, D_A) figures:
- node counts with the degree in each direction;
- the per-t-node cost two ways that bracket it (all per node, or all per ball product);
- +6 % nodes per decade of lower tol3: 3–4 decades for (2, D*), 6–7 for (1, D*);
- scan and region costs as n₁²n₂n₃;
(test/estimate.py):

| case | elements and regions | per element | CPU-s per candidate p | two free cores |
|---|---|---|---|---|
| (2, D*), p = 61 row: (N_t, N_s) = (152, 184), M 184 | 4 elements, 5 regions | node pass 18,000–21,000 CPU-s, scan ~1,400 | **~83,000–95,000 (23–26 CPU-h)** | about 12–13 h |
| (1, D*), p = 64 row: (136, 200), M 200 or 328 | 6 elements, 9 regions | M 200: 22,700–28,500; M 328: 37,000–66,000 | **~190,000–270,000 (52–75 CPU-h)** | about 26–37 h |

For (1, D*), the elements (3, j) are assumed to carry M_e = 328. That is my reading of the column segments, not
checked against the production.

Caveats on the D* estimate:
- **Larger p could lower these figures.** A larger p lowers the quantum floor by 9–12 decades and moves the cliff of
  §4.1 outward, so larger ρ₂ and ρ₃ and fewer nodes may be possible; the first scan of each production will tell.
- **Memory.** The node pass scales with the block: (2, D*) is estimated at about 1.7 GB; (1, D*) at M_e = 200 about
  1.9 GB, at M_e = 328 about 3 GB, above the 2.5 GB rule. Before a (1, D*) run the node pass needs two changes:
  - form the per-node values in blocks of σ-nodes rather than all at once (they are ~40 % of the peak);
  - load one field's integers at a time per chunk (~1 CPU-s per field per chunk).
  Neither is built.

## 6. The run procedure (S/wpi/run/PROCEDURE.txt; prepared, not started)

- **Directory.** O = S/wpi/run/out/. Its run.json names the production case.txt and digests.txt (read only) with their
  sha256, row "1DA" and p = 52. It was checked: the 20 block headers carry (52, 104, 136, 184), and the binding is
  accepted.
- **Every job** is run/step.sh KIND ARG. It applies the run rules:
  - autogroup 10, oom_score_adj 800, nice 19, one thread, python3 -I -B;
  - guard at 2.4 GB (exit 70);
  - more than 4,000 MB available, else exit 3;
  - timeout 95 min (exit 124);
  - code equal to code.md5, else exit 2.
- **Start** after s1C_r (PID 14955) has ended and two cores are free:

      cd S/wpi/run
      nohup ./core_A.sh > out/core_A.log 2>&1 &
      nohup ./core_B.sh > out/core_B.log 2>&1 &

  The order is as in §5. (2,1) goes first on both cores. partial 21 runs as soon as own_21 and ovl_21 exist. sum runs
  once, under a lock, on the core that finishes last.
- **Watch** with run/check.sh, which lists the row's expected outputs, the chunk progress of an own part and stray
  files; and with the logs in out/logs/.
- **Resume:**
  - A timeout (124), kill, OOM or reboot: run the same step again (the core scripts do this for a timeout). An own part
    resumes at its first missing chunk; a cut-off part file is removed; a scan resumes from its per-field cache;
    regions and aggregations restart (minutes); restarting a core script skips finished steps.
  - Exit 3 waits 10 min.
  - Exit 2 (refused) and exit 70 stop that core's sequence for reading. Never edit an output; remove it to recompute.
  - ⟦R-WP-I: until_done gives up after S5_MAX_TRIES = 12 tries, timeouts included (lib.sh l.15). On free cores that is
    ample; under the present load an own part needs about 11, so set S5_MAX_TRIES=40 if the cores are shared. A core
    that gave up is restarted and resumes. try_sum runs sum even when its gphi step failed (lib.sh l.30); sum then
    refuses on the same sha256 mismatch, so nothing wrong is written.⟧
- **Coverage check.** step.sh sum (s5sum.py) refuses unless:
  - each of the four elements has one own part and one overlap file, each naming that element and its box;
  - each overlap file holds every strip of its element exactly once and nothing else;
  - every file is bound to this case, its blocks and this run's row and p;
  - no file names an element outside the layout.
  The reduction refuses unless the chunks cover the t-nodes exactly once.
- **Targets** (run/targets.txt and p1A's records) are read only by s5sum. When p1A writes (2,2), or after a re-pin,
  run `./step.sh gphi && ./step.sh sum`; nothing else is recomputed.
- **Another row or p** (the D* candidates): one run directory per (row, p), selected with S5_OUT, S5_PLAN and
  S5_TARGETS (PROCEDURE.txt §7). ⟦R-WP-I: no D* run is to be made: the later entry of the same day (notes/DECISIONS.md
  l.100–126) certifies thm:tl5-beyond for (1, D_A) alone and stops the D* preparation, superseding the D* clauses of
  this entry. Should another row ever be run, S5_GPHI_SRC must also name its records (step.sh l.37); the reader's
  s5sum.py refuses a record bound to another case.⟧

## 7. Pending markers S5 closes

- **[[pending:computational-appc-spot]]:** the last bullet of the (1, D_A) entry, "the parameters of each element's
  certificate" (C:1356). The other bullets of that entry are PROD-PREP's: digests, hand-off states, block sums and
  spot values. The (2, D*) and (1, D*) entries stay open.
- **[[pending:computational-appc-1a]]:** the ⟨to be entered⟩ slot of the (1, D_A) row (C:1259), jointly. S5 gives
  B^ϱ_ij and B^Ξ_ij. ϱ_ij and f_ij need the re-pinned targets, p1A's 𝒢^ϱ_ij (C:1475: "the numbers 𝒢^ϱ_ij are entered
  with the certificates") and WP-E's φ_ij.
- **[[pending:computational-appc-parameters]]**, the (1, D_A) part: the row p = 52 with layout B is shown sufficient
  if the margins are positive. The marker's other part, rem:appc-rule-defined (C:835), is checked by the rule's
  execution, not by S5.
- **Not closed:** computational-appc-targets (the re-pin, WPH), computational-appc-2d and computational-appc-1d (the D*
  productions).

## 8. What is left open

1. **The run itself:** not started, as briefed.
2. **p1A's record for (2,2)** is not yet written (05:36 UTC). s5sum prints (2,2)'s margin once step.sh gphi has copied
   it. ⟦R-WP-I: written 06:14:11 UTC; see §1.4. step.sh gphi copies store/gphi/el_i_j.npz, which for (1,2), (2,1)
   and (2,2) are the records written from the WP-GF-fixed runs (each meta names its el_i_j.gf.json with that file's
   md5) and for (1,1) the record kept under policy A; it never reads the older partial gphi/el_i_j.json.⟧
3. ⟦R-WP-I: **The coordinator's message (a) and the records agree.** The message's 0.80, 0.72 and 0.115 decade are
   above each element's own P-RES2 float factor, not above 10^2.187 for all three. P-RES2's per-element layout-A
   factors (S/pres2/meas_tables.md l.32; PREFLIGHT l.529; R-PREFLIGHT l.518) are 10^0.527 (1,1), 10^0.324 (1,2),
   10^2.187 (2,1) and 10^1.830 (2,2). The records' 2G^ρ = 10^1.3245, 10^1.0485 and 10^2.3024 sit 0.797, 0.725 and
   0.115 decade above them. 10^2.187 is (2,1)'s factor, which P-RES2 also uses case-wide. The first version of this
   item compared (1,1) and (1,2) with (2,1)'s factor. No S5 figure depended on it.⟧
4. ⟦R-WP-I: **ρ₁ ≥ 2.8 fails check (ii) for (2,1)**, and a finer cover does not change that. Check (ii)
   (lem:appc-analytic C:1088–1102, as cert.analytic_checks implements it) takes one rectangle containing the range of H
   over E_ρ₁ × E_ρ₂ and needs a unique root with Re R > 3/2 (lem:appc-newton C:1057–1063) on all of it. At
   ρ = (ρ₁, 1.65, 1.38) the least Re R over that rectangle (FLOAT, at its corner Re H least, |Im H| greatest) is 1.528
   at ρ₁ = 2.6, 1.424 at 2.8 and 1.325 at 3.0, and falls below 3/2 at ρ₁ = 2.653; analytic_checks passes at 2.6 and
   fails at 2.8 and 3.0 with H squares of side 0.08 and 0.02 alike (S/rwpi/test_rho1.log). Over the range of H itself
   the least Re R stays near 1.8 (1.815 at ρ₁ = 3.0), so a larger ρ₁ would need (ii) stated over a union of
   rectangles covering that range rather than one rectangle containing it: a change of the text, not of the cover.
   The gain would be at most about 13 % of the nodes (N₁ ≈ 124·ln 2.6/ln 3.0 ≈ 108). plan.tsv's ρ₁ = 2.8 candidates
   will fail (ii) for (2,1); a failing candidate is skipped, so this costs only their scan time.⟧
5. **The margin at (2,1) is unknown until the run.** ⟦R-WP-I: the reference's B₃ = 1.13·10⁻²³ is element (2,2)'s, not
   (2,1)'s (B-SOLV l.509 and l.547; SCOPE-R row I does not name the element), and 98 % of it is the reference's
   x-truncation at M = 124 (PREFLIGHT l.522), which the production at M = 184 does not have. Against
   ϱ_21 = 10^−22.7724 = 1.689·10⁻²³ it would leave 0.174 decade, but it is not an estimate for (2,1). What is known
   for (2,1): the production's v-strip Λ₃ = 6.30·10⁻²⁷ (§4.3, measured), the reference's quantum ξ-strip
   Λ₃ = 2.41·10⁻²⁶ and corner 9.16·10⁻²⁸ (B-SOLV via PREFLIGHT l.518–519, fixed by p), so the overlaps use at most
   about 3·10⁻²⁶ and leave 2.8 decades for the own part. PREFLIGHT's expected B₃ ≈ 1.2·10⁻²⁴ (estimated) gives a
   margin of about 1.15 decades. The own part is the unknown, and the production's own number decides the re-pin
   row.⟧
6. **Overlaps on the ξ-strip and corner.** If a re-pin or the maxlev case brings ϱ_ij near 10⁻²⁵, the overlaps on the
   ξ-strip and corner could bind (B-SOLV F1: Λ₃ ≈ 1.16·10⁻²⁵ on the reference). Only p lowers that floor.
7. **η₀ ≤ η₀^♯ and δ_w ≤ ε^♯** (§1.5) are not certificates, and no package is named for η₀. It needs a specification
   from the text (lem:tl5-hf-linfty on N₀ ∩ Q) and its own computation.
8. **The D* runs** need the node-pass memory change of §5 for (1, D*). They also need tol3 set below each case's
   lowest ϱ_ij, and two core scripts for that row's elements and regions. The cost per candidate p is estimated, not
   measured. ⟦R-WP-I: not checked, and no longer open, by decision: the later entry of the same day (notes/DECISIONS.md
   l.100–126) certifies thm:tl5-beyond for (1, D_A) alone and stops the D* preparation, superseding the D* clauses of
   this entry.⟧
9. **Every element is assumed to meet the tilted domain** (C:1217–1222), so every element needs targets. That is a
   question for the target side (φ_ij, WP-E), not for S5.

## 9. Inputs received during the work

- **p1A's element records** (coordinator, message (a); store/gphi/el_i_j.npz):
  - (1,1) 2G^ρ = 21.11, sha256 cb1c89a1…;
  - (1,2) 11.18, sha256 feb6c6dc…;
  - (2,1) 200.65 (G^ρ ≤ 100.323), sha256 eafd5887…;
  - ⟦R-WP-I: (2,2) 97.34 (G^ρ ≤ 48.6703), sha256 459bf2eb…, written 06:14:11 UTC.⟧
  They are copied into run/out/gphi/ and test/gphi/ and read only at the source. s5sum --gphi checks each against its
  .sha256 file, requires a finite value, and refuses a second value for the same element.
- **The author's decision of 2026-12-13** (coordinator, message (b); notes/DECISIONS.md): the D* reference reruns and
  pilots are not run (SCOPE-W C7). Each D* production chooses p afterwards from its own certificates, with one S5 run
  per candidate p. S5 now takes the row and p as run parameters, with outputs bound to them (§2 change 6; selftest P9
  and N6), and §5 gives the per-candidate estimate. The continuation statement concludes about the background
  (C10 (b)); the double-null form is not claimed (C10 (c)). ⟦R-WP-I: the later entry of the same day (notes/DECISIONS.md
  l.100–126) certifies thm:tl5-beyond for (1, D_A) alone and stops the D* preparation, superseding the D* clauses of
  this entry.⟧
- **The OOM event at about 02:22 UTC.** My second scan was killed when the memory cgroup filled.
  - The coordinator identifies the 11.5 GB process (pid 9615) as K3-DEC's uncapped model script. K3-DEC has finished,
    and its later jobs ran capped.
  - The coordinator names my killed scan as pid 2332. I had guessed 31907 from its size.
  - s1C_r survived. The scan was restarted and finished; it now resumes from a per-field cache.

## Files

- Code: S/wpi/code/ (code.md5).
- Run: S/wpi/run/ (PROCEDURE.txt, step.sh, lib.sh, core_A.sh, core_B.sh, check.sh, plan.tsv, targets.txt,
  out/run.json, out/gphi/).
- Notes: S/wpi/NOTES.md.
- Test records: S/wpi/test/ (selftest3.log, prod/scan_21.json, prod/region_4.json, prod/test_ovl_21_region4.json,
  node21.log, node21b.log, region4.log, ovl21_r4.log, reduce.log, bench_split.log, estimate.py).
