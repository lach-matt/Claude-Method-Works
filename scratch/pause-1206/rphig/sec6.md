## 6. Costs (check 6)

**The arithmetic.** I recomputed every figure of §5 and §6 from the report's own measurements. Interior cells 17.6–21.8
CPU-s (the table's last three rows: 262/12, 161/8, 141/8); production's background 41/8 = 5.1 and 37/8 = 4.6; strip
surcharge, from the table's second row (three neighbour calls 58.7 s, so about 20 per call, two calls per side batch):
16 strip rectangles × 2 sides × 40 + 1 corner × 2 × 120 = 1,520 CPU-s per 1,296-cell element, 1.2 per cell; 17 of 81
rectangles is 21.0 %. So 18–23 per cell holds as PHI-G derives it. The totals: 5,184 × 9–10 = 13.0–14.4 h and × 18–23 =
25.9–33.1 h; 9,792 → 24.5–27.2 and 49.0–62.6 h; 10,368 → 25.9–28.8 and 51.8–66.2 h; 25,344 → 63.4–70.4 and 126.7–161.9 h.
All as printed. Wall time at 0.2 of a core: 130–165 h, as printed.

**What the comparison with PHI-C compares.** PHI-C's 9–10 CPU-s per cell, and the 7–9 per cell plus 25 per batch-side that gives 10–12 at 8 cells (PHI-C.md 335), are phic's whole cost on the provisional background, its background calls included; PHI-G's 13–15 is phic's work with production's background calls taken out (report lines 37, 272). The trace below shows the inclusion does not matter (the provisional table's calls cost 0.2–0.3 CPU-s per batch), and it settles PHI-G's guess.

