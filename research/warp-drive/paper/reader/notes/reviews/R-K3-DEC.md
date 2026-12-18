# R-K3-DEC: review of K3-DEC, how K₃ is settled for case (1, D_A)

Reviewed: notes/reports/K3-DEC.md (md5 1fa137f7; the unwrapped copy S/reader/reports/K3-DEC.md is 5550a210), its brief
S/brief_k3dec.txt and its workspace S/k3dec (read only). My workspace is S/rk3dec; NOTES.md there has the log. Line
numbers below are those of notes/reports/K3-DEC.md. Written 13 Dec 2026, 04:30–07:45 UTC. S is the scratchpad.

**PARTIAL.** Stopped at the coordinator's request at 07:35 UTC: the author concluded the paper at its merged text at
07:34 UTC, and the K₃ decision is closed as open work. All eight checks of the brief and the coordinator's three added
questions were done and are answered below. Not reached: a last read-through of the review against the fixed copy;
updating the fixed copy's §1 summary for R-WP-F1 (its §6–§8 carry it); the θ 5/8 rows with s_ρ (not run); rt3 at the
front maximum, which the evaluator does not print. Read in part only: levelM_pf7c.py (265be42a) at the lines cited
(K₃ entry l.2424–2429, the row tables l.2706, s1 l.2671–2680, les and lrs l.2416–2422, η₀^♯ and rt1–rt3 l.2755–2790);
wpd.py (15288c29) at l.146–160, 390–412 and 685–733; R-WP-G1, WP-G1 and R-WP-F1 at the lines cited. Read in full:
K3-DEC's report, optcost.py, striptree2.py and contraction.py. Not read: chapters/87-ten-l5.md and proofs/P-APPC2.md
beyond grep lines, as the brief requires. No job of mine was running at the stop.

## Verdict

**CONFIRMED WITH THE FIXED COPY** (PARTIAL review; S/rk3dec/K3-DEC.fixed.md, md5 e2b4b4e4c6907bbd2542451b08b5908f).

The recommendation, B, stands. Everything it rests on that I could measure reproduces: the census, k3 recomputed bit
for bit from the stored letters (now on all 2,880 cells of level 0, including chunks K3-DEC did not read), the hot set,
R-SCOPE-P's 31, the K₃ table for B, the evaluator line, rerun in my copy at both K₃, the margins' arithmetic, the unit
costs and the cost table.

What does not stand is the machinery for DONE.json:

- The decision rule's threshold 2.77 is 0.14 decade too loose against the rule's own worst case.
- The rule names a row S5 will usually not have picked by DONE, rests on a partial S_F that only the post-passes can
  complete, and has no exit when no tolerance passes.
- The procedure reads 𝒢^ρ from batch checkpoints, and forbids the one route (a retol after the post-passes) that the
  record itself uses.
- The rule reads ϱ_t with the case file's row constants R_ρ and R₀. Once H takes G's (WP-G1, which came after the
  report), ϱ_t falls by up to log₁₀ of their ratio; I measured 2.6–2.8 decades at WP-G1's 694 times. G's stub values
  alone (R_ρ 3.54 times the case file's per cell, 13.7 times factored) use up more than B's margins can give, unless the
  H run brings the M2 term down (M7). This is the answer to the coordinator's added questions, in the section on WP-G1
  below.
- s_ρ and s_η0 (R-WP-F1; the coordinator's third question). Items 1 and 2 of the rule do not contain s_η0, and s_ρ at
  8.7 times the stub leaves f and ϱ_t unchanged on the θ 11/16 B line (measured, run RBS). s_η0 enters only the data
  check 2a, which can be read conditionally: the rule need not wait for WP-F2. Section on s_η0 below.

The fixed copy replaces §6's rule and most of §7 and corrects the figures below. The rule and the procedure for the
coordinator are at the end of this review. B stays the recommendation for what to do now, which is to let 'thr' run to
DONE at no cost. Whether B is kept at DONE now depends on G's row constants and the H run's M as much as on K₃.

## What was checked, and the result

| check (brief item) | result |
|---|---|
| 1. census from my own sha256-checked chunks | reproduced at 2,416 cells (c0–c79), at 2,480 (c0–c81) and on the complete level 0, 2,880 cells (c0–c95, 06:54 UTC); every figure for (1,1), (1,2), (2,1) matches §2 |
| 1. k3 recomputed from the stored letters | equal to stored k3_1A at 2,880 of 2,880 cells, bit for bit, including c79–c95, which K3-DEC did not read |
| 1. "hot" in wpd.py | is_hot (wpd.py 15288c29 l.685–691): k3 ≥ threshold under 'thr'; cmd_refine (l.693–733) counts leaf & may of every level. As the report says |
| 1. hot = blend-strip σ rows | exactly: 320 = 4 × 80 on the complete level 0 (280 = 80 + 80 + 80 + 40 at 2,480 cells), σ row 8 of the (x,1) elements and σ row 0 of the (x,2) ones. The σ grid puts the strip's outer edge on the row's edge (v 2.0375 and 1.9625), so the strip lies in one σ-half of the row |
| 1. (2,2) redone | at 320 cells its largest non-hot value is **8,246.57 at L0/2463** (c81, t row 4, σ row 1), 2.175 L: the cover's largest, and still so on the complete level 0 (2,880 cells, all 96 chunks copied and checked at 06:54; 320 hot, as refine.log's level-0 line says). K3-DEC's projection 7,000–7,400 is too low (m6) |
| 1. R-SCOPE-P's 34 against 31 | 31 is right: (2,1) x ≤ 0 has 31 non-hot cells above 1.08 L; c48–c59 are byte-identical in S/rscopep's copy and mine. 34 holds only for a threshold in [3,938.87, 4,018.38) |
| 2. K₃ under 'thr' | below 21,332.03 at (11/16, 10⁻⁴) by construction once DONE is complete; "about 21,300" is labelled estimated, as it should be. At (11/16, 3·10⁻⁴) 21,350–21,420 (m2) |
| 3. evaluator at K₃ 21,380 and 3,801 | rerun in my copy (eval/: levelM_pf7c.py 265be42a, XL_r.txt 4b688931, θ 0.6875, split 0.8). At K₃ 21,380.24 (my K3_B.json 3dc806cd) f and ϱ_t equal K3-DEC's Bhighr at all twelve x to five decimals; at K₃ 3,801.29 (PREFLIGHT's L_1A.json 1ea52d1b) they equal RC7cr at all six shared x, so the restricted grid is controlled for f as well as ϱ_t. Between the two, ϱ_t is identical and f lower by 0.7501 = log₁₀ 5.6245 at x 0.005, 0.02, 0.05, 0.1, 0.2, and 0.6516 at the floor −0.10 row (FLOAT). As reported |
| 3. how K₃ enters | levelM_pf7c.py 265be42a l.2424–2429 (K₃ = max(k3n, PF_K3FAC·PF_K3T[θ, s_b]); s0 = min(s_b, 1/(2 S_K3S K₃))), l.2671–2680 (s1 = min(smax, x/(0.625K₃ + x)), xa = s1 K₃ 0.625/(1 − s1)). At fixed x, s1 ∝ 1/K₃ and f ∝ s1; there is no S_F in the evaluator. As the report says |
| 3. 0.65–0.75 decade; margins | reproduced: 0.6515 at the floor −0.10 row (interpolated between B's x 0.25 and 0.3) and 0.7501 at the front maximum; margins 2.58 / 2.40, 2.06 / 1.88, 1.72 / 1.54, 0.83–1.70 / 0.65–1.52. Their status is estimated, not FLOAT, through B₃ (m1). The M2 range's upper end, the 0.89 fall of 𝔰₁, bounds the pass-through by all three 𝔰₁ channels of eq:appc-budgets at fixed x, each term being at most linear in 𝔰₁ (if the c_𝔰 constants do not depend on K₃, which I did not check); the lower end, 0.02, bounds nothing |
| 4. cost model | optcost.py read in full; its arithmetic and every §4.3 cell I spot-checked reproduce from striptree2.json; unit costs agree with p1A's chunk metas (80 chunks, 20.45 CPU-s per cell, 15.9–55.1 per chunk). Two calendar figures do not reproduce (M5). Rerun under the cap on my census of the complete level 0 (2,880 cells, 96 chunks; about 30 CPU-s, 111 MB): A takes 8,200–10,448 cells and 179–228 CPU-h at c 64, 33,888–45,792 and 741–1,001 at c 16, 113,832–168,888 and 2,489–3,692 at c 8, within 3 % of §4.3; 'thr' adds 5,552–5,584, 10,384–10,568, 22,960–23,448 and 95,096–98,480 cells at c 64, 16, 8 and 4 (at c 4 'thr' does not complete). No decision moves. (A first rerun on 2,480 cells gave 1–5 % more; the complete census supersedes it.) |
| 4. what level 1 fixes | contraction.py (4f236cf4) on the first level-1 chunks: r, the median over strip parents of (largest own child k3)/(parent k3), gives c ≈ (1 − T/P)/(r − T/P) ≈ 1/r, since level 0's strip parents are ≥ 42,623 and T ≤ 3,100. With c the model predicts whether 'thr' completes by maxlev 5 (yes for c ≥ 8; at c 4 it leaves leaves at 27,900–28,500), how many cells 'thr' adds before DONE (about 5,600 at c 64, 10,600–10,800 at c 16, 23,400–23,900 at c 8, estimated) and A's cost (§4.3). Level 1 gives c at large excess only; the model's single c for all levels is first tested by level 2, whose parents start near ten times the threshold. contraction.py imports wpd from S/wpdp read only (bytecode off), and is safe to run on a copy. Measured since (g1/lev1b.py on level 1's first two chunks, 07:01 UTC): eight (1,1) parents at 2.2–10.8 times the threshold have largest children 2,702–5,831, 0.025–0.057 of the parent, none hot, so c is about 64 or more where the formula applies (estimated, T 2,450–3,100); level 1's parents do reach the range below ten times the threshold after all. The largest child grows about as the square root of the parent's k3. Level 1 is 2,560 cells in 80 chunks, about 7.5 hours on two workers: DONE.json may come on 13 or 14 Dec (estimated) |
| 5. decision rule | not usable as written (M2, M3, M4, M6), and blind to G's row constants (M7) |
| added: WP-G1's bands | g1/band.py on K3-DEC's census: each of WP-G1's twelve top rectangles is 0.127 neighbour row and 0.0026 hot row in v; the hot leaf's letters, entering through the sliver, carry 60–80 % of the excess in decades. Section on WP-G1 |
| added: R_ρ and R₀ in the evaluator | run RBG (code_fix/levelM_pf7c_rrow.py, both ×694 on the B line): f unchanged, ϱ_t down 2.62–2.77 decades at every x, never more than log₁₀ 694 = 2.84 |
| added: s_ρ and s_η0 in the evaluator (R-WP-F1) | run RBS (code_fix/levelM_pf7c_rs.py, s_ρ ×8.7 and s_η0 ×10⁵ on the B line): f and ϱ_t unchanged at all twelve x; rt3 3.18 decades above ϱ at x 0.95 (4.12 in RB); η₀^♯'s third term binds (−18.29 against −17.66), rt1 unchanged. Section on s_η0 |
| added: 𝒢^ρ with all four records | code_fix/grho.py on my copy after (2,2)'s record (written 06:14:11 UTC) was copied and checked: (2,2) 48.6703 → 1.9883; F = 2.3024, (2,1) |
| 6. procedure | two steps wrong (M4, m7), the stop route costs a level (m9), the S5 tolerance omits the element factor (m8); the post-DONE order matches R-WP-GF §8 |
| 7. incident | confirmed against dmesg, w0.log, w1.log and the owners' notes; nothing more of p1A's was lost |
| 8. files and md5s | every md5 in §9 matches the file; two figures in §1 and §4.3 are false (M1, M5) |

