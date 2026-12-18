# Open work: what the concluded edition leaves, and how to resume it

Coordinator's record, not part of the paper. Written on 2026-12-13 when the author concluded the reader's edition of
"Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes" at its merged text
(`notes/DECISIONS.md`, the entry "2026-12-13: the edition concludes at its merged text; the open work is indexed").
Every path below is relative to this directory, `research/warp-drive/paper/reader/`, unless it says otherwise.
S is the session's scratchpad,
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`, which another session
cannot see and which is lost when the container is reclaimed; what of it is kept is listed in §4.

## 1. Where the edition stops, and why there

**The commission.** The warp project's instructions (`../INSTRUCTIONS-N1STAR-AND-HL-RESPONSE.md`, §0 and §2, item 522)
ask for the five-dimensional counterpart of Huneau and Luk's theorem on D_T = D ∩ {v ≤ v_end + T}, with the energy
estimates uniform in λ (N1*), and then a formal response paper. Settling at late times and the application at physical
wavelengths are named there as outside the commission.

**What the edition proves.** The counterpart is [[thm:main]] (Chapter 3), proved in full through Parts II to X; beyond
it the edition proves the construction from past null infinity, the Bondi mass law, settling to
Schwarzschild–Tangherlini and slowly rotating Myers–Perry outside the black hole, the interior after the shell, two
further families, the explicit constants, the equality layer, an upper bound for λ0 at a numerical point, and at the
prescribed wavelength 10 l5 existence where the solution is the seed and on a strip beyond it ([[thm:ten-l5]], Chapter
57, file `chapters/87-ten-l5.md`). Every chapter is confirmed by two independent readings; no chapter carries a pending
marker; at 07:33 UTC on 2026-12-13 `assemble.py --check` found 0 problems among 5,511 labels and `lint.py --chapters` 0
hits.

**What the warp work needs.** Its session answered on 2026-12-13 (`notes/reports/WARP-553.md`): it depends on no variant
of the beyond-the-seed theorem; −10 ≤ u ≤ −2 would be enough; at most part (a), existence; no double-null form; no date.

**The conclusion point.** The merged text. Chapter 57 ends with the continuation lemma ([[lem:tl5-continuation]]), the a
priori estimates at levels six and four with explicit constants, stated for a background whose hypotheses are not
verified here, and [[rem:tl5-beyond]], which says why no existence is claimed beyond the strip. The abstract, the
introduction and the scope chapter (Chapter 58, `chapters/90-scope.md`, §58.6) say exactly this, so the conclusion needs
no change to the mathematics or to the stated scope. Everything that served existence beyond the strip is outside the
edition and is indexed below.

## 2. The open lines of work

### 2.1 Existence beyond the strip at 10 l5 (the beyond-the-seed theorem)

- **Text.** `proofs/P-CONT.md` (866 lines, md5 c59b09d2), confirmed with its reader's fixed copy
  (`notes/reviews/R-P-CONT.md`) and not merged. It states thm:tl5-beyond and gives the text for merging case by case;
  the author chose variant A on 2026-12-13: case (1, D_A) alone, parts (a) and (b).
- **What it waits for.** Its markers close only with Appendix C's certificates for the case:
  `computational-appc-targets`, `-1a`, `-rates-1a`, `-parameters`, `-spot`, `-gauge-1a`, `-data-1a`, and the lemma
  `lem-appc-data` from S-DATA (`notes/reports/S-DATA.md`, `notes/reports/S-DATA-LEMMAS.md`). The D* markers (`-2d`,
  `-1d` families) stay open by the decision that stopped the D* cases.
- **Statement's form.** The conclusion is about the background and the vacuum family; ĝ is an instrument of the proof
  (SCOPE-W C10 (b), `notes/DECISIONS.md`).

### 2.2 Appendix C: the approximant defined by a rule, and its certificates

- **Text.** `proofs/P-APPC2.md` (1,605 lines, md5 a0e95774), confirmed (last re-pin A-APPC4, `notes/reports/A-APPC4.md`,
  `notes/reviews/R-A-APPC4.md`) and not merged. Targets pinned to round 27: ϱ_t / f = 10^(−20.47) / 10^(−20.62) for (1,
  D_A); the other cases' rows are in STATUS.md, "Edited, not merged".
- **Its two references.** The publication audit of 2026-12-18 removed [IEEE19] and [NIST15] from the references,
  since no merged chapter cites them. `proofs/P-APPC2.md` cites both (lines 714 and 872, and its line 1502 asks for
  the entries), so merging it must restore the two entries as they stood before that audit.
- **The rule and its build.** `rule/` (the rule's C++ build) and `solver/` (the quad-double reference solver) are in the
  repository. Production of (1, D_A) is complete: segments 0–5, accepted, and the assembled case `case.txt` (135.9 MB,
  sha256 51bac7e8…) passing its own verification, all on the checkpoint branch (§4.2).
- **What remains, in order** (the full dependency map is `notes/reports/SCOPE-W.md` §1, the reader's fixed copy; the
  costs are in `notes/reports/SCOPE-P.md` and `notes/reports/I-RULE.md`):
  1. the jets pass on the case (store `S/wpdp/runs/p1A`, code `pipeline/wpd/`), to DONE.json: level 0 done at 06:48 UTC
     on 2026-12-13; level 1 (80 chunks of 32 cells, about 12 minutes each on two workers) stopped at 08:03 UTC by its
     STOP file on the author's decision, chunks 0–11 of 80 done and no claim left open; the store and the frozen modules
     it ran with are on the checkpoint branch (§4.2, `scratch/wpdp-p1A/`, whose README says how to resume);
     the K₃ decision at DONE.json by K3-DEC's rule B, with the rule and procedure of its reader's fixed copy, §6–§7
     (`notes/reports/K3-DEC.md`; `notes/reviews/R-K3-DEC.md`, partial: the rule does not wait for s_η0, which enters
     only the data check 2a);
  2. the post-passes, one at a time: couplings (`pipeline/cplmod/`), WP-GF's Λ₄ module with WP-L4 (`pipeline/gf/`,
     `pipeline/l4/`), ℱ with the faster module (`pipeline/cpf2/`), the per-cell inputs (`pipeline/axmod/`), the float
     budget check; the order is `notes/reports/WP-GF.md` §7;
  3. the provider and its builders (`pipeline/prov/`, `notes/reports/WP-PROV.md`, `notes/reports/WP-PROV2.md`), with the
     ϖ′ clamp at 0 (coordinator's decision, 2026-12-13); R-WP-PROV2 (partial, 6 M) found that the binding of F's and G's
     outputs into H can be fooled and that WP-PROV2's §10 plan is unsafe after DONE.json, so its fixed code (untested)
     and its run plan, the review's §11 in phases A to C, replace them (`notes/reviews/R-WP-PROV2.md`, the fixed copy
     adopted as `notes/reports/WP-PROV2.md`);
  4. S5 on the case's elements (`notes/reports/WP-I.md`, confirmed; margins ϱ_ij = 10^−21.79, −21.52, −22.77, −22.46),
     on cores the stopped reference run no longer holds (§2.3);
  5. the data checks on N₀ and N₁ (`notes/reports/WP-DN0.md`: η₀ ≤ 3.02 × 10⁻²⁷ computed, not proved; R-WP-DN0, partial,
     found no M against it and corrected S-DATA's 10⁻³¹ to 1.2–1.8 × 10⁻²⁸, `notes/reviews/R-WP-DN0.md`; WP-DN1
     confirmed; WP-DN2, the validated development over N₁, built with nothing yet proved, a full run about 3.7 CPU-h at
     K = 4, `notes/reports/WP-DN2.md`; WP-DN3, the hierarchy Ξ₁…Ξ₄, its operator checks written and not run, no Ξ_k,
     `notes/reports/WP-DN3.md`);
  6. E, F, G and H at (1, D_A): E's enclosures (WP-E2: the vertex bound and E's per-cell driver; census about 430,000
     fine and 17,800 coarse boxes, of the order of 900 CPU-h before refinement, central estimate 1,100–1,400 CPU-h;
     stopped at 08:00 UTC on 2026-12-13, partial, with the vertex bound proved, one cell through the whole pipeline and
     level 1 half-way; report `pipeline/agents/reader/reports/WP-E2.md`, md5 7f5f2f03, its code, runs and resume notes
     in `pipeline/agents/wpe2/`); F
     (`notes/reports/WP-F1.md`, confirmed with fixed code: s_ρ = 3.586 × 10¹⁰ in floating point, 8.7 times the stub
     4.109 × 10⁹, a gap not closable soundly today, the cheapest narrowing an upper end of R per cell in PORT-B; WP-F2,
     the producer of s_η0 on N₀, built and selftested with no value yet, a full run 150–300 CPU-s,
     `notes/reports/WP-F2.md`); G (`notes/reports/WP-G1.md`, confirmed); H (`notes/reports/WPH.md`);
  7. the 𝒮₀ step, the row constants, B₃ and the φ_ij wiring (SCOPE-W §1, item 5);
  8. the one re-pin of Appendix C from proved figures, its text merged before its numbers, then thm:tl5-beyond in
     variant A, then the rebuild of PAPER.md and the PDF.
- **Cost.** SCOPE-P's corrected total for the proved evaluation was 400–4,200 CPU-h, central 1,100–1,450, on this
  four-core machine.

### 2.3 The reference rerun s1C_r

Layout B, M = 184, fixed N₁ (`pipeline/ref-cfg/`, `solver/` at 9d0b8ae8); not on the proof path (SCOPE-W item 3).
Stopped on the author's decision at 09:45 UTC on 2026-12-13, between checkpoints, with 23 of 30 columns done (690
cells) and the checkpoint after column 23 intact; what it had computed of column 24 is lost. About 20,000 s a column
on two threads, so about 39 h left. Its post-processing and the v-strip check against ϱ_t were dropped by the
coordinator (SCOPE-W C6). The run directory (configuration, log, `s1C.ckpt`) and the solver binary that ran it are on
the checkpoint branch as one tar in 22 parts (`scratch/s1C_r/`, §4.2 and §4.3); restore it, restart the solver in
`s1C_r/` with `s1C.cfg`, and it resumes from `s1C.ckpt`.

### 2.4 The double-null form of the continued spacetime

Parked by the author on 2026-12-13, not dropped: `notes/parked/DOUBLE-NULL.md` (R-S-DN's fixed copy) says what it would
add, what it costs, and how to resume it; its small inputs are in `notes/parked/dn/`. Its measurement: as thm:tl5-dn and
its conversion stand, the closeness needed is out of reach by about 13 decades for (1, D_A).

### 2.5 Proposed and not begun

- **A second point.** (2, D_A), or a heavier third seed on D_A after a float pilot, to be chosen once (1, D_A) is
  certified (author, 2026-12-13). Its benefit is range only: a heavier seed cannot show where the high-frequency theorem
  starts, since λ0 is not evaluated and the seeds are not thm:main's family. Production costs (I-RULE.md): (2, D_A) 85
  core-hours, beside 96 for (1, D_A).
- **The D* cases.** (2, D*) and (1, D*) on D* = [−10, −11/10] × [1/2, 7/2]: stopped by the author on 2026-12-13
  (production costs 251 and 411 core-hours; references and pilots not run). If one is ever wanted, the warp session
  named (2, D*).
- **Evaluating λ0.** The edition bounds λ0 above at a numerical point (prop:lambda0: λ0 < 0.0024433 in the operator
  norm) but does not evaluate it; its constants are unevaluated, and evaluating them is a project of the size of the
  P-GRD rounds. Not begun.
- **P-GRD21 held** (a gain of at most +0.025 at level four for (1, D_A); SCOPE-W item 8a) and **W-L2's leftovers** (item
  8c).

## 3. Decisions that governed the open work

All in `notes/DECISIONS.md`. The 2026-12-13 decisions (E run here; no D* references or pilots; the statement on the
background; double-null parked; (1, D_A) alone; the second point later) and the earlier ones they rest on (the targets
proved, not sampled; the rule; Zeno segmentation; element files moved to the checkpoint branch, not deleted; the weights
as functions of (u, v)) are suspended with the work, not withdrawn: a resumption starts under them unless the author
decides otherwise.

## 4. Where everything is

### 4.1 In the repository, on this branch

- `proofs/`: P-APPC2.md and P-CONT.md are the unmerged drafts; every other file there is the source of text already
  merged into its chapter.
- `notes/reports/` (253 files) and `notes/reviews/` (171 files): every scoping report, builder's report and reading,
  with the reader's fixed copy where one was adopted; STATUS.md names the report behind each step.
- `notes/DECISIONS.md`, `STATUS.md` (the running record, newest first), `HANDOFF-RESTART.md`.
- `pipeline/`: the code and small records of the proved evaluation (first pass 2026-12-13, 1,727 files,
  `pipeline/README.md` and `MD5SUMS`); the agents' directories at their hand-back are added in a second pass (§4.3).
- `rule/`, `solver/`, `crosswalk/`, `maps/`: the rule's build, the reference solver, the label crosswalk and the source
  maps.
- `notes/parked/`: the double-null work and its inputs.

### 4.2 On the checkpoint branch

`ccr-af9edcf6-checkpoint`, never merged, head f101921a at the time of writing (cbc0bcb6 before the stopped runs were
added, §4.3): production segments 0–5 of (1, D_A) with their hand-offs, checks and element files in 95 MB parts; the
assembled case in parts; the session's earlier saved state (5de4ed47); the stopped runs (§4.3). It holds about 5.6 GB,
so never fetch it into a working repository: clone it apart, with `git clone
--filter=blob:none --no-checkout --single-branch --branch ccr-af9edcf6-checkpoint`, and check out only the paths a step
needs.

### 4.3 What is added at the conclusion

Done on 2026-12-13, once the agents had handed back or been stopped and the runs had stopped at a checkpoint:

- `pipeline/agents/`: the agents' working directories, in a second and a third pass (commits bc805427, c76b2880):
  11,797 files, 361,879,842 bytes, each copied, never moved, and checked against `MD5SUMS`; every other scratch file is
  named in `LARGE.tsv` (kept elsewhere, chiefly the stores below) or in `EXCLUDED.tsv` (byte-identical to a tracked
  file or to a version in the branch's history). Its `README.md` and `INVENTORY.tsv` describe each directory.
- On the checkpoint branch, `scratch/wpdp-p1A/` (commit 878c0ff): the jets-pass store at its stop with the frozen
  modules it ran with, one tar of 470,784,000 bytes in 5 parts, md5 6cb00df5e305b20fc62c0e07d765121c, with
  `parts.sha256`, `LISTING.txt` and a README on resuming.
- On the checkpoint branch, `scratch/s1C_r/` (commit f101921a): the reference run at its column-23 checkpoint and the
  solver binary, one tar of 2,105,815,040 bytes in 22 parts, md5 e09292385bd68925326107edcc7f77a0, with
  `parts.sha256`, `LISTING.txt` and a README on restoring and restarting.
- `pipeline/paused-2026-12-13/` (commit c30274f1): the publication audit and the referee's full re-read as they stood
  when the author paused the session at the weekly usage limit, with their briefs and the stopped agents' transcripts;
  the work resumed from it on 2026-12-18.
- `pipeline/fullread-2026-12-18/`: the full re-read and its repairs, completed on 2026-12-18. It holds every unit's
  findings and patch lists, the readers' reviews, the merge script that rewrote `chapters/` and every merge decision;
  its `README.md` describes it. The optional n notes the readers left without a patch are in their reviews.

## 5. How to resume

1. Read this file, `STATUS.md` from its top, and `notes/DECISIONS.md`.
2. Restore what a step needs from §4 and check it against its md5 or sha256.
3. Resume in the order of §2.2; each step's report says how to run it and what checks it.
4. Keep the edition's rules: `STYLE.md`, `WRITER-BRIEF.md`, `READER-BRIEF.md`; a merge goes through a writer and an
   independent reader, and the paper is rebuilt with `assemble.py`, `lint.py --paper` and `render/render.sh`.
