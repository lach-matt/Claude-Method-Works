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

**m2. s5sum.py l.103–128 (certificates): the order K is not checked.** K is read from the own file (l.107), and B^Ξ is the
maximum over whatever orders the files hold. An own or overlap file made with --K 3 (both s5own and s5ovl take it)
would drop order 4 from B^Ξ, and nothing would refuse it. The run uses the default K = 4, so no figure changes. Fix
(code_fix/s5sum.py load_checked): refuse unless the own and overlap files have K = 4 and every component, and every
strip's beta and Lambda lists, hold exactly the 35 multi-indices with |α| ≤ 4. Controls N7a (own_21 with K = 3, order 4
removed) and N7b (ovl_21 with K = 3, betas cut short).

**m3. s5selftest.py: no control checks that B^ϱ and B^Ξ are formed as the text defines them.** P4 checks that four
elements come out. P4b compares the partial reading with the full one, both made by the same function. P7 and P9 check
the targets and the binding. Shown on a copy (S/rwpi/code_breakB/, B^ϱ taken over |α| ≤ 2 instead of ≤ 3): @@BREAKB@@
Fix: code_fix/s5selftest.py P4c recomputes, for each element, B^ϱ = max over |α| ≤ 3 and B^Ξ = max μ^(|α|/2)·B over
|α| ≤ 4 directly from the own and overlap files, with B = own + max over strips of Λ. It requires the orders 0–4 to be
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
@@SPLIT@@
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