## Findings

### M (seven)

**M1. "The 288 hot leaves" (l.58).** At the 2,384 cells of §2.1 there are 272 hot leaves (80 + 80 + 80 + 32); at the
2,256 cells hotratio read there were 256 (l.192); at 2,480 now, 280; once level 0 is complete, 320. No census state gives
288. §3's "320 at level 0" (l.186) is that last, predicted figure and should say so.
*Fix:* 272 (computed), and mark 320 as predicted. Done in the fixed copy.

**M2. Rule (2)'s threshold, "log₁₀(2𝒢^ρ_22) ≤ 2.77, i.e. 𝒢^ρ_22 ≤ about 295, at the front max in the worst case"
(l.360).** It reproduces only as 4.881 − 0.86 − 0.75 − 0.5 = 2.77, with M2 taken as log₁₀(21,380/3,801) = 0.75, the
K₃ ratio against RC7cr's table. The rule itself (l.358–359) and §5 (l.323, the 0.83 margins) take the worst case as 0.89,
log₁₀(21,380/2,749.65) against the K₃ WP-PROV's H run kept. With 0.89:

- front maximum (ϱ_t −19.03945): log₁₀(2𝒢^ρ) ≤ −19.03945 + 23.92082 − 0.86 − 0.89 − 0.5 = **2.63**, 𝒢^ρ ≤ about 214;
- floor −0.10 row (ϱ_t −19.22148): **2.45**, 𝒢^ρ ≤ about 140.

A (2,2) factor in (2.63, 2.77] would keep B by the rule while the rule's own margin is under 0.5. The threshold also
applies to whichever element binds, not to (2,2) alone.
*Fix:* the rule in the fixed copy §6, with F the largest factor of the four.

**M3. Rule (2) cannot be evaluated at DONE.json as written (l.355–359).** Three of its inputs are not there:

- "The front row S5 will pick." S5 starts about 14 Dec 19:00–21:00 and takes 30–125 CPU-h (l.420–421); DONE is expected
  14–16 Dec (l.280), earlier if the contraction is large. The row is usually unknown at DONE.
- S_F 0.86 is WP-PROV's H run on element (1,1)'s level-0 letters, outer face only: partial, and a lower end of the full
  loss (R-SCOPE-W M1). The full S_F comes from G on all four elements, which needs the post-passes (R-WP-PROV's table,
  steps 1 and 6), 9–18 days after DONE. §7 forbids any retol "after step 2 has begun" (l.418). So the rule is read on a
  figure that can still grow, and the procedure then leaves no way to act if it does.
- There is no condition on f, although B's whole price is in f.

So the rule can keep B on a row that is not used, or on an S_F that later fails it.
*Fix:* read the rule at the row S5 has picked or, if S5 has not finished, at the worst row it may pick (by default the
floor −0.10 row); add the f condition; declare the rule provisional on S_F, hold finish until G has run on all four
elements, and allow a retol after the post-passes (R-WP-PROV step 4 adds levels after the post-passes in the same way
and reruns every addq). All in the fixed copy, §6 and §7.

**M4. §7 step 2 reads 𝒢^ρ "from RUN/gphi/el_*.json (the .gf files)" (l.386).** That glob matches seven batch
checkpoints, each a `done` dict of per-batch numbers with no 𝒢^ρ value in it. Three are pre-fix files with 8, 62 and 4
of 162 batches (el_1_2.json, el_2_1.json, el_2_2.json); (1,1) has no .gf.json; el_2_2.gf.json held 117 of 162 batches at
04:56 UTC and 124 at 05:10. A 𝒢^ρ reduced by hand from these can be partial, hence low, and a low factor passes B
wrongly. The record is store/gphi/el_i_j.npz, meta `grho_up6`, checked against its .sha256; cmd_next (wpd.py l.615–618)
counts an element done only by that file. DONE.json can be written while worker 0 is still on 𝒢^Φ (2,2); the workers
then keep running until all four records are complete, so step 0's check that both have exited also guards completeness,
unless a worker stopped some other way. *Fix:* read the four store records after the sha256 check, and wait if one is
missing. S/rk3dec/code_fix/grho.py (md5 5e904c93) does this, read only, and exits 2 unless all four are present and
complete. On my copy it gives (1,1) 10.5557 → 1.3245, (1,2) 5.59207 → 1.0486, (2,1) 100.323 → 2.3024 and, since 06:14:11
UTC, (2,2) 48.6703 → 1.9883, so F = 2.3024.

