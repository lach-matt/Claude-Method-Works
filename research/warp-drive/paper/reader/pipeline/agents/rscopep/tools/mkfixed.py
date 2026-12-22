# R-SCOPE-P: build S/rscopep/SCOPE-P.fixed.md from S/reader/reports/SCOPE-P.md (read only).
# Line-range replacements use the ORIGINAL's 1-based line numbers (applied bottom-up); string edits must match once.
import sys, hashlib
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
SRC = S + '/reader/reports/SCOPE-P.md'; DST = S + '/rscopep/SCOPE-P.fixed.md'
src = open(SRC, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == 'dabcc99f8586623e8c686d44377eaf63'
B = dict(l.split('=', 1) for l in open(S + '/rscopep/tools/bfill.txt', encoding='utf-8').read().splitlines() if '=' in l)
L = src.split('\n')
T = '[R-SCOPE-P]'

def rep(line, old, new):
    assert line.count(old) == 1, (old, line)
    return line.replace(old, new)

def block(a, b, text):
    """replace original lines a..b (1-based, inclusive) by text"""
    return (a, b, text)

R = []
# ---------------------------------------------------------------- §9 item 6 (l.803-805)
R.append(block(804, 805, f"""   W on the full store is unmeasured. {T} Under a constant s_u = 2 W falls to the stub's value exactly on the
   46-chunk copy (R-SCOPE-P run B46su2, 11.928498); under a continuous s_u(p) it is unmeasured."""))
# ---------------------------------------------------------------- §9 items 1-2 (l.794-797)
R.append(block(794, 797, f"""1. **𝔰₁ and K₃:** whether the seam rows clear under refinement, and where the cleared leaves stop (§6 M1). {T} Whatever
   they do, K₃ is at least the largest non-hot leaf of the cover, 6,788.6 in (2,1) so far (§6 M0), unless `wpd.py retol
   0.08` is run; what that pass costs is unmeasured. This is the largest term in §7.1.
2. **n_x for the fine tier on production data** (§6 M5). {T} The 16–32 here comes from one point of the provisional
   background (8–16 in the original; m1 of R-SCOPE-P)."""))
# ---------------------------------------------------------------- §7.2-7.4 (l.709-780)
R.append(block(709, 780, f"""### 7.2 Route per consumer {T} (rewritten: M1, M3, m1)

| consumer | route | CPU-h (estimated) | when |
|---|---|---|---|
| E | (b) with the vertex bound, fine tier on V0x's cells with x in 16–32 pieces, coarse tier at 2⁻⁶, s chosen by H's code at the row S5's margin picks, R2, split failures | 390–4,100, central 1,100 (s = 1.10, n_x 16) to 1,400 (s = 1.05, n_x 24) | enclosures from about 17 Dec as cores free (they need neither s nor the store); done about 29 Dec–1 Jan central |
| F | a constant s_u chosen by W (s_u(p) only if the seam rows stay hot and G needs the small value there); F on the full store with the final 𝔰₁ and x; one named level under the 125–450 (2,1)/(2,2) leaves only if H's code needs it | 0.5–35, central 1 | the constant-s_u measurement now; F's run about 17–21 Dec |
| G | build m1 (Ω̂ among 𝔣₂'s inputs); level 0; named leaves under the 70–90 arg-max cells if it binds | 1–60, central 3 | m1 by about 17 Dec; G's run about 17–21 Dec |
| K₃ | read now from every complete chunk at each candidate row's θ; at DONE.json (thr), before the post-passes, `wpd.py retol 0.08` or K₃ kept with x re-chosen (WP-D and H) | the read is free; the retol pass is unmeasured (tens of CPU-h by the level-0 counts; WP-D's model, which overstates it, 257–394 core-h of letters) plus the post-passes on its new leaves | decision about 14 Dec |
| S5 | SCOPE-W's row 5 on s1C_r's two cores, with the data checks; its margin picks the row | 30–125 (SCOPE-W's; not in the total), 4–12 GB | from about 14 Dec 19:00–21:00 |
| H | closing chain and re-pin on the one consistent set at S5's row (R-T-87 item 15) | about 5 | after R2 |
| measurements M3–M5 | §6, on cores S5 does not hold; M4 needs the owner's level writer (§6 M4) | about 5 | 15–18 Dec |
| **total** | | **about 400–4,200, central about 1,100–1,450** (about 4,500 with two full F levels; excluding S5, p1A's post-passes and a K₃ pass) | |

### 7.3 Builders' tasks, in order, each with what its reader must check {T} (reordered: M1, M3; the readers' checks of SCOPE-P's tasks kept)

1. **Now, read only: K₃ from every complete p1A chunk** (§6 M0), all four elements, at each candidate row's (μ, θ,
   s_flat), with k3b from the stored letters; and the constant-s_u F measurement (§3).
   - *Reader:* chunk sha256s; that k3b reproduces the stored k3_1A at the run's constants; may_1A used.
2. **Vertex bound in cpl (B blocks, operator norms, Gram/M).**
   - *Reader:* that the lemma (convexity at the eight vertices plus Weyl with the order-≥2 majorant and the radius) is
     stated and proved; that every vertex eigenvalue is outward-rounded; that the selftest's negative control fails; and
     that on the 27-point sets of WP-CPL §4.1 the new bound never falls below a point value and reproduces `vert.py`'s
     B_2_3 0.60 % at 2⁻⁷ to within float noise.
3. **E's per-cell driver (route (b)).**
   - *Reader:* that each (u, v) cell maps outward into chart boxes covering it (strip to u* included, WPE §6 condition 1);
     that no box straddles x = 0; that each cell's end is the maximum (or minimum) over every piece meeting it; that
     R2's input names, shapes and units match WPE-K's provider; that a failing cell is split by Lemma 3 and its earlier
     passes kept; the CPU per box against §2 (b); and n_x = 16 as the default, with failures left to the split pass.
4. **M1 and M2 at p1A's level 1 (read only).**
   - *Reader:* chunk sha256s, `_raw` use, the classification by the strip's edges, the K₃ decision rule of §6 as
     corrected, and the point-value check of k3 inside the strip.
5. **G's m1 adapter and the 𝔣 port.**
   - *Reader:* that WPF's per-cell forms are evaluated on G's cells with the store's letters; that 𝔣₀ and 𝔣₁ match the
     text at 87:5825–5826; that 𝔣₂'s branch is decided by outward bounds or 𝔣₂ itself taken (87:6398), with Ω̂
     enclosed per cell; monotonicity (WPP §1.3); and a selftest against WPP's evaluator values at the validation nodes.
6. **s_u for F, used by every consumer that reads C₁^Π.**
   - *What:* first a constant s_u chosen by W itself (a scan of W, not of the bracket maximum, over s_u = 2^k); only if
     the seam rows stay hot and G needs the small value there, a positive continuous function: the scan's value on
     the seam rows, 2 elsewhere, joined linearly across a band of cover cells; each cover cell's 𝔲₁ and 𝔲₁⁻¹ enclosed
     over the cell. A constant s_u = 2 already returns W to the stub's value on the 46-chunk copy (§3).
   - *Reader:* that 𝔲₁ is positive and continuous on D̄ and fixed before the constants are evaluated
     (lem:tl5-hfxi-choices, 87:10307; lem:tl5-hfpi-c1); that each cell's upper end of 𝔲₁ and of 𝔲₁⁻¹ uses the
     function's maximum and minimum over the closed cell, outward-rounded; that the same 𝔲₁ reaches G's adapter and H;
     and W on the 46-chunk copy beside 12.471568 with the same provider md5.
7. **At DONE.json (thr), before the post-passes: the K₃ decision** (WP-D and H): `wpd.py retol 0.08` over the whole
   cover, or K₃ kept and x re-chosen by an evaluator run as SCOPE-R's.
   - *Reader:* K₃ read only with DONE.json complete and no hot leaf (R-WP-PROV step 1a); for retol, wpd's own command
     (DONE.json renamed aside), and the post-passes extended to the new leaves.
8. **S5 on s1C_r's two cores from about 14 Dec 19:00–21:00** (SCOPE-W's corrected plan, row 5), with the data checks.
9. **E's enclosures, as soon as tasks 2–3 pass and a core is free.** They read neither the store nor K₃, and
   λ_P(s) = λ_P(1)/s exactly, so they do not wait for s.
   - *Reader:* the rates' md5 (V0x), the provider's md5, every cell's enclosure from task 3's driver.
10. **M3 and M5** on cores S5 does not hold; **M4** once the owner's level writer exists (§6 M4). *Reader:* as in §6.
11. **After the post-passes: F and G on the full store, K₃ per row; S5's margin picks the row; H's code solves for s
    there.**
    - *Reader:* that one store digest, one rate set and one leaf are used throughout (R-T-87 item 15), and that m is
      computed by H's code at that row, not by §7.1's arithmetic.
12. **R2 at V0x·s on all 26,713 cells, then splits.**
    - *Reader:* zero failing pieces, the rates' md5, the provider's md5.
13. **F's or G's named level, if task 11 calls for it** (F: the 125–450 leaves of (2,1) and (2,2) in §3).
    - *Reader:* the planner's tiling check and the before/after W on the same code.
14. **H's closing chain and re-pin on the one consistent set.**
    - *Reader:* R-T-87 item 15; every certificate re-held after any refinement.

### 7.4 Calendar {T} (rewritten: M3; estimated; this machine, at most 96 CPU-h a day, less while other agents run)

| when | what |
|---|---|
| now to about 06:30–07:00 UTC 13 Dec | p1A's level 0 (two workers; 9.3 minutes a chunk lately). s1C_r holds two threads until about 19:00–21:00 UTC 14 Dec |
| 13 Dec | the K₃ read on every chunk (free); p1A's level 1 (about 18:00–20:00 UTC); M1 and M2 that evening; builders on tasks 2, 3, 5 and 6 (no production CPU) |
| about 14 Dec | DONE.json (thr) or further K₃ levels; the K₃ decision (task 7) before the post-passes |
| from about 14 Dec 19:00–21:00 | S5 on s1C_r's two cores, 30–125 CPU-h, about 1–2 days (to about 15–17 Dec) |
| about 14–20 Dec | p1A's post-passes, 125–240 CPU-h, cpl and cpf2 serial (SCOPE-W, R-SCOPE-W m8), plus a retol pass if chosen |
| from about 17 Dec | E's enclosures on the cores S5 frees, about two cores until the post-passes end, then four |
| about 17–21 Dec | F and G on the full store; the row from S5; s from H's code (task 11); M3 and M5 beside |
| to about 29 Dec–1 Jan | E's enclosures, central 1,100–1,400 CPU-h |
| about 1–5 Jan | R2, splits, H's closing chain and re-pin, readers |

**Central completion about 1–5 Jan. Optimistic about 24 Dec. Pessimistic February.**

If M1 shows the strip stays hot, nothing here certifies (1, D_A). The smallest change is outside E, F and G:
- a blend whose third derivative is bounded in the strip, or a strip-specific K₃ bound (WP-GF);
- or, if the hotness is from straddling, cells split at the strip's edges.

If the whole calendar must shrink, the next smallest changes are these:
- a larger s (each 1 % buys margin for E at 0.04 decades), which S5's front row makes more affordable;
- sharing the jets across a cell's x-pieces in the driver. The (t, σ) part of the background's Chebyshev evaluation is
  common to them, and that could halve the fine tier."""))
# ---------------------------------------------------------------- §7.1 (l.677-707)
R.append(block(677, 707, f"""### 7.1 The single budget (estimated, FLOAT) {T} (rewritten: M2; the original's table is withdrawn)

H's ε̄ = min(ε_cl, ε_*), with ε_cl = 0.1/(K_c(S_F + S_M)) and ε_* ∝ 𝔰₁/W. To first order, at a row where ε_* binds:

m ≈ m_row − 4.0·(s − 1) − max(ΔW + Δ𝔰_ε, ΔS − g) − Δ_ϱ(K₃) − a

- m_row is element (2,1)'s margin at the row, a ϱ-margin (ϱ_21 = ϱ_t/10^2.187 against B₃; R-PREFLIGHT). With R-PHI-C's
  allowance it is 0.964 at the present pin's leaf on V0x (W-L2); 0.41 at RC7cr's rule row on the evaluator's rates
  (W-L2; V0x not run) and 0.51 in R-PREFLIGHT; 1.20 at the same-floor row; 2.09–2.23 on PREFLIGHT's front. SCOPE-W's
  corrected plan picks the row on the front from S5's margin.
- 4.0·(s − 1) is the rate margin (§1.4).
- ΔW is F's rise in W over W-L2's proved W, the ax letters (0.0075–0.106 at level 0, WP-AX) included.
- ΔS is the rise of log₁₀(S_F,outer + S_F,inner + S_M). S_F is the sum of the two faces (87:4619). S_M is 50.6 % of
  S_F + S_M at the present pin's row (1DA_form_cr1.json: 4.393·10¹³ against 4.296·10¹³); the 62 % of the original was
  h_selftest's planted row.
- g is how far ε_* binds below ε_cl: 0.094 at the evaluator's XSC row (W +0.1051 against 𝔰_*'s 0.011), about 0.06 at
  V0x's present-pin row (W +0.0736).
- Δ𝔰_ε and Δ_ϱ(K₃) are K₃'s effects through 𝔰₁ in ε^♯, η₀^♯ and ϱ^♯ (eq:appc-budgets) and through the re-choice of x.
  SCOPE-R's k3run measured the net: ϱ −0.0945 and f −0.0010 for K₃ × 1.382 at (1, D_A), and ϱ −0.147 for × 1.235 at
  (1, D*). The cost is on ϱ, about 0.7–1.6 decades per decade of K₃, so Δ𝔰_ε is small and Δ_ϱ is not.
- a is everything else (ϖ′ fully served; the couplings into F, small at level 0).
- h.py on the case file (FLOAT; R-SCOPE-P's h/hruns.sh) measures two responses directly. S_F's face-sum rise of 1.237
  costs ϱ_t 0.96 whether or not W rises (the closing branch binds; 1.31 on the outer face alone). W +0.543 alone costs
  ϱ_t 0.29 and f 0.50, and moves the pick to θ = 0.625. WP-PROV's state costs 0.52 on the face sum, not 0.86.

K₃ is at least 6,788.6 on the finished store whatever the seam rows do (§6 M0), 2.47 times the case's 2,749.65, unless
`wpd.py retol 0.08` is run; RIG-LIE2 proves K₃ ≥ 3,791.25 in any case. So Δ_ϱ(K₃) is about 0.26–0.63 with K₃ kept and
about 0.06–0.10 near 1.08 L (SCOPE-R's KL and K8 rows), both estimated.

| setting (present pin's leaf, m_row 0.964, s = 1.05) | m (decades, estimated) |
|---|---|
| F at level 0 (ΔW 0.55–0.65), seam rows cleared, K₃ ≥ 6,788.6 kept | about −0.2 to +0.2 |
| F with s_u decoupled from the seams ({B['B_DW']}), seam rows cleared, K₃ kept | {B['B_M2']} |
| the same, K₃ brought near 1.08 L by `retol 0.08` | {B['B_M3']} |
| seam rows still hot (ΔS ≈ 0.96 on the 46-chunk copy), before K₃ | about −0.2 (h.py) |
| any of these on PREFLIGHT's front rows (m_row 2.09–2.23) | 1.1–1.3 more |
| s = 1.10 instead of 1.05 | 0.2 less |

The levers trade as follows:
- E's s costs 0.04 decades per 1 %.
- Decoupling F's s_u from the seam rows removes the level-0 ΔW of 0.544 ({B['B_LEVER']}).
- `retol 0.08` is worth about 0.2–0.5 decades of ϱ against keeping K₃ ≥ 6,788.6, at a cost not yet measured.
- One F level is worth roughly 0.1–0.3 decades of ΔW at a cost of hours.
- The row is worth 1.1–1.3 decades (the front against the present pin's leaf), at the cost SCOPE-W's C2 states.

So the order of decisions is K₃ and the seam rows first, then S5's row, then s, which sets E's resolution. s is chosen
by H's code at that row with the final K₃, W and S_F; this table is a guide and sets nothing."""))
# ---------------------------------------------------------------- §6 M4 tail (l.668 is the last line of M4's reader list) and M1 (l.627-637), head (l.618-626)
R.append(block(666, 666, L[666 - 1] + f"""
- {T} A named level also needs the owner's refine-named step, which R-WP-PROV records as not written (§3 step 4; m7,
  m8). Inside wpd.py it would move the md5 the provider pins for L4, so it must be a separate program importing wpd's
  `write_level`, `bisect` and `flags`, with DONE.json renamed aside as `retol` does. It is a builder task (§7.3 task 10)."""))
R.append(block(628, 639, f"""**M0. K₃ on every complete chunk, now (read only, seconds). {T} (new: M1)** For every complete chunk, all four
elements, form k3 from the stored letters with k3b at each candidate row's (μ, θ, s_flat), and report per element the
hot count and the largest non-hot k3. On chunks c00000–c00059 (copied 13 Dec 01:13 UTC) the largest non-hot k3 is
2,472.5 in (1,1), 2,568.3 in (1,2) and **6,788.6 in (2,1)** (L0/1791, t ∈ [0.539, 0.898], σ ∈ [0.474, 0.684],
x ∈ [−0.125, 0]; 6,803.9 at the case row's s_flat 3·10⁻⁴), median 2,309.9 there. 99 non-hot (2,1) leaves exceed the
case's 2,749.65, 42 exceed RIG-LIE2's L = 3,791.25 and 34 exceed 1.08 L. p1A's `thr` rule never refines them, so the
finished store's K₃ at θ = 11/16 is at least 6,788.6 whatever the seam rows do. (2,1)'s top σ-row (its seam with
(2,2)) is hot: 40 of its first 360 leaves, k3 3.3·10⁵–1.85·10⁷.

**M1. K₃ in the seam rows (read only, under 1 CPU-s).**
1. For every level-1 child, take k3_1A (raw and stored) and the parent's.
2. Classify the child as inside the strip (its v-range within [1.9625, 2.0375]), straddling an edge, or outside.
3. Report, per class, the child/parent ratio of k3 and the count still ≥ 21,332.

The reader checks the classification against the boxes and that the ratios use `_raw`, not min(own, parent).
- **If inside-strip children fall less than about fourfold,** they will not clear by maxlev. {T} Fourfold per level is
  the slowest rate that clears the worst leaf (1.85·10⁷ to 21,332, a factor 867 ≈ 4^4.9) by level 5, so slower
  contraction does not by itself mean the strip is hot inside. A point evaluation of k3 inside the strip, as RIG-LIE2
  evaluates its points, decides that. If it is hot inside, the K₃ pass grows about eightfold per level and 𝔰₁ falls
  about 5,040-fold. Stop and take it to WP-GF and H before any spend on E.
- **If only straddling children stay hot,** splitting at the strip's edges clears it.
- **If all clear,** K₃ is still at least the largest non-hot leaf of the cover, 6,788.6 in (2,1) so far (M0). {T} The
  original read "a cleared leaf may sit anywhere below 21,332, that is up to 8.3 times the interior maximum … One or two
  more K₃ levels in the strip (retol to about 2,600 there) would protect 𝔰₁". 2,600 is below RIG-LIE2's proved
  L = 3,791.25, and the leaves that set K₃ are (2,1)'s interior, not the strip. The lever is wpd.py's own `retol 0.08`
  (lines 736–750, LREF['1A'] = 3,791.25), which refines every leaf of the cover above 1.08 L = 4,094.6; or K₃ is kept
  and x re-chosen, which an evaluator run as SCOPE-R's measures in minutes. That is a decision for WP-D and H at
  DONE.json, before the post-passes."""))
R.append(block(618, 620, L[618 - 1] + '\n' + f"""UTC on 13 Dec (estimated). {T} (9.3 minutes a chunk from c00050, 23:44:55 UTC, to c00060, 01:17:56 UTC on 13 Dec, so
level 0 ends about 06:30–07:00 UTC.) Level 1 is then the children of the hot leaves:
- about 320 hot leaves: the 160 measured here plus the matching rows of elements (2,1) and (2,2) ({T} (2,1)'s top
  σ-row confirmed hot on the 60-chunk copy);"""))
# ---------------------------------------------------------------- §5 item 6 (l.585-587), item 3 (l.544)
R.append(block(585, 587, f"""   - *K₃ and 𝔰₁:* decisive (§6). The hot set at level 0 in the copy is 160 of 1,400 cells, exactly the σ-row on each side
     of the (1,1)/(1,2) seam: 5 t-columns × 16 x × 2 rows, k3 4.3·10⁴–1.85·10⁷, against an interior median of 1,383 and
     maximum of 2,568. {T} In element (2,1), not in the copy, the interior maximum is 6,788.6 (§6 M0), and that, not the
     strip, sets K₃ once the strip clears."""))
R.append(block(544, 544, f"""     level-0 leaf. n_x is 16–32 {T} (8–16 in the original; at 16 pieces B_0_3 costs 1.04 % with (t, σ) negligible and
     2.06 % at a median cell's (t, σ) size, against a 1 % fine tier at s = 1.05), against WP-CPL's assumed 100."""))
# ---------------------------------------------------------------- §4 (l.478-485, 501)
R.append(block(501, 501, rep(L[501 - 1], 'taking the worse branch where undecided |',
                                            f'taking 𝔣₂ (≥ both, 87:6398) where undecided; {T} all three carry Ω̂, enclosed per cell |')))
R.append(block(478, 485, f"""- G costs margin only when ΔS exceeds ΔW + Δ𝔰 + g (§7.1). {T} ΔS is the rise of log₁₀(S_F,outer + S_F,inner + S_M).
- At level 0, R-WP-PROV and WP-PROV measured S_F +0.75 decades with one element of four served (outer +1.131, inner
  +0.384). {T} S_M is 50.6 % of S_F + S_M at the present pin's row (1DA_form_cr1.json); the original's 62 % and 0.419
  were h_selftest's planted row (WPH l.401).
- On the 46-chunk copy S_F's outer face rises 1.60 decades, all of it from slabs on hot leaves. {T} The sum of the faces
  rises 1.237 decades and S_F + S_M about 0.96, which h.py prices at ϱ_t −0.96. While the seam rows stay hot, G
  alone exceeds the margin at the present pin's leaf by about 0.2 decade at s = 1.05 (§7.1), before K₃.
- Once they clear, the measured slabs return to within 3.5 % of the stub, so ΔS on elements (1,1) and (1,2) falls to
  about 0.02 at most. Elements (2,1) and (2,2) are unknown. WP-PROV's 0.44–0.75 is an upper guide if its rise has the
  same cause. G then binds only if ΔS exceeds ΔW + Δ𝔰 + g, which on these figures it does not."""))
# ---------------------------------------------------------------- §3 answer for F (l.433-440), lever (l.401-410), 0.094 (l.414-415)
R.append(block(433, 440, f"""**Answer for F.** {T} (rewritten: m5)
- Route: decouple s_u from the seam rows. The cheapest form is a constant s_u chosen by W itself rather than by the
  bracket maximum: {B['B_ANS']} Only if the seam rows stay hot and G, reading the same 𝔲₁, needs the small value there, a continuous
  s_u(p) in WPF's port (a
  builder-day with a reader, no text change). Then F on the full store after DONE.json and the post-passes, with the
  final 𝔰₁ and x (one consistent set).
- If W still exceeds what H's code needs at S5's row once (2,1) and (2,2) are served, one named level under the 125–450
  leaves: 9–34 CPU-h. Two levels at most about eight times that.
- Cost 0.5–35 CPU-h, central about 1. Calendar: the constant-s_u measurement now; F's run within a day of the
  post-passes, about 17–21 Dec; a named level, if needed, one more day."""))
R.append(block(414, 415, f"""- Whether F needs any level is a budget question, not a pass/fail one (§7.1). A rise ΔW costs about ΔW in the pins while
  ε_* binds, which it does at W-L2's W by 0.094 decades ({T} at the evaluator's XSC row; about 0.06 at V0x's)."""))
R.append(block(404, 410, rep(L[404 - 1], '**A lever with no text change (estimated).**', f'**A lever with no text change (estimated; {T} measured below).**') + '\n' + '\n'.join(L[405 - 1:410]) + f"""

{T} The stronger statement is lem:tl5-hfxi-choices (87:10307), carried to Θ by lem:tl5-hfxi-theta (g) (87:10390) and
to Π by the remark at 87:11076: the weights are used only through point values and continuity, and functions fixed
before the constants are evaluated, continuous on D̄ and multilinear on each of finitely many closed cells, are
allowed. A constant s_u is such a function, so the cheapest measurement is one F run with the scan replaced by a
constant: {B['B_LEV']}"""))
# ---------------------------------------------------------------- §2 answer for E (l.350-353), cost table (l.313-315), fine tier (l.302, 305)
R.append(block(350, 353, f"""**Answer for E.** Route (b) with the vertex bound and s = 1.05–1.10, {T} s chosen by H's code at the row S5's margin picks.
- Cost {T} 390–4,100 CPU-h, central about 1,100 (s = 1.10, n_x 16) to 1,400 (s = 1.05, n_x 24); 250–2,500, central 900,
  in the original, with n_x 8–16.
- Builders' work about four days with readers (§7). The enclosures need neither s nor the store, so they start as soon
  as the driver passes and cores free (about 17 Dec), and end about 29 Dec–1 Jan at the central figure (§7.4)."""))
R.append(block(313, 315, f"""| fine: boxes × x-pieces × CPU-s per box {T} | 13,000 × 16 × 5 = 289 CPU-h | 20,000 × 24 × 8 = 1,067 CPU-h (× 16: 711) | 26,713 × 32 × 13 = 3,087 CPU-h |
| coarse: boxes × x-pieces × (cpl M + cpf) | 2,880 × 8 × (12.7 + 3.5) = 104 CPU-h | 2,880 × 12 × ~37 = 357 CPU-h | ~1,000 CPU-h with cpf at MMAX = 3 |
| **E** {T} | **~390 CPU-h** | **~1,400 CPU-h (~1,070 at s = 1.10 with n_x 16)** | **~4,100 CPU-h** |"""))
R.append(block(302, 302, rep(L[302 - 1], 'cut x into 8–16 pieces', f'cut x into 16–32 pieces {T}')))
# ---------------------------------------------------------------- §1.6 (l.280)
R.append(block(280, 280, rep(L[280 - 1], 'fine boxes × 8–16 x-pieces**', f'fine boxes × 16–32 x-pieces** {T}')))
# ---------------------------------------------------------------- §1.4 (l.216-217)
R.append(block(216, 217, rep(L[216 - 1], 'It is linear in s because W carries e^(φ/2) and φ is', 'It is linear in s because φ is linear in the rates and W') + '\n' +
               f"and every target carry e^(φ/2) {T} (W-L2's WPE depth-2 leaf, where the closing binds, pays the same 0.04: 1.2038 → 1.1638)."))
# ---------------------------------------------------------------- §1.1 (l.130-131)
R.append(block(130, 131, f"""`ebud.py`'s to 0 at every cell. {T} ebud2's upper-end elasticities over λ (the ten B entries and √c Ω̂³) sum to 1.00000–1.00002
at every cell (degree-one homogeneity); the 1.00 to 1.33 (median 1.21) of the original is ebud.py's group sum, couplings
included, which are bilinear and of degree up to 5."""))
# ---------------------------------------------------------------- Summary 8 (l.106-109)
R.append(block(106, 109, L[106 - 1] + '\n' + L[107 - 1] + '\n' + f"""   within lem:tl5-hfpi-c1 as written (𝔲₁ any positive continuous function on D̄). {T} So is a constant s_u, and so is
   any function lem:tl5-hfxi-choices allows (87:10307). The budgeting lemma used for planning (§1.4) is FLOAT and
   nothing in the certificate rests on it."""))
# ---------------------------------------------------------------- Summary 6-7 (l.72-104)
R.append(block(73, 104, f"""6. **The three consumers share one budget (estimated, FLOAT). {T} (rewritten: M1, M2)** Element (2,1)'s margin is a
   ϱ-margin. With R-PHI-C's allowance it is 0.964 decades at the present pin's leaf on V0x (W-L2), 0.41–0.51 at the rule
   row of the text's faces, 1.20 at the same-floor row and 2.09–2.23 on PREFLIGHT's front (R-PREFLIGHT). SCOPE-W's
   corrected plan picks the row on the front from S5's margin. To first order, at a row where ε_* binds:

   m ≈ m_row − 4.0·(s − 1) − max(ΔW + Δ𝔰_ε, ΔS − g) − Δ_ϱ(K₃)

   - ΔW is F's rise in W.
   - ΔS is the rise of log₁₀(S_F,outer + S_F,inner + S_M): S_F is the sum of the two faces (87:4619), and S_M is 50.6 %
     of S_F + S_M at the present pin's row.
   - g is how far ε_* already binds: 0.094 at the evaluator's XSC row, about 0.06 at V0x's.
   - Δ𝔰_ε and Δ_ϱ(K₃) are K₃'s effects through 𝔰₁ and the re-choice of x. SCOPE-R measured them on ϱ, not f
     (K₃ × 1.382 cost ϱ 0.0945 at (1, D_A)), and the (2,1) margin pays ϱ directly.

   **K₃ is already fixed above the case's value.** Element (2,1)'s non-hot level-0 leaves reach k3 6,788.6 (60-chunk
   copy), and p1A refines only above 21,332, so the finished store's K₃ is at least 2.47 times the case's 2,749.65
   whatever the seam rows do; RIG-LIE2 proves K₃ ≥ 3,791 in any case, so Δ𝔰 = 0 is unreachable. By SCOPE-R's slopes
   K₃ ≥ 6,788.6 costs ϱ about 0.26–0.63 decades, unless wpd.py's `retol 0.08` (every leaf above 1.08 L refined)
   brings it near L, where it costs about 0.06–0.10.
   - The hot set at level 0 is the σ-row of leaves on each side of the (1,1)/(1,2) seam, k3 4.3·10⁴–1.85·10⁷, and the
     top σ-row of (2,1), its seam with (2,2). The interior maximum is 2,472 in (1,1), 2,568 in (1,2) and 6,788.6 in
     (2,1); (2,2) is unread.
   - At the present pin's leaf and s = 1.05: with F at level 0, about −0.2 to +0.2 with K₃ kept; with F's
     s_u decoupled from the seams and the seam rows cleared, {B['B_SUM6']}; with the seam rows hot (ΔS ≈ 0.96 on the
     46-chunk copy), about −0.2 before K₃ (h.py prices that state at ϱ_t −0.96). On the front rows the base is 1.1–1.3 decades larger.
   - So the budget cannot set s. H's code sets it, at the row S5's margin picks, with the final K₃, W and S_F.

7. **Recommendation. {T} (reordered against SCOPE-W's corrected plan: M1, M3)**
   1. Build now: the vertex bound, then E's per-cell driver, each with a reader; G's m1 adapter; for F, s_u decoupled
      from the seams (a constant chosen by W first, s_u(p) only if needed). None of this uses production CPU.
   2. Read now, free: K₃ from every complete p1A chunk, all four elements; p1A's level 1 for the seam rows and the
      letters' contraction.
   3. At DONE.json (thr), before the post-passes: `wpd.py retol 0.08` or K₃ kept with x re-chosen (WP-D and H).
   4. S5 on s1C_r's two cores from about 14 Dec 19:00–21:00 (SCOPE-W); M3 and M5 on cores S5 does not hold.
   5. E's enclosures as soon as the driver passes and a core is free: they need neither s nor the store (about 1,100–
      1,400 CPU-h central).
   6. After the post-passes (about 16–20 Dec): F and G on the full store, K₃ per row; S5's margin picks the row; H's
      code solves for s there. Then R2 at V0x·s and splits, and H's closing chain with the one consistent set.

   **Total about 400–4,200 CPU-h, central about 1,100–1,450, plus a K₃ pass if chosen (the original: 260–2,600, central
   about 915). Calendar: about 1–5 Jan central, about 24 Dec optimistic, February pessimistic.** If the seam rows stay
   hot at level 5, no route certifies. The smallest change is then in WP-GF's blend or in a K₃ bound for the strip, not
   in E, F or G."""))
# ---------------------------------------------------------------- Summary 5 G (l.65-68), Summary 4 F (l.58-61), Summary 3 (l.37-38, 44-46)
R.append(block(65, 68, f"""   - On the store hybrid (p1A's 46 of 96 chunks, level 0) S_F's outer face rises 1.60 decades and the inner 0.91 ({T} the
     sum of the faces, which is S_F, 1.237; S_F + S_M about 0.96), and three slabs per face carry 89–94 % of it. Their
     arg-max cells sit on the K₃-hot seam leaves (k3 10⁶–1.8·10⁷), the set p1A refines. Every slab whose cell meets no
     hot leaf moves by at most 3.5 %. So G's level-0 rise is the width of the hot leaves: it goes if they clear, and
     while they stay G alone exceeds the margin at the present pin's leaf, by about 0.2 decade at s = 1.05 before K₃."""))
R.append(block(56, 58, f"""   - Chapter 87 takes 𝔲₁ to be any positive continuous function on D̄ (lem:tl5-hfpi-c1; {T} lem:tl5-hfxi-choices,
     87:10307, allows any such function fixed before the constants are evaluated). So a continuous s_u(p), small on the
     seam rows and 2 elsewhere, is admissible with no text change, and so is a constant. {T} {B['B_SUM4']}"""))
R.append(block(44, 46, f"""   **Cost of E (estimated): {T} 390 to 4,100 CPU-h, central about 1,100 (s = 1.10) to 1,400 (s = 1.05)** (250 to 2,500,
   central 900, in the original, with n_x 8–16). That is roughly four to forty-five days of the full machine, against the
   reader's 10⁴–10⁶. Isotropic refinement of the store (route (a)) stays at 10⁴ CPU-h or more.
   The richer leaf representation (c) does not rescue the store for E."""))
R.append(block(37, 38, f"""   2. **Enclosures formed on V0x's own cells (route (b)).** In (t, σ) the box is the cell itself. In x the cell is cut
      into 16 to 32 pieces {T} (8 to 16 in the original), because x costs about 1 % at half-width 2⁻⁴ under the vertex
      bound with (t, σ) negligible, and about 2 % at a median cell's (t, σ) size. The couplings are formed"""))
# ---------------------------------------------------------------- header (after l.6)
R.append(block(6, 6, L[6 - 1] + f"""

{T} This is R-SCOPE-P's fixed copy (review: S/reader/reviews/R-SCOPE-P.md). Every change is marked {T};
text without the mark is SCOPE-P's. The routes are SCOPE-P's. The changes are to the K₃ figures (element (2,1)), the
single budget, the plan's order and calendar against SCOPE-W's corrected plan (S5, the K₃ decision, E's start), E's
n_x and cost, and a few citations and figures."""))

R.sort(key=lambda r: -r[0])
prev = None
for a, b, text in R:
    assert prev is None or b < prev, ('overlap', a, b, prev)
    prev = a
    L[a - 1:b] = text.split('\n')
orig = set(src.split('\n'))
import re
def is_item(t):
    return bool(re.match(r'(- |\d+\. |\||#|\*\*M\d|\*\*[A-Z])', t))
k = 0
while k < len(L):
    l = L[k]
    if len(l) <= 120 or l.startswith('|') or l.startswith('#') or l in orig:
        k += 1; continue
    lead = len(l) - len(l.lstrip(' '))
    m = re.match(r'(- |\d+\. )', l[lead:])
    ind = ' ' * (lead + (len(m.group(1)) if m else 0))
    cut = l.rfind(' ', lead + 1, 121)
    while cut > 0 and l[cut - 1] == ' ':
        cut -= 1
    head, tail = l[:cut], l[cut:].strip()
    L[k] = head
    nxt = L[k + 1] if k + 1 < len(L) else ''
    nlead = len(nxt) - len(nxt.lstrip(' '))
    if nxt.strip() and nlead == len(ind) and not is_item(nxt.strip()):
        L[k + 1] = ind + tail + ' ' + nxt.strip()
        orig.discard(L[k + 1])
    else:
        L.insert(k + 1, ind + tail)
    k += 1
out = '\n'.join(L)
assert '@@' not in out
open(DST, 'w', encoding='utf-8').write(out)
print('written', DST, len(out.split('\n')), 'lines; md5', hashlib.md5(out.encode()).hexdigest(), '; marks', out.count(T))
