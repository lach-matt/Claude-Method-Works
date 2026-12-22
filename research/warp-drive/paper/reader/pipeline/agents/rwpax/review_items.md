## 3. What was checked, item by item

**Item 1, the quantities.** I read def:tl5-hfxi-terms (10052–10072), lem:tl5-hfxi-couplings (10074–10103) with
eq:tl5-hfxi-recursion, and lem:tl5-hfaleph-level (11883–11890) against the report's §1 table and WPF §2.5. They are the
text's:
- ℳ′_m, ℋ′_m and ℱ′_m are maxima over single words, with the norms the table gives;
- WPF reads ℳ^ℵ and the six 𝒜^Ξ_(ij′), i ≤ 3, j′ < i, and forms a_C^ℵ ≤ |C|ℳ^ℵ;
- the lemma's "or any numbers at least as large" (10075) is what licenses Route A.

I expanded the recursion for N = 4 by hand and get the report's l.179–180 term for term, so N = 4 needs ℳ′ and ℱ′ at
m ≤ 2 and ℋ′ at m ≤ 1. ℋ′_2 meets only 𝒜^Ξ_00, which is 0 (n2). No quantity reads the weights z, z̲.

**Item 2, P-AX1 to P-AX7 against the code.** Every one holds.
- P-AX1. The argument is right: each T_(K,Z) is a real weight times the identity on 𝒮_p, so T_K T_K* = Σ_Z |w_(K,Z)|² I
  and ‖T_K‖² = Σ_Z |w_(K,Z)|². The selftest's `scalar` test reproduces it (3.3·10⁻¹⁶).
- P-AX2. `Mp` = rmul(SQ7, `M`) with SQ7 = nextafter(√7, +∞), and rmul rounds up.
- P-AX3. `Hp` = `H`.
- P-AX4. `Fp` = rup(rup(√(radd(rmul(d, d), rmul(y, y))))) (axmod.py l.176–186).
- P-AX5. The one-letter words are the m = 0 family, so ℳ^ℵ ≤ ℳ_0 holds, and it is √7 tighter than the text's ℳ^ℵ ≤ ℳ′₀.
- P-AX6. The recursion has nonnegative coefficients and every operation is rounded up (axmod.py l.189–208).
- P-AX7. The meet is min(raw, parent Q), taken only after `_parent_bound` (l.271–279) has checked NAME, md5, background
  and the parent chunk's sha256.
- In every branch, NaN and +∞ are written as +∞.

The rounding helpers were checked by the outward test and by my mutations (item 9).

**Item 3, 𝔯₀.** 𝔯₀ = (8/3)‖𝓡̂‖ + √2‖𝒞_(·1)‖ (4488) and 𝔯_♯ = 2‖𝓡̂‖ + ‖𝒞_(·1)‖ (6627). Since 8/3 = 2.667 ≤ 2√2 = 2.828,
𝔯₀ ≤ √2𝔯_♯ holds term by term (PROVED). In chapter 87, 𝔯₀ enters k₁ (4490, 5313, 5645) and also 𝔨_rec (6412, 6423). At
index ℵ the recursion constant uses (1 − 𝔰₁^v)⁻¹𝔯_♯ in place of (6/5)𝔯₀ (6666, 8683). So for what WPF reads, 𝔯₀ enters
k₁^(j,μ) only, which is exactly what l.80 and l.636 claim ("not in the entry at index ℵ"). No finding. The float gives
𝔯₀/𝔯_♯ = 1.3645 at my node, inside the report's 1.361–1.365.

**Item 4, the float, containment, one width.**
- *Independence.* axfloat.py imports WP-CPF's float ffloat.py, sources and lie5, and nothing of axmod, cplmod or cpfmod.
  Its jets are lie5's and the enclosures' are che.py's; it takes every word over the torus where the enclosures take
  family norms at phase 0. One limit: the ℱ′ comparison uses WP-CPF's own float of 𝔭¹_K, 𝔭⁰_K, ℛ^D and ℛ^Y, so a
  misreading shared by WP-CPF's float and its cell code would not show here. That check is R-WP-CPF's, against the text.
