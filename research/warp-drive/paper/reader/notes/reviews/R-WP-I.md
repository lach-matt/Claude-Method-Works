# R-WP-I: review of WP-I's S5 build (the certificates of Appendix C on the production of (1, D_A))

Reader R-WP-I, 2026-12-13, written 07:20 UTC. S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad.

**What was read.** The report notes/reports/WP-I.md (md5 53053b79…, 536 lines; checked). The text by grep and line
range: proofs/P-APPC2.md (md5 a0e95774…, checked; C:line) and chapters/87-ten-l5.md (md5 102eaeba…, checked;
87:line). The code S/wpi/code/ in full: s5case, s5layout, s5own, s5ovl, s5sum, s5guard, s5selftest, and the reused
B-SOLV routines where S5 calls them (cert.analytic_checks, seed_R, _krawczyk, Ssum, filled_boxes; cert3.majorant_from
and certify; overlapK lines 205–420). Every run script in S/wpi/run/. WP-I's notes and test logs. p1A's four element
records, copied out complete. Where they bear on a check: B-SOLV, PREFLIGHT and R-PREFLIGHT, P-RES2's table
(S/pres2/meas_tables.md), PHI-G, SCOPE-R, SCOPE-W and R-SCOPE-W, and WP-GF by grep. My log is S/rwpi/NOTES.md.

## Verdict

**CONFIRMED WITH THE FIXED COPY AND THE FIXED CODE.**

- Every enclosure I checked holds, and every arithmetic step that enters a bound rounds outward or is covered by an
  explicit margin. The program computes what the text defines: 𝔅, the 8 components, every |α| ≤ 4, E_α by
  eq:appc-ealpha, checks (i)–(iii) of lem:appc-analytic as stated, Λ by prop:appc-overlap per strip, B^ϱ over the
  orders ≤ 3, B^Ξ with μ^(|α|/2) over the orders ≤ 4, μ = 10⁻⁵, ϱ_ij = ϱ_t/(2𝒢^ϱ_ij), and f as a lower bound of f_ij.
- I found no M finding. There are eight m findings:
  - three in the code and its tests (m1–m3), fixed in S/rwpi/code_fix/ and rerun;
  - five in the report's statements (m4–m8), fixed in S/rwpi/WP-I.fixed.md.
  None changes a certificate. The ten n findings are wording, robustness and provenance.
- Reproduced: the selftest (34 of 34, 74.6 CPU-s); P2 on two other elements at another ρ and N; Λ of (2,1) on region 4,
  bit for bit from WP-I's file and again from region 4 recomputed at 320 bits; a broken copy caught by the selftest
  (s5own's index order reversed in a copy, which P2 refuses).
- Safe beside p1A: the run reads p1A's store only by cp, writes only under S/wpi/run/out/, reads the production case
  read only, and touches neither s1C_r nor p1A. What the procedure lacks is listed under the run procedure below.
- **Scope.** By the author's decision of 2026-12-13 (notes/DECISIONS.md l.100–126: thm:tl5-beyond certified for
  (1, D_A) alone, the D* preparation stopped), the coordinator dropped the D* parts of this review. The
  per-candidate-p costs of (2, D*) and (1, D*), and the memory change for (1, D*), were **not checked, by decision**.
  Everything about S5's run on (1, D_A) was checked, including (2,2)'s 𝒢^ϱ record and which records step.sh gphi
  reads.

## Findings

### M

None.

### m

**m1. s5sum.py l.83–100 (gphi_records): a p1A record is accepted by its file name alone.** The function checks the
npz's sha256 against its own .sha256 file, that Grho is finite, and that no element is given twice; it never reads the
record's meta. The .sha256 file is written by the same writer as the npz (p1A's atomic_savez), so it shows the copy is
complete, not that it is the right record. Accepted without refusal, and each giving a wrong ϱ_ij:
- another element's record saved under this name;
- a record of another background, for example the mini case's or another production's;
- a record with another μ or kmax.
The four records in force pass every check below, so no figure of the coming run changes. Fix (S/rwpi/code_fix/s5sum.py):
gphi_records(d, case) refuses unless meta kind = "gphi", element = (i, j), μ = 1.0, kmax is an integer ≥ 3,
background = "prod:" + the case's sha256, and Grho ≥ max(GJ_0..GJ_3). It also records written, kmax and gf. New controls
in code_fix/s5selftest.py: N5c (the production records read against the mini case), N5d ((2,1)'s record saved as
el_1_2), N5e (μ = 0.5), N5f (kmax = 2). P7 now reads records rebound to the mini case.

