## 6. Consistency (item 6)

**§0 against the sections (computed from the records and the report's own tables).** Every §0 figure agrees with its
source section and with the records.

*The summary table (40–45) against §7's tables:*
- every rule, same-floor, slack and chart-g figure.

*The f falls:*
- in the element charts, 0.51, 0.45, 0.61 and 0.43, giving "0.43–0.61";
- with C7r, (2, D\*) 0.28;
- in chart g, 0.25 and 0.26.

*The Δ table (52–60) against §2, §4, §5, §6 and §7:*
- §2: −0.0020 / −0.0954 and −0.0053 / −0.1457;
- C7r − C7: +0.0044 / −0.5684 and +0.1477 / +0.0148;
- §4: −0.508, −0.428, −0.617 and −0.457 / −0.042, and −0.254 and −0.258 in chart g;
- §5: +0.005, −0.018, and 2–3·10⁻⁵;
- §6: +0.00038 / +0.04258 and +0.00188 / −0.00615;
- §7: the slack figures.

*The offset bullet (61–66):* against §3.

*The margin bullet (67–76) against §8:*
- 1.26, 0.64, 1.36, 1.21, 2.29–2.52, 1.72;
- 57–58, 60–61, 61–62;
- 1.0.

**Within the report, small mismatches (all n).**
- §7 419: "𝒢^Φ alone is 0.508, 0.428, 0.617 and 0.473 (§4)". The last is Δ log₁₀ 𝒞_f. The f change in (2, D\*) is
  0.457 (§4 210, §0's table). "The rest" (422) uses 0.473 and gets +0.039; with 0.457 it would be +0.023. Name which.
- §8 487: Λ₃/q ≈ 10²⁷–2·10²⁸ is B-SOLV §12 item 5, not §12.L.
- §8 506–509: B-SOLV's §12 item 5 sized p against G0t's −26.10 and −29.17. The −26.01 and −29.10 quoted are G0v's,
  from B-SOLV's "state at 02:00". This gives 2.05 / 2.33 rather than 2.1 / 2.4 decades, and the p ranges do not change.
- §8 515: "In (2, D\*) the margin is 4.5 decades or more". It is 4.48 at the slack row, so "4.5" should be "4.4".
- §8 437: "failed at 3 cells by less than one decade". The worst is 1.22·10⁻⁵⁶ against 10⁻⁵⁷, which is 1.09 decades.
- Line 8: "under ulimit 2.5 GB". That holds for the k3scan jobs (`k3scan/job.sh`: `ulimit -v 2500000`). The evaluator
  runs were held by runR.sh's RSS watcher (kill above 2.5 GB, `run/runR.sh` 70), not a ulimit.

**"Computed" figures against records.**
- Every "(computed)" figure of §1–§7 re-reads from its record in S/pflt/run/:
  - §1's L/K₃ table from the KF1 records' `pflt.k3floor`;
  - §2's rows and pin rows;
  - §3's R-table;
  - §4's RGE/RGG 𝒞_f;
  - §5's T5 table and its attribution (pft fields);
  - §6's XF1 rows;
  - §7's C7/C7p/C7g/C7r/C7s rows and the front.
- §8's arithmetic re-computes.
- Two re-runs of my own reproduce the records exactly:
  - RC7p (1, D_A) gives the rule row and all 65 front points bit for bit;
  - RR5 (1, D_A) equals the XSC rule row field for field.

**Labels.** Mostly used as defined (17–20). Four places claim more than was done:
- **§5's switch table, 230: "as the text's faces".** The tau switch samples Σ₂ on grid rows only and keeps the
  evaluator's φ(u, v). The faces are the text's in position, not in the integrand's weight or the inner face's corner
  (M1).
- **§5 268–271 and the (1, D\*)/(2, D\*) rows of 255–256: "(computed)".** They are computed. But they measure the
  artefact of M1, not the text's S_F, and are read as the text's.
- **§0 and §7: the slack "range" is labelled computed** and is computed. The text reads it as the far end of what the
  text's forms can do (390–391, §0 "slack" column). That is an estimate, and below two known effects (M2, M1).
- **§8's "× 3.8" columns** are labelled as a case "in case the certificate's derivatives need it". The text says they
  do not (M3).

Elsewhere: "deduced" is used for code readings and arguments, "estimated" for the strip and the M = 184 parts, and
"read" for B-SOLV and P-RES2 figures, as defined.