**M5. Calendar of A (l.282–283): "A ends 36–55 days after DONE at c 16 … or 14–20 days at c 64".** On the report's own
sequence (the retol's letters on two workers, then serial post-passes over 2,880 + 'thr' + retol cells, 58.2 s each) and
its own striptree2.json, A ends 35.9–45.7 days after DONE at c 16 and 12.0–13.9 at c 64. The c 8 figure, 110–154,
reproduces, and so do the side finding's 9.1–9.2 / 17.7–18.0 / 68.6–70.7 days. No decision changes; the figures are
false.
*Fix:* 36–46 and 12–14 days. Done in the fixed copy.

**M6. Rule (3) has no exit, and reads c where it does not apply (l.361–363).**

- "K₃ ≤ 2,749.65·10^g": no tolerance takes K₃ below the true sup, about L = 3,791 on the record's provisional
  background (§2.4), and A leaves up to 4,095. For g < 0.14 no option meets the rule; for g < 0.17 only an option tighter
  than A would. The rule says nothing about that case.
- It aims at no M2 pass-through at all, where only the 0.5 margin is needed.
- "The contraction measured on level 1": level 1's parents sit at 2 to 1,220 times the threshold. §3 itself says the
  retol phase needs the contraction between 21,332 and about 4,100, over a true value of 2,500–3,100 (l.209–211); only
  the deepest 'thr' levels have parents there.

So the rule can send the run into a retol that cannot pass, priced on a contraction from the wrong range.
*Fix:* rule items 3 and 4 of the fixed copy's §6: take the loosest tolerance for which the margin and f conditions hold
with M = max(0, log₁₀(K₃_tol/2,749.65) − g); if none does down to 0.08, change the row or refine F and G, not A; read c
from contraction.py over every level, strip parents below ten times the threshold, as c ≈ (1 − T/P)/(r − T/P).

**M7. The rule's ϱ_t rests on the case file's row constants and the evaluator's s_ρ (l.355–359; §5's evaluator runs).**
Not an error K3-DEC could have avoided: WP-G1's figures came after the report. The evaluator's R_ρ and R₀ are its own
tables (levelM_pf7c.py l.2706), which match the case file (1DA_form_cr1.json at θ 0.6875: R_rho 1.65172e15, R_0
2.35164e14). In the chain H will run on G's values instead (WP-G1 §4 item 4, `rowc.py hconv`; R-WP-G1 §5). R_ρ enters
ϱ_t through rt2 = log((r/2)/(R_ρ + r_Mρ)) (l.2765–2767), so ϱ_t falls by up to log₁₀ of the ratio q_ρ: with R_ρ and R₀
both ×694 (WP-G1's store-over-stub ratio of Φ) I measured 2.62–2.77 decades on the B line, f unchanged (run RBG). G's
R_ρ is 3.54 times the case file's on the stub per cell and 13.7 times factored, the form rowc carries (WP-G1 §3, FLOAT),
before any excess of the store; on the 69-chunk level-0 store it is 9,530 times, factored. B's item-1 margins, 0.83 at
the front maximum and 0.65 at the floor row, give 0.33 and 0.15 decade before the 0.5 margin is touched. So the rule as
written can keep B (or choose A) where the chain's own ϱ_t leaves no 0.5 margin. s_ρ enters the same way through rt3 =
log(𝔰₁/(4 s_ρ)), and R-WP-F1 puts H's s_ρ at 8.7 times the evaluator's stub; on the θ 11/16 B line that does not bind
(run RBS), but it is an input the rule must carry. *Fix:* inputs q_ρ and q₀ (G's R_ρ and R₀ over the case file's, in the
form H takes) and q_s (H's s_ρ over the stub); item 1 read with them, without a rerun if log₁₀ q_ρ ≤ m₁ − 0.5 and q_s ≤
8.7 at θ 11/16, else with code_fix/levelM_pf7c_rs.py through eval/scrS.sh; item 2a for η₀^♯, conditional on s_η0; a
provisional G run on a copy in step 2 and the definitive one at step 5.9. Fixed copy §6, §7 and §8 item 7; thresholds in
the section on WP-G1 below.

### m (ten)

**m1. Margins labelled FLOAT (l.85, l.317).** The margin is ϱ_t − log₁₀(2𝒢^ρ) − log₁₀ B₃, and B₃ ≈ 1.2·10⁻²⁴ is
R-PREFLIGHT's estimate (R-PREFLIGHT l.587–588). So the margins are estimated. *Fix:* label them estimated (fixed copy).

**m2. "The θ 11/16 figure is firm to 0.13 %" (l.198) and 21,350–21,380 (l.195).** The ratio k3(11/16, 3·10⁻⁴)/k3(11/16,
10⁻⁴) from the stored letters is 1.0010 on every hot leaf and 1.0023–1.0041 on the non-hot ones (2,416 cells); the
spread is 0.31 %, and the descendants' ratio is unmeasured. *Fix:* "about 0.3 %", 21,350–21,420 (fixed copy).

**m3. B's K₃ at θ 5/8 (l.194, l.334).** "55,200–56,000" rests on median ratios of the hot leaves (2.59 for those under
ten times the threshold, K3-DEC's NOTES at 03:30), but the largest is 2.848, so K₃ may reach 60,750 and the θ 0.625 rows
lose 0.80–1.04 decade of f, not 0.80–1.00. *Fix:* fixed copy.

**m4. "Intermediate tolerances cost nearly as much as A" (l.83; again l.349–350).** §4.3 contradicts it: at c 16, 4.0
costs 2–3 % of A's cells, 2.0 14–18 %, 0.8 36–43 %; only 0.25 and below cost most of A (69–77 %). *Fix:* fixed copy.

**m5. "Passes A needs" and --maxlev (l.251–257, l.397).** The column is read off the per-depth table, not computed.
wpd counts refine iterations, not depth: a retol's children of a refined leaf of any level land in level last + 1
(cmd_refine l.722–731). striptree2 caps a retol at depth 8, wpd at --maxlev iterations. The two agree only while every
chain ends before depth 8, as in the model for c ≥ 8. *Fix:* say so (fixed copy, after the §4.2 table).

**m6. (2,2) (l.130–131, l.275, l.430).** The projection "7,000–7,400" is refuted: chunk 81 gives 8,246.57 = 2.175 L,
because (2,2)'s ratio to (2,1) rises with t (1.069, 1.038, 1.076, 1.134, 1.215 at t rows 0–4). On the complete level 0
(2,880 cells, read at 06:58 UTC) 8,246.57 is still the cover's largest non-hot value, and the non-hot counts are: above L
129, 1.05 L 102, 1.08 L 94, 1.25 L 41, 1.5 L 7, 1.8 L 3, 2 L 1 ((2,1) 70 and (2,2) 59 above L; (1,1) and (1,2) none).
The 0.8 row's "6,789–6,824 (or (2,2)'s, about 7,000+)" is also wrong as a K₃: a completed 0.8 pass leaves at most
6,824.25 and refines (2,2)'s cells above it. Under B nothing changes; the 0.8 and 1.0 rows cost a little more. *Fix:*
fixed copy.

**m7. §7 step 0: "No claims/L* or claims/refine_* directories" (l.372).** claims/L00 and claims/gphi exist as empty
directories and stay, so the check never passes as written. The launcher's own test is directories named c?????,
refine_L?? or el_*_* under claims/ (wpd_run.sh 5ddaf2fa l.41). *Fix:* use that find command (fixed copy).

**m8. S5's tail tolerance −20.8 (l.421–423).** S5's certificates are held against the element targets ϱ_ij =
ϱ_t/(2𝒢^ρ_ij) (eq:appc-target, P-APPC2 l.1216), so a tolerance on B^ϱ_ij must sit below ϱ_t − F − S_F − M2: about −23.3
at the floor −0.10 row with (2,1) binding, −23.1 at the front maximum, lower again by any excess of the binding factor
or of the full S_F. Even against the case target, the floor row gives −21.0, not −20.8. Too high a tolerance costs an S5
rerun (R-SCOPE-W m6), not a wrong certificate. *Fix:* fixed copy §7.

**m9. §7 step 4's stop (l.400–403).** "If hot stops falling … stop cleanly" acts inside a level. A stop there saves
nothing: after the retol back to 'thr', the pending chunks of the level already written are still handed out and computed
before the next refine, and wpd has no removal. At c ≤ 8 such a level can hold tens of thousands of cells. *Fix:* raise
--maxlev one level at a time (`retol RUN tol --maxlev last+1`, resume, read refine.log at each DONE.json, repeat); then a
stop between levels costs nothing (fixed copy §7 step 4). The same applies to step 1's `--maxlev 7`.

**m10. Order of step 1a against R-WP-PROV (l.374–379).** R-WP-PROV's table makes its step 1 (the post-pass installs) the
precondition of 1a. K3-DEC runs 1a first, which is right (no retol may overlap an addq, R-WP-CPL M3), but does not say
it departs from the table. A coordinator following R-WP-PROV would retol after the installs. *Fix:* say so (fixed copy).

### n (seven)

- n1. l.146: "(3,938.9, 4,018.4]" has its brackets the wrong way; the count is 34 for a threshold in [3,938.87,
  4,018.38).
- n2. l.95: the 224 (2,2) cells are t rows 0–2 complete and t row 3's σ row 0, not "t rows 0–2 partly".
- n3. Each retol replaces DONE.json.tol_<old> (os.replace, wpd.py l.744–746), so step 1a followed by step 4 keeps only
  the last 'thr' DONE record; refine.log and config.json's tol_history keep the content. Worth one line in §7.
- n4. §7's commands carry none of the job rules (oom_score_adj 800, autogroup, nice, thread variables); R-WP-CPL's recipe
  does. The fixed copy states them once.
- n5. pgrep '[w]pd.py .*p1A' also matches read-only jobs on copies whose path contains p1A (S/k3dec/p1Acopy, S/rscopep's
  p1Acopy); a false positive only delays.
- n6. l.192: the hot-leaf ratios come from the 2,256-cell census (256 hot leaves); the census tables are at 2,384. Say
  which.
- n7. l.223: "p1A's chunks run 16–25 (computed)" is the bulk, not the range: the 80 chunk metas give 15.9–55.1 CPU-s per
  cell, median 19.8, mean 20.45, so the 20.5 used stands.

## What I ran

All jobs under tools/j.sh (autogroup 10, oom_score_adj 800, ulimit -v 2500000, refuse at ≤ 4,000 MB available, one
thread, no bytecode, timeout, nice 19), one at a time.

| job | CPU | peak | output |
|---|---|---|---|
| tools/cpy.py, cpy2.py: copy complete chunks (sha256 checked before and after) | < 5 s | small | copy/ (all 96 L00 chunks, L00, L01 and its chunks c0 and c1, all four gphi records) |
| tools/cen.py: census and k3 recomputation, 80, 82 and 96 chunks | about 26–40 s each | < 300 MB | cen.json 97608634, cen.npz 597ca9c0 (2,880 cells; the 80- and 82-chunk runs kept as cen_80.*, cen_82.*) |
| tools/mktab.py: K3_B table from L0/1791's letters | < 10 s | small | eval/K3_B.json 3dc806cd, equal to K3-DEC's K3_Bhigh to 1.6·10⁻⁹ |
| tools/xmatch_k3dec.py on K3-DEC's Bhighr and RC7cr | < 2 s | small | reproduces §5's table |
| eval/scr.sh B 0.6875 0.8 RB (K₃ 21,380.24) | about 4.1 CPU-min (34.5 min wall) | 1,056 MB | eval/levelV_s1_4_-2.0_vq_dDK_RB.json 556a9ad6 |
| eval/scr.sh L 0.6875 0.8 RL (K₃ 3,801.29, the control) | about 4.2 CPU-min (31.6 min wall) | 1,057 MB | eval/levelV_s1_4_-2.0_vq_dDK_RL.json 6b333af5 |
| tools/xmatch_k3dec.py: RC7cr against RB and RL, Bhighr against RB | < 2 s each | small | eval/xm_RC7cr_RB.txt 9f1fd0b4, xm_RC7cr_RL.txt 0deb189c, xm_Bhighr_RB.txt 8de3be81 |
| eval/scrG.sh B 0.6875 0.8 RBG 694 694 (code_fix/levelM_pf7c_rrow.py 8c6918a6: R_ρ and R₀ ×694, K₃ 21,380.24) | about 4 CPU-min (34.4 min wall) | 1,056 MB | eval/levelV_s1_4_-2.0_vq_dDK_RBG.json ceb0af9a; eval/xm_RB_RBG.txt 32b039bf |
| g1/band.py: the level-0 cells under WP-G1's twelve top rectangles | < 2 s | small | g1/band.json f239aab1 |
| eval/scrS.sh B 0.6875 0.8 RBS 1 1 8.7 1e5 (code_fix/levelM_pf7c_rs.py d00b16d0: s_ρ ×8.7, s_η0 ×10⁵, K₃ 21,380.24) | about 4 CPU-min (26.2 min wall) | about 1,056 MB | eval/levelV_s1_4_-2.0_vq_dDK_RBS.json c1f997a5; eval/xm_RB_RBS.txt ca4316ba |
| g1/lev1.py, g1/lev1b.py: level 1's first two chunks against their parents | < 2 s each | small | g1/lev1.json caddf483 |
| model/conv.py, striptree2_rk.py, optcost_rk.py (K3-DEC's model, my census of 2,880 cells) | about 30 CPU-s | 111 MB | model/census_rk.npz dffbf67b, striptree2_rk.json 4bf889d0, optcost_rk.json c8b0b918 (the 2,480-cell run kept as model/82_*) |
| tools/geo.py, tools/reg.py, code_fix/grho.py | < 5 s | small | geometry of the strip, row tables, the 𝒢^ρ reader |

I did not run anything against S/wpdp/runs/p1A, wrote nothing under S/wpdp, and signalled no process. My first copy run
(tools/cpy.py) also copied config.json and chunks.log, both files the brief lets me read, into S/rk3dec/copy; cpy2.py
copies only levels and chunks.

## The incident (§0)

Confirmed. dmesg shows exactly seven kills between 02:21:45.7 and 02:22:02: 6595 (p1A worker 1, chunk L0/67,
oom_score_adj 800), 2066, 18116, 31907 (p1A worker 0, 𝒢^Φ (2,2)), 2332, 6158, and 9615 (adj 0, 11.5 GB), as the table
has them. w1.log: c00067 was retried and complete at 02:31:20. w0.log: 𝒢^Φ (2,2) resumed at batch 19, batch 18 having
been done at 1,355 s, so about a minute of CPU was lost there. p1A lost about 8 CPU-minutes in all (the report says
about 9, estimated); nothing else of p1A's was lost, and its workers and the reference rerun survived. wpprov2's NOTES
l.131 (WL2 lost at 864.7 CPU-s, level 18 of 21) and wpe2's NOTES l.52 (c27 rerun) agree with the table. One error is not
K3-DEC's: wpi's NOTES l.64 claims 31907 as wpi's scan; by w0.log it is p1A's 𝒢^Φ, and wpi's scan is 2332.

## WP-G1's R₀ bands and R-WP-G1's answer (the coordinator's two added questions)

The questions, sent during the review. First: WP-G1 (notes/reports/WP-G1.md, §3; md5 0dc97a23 when asked, d8a1c514 now,
since it carries R-WP-G1's corrections) finds G's row constant R₀ about 600 times its stub value on p1A's level-0 store,
all of it in v ∈ [1.74, 1.87] and [2.13, 2.26], u from −4.6 to −2.0, x pieces in [−0.25, 0.125]. Are those the hot cells
'thr' refines, or their neighbours, and must the rule at DONE.json test R₀ (or η₀^♯) after refinement? Second: do I agree
with R-WP-G1's answer (S/reader/reviews/R-WP-G1.md, 68563fab, §3 item 4 and §4), and should the rule carry an R₀/η₀^♯
test, with what threshold?

**Where the bands are.** WP-G1's twelve top rectangles (S/wpg1/out/diag_store.json, 3f4896ac) are cells of the stub's
grid, with v edges 1.73953–1.86927 and 2.13073–2.26047. The level-0 σ rows are 0.17083 wide in v (cen.npz):

| element side | σ row | v | hot |
|---|---|---|---|
| (x,1) | 7 | [1.69583, 1.86667] | no |
| (x,1) | 8 | [1.86667, 2.03750] | yes (every cell) |
| (x,2) | 0 | [1.96250, 2.13333] | yes (every cell) |
| (x,2) | 1 | [2.13333, 2.30417] | no |

So each band rectangle lies across the boundary between a hot row and its neighbour: 0.127 of its 0.130 in v is in the
neighbour row (σ row 7 of (x,1), σ row 1 of (x,2)), and a sliver of 0.0026 is in the hot row. The blend strip itself is
[c − d, c + d] = [1.9625, 2.0375] (prodbg.py: c = 2, d = 3/80; the blend χ is a function of (v − (c − d))/(2d)), and
the hot rows are hot because each holds it whole in one σ-half. 1.8769 and 2.1231 are the edges of the two elements'
chart boxes (prodbg's VLAY), not of the strip.

**What G takes on such a rectangle.** WP-PROV2's store provider, which G uses (S/wpg1/code/vendor/prov/storeprov.py,
enclose_parts), gives each (rectangle, x piece) "the max (upper) … over the kept leaves meeting the piece". A leaf meets
the rectangle if it overlaps it at all, so the sliver brings the hot cell in, and its letters set the value.

**Measured (g1/band.py on K3-DEC's census.npz 0941c0d5, which carries each cell's u, v and letters; g1/band.json
f239aab1).** Each of the twelve rectangles meets exactly two kinds of level-0 cell: neighbour-row cells (k3 1,569–5,627,
0.41–1.48 L) over 0.127 of its height, and hot cells (k3 3.6·10⁵–1.25·10⁷) over the 0.0026 sliver:

| letter | hot over neighbour (decades) | WP-G1's store over stub, same rectangle | rest: neighbour over stub |
|---|---|---|---|
| L3 (Lk3) | 4.34–4.78 | 5.51–6.10 | 0.93–1.36 |
| LR3 | 4.31–4.83 | 5.20–5.77 | 0.7–1.0 |
| L2 (Lk2) | 2.86–3.43 | 3.72–4.25 | 0.7–0.9 |
| L1 (Lk1) | 1.37–1.91 | 2.11–2.62 | 0.60–0.84 |
| LR0 | 0.19–0.50 | 0.31–0.68 | 0.1–0.2 |

So most of the excess (60–80 % of it in decades, more at the higher orders) is the hot cell brought in by the sliver; the
rest is the neighbour cells' own level-0 enclosures, which no 'thr' refine touches (their largest k3 is 8,246.57, at
(2,2)). The rectangles are in (2,1) (x ≤ 0, u −3.8 to −2.0) and (1,2) (x ≥ 0, u −7.1 to −4.2). WP-G1's copy held c0–c68
only, so (2,2) and the end of (2,1)'s x ≥ 0 side fell back to the stub there. Why G's cells inside [1.86927, 2.13073],
which hold the strip, show no growth is not measured; a likely reason is that the stub's own letters are largest there,
so the ratio stays small.

**What 'thr' does to them.** 'thr' refines every hot leaf, bisecting it in t, σ and x (wpd.py bisect, l.146–157). At
level 1 the children that meet the slivers are the σ-halves away from the strip, (x,1) v [1.86667, 1.95208] and (x,2)
v [2.04792, 2.13333]: 0.0104 from the strip, holding no strip point. Their letters are min(own enclosure, parent's)
(wpd.py cmd_work l.567–570), so they can only fall, and they are hot again only if their own k3 is. So R-WP-G1's model B
("the leaves G's hot cells meet no longer contain strip points") holds from the first refine, not from level 5 as
R-WP-G1 estimates from the chart-box edges.

**Measured at level 1** (g1/lev1.py on p1A's first two level-1 chunks, complete at 07:01 UTC and copied with their
sha256; g1/lev1.json caddf483). Of the 64 children of eight (1,1) hot parents (k3 47,067–230,519), the 32 that hold no
strip point have every letter at or below the neighbour-row cell's at the same (t, x): L3 0.27–1.06 decades below, L1
0.09–0.22, LR0 0.03–0.11. Against their parents they fell 5.3–5.8 decades on L3, and their k3 is 1,269–1,326. So the
excess G's band cells take through the slivers is gone at the first refine, as model B says, and those leaves are not
refined again. These are (1,1)'s children, not those of (2,1) and (1,2), where WP-G1's bands are; the geometry is the
same, and the first chunks of (1,2) and (2,1) come about two and four hours later (estimated). The children that meet
the strip fell 1.35–1.45 decades on every letter of order 1 to 3 and stay 3.3–3.8 decades above the neighbour on L3;
their k3 is 2,468–5,831, none hot. Their largest grows with the parent's k3 roughly as its square root (2,702 at 47,067,
5,831 at 230,519; g1/lev1b.py 3d11f943), so the children of the largest parents (up to 2.6·10⁷) may stay hot
(estimated).

**Where R₀ and R_ρ enter the decision.** In the evaluator (levelM_pf7c.py 265be42a l.2765–2767),
η₀^♯ = min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/e^les) and ϱ = min(rt1, rt2, rt3) with rt2 = log((r/2)/(R_ρ + r_Mρ)), over the
budget r. R_ρ is a term of ϱ_t itself; R₀ sets η₀^♯ where the middle term binds. The evaluator's R_ρ and R₀ are its own
tables (e['Rrho'], e['R0'], l.2706), which match the case file (1DA_form_cr1.json at θ 0.6875: R_rho 1.65172e15, R_0
2.35164e14; the rule's best record on my B run has R₀ ≈ 2.27e14). On that run the rule's best point has ϱ set by rt2
(by = 1) and η₀^♯ by the middle term, log₁₀ η₀^♯ = −17.66 at r = 0.001.

**Measured: R_ρ and R₀ scaled alone (run RBG).** S/rk3dec/code_fix/levelM_pf7c_rrow.py (8c6918a6) is the evaluator with
two factors, PF_RRHO and PF_RR0, applied to R_ρ and R₀ and to nothing else. On the B line (θ 0.6875, split 0.8, K₃
21,380.24) with both at 694, WP-G1's store-over-stub ratio of Φ (eval/levelV_s1_4_-2.0_vq_dDK_RBG.json ceb0af9a,
eval/xm_RB_RBG.txt 32b039bf):

- f is unchanged at all twelve x;
- ϱ_t falls by 2.77 decades at x 0.005, 2.74 at 0.2, 2.72 at 0.3 and 2.62 at 0.95, against log₁₀ 694 = 2.84;
- the rule's best point moves to r = 0.003, still with rt2 binding, and log₁₀ η₀^♯ falls from −17.66 to −20.03 (2.84 less
  log₁₀ 3, the larger r).