**m2. s5sum.py l.103–128 (certificates): the order K is not checked.** K is read from the own file (l.107), and B^Ξ is
the maximum over whatever orders the files hold. An own or overlap file made with --K 3 (both s5own and s5ovl take it)
would drop order 4 from B^Ξ, and nothing would refuse it. The run uses the default K = 4, so no figure changes. Fix
(code_fix/s5sum.py load_checked): refuse unless the own and overlap files have K = 4 and every component, and every
strip's beta and Lambda lists, hold exactly the 35 multi-indices with |α| ≤ 4. Controls N7a (own_21 with K = 3, order 4
removed) and N7b (ovl_21 with K = 3, betas cut short).

**m3. s5selftest.py: no control checks that B^ϱ and B^Ξ are formed as the text defines them.** P4 checks that four
elements come out. P4b compares the partial reading with the full one, both made by the same function. P7 and P9 check
the targets and the binding. Shown on a copy (S/rwpi/code_breakB/, B^ϱ taken over |α| ≤ 2 instead of ≤ 3): 40 of the 41
controls pass on it, all 34 of the original among them, and only the new P4c fails (S/rwpi/test/selftest_breakB.log).
Fix: code_fix/s5selftest.py P4c recomputes, for each element, B^ϱ = max over |α| ≤ 3 and B^Ξ = max μ^(|α|/2)·B over
|α\| ≤ 4 directly from the own and overlap files, with B = own + max over strips of Λ. It requires the orders 0–4 to be
present and want ≤ got ≤ want·1.0101.

**m4. Report l.491–494 (§8 item 3): the claimed disagreement between the coordinator's message (a) and the records is
the report's own error.** The message's 0.80, 0.72 and 0.115 decade are each measured above that element's own P-RES2
factor. P-RES2's factors are 10^0.527 (1,1), 10^0.324 (1,2), 10^2.187 (2,1) and 10^1.830 (2,2) (S/pres2/meas_tables.md
l.32; PREFLIGHT l.529). The records give 2𝒢^ϱ = 10^1.3245, 10^1.0486 and 10^2.3024, which sit 0.797, 0.725 and 0.115
decade above those factors. The report compared (1,1) and (1,2) with (2,1)'s factor. (2,2)'s record, 10^1.9883, sits
0.158 decade above 10^1.830. No S5 figure depended on this item. Fixed in WP-I.fixed.md §8 item 3.

**m5. Report l.495–496 (§8 item 4): the ρ₁ floor is put down to the H cover; it is the single rectangle of check (ii).**
Check (ii) (lem:appc-analytic C:1088–1102, as cert.analytic_checks does it) takes one rectangle containing the range of H
and needs Re R > 3/2 on all of it (lem:appc-newton C:1057–1063). Measured for (2,1) at ρ₂ = 1.65, ρ₃ = 1.38
(S/rwpi/test_rho1.log; FLOAT minima, ball analytic_checks):
- the least Re R over the rectangle is 1.528 at ρ₁ = 2.6, 1.424 at 2.8 and 1.325 at 3.0, and crosses 3/2 at
  ρ₁ = 2.653;
- over the range of H itself it is 1.892, 1.853 and 1.815, and stays above 3/2 up to at least ρ₁ = 4.0;
- analytic_checks passes at 2.6 and fails at 2.8 and 3.0, with H squares of side 0.08 and of side 0.02 alike.
So the failure starts at ρ₁ = 2.8, not 3. A finer cover cannot pass it; seed_R already subdivides. A larger ρ₁ would need
(ii) restated over a union of rectangles covering the range of H, which is a change to the text. The "at most about 13 %"
is right for ρ₁ = 3 (N₁ ≈ 124·ln 2.6/ln 3.0 ≈ 108). plan.tsv's ρ₁ = 2.8 candidates will fail for (2,1); a failing
candidate is skipped, so this costs only scan time. Fixed in WP-I.fixed.md §8 item 4.

