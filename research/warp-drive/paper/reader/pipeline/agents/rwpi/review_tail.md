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
- **Overlaps.** Measured on the production: the v-strip Λ₃ = 6.30·10⁻²⁷ (WP-I's §4.3, @@OVLREPRO@@). From the
  reference at the same p, fixed by p: the ξ-strip Λ₃ = 2.41·10⁻²⁶ and the corner 9.16·10⁻²⁸. The certificate adds the
  largest strip's Λ, so the overlaps add at most about 2.4·10⁻²⁶, 2.85 decades below ϱ_21.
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
   `python3 -I -B C/s5selftest.py <a new empty directory>` under the run rules and require @@FIXCOUNT@@ PASS before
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
| selftest of code_breakA | @@CPU_A@@ | @@WALL_A@@ |
| selftest of code_fix | @@CPU_F@@ | @@WALL_F@@ |
| selftest of code_breakB | @@CPU_B@@ | @@WALL_B@@ |
| P2 on (1,2), (2,2) of the mini (p2b.py) | @@CPU_P@@ | @@WALL_P@@ |
| Λ on WP-I's region_4.json (copy) | @@CPU_W@@ | @@WALL_W@@ |
| region 4 at 320 bits, and Λ on it | @@CPU_R@@ | @@WALL_R@@ |
| **total** | @@CPU_T@@ | |

Nothing was run against S/wpdp/ or S/bsolv/s1C_r. From p1A I copied only complete files: the four npz records with their
.sha256, and the four element records el_1_1.json, el_1_2.gf.json, el_2_1.gf.json and el_2_2.gf.json. S/rwpi/ holds
@@SIZE@@.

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
| S/rwpi/WP-I.fixed.md | @@MD5_FIXED@@ |
| S/rwpi/code_fix/code.md5 | @@MD5_CODEMD5@@ |
| S/rwpi/code_fix/s5sum.py | @@MD5_SUM@@ |
| S/rwpi/code_fix/s5selftest.py | @@MD5_ST@@ |
| S/rwpi/code_breakA/s5own.py (the break P2 catches) | @@MD5_BA@@ |
| S/rwpi/code_breakB/s5sum.py (the break only P4c catches) | @@MD5_BB@@ |
| S/rwpi/test_rho1.py, p2b.py, job.sh, queue1.sh, queue2.sh | the reader's scripts |
| S/rwpi/NOTES.md | the reader's log |
