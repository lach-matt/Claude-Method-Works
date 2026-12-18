# K3-DEC: how K₃ is settled for case (1, D_A)

The harness refused the report file at S/reader/reports/K3-DEC.md ("Subagents should return findings as text"). As the
brief allows, the whole report is below, so there is no report path or md5. Working notes are in S/k3dec/NOTES.md (md5
36cabec5). The S/k3dec/draft_K3-DEC.md file is an outdated working draft; this text replaces it.

**Fixed copy (R-K3-DEC, 13 Dec 2026, 05:30–07:45 UTC; PARTIAL: §6–§8 carry R-WP-F1's s_ρ and s_η0, §1 does not).** The edits are those of the review S/reader/reviews/R-K3-DEC.md;
each changed passage is marked [R-K3-DEC]. The census figures that moved after 04:19 UTC are given beside the old ones.

Prepared 13 Dec 2026, 02:0x–04:22 UTC. Every figure is labelled PROVED, computed, FLOAT or estimated. A figure read from
another report keeps that report's label and names its source. I did not run anything against S/wpdp/runs/p1A: the store
was read through sha256-checked copies in S/k3dec/p1Acopy.

## 0. The incident (report it first)

**What happened.** At 02:21 UTC I ran tools/striptree.py, a pure-Python model with no engine and no store, without the
job rules: no oom_score_adj 800, no free-memory check, no memory cap. Its tree grew without bound to 11.5 GB (pid 9615).
The cgroup OOM killer then took the processes marked oom_score_adj 800 first, and mine last:

| pid | process | owner | what it cost (from the owners' logs, read only) |
|---|---|---|---|
| 6595 | p1A worker 1, chunk L0/67 | p1A | about 420 CPU-s; the worker retried the chunk |
| 31907 | p1A worker 0, 𝒢^Φ element (2,2) | p1A | resumed at batch 19 of 162; about 80 CPU-s and 30 s of restart |
| 18116 | wpprov2's WL2 stub run | wpprov2 | lost at 864.7 CPU-s, level 18 of 21; must be repeated (their NOTES l.131) |
| 2332, 6158 | wpi's second scan and wpe2's c27 job | wpi, wpe2 | both rerun by their agents |
| 2066 | my evaluator control | K3-DEC | — |
| 9615 | my script | K3-DEC | killed last |

- wpi's notes guess that pid 9615 was B-SOLV's cert3. It was my script.
- p1A's workers 11211 and 11213 and the reference rerun (14955) survived. The cost to p1A was about 9 CPU-minutes
  (estimated).
- I signalled nothing and touched nothing of theirs.

**What changed afterwards.** Every later command ran under tools/j.sh: autogroup 10, oom_score_adj 800, nice 19, one
thread, no start below 4,000 MB available, ulimit -v 2.5 GB, a timeout. The models cap any pass at 300,000 cells. No
later job of mine went above 1,056 MB.

## 1. Summary

**Census.** No level 1 exists yet.

- Largest non-hot k3 by element (PROVED about p1A's background, as stored):

| element | largest non-hot k3 | as a multiple of L |
|---|---|---|
| (1,1) | 2,472.46 | — |
| (1,2) | 2,568.33 | — |
| (2,1) | **6,788.56** (L0/1791) | 1.7906 L |
| (2,2), 224 of 720 cells read | 4,153.10 | — |

- Non-hot leaves above each tolerance:

| above | count | CPU | where |
|---|---|---|---|
| 1.08 L | 53 | — | 52 in (2,1) (882 CPU-s), 1 in (2,2) |
| 1.25 L | 20 | 337 CPU-s | — |
| 1.5 L | 2 | 34 CPU-s | — |
| 1.8 L | 0 | — | — |
| 2 L | 0 | — | — |

- The 272 hot leaves (of the 2,384 cells read; 280 of 2,480 at 04:58 UTC) are exactly the blend-strip σ rows, with k3
  up to 2.60·10⁷ (computed) [R-K3-DEC: was "288"].
- [R-K3-DEC] At 04:58 UTC chunk 81 gave (2,2)'s t row 4, σ row 1 cell L0/2463 k3 8,246.57 = 2.175 L: the cover's largest
  non-hot value so far. With (2,2) at 320 cells the counts above 1.08 / 1.25 / 1.5 / 1.8 / 2 L are 81 / 39 / 7 / 3 / 1
  (computed). On the complete level 0 (2,880 cells, 06:48 UTC) 8,246.57 stays the largest, 320 leaves are hot, and the
  non-hot counts above L / 1.05 / 1.08 / 1.25 / 1.5 / 1.8 / 2 L are 129 / 102 / 94 / 41 / 7 / 3 / 1 (computed).
- k3 recomputed from the stored letters equals the stored value at 2,384 of 2,384 cells (computed).

**What 'thr' leaves.** K₃ is about 21,300 at the run's constants (estimated). It is set by the strip descendants, not by
L0/1791.

**The price of B, measured (FLOAT).** I ran the evaluator at (θ 0.6875, split 0.8) with K₃ 21,380 against RC7cr's 3,801.

- At every fixed x ≤ 0.2, ϱ_t is identical to RC7cr's to 5 decimals, and f is 0.750 decade lower.
- To keep R-PREFLIGHT's floor −0.10 row's ϱ_t, B needs x ≈ 0.3, with f at −21.94 instead of −21.29.
- At the front maximum, f is −23.68 instead of −22.93, with the same ϱ_t.
- So **B costs 0.65–0.75 decade of f and no ϱ_t margin** on the evaluator's inputs.
- The open risk is R-SCOPE-W M2's interaction with the S_F rise. It could pass 0.02–0.89 decade into both targets
  (estimated).

**The cost of A (estimated).** It is set almost entirely by the strip tree and the serial addq post-passes, and depends
on the contraction c, which nothing measures yet:

| c | cells | CPU-h | wall |
|---|---|---|---|
| 64 | 8,000–10,350 | 175–226 | 6–8 days |
| 16 | 33,800–46,100 | 740–1,007 | 27–37 days |
| 8 | 117,000–172,000 | 2,550–3,760 | 92–136 days |
| 4 | more than the model's 300,000-cell budget | — | — |

Every tolerance below 21,332 must refine the strip. Tolerances of 0.25 and below therefore cost most of A (about 0.7–0.8
of it at c 16); looser ones cost much less: at c 16, 4.0 costs about 2–3 % of A, 2.0 about 14–18 % and 0.8 about 36–43 %
(estimated, §4.3) [R-K3-DEC: was "intermediate tolerances cost nearly as much as A"].

**Recommendation: B.** It has zero extra cost. The θ 0.6875 front rows keep margins of 2.40–2.58 before S_F and
0.65–1.72 after S_F and M2, with (2,1) binding so far. All of these are estimated: ϱ_t is FLOAT and the certificate size
B₃ ≈ 1.2·10⁻²⁴ is R-PREFLIGHT's estimate [R-K3-DEC]. A decision rule for DONE is in §6. A or an intermediate pays
only if the H run with S_F and B's K₃ together shows the M2 loss pushing the chosen row below about 0.5 decade.

## 2. K₃ census

### 2.1 What was read

- My last copy (04:19 UTC) holds 79 of 96 level-0 chunks, every sha256 checked: 2,384 of 2,880 cells.
  - (1,1), (1,2) and (2,1): all 720 cells each.
  - (2,2): 224 cells (chunks 72–78; side x ≤ 0, t rows 0–2 and t row 3's σ row 0) [R-K3-DEC].
- There is no level 1: refine.log and DONE.json are absent, and levels/ holds only L00.
- Expected timing (estimated):
  - Level 0 completes about 06:30–07:30 UTC on 13 Dec.
  - The first level-1 chunks (children of (1,1)'s strip leaves) arrive about 07:30–08:00.
  - The figures behind this: worker 1 takes about 10 min per chunk at 18.0–18.2 CPU-s per cell; worker 0 is on 𝒢^Φ (2,2)
    at batch 83 of 162.
- k3 = wpd.k3_case of the stored letters at the run's constants (θ 11/16, μ 10⁻⁵, s_b 10⁻⁴). It equals stored k3_1A at
  2,384 of 2,384 cells, bit for bit (computed). Every cell has may_1A true.

### 2.2 Distribution by element

Values are k3 upper ends, PROVED about p1A's background; statistics computed by census.py and region.py.

| element | leaves read | hot | largest hot | non-hot min / median / p90 / p99 / max | where the max is |
|---|---|---|---|---|---|
| (1,1) | 720 | 80 | 1.384·10⁷ | 1,106.5 / 1,393.2 / 1,863.1 / 2,288.4 / **2,472.46** | cell 351: x ≤ 0, t row 4, σ row 7 |
| (1,2) | 720 | 80 | 1.848·10⁷ | 1,060.1 / 1,382.5 / 1,855.9 / 2,359.6 / **2,568.33** | cell 1023: t row 4, σ row 1 |
| (2,1) | 720 | 80 | 1.854·10⁷ | 1,272.2 / 2,257.3 / 3,844.1 / 5,204.1 / **6,788.56** | L0/1791 (chunk 58): x ∈ [−0.125, 0], t row 4, σ row 7; u ∈ [−2.260, −2.000], v ∈ [1.696, 1.867] |
| (2,2) | 224 | 32 | 2.604·10⁷ | 1,190.8 / 1,917.4 / 3,023.5 / 3,801.9 / **4,153.10** | cell 2319: t row 2, σ row 1 |

**Where the hot leaves are.** They are the blend-strip σ row, every t row and every x: σ row 8 of the (x,1) elements and
σ row 0 of the (x,2) elements. Their k3 peaks at x = 0, about ten times its value at x = ±1.

**Where the non-hot maxima are.** Every element's non-hot maximum sits next to the strip row; in the (2,x) elements it
is also at the t row nearest u* = −2. (2,1) by t row and σ row, largest over x (computed):

| (2,1) | σ0 | σ1 | σ2 | σ3 | σ4 | σ5 | σ6 | σ7 |
|---|---|---|---|---|---|---|---|---|
| x ≤ 0, t row 3 | 1,620 | 2,148 | 2,311 | 2,514 | 3,169 | 3,939 | 4,517 | 4,994 |
| x ≤ 0, t row 4 | 1,775 | 2,440 | 2,661 | 2,923 | 3,844 | 4,849 | 5,858 | **6,789** |
| x ≥ 0, t row 3 | 1,611 | 1,898 | 2,357 | 2,655 | 3,078 | 3,904 | 4,489 | 4,414 |
| x ≥ 0, t row 4 | 1,773 | 2,123 | 2,724 | 3,161 | 3,723 | 4,873 | 5,619 | 5,575 |

**(2,2) may overtake L0/1791.** Its strip-adjacent row runs 1.04–1.08 times (2,1)'s at the same t row (computed: 2,938
against 2,749, 3,221 against 3,104, 4,153 against 3,858). Its unread t row 4 may therefore reach about 7,000–7,400, that
is 1.85–1.95 L (estimated). The cover's non-hot maximum may move to (2,2), and leaves above 1.8 L may appear.
[R-K3-DEC: superseded at 04:58 UTC. The ratio rises with t (1.134 at t row 3, 1.215 at t row 4), and chunk 81 gives t row 4
σ row 1 8,246.57 at L0/2463, 2.175 L, computed. (2,2) side x ≤ 0 t row 4 σ rows 4–8 and all of side x ≥ 0 are unread.]

### 2.3 Leaves above each tolerance (non-hot; computed)

CPU is the letters' CPU of those cells. L = 3,791.25 is p1A's lref.

| above | k3 > | (1,1) | (1,2) | (2,1), 720 | (2,2), 224 | (2,1) cells by (side, t row, σ row) |
|---|---|---|---|---|---|---|
| 1.08 L | 4,094.55 | 0 | 0 | **52**, 882 CPU-s | 1 (t row 2, σ row 1), 20 CPU-s | (0,3,6–7), (0,4,5–7), (1,3,6–7), (1,4,5–7) |
| 1.25 L | 4,739.06 | 0 | 0 | **20**, 337 CPU-s | 0 | (0,3,7), (0,4,5–7), (1,4,5–7) |
| 1.5 L | 5,686.88 | 0 | 0 | **2**, 34 CPU-s | 0 | (0,4,6), (0,4,7) |
| 1.8 L / 2 L | 6,824.25 / 7,582.50 | 0 | 0 | 0 | 0 | – |
| hot | 21,332.03 | 80, 2,131 CPU-s | 80, 1,829 CPU-s | 80, 1,853 CPU-s | 32, 626 CPU-s | the strip row |

R-SCOPE-P's count of 34 above 1.08 L on (2,1)'s x ≤ 0 side is not reproduced: I get 31 at s_b 10⁻⁴ and also 31 at 3·10⁻⁴
(computed). 34 is the count above any threshold in [3,938.87, 4,018.38), for example 1.05 L [R-K3-DEC: brackets]. This is recorded, not
repaired.

### 2.4 What L samples, and the true k3 where it does not

**What L is.** L_1A.json (md5 1ea52d1b) is the maximum of k3's proved lower ends on the boundary u_b(v) of D^κ, on
RIG-LIE2's provisional background. Its scan visits x = ±1 only (chain1.sh and scan.py, read).

**scanprof.py (computed).**

- The scan's 325 sure points fall in 15 level-0 cells, all at the x = ±1 edges. The maximum, 3,791.25, is at u −2.0103,
  v 1.5275, x −1.
- Ratio of cell upper end to the largest point inside the cell:
  - non-hot cells: 1.02–1.41;
  - (2,1) t row 4, σ rows 4–7: 1.26–1.41;
  - strip cell 1792: 3,066.87 against 898,530.

**xprobe.py (PROVED lower ends on the provisional background).**

- 143 boundary points the scan never visited: v 1.52–2.03, x −1 to 0. Cost 53 CPU-s. The controls reproduce the scan's
  values.
- Results:
  - Maximum 3,789.24, at x −1, v 1.52: nothing above L anywhere.
  - Over L0/1791's box: 2,648–2,984. In the strip near x = 0: 2,456–2,517.
  - k3 is not peaked at x = 0. The rise toward x = 0 belongs to the enclosures; L0/1791 overestimates by about 2.3
    (estimated).
- Consequences (estimated): every tolerance down to 0.08 can end, and the strip's true sup T is about 2,450–3,070.
- Two cautions:
  1. Production's ĝ blends two element fits in the strip, which the provisional background does not. Near RIG-LIE2's
     point the two agree within WP-D §4.1's ratio.
  2. A leaf that straddles u_b also holds points just outside D^κ. Near L's own point, tolerance 0.08 therefore needs
     level-2 or level-3 children.

## 3. What 'thr' leaves at DONE.json

**The rule (read, wpd.py 15288c29).**

- cmd_refine refines every hot leaf of any level.
- Children keep min(own, parent's) letters, so k3 never rises at any (θ, s_b).
- DONE is written with complete = (nhot == 0), or at maxlev 5.
- Only the strip leaves are hot: 272 of the 2,384 level-0 cells read, 320 once level 0 is complete (predicted), at 2 to
  1,220 times the threshold [R-K3-DEC].

**K₃ under 'thr'.** It is 21,174–21,330 in every model case where 'thr' completes (estimated). So it is about 5.6 L, set
by the strip descendants. At the candidate rows' (θ, 3·10⁻⁴), hotratio.py gives these ratios k3(θ, s_b)/k3(11/16, 10⁻⁴)
from the stored letters (computed):

| (θ, s_b) | L0/1791 | 256 hot leaves (the 2,256-cell census): median [min, max] | K₃ under 'thr' (estimated) | PF table | ratio |
|---|---|---|---|---|---|
| 5/8, 3e-4 | 1.6598 | 2.6678 [2.519, 2.848] | 35,410 to 60,750 (the largest hot ratio, 2.848) [R-K3-DEC] | 5,566.33 | 6.4–10.9 |
| 11/16, 3e-4 | 1.0023 | 1.0010 | 21,350–21,420 [R-K3-DEC] | 3,801.29 | 5.62–5.64 |
| 3/4, 3e-4 | 0.6651 | 0.3912 [0.357, 0.428] | 8,540–8,750 to 14,190 | 2,806.56 | 3.0–5.1 |

The θ 11/16 figure is firm to about 0.3 %: the stored letters give 1.0010 on every hot leaf and 1.0023–1.0041 on the
non-hot ones (2,416 cells, computed), and the descendants' ratio is not measured [R-K3-DEC: was "0.13 %"].

**Completion (estimated).** 'thr' completes by maxlev 5 at c ≥ 8.

- At c = 4 it does not. The leaves left hot then sit at 27,900–28,500: near the threshold, not at level 0's 10⁷.
  R-WP-PROV M3's "5,040×" assumed a level-0 value.
- One or two more levels via step 1a finish it.

**Contraction on record (read).**

| where | factor |
|---|---|
| WP-GF §3.5, a tight interior cell | 4.7 |
| the pilot's couplings | 17–87 |
| WP-D's 1S cell | about 360 |

The retol phase needs the contraction at moderate excess (from 21,332 down to about 4,100, over a true value of about
2,500–3,100). Nothing on record measures that.

## 4. The cost of A and of intermediate tolerances

### 4.1 Unit costs

| item | cost | source |
|---|---|---|
| letters | 20.5 CPU-s per cell | WP-AX via R-WP-PROV §5; p1A's chunks run 16–25 (computed) |
| cpl | 12.7 CPU-s per cell | R-WP-PROV §5 |
| cpf2 | 45.5 CPU-s per cell (155.4 at MMAX 3) | R-WP-PROV §5 |
| ax | 0.002 CPU-s per cell | R-WP-PROV §5 |
| L4 | 0 on levels other than 0 | 042da6c7, `enable --l4 0` (read) |
| CF, 𝒢^ρ, 𝒢^Φ | per element, not per cell | read |
| **total** | **78.7 CPU-s per new cell, at every level** | chunks hold 32 cells at every level |
| disk | about 15 KB per cell | estimated: 1 KB of letters, 14 KB of sidecars |

**Wall time.** cpl and cpf2 are addq: one serial process each. The reader-confirmed recipes run each alone after DONE
(R-SCOPE-W m8, R-WP-CPL M3), and addq walks every chunk of every level (read).

- Per new cell, wall = 10.25 s of letters on two workers + 58.2 s of serial addq, i.e. **1,262 new cells per day**.
- One core binds this, not the 96 CPU-h/day budget.
- Side finding (estimated, owed under every option): the post-passes on 'thr' 's own cells take 9, 18 or about 70 days
  at c = 16, 8 or 4. SCOPE-W gave 2.6–5 days.

### 4.2 Model (tools/striptree2.py; estimated)

**Setup.**

- Start: the 2,880 level-0 leaves (2,256 read; each element filled out to 720 with (2,1)'s leaves).
- Children:
  - a strip child is T + (k − T)·w/c, with T 2,500 or 3,100;
  - an interior child is Tn + (k − Tn)·w/c, with Tn = min(k/r₀, L);
  - w runs 1 … 0.2 over the 8 children.
- 'thr' runs to maxlev 5; a retol then runs to depth 8.

**Leaves refined per depth (thr / A at 0.08), and the passes A needs:**

| c | 'thr' | A (0.08) | passes A needs |
|---|---|---|---|
| 64 | 320, 377–382 | 83, 766–861, 151–350 | 2 |
| 32 | 320, 548–558, 3 | 83, 740–792, 1,149–1,824 | 2 |
| 16 | 320, 744–753, 260–276 | 83, 619, 3,214–4,192, 313–866 | 3 |
| 8 | 320, 949–961, 1,556–1,593, 99–112 | 83, 413–425, 4,941–5,944, 8,551–13,168, 588–1,914 | 4 |
| 4 | 320, 1,121–1,127, 4,115–4,176, 5,567–5,764, 1,242–1,365 (not complete) | over budget | ≥ 6 |

[R-K3-DEC] "Passes A needs" is read off this table, not computed by the model. wpd counts refine iterations, not depth:
a retol's children of a refined leaf of any level land in level last + 1 (cmd_refine). The model caps a retol at depth 8,
wpd at --maxlev iterations; the two agree while every chain ends before depth 8, as here for c ≥ 8. The model's level-0
fill takes (2,2) from (2,1)'s side x ≤ 0 (31 non-hot cells above 1.08 L of 320); (2,2) already has 29 of the 280 read,
with its t row 4 σ rows 4–8 unread, and larger values. The interior part of every cost is small beside the strip's, so
the table stands.

Almost all of a retol's cost is the strip descendants 'thr' leaves between (1 + tol) L and 21,332. Above 1.08 L these
number 4,229–5,643 at c = 16, 13,275–16,775 at c = 8, and 1,000–1,294 at c = 64. Only 52 interior leaves (83 with the
unread cells filled in) need it.

### 4.3 Cost table (estimated; optcost.py over striptree2.json)

Each cell gives new cells, CPU-h and serial wall days, for T = 2,500 to 3,100.

| retol | K₃ it leaves at (11/16, 10⁻⁴) | c 64 | c 32 | c 16 | c 8 | c 4 |
|---|---|---|---|---|---|---|
| none (B) | about 21,330 | 0 | 0 | 0 | 0 | 0 (step 1a) |
| 4.0 | ≤ 18,956 | 208–288; 5–6; 0.2 | 288–344; 6–8; 0.3 | 912–968; 20–21; 0.8 | 2,376–2,624; 52–57; 2 | 15,016–15,928; 328–348; 12–13 |
| 2.0 | ≤ 11,374 | 1,480–1,576; 32–34; 1.2 | 2,248–2,440; 49–53; 1.9 | 6,016–6,552; 132–143; 5 | 16,248–17,824; 355–390; 13–14 | 109,608–121,040; 2,396–2,646; 87–96 |
| 1.0 | ≤ 7,582 | 2,768–3,080; 61–67; 2.3 | 4,864–5,496; 106–120; 4.2 | 12,488–13,792; 273–302; 10–11 | 35,848–41,128; 784–899; 28–33 | 264,288 or over budget |
| 0.8 | ≤ 6,824 (a completed pass also refines (2,2)'s cells above 1.8 L, three so far, at small cost) [R-K3-DEC] | 3,224–3,528; 70–77; 2.7 | 5,768–6,672; 126–146; 5 | 14,448–16,624; 316–363; 11–13 | 43,624–50,408; 954–1,102; 35–40 | over budget |
| 0.25 | ≤ 4,739 | 5,736–6,936; 125–152; 5 | 11,448–14,512; 250–317; 9–12 | 25,928–31,960; 567–699; 21–25 | 84,328–111,648; 1,844–2,441; 67–89 | over budget |
| **0.08 (A)** | ≤ 4,095 | 8,000–10,352; 175–226; 6–8; 0.12–0.16 GB | 15,776–21,592; 345–472; 12.5–17; 0.3 GB | **33,832–46,080; 740–1,007; 27–37; 0.5–0.7 GB** | **116,704–172,176; 2,551–3,764; 92–136; 1.8–2.6 GB** | more than 300,000 cells |

- The letters are about one seventh of each wall figure; serial addq is the rest. At MMAX 3, multiply by about 2.4.
- [R-K3-DEC] Rerun on the complete level 0 (2,880 cells; S/rk3dec/model/optcost_rk.json c8b0b918): A takes 8,200–10,448
  cells and 179–228 CPU-h at c 64, 33,888–45,792 and 741–1,001 at c 16, 113,832–168,888 and 2,489–3,692 at c 8, within 3 %
  of the table; 'thr' adds 5,552–5,584, 10,384–10,568 and 22,960–23,448 cells at c 64, 16 and 8. No decision moves.
- **Calendar (estimated).** DONE is expected about 14–16 Dec.
  - B: post-passes 9–18 days after DONE (c 16–8).
  - A: the retol letters first (no addq may run beside them), then all post-passes. A ends 36–46 days after DONE at c 16
    (late January), 110–155 days at c 8, or 12–14 days at c 64 [R-K3-DEC: was 36–55 and 14–20; recomputed from
    striptree2.json as retol letters on two workers, then serial post-passes over 2,880 + 'thr' + retol cells].
  - The reference rerun and S5 do not compete with the one-core addq.
- **A pass that does not end is still sound.** Children never raise k3, so K₃ is simply the largest leaf.

## 5. The price of B

**Run.** eval/scr.sh: (0.6875, 0.8), 12 x levels, K3_Bhigh (21,380.24 at 3·10⁻⁴). rc 0, 35 min wall, 4.1 CPU-min,
peakRSS 1,056 MB. Output levelV_…_Bhighr.json, md5 ce506027.

**Comparison with RC7cr (FLOAT; tools/xmatch.py):**

| x | RC7cr f, ϱ_t | B f, ϱ_t | Δf, Δϱ |
|---|---|---|---|
| 0.005 | −22.92852, −19.03945 | −23.67860, −19.03945 | −0.7501, 0.0000 |
| 0.02 | −22.32828, −19.04787 | −23.07836, −19.04787 | −0.7501, 0.0000 |
| 0.05 | −21.93397, −19.06500 | −22.68404, −19.06500 | −0.7501, 0.0000 |
| 0.1 | −21.63867, −19.09420 | −22.38873, −19.09420 | −0.7501, 0.0000 |
| 0.2 | −21.34862, −19.15632 | −22.09867, −19.15632 | −0.7501, 0.0000 |
| 0.25 | −21.28886, −19.22148 | −22.00713, −19.18971 | −0.718, +0.032 |
| 0.3 / 0.35 / 0.5 / 0.75 / 0.95 | not on front | −21.933 / −21.871 / −21.731 / −21.578 / −21.493, with ϱ_t −19.225 / −19.262 / −19.391 / −19.715 / −20.432 | – |

**What it shows.**

- At fixed x, ϱ_t on this front does not depend on K₃, and f ∝ 𝔰₁. The run doubles as the control: ϱ_t matches RC7cr at
  five x values, so CTLr was not needed.
- At RC7cr's ϱ_t:
  - floor −0.10 row (−19.22148): f −21.940, Δf −0.65;
  - front maximum (−19.03945): f −23.679, Δf −0.75.
- At matched f, Δϱ is −0.10 at f −22.10, −0.13 at −22.01, −0.31 at −21.73, −0.61 at −21.58 and −1.31 at −21.49.
- No B point reaches f ≥ −21.30 here, so pricetab returns "none" for the floor rows.

**Margins.** m = ϱ_t − log₁₀(2𝒢^ρ_bind) − log₁₀(1.2·10⁻²⁴), with (2,1)'s log₁₀(2𝒢^ρ) = 2.3024 (PROVED, p1A's records;
(1,1) 1.325, (1,2) 1.049; (2,2) running, so **(2,1) binds** for now). The θ 0.6875 rows:

| row | before S_F (estimated: FLOAT ϱ_t, estimated B₃) | after S_F 0.52 / 0.86 (estimated, partial) | after M2 as well (estimated) |
|---|---|---|---|
| front max | 2.58, under A and B alike | 2.06 / 1.72 | 0.83–1.70 under B |
| floor −0.10 ϱ_t (B at x ≈ 0.3) | 2.40 | 1.88 / 1.54 | 0.65–1.52 under B |

- **The M2 interaction (estimated).** After the S_F rise, ε^♯'s first term sits at most 0.87 decade below the 𝔰₁ term
  (R-SCOPE-W M2). B's 𝔰₁ is 0.89 decade below the case's K₃ of 2,749.65, which WP-PROV's H run kept. So 0.02–0.89 decade
  could pass into both targets; the evaluator, without S_F, shows none.
- **The rows that fail anyway.** The rule row (0.68; −0.18 after S_F 0.86) fails under every option. The θ 0.625 rows
  lose 0.80–1.04 decade of f under B (K₃ 35,410–60,750 against the table's 5,566.33) [R-K3-DEC].
- **f's room (estimated, R-SCOPE-W m3).** B^Ξ ≤ 1.7·10⁻²⁹ on the reference's strip, so f −23.68 keeps about 5 decades,
  about 4 after S_F.
- **(2,2) open.** If log₁₀(2𝒢^ρ_22) exceeds 2.3024, every margin falls by the excess. P-RES2's float is 1.830. With the
  +0.115 (2,1) showed, (2,2) does not bind; with the +0.72–0.80 of (1,1) and (1,2), it binds by about 0.25–0.33
  (estimated).

**Margin under each option** (front max / floor −0.10 ϱ_t, after S_F 0.86 and the M2 worst case; estimated):

| option | margins | f change at the same ϱ_t | M2 term |
|---|---|---|---|
| A | 1.55 / 1.37 or better | f restored | ≤ max(0, 0.17 − gap) |
| retol 0.25 | ≥ 1.48 / 1.30 | — | ≤ 0.24 |
| retol 0.8 or 1.0 | ≥ 1.28–1.32 / 1.10–1.14 | about −0.25 to −0.30 | — |
| retol 2.0 | ≥ 1.10 / 0.92 | −0.48 | — |
| B | 0.83 / 0.65 at worst, 1.70 / 1.52 at best | −0.65 to −0.75 | — |

## 6. Recommendation

**Choose B**, unless the check at DONE fails. B costs no CPU and no days, its ϱ_t margin is unchanged on the evaluator's
inputs, and its f loss (0.65–0.75 decade) fits inside f's estimated several decades of room.

A gains at most about 0.7 decade, and only in the M2 worst case. It costs at least 175–226 CPU-h and 6–8 days (c 64),
740–1,007 CPU-h and 27–37 days (c 16), or months (c ≤ 8). Intermediates cost less but not little:
tolerances of 0.25 and below cost most of A, and 0.8 about 36–43 % of it at c 16 (estimated) [R-K3-DEC].

**Decision rule at DONE** [R-K3-DEC: replaces the rule first written here. Its threshold 2.77 took the M2 term as 0.75,
log₁₀(21,380/3,801), not the worst case 0.89 that the rule names; it named a row S5 may not have picked by DONE; it had no f
condition and no exit when no tolerance passes].

Read the rule only when all of these hold:

- (a) DONE.json has `complete: true` and the last refine.log line `hot: 0`; otherwise §7 step 1.
- (b) Both workers have exited and claims/ holds no directory c?????, refine_L?? or el_*_* (§7 step 0).
- (c) All four store/gphi/el_i_j.npz exist with sha256 equal to their .sha256. DONE.json can be written while worker 0 is
  still on 𝒢^Φ (2,2); then wait. Never read RUN/gphi/*.json: they are batch checkpoints, some superseded.
- (d) The owner's `wpd.py verify` reports no missing chunk.

Inputs:

- K₃(θ) at each candidate row's θ: `wpd.py k3at RUN 1A --sb 3e-4 --mu 1e-5 --theta θ` (PROVED about p1A's background, as
  stored).
- F, the largest of log₁₀(2·grho_up6) over the four elements' store/gphi records (PROVED, as stored). (2,1) gives 2.3024.
  [R-K3-DEC] With (2,2)'s record, written 06:14:11 UTC (grho_up6 48.6703, 1.9883), all four are in and F = 2.3024
  (computed, grho.py on a copy).
- ϱ_t(r) and f(r) at the row r, from the evaluator with a K₃ table scaled to K₃(θ_r) (FLOAT), and with R_ρ and R₀
  multiplied by q_ρ and q₀ and s_ρ by q_s (S/rk3dec/code_fix/levelM_pf7c_rs.py, PF_RRHO, PF_RR0 and PF_SRHO; at 1, 1
  and 1 it is the evaluator run here). At (0.6875, 0.8) under B with q_ρ = q₀ = q_s = 1 the Bhighr run gives them.
  [R-K3-DEC]
- S, the S_F loss: 0.86 from WP-PROV's H run (outer face, element (1,1) only; partial, FLOAT, a lower end of the full
  loss), until G has run on all four elements.
- M, the M2 term: from an H run with S_F and the k3at K₃ together if it has been run; otherwise the worst case
  log₁₀(K₃(θ_r)/2,749.65), 0.89 at θ 11/16 (estimated).
- B₃ ≈ 1.2·10⁻²⁴, the certificate size (R-PREFLIGHT; estimated).
- q_ρ and q₀ [R-K3-DEC, added after WP-G1's report]: the row constants R_ρ and R₀ as H will take them, over the case
  file's (1DA_form_cr1.json at θ 0.6875: R_rho 1.65172e15, R_0 2.35164e14), which the evaluator's own tables match. 1 if H
  keeps the case file's; G's on a copy of the store if `rowc.py hconv` feeds H (WP-G1 §4 item 4), in the form rowc passes
  (factored by default, per cell if H is given per-cell rows). FLOAT.
- q_s [R-K3-DEC, added after R-WP-F1]: the s_ρ H will take (F1c's cinf_k.json, R-WP-F1 l.463) over the evaluator's
  4.109·10⁹. R-WP-F1 gives 3.586·10¹⁰ with the k₁ the text prescribes, so q_s = 8.7 (FLOAT); an upper end of R per cell
  in PORT-B (about 175 CPU-s, R-WP-F1) would lower it. 1 if H keeps the stub.
- s_η0 [R-K3-DEC, added after R-WP-F1]: no producer yet (WP-F2 is building one); the case file's 3.328·10⁸ until then.
  It enters item 2a only.

The row r is the row S5 has picked if S5 has finished. Otherwise every row S5 may still pick is checked and the worst
decides; by default that is the floor −0.10 ϱ_t row.

Keep B if, at r, both hold:

1. ϱ_t(r) − log₁₀ B₃ − F − S − M ≥ 0.5, i.e. ϱ_t(r) + 23.92 − F − S − M ≥ 0.5 (ϱ_t at q_ρ, q₀ and q_s [R-K3-DEC]).
2. f(r) − S − M ≥ log₁₀ B^Ξ_max + 0.5, with B^Ξ_max the largest certificate estimate on record (about 1.7·10⁻²⁹ on the
   reference's strip, R-SCOPE-W m3; estimated).
2a. [R-K3-DEC] log₁₀ η₀^♯ ≥ log₁₀ η₀ + 0.5, with η₀ the enclosure of lem:appc-data (S-DATA's estimate, about 10⁻³¹,
   until it is computed) and η₀^♯ = min(𝔰₁/2, (r/2)/(q₀R₀ + r_M0), 𝔰₁/(4 s_η0)). With the case file's s_η0 the middle
   term binds: η₀^♯ ≥ 2.13·10⁻¹⁸/q₀ at the case row whatever K₃, and 2a holds for q₀ up to about 10¹³. s_η0 has no
   producer yet, so 2a is read conditionally: it holds if also s_η0 ≤ 𝔰₁(r)/(4·10^0.5·η₀), about 3·10²³ at the front
   maximum on the B line (1.8·10²² at R-SCOPE-W's maxlev 𝔰₁); check that one inequality when WP-F2 gives s_η0. Items 1
   and 2 do not contain s_η0 (run RBS, s_η0 ×10⁵, left f and ϱ_t unchanged at every x), so the rule does not wait for
   WP-F2. If s_η0 exceeds q₀·𝔰₁(r)/(8.5·10⁻¹⁸) (4.4·10¹⁰ at the front maximum, 2.6·10¹² at the floor row, at q₀ = 1) the
   third term binds and η₀^♯ falls as 1/K₃, B's 0.72–0.75 decade below A's; if it exceeds the 2a bound, 2a becomes a K₃
   criterion and item 3 takes the loosest tolerance at which 2a holds as well.

On the present inputs (S 0.86, M 0.89), condition 1 holds for F ≤ 2.63 (𝒢^ρ ≤ about 214) at the front maximum (ϱ_t
−19.039) and for F ≤ 2.45 (𝒢^ρ ≤ about 140) at the floor −0.10 row (ϱ_t −19.221; B reaches it at x ≈ 0.3). (2,1) passes
both, at 0.83 and 0.65. Condition 2 holds with 2.8 decades to spare at the front maximum and 4.6 at the floor row.

The rule is provisional on S. The full S_F comes only from G on all four elements, after the post-passes (R-WP-PROV
steps 1 and 6). Hold finish (R-WP-GF §8 steps 3 and 9) until the rule has been read again with it. If it then fails,
retol after the post-passes as §7 says; R-WP-PROV's step 4 adds a level after the post-passes in the same way.

**G's row constants** [R-K3-DEC, after WP-G1's report and R-WP-G1]. ϱ_t(r) falls by at most log₁₀ q_ρ and f does not
move (measured on the B line: 2.62–2.77 decades at q_ρ = q₀ = 694, against log₁₀ 694 = 2.84; S/rk3dec/eval, run RBG). So
item 1 holds without a rerun if log₁₀ q_ρ ≤ m₁ − 0.5, m₁ being item 1's margin at q_ρ = 1. On the present inputs:
q_ρ ≤ 2.1 at the front maximum and ≤ 1.4 at the floor −0.10 row under B; ≤ 11 and ≤ 7.4 under A (M 0.17). A lower M
from the H run multiplies each bound by 10^(0.89 − M). Past the bound, rerun the evaluator with q_ρ and q₀ (§7 step 3).
G's stub alone gives q_ρ 3.54 per cell and 13.7 factored (WP-G1 §3, FLOAT), before any excess of the store. Per cell, B
keeps the floor row only if M ≤ 0.49 (the front maximum, M ≤ 0.67) and A keeps both; factored, neither option keeps the
floor row at any M, and item 3's exit applies. So decide, before DONE, which form of R_ρ H takes, and run the H run that
gives M. After any retol, run G again on a new copy before reading the rule again: a retol refines more leaves, which can
only lower the store's part of q_ρ.

**s_ρ** [R-K3-DEC, after R-WP-F1]. s_ρ enters ϱ through rt3 = log(𝔰₁/(4 s_ρ)) (levelM_pf7c.py l.2767), which falls
with K₃ through 𝔰₁. At q_s = 8.7 on the B line (θ 11/16, split 0.8) f and ϱ_t are unchanged at all twelve x (computed,
S/rk3dec/eval run RBS): rt3 stays 3.18 decades above ϱ at x 0.95. rt3 contains neither r nor R_ρ, and q_ρ lowers only
rt2, by at most log₁₀ q_ρ, so the q_ρ bounds above stand for q_s ≤ 8.7 on that line: ϱ_t(q_ρ, q_s) ≥ ϱ_t(1, 1) −
log₁₀ q_ρ. At another θ (the θ 5/8 rows' 𝔰₁ is about 2.8 times smaller, estimated) or a larger q_s, rerun with q_s (§7
step 3).

If B fails:

3. Retol only if some tolerance passes. Once a retol at tol completes, K₃(θ) ≤ (1 + tol)·L·ρ_θ, with ρ_θ the largest leaf
   ratio k3(θ, 3·10⁻⁴)/k3(11/16, 10⁻⁴) (about 1.004 at θ 11/16 and up to 2.85 at 5/8 on level 0, computed; k3at
   reads the true figure once the pass ends), and M becomes max(0, log₁₀(K₃/2,749.65) − g), with g
   the gap the H run measures (g = 0 without one). Take the loosest tol for which conditions 1 and 2 hold with that M.
   No tolerance takes K₃ below about L = 3,791 (the true sup on the record's provisional background), and 0.08 leaves up
   to 4,095. So if condition 1 fails even with M = max(0, 0.174 − g), no K₃ option saves the row: change the row or
   refine F and G instead. [R-K3-DEC] Through q_ρ the remedy is per-cell rows for H or more refinement of the store;
   through q_s, PORT-B's upper end of R per cell.
4. Price it from §4.3 at the contraction c read where a retol runs: contraction.py over every level at DONE, strip
   kind, parents below ten times the threshold (the deepest 'thr' levels), c ≈ (1 − T/P)/(r − T/P), with r the median over
   those parents of the largest strip child's own k3 over the parent's k3, P the parent's k3 and T 2,450–3,100. Level 1
   alone gives c at 2 to 1,220 times the threshold, not in the retol's range. Choose A only if c ≥ 32 or the margin
   demands it.

## 7. Procedure at DONE.json

[R-K3-DEC: revised. Step 0's claim check, step 2's 𝒢^ρ source, step 4's way of stopping, the order after the post-passes
and S5's tolerance were changed.] The paths are RUN = S/wpdp/runs/p1A and P = S/wpdp. The owner runs everything, with
the job rules (autogroup 10, oom_score_adj 800, nice, one thread, a free-memory check). Nothing touches RUN before
DONE.json exists.

**0. Workers exited, no claim held.**

- `pgrep -af '[w]orker.sh .*p1A'` and `pgrep -af '[w]pd.py .*p1A'` both empty. A read-only job on a copy whose path holds
  "p1A" also matches; that only delays.
- `find $RUN/claims -mindepth 1 -maxdepth 2 -type d \( -name 'c?????' -o -name 'refine_L??' -o -name 'el_*_*' \)` prints
  nothing. The empty directories claims/L00 and claims/gphi stay; they are not claims.
- No addq, retol or enable is running.

**1. Completion (R-WP-PROV step 1a), before any post-pass.**

- Read DONE.json and the last refine.log line. Require `complete: true` and `hot: 0`.
- Otherwise `python3 $P/wpd.py retol $RUN thr --maxlev <maxlev + 1>`, then `bash $P/run/wpd_run.sh resume $RUN 2`, and
  step 0 again at the next DONE.json; one level at a time until `hot: 0`. Each retol renames DONE.json to
  DONE.json.tol_thr, replacing an earlier file of that name (refine.log and config.json's tol_history keep the record),
  and removes claims/refine_L<last>.
- R-WP-PROV's table puts 1a after its step 1, the post-pass installs. It has to come first here: no retol may overlap an
  addq (R-WP-CPL M3).

**2. Inputs of the rule (§6).**

- 𝒢^ρ, read only, from the store's records: `python3 -I S/rk3dec/code_fix/grho.py $RUN` (md5 5e904c93). It checks each
  store/gphi/el_i_j.npz against its .sha256, prints grho_up6 and log₁₀(2·grho_up6) and the largest, F, and exits 2 unless
  all four are present and complete; then wait.
- `python3 $P/wpd.py verify $RUN` (the owner's): no missing chunk.
- K₃ at the run's constants: refine.log `cases.1A.k3_upper` (PROVED, as stored).
- At each candidate row's θ: `python3 $P/wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta 11/16`, and the same with 5/8
  and 3/4. It reads the store only. Check: the same command at `--sb 1e-4 --theta 11/16` equals refine.log's k3_upper and
  is below 21,332.03 (wpd's selftest makes the same comparison).
- q_ρ and q₀ [R-K3-DEC], provisional: copy RUN's config.json, levels/ and every chunk whose sha256 equals its .sha256
  into a new directory outside S/wpdp (as S/wpg1/p1Acopy was made); never point G at RUN. In S/wpg1, diag_store.py on
  the copy (13 CPU-s: where any excess sits) and G with NAMES=0,phi at K = 50, as WP-G1 §3's store run (300–400 CPU-s;
  600–700 with the per-cell R_ρ). q_ρ = R_ρ/1.65172e15 and q₀ = R₀/2.35164e14 in the form rowc passes to H. Check: the
  store digest equal before and after; SHA256SUMS verifies. The definitive values come from WP-G1 §6 at step 5.9.
- q_s [R-K3-DEC]: s_ρ from F1c's cinf_k.json over 4.109·10⁹ (R-WP-F1's 3.586·10¹⁰ gives 8.7). s_η0: WP-F2's value
  once it exists; until then item 2a is read conditionally (§6).

**3. Decide (§6).**

- If the row's θ or K₃ differs from Bhighr's, or log₁₀ q_ρ is past §6's bound, or q_s is above 8.7, rerun the evaluator
  in a copy: S/k3dec/eval/scr.sh with a table scaled to the k3at value (S/k3dec/tools/mktables.py), or
  S/rk3dec/eval/scrS.sh with q_ρ, q₀, q_s and q_η (s_η0 over 3.328·10⁸; 1 until WP-F2) as its fifth to eighth arguments
  (code_fix/levelM_pf7c_rs.py): about 35 min wall, 4 CPU-min. [R-K3-DEC]
- Use the H run of §6 if it has been run; otherwise M's worst case.

**4. Retol, only if chosen. It must finish before any addq starts.**

- Workers have exited at DONE.json; otherwise `bash $P/run/wpd_run.sh stop $RUN`, then step 0.
- One level at a time: `python3 $P/wpd.py retol $RUN <tol> --maxlev <last level + 1>`, then
  `bash $P/run/wpd_run.sh resume $RUN 2`. The refine writes the next level and the workers compute it; the refine after
  it writes DONE.json, with `complete: false` while leaves above (1 + tol) L remain and `complete: true` once none do,
  and the workers exit.
- At each such DONE.json read refine.log's line: `hot`, and so the size of the next level (8 × hot, less the children
  outside every D^κ). To go on, run the same retol with --maxlev one higher and resume.
- To stop: `python3 $P/wpd.py retol $RUN thr` (no --maxlev) and resume. Every leaf is already below the threshold and no
  chunk is pending, so the next refine writes `complete: true` and no new level.
- Stopping between levels costs nothing. Stopping inside a level saves nothing: its pending chunks are still handed out
  and computed before the next refine, and wpd has no removal.
- K₃ is sound either way: children never raise k3, so K₃ is the largest leaf.

**5. Post-passes, R-WP-GF §8 order.** No extension step is needed: addq walks every level, so the new leaves are covered.

1. Workers have exited.
2. cpl addq (S/cplmod_p1A, 15288c29) until it writes 0 chunks; cplcheck; verify.
3. Finish: hold it. The rule is read again with the full S_F first (§6), and finish packs the store with its sidecars,
   so every addq must come before it (R-WP-CPL).
4. 042da6c7 install, selftest 65/65, `enable --l4 0 --cf --cf-phic fast`, resume.
5. Verify.
6. cpf2 addq (S/cpfmod2gf_p1A, c097ac5a), detached, until 0 chunks; cpfcheck2; verify.
7. ax addq (S/axmod_p1A f99b6236, WPAX_CPF=cpf2); axcheck_fix, axcheck, verify.
8. K₃ needs no check.
9. The float budget check: R-WP-PROV's pass on the store (its steps 1–7: digest, K₃ per row, 𝔰₁^Ξ, F, G and the H run),
   which gives the full S_F and the M2 gap, and WP-G1 §6's G run with rowc, which gives the definitive q_ρ and q₀; q_s
   from F1c's cinf_k.json, and s_η0 from WP-F2 for item 2a if it has reported; then the rule of §6 again; then finish.
   Runs that evaluate Σ^Π on store cells need the clamped provider (R-WP-PROV2), or they fail closed (R-WP-F1).
   [R-K3-DEC: G, q_s, s_η0 and the clamp added]

Never run retol while a worker or an addq runs: retol and addq both write config.json without a lock (R-WP-CPL M3). If
the rule fails at item 9, retol after the post-passes, as R-WP-PROV's step 4 does for its levels: workers exited, no
addq running, step 4 above, then every addq again until each writes 0 chunks, with its check, and verify. Run finish
only after that.

**S5's timing.** S5 starts on the reference rerun's two cores when they free, about 14 Dec 19:00–21:00 UTC (30–125
CPU-h, R-SCOPE-W), without waiting for DONE. Its certificates are held against the element targets ϱ_ij = ϱ_t/(2𝒢^ρ_ij)
(eq:appc-target, P-APPC2). A tail tolerance on B^ϱ_ij must therefore sit below ϱ_t(r) − F − S − M: under B about −19.22
− 2.30 − 0.86 − 0.89 ≈ −23.3 at the floor −0.10 row with (2,1) binding (−23.1 at the front maximum), and lower by any
excess of the binding factor over 2.30 and of the full S_F over 0.86, and by log₁₀ q_ρ once H takes G's R_ρ
(estimated). Against the case target instead of the
element's, the figure is about −21.0 at the floor row (the −20.8 first given here was the front maximum's). A tighter
K₃ later only relaxes it.

## 8. What is left open

1. **The strip's contraction per level is unmeasured.** Level 1 should exist about 07:30–08:00 UTC (estimated);
   contraction.py reads it in seconds. Every cost in §4.3 scales with it. [R-K3-DEC] Level 1 gives c at 2 to 1,220 times
   the threshold; a retol runs between 21,332 and about 4,100, which only the deepest 'thr' levels reach (§6, item 4).
   [R-K3-DEC] Level 1 has 2,560 cells in 80 chunks. On its first two chunks (eight (1,1) parents at 2.2–10.8 times the
   threshold) the largest child is 2,702–5,831, 0.025–0.057 of its parent, and no child is hot (computed); with T
   2,450–3,100 that is c of about 64 or more where the formula applies (estimated). The largest child grows about as
   the square root of the parent's k3, so the largest parents' children may stay hot. Level 1 takes about 7.5 hours on
   two workers (to about 14:00–14:30 UTC on 13 Dec), so DONE.json may come on 13 or 14 Dec if few level-1 leaves are hot
   (estimated), earlier than the 14–16 Dec of §3.
2. **The M2 gap after the S_F rise** (0.02–0.89 decade) needs the H run with S_F and B's K₃ together.
3. **(2,2).** 𝒢^ρ is still running, and 496 of its cells are unread. Its t row 4 may reach about 7,000–7,400 (estimated)
   and become the cover's maximum. [R-K3-DEC] At 04:58 UTC 400 are unread, and t row 4 σ row 1 gives 8,246.57 = 2.175 L
   (computed), the cover's largest non-hot value. 𝒢^Φ (2,2) was at batch 124 of 162 at 05:10 UTC, about 2 min a batch:
   done about 06:10–06:30 UTC (estimated), well before DONE. [R-K3-DEC] Written 06:14:11 UTC: grho_up6 48.6703,
   log₁₀(2·grho_up6) 1.9883, below (2,1)'s 2.3024 (computed).
4. **The background.** The xprobe values are provisional, not production ĝ; the strip blend is unchecked.
5. **Rows priced only by bound.** Only (0.6875, 0.8) was run under B; the θ 0.625 and 0.75 rows are priced by the K₃
   ratio (estimated).
6. **Recorded, not repaired:** R-SCOPE-P's 34 against 31; SCOPE-W's post-pass days against the serial recipe's 9–70.
7. **G's row constants** [R-K3-DEC]. On the level-0 store WP-G1 finds R₀ and Φ (so R_ρ) about 600–700 times the stub's,
   in two bands of G's grid that straddle the hot rows' outer edges (v [1.74, 1.87] and [2.13, 2.26]). 0.127 of each band
   cell is neighbour row; the hot leaf enters through a 0.0026 sliver, since the store provider takes the max over every
   leaf a piece meets. 'thr' refines those leaves, and at level 1 the children along the slivers hold no strip point (the
   strip is [1.9625, 2.0375]). On p1A's first two level-1 chunks ((1,1), complete 07:01 UTC) those children's letters
   are at or below the neighbour row's (L3 0.27–1.06 decades below, 5.3–5.8 below the parent), k3 1,269–1,326 (computed).
   How far R₀ and R_ρ fall after 'thr' is not measured: the neighbour rows keep 0.6–1.4 decades of their own excess on
   the letters, so very roughly 3–8 times G's stub may remain (estimated). G's own looseness on the stub (q_ρ 3.54 per
   cell, 13.7 factored) remains whatever the store does.
8. **s_ρ and s_η0** [R-K3-DEC, after R-WP-F1]. R-WP-F1 finds s_ρ = 3.586·10¹⁰ with the text's k₁, 8.7 times the
   evaluator's stub (FLOAT), and no producer for s_η0 (WP-F2 is building one). Neither moves the rule on the B line at
   θ 11/16: with s_ρ ×8.7 and s_η0 ×10⁵ together, f and ϱ_t are unchanged at all twelve x (computed, S/rk3dec/eval run
   RBS). s_η0 enters item 2a only, which is read conditionally until WP-F2 reports; s_ρ is read through q_s, and the
   θ 5/8 rows have not been run with it. Σ^Π on store cells needs the clamped provider (R-WP-PROV2).

## 9. Tools and data (S/k3dec; md5 prefixes)

| file | md5 | what it is |
|---|---|---|
| j.sh | e9c764e8 | job wrapper |
| copychunks.py | e287f0f3 | — |
| census.py | 95876313 | — |
| region.py | a977a947 | — |
| k3table.py | fb366fe0 | — |
| check34.py | b5f2b562 | — |
| mktables.py | e4d66137 | — |
| hotratio.py | 9b1ca3c0 | — |
| scanprof.py | 20cf514d | — |
| xprobe.py | d166cc2a | — |
| contraction.py | 4f236cf4 | — |
| striptree.py | 986879b4 | the uncapped model behind the incident |
| striptree2.py | 681560ec | — |
| optcost.py | da19927b | — |
| costmodel.py | 74dcb56c | — |
| readfront.py | a9296f65 | — |
| pricetab.py | c3e9d2d1 | — |
| xmatch.py | 9ee55028 | — |
| eval/scr.sh | f8113127 | restricted evaluator run |
| eval/XL_r.txt | 4b688931 | the 12 x levels |
| eval/levelM_pf7c.py | 265be42a | the evaluator |
| eval/K3_Bhigh.json | 9db18ab7 | — |
| eval/K3_A.json | eee4b9de | — |
| eval/K3_T25.json | 6ee844a1 | — |
| eval/K3_Blow.json | a6642a1d | — |

**Data files:**

- striptree2.json 903a7808, optcost2.json a51ea751
- Bhighr JSON ce506027, eval/price.json 1c746a02
- hotratio.json 76cc5054, xprobe.npz/json
- census.npz and region.json (as of 04:19 UTC)

**Job peaks:** the evaluator 1,056 MB; xprobe 0.2–0.4 GB; the models ≤ 84 MB.

**CPU used in all:** about 30 CPU-min (estimated from process records). The workspace is 4.4 MB.