- *Containment, rerun.*
  - Input enclosures on 12 cells by the long run's functions (R/val/myval.py: 248 CPU-s, VmHWM 826 MB). They agree with
    WP-AX's to the last bit on the 4 cells we share (W1A level 1 to 9.4·10⁻¹⁶).
  - Points at the centre and a corner of W1A level 0, v = ½ level 3 and the +1 axis cell at level 3: all 6 contained,
    with the smallest margins 1.031 to 1.42.
  - `ineq` on WP-AX's 16 nodes and on my 2 passes.
  - cmpax at (2, D_A)'s W node (23, 29, 7) and v = ½ node (23, 0, 13) agrees with WP-AX's rows to the last bit.
- *One width, reproduced* (R/val/onept.py): WP-AX's W1A level-0 W-node row comes back to every printed digit, with
  𝒜^Ξ_30 = 387.3272 times the true value (report: 387) and ℳ^ℵ 1.4039 (1.40). At the centre of the same cell the
  largest off-diagonal ratio is 628 and ℳ^ℵ's is 1.50, which shows how much a cell's width depends on the point.

**Item 5, the stub.** At (2, D_A)'s W node, true ℳ^ℵ over the stub is 1.3111. At its v = ½ node, 𝒜^Ξ_20, _30 and _31 are
63.4, 128.2 and 60.6 times the stub. Both reproduce the report's l.234 and l.236. The run with 𝒜^Ξ × 128 on the v = ½
row gives log₁₀ W = 10.711045680119 against WP-Z's 10.711045680118893: equal to 12 significant digits, and the window
holds 360 nodes. Read with n5, that shows the row does not decide W at that multiple; it does not bound the stub
elsewhere on the row.

*What it means.*
- **For WPF:** its node stub reads ℳ^ℵ := max_i al[i][i]/(i√7), which is ℳ′₀/√7. The text licenses ℳ^ℵ ≤ ℳ′₀, so the
  stub is a lower reading and not an upper bound. Its ℱ′_1 and ℱ′_2 fall short at v = ½ and at v = 3.5. Every W
  computed on it is FLOAT.
- **For W-L2:** W-L2 rounds W up at the sixth decimal, and that decimal is not stable. The true ℳ^ℵ alone moves (1, D_A)
  by about 4·10⁻⁵ decades (estimated, l.396–398), and Route A's point values at (2, D_A) move it by 0.0061. No pin moves
  at (1, D_A) on the evidence here, but the figures W-L2 prints to six decimals are not upper bounds.

*What must change in WPF to read `ax`.* WPF needs a provider, beside aleph_providers' EP2.Provider (status 'FLOAT'), that
works per chart cell:
- take the store **leaves** whose closed box meets the chart cell's box (a shared face counts on both sides);
- read their `Q` arrays, not `_raw`;
- set ℳ^ℵ := max `Maleph`, 𝒜^Ξ_(ij′) := max `A_i_j′` over those leaves, and a_C^ℵ := |C|·ℳ^ℵ;
- hand these to the letters in place of node_letters' stub inputs, with status PROVED given the md5s of cplmod, of
  cpfmod (or cpfmod2) and of axmod read from the sidecars' meta.

Interior cells are never needed, because each leaf's Q is already met with its ancestors. Under cpfmod2 at IMAX = 0
they must not be read, since they carry +∞ in three entries. WPF's ChartStub, which takes the maximum over the grid nodes
bracketing a chart cell, stays for the FLOAT comparison.

**Item 6, precision.**
- *Method.* Each W run multiplies the stub's letters, entry by entry and at every node, by a factor: the enclosure's
  upper end over the stub at the cell's one or two cmpax nodes, floored at 1 (B/val/kfac.py). WP-AX's level-0 run
  reproduces to every digit (11.935982519824, +0.007485).