**Traced** (`code_fix/t_trace.py AB`: in one process, so under one load, phic's `gphi_cells` on one (t, σ) rectangle of
PHI-C's A(0, 0) on the provisional table `cells.Background(1)`, then on one rectangle of (1, 1) on prodbg's synthetic
production-size blocks (105 × 137 × 185, t_prof's construction), side A then side B, μ = 1, k ≤ 3, nb = 4, K = 3; the
background's own call and phic's stages timed exclusively by wrappers):

| run (one process, μ = 1, k ≤ 3) | cells | CPU-s | per cell | background calls | phic's own | per cell | stage 1 | stage 2t | peak |
|---|---|---|---|---|---|---|---|---|---|
| provisional (PHI-C), A(0, 0) rectangle 39, side A | 8 | 103.9 | 13.0 | 0.3 | 103.6 | **12.95** | 43.1 | 60.3 | 1.31 GB |
| provisional, side B | 8 | 111.4 | 13.9 | 0.2 | 111.1 | **13.89** | 51.0 | 59.8 | 1.34 GB |
| production-size prodbg, (1, 1) rectangle 39, side A | 8 | 145.6 | 18.2 | 42.2 | 103.4 | **12.93** | 44.7 | 58.4 | 1.73 GB |
| production-size prodbg, side B | 8 | 138.6 | 17.3 | 38.7 | 99.8 | **12.48** | 45.7 | 53.8 | 1.73 GB |

(n_sup, p_sup, p_tables' own work and Side's constructor are below 0.4 CPU-s together; the whole job took 501 CPU-s in
2,429 s of wall time, 0.21 of a core.)

**What it shows.** phic's own stages cost the same with either background, 12.5–13.9 CPU-s per cell, and stage by stage
(stage 1 43–51, stage 2t 54–60 per side batch). Production's ĝ adds exactly its own calls, 4.8–5.3 CPU-s per interior
cell, and nothing to phic. So the excess over PHI-C's 10–12 is not production's ĝ: run today, in the same process,
PHI-C's own provisional cell costs 13.0–13.9. It is the machine as it now is (CPU-s per unit of work rise when the other
cores' jobs share the caches and the memory bus, so "load" can move CPU time, not only wall time), or the rectangle
measured; PHI-G's guess was right in kind. Two consequences for §5 and §6: like for like, production's interior cell
costs about 1.3 times the provisional's (17.3–18.2 against 13.0–13.9), not twice (17.6–21.8 against 9–10, line 35); and the
18–23 CPU-s per cell, so 26–33 CPU-hours for (1, D_A), is today's rate — it holds while production and the reference
solve run, and should fall, by up to about a quarter (PHI-C's 10–12 against today's 13–14), if the machine returns to
the state PHI-C measured in (m6).

**The worst batch** (`code_fix/t_trace.py C`, `Creal`, `Csmall`: the recipe's own batch of 12 side-A cells of (1, 1) that
meets the corner rectangle most, batch 53 at `--batch 12`, on three sets of blocks):

| blocks | cells | CPU-s | per cell | background calls | phic's own | peak | result |
|---|---|---|---|---|---|---|---|
| synthetic, t_prof's amplitudes | 12 (8 in corner rectangles) | 251 when stopped | — | — | — | 0.83 GB | **refused** by phic: `TMK pow: range reaches 0` in `Side` (phic.py 144, √D of the frame) |
| tB2 as rule wrote it | 12 (8) | 151.1 | 12.6 | 3.1 | 148.0 | 1.51 GB | completes; 𝒢^Φ_3 up to 277 |
| synthetic, amplitudes × 10⁻⁶ | 12 (8) | 378.8 | 31.56 | 252.8 | 126.0 | 1.97 GB | completes; 𝒢^Φ_3 up to 5.11 |

**Why the first refused.** The synthetic blocks give each element its own random polynomial, so on a strip G′ − G_ij is as
large as the perturbation itself, where real interpolants of one function differ by their interpolation error. A cover
cell at PHI-C's widths is wider than the strip, so χψ is enclosed by constant bounds over the whole of (0, 1), which grow
fast with the order (the third Taylor coefficient in the element chart carries (h₁/2d)³ ≈ 170 on top of Φ‴'s own size);
multiplied by that G′ − G_ij, the corner's Taylor models lose the
positivity phic asserts. With tB2's own interpolants the same batch completes, and so does the production-size one with
the synthetic amplitudes scaled by 10⁻⁶. So PHI-G's synthetic set-up cannot take a strip or corner batch through phic (its
phic rows are interior; its strip and corner row is `cell_jets` alone, which is fine), and the recipe's worst batch,
measured at production size, fits in 1.97 GB (m5).

**What tB2's corner shows about tightness.** On tB2 the corner batch's 𝒢^Φ_3 reaches 277, against 8.27 on PHI-G's strip
pilot of tB2 and 2.0–2.3 on interior cells of the provisional and synthetic backgrounds: on tB2 the corner sets the
element's number, through the same constant bounds times tB2's coarse interpolants (degrees 5 × 6). On the synthetic blocks scaled by 10⁻⁶, where Γ and so G′ − G_ij are negligible, the same batch gives 5.1, against 2.26 on interior rectangle 39 of t_prof's blocks; that difference is the cells' place as well as the blend, and I did not separate the two. On production's ĝ, G′ − G_ij should be many orders below tB2's, but nothing has measured it. §9's pilot (`--batches 2`) runs each element's first two side-A batches: in index order these hold (2, 2)'s corner rectangle, (2, 1)'s ξ-strip and (1, 2)'s v-strip, and nothing of either strip for (1, 1). So the pilot does reach a corner, in (2, 2) only, and the comparison of the two widths is to be read there (n10).

**What the worst batch costs.** On the synthetic blocks scaled by 10⁻⁶ the corner batch costs 378.8 CPU-s, 31.56 per cell: phic's own stages 126.0 (stage 1 44.5, stage 2t 81.2) and the background 252.8, where an interior rectangle's batch takes 39–42 (the paired trace); the background's cost does not depend on the amplitudes, and its blend at the corner is the expensive part (one `cell_jets` call spent 155 CPU-s in the blend). §6's arithmetic allows 120 per corner side batch; even if all of the 252.8 were surcharge, the element's average would rise by 2 × (252.8 − 120)/1,296 = 0.20 CPU-s per cell, so 18–23 stands. At 0.2 of a core the batch took 33 minutes of wall time (n9). Its peak, 1.97 GB, is above §5's 1.5–1.8 (m5). On tB2's blocks, which are small, the background takes 3.1 and phic's own stages 148.0 (stage 1 51.3, stage 2t 96.2).

**The recipe of §7.** It is right in what it runs: the job prefix, nice 19, one thread, PYTHONDONTWRITEBYTECODE, the
free-memory test and a timeout of 5,900 s (98 min, under 100); `--cfg` is a copy with the production's md5 (19fcb095); the
default element list is `elements.need_targets` at κ = κ′ = 1/100, which is all four (§5). Three things change in the
fixed copy: it runs the fixed module (m1–m3), it reads the element's number from the rounded-up line (m2), and the issue
count is 88–112, not 80–100 (n9): the driver has no wall budget (prodbg.py 912–929), so the timeout ends each run inside
a batch, and at 0.2 of a core a 12-cell batch takes about 20 minutes of wall time, so each 98-minute issue loses about
10 on average (more for the corner batches). A budget (stop before a batch that would not finish) would recover it; I did
not add one.