**m6. Report l.497–499 (§8 item 5): the 0.18-decade margin at (2,1) uses another element's reference figure.**
B₃ = 1.13·10⁻²³ is element (2,2)'s, on the M = 124 reference (B-SOLV l.509 and l.547; SCOPE-R row I does not name the
element). 98 % of it is that reference's x-truncation (PREFLIGHT l.522), which the production at M = 184 does not have.
Against ϱ_21 = 10^−22.7724 it would leave 0.174 decade, but it is not an estimate for (2,1). Fixed in WP-I.fixed.md §8
item 5 with what is known (see "The (2,1) margin" below).

**m7. Report l.241–242 (§2 change 5): it says all eight sums are checked "again on the integer matrix actually used".**
s5own.check_matrix (l.120–127) checks only the nonzero count, S₁ and z₀₀₀, and only for the own part. The regions rely
on the checks read_block makes when it parses. The binding stands without the second check: the block digest and the
canonical re-serialisation fix the integers. Fixed in WP-I.fixed.md §2.

**m8. Report l.116 (and PROCEDURE.txt l.65): "about 10^−26.2 if the maxlev case lowers the targets by 2.8 decades" is
not derived.** From the report's own figures, 10^(−22.77 − 2.8) = 10^−25.57. The 2.8 decades has a source (R-SCOPE-W
l.93); the −26.2 has none in the report or in WP-I's notes. tol3 = 10⁻²⁸ stays at least 1.8 decades below either value,
so no choice changes. Fixed in WP-I.fixed.md §1.2; PROCEDURE.txt l.65 should read the same.

### n

**n1. Report §4.3–4.4.** "S/wpi now holds 3.7 MB" was measured before the last selftest; the directory held
7,852,054 bytes when I measured it. region_4.json records s5ovl.py e0199044, the version before the final a7f01a73,
which differs only in a docstring. No step compares the code md5s recorded in an output with code.md5 (step.sh checks
the code before it runs), so this is a note on provenance; the file is a test record. Fixed in WP-I.fixed.md.

**n2. PROCEDURE.txt l.22** gives the reduction as about 60 CPU-s; the report (§4.4) gives 15–30. Use one figure.

**n3. lib.sh l.28–31 (try_sum) ignores gphi's exit status.** If a copy is taken between p1A's two renames, the copied
pair fails its sha256 and step.sh exits 2. try_sum then runs sum anyway, s5sum refuses on the same mismatch, and the
core stops. Nothing wrong is written, but the stop can be avoided: write `"$RUN/step.sh" gphi || return 1`, and in
step.sh copy to temporary names, renaming only after the sha256 check passes. try_partial_21 (l.27) already uses `&&`.

**n4. lib.sh l.15: S5_MAX_TRIES = 12 counts timeouts.** On two free cores this is ample: the (2,1) node pass is about
7,700 CPU-s, two 95-minute tries. Under the present load, with 1 CPU-s taking about 8 s of wall time, it needs about 11
tries and would stop near the limit. A stop is safe (a restart resumes), but setting S5_MAX_TRIES=40 in the
environment avoids it.

**n5. s5own.py l.586 writes config.json non-atomically.** A kill during that write leaves a file that json.load
rejects, so the next try exits 1 and the core stops. Fix: write to config.json.tmp and os.replace, as is done for
majorant.json. If it happens, remove config.json only. The same N and ρ are chosen again and the chunks are kept.

**n6. s5ovl.py l.236 converts Λ's chart factor with float(hx)^b1·float(hv)^b2, not rounded outward.** The error is a
few ulps, inside the (1 + 10⁻¹²) factor applied later. The same holds for s5sum's float log₁₀ of 2𝒢^ϱ (relative
10⁻¹⁶ against margins printed to 0.01 decade).

**n7. Report §7, 1a.** B^Ξ ≤ f already implies B^Ξ ≤ f_ij, since f_ij = f·e^(φ_ij/2) ≥ f. WP-E's φ_ij is needed only
to enter f_ij as a number in the slot, not for the f-margin to hold.

