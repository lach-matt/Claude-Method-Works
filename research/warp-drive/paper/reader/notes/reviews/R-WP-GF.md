# R-WP-GF: review of WP-GF (p1A's failed 𝒢^Φ elements and letter cells: cause, fix and plan)

2026-12-12, times UTC (written 18:25). Reader: R-WP-GF. S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, P = S/wpdp, RUN =
P/runs/p1A, G = S/wpgf, R = S/rwpgf (my scratch directory).

Report reviewed: research/warp-drive/paper/reader/notes/reports/WP-GF.md, md5 457a8929, 568 lines, committed at
d9ee721e and unchanged up to the branch's present head d982710f; S/reader/reports/WP-GF.md (md5 2c574c86) has the same
content. Line numbers below are the repository file's.

Nothing was written under P, in G or in the repository. No program of mine ran against RUN: my scripts read RUN's
config, levels, chunks and checkpoints, and every computation ran on my own copies (R/srun, R/srun2, R/srun3) with my
own copies of the engine (R/tree = v1 1477e3e6, R/tree_gf = 15288c29 with gf/, R/gf4 = 042da6c7 with gf/ and l4/).
Labels are the report's: PROVED, computed, FLOAT, estimated. Costs are CPU-seconds of one core.

## Verdict

**CONFIRMED WITH THE FIXED COPY AND THE FIXED CODE.** Fixed copy: R/WP-GF.fixed.md. Fixed code:
R/code_fix/gf/supersede.py (fea0d29d) and R/code_fix/rollback.sh (51d0a502), both tested (§6). Nothing in the engine,
gffix, gphi_gf or the two patched wpd.py needs to change.

The cause is what the report says, on every failing element and on the failed letter cell I recomputed. The χ = Φ·(−1) +
1 residue keeps a neighbour whose weight is 0 ± 2.22·10⁻¹⁶. That neighbour's Chebyshev polynomial is evaluated far
outside its box, and the resulting radius makes R² (or the square root's operand) straddle zero. gffix (1e5294a6) drops
exactly the residue neighbours and no others, and its proof holds. Robust (gphi_gf f8d9d1b1) is sound and never leaves
+∞ standing for a cell. The two patched wpd.py are v1, and WP-L4's fixed file, plus the hooks only. Where nothing
failed, the fix changes nothing, bit for bit, on a 𝒢^Φ batch and on the whole letters chunks I reran. Policy A is sound,
gives exactly policy B's G^ρ, and costs less.

The fixed copy is needed for one M finding in the plan. §7 installs the patched wpd.py over a file that other agents'
scripts run on their own stores, checks only the run's own processes first, and overwrites the file in place. The fixed
code is needed for two m findings. One is supersede.py's move, which can lose a record in a crash. The other is that the
v1 letters of the cold residue cells stay in the store, and those letters can loosen k3^ψ(ν). The fixed copy runs step
4 with the fixed code and adds a backup and a rollback. It also corrects the failure path for an element, names the
frozen ℱ and ax modules that p1A now runs, and fixes the remaining m and n items.

## Findings

### M

**M1. The install (§7 step 3, l.449–451; the 042da6c7 install, l.530–531) can change other agents' running or later
programs, and step 1 (l.429) does not look for them.** Step 1's pgrep matches only processes of RUN. But $P/wpd.py is
shared. These scripts run `$S/wpdp/wpd.py` on their own stores: R-WP-CPF2's rcpf2/scripts/latelevel.sh and gftest.sh,
R-WP-CPF2's rwpcpf2/scripts/modtest.sh, and WP-CPF2's wpcpf2/scripts/followup.sh and pilot.sh. I read them; none was
running at 17:45. `cp X $P/wpd.py` truncates and rewrites the same inode. A process that starts or hashes the file
during the copy therefore reads a partial file or records a wrong md5. After the copy, every later run of those scripts
silently gets 15288c29: gf_install runs in its addq on its own prod store, so its results change to the fixed jets, and
cpfmod2 fb70b41c refuses at import. That is a hazard to other processes, so M. **Fix** (in the fixed copy, steps 0, 1,
3 and after-DONE 4):
- Tell the agents first.
- Add `pgrep -af "[w]pd\.py|[w]orker\.sh|[g]phi_gf\.py|[s]upersede\.py"` to step 1, and require that it lists nothing.
- Install by `cp X $P/wpd.py.new && mv -f $P/wpd.py.new $P/wpd.py`. The rename is atomic, so a starting process sees v1
  or the patched file, never a partial one.

### m

**m1. l.342 "cplmod's and cpfmod's `_engine_check` and the ℱ module's PIN are unaffected"; §7 l.534–536 "Tell the ℱ
reader".**
- The sentence is true for cplmod 2d86d7dd and cpfmod 58dc59e4, which check code/ only.
- It is not true of WP-CPF2's frozen cpfmod2 fb70b41c. Its WPD_OK = {1477e3e6, c0bb1c5a}, so it refuses both patched
  wpd.py at import (safely, before config.json is written).
- It is not true of axmod 995444fe either, which accepts only the cpf sidecar of 58dc59e4.
- Since the report was written, the coordinator has frozen two newer modules. R-WP-CPF2's fixed cpfmod2 c097ac5a
  (accepts all four wpd.py) is S/cpfmod2gf_p1A, NAME cpf2. R-WP-AX's addendum axmod f99b6236 (accepts 58dc59e4,
  fb70b41c and c097ac5a) is S/axmod_p1A.