The evaluator's r list is {0.001, 0.003} (runR.sh, RB=0.001,0.003, the case row's r), so it cannot move r further; a
larger budget r would change the case row and was not run. So, as measured and as rt2's form gives (if R_ρ enters ϱ only
through rt2 and R₀ only through η₀^♯, as at l.2765–2767; I did not trace every use), **ϱ_t(q_ρ) ≥ ϱ_t(1) − log₁₀ q_ρ**:
the K₃-independent part of the margin falls by up to log₁₀ q_ρ, and K₃ does not change that.

**Which R_ρ the chain uses.** WP-G1 §4 item 4: `rowc.py hconv` writes G's R_ρ and R₀ into a copy of the case file, and
R-WP-G1 §5 runs H on that copy. So the ratio that counts is G's value against the case file's, not G's store against G's
stub. G's looseness on the stub is part of it (WP-G1 §3, all FLOAT):

| R_ρ, R₀ from G | q_ρ = R_ρ/1.65172e15 | q₀ = R₀/2.35164e14 | η₀^♯ middle term, r 0.001 |
|---|---|---|---|
| case file (H unchanged) | 1 | 1 | 2.13e-18 |
| stub, per cell | 3.54 (0.55 decade) | 4.68 | 4.54e-19 |
| stub, factored (what rowc carries) | 13.7 (1.14) | 7.87 | 2.70e-19 |
| level-0 store, factored (69 chunks) | 9,530 (3.98) | 5,467 | 3.89e-22 |
| level-0 store, per cell (69 chunks) | not run | 2,791 | 7.62e-22 |