**n8. Report §1.2 states the bound with Σ|c^(ab,α)|.** The program uses Σ|c^(ab)|·T^(α₁)(1)T^(α₂)(1)T^(α₃)(1)
(s5own l.428, l.445, as cert3 does), which is larger and valid. Fixed in WP-I.fixed.md §1.2.

**n9. certificates.json and certificates.txt are written in place (s5sum l.206–207).** until_done treats an existing
file as done (lib.sh l.13), so a kill during the few milliseconds of that write would leave a truncated
certificates.json that is never rewritten until it is removed. A truncated file cannot be mistaken for a result; write
via .tmp and os.replace to close it.

**n10. Report §4.1, "Each failed check (iii): q_R ranged from 2.28 to 10¹¹".** Five of the six failed (iii)
(scan_21_v1.json: q_R 2.28, 3.8·10³, 1.4·10⁶, 3.7·10⁶, 1.2·10¹¹ against r_s 1.51–1.62). The sixth, (2.0, 2.0, 1.4),
stopped on a float overflow ("math range error"; WP-I's notes l.45) before q_R was formed, and was not tried again. The
choice of ρ is a matter of cost, not correctness, so nothing follows. Fixed in WP-I.fixed.md §4.1.

## The checks

### 1. Spec against text, quantity by quantity

| quantity | text | program | agrees |
|---|---|---|---|
| element sets 𝔅 | def:appc-layouts C:47 rule, sec:appc-box C:1072; layout B of (1, D_A) | s5layout from the rule; P1 holds all four rows against B-SOLV's boxes; (2,1)'s 𝔅 rechecked by hand | yes |
| components | 8: ll, ln, nn, lx, nx, xx, 11, 22; lx, nx over √w | regform.regular_components, unchanged | yes |
| orders | \|α\| ≤ K = 4 for B^Ξ, ≤ 3 for B^ϱ (eq:appc-certificate C:1202) | K = 4 default; B_rho l.127, B_Xi l.128 | yes (K unchecked: m2) |
| own bound | prop:appc-element-bound C:1143: (Σ\|c^(α)\| + E_α)/(t_h^α₁σ_h^α₂) | Σ\|c\|·ΠT^(α_d)(1) in place of Σ\|c^(α)\|, larger and valid | yes (wording: n8) |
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
- **256 bits.** Region 4 recomputed at 320 bits (S/rwpi/prod/region_4.json, md5 9d6535e7) gives float64 bounds identical
  to WP-I's 256-bit file in all 840 BG and all 420 BD entries (BD from 4.6·10⁻⁴⁸ to 2.4·10⁻²⁷). Λ of (2,1) on it is
  identical in all 280 entries, with the same max|δF| and Re R. At 256 bits the ball radii therefore do not reach the
  published digits. The own part runs at 192 bits: the production scan's majorant sums there carry a radius share of at
  most 3.2·10⁻⁵⁶ (scan_21.json). The own part's own radius share is printed per order by the run (finish l.639) and is
  to be read there. 288.3 CPU-s, VmHWM 360 MB.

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
| Λ of (2,1) on region 4, from WP-I's own region_4.json (copy, md5 6340ba75) | max\|δF\| = 2.96·10⁻⁴⁷; Λ by order 6.18·10⁻³⁷, 1.60·10⁻³³, 3.42·10⁻³⁰, 6.30·10⁻²⁷, 1.02·10⁻²³; Re R ≥ 2.76. Every Λ, β and Λ-by-order value is bit-identical to WP-I's test_ovl_21_region4.json. 0.6 CPU-s | test/ovl_w.log |
| region 4 recomputed at 320 bits, and Λ of (2,1) on it | float64 bounds identical to WP-I's 256-bit file in all 840 BG and 420 BD entries; Λ identical in all 280 entries (max\|δF\| 2.96·10⁻⁴⁷, Λ₃ 6.30·10⁻²⁷); 288.8 CPU-s, VmHWM 360 MB | test/region320.log, test/ovl320.log |
| P2 on pieces I chose: elements (1,2) and (2,2) of the mini at ρ = (2.2, 1.8, 1.5), N = (14, 18, 16), chunk 3, s5own against cert3.certify | (1,2): M agrees to a relative 7.3·10⁻¹⁵, and the bounds agree within 6.8·10⁻⁸, never below cert3's. (2,2): M to 1.5·10⁻¹⁴, the bounds within 2.7·10⁻⁷, never below. All orders 0–4 and 8 components. 14.3 CPU-s | p2b.log |
| a break caught: s5own.py l.615 reads main[ab][α₁, α₂, α₃] instead of [α₃, α₂, α₁] (code_breakA) | P2 FAILS: the bounds differ from cert3's by up to a relative 3.9·10⁴, and some fall below them. The other 33 pass, P4, P4b, P7 and P9 among them, and the selftest exits 1. 75.7 CPU-s | test/selftest_breakA.log |
| a break the original tests miss: B^ϱ over \|α\| ≤ 2 (code_breakB, built on code_fix) | 40 of the 41 controls pass on it, all 34 of the original among them, and only the new P4c fails (S/rwpi/test/selftest_breakB.log). | test/selftest_breakB.log |
| the fixed code's selftest | 41 of 41 PASS: the 34, plus P4c, N5c–N5f, N7a and N7b. 525 s, 76.7 CPU-s, VmHWM 70.1 MB. N7a and N7b are both refused at the K check; the α-list check is not exercised on its own | test/selftest_fix.log |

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
  ϱ_22, and further below the larger ϱ_11 and ϱ_12. The report's §8 item 6 is right: only a target near 10⁻²⁵ would make
  them bind, and only p lowers them.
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

## Settled figures: p1A's 𝒢^ϱ records and ϱ_ij

Records: S/wpdp/runs/p1A/store/gphi/el_i_j.npz, copied complete into S/rwpi/gphi/; each npz's sha256 equals its .sha256
file. Every record passes the fixed binding: kind gphi, its own element, μ = 1.0, kmax = 3, background
prod:51bac7e8…, Grho = max(GJ_0..GJ_3), 1,296 cells. ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) with ϱ_t = 10^−20.47.