**Fix:** the sentence and the plan name those two modules and what each needs (the table in §8). cplmod_p1A's README
line "under v1 wpd.py 1477e3e6" becomes "under wpd.py 15288c29".

**m2. supersede.py's move is not atomic in the direction that loses data (l.347; supersede.py l.106–111).** It moves the
.sha256 first, then the .npz, then writes the ledger row. If the process dies between the two moves, the store holds a
.npz without its checksum. That chunk is pending, so the next worker overwrites it, and the original record is gone:
its .sha256 sits in superseded_gf/ with no row. The store stays consistent, and the lost values are only the loose ones
being replaced, so no bound is affected. **Fix:** R/code_fix/gf/supersede.py copies both files into superseded_gf/,
checks the copy's sha256 against the store's record, writes the ledger row (flushed and synced), and only then removes
the store's files, checksum first. A forced crash after the first removal left the original whole, with its row (§6).
The fixed copy also backs the chunks up before the move and counts .npz against .sha256 after it.

**m3. Step 4 has no rollback (l.459–466).** The undo line covers only step 3. **Fix:** R/code_fix/rollback.sh, tested
twice on my copy (§6). It refuses a claimed chunk and one the store holds complete. It checks each copy and checksum
against the ledger row's sha256, copies both back, and then sets the ledger and the copies aside together, so a later
move starts clean. The backup of m2 is a second route.

**m4. The report does not discuss what the cold residue cells that stand can cost (§4.4, l.346–352).** 240 residue
cells, in chunks 24, 27, 29, 31, 36, 39, 41 and 43, came out cold under v1 and stand under the report's rule. Keeping
them is sound (§1.3), but they are not uniformly tight. Rewritten under the fix, c00039's cells 1200–1207 fall from k3
3,184.63 to 1,264.59 (ratios down to 0.397), and their ψν from 65.15 to 29.30. c00036's 24 residue cells move by at
most 2.2·10⁻¹² relative.

`verify` and `k3at` form three suprema over the leaves from these letters:
- **K₃:** cannot be set by them. RIG-LIE2 (reports/RIG-LIE2.md l.17–25) proves K₃ ≥ L = 3,791.25 for (1, D_A), and that
  is above every residue cell's k3 in the store. The cost to K₃ is zero.
- **k3^ψ(μ):** not affected on the written chunks (4.271 against 4.375 on the cold non-residue cells).
- **k3^ψ(ν):** affected. It feeds WP-H's 𝔵^ψ_q (WP-D.md l.163). Four standing cells exceed the largest cold non-residue
  value written so far, 49.17: c00039's 1200, 1201 and 1207 and c00027's 847 (65.15, 52.12, 50.93 and 52.68).

So, unless a cell still to come exceeds them, the run reports sup k3^ψ(ν) up to 1.325× too large. That constant is loose,
not false, and W is otherwise untouched.

**Fix:** supersede every residue-bearing chunk at step 4, with the fixed supersede.py's `--all-residue`: 20 chunks, 616
cells. The 8 extra chunks cost about 5,700 CPU-s; their stored cost is 5,748. The minimum would be c00027 and c00039
(about 1,400 CPU-s), but the frozen script's rule is fixed, so they would have to be moved by hand. This cannot wait
until after DONE.json, because cmd_next hands out no pending chunk then and verify counts the missing chunks as
problems.

**m5. §1.4 l.119–124 rests the sign of R² and of R²(1−x)e^{2Q} on FLOAT samples inside a PROVED claim.** The rigorous
sign is available from the same computation and should be cited instead. The fixed engine's enclosures themselves lie
in (0, ∞): R² ⊂ [110.1, 137.6] on cell 128 of (1,2) and [25.2, 30.5] on cell 64 of (2,2), computed here. TMK's square
root also asserts a positive operand, and it ran on all 24 cells. This changes no bound.

### n

- **n1.** l.429: under `bash -c`, or any wrapper whose command line holds the pattern, `pgrep -f` matches its own parent
  shell. The check then exits although nothing runs (computed: rc 0 with no process of the run). It fails safe. Fix: the
  bracket form, `[w]orker\.sh` and `[w]pd\.py`.
- **n2.** l.364: the selftest has 14 negative controls, not 13 ("F NaN bound" is missing from the list).
- **n3.** l.388 "the fix is no dearer per batch": the figures compare runs under different loads. (1,1) b0 took 105.1
  against 84.0 stored on the identical code path, and b111 here took 109 against 79.7. The argument, that dropping a
  neighbour removes work, stands; the figures alone do not show it. Say so.
- **n4.** l.400 "agrees to the last bit": b54's Gmax does, but 10 of its 436 floats are lower (≤ 3.09·10⁻¹⁶ relative),
  as l.380 says.
- **n5.** l.503–506: an element is about 13,000–32,000 CPU-s, so `timeout 5900 … complete --depth 3` may end before the
  element does. It resumes from the checkpoint. Say to repeat the line until it prints the chunks.log line, or to resume
  the workers once the refused batch is in the checkpoint; that batch's cells then record "split, 3 levels allowed".