**Answer.**

*The bands.* They are not the hot cells but the stub cells that straddle the hot rows' outer edges: 0.127 of each
rectangle's height is neighbour row, and the hot cell enters through a 0.0026 sliver because the store provider takes the
max over every leaf the piece meets. 'thr' refines the hot cells, and on the first level-1 chunks the children along the
slivers fall to or below the neighbour rows at the first refine (measured on (1,1)), so it removes the larger part
(60–80 % in decades) there. It leaves the neighbour rows' own excess (0.9–1.4 decades at order 3, 0.6–0.8 at order 1,
0.1–0.2 at LR0) and G's own looseness on the stub. How much of R₀'s 2.78–2.84 decades that leaves is not measured;
scaling the residual letters as the total does gives very roughly 3–8 times G's stub (estimated). A would also refine
the neighbour-row cells above 1.08 L (the band neighbours reach k3 5,627, and (2,2)'s 8,247), so it would cut part of
that residual too; by how much is not measured either.

*Where I agree with R-WP-G1.*
- The hot letters sit on the blend-strip σ rows, the same leaves as K3-DEC's hot leaves, and G meets them along a sliver
  of about 0.0026; 'thr' refines exactly those leaves. Measured here the same way (band.json). The count is 272 at the
  2,384 cells of K3-DEC §2 and 320 at complete level 0, not 288 (M1).
- η₀^♯'s middle term binds (on my B run as on the case row), and G's 4.7 times on the stub stays whatever the store does.
- A tighter K₃ tolerance is not the targeted remedy; the remedies are a named refinement driven by b₀ₒ (WP-PROV2 step 4)
  or a sharper G.

*Where I do not.*
- The strip edges are not 1.8769 and 2.1231 but 1.9625 and 2.0375. So model B's condition holds at level 1, not level 5;
  the leaves along the slivers stop being refined there, and on the first level-1 chunks their letters are already at
  or below the neighbour rows'. Model A's five levels of contraction do not apply to them.
- Model B's floor, "G's stub level", leaves out the neighbour rows' own excess, which I measure at 0.6–1.4 decades on
  the letters that drive R₀.
- Aligning G's cell edges at v 1.8667 and 2.1334 would only isolate a hot level-0 leaf in one thin G cell, which still
  takes its max. It helps only if G's integral weights a cell by its measure, and after 'thr' the leaves there are no
  longer the hot ones anyway.
- The test belongs on R_ρ first, not R₀, and its threshold is not "10 times the stub". R_ρ enters ϱ_t, the quantity the
  rule's margin is made of: at 694 times, ϱ_t fell 2.6–2.8 decades, beyond any margin B or A has. R₀ enters only η₀^♯,
  whose binding term does not depend on K₃ (with the case file's s_η0; the next section takes s_η0 up), so it cannot
  decide between B and A; it matters only to η₀ ≤ η₀^♯
  (lem:appc-data), where S-DATA puts η₀ near 10⁻³¹ (estimated), 9 decades below η₀^♯ even on the level-0 store.

*Should the rule carry the test, and its threshold.* Yes, and on R_ρ as well as R₀. With q_ρ and q₀ G's values on a copy
of the store at DONE over the case file's, in the form H will take:

1. Item 1 reads ϱ_t with R_ρ times q_ρ. Without a rerun it holds if log₁₀ q_ρ ≤ m₁ − 0.5, m₁ being item 1's margin at
   q_ρ = 1. On the present inputs (F 2.3024, S 0.86, M 0.89): **q_ρ ≤ 2.1 at the front maximum and ≤ 1.4 at the floor
   −0.10 row under B; under A (M 0.17) ≤ 11 and ≤ 7.4.** A lower M from the H run multiplies each bound by 10^(0.89 − M).
   Past the bound, rerun the evaluator with q_ρ and q₀ (scrG.sh), which may recover up to 0.08 of log₁₀ q_ρ.
2. Item 2a: log₁₀ η₀^♯(q₀) ≥ log₁₀ η₀ + 0.5, with η₀ lem:appc-data's enclosure (S-DATA's estimate until it is computed),
   and η₀^♯(q₀) ≥ η₀^♯(1)/q₀. On S-DATA's estimate it holds for q₀ up to about 10¹³; it is a check, not a B/A criterion,
   while s_η0 is the case file's (next section).

On G's present figures this matters before any store excess. G's stub alone gives q_ρ 3.54 per cell and 13.7 factored.
Per cell, B keeps the floor row only if the H run brings M to 0.49 or less (the front maximum, 0.67 or less), and A keeps
both rows. Factored, B never keeps the floor row, and A keeps it at no M either (0.40 at M = 0): the rule's exit applies
(change the row, or refine F and G). Add a residual of 3–8 times after 'thr' (q_ρ 11–28 per cell) and the floor row
passes for neither option unless the H run brings M to about 0, where B and A meet (bound 11). So the H run's M and
the choice between G's per-cell and factored R_ρ are now decisions that precede the K₃ decision, and both belong before
DONE. These figures are estimated: the stub values are FLOAT, the residual is not
measured, and the rule's margins rest on B₃'s estimate.

## s_η0, s_ρ and the Σ^Π clamp (the coordinator's third added question)

The question: R-WP-F1 (notes/reviews/R-WP-F1.md, 3e10ab79) finds (a) s_ρ = 3.586·10¹⁰ with the text's k₁, 8.7 times the
evaluator's stub 4.109·10⁹ (FLOAT); (b) no producer for s_η0, so η₀^♯ has no proved lower bound (WP-F2 has started on
it); (c) Σ^Π failing closed on store-served cells, a NaN that a clamp at 0 removes. Does the rule at DONE.json, B or a
retol, depend on s_η0, through η₀^♯ or otherwise; and if so, must it wait for WP-F2?