| element | record (sha256) | in force since | G^ρ_ij ≤ | 2𝒢^ϱ_ij | ϱ_ij | above P-RES2's factor |
|---|---|---|---|---|---|---|
| (1,1) | cb1c89a1… | 2026-12-12 08:54 (before WP-GF's fix; kept under policy A) | 10.555642 | 21.1113 = 10^1.3245 | 10^−21.7945 = 1.605·10⁻²² | 0.797 decade (10^0.527) |
| (1,2) | feb6c6dc… (from el_1_2.gf.json, md5 495c3c6b) | 2026-12-12 23:23 | 5.592067 | 11.1841 = 10^1.0486 | 10^−21.5186 = 3.030·10⁻²² | 0.725 (10^0.324) |
| (2,1) | eafd5887… (from el_2_1.gf.json, md5 8ef3d38a) | 2026-12-13 01:58 | 100.322537 | 200.6451 = 10^2.3024 | 10^−22.7724 = 1.689·10⁻²³ | 0.115 (10^2.187) |
| (2,2) | 459bf2eb… (from el_2_2.gf.json, md5 6c039371) | 2026-12-13 06:14:11 UTC | 48.670271 | 97.3405 = 10^1.9883 | 10^−22.4583 = 3.481·10⁻²³ | 0.158 (10^1.830) |

The (2,2) figure agrees with chunks.log's "G^rho <= 48.6703 … sha 459bf2eb6ac40891". The lowest ϱ_ij is (2,1)'s.
f_ij ≥ f = 10^−20.62 for every element.

## The (2,1) margin, as far as it can be estimated now

What it means: s5sum's margin is log₁₀(ϱ_21/B^ϱ_21) in decades. If it is positive, element (2,1)'s certificate meets its
target. When all four margins and the four f-margins are positive, layout B at p = 52 is shown sufficient for (1, D_A)
(the parameters marker). The size of the margin is how far ϱ_t could fall, by a re-pin or the maxlev case, before the
certificate would fail. With the tails negligible, a rerun with larger N would not lower B^ϱ; only the data (p, M)
would. It is the number SCOPE-W's "what it saves" turns on. (2,1) decides because its
ϱ_ij is the lowest.

- **The target.** ϱ_21 = 1.689·10⁻²³ (above).
- **Overlaps.** Measured on the production: the v-strip Λ₃ = 6.30·10⁻²⁷ (WP-I's §4.3, reproduced bit for bit from WP-I's
  region file). From the reference at the same p, fixed by p: the ξ-strip Λ₃ = 2.41·10⁻²⁶ and the corner 9.16·10⁻²⁸. The
  certificate adds the largest strip's Λ, so the overlaps add at most about 2.4·10⁻²⁶, 2.85 decades below ϱ_21.
- **Own part.** Not measured: it needs all 125 t-nodes. PREFLIGHT's expected B₃ ≈ 1.2·10⁻²⁴ for (2,1) and (2,2)
  (estimated, PREFLIGHT l.525) gives a margin of about **1.15 decades** at (2,1) and 1.46 at (2,2). The tail is below
  tol3 = 10⁻²⁸, so the interpolant sum decides it. The margin is positive as long as the own part of order ≤ 3 stays
  below ϱ_21 less about 2.4·10⁻²⁶, that is, below about 1.69·10⁻²³.
- **What it is not.** The report's 0.18 decade (0.174 exactly) compares ϱ_21 with element (2,2)'s reference B₃, which is
  98 % truncation error that the production does not have (m6).
- **f-margin.** Not estimable yet, except that at μ = 10⁻⁵ order 4 enters B^Ξ weighted by 10⁻¹⁰. On the reference (2,2)
  met f by 8.7 decades (B-SOLV l.547).

## The run procedure, step by step (after s1C_r)

Paths: S = the scratchpad, R = S/wpi/run, O = R/out, C = S/wpi/code. The coordinator runs it; nothing below starts S5
before then.

1. **Preconditions.**
   - `ps -p 14955 || echo ended`: s1C_r must be gone, and two cores free.
   - `free -m`: more than 4,000 MB available. Every step checks this and exits 3 otherwise.
   - `df -h /`: at least 2 GB free. Two own parts in flight keep about 1.6 GB of chunks.
   - `(cd C && md5sum -c --quiet code.md5) && echo code ok`.
2. **Optional: adopt the fixed code.** Copy S/rwpi/code_fix/s5sum.py, s5selftest.py and code.md5 into C (only these
   three differ; every computing file is byte-identical). Then run
   `python3 -I -B C/s5selftest.py <a new empty directory>` under the run rules and require 41 of 41 PASS before
   starting. Without the fix the run's figures are the same (m1 and m2 change no figure). Without it, check by hand that
   sum's lines name the four sha256 prefixes above.
3. **Set the environment.** If the cores are still shared, `export S5_MAX_TRIES=40` (n4). Leave S5_GPHI_SRC unset for
   (1, D_A).
4. **Start**, from R:
   - `nohup ./core_A.sh > out/core_A.log 2>&1 &`
   - `nohup ./core_B.sh > out/core_B.log 2>&1 &`
   Core A runs scan 21, own 21, [partial 21], scan 11, own 11, [sum]. Core B runs regions 4, 2, 0, agg 21, [partial 21],
   regions 1, 3, agg 11, 12, 22, scan 22, own 22, scan 12, own 12, [sum].
5. **Watch.** Run `./check.sh` (read only), and `tail out/core_A.log out/core_B.log out/logs/*.log`. While a scan runs,
   check.sh lists scan_ij.partial.json as stray; that is expected.
6. **Exit codes.**
   - 124 (timeout): the core resumes at once.
   - 3 (memory): the core waits 10 minutes.
   - 2 (refused), 70 (memory guard) or any other code: the core stops. Read out/logs/<step>.log.
   - To recompute a step, remove only its outputs (own_ij/ and own_ij.json; region_k.json; ovl_ij.json), never edit one.
     Then restart that core script; finished steps are skipped.
   - "given up after N tries": restart the core script; the own part resumes at its first missing chunk.
   - A cut-off config.json (json error at the start of an own step): remove only that file (n5).
   - If the scan of (1,1), (1,2) or (2,2) finds no passing candidate (exit 2): plan.tsv's candidates were tried on the
     production only for (2,1). Add candidates with smaller ρ₁ for that element and restart the core.
7. **partial 21.** About 2.3 h in on free cores, out/partial_21.txt gives B^ϱ_21, B^Ξ_21 and the margins against
   ϱ_21 = 10^−22.772 and f. This is the first reading of the deciding element.
8. **sum.** It runs once, under flock, on the core that finishes last. The S5 result is out/certificates.txt (and .json).
   The gphi step that precedes it copies all four records; check its log line, "4 element records copied".
9. **After any change at p1A** (a re-pin or a new record): from R, run `./step.sh gphi && ./step.sh sum`. This copies
   store/gphi/el_i_j.npz again (never the gphi/*.json checkpoints) and rewrites the certificates. Nothing else is
   recomputed.
10. **Never.** Nothing in R writes under S/wpdp/ or touches s1C_r, p1A's workers, claims or STOP file. Keep it that way:
    no step should be pointed at those paths. There is no D* run (DECISIONS.md, 2026-12-13); only out/ is used.

## What I ran

All jobs ran under the brief's rules (job.sh: autogroup 10, oom_score_adj 800, ulimit -v 2500000, more than 4,000 MB
available, one thread, nice 19, timeout), one at a time.

| job | CPU-s | wall |
|---|---|---|
| selftest of a copy of WP-I's code | 74.6 | 601 s |
| ρ₁ floor test (test_rho1.py) | 157 | 20.5 min |
| selftest of code_breakA | 75.7 | 9 min 18 s |
| selftest of code_fix | 76.7 | 8 min 47 s |
| selftest of code_breakB | 73.3 | 7 min 17 s |
| P2 on (1,2), (2,2) of the mini (p2b.py) | 14.3 | 1 min 2 s |
| Λ on WP-I's region_4.json (copy) | 0.6 | 3 s |
| region 4 at 320 bits, and Λ on it | 288.8 | 29 min 20 s |
| **total** | 761 (0.21 CPU-h), plus a few seconds of inline checks | |

Nothing was run against S/wpdp/ or S/bsolv/s1C_r. From p1A I copied only complete files: the four npz records with their
.sha256, and the four element records el_1_1.json, el_1_2.gf.json, el_2_1.gf.json and el_2_2.gf.json. S/rwpi/ holds
26.8 MB.

## Changes in the fixed copy (S/rwpi/WP-I.fixed.md)

Every change is marked ⟦R-WP-I: …⟧ in place, and WP-I's text is kept beside it:
- the header;
- the Summary's selftest line (code_fix: 41 of 41);
- §1.2: the majorant actually used (n8), and the 10^−26.2 (m8);
- §1.4: the fixed record binding, and (2,2)'s record with the exact logarithms of all four ϱ_ij;
- §2: the code_fix note, and check_matrix (m7);
- §3: the missing control and the added ones (m3);
- §4.1: the sixth candidate (n10);
- §4.3: region_4.json's code md5 and the bit-for-bit reproduction;
- §4.4: the directory size (n1);
- §5 and §6: S5_MAX_TRIES and try_sum (n3, n4), and D* marked not checked and not to be run, by decision;
- §8 items 2–5 and 8: (2,2)'s record and step.sh's source, the reconciliation (m4), the ρ₁ floor (m5), the (2,1) margin
  (m6), and D* closed by decision;
- §9: (2,2)'s record, and the later decision of 2026-12-13.

## Files

| file | md5 |
|---|---|
| S/reader/reviews/R-WP-I.md (this review) | given in the hand-back |
| S/rwpi/WP-I.fixed.md | 3ddac5fbffed95058fa629c3ccb2bb86 |
| S/rwpi/code_fix/code.md5 | 08d118fc11a2f4c92c7b2ec1b5b44665 |
| S/rwpi/code_fix/s5sum.py | 1667fd7b2fd95193443b190e2279b488 |
| S/rwpi/code_fix/s5selftest.py | bec518783dcb97f5cf99309cb6a17471 |
| S/rwpi/code_breakA/s5own.py (the break P2 catches) | d2bb2075598145ed8f7d2cd88eb048d9 |
| S/rwpi/code_breakB/s5sum.py (the break only P4c catches) | 3edb8fa85c8221dfccf2547baa3e518b |
| S/rwpi/test_rho1.py, p2b.py, job.sh, queue1.sh, queue2.sh | the reader's scripts |
| S/rwpi/NOTES.md | the reader's log |