- **n6.** The element record's `meta.engine` is config.json's record (wpd.py 1477e3e6), although 15288c29's `cmd_gphi`
  writes it, and the record carries no `wpd_md5` (gphi_gf.py l.270–281). The chunk records do carry `wpd_md5`: 1477e3e6
  in the v1 records, 15288c29 plus `gf_md5` in the fixed ones. Nothing reads the element's value now; add it if
  gphi_gf.py is ever revised.
- **n7.** Standalone `gphi_gf.py complete` imports gf/gffix.py from its own directory and records its md5 without
  checking it against the pin (wpd.py's GF block does check). Harmless while P/gf holds the frozen copy.
- **n8.** gphi_gf.lock: two processes that find the same dead pid can both remove the stale lock, and one can then take
  the new lock just as the other removes it. This needs two simultaneous starters, and the plan has none.
- **n9.** The GF block does not load gf/ at import. `gf_install` does, in `cmd_work`, `cmd_addq` and `cmd_gphi` (and in
  042da6c7 also `cmd_l4` and `cmd_cf`). In `cmd_addq` it runs after config.json's NAME registration, so a missing or
  altered gf/ leaves the NAME registered with no chunk written. That is harmless, and the plan installs gf/ before
  wpd.py. l.512 "refuses to start without gf/" means "refuses any production job".
- **n10.** l.380 "94.0 CPU-s (stored 127.8)" and the other costs: on the same code, my reruns took 0.85–1.37× the stored
  or reported figures (c00011 487.7 against 428.9, c00039 676.5 against 744.2, b111 109 against 79.7). The estimates
  carry that spread.

## 1. The diagnosis

I traced one 𝒢^Φ cell of each failing element through the original engine and through gffix, at the weight, the
neighbour's polynomial, the fields, R² and the refusal (R/scripts/diag_g.py):

| cell | original | fixed | cost |
|---|---|---|---|
| (1,2) 128 | (1,1)'s weight 0 ± 2.22·10⁻¹⁶ kept; image σ′ ∈ [2.486, 2.697], out of (1,1)'s box; G′ centres to 10¹⁹; F_R ∈ [−18.64, 40.90]; R² ∈ [−1425, 1673]; refused at che.py:174 via phic.py:73 (Chart) | (1,1) dropped; R² ∈ [110.1, 137.6]; bounded, Gmax₃ 0.124 | 164 CPU-s, 689 MB |
| (2,1) 992 | (1,1) and (1,2) kept at 0 ± 2.22·10⁻¹⁶; (1,2)'s G′ centres to 4.5·10²⁰ at σ′ ∈ [−1.012, −0.812]; F_m ∈ [−0.2076, 0.1014]; R² ∈ [9.45, 11.33], no refusal there; refused at phic.py:150 (Side): the square root's operand [2.888, 20.73] gives the hull [−4.231, 11.104] (c₀ 3.436), and recip refuses | both dropped; F radii about 10⁻⁴; bounded, Gmax₃ 18.59 | 314 CPU-s, 720 MB |
| (2,2) 64 | (1,1) and (2,1) kept; (2,1)'s G′ centres to 7.1·10²⁸; an exp-overflow warning at tmk.py:436; F_R ± 3.17·10⁶, R² ± 1.005·10¹³; refused at che.py:174 | both dropped; R² ∈ [25.2, 30.5]; bounded, Gmax₃ 2.61 | 337 CPU-s, 731 MB |

All three match §2. For (2,1), the claim is that the operands are positive up to the square root and that the square
root's enclosure straddles 0; it is confirmed. The proof that R² and R²(1−x)e^{2Q} are nonzero on the 24 cells is sound
once m5's sentence is replaced: the fixed engine's enclosures contain the true ĝ (§4.1) and lie in (0, ∞).

**One failed letter cell.** I ran cell 784 (c00026 position 0, (1,2)'s s8 row, stored +∞) through v1's own
`wpd.letters_cells` at N = 5 (R/scripts/letters1.py).
- With the original blend it refuses, "TMK recip: range contains 0", in 53.0 CPU-s, and every letter is +∞, as stored.
- With gffix installed it is bounded and cold: k3 1060.145589670967 (the report's 1060.15), L1 0.129, L2 1.72, L3 17.46,
  in 276.8 CPU-s.
- The job took 330 CPU-s and 432 MB.

**Census.** An independent test on the weights' Taylor-model structure (every centre coefficient 0 and radius > 0),
which does not use gffix, gives exactly gffix's drop set on every L00 cell and every 𝒢^Φ cover cell. No genuine weight
is dropped anywhere. The counts are the report's:

| set | residue cells | residue-free batches |
|---|---|---|
| L00 | (1,1) 0, (1,2) 640, (2,1) 576, (2,2) 704 | – |
| 𝒢^Φ cover (1,1) | none | all |
| 𝒢^Φ cover (1,2) | 1,152 cells in 144 batches | b ≡ 0 mod 9 |
| 𝒢^Φ cover (2,1) | 1,152 | b0–b8, b81–b89 |
| 𝒢^Φ cover (2,2) | 1,280 | b0, b81 |

**Chunk layout.** Against levels/L00.npz, (1,2)'s side A is 5 t × 9 s blocks of 8 cells. Block k = 9t + s sits in chunk
24 + ⌊k/4⌋ at position 8(k mod 4). Side B is laid out the same way from chunk 36. I verified this on both sides for all
720 cells. The failed cells by chunk are {26: 8, 28: 8, 30: 8, 32: 8, 34: 32, 35: 8, 38: 8, 40: 8, 42: 8}: the s8 blocks
t0–t4 on side A, t0–t2 on side B, and the whole of c00034 (t4 s4–s7). That is 96 cells, all of them residue cells.

## 2. gffix

- The hull test is outward. `phi_const` calls the same `sT._hull3()` as `phi_jet`: c₀ ± spread, moved outward by
  2U|·| + ETA, with NaN mapped to ±∞. It declares 0 only where hi ≤ 0, and 1 only where lo ≥ 1.
- Where Φ reaches 1 on only part of a cell, the hull straddles 1. `phi_const` is then unknown, `chi_zero` is false,
  nothing is dropped, and the cell is computed as before. The residue cannot arise there anyway: TMK's `b·(−1.0) + 1.0`
  adds 2U·Σ|c| only when b is the exact constant 1.
- The enclosure is kept. A dropped term is identically zero on the closed cell, with all its derivatives. By Faà di
  Bruno, every term carries Φ^(k)(s(p)) with k ≥ 1, which is zero where s ≤ 0 or s ≥ 1. Leibniz then makes the
  product's jet 0, since G_{i′j′} and G_ij are polynomials. Every other term is the original computation, line for line:
  `cell_jets_gf` differs from prodbg's `cell_jets` only by the `# GF` lines. The premise, that Φ is flat outside (0, 1)
  and the hull is outward, is the original code's own premise for `phi_jet`'s exact constants.
- The residue is the only source: the census found it only where both Φ_{l−1} and Φ_l are the exact constant 1.
- No test is non-outward, and nothing is dropped where the weight is not identically 0. No M finding here.

## 3. Robust

- **Halving.** The two halves are concatenated per cell. A cell's bound does not depend on its batch-mates: gphi_cells'
  bound depends only on the cell, through its p-tables over the cell's (t, σ) box and n_sup over its U range.
- **The 8-sub-box split.** split8 cuts each axis at fl((lo + hi)/2), with lo ≤ m ≤ hi asserted. The closed halves cover
  [lo, hi] exactly, so the 8 closed sub-boxes cover the cell and each lies inside it.
- **The max.** merge_max takes the maximum per word over the sub-boxes (GJ per J, Gmax, Gw), which is a bound at every
  point of the cell.
- **The depth limit.** `depth` 2 allows 64 sub-boxes per cell. A sub-box still failing at depth 0 raises Refused, and
  run_element then writes nothing; `writable` also refuses an incomplete or non-finite element. A NaN or ±∞ bound counts
  as a failure, so no +∞ can stand for a 𝒢^Φ cell.
- **Other exceptions.** `_one` catches AssertionError only. Any other exception ends the job, so the worker retries and
  keeps the claim, which is the safe direction.
- **"Never triggered".** The three failing batches complete under the fix through plain `gphi_cells`, with no Robust at
  all: (1,2) b8 max Gmax₃ 0.219566 (103.8 CPU-s, 1,280 MB), (2,1) b62 31.0567 (143.3 CPU-s, 1,316 MB) and (2,2) b4
  4.29682 (148.5 CPU-s, 1,276 MB), each the report's value. So Robust would not halve on those batches. That is all the
  claim can say; on the other batches it is untested, as the report's §8 states.

## 4. No change where nothing failed

| rerun (my copies, fixed engine) | result | cost |
|---|---|---|
| (1,1) 𝒢^Φ batch b111, against the live checkpoint | GJ, Gw and Gmax_cells bit for bit at every k | 109 CPU-s, 1,371 MB |
| `tree_gf/wpd.py work srun 0 11` (c00011: 8 cells of (1,1), no residue), against the live chunk | 8 of 8 cells bit for bit in every array | 487.7 CPU-s (stored 428.9), 481 MB |
| `tree_gf/wpd.py work srun 0 36` (c00036: 8 non-residue cells at s0, among them the hot cells 1080 and 1086, and 24 residue cells, in one call) | the 8 non-residue cells bit for bit in every array. The 24 residue cells: every float array (L, LR, H, the word levels, k3, ψ, ψν) lower or equal on every cell, never higher; the largest decrease 2.2·10⁻¹² relative (L3, LR3), k3 lower by at most 8.4·10⁻¹⁵ relative | 687.4 CPU-s (stored 723.9), 1,153 MB |
| `tree_gf/wpd.py work srun 0 39` (c00039: 32 residue cells, all cold under v1) | every float array lower or equal on every cell, never higher. Positions 0–23 change k3 by at most 2.3·10⁻⁵ relative. Cells 1200–1207 fall: k3 3,184.63 → 1,264.59, 2,571.40 → 1,255.56, …, 2,469.08 → 1,212.36 (ratio min 0.397); ψν max 65.15 → 29.30; ψ max 4.271 → 3.652 | 676.5 CPU-s (stored 744.2), 1,150 MB |

**Jets coefficient by coefficient** (R/scripts/jets6.py): cell 784's jets at N = 6 through
cells3.cell_jets_tmk_shared, which is Λ₄'s own call.
- Original: the largest radius per field is R 5.98·10⁹, W 2.07·10¹², m 6.1·10¹², n 2.46·10¹² and s 3.2·10¹¹. Every
  field's value straddles 0.
- Fixed: 3.7·10⁻⁴, 3.1·10⁻⁴, 4.8·10⁻⁴, 5.3·10⁻⁴ and 3.2·10⁻⁵, with R ∈ [9.68, 11.73].
- In every field, all 84 centre coefficients are bit for bit the original's, and all 84 radii are smaller.
- 110.2 CPU-s, 454 MB.

"Every radius no larger" holds on every residue cell I tested: c00036's 24 and c00039's 32 by their letters, and cell
784's jets coefficient by coefficient. It is computed, not proved. It holds because TMK's radius formulas are monotone
in the input radii when the centres are identical. The report labels it computed, and that is the right label.

## 5. The patched wpd.py

- **Both diffs.** make_patch.py (361b4e4d) reproduces both files. It builds 15288c29 from v1 1477e3e6 (diff e05cb1fa),
  and 042da6c7 from c0bb1c5a (diff 65ed7ed7), where c0bb1c5a is `patch -p0` of R-WP-L4's code_fix/wpd.py.diff on v1.
- **The hooks.** The diffs contain only these:
  - the GF block, which loads gf/gffix.py and gf/gphi_gf.py from beside wpd.py at their pinned md5s, and does nothing for
    a mock run;
  - `cmd_work`: install, and `gf_md5` and `wpd_md5` in the chunk record;
  - `cmd_gphi`: hands the element to `gphi_gf.run_element`;
  - `cmd_addq`: install, and `gf_md5` in the sidecar;
  - in 042da6c7 only, `cmd_l4` (install) and `cmd_cf` (install, and Robust around whichever phic the job loaded).

  The WP-L4 version is WP-L4's fixed patch plus those hooks only.
- **Selftests.**
  - selftest_gf (my copy of G/fix, on my scratch run): 39 checks, 0 failed, 42.3 CPU-s, 263 MB, 14 negative controls
    (n2).
  - `wpd.py selftest`: 15288c29 34 of 34 (3.2 CPU-s); 042da6c7 65 of 65 (8.0 CPU-s).
- **Records.** My c00011, c00036 and c00039, rewritten under 15288c29, carry `wpd_md5` 15288c29 and `gf_md5` 1e5294a6.
  The original records carry `wpd_md5` 1477e3e6 and no `gf_md5`. The element record carries `meta.gf`: gffix, driver and
  prodbg md5s, depth, seed mode, the seeded batches and which of them carry residue, the superseded original values, and
  provenance counts. See n6.
- **A mixed store.** `verify` checks a chunk's checksum, background, version, box and letters, and an element's
  completeness, checksum and background. It binds no code md5, and `work` exempts wpd.py from its engine check. On my
  copy srun2 I put the 41 v1 chunks with the three fixed ones (c00011, c00036, c00039) and the (1,1) element written by
  `gphi_gf.py complete`. `verify` under 15288c29 and under v1 then printed the same:
  - "level 0: 2880 cells, 96 chunks, 44 complete and consistent";
  - "gphi element (1,1): G^rho <= 10.5557 over 1296 cells";
  - "verify: 0 problems" (4.3 and 3.8 CPU-s).

  `progress` read the same 44 chunks, and `gphi_gf.py status 2 1` read both checkpoints. A store that mixes v1 and fixed
  records therefore reads as one. The K₃ line printed +∞ there because the v1 chunks still hold the 96 failed cells, and
  it is marked partial. `wpd_run.sh status` counts .sha256 files, and its chunks.log totals count a superseded chunk
  twice, as the report says.

## 6. supersede.py and the 12 chunks

- **Selection.** A written chunk with no `gf_md5` qualifies when one of its residue cells failed or is hot by the run's
  rule. My own analysis of the store gives the same 12 chunks: [25, 26, 28, 30, 32, 33, 34, 35, 37, 38, 40, 42]. The 312
  hot cells on L00 are 160 residue and 152 non-residue cells. The 96 failed cells are all residue cells, and the hot
  residue cells have k3 ≥ 7.35·10¹².
- **Chunks 36, 39, 41 and 43** do carry residue (24, 32, 32 and 32 cells), and so do 24, 27, 29 and 31 (24, 32, 32 and
  32). That is 240 residue cells in 8 chunks that stand, every one of them cold, the largest k3 3,184.63. They may stand
  by §1.3. m4 gives what they cost: nothing to K₃ or W, and up to 1.325× on k3^ψ(ν).
- **The frozen supersede.py (7498f6b1)** on my copy R/srun2 (the run's config and levels, the 44 L00 chunks, the four
  checkpoints):
  - It lists the 12, with 360 cells and 21,745 original CPU-s (0.8 CPU-s).
  - With claims/L00/c00025 present it refuses ("chunks [25] are claimed"), and with a process named
    `python3 wpd.py work <run> 0 25` alive it refuses ("wpd.py work pid … alive"). Both refusals come before anything
    moves.
  - `--move` leaves 32 .npz and 32 .sha256, a 13-line ledger, and 12 copies whose sha256 equal their rows; a list
    afterwards finds none.
  - The move order is as m2 says, from the code. I did not crash it.
- **The fixed supersede.py (fea0d29d)** on a fresh copy R/srun3 with RUN's 44 v1 chunks:
  - The default list is the same 12. `--all-residue` lists 20 chunks [24…43], with 616 cells and 27,493 original CPU-s.
  - A claimed c00024 is refused before anything moves.
  - I forced a crash: R/scripts/crash_sup.py makes `os.remove` raise right after its first call, which is the moment
    after c00024's .sha256 leaves the store. The store kept c00024.npz bare (pending). Its copy and checksum were whole
    in superseded_gf/ with its ledger row, and the copy's sha256 equalled the row.
  - Rerunning the move moved the other 19 (c00024 is no longer complete, so it is not listed). That gave 20 rows and 20
    copies, every one matching its row, and 24 .npz/.sha256 pairs plus the bare one in the store.
  - The revised rollback.sh restored all 20, overwriting the bare one. Every store .npz was then byte-identical to RUN's,
    and the ledger and copies were set aside. A second `--move --all-residue` then ran cleanly (20 chunks), and a second
    rollback was again byte-identical to RUN's. A default `--move` after that moved the 12, as the frozen script does.
  - Each run took about 1 CPU-s.
  - My first rollback.sh left the copies in place, so on srun2 a second frozen `--move` refused ("already holds
    c00025.npz.sha256"). That is safe but not clean, and the revision fixes it.
- **Ledger.** One row per chunk, with chunk, sha256, cells, residue, failed, hot residue, hot other, CPU-s, wpd_md5,
  written, moved and by. The fixed script names itself in `by`.

## 7. Seeding and policies A and B

- **Keeping finished v1 batches is sound** by §1.3. Each is an enclosure of a finite computation in which the residue
  encloses an exact zero. I checked that every kept batch is finite: no NaN or ±∞ in any of its numbers.
- **The junk batches** are the ones whose values the residue blew up: (1,2) b7 674.33, (2,1) b53 15,755.6 and (2,2) b3
  1.089·10⁹, each finite. The checkpoints hold (1,2) b0–b7, (2,1) b0–b61 and (2,2) b0–b3. So `--redo 7`, `53` and `3`
  keep b0–b6, b0–b52 with b54–b61, and b0–b2.
- **Policy A gives exactly policy B's G^ρ.** G^ρ is the maximum of Gmax at k ≤ 3 over the element's batches.
  - Among the kept batches, the maximum is at the residue-free b0 for (1,2) (0.34577) and (2,2) (5.98532). The fix
    reproduces b0 bit for bit.
  - For (2,1) the maximum is at b54 (62.332138283969925). I recomputed b54 under the fix: Gmax is equal, 426 of 436
    floats are equal and 10 are lower by at most 3.09·10⁻¹⁶ relative (108.2 CPU-s, 1,346 MB).
  - Every other kept residue batch lies below those maxima, and under B its recomputed value would be no larger (the
    enclosures are nested). The batches still to compute are the same under both policies.

  So max_A = max_B. The per-J words GJ and Gw may be looser under A on some J, but nothing downstream reads them: no
  module reads store/gphi beyond G^ρ, and verify prints only `grho_up6`.
- **Seeding,** on my copy srun2 (out/seed_*.out):
  - `seed 1 2 --seed keep --redo 7` seeds b0–b6 (b1–b6 carry residue) and leaves b7.
  - `2 1 --redo 53` seeds b0–b52 and b54–b61.
  - `2 2 --redo 3` seeds b0–b2.
  - A second seed refuses ("exists: seeding happens once", rc 1).
  - The four original checkpoints' md5s are unchanged.
  - `status 2 1` then shows the WP-GF checkpoint with 61 batches, 488 cells and max G 62.3321.
- **The lock, resume, release and exit** all read as the report says:
  - The lock uses O_EXCL with the pid. A dead pid is taken over; a live or reused one refuses (n8).
  - On resume, run_element's `seed` returns the existing el_I_J.gf.json untouched, and `gphi_element_prod` checks the
    copied meta and skips the done batches.
  - `resume` releases the three element claims: it removes every c?????, refine_L?? and el_*_* claim when no worker of
    the run is alive.
  - On exit, cmd_next prints DONE only when DONE.json exists and all four store/gphi/el_*.npz are complete, and no
    pending chunk is handed out after DONE.json. The elements are written atomically with their .sha256.
- **`complete (1,1)`** on my copy wrote the element through the same path. It recorded 1,296 cells and 162 batches, none
  with a residue weight, all seeded from the checkpoint; G^ρ ≤ 10.5557; CPU-s 15,005.2 (the original's); and a
  chunks.log line ending "[WP-GF fix, gffix 1e5294a6]". It took 0.9 CPU-s.

**Recommendation: policy A.** It gives the same G^ρ for about 7,500–8,300 CPU-s less. That figure is estimated, from the
report's table, whose batch counts I reproduced: 155, 101 and 159 under A against 161, 153 and 161 under B.

## 8. The plan the coordinator should run

The fixed copy's §7 carries the full command lines. Step by step:

0. (New.) Tell the agents whose scripts run $P/wpd.py (M1), and the coupling, ℱ and ax readers, that $P/wpd.py becomes
   15288c29 now and 042da6c7 after DONE.json, with `gf_md5` in the records.
1. **Preconditions.**
   - The workers are not running; 44 of 96 L00 chunks are written; claims/L00 is empty; claims/gphi holds the three
     elements.
   - wpd.py is 1477e3e6, and there is no gf/ and no wpd.py.v1.
   - No process anywhere runs $P/wpd.py, worker.sh, gphi_gf.py or supersede.py. Use bracket patterns (M1, n1).
2. **The frozen files** and the code copy, as the report gives them (md5s confirmed). Add the fixed code's md5s
   (supersede.py fea0d29d, rollback.sh 51d0a502; its tree's wpd.py 1477e3e6 and code/ = P/code). selftest_gf reads RUN
   only and writes its scratch in G/tests.
3. **Install** gf/ first, then wpd.py by an atomic rename.
   - Check the md5s; selftest 34 of 34; gf_install prints 1e5294a6.
   - Rollback: the same rename back from wpd.py.v1, then remove gf/.
4. **Supersede.**
   - Back up chunks 24–43 with their checksums (20 pairs) and check them.
   - List with the fixed supersede.py: 12 by default, 20 with `--all-residue`.
   - Run `--move --all-residue`.
   - Check: 24 .npz, 24 .sha256, a 21-line ledger.
   - Rollback: R/code_fix/rollback.sh RUN, or copy the backup back.
   - Without the fixed code: the frozen script, after a backup of the 12 (m4 then stands).
5. **Policy A:** the three seeds; the original checkpoints' md5s must be unchanged.
6. **Resume**, as the report says.
7. **Checks**, as the report says; the failure path per n5.

After DONE.json, this is R-WP-L4 §9's order with WP-GF's two substitutions and the R-WP-CPF2 and R-WP-AX freezes:

1. Both workers have exited at DONE.json.
2. The coupling addq with S/cplmod_p1A under 15288c29, repeated until it writes 0 chunks; then cplcheck and verify.
3. Optionally, finish.
4. The 042da6c7 install: atomic, with worker.sh's patch and l4/ as WP-L4 says, after step 1's pgrep checks.
   - selftest 65 of 65;
   - `enable --l4 0 --cf --cf-phic fast`;
   - resume.
5. When the workers exit again: verify.
6. The ℱ addq with S/cpfmod2gf_p1A (cpf2, c097ac5a), detached, repeated until it writes 0 chunks; then cpfcheck2 and
   verify.
7. The ax addq with S/axmod_p1A (f99b6236, WPAX_CPF=cpf2), repeated until it writes 0 chunks; then axcheck_fix,
   axcheck and verify.
8. K₃ needs no check: the L bound covers it, and step 4 leaves no v1 residue letters (m4).
9. finish.

Each frozen module under the two patched wpd.py:

| module | under 15288c29 | under 042da6c7 | needs |
|---|---|---|---|
| cplmod 2d86d7dd (S/cplmod_p1A) | accepts: no wpd pin; `_engine_check` covers code/ only; cplcheck 30b26e93 reads its own keys and ignores `gf_md5` | accepts (R-WP-AX ran it under 042da6c7 + gf on a pilot, cplcheck 0) | nothing; in its README, "under v1 wpd.py 1477e3e6" becomes 15288c29 |
| cpfmod 58dc59e4 (S/cpfmod_p1A, fallback) | accepts: code/ and its PIN over sys.modules; gffix sits in gf/, not code/ | accepts | nothing |
| cpfmod2 fb70b41c (S/wpcpf2/cpfmod2_p1A) | refuses at import, before config.json is written: WPD_OK = {1477e3e6, c0bb1c5a} | refuses | one line: add 15288c29 and 042da6c7 to WPD_OK. R-WP-CPF2's c097ac5a does this and is frozen as S/cpfmod2gf_p1A |
| axmod 995444fe | accepts: no wpd or engine pin, only axmem 5c565352 (R-WP-AX tested both) | accepts | one line if cpf2 is run: add c097ac5a to `_accepted()['cpf']`. S/axmod_p1A/axmod.py f99b6236 does this |

## 9. Λ₄ and 𝒞_f under the fix

Both are touched, and both need the fix. Λ₄'s letters6 (82e9bb8c, l.266) and phic_fast (1871c3b7, l.563, 1480, 1648,
1671) take their jets through cells3.cell_jets_tmk_shared, prodbg's dispatcher and `bg.cell_jets`, which is the method
gffix replaces. 042da6c7's `cmd_l4` installs the fix. Its `cmd_cf` installs it too and wraps phic's `gphi_cells` in
Robust, after load_phic_fast's s2batch wrapper; it reads kmax as the fourth positional argument, which is how
`gphi_element_prod` passes it.

Small tests, one cell each:
- **Λ₄:** cell 784's jets at N = 6 through letters6's call (§4). With the original blend the radii are 10⁹–10¹² and every
  field straddles 0, so that cell's L4 record would refuse or be +∞. With the fix, the centres are bit for bit and the
  radii 10⁻⁵–10⁻⁴.
- **𝒞_f:** cell 128 of (1,2)'s cover through cmd_cf's route (R/scripts/cf_small.py: phic_fast 1871c3b7 loaded as phic
  with s2batch 1, `gphi_cells(…, μ = 1·10⁻⁵, kmax 4, …, K 3, 'tm', nb 4)`).
  - Original: refused, "TMK recip: range contains 0", at phic_fast.py:160 ← che.py:174 (96.1 CPU-s, 436 MB).
  - Fixed (gffix plus Robust at depth 2, as cmd_cf installs them): bounded whole, with no halving; Gmax per k 0.00221,
    0.00749, 0.0116, 0.0174 and 0.0255 (83.7 CPU-s, 895 MB).

So the report's §8 expectation, that the CF elements would fail without the fix, is now computed on one cell, and the
042da6c7 hooks are needed, as the plan has them.

## 10. The 152 blend-strip hot cells

They are not residue cells. The census flags no residue weight on any of the 152, not only on a sample. The sample of 8
(cells 354, 1297, 208, 641, 286, 1086, 1011 and 1080; k3 5.7·10⁴ to 4.2·10⁶) has 0 residue neighbours and 1 to 3 genuine
ones each. All 152 are in elements (1,1) and (1,2), with k3 from 4.26·10⁴ to 1.85·10⁷. Cells 1080 and 1086 recompute bit
for bit under the fix (c00036 above), so the fix leaves them to refinement, as the report says.

## 11. (2,1)'s G^ρ ≥ 62.33

G^ρ_ij feeds only the per-element target radius ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) (eq:appc-target; P-RES2.md l.165–178; SCOPE-R.md
row C2). G0x.md l.565–580 records that it changes no constant or closing condition, so it is not in W. 𝒞_f reads the CF
records at the case μ (1·10⁻⁵ after mu_up), not G^ρ. A larger G^ρ only makes ϱ_ij smaller, which costs refinement work,
not soundness. b54 sets 62.33 under either engine, so the policy does not change it (§7).

## 12. Costs, files and md5s

- **md5s.** Every md5 in Appendix A and §7 that I checked is right: gffix 1e5294a6, gphi_gf f8d9d1b1, supersede
  7498f6b1, make_patch 361b4e4d, selftest_gf 229a32e4, wpd_v1_gf 15288c29 (diff e05cb1fa), wpd_l4_gf 042da6c7 (diff
  65ed7ed7), live wpd.py 1477e3e6, and fix/code = P/code (every .py).
- **Records.** l.512's "the chunk record carries `wpd_md5` (15288c29 for the rewritten ones)" is right; the v1 records
  carry 1477e3e6.
- **Batch counts.** §6's are right: 155/101/159 under A, 161/153/161 under B.
- **Costs.** The cost figures are estimates, and the measured ones come from runs under load (n10). The L00 estimate
  rises by about 5,700 CPU-s with `--all-residue`. The total for A, 52,500–65,700 CPU-s, is about 15–18 h of one worker.
  Once L00 is written, w1 is free, and cmd_next lets it take an element too (worker 1 asks for letters first, then 𝒢^ρ),
  which shortens the wall time.

## Appendix. My jobs and files

All jobs ran one at a time under R/scripts/job.sh: free memory checked above 4,000 MB, nice 19, autogroup 10, oom 800,
one thread, an address-space limit of 2,500 MB, and an explicit timeout. In all they used 3,977 CPU-s, and the largest
VmHWM was 1,371 MB. Outputs are in R/out/.

| job | CPU-s | VmHWM MB |
|---|---|---|
| diag_g (1,2) 128, (2,1) 992, (2,2) 64 | 164.1, 313.7, 336.8 | 689, 720, 731 |
| census, store analysis, psinu analysis | 1.0, <1, 0.4 | ≤ 51 |
| 𝒢^Φ batches under the fix: (1,1) b111, (2,1) b54, (1,2) b8, (2,1) b62, (2,2) b4 | 109.0, 108.2, 103.8, 143.3, 148.5 | 1,371, 1,346, 1,280, 1,316, 1,276 |
| work c00011, c00036, c00039 under 15288c29 | 487.7, 687.4, 676.5 | 481, 1,153, 1,150 |
| letters of cell 784 (v1 letters_cells, original and fixed) | 330.0 | 432 |
| jets of cell 784 at N = 6 | 110.2 | 454 |
| 𝒞_f cell 128, original and fixed | 96.3, 83.9 | 436, 895 |
| selftest_gf, wpd.py selftest 15288c29, 042da6c7 | 42.5, 3.3, 8.8 | 263, 58, 78 |
| supersede (frozen and fixed), rollback, seed, complete, verify, progress, status | each ≤ 4.3 | ≤ 56 |

Files: R/scripts/ (job.sh, common.py, diag_g.py, census.py, store_an.py, psinu_an.py, rerun_g.py, cmp_chunk.py,
letters1.py, jets6.py, cf_small.py, crash_sup.py, check_sup.py, rollback.sh, chain1–5.sh); R/code_fix/ (gf/supersede.py
fea0d29d, supersede.py.diff fb658c7b, rollback.sh 51d0a502, wpd.py 1477e3e6, gf/gffix.py 1e5294a6, code/ = P/code,
code_fix.md5); R/WP-GF.fixed.md; R/NOTES.md. R occupies about 28 MB.