**Where s_η0 enters the evaluator.** Once: η₀^♯ = min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/e^les) with e^les = 4 s_η0
(levelM_pf7c.py 265be42a l.2767; les from the C_s0 tables, l.2416–2422). η₀^♯ then enters one place:
rt1 = log(1 − split) + log ε − log(c_r·cvr + e_Mc·η₀^♯) (l.2780), in a denominator, so a larger s_η0 can only raise rt1.
f = log split + log ε − log conv (l.2778) has no η₀^♯, nor have rt2 and rt3. In the rule records of my B runs e_Mc·η₀^♯
is 5·10⁻¹² of c_r·cvr (RB, x 0.95), 1·10⁻¹² (RBS, x 0.95) and 7·10⁻¹⁴ (RBG, x 0.3), so η₀^♯ moves rt1 by about one part
in 10¹¹.

**Measured (run RBS).** To test this rather than argue it, I reran the B line (θ 0.6875, split 0.8, K₃ 21,380.24) with
s_ρ multiplied by 8.7 (R-WP-F1's (a)) and s_η0 by 10⁵, through code_fix/levelM_pf7c_rs.py (d00b16d0). It is
levelM_pf7c_rrow.py with two factors, PF_SRHO and PF_SETA0, added to the evaluator's log s_ρ and log s_η0 terms (lrs_ and
les_) and nothing else; driver eval/scrS.sh (1d990693). Output eval/levelV_s1_4_-2.0_vq_dDK_RBS.json (c1f997a5),
compared with RB in eval/xm_RB_RBS.txt (ca4316ba); about 4 CPU-min, 26.2 min wall. f and ϱ_t are identical to RB's at
all twelve x (difference 0.0000). In the rule record (x 0.95) the third term of η₀^♯ now binds: log₁₀ η₀^♯ falls from
−17.66 to −18.29, and rt1 stays at −19.4310 to the last digit printed. rt3 falls from −15.586 to −16.526, still 3.18
decades above ϱ there (it was 4.12).

**Answer on s_η0.** The rule's decision between B and a retol, items 1 and 2, does not depend on s_η0: ϱ_t and f do not
contain it (beyond the negligible and favourable term above). s_η0 enters only item 2a, the data condition η₀ ≤ η₀^♯
(lem:appc-data), and there it can couple to K₃. Once the third term binds, η₀^♯ = 𝔰₁/(4 s_η0), and 𝔰₁ is proportional to
1/K₃ at fixed x (l.2671–2680), so B's η₀^♯ is then 0.72–0.75 decade below A's. The third term binds when
s_η0 > 𝔰₁/(4 · 2.13·10⁻¹⁸) with the case file's R₀: on the B line's own 𝔰₁ that is 4.4·10¹⁰ at the front maximum
(x 0.005, 𝔰₁ 3.74·10⁻⁷) and 2.6·10¹² at the floor row (x 0.3, 2.25·10⁻⁵), 130 and 7,900 times the stub's 3.33·10⁸.
R-WP-F1's 2.71·10⁹ uses R-SCOPE-W's maxlev 𝔰₁, 5,040 times below the model's and below any 𝔰₁ on the B line. With G's
larger R₀ the middle term is smaller and the third binds later.

Binding is not failing. 2a fails only if 𝔰₁/(4 s_η0) < 10^0.5·η₀, that is s_η0 > 𝔰₁/(4·10^0.5·η₀). With S-DATA's
η₀ ≈ 10⁻³¹ (estimated), that bound is 3·10²³ at the front maximum and 1.8·10²² even at R-SCOPE-W's maxlev 𝔰₁: 13 to 15
decades above the stub.

So the rule need not wait for WP-F2. It can be applied at DONE with 2a in conditional form: keep B (or the chosen
tolerance) subject to s_η0 ≤ 𝔰₁(r)/(4·10^0.5·η₀), and check that one inequality when WP-F2 gives s_η0. If WP-F2's s_η0
were above it, 2a would become a K₃ criterion. A retol to tol then raises η₀^♯ by log₁₀(K₃_B/K₃_tol), and item 3 takes
the loosest tolerance at which 2a holds too. Before 2a is a proof, it also needs lem:appc-data's enclosure of η₀ in place
of S-DATA's estimate; that is pending:computational-appc-data-1a, not WP-F2.

