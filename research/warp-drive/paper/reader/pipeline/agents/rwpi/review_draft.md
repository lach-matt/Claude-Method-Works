# R-WP-I: review of WP-I's S5 build (the certificates of Appendix C on the production of (1, D_A))

Reader R-WP-I, 2026-12-13, written @@TIME@@ UTC. S =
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
- Reproduced: the selftest (34 of 34, 74.6 CPU-s); P2 on two other elements at another ρ and N; @@R4SHORT@@; a
  broken copy caught by the selftest (@@ASHORT@@).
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

@@MFINDINGS@@

### n

@@NFINDINGS@@

@@REST@@