- *Margins and pin step.* Read in WP-Z §5.5 and W-L2 §0, and as the report states them: smallest margin 0.2138 (0.4138
  on the evaluator's rates); nearest pin 0.0016 above its step; W-L2 rounding at the sixth decimal.
- *Conclusions.* They hold in kind and not in size (m1, with the measurement across x that R-WP-CPL's M2 asks for).
  Grade 3 holds at level 0 in every run, though the largest factor across x spends half the margin. Grade 2 at level 1
  holds in the sample by a factor of 2, not 13.
- *The 416–472 basis.* It is cpfmod at MMAX = 2 and batch 8 (m3).

**Item 7, modules and store safety.**
- *Refusals before writes.* Every import-time refusal comes before addq writes anything. I read cmd_addq in 1477e3e6,
  c0bb1c5a, 15288c29 and 042da6c7: all import the module before they rewrite config.json. I tested it: the frozen module
  on a cpfmod2 store gives rc 1 and every file unchanged. The per-chunk refusals in `A` come after registration (m4).
- *Pins.* axmod pins axmem.py (5c565352) and nothing else. It accepts cplmod 2d86d7dd and 2367c21d and cpfmod 58dc59e4.
  It binds every input to the chunk's sha256, the run's background and the registered module md5. It has no engine pin
  and no wpd.py pin (§2).
- *A cpf sidecar at MMAX = 3.* Accepted (it requires cpf_mmax ≥ 2 and reads m ≤ 2), tested on tB2.
- *Atomic writes and resume.* addq writes each sidecar through a temporary file and a rename, with its `.sha256` beside
  it. A second pass wrote 0 chunks on every store.
- *Fresh copies.* I made my own copies in R/pilot of S/wpd/pilot/tB2 and s2 and S/rwpcpl/fixrun/pilot/s1x, made the
  inputs, and ran ax, both checkers and verify:

  | store | inputs made here (CPU-s) | wpd.py | ax | axcheck (builder's, fixed) | verify | resume |
  |---|---|---|---|---|---|---|
  | tB2 (production) | cpl 38.5; cpf MMAX = 3 FINE = 3 BATCH = 1 383.3 (191.6 a cell, 882 MB) | inputs 1477e3e6, ax c0bb1c5a | 1 chunk | 0, 0 | 0 problems | 0 chunks |
  | s1x (16 cells, two levels) | cpf MMAX = 2 504.9 (30–32 a cell) | 1477e3e6 | 3 chunks, 1.2 CPU-s, 52 MB | 0, 0 | KeyError 'nchunk' (as pristine) | 0 chunks |
  | s2 (16) | cpl 97.2; cpf MMAX = 2 BATCH = 1 505.1 | cpl 1477e3e6, cpf and ax c0bb1c5a | 1 chunk, 1.4 CPU-s | 0, 0 | 0 problems | 0 chunks |
  | s1x2 (cpfmod2) | cpf2 MMAX = 2 IMAX = 0, the SPLIT, 128.3 | 1477e3e6 | builder's refuses; fixed: 3 chunks, 1.0 CPU-s | 0, 0 | — | 0 chunks |
  | tB2g4, s2g4, tB2g1 | tB2's and s2's, ax removed | ax under 042da6c7, 042da6c7, 15288c29 | 1 chunk each | 0, 0 | 0 problems | 0 chunks |

  s1 was not run on its own. s1x is s1 with a hand-made level 1, so it covers s1's level 0.
- *The s1xf verify failure is the pilot's.* My pristine copy of S/rwpcpl/fixrun/pilot/s1x, before any extra of mine,
  stops verify with the same KeyError 'nchunk' (wpd.py l.897): its level-1 plan was written by hand without `nchunk`.
- *cpfmod2 and WP-GF.* Answered in §2.

**Item 8, the order on p1A.** §2.

**Item 9, selftest and mutations.**
- *axself rerun on my copy of the code.* rec, outward, scalar, memory and store pass, the store test with all six
  controls caught. `ineq` reads cmp/cmpax.jsonl, which the report's l.559 says it needs; with that file it passes on
  WP-AX's 16 nodes and on my 2 (R/mut/ineq.py). So 6 of 6, as the report says.
- *Mutations* (R/mut/runmut.py):

  | mutant | rec | outward | caught by |
  |---|---|---|---|
  | no upward rounding | fails | fails | selftest |
  | √7 rounded to nearest | passes | fails | selftest |
  | ℱ′ as a plain hypot | passes | fails | selftest |
  | ℋ′𝒜 term dropped | fails | fails | selftest |
  | `Hp` = 0.99·ℋ | passes | passes | only a checker on a store it wrote (n3) |
  | `Maleph` = ℳ_0/√7 | passes | passes | only a checker on a store it wrote (n3) |

- *The fixed code.* The fixed axmod passes rec (2.7·10⁻¹⁵ against the hand expansion) and outward. The fixed axcheck
  catches the six store controls (R/mut/fixstore.py) and both of M1's plants (R/mut/tamper.py).

**Item 10, costs.**
- *ax's own cost* is right: 0.1–1.4 CPU-s a pass on these stores, plan index included, and 49–53 MB.
- *Validation cost.* My enclosure run cost 3.1 (cpl) and 17.6 (cpf) CPU-s a cell, against the report's 3.0 and 19.1.
  Each W run cost 180–204 CPU-s at 438 MB, inside its 153–361.
- *Inputs at the p1A settings.* m3.
- *Sidecar sizes.* They reproduce: 12,486 bytes for 4 cells and 13,798 for 8 (R/pilot/s1x).

**Item 11, the report's statements of fact.**
- *md5s.* Every md5 in §10 agrees with the file. l.329 does not (n1). The scratchpad copy S/reader/reports/WP-AX.md
  differs from the repository's only in line wrapping.
- *Values I recomputed and found right.*
  - s1xf's 𝒜^Ξ_30 of 44,609 on the level-0 cell and 3,516 to 803 on its children: my s1x gives the same arrays to the
    last digit.
  - "52 MB"; "0.0015 CPU-s a cell"; the module's import-time refusal behaviour.
  - The rotation-model figures (not rerun; the float reproduces at points).
  - The tab.py table of the 14 W runs (regenerated from B/wpfx/out).
- *Read and not rerun.* The eleven refusals (B/logs/axtest.log). I reran one class, an unaccepted cpf md5.
- *Statements that are wrong or stale.*
  - The checker's scope (l.487–491; M1).
  - "all before any write" (l.464; m4).
  - "ℋ′_2 is written, not used" (l.178; n2).
  - "under review" (m5).
  - The placement and its alternative (m2).
  - The costs (m3).
  - "one more level … 0.0001" (m1).

## 4. Files

Every path below is under R = S/rwpax. R holds 27 MB.

| file | md5 | what |
|---|---|---|
| `code_fix/axcheck.py` | d551c32c7fd8b585565c04981f3aa7d2 | the fixed checker (M1); same usage line as the builder's |
| `code_fix/axmod.py` | 65a3c9afbe92d85800230cae5af4cf8c | the builder's module with fb70b41c accepted and the ℋ′_m·𝒜^Ξ_00 term dropped (n2); only for cpfmod2 |
| `code_fix/axmem.py` | 5c565352f0acfdf3010c01c14e66f4e5 | the builder's memory guard, unchanged (pinned by both modules) |
| `WP-AX.fixed.md` | see the verdict | the fixed copy of the report |
| `mut/runmut.py`, `mut/axmod_{round,sq7,fp,noH,hp,maleph,fix}.py` | 329a1f88; the mutants | item 9's mutations |
| `mut/tamper.py`, `mut/fixstore.py`, `mut/ineq.py` | f1281a03, fc1e887a, d6880257 | M1's two plants; axself's store controls with the fixed checker; `ineq` on a chosen node file |
| `val/myval.py`, `val/onept.py`, `val/cells_r1.json`, `val/enc_r1.json`, `val/pts_r1.jsonl` | ecdbb87b, d999959e | item 4's enclosures, points and the reproduced row |
| `prec/xfac.py`, `prec/xfac2.py`, `prec/xfac_*.json` | 956ca513, e97ca44c | the factors over every node in a cell (m1) |
| `wpfx/wpfrun.py` | d299f1055f961251f5f7e821880d654d | my copy of the builder's 5b973392 with a box hook (WPAX_BOX, WPAX_OUTKM, WPAX_OUTKAJ; off unless set); the original is `wpfrun_5b973392.py.orig`; runs in `wpfx/out/` (AXL0, MXL0, XSL0, XSL1, LOC1) |
| `mytest.sh`, `mytest_gf.sh`, `runw.sh`, `job.sh` | b7f952f3, eac3f28e, b08325a7, ea43b62b | the store tests, the WP-GF tests, the W runs and the job wrapper (the brief's rules) |
| `pilot/` | — | my store copies: tB2, s2, s1x, s1x2, s1xf, tB2g1, tB2g4, s2g4 |
| `mods/` | — | wpd.py 1477e3e6, c0bb1c5a, and WP-GF's 15288c29 and 042da6c7 with their gf/ copies |
| `logs/*.log` | — | every job: start, end, rc, CPU-s and VmHWM; the store tests in `logs/store.log` |
| `NOTES.md` | — | the running notes |