**s_ρ (R-WP-F1's (a)).** s_ρ does enter the decision. rt3 = log(𝔰₁/(4 s_ρ)) (l.2768) is one of ϱ's three terms, and it
falls with K₃ through 𝔰₁. On the B line rt3 stands 4.12 decades above ϱ at x 0.95 (RB's rule record) and 3.30 at x 0.3
(RBG's); the evaluator does not record it at the front maximum. RBS settles it for the B line at θ 11/16: with s_ρ ×8.7,
ϱ_t and f are unchanged at all twelve x, the front maximum included, so rt3 stays above ϱ everywhere on the line (by
3.18 decades at x 0.95; at the front maximum by an amount the evaluator does not print). It is not settled for the θ 5/8
rows, where K₃ reaches 60,750 and 𝔰₁ is about 2.8 times smaller, which puts rt3 about 0.45 decade lower (estimated, not
run). So item 1 reads ϱ_t with s_ρ as H will take it (H takes s_ρ from F1c's cinf_k.json, R-WP-F1 l.463): q_s =
s_ρ/4.109·10⁹, through PF_SRHO in code_fix/levelM_pf7c_rs.py (d00b16d0) and eval/scrS.sh (1d990693). R-WP-F1's cheapest
sound narrowing, an upper end of R per cell in PORT-B (about 175 CPU-s), lowers q_s if it is run before DONE.

**Σ^Π (R-WP-F1's (c)).** Not an input of the rule. It matters to the runs that feed the rule's inputs on store cells,
F's at step 5.9 and anything else that evaluates Σ^Π there. They need the clamped provider once R-WP-PROV2 has installed
it, or they fail closed.

## The decision rule at DONE.json (for the coordinator)

This is §6 of the fixed copy.

**Preconditions** (read the rule only when all hold):

- (a) DONE.json has `complete: true` and the last refine.log line `hot: 0`; otherwise step 1 below.
- (b) Both workers have exited; no directory c?????, refine_L?? or el_*_* under claims/.
- (c) All four store/gphi/el_i_j.npz present and equal to their .sha256 (`code_fix/grho.py` exits 0). DONE.json can come
  first; then wait. All four are in since (2,2)'s was written at 06:14:11 UTC; F = 2.3024.
- (d) The owner's `wpd.py verify` reports no missing chunk.

**Inputs:**

- K₃(θ) = `wpd.py k3at RUN 1A --sb 3e-4 --mu 1e-5 --theta θ` at each candidate row's θ (PROVED, as stored).
- F = the largest log₁₀(2·grho_up6) of the four elements (PROVED, as stored): 2.3024, (2,1).
- q_ρ, q₀ = G's R_ρ and R₀ on a copy of the store at DONE, in the form H will take (factored unless H is given per-cell
  rows), over the case file's 1.65172e15 and 2.35164e14; 1 if H keeps the case file's (FLOAT).
- q_s = the s_ρ H will take (F1c's cinf_k.json, R-WP-F1 l.463) over the evaluator's 4.109·10⁹: 8.7 on R-WP-F1's
  3.586·10¹⁰ (FLOAT); lower if PORT-B's upper end of R per cell is run first; 1 if H keeps the stub.
- s_η0: no producer yet (WP-F2); the case file's 3.328·10⁸ until then. It enters item 2a only.
- ϱ_t(r), f(r): the evaluator at the row r with a table scaled to K₃(θ_r), R_ρ, R₀ times q_ρ, q₀ and s_ρ times q_s
  (code_fix/levelM_pf7c_rs.py; FLOAT).
- S = 0.86 (partial, FLOAT) until G has run on all four elements.
- M = the H run's figure with S_F and the k3at K₃ together, if run; otherwise log₁₀(K₃(θ_r)/2,749.65), 0.89 at θ 11/16
  (estimated).
- B₃ ≈ 1.2·10⁻²⁴ (estimated).

**The row r:** the row S5 has picked if S5 has finished; otherwise the worst row it may still pick; by default the
floor −0.10 ϱ_t row.

**Keep B if all hold at r:**

1. ϱ_t(r) + 23.92 − F − S − M ≥ 0.5, ϱ_t taken with q_ρ, q₀ and q_s. At q_ρ = 1, on the present inputs: F ≤ 2.63 at the
   front maximum, F ≤ 2.45 at the floor −0.10 row; (2,1)'s 2.3024 passes both (margins m₁ 0.83 and 0.65). Since ϱ_t(q_ρ)
   ≥ ϱ_t(1) − log₁₀ q_ρ (measured, run RBG), no rerun is needed if **log₁₀ q_ρ ≤ m₁ − 0.5: q_ρ ≤ 2.1 at the front
   maximum and ≤ 1.4 at the floor row under B; ≤ 11 and ≤ 7.4 under A** (M 0.17). A lower M from the H run multiplies
   each bound by 10^(0.89 − M). The bound stands for q_s ≤ 8.7 on the θ 11/16 line (run RBS; rt3 contains neither r nor
   R_ρ, so ϱ_t(q_ρ, q_s) ≥ ϱ_t(1, 1) − log₁₀ q_ρ there). Past it, or at another θ with q_s > 1, rerun with scrS.sh (step
   3).
2. f(r) − S − M ≥ log₁₀(1.7·10⁻²⁹) + 0.5, the largest B^Ξ on record (R-SCOPE-W m3, estimated). It holds with 2.8 (front
   maximum) and 4.6 (floor row) decades to spare. q_ρ and q₀ do not move f.
2a. log₁₀ η₀^♯ ≥ log₁₀ η₀ + 0.5, with η₀ lem:appc-data's enclosure (S-DATA's estimate, about 10⁻³¹, until it is
   computed) and η₀^♯ = min(𝔰₁/2, (r/2)/(q₀R₀ + r_M0), 𝔰₁/(4 s_η0)). With the case file's s_η0 the middle term binds,
   η₀^♯ ≥ 2.13·10⁻¹⁸/q₀ whatever K₃, and 2a holds for q₀ up to about 10¹³. **Conditional on s_η0 ≤ 𝔰₁(r)/(4·10^0.5·η₀)**,
   about 3·10²³ at the front maximum on the B line (1.8·10²² at R-SCOPE-W's maxlev 𝔰₁): check that one inequality when
   WP-F2 gives s_η0. Above q₀·𝔰₁(r)/(8.5·10⁻¹⁸) (4.4·10¹⁰ at the front maximum, 2.6·10¹² at the floor row, q₀ = 1) the
   third term binds and η₀^♯ falls as 1/K₃; above the 2a bound, 2a becomes a K₃ criterion and item 3 takes the loosest
   tolerance at which it holds as well. Items 1 and 2 do not contain s_η0 (run RBS).

**G's present figures** (WP-G1 §3, FLOAT): on the stub alone q_ρ is 3.54 per cell and 13.7 factored. Per cell, B keeps
the floor row only if M ≤ 0.49 (the front maximum, M ≤ 0.67) and A keeps both. Factored, neither keeps the floor row at
any M, and item 3's exit applies. So two things come before the K₃ decision and should be settled before DONE: which
form of R_ρ H takes, and the H run that gives M. After any retol, run G again on a new copy before reading the rule
again: a retol refines more leaves, which can only lower the store's part of q_ρ.

**Provisional on S, q_ρ, q₀, q_s and s_η0.** Hold finish until G has run on all four elements and WP-G1 §6's G run has
given the definitive q_ρ and q₀, then read the rule again with q_s from F1c's cinf_k.json. s_η0 closes 2a when WP-F2
reports; it does not hold up items 1 and 2.

**If B fails:**

3. Retol at the loosest tolerance for which 1 and 2 hold with M = max(0, log₁₀(K₃_tol/2,749.65) − g), K₃_tol =
   (1 + tol)·L·ρ_θ (ρ_θ the largest leaf ratio k3(θ, 3·10⁻⁴)/k3(11/16, 10⁻⁴); k3at gives the true K₃ once the pass ends)
   and g the H run's gap (0 without it). If none holds down to 0.08 (M = max(0, 0.174 − g)), no K₃ option saves the row:
   change the row or refine F and G (through q_ρ: per-cell rows for H or more refinement of the store; through q_s:
   PORT-B's upper end of R per cell).
4. Price it at the c read from contraction.py over every level, strip parents below ten times the threshold:
   c ≈ (1 − T/P)/(r − T/P), T 2,450–3,100. Choose A only if c ≥ 32 or the margin demands it.

## The procedure at DONE.json (for the coordinator)

This is §7 of the fixed copy. RUN = S/wpdp/runs/p1A, P = S/wpdp. The owner runs every step, under the job rules. Nothing
touches RUN before DONE.json exists.

| step | precondition | command | writes | check | undo |
|---|---|---|---|---|---|
| 0 | DONE.json exists | `pgrep -af '[w]orker.sh .*p1A'`; `pgrep -af '[w]pd.py .*p1A'`; `find $RUN/claims -mindepth 1 -maxdepth 2 -type d \( -name 'c?????' -o -name 'refine_L??' -o -name 'el_*_*' \)` | nothing | all three empty; no addq, retol or enable running | — |
| 1 | 0 | read DONE.json and the last line of refine.log | nothing | `complete: true`, `hot: 0` | — |
| 1a | 1 fails | `python3 $P/wpd.py retol $RUN thr --maxlev <maxlev+1>`; `bash $P/run/wpd_run.sh resume $RUN 2`; back to 0 at the next DONE.json | config.json (tol_history, maxlev), DONE.json → DONE.json.tol_thr, claims/refine_L<last> removed, then a new level | prints "rule 'thr' -> 'thr'; maxlev …"; refine.log's next line | none needed: a level is never removed, and every leaf stays sound |
| 2 | 1 holds | `python3 -I S/rk3dec/code_fix/grho.py $RUN`; owner's `python3 $P/wpd.py verify $RUN`; refine.log `cases.1A.k3_upper`; `python3 $P/wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta θ` for θ = 5/8, 11/16, 3/4 | nothing (verify's own log, if any) | grho.py exit 0; verify 0 problems; k3at finite; k3at at `--sb 1e-4 --theta 11/16` equal to refine.log's k3_upper and below 21,332.03 (wpd's selftest makes the same comparison) | — |
| 2g | 2 | q_ρ, q₀, provisional: copy config.json, levels/ and every chunk whose sha256 equals its .sha256 into a new directory outside S/wpdp (as S/wpg1/p1Acopy); in S/wpg1, diag_store.py on the copy (13 CPU-s) and G with NAMES=0,phi at K = 50 as WP-G1 §3's store run (300–400 CPU-s, 600–700 with per-cell R_ρ); q = G's value over the case file's, in the form rowc passes to H; q_s = s_ρ of F1c's cinf_k.json over 4.109·10⁹; s_η0 from WP-F2 if it has reported | the copy and G's outputs only, outside S/wpdp | store digest equal before and after; SHA256SUMS verifies | delete the copy and outputs |
| 3 | 2, 2g | the rule above; if the row or K₃ differ from Bhighr's, `eval/scr.sh` (a copy of S/k3dec/eval) with a table from S/k3dec/tools/mktables.py; if log₁₀ q_ρ is past item 1's bound or q_s > 8.7, `eval/scrS.sh B θ split SUF q_ρ q₀ q_s q_η` (a copy of S/rk3dec/eval with code_fix/levelM_pf7c_rs.py; q_η = s_η0/3.328·10⁸, 1 until WP-F2) (each 35 min, 4 CPU-min) | eval outputs only | rule items 1, 2, 2a | — |
| 4 | 3 chose a retol; workers exited | per level: `python3 $P/wpd.py retol $RUN <tol> --maxlev <last+1>`; `bash $P/run/wpd_run.sh resume $RUN 2`; at each DONE.json (complete false) read refine.log and repeat or stop; stop = `python3 $P/wpd.py retol $RUN thr` (no --maxlev), resume | config.json, DONE.json.tol_<tol>, new levels | refine.log's hot falls; the stop's refine writes `complete: true` with no new level | stop as stated; levels stay |
| 5.1–5.8 | 1 holds (after 4 if run) | R-WP-GF §8 steps 1, 2 (cpl), 4 (042da6c7, selftest 65/65, enable --l4 0 --cf --cf-phic fast, resume), 5 (verify), 6 (cpf2), 7 (ax), 8 | the sidecars of each pass | each pass's check, verify | each pass's own undo in its review |
| 5.9 | 5.8 | the float budget check: R-WP-PROV's pass (its steps 1–7: digest, K₃ per row, 𝔰₁^Ξ, F, G, the H run), giving the full S_F and the M2 gap, and WP-G1 §6's G run with rowc hconv, giving the definitive q_ρ, q₀; q_s from F1c; s_η0 from WP-F2 for 2a; Σ^Π on store cells only with the clamped provider (R-WP-PROV2); then the rule again | R-WP-PROV's pass_k and G's GO outputs, outside RUN | rule items 1, 2, 2a | delete pass_k, GO |
| 5.10 | 5.9 passes | finish | the packed run | verify | — |
| 5.9′ | 5.9 fails | workers exited, no addq running; step 4; then every addq again until each writes 0 chunks, with its check; verify; then 5.10 | as 4 and 5 | as 4 and 5 | — |

Step 3 of R-WP-GF §8, an optional finish after cpl, is skipped: finish waits for step 5.9. Finish packs the store with
its sidecars, so every addq must come before it (R-WP-CPL l.117), and a retol at 5.9′ would add chunks after it.

**S5:** if its tail tolerance is on B^ϱ_ij, set it below about −23.3 under B (floor row, (2,1), S 0.86, M 0.89), lower
by any excess of F over 2.30 and of the full S_F over 0.86, and by log₁₀ q_ρ once H takes G's R_ρ; against the case
target, −21.0.

**What is missing for this to be a matter of running it:** the row (or the list of rows S5 may pick), stated before
DONE; an evaluator run at the k3at K₃ if the row is not (0.6875, 0.8); to replace M's worst case, the H run with S_F
and the k3at K₃ together, which no one has scheduled; and a decision on which form of G's R_ρ (per cell or factored) H
takes, which on G's present stub figures alone can settle item 1 before K₃ does. s_η0 from WP-F2 is not needed to read
items 1 and 2, only to close 2a. Time is shorter than the report
assumed: on level 1's first chunks no child is hot, and DONE.json may come on 13 or 14 Dec (estimated), not 14–16 Dec.

## Files

| file (S/rk3dec unless stated) | md5 |
|---|---|
| S/reader/reviews/R-K3-DEC.md (this review) | given in the hand-back |
| K3-DEC.fixed.md (the fixed copy) | e2b4b4e4c6907bbd2542451b08b5908f |
| fix/K3-DEC.diff (unified diff, K3-DEC.orig.md = notes/reports/K3-DEC.md 1fa137f7 → the fixed copy) | 04d09688cabdcc99d54b046057c36e67 |
| fix/edits1.py, edits2.py, edits3.py, edits4.py (the scripted part of the edits; a few were made by hand after them, so the diff above, not the scripts, reproduces the fixed copy) | 7d226362, 4d1e527b, 965e1c9c, 5e3b2d7e |
| code_fix/grho.py (read-only 𝒢^ρ reader) | 5e904c9336f1cdb87c6165759d8cd773 |
| code_fix/levelM_pf7c_rrow.py (the evaluator 265be42a with PF_RRHO, PF_RR0) | 8c6918a68c48f57487346e310f85e286 |
| code_fix/levelM_pf7c_rs.py (levelM_pf7c_rrow.py with PF_SRHO, PF_SETA0) | d00b16d06730fe010dff1138d24adc08 |
| eval/scrS.sh (runs it), eval/scrG.sh (runs rrow), eval/scr.sh (a copy of K3-DEC's) | 1d990693, 2714a938, 6bd48042 |
| eval/K3_B.json; levelV RB, RL, RBG, RBS | 3dc806cd; 556a9ad6, 6b333af5, ceb0af9a, c1f997a5 |
| eval/xm_RC7cr_RB.txt, xm_RC7cr_RL.txt, xm_Bhighr_RB.txt, xm_RB_RBG.txt, xm_RB_RBS.txt | 9f1fd0b4, 0deb189c, 8de3be81, 32b039bf, ca4316ba |
| cen.json, cen.npz (2,880 cells) | 97608634, 597ca9c0 |
| g1/band.py, g1/band.json | 2750bd75, f239aab1 |
| g1/lev1.py, g1/lev1b.py, g1/lev1.json | db26e4a8, 3d11f943, caddf483 |
| model/conv.py, striptree2_rk.py, optcost_rk.py; census_rk.npz, striptree2_rk.json, optcost_rk.json | 9e75c3ab, 3d470997, da19927b; dffbf67b, 4bf889d0, c8b0b918 |
| tools/cpy.py, cpy2.py, cen.py, geo.py, mktab.py, reg.py, xmatch_k3dec.py, rulerec.py, j.sh | 5689fd10, b4e9f819, 77d2998f, 22b32e73, 192151f8, ee736528, 9ee55028, ce13d827, a8a9892a |
| NOTES.md | 97be3303 (before this copy) |
