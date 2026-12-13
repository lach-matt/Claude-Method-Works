# R-WP-GF: review of WP-GF (p1A's failed 𝒢^Φ elements and letter cells: cause, fix and plan)

2026-12-12, times UTC. Reader: R-WP-GF. S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, P = S/wpdp, RUN =
P/runs/p1A, G = S/wpgf, R = S/rwpgf (my scratch directory).

Report reviewed: research/warp-drive/paper/reader/notes/reports/WP-GF.md, md5 457a8929, 568 lines, committed at
d9ee721e and unchanged up to the branch's present head d982710f; S/reader/reports/WP-GF.md (md5 2c574c86) has the same
content. Line numbers below are the repository file's.

Nothing was written under P, in G or in the repository. No program of mine ran against RUN: my scripts read RUN's
levels, chunks and checkpoints, and every computation ran on my own copies (R/srun, R/srun2) with my own copies of the
engine (R/tree = v1 1477e3e6, R/tree_gf = 15288c29 with gf/, R/gf4 = 042da6c7 with gf/ and l4/). Labels are the
report's: PROVED, computed, FLOAT, estimated.

## Verdict

**CONFIRMED WITH THE FIXED COPY** (R/WP-GF.fixed.md). No code change is needed.

The cause is what the report says it is, on every failing element and on the failed letter cell I recomputed: the
χ = Φ·(−1) + 1 residue keeps a neighbour whose weight is 0 ± 2.22·10⁻¹⁶, its Chebyshev polynomial is evaluated far out of
its box, and the radius makes R² (or the square root's operand) straddle zero. gffix (1e5294a6) drops exactly the
residue neighbours, no others, and its proof holds. Robust (gphi_gf f8d9d1b1) is sound and never leaves +∞ standing for
a cell. The two patched wpd.py are v1 and WP-L4's fixed file plus the hooks only. Where nothing failed the fix changes
nothing, bit for bit, on a 𝒢^Φ batch and on whole letters chunks I reran. Policy A is sound and gives exactly policy B's
G^ρ at lower cost.

The fixed copy is needed for one M finding in the plan: §7 installs the patched wpd.py over a file that other agents'
scripts run on their own stores, checks only the run's own processes first, and overwrites the file in place. The fixed
copy also adds a backup and rollback for the supersede step, corrects the failure path for an element, names the frozen
ℱ and ax modules p1A now runs, and fixes the m and n items below.

## Findings

### M

**M1. The install (§7 step 3, l.449–451; the same for the 042da6c7 install, l.530–531) can change other agents' running
or later programs, and step 1 (l.429) does not look for them.** Step 1's pgrep matches only processes of RUN. But
$P/wpd.py is shared: R-WP-CPF2's rcpf2/scripts/latelevel.sh and gftest.sh, R-WP-CPF2's rwpcpf2/scripts/modtest.sh and
WP-CPF2's wpcpf2/scripts/followup.sh and pilot.sh all run `$S/wpdp/wpd.py` on their own stores (read; none was running
at 17:45). `cp X $P/wpd.py` truncates and rewrites the same inode, so a process that starts or hashes the file during the
copy reads a partial file or records a wrong md5, and every later run of those scripts silently gets 15288c29: gf_install
in its addq on its own prod store (its results change to the fixed jets), and cpfmod2 fb70b41c refuses at import. That is
a hazard to other processes, so M. **Fix** (in the fixed copy): tell the agents first; add
`pgrep -af "[w]pd\.py|[w]orker\.sh|[g]phi_gf\.py|[s]upersede\.py"` to step 1 and require that no listed process runs
$P/wpd.py (none at all, the simple rule); install by `cp X $P/wpd.py.new && mv -f $P/wpd.py.new $P/wpd.py`, an atomic
rename, so a starting process sees v1 or the patched file, never a partial one. The same applies to the 042da6c7
install after DONE.json.

### m

**m1. l.342 "cplmod's and cpfmod's `_engine_check` and the ℱ module's PIN are unaffected"; §7 l.534–536 "Tell the ℱ
reader".** True for cplmod 2d86d7dd and cpfmod 58dc59e4, which check code/ only. Not true of WP-CPF2's frozen cpfmod2
fb70b41c, whose WPD_OK = {1477e3e6, c0bb1c5a} refuses both patched wpd.py at import (safely, before config.json is
written), nor of axmod 995444fe, which accepts the cpf sidecar of 58dc59e4 only. Since the report was written the
coordinator has frozen R-WP-CPF2's fixed cpfmod2 c097ac5a (accepts all four wpd.py) as S/cpfmod2gf_p1A, NAME cpf2, and
R-WP-AX's addendum axmod f99b6236 (accepts 58dc59e4, fb70b41c, c097ac5a) as S/axmod_p1A. **Fix:** the sentence and the
plan name those two and what each needs (table in §8 below); cplmod_p1A's README line "under v1 wpd.py 1477e3e6"
becomes "under wpd.py 15288c29".

**m2. supersede.py's move is not atomic in the direction that loses data (l.347; supersede.py l.106–111).** It moves the
.sha256 first, then the .npz, then writes the ledger row. If the process dies between the two moves, the store holds a
.npz without its checksum: the chunk is pending, the next worker overwrites it, and the original record is gone (its
.sha256 sits in superseded_gf/ with no row). The store itself stays consistent, and the lost values are only the loose
ones being replaced, so no bound is affected. **Fix** (plan, no code change): copy the 12 chunks and their checksums aside
before the move (about 350 kB) and check them; after the move, require as many .npz as .sha256 in store/L00.

**m3. Step 4 has no rollback (l.459–466).** The undo line covers only step 3. **Fix:** R/scripts/rollback.sh (tested on
my copy, §6): it copies each ledger row's chunk and checksum back, checks the sha256 against the row, refuses a chunk the
store already holds again, and sets the ledger aside. The backup of m2 is the second route.

**m4. The cold residue cells that stand (240 cells in chunks 24, 27, 29, 31, 36, 39, 41, 43) and K₃ are not discussed.**
Keeping them is sound (§1.3), but K₃ is the maximum of k3 over the leaves, and these are loose by the residue. Their
largest k3 is 3184.63 (cell 1200, c00039), against 2472.46 for the largest cold cell of (1,1). «C39» So a standing
residue cell can set K₃ only if every other leaf, including the refined children of the 152 hot non-residue cells, ends
below 3184.63; then the excess is at most «K3EXCESS». **Fix:** add to the plan's finish a check of which leaf sets K₃
(verify prints K₃); if it is a v1 residue cell, rewrite that chunk under the fix (move it aside as supersede.py does, by
hand, with a ledger row) before finish. Cost about 750 CPU-s a chunk.

**m5. §1.4 l.119–124 rests the sign of R² and of R²(1−x)e^{2Q} on FLOAT samples inside a PROVED claim.** The rigorous
sign is available from the same computation and should be cited instead: the fixed engine's enclosures themselves lie in
(0, ∞) (R² ⊂ [110.1, 137.6] on cell 128 of (1,2) and [25.2, 30.5] on cell 64 of (2,2), computed here), and TMK's square
root asserts a positive operand, which it did on all 24 cells. Changes no bound.

### n

- **n1.** l.429: under `bash -c` (or any wrapper whose command line holds the pattern) pgrep -f matches its own parent
  shell, so the check exits although nothing runs (computed: rc 0 with no process of the run). Fails safe. Fix: the
  bracket form `[w]orker\.sh`, `[w]pd\.py`.
- **n2.** l.364: the selftest has 14 negative controls, not 13 ("F NaN bound" is not in the list).
- **n3.** l.388 "the fix is no dearer per batch": the figures compare runs under different loads ((1,1) b0 105.1 against
  84.0 stored, on the identical code path; b111 here 109 against 79.7). The argument (dropping a neighbour removes work)
  stands; the figures do not show it. Say so.
- **n4.** l.400 "agrees to the last bit": b54's Gmax does; 10 of its 436 floats are lower (≤ 3.09·10⁻¹⁶ relative), as
  l.380 says.
- **n5.** l.503–506: an element is about 13,000–32,000 CPU-s, so `timeout 5900 … complete --depth 3` may end before the
  element does. It resumes from the checkpoint; say to repeat the line until it prints the chunks.log line, or to resume
  the workers once the refused batch is in the checkpoint (its cells' provenance then records "split, 3 levels allowed").
- **n6.** The element record's `meta.engine` is config.json's record (wpd.py 1477e3e6) although 15288c29's `cmd_gphi`
  writes it, and the record carries no `wpd_md5` (gphi_gf.py l.270–281). The chunk records do (`wpd_md5`, `gf_md5`). Add
  `wpd_md5` for symmetry if gphi_gf.py is ever revised; nothing reads it now.
- **n7.** Standalone `gphi_gf.py complete` imports gf/gffix.py from its own directory and records its md5 without
  checking it against the pin (wpd.py's GF block does check). Harmless while P/gf holds the frozen copy.
- **n8.** gphi_gf.lock: two processes that find the same dead pid can both remove the stale lock and one of them can take
  the new one while the other has just removed it. Only with two simultaneous starters; the plan has none.
- **n9.** The GF block does not load gf/ at import: `gf_install` does, in `cmd_work`, `cmd_addq` and `cmd_gphi` (and
  `cmd_l4`, `cmd_cf`). In `cmd_addq` it runs after config.json's NAME registration, so a missing or altered gf/ leaves
  the NAME registered with no chunk written. Harmless, and the plan installs gf/ before wpd.py; §7's "refuses to start
  without gf/" (l.512) means "refuses any production job".
- **n10.** l.380 "94.0 CPU-s (stored 127.8)" and similar: costs measured under load; my reruns ran 15–35 % slower than the
  report's on the same code.

## 1. The diagnosis

One 𝒢^Φ cell of each failing element, through the original engine and through gffix, with traces at the weight, the
neighbour's polynomial, the fields, R² and the refusal (R/scripts/diag_g.py):

| cell | original | fixed | cost |
|---|---|---|---|
| (1,2) 128 | (1,1)'s weight 0 ± 2.22·10⁻¹⁶ kept; image σ′ ∈ [2.486, 2.697], out of (1,1)'s box; G′ centres to 10¹⁹; F_R ∈ [−18.64, 40.90]; R² ∈ [−1425, 1673]; refused at che.py:174 via phic.py:73 (Chart) | (1,1) dropped; R² ∈ [110.1, 137.6]; bounded, Gmax₃ 0.124 | 164 CPU-s, 689 MB |
| (2,1) 992 | (1,1) and (1,2) kept at 0 ± 2.22·10⁻¹⁶; (1,2)'s G′ centres to 4.5·10²⁰ at σ′ ∈ [−1.012, −0.812]; F_m ∈ [−0.2076, 0.1014]; R² ∈ [9.45, 11.33], no refusal there; refused at phic.py:150 (Side): the square root's operand [2.888, 20.73] gives the hull [−4.231, 11.104] (c₀ 3.436), and recip refuses | both dropped; F radii about 10⁻⁴; bounded, Gmax₃ 18.59 | 314 CPU-s, 720 MB |
| (2,2) 64 | (1,1) and (2,1) kept; (2,1)'s G′ centres to 7.1·10²⁸; an exp-overflow warning at tmk.py:436; F_R ± 3.17·10⁶, R² ± 1.005·10¹³; refused at che.py:174 | both dropped; R² ∈ [25.2, 30.5]; bounded, Gmax₃ 2.61 | 337 CPU-s, 731 MB |

All three match §2. The (2,1) claim, that the operands are positive up to the square root and that the square root's
enclosure straddles 0, is confirmed. The proof that R² and R²(1−x)e^{2Q} are nonzero on the 24 cells is sound once m5's
sentence is replaced: the fixed engine's enclosures enclose the true ĝ (§4.1) and lie in (0, ∞).

**One failed letter cell.** Cell 784 (c00026 position 0, (1,2)'s s8 row, stored +∞) through v1's own
`wpd.letters_cells` at N = 5 (R/scripts/letters1.py): with the original blend it refuses, "TMK recip: range contains 0"
(53.0 CPU-s), every letter +∞ as stored; with gffix installed it is bounded, k3 1060.145589670967 (cold; the report's
1060.15), L1 0.129, L2 1.72, L3 17.46 (276.8 CPU-s; job 330 CPU-s, 432 MB).

**Census.** An independent test on the weights' Taylor-model structure (every centre coefficient 0, radius > 0), not
using gffix, gives exactly gffix's drop set on every L00 cell and every 𝒢^Φ cover cell, and no genuine weight dropped
anywhere. The counts are the report's: L00 residue cells (1,1) 0, (1,2) 640, (2,1) 576, (2,2) 704; 𝒢^Φ covers (1,2) 1,152
cells in 144 batches (residue-free b ≡ 0 mod 9), (2,1) 1,152 (residue-free b0–b8, b81–b89), (2,2) 1,280 (residue-free b0,
b81), (1,1) none.

**Chunk layout.** Against levels/L00.npz: (1,2)'s side A is 5 t × 9 s blocks of 8 cells, block k = 9t + s at chunk
24 + ⌊k/4⌋, position 8(k mod 4); side B the same from chunk 36. Verified on both sides for all 720 cells. The failed
cells by chunk are {26: 8, 28: 8, 30: 8, 32: 8, 34: 32, 35: 8, 38: 8, 40: 8, 42: 8}: the s8 blocks t0–t4 on side A and
t0–t2 on side B, and the whole of c00034 (t4 s4–s7), 96 cells, all residue cells.

## 2. gffix

- The hull test is outward. `phi_const` calls the same `sT._hull3()` as `phi_jet`: c₀ ± spread, moved outward by
  2U|·| + ETA, NaN mapped to ±∞. 0 is declared only where hi ≤ 0 and 1 only where lo ≥ 1.
- Φ reaching 1 on part of a cell only: the hull straddles 1, `phi_const` is unknown, `chi_zero` is false, nothing is
  dropped, and the cell is computed as before (the residue cannot arise there: TMK's `b·(−1.0) + 1.0` adds 2U·Σ|c| only
  when b is the exact constant 1).
- The enclosure is kept. A dropped term is identically zero on the closed cell, with all its derivatives (Faà di Bruno:
  every term carries Φ^(k)(s(p)), k ≥ 1, zero where s ≤ 0 or s ≥ 1; Leibniz then makes the product's jet 0, G_{i′j′} and
  G_ij being polynomials). Every other term is the original computation, line for line: I compared `cell_jets_gf` with
  prodbg's `cell_jets` and they differ only by the `# GF` lines. The premise, Φ flat outside (0, 1) and an outward hull,
  is the original code's own premise for `phi_jet`'s exact constants.
- The residue is the only source: the census found it only where both Φ_{l−1} and Φ_l are the exact constant 1.
- No test is non-outward and no drop occurs where the weight is not identically 0. No M finding here.

## 3. Robust

- Halving: the two halves are concatenated per cell; a cell's bound does not depend on its batch-mates (gphi_cells' bound
  depends only on the cell: its p-tables over the cell's (t, σ) box, n_sup over its U range).
- split8 cuts each axis at fl((lo + hi)/2) with lo ≤ m ≤ hi asserted; the closed halves cover [lo, hi] exactly, so the 8
  closed sub-boxes cover the cell, and each lies in it.
- merge_max takes the maximum per word over the sub-boxes (GJ per J, Gmax, Gw): a bound at every point of the cell.
- Depth: `depth` 2 allows 64 sub-boxes per cell. A sub-box still failing at depth 0 raises Refused; run_element then
  writes nothing (`writable` also refuses an incomplete or non-finite element). A NaN or ±∞ bound counts as a failure.
  No +∞ can stand for a 𝒢^Φ cell.
- `_one` catches AssertionError only; any other exception ends the job, so the worker retries and keeps the claim: the
  safe direction.
- "Never triggered": the three failing batches complete under the fix through plain `gphi_cells`, with no Robust at all
  («BATCHES»), so on those batches Robust would not halve. That is all the claim can say; on the other ~415 batches it is
  untested, as §8 states.

## 4. No change where nothing failed

| rerun (my copies, fixed engine) | result | cost |
|---|---|---|
| (1,1) 𝒢^Φ batch b111 against the live checkpoint | GJ, Gw and Gmax_cells bit for bit at every k | 109 CPU-s, 1,371 MB |
| `tree_gf/wpd.py work srun 0 11` (c00011, 8 cells of (1,1), no residue) against the live chunk | 8 of 8 cells bit for bit in every array | 487.7 CPU-s (stored 428.9), 481 MB |
| `tree_gf/wpd.py work srun 0 36` (c00036: 8 non-residue cells at s0, among them the hot cells 1080 and 1086, and 24 residue cells, in one call) | 8 non-residue cells bit for bit in every array. 24 residue cells: every float array (L, LR, H, the word levels, k3, ψ, ψν) lower or equal on every cell, never higher; the largest decrease 2.2·10⁻¹² relative (L3, LR3), k3 lower by at most 8.4·10⁻¹⁵ relative | 687.4 CPU-s (stored 723.9), 1,153 MB |
| «C39ROW» | | |

**Jets coefficient by coefficient** (R/scripts/jets6.py): cell 784's jets at N = 6 through
cells3.cell_jets_tmk_shared, Λ₄'s own call. Original: the largest radius per field R 5.98·10⁹, W 2.07·10¹², m 6.1·10¹²,
n 2.46·10¹², s 3.2·10¹¹, every field's value straddling 0. Fixed: 3.7·10⁻⁴, 3.1·10⁻⁴, 4.8·10⁻⁴, 5.3·10⁻⁴, 3.2·10⁻⁵, R ∈
[9.68, 11.73]. In every field all 84 centre coefficients are bit for bit the original's and all 84 radii are smaller
(110.2 CPU-s, 454 MB).

"Every radius no larger" holds on the residue cells I tested (c00036's 24 by their letters; cell 784's jets coefficient
by coefficient). It is computed, not proved: TMK's radius formulas are monotone in the input radii with identical
centres, which is why it holds, but the report states it as computed and that is the right label.

## 5. The patched wpd.py

- make_patch.py (361b4e4d) reproduces both files: 15288c29 from v1 1477e3e6 (diff e05cb1fa), and 042da6c7 from c0bb1c5a
  (diff 65ed7ed7), where c0bb1c5a is `patch -p0` of R-WP-L4's code_fix/wpd.py.diff on v1. The diffs contain only the
  hooks: the GF block (load gf/gffix.py and gf/gphi_gf.py beside wpd.py at their pinned md5s; nothing for a mock run),
  `cmd_work` (install; `gf_md5` and `wpd_md5` in the chunk record), `cmd_gphi` (→ `gphi_gf.run_element`), `cmd_addq`
  (install; `gf_md5` in the sidecar), and in 042da6c7 also `cmd_l4` (install) and `cmd_cf` (install; Robust around
  whichever phic the job loaded). The WP-L4 version is WP-L4's fixed patch plus those hooks only.
- Selftests: selftest_gf (my copy of G/fix, on my scratch run): 39 checks, 0 failed, 42.3 CPU-s, 263 MB, 14
negative controls (n2). `wpd.py selftest`: 15288c29 34 of 34 (3.2 CPU-s), 042da6c7 65 of 65 (8.0 CPU-s).
- Records: my c00011 rewritten under 15288c29 carries `wpd_md5` 15288c29 and `gf_md5` 1e5294a6; the original records
  carry neither key. The element record carries `meta.gf` (gffix, driver and prodbg md5s, depth, seed mode, seeded
  batches, which carry residue, the superseded original values, provenance counts); see n6.
- A mixed store: `verify` checks a chunk's checksum, background, version, box and letters, and an element's
  completeness, checksum and background, and binds no code md5; `work` excepts wpd.py from its engine check. «VERIFY»

## 6. supersede.py and the 12 chunks

- Selection: a written chunk with no `gf_md5` qualifies when a residue cell in it failed or is hot by the run's rule. My
  own analysis of the store gives the same 12 chunks, [25, 26, 28, 30, 32, 33, 34, 35, 37, 38, 40, 42]: 312 hot cells
  on L00 are 160 residue and 152 non-residue; the 96 failed cells are all residue cells; hot residue k3 ≥ 7.35·10¹².
- Chunks 36, 39, 41 and 43 do carry residue (24, 32, 32 and 32 cells), as do 24, 27, 29 and 31 (24, 32, 32, 32): 240
  residue cells in 8 chunks that stand, every one cold, the largest k3 3184.63. They may stand by §1.3; see m4 for what
  that can cost K₃. W is not affected: the residue enters only the letters' looseness and, through K₃, nothing else that
  the closing conditions read.
- Refusals, ledger, atomicity, on my copy R/srun2 (the run's config, levels, the 44 L00 chunks, the four checkpoints):
  «SUPERSEDE»

## 7. Seeding and policies A and B

- Keeping finished v1 batches is sound by §1.3: each is an enclosure of a finite computation in which the residue
  encloses an exact zero; I checked that every kept batch is finite (no NaN or ±∞ in any of its 437 numbers).
- The junk batches are the ones whose values the residue blew up: (1,2) b7 674.33, (2,1) b53 15,755.6, (2,2) b3
  1.089·10⁹, each finite. The checkpoints hold (1,2) b0–b7, (2,1) b0–b61, (2,2) b0–b3, so `--redo 7`, `53`, `3` keep
  b0–b6, b0–b52 with b54–b61, and b0–b2.
- **Policy A gives exactly policy B's G^ρ.** G^ρ is the maximum over the element's batches of Gmax at k ≤ 3. Among the
  kept batches the maximum is at the residue-free b0 for (1,2) (0.34577) and (2,2) (5.98532), which the fix reproduces
  bit for bit, and at b54 for (2,1) (62.332138283969925), which I recomputed under the fix: Gmax equal, 426 of 436 floats
  equal and 10 lower by at most 3.09·10⁻¹⁶ relative (108.2 CPU-s). Every other kept residue batch lies below those, and
  under B its recomputed value would be no larger (nested enclosures). The batches still to compute are the same under
  both. So max_A = max_B. The per-J words GJ and Gw may be looser under A on some J, but nothing downstream reads them:
  no module reads store/gphi beyond G^ρ, and verify prints only `grho_up6`.
- Seeding: «SEED»
- The lock (O_EXCL with the pid; a dead pid is taken over, a live or reused one refuses), the resume (run_element's
  `seed` returns the existing el_I_J.gf.json untouched, and `gphi_element_prod` checks the copied meta and skips the
  done batches), the release of the three element claims by `resume` (it removes every c?????, refine_L?? and el_*_*
  claim when no worker of the run is alive), and the exit (cmd_next prints DONE only when DONE.json exists and all four
  store/gphi/el_*.npz are complete; the elements are written atomically with their .sha256) all read as the report says.
  `complete (1,1)` on my copy wrote the element through the same path: «COMPLETE11»

**Recommendation: policy A.** Same G^ρ, about 7,500–8,300 CPU-s less (estimated, the report's table, whose batch counts
I reproduced: 155, 101, 159 against 161, 153, 161).

## 8. The plan

The fixed copy's §7 carries the full command lines. Step by step:

0. (New.) Tell the agents whose scripts run $P/wpd.py (M1) and the coupling, ℱ and ax readers that $P/wpd.py becomes
   15288c29 now and 042da6c7 after DONE.json, with `gf_md5` in the sidecars.
1. Preconditions: workers not running, 44 of 96 L00 chunks, claims/L00 empty, claims/gphi the three elements, wpd.py
   1477e3e6, no gf/ and no wpd.py.v1; and no process anywhere using $P/wpd.py or worker.sh (bracket patterns, M1, n1).
2. Frozen files and code copy, as the report (md5s confirmed); selftest_gf reads RUN only and writes its scratch in G/tests.
3. Install gf/ first, then wpd.py by an atomic rename; md5s; selftest 34 of 34; gf_install prints 1e5294a6. Rollback:
   the same rename back from wpd.py.v1, then remove gf/.
4. Back up the 12 chunks and checksums (m2), list (12), move, check 32 .npz and 32 .sha256, 13 ledger lines. Rollback:
   R/scripts/rollback.sh RUN, or copy the backup back.
5. Policy A: the three seeds; the original checkpoints' md5s unchanged; the lines as in the fixed copy.
6. Resume as the report says.
7. Checks as the report says; failure path per n5.

After DONE.json, the order (R-WP-L4 §9 with WP-GF's two substitutions, R-WP-CPF2's and R-WP-AX's freezes):
(1) both workers exited at DONE.json; (2) the coupling addq with S/cplmod_p1A under 15288c29, repeated to 0 chunks,
cplcheck, verify; (3) optional finish; (4) the 042da6c7 install, atomically, with worker.sh's patch and l4/ as WP-L4
says; selftest 65 of 65; enable --l4 0 --cf --cf-phic fast; resume; (5) when the workers exit again, verify; (6) the ℱ
addq with S/cpfmod2gf_p1A (cpf2, c097ac5a), detached, repeated to 0 chunks, cpfcheck2, verify; (7) the ax addq with
S/axmod_p1A (f99b6236, WPAX_CPF=cpf2), repeated to 0, axcheck_fix then axcheck, verify; (8) the K₃ check of m4; (9)
finish.

Each frozen module under the two patched wpd.py:

| module | under 15288c29 | under 042da6c7 | needs |
|---|---|---|---|
| cplmod 2d86d7dd (S/cplmod_p1A) | accepts: no wpd pin; `_engine_check` covers code/ only; cplcheck 30b26e93 reads its own keys and ignores `gf_md5` | accepts (R-WP-AX ran it under 042da6c7 + gf on a pilot, cplcheck 0) | nothing; its README's "under v1 wpd.py 1477e3e6" becomes 15288c29 |
| cpfmod 58dc59e4 (S/cpfmod_p1A, fallback) | accepts: code/ and its PIN over sys.modules; gffix sits in gf/, not code/ | accepts | nothing |
| cpfmod2 fb70b41c (S/wpcpf2/cpfmod2_p1A) | refuses at import, before config.json is written: WPD_OK = {1477e3e6, c0bb1c5a} | refuses | one line: add 15288c29 and 042da6c7 to WPD_OK; R-WP-CPF2's c097ac5a does this and is frozen as S/cpfmod2gf_p1A |
| axmod 995444fe | accepts: no wpd or engine pin, only axmem 5c565352 (R-WP-AX tested both) | accepts | one line if cpf2 is run: add c097ac5a to `_accepted()['cpf']`; S/axmod_p1A/axmod.py f99b6236 does this |

## 9. Λ₄ and 𝒞_f under the fix

Both are touched, and both need the fix. Λ₄'s letters6 (82e9bb8c, l.266) and phic_fast (1871c3b7, l.563, 1480, 1648,
1671) take their jets through cells3.cell_jets_tmk_shared, prodbg's dispatcher and `bg.cell_jets`, the method gffix
replaces; 042da6c7's `cmd_l4` installs it and `cmd_cf` installs it and wraps phic's `gphi_cells` in Robust after
load_phic_fast's s2batch wrapper, reading kmax as the fourth positional argument, as `gphi_element_prod` passes it.

Small tests, one cell each:
- Λ₄: cell 784's jets at N = 6 through letters6's call (§4): with the original blend radii of 10⁹–10¹² and every field
  straddling 0, so the L4 record of that cell would refuse or be +∞; fixed, centres bit for bit and radii 10⁻⁵–10⁻⁴.
- 𝒞_f: cell 128 of (1,2)'s cover through cmd_cf's route (R/scripts/cf_small.py: phic_fast 1871c3b7 loaded as phic with
  s2batch 1, `gphi_cells(…, μ = 1·10⁻⁵, kmax 4, …, K 3, 'tm', nb 4)`). Original: refused, "TMK recip: range contains 0" at
  phic_fast.py:160 ← che.py:174 (96.1 CPU-s, 436 MB). Fixed (gffix plus Robust at depth 2, as cmd_cf installs them):
  bounded whole, no halving, Gmax per k 0.00221, 0.00749, 0.0116, 0.0174, 0.0255 (83.7 CPU-s, 895 MB).
So the report's §8 expectation that the CF elements would fail without the fix is now computed on one cell, and the
042da6c7 hooks are needed, as the plan has them.

## 10. The 152 blend-strip hot cells

They are not residue cells: the census flags no residue weight on any of them (all 152, not only a sample), and the
sample of 8 (cells 354, 1297, 208, 641, 286, 1086, 1011, 1080; k3 5.7·10⁴ to 4.2·10⁶) has 0 residue neighbours and 1 to
3 genuine ones each. All are in elements (1,1) and (1,2), k3 4.26·10⁴ to 1.85·10⁷. Cells 1080 and 1086 recompute bit for
bit under the fix (c00036 above), so the fix leaves them to refinement, as the report says.

## 11. (2,1)'s G^ρ ≥ 62.33

G^ρ_ij feeds only the per-element target radius ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) (eq:appc-target; P-RES2.md l.165–178; SCOPE-R.md row
C2). G0x.md l.565–580 records that it changes no constant or closing condition, so it is not in W. 𝒞_f reads the CF
records at the case μ (1·10⁻⁵ after mu_up), not G^ρ. A larger G^ρ only makes ϱ_ij smaller, which costs refinement work,
not soundness. 62.33 is set by b54 under either engine; policy does not change it (§7).

## 12. Costs, files and md5s

Every md5 in Appendix A and §7 that I checked is right: gffix 1e5294a6, gphi_gf f8d9d1b1, supersede 7498f6b1, make_patch
361b4e4d, selftest_gf 229a32e4, wpd_v1_gf 15288c29 (diff e05cb1fa), wpd_l4_gf 042da6c7 (diff 65ed7ed7), live wpd.py
1477e3e6, fix/code = P/code (every .py). The batch counts of §6 are right (155/101/159 under A, 161/153/161 under B). The
cost figures are estimates and runs under load; mine ran 15–35 % slower on the same code (n10). The total for A,
52,500–65,700 CPU-s, is about 15–18 h of one worker; with w1 free once L00 is written, cmd_next lets it take an element
too (worker 1 asks for letters first, then 𝒢^ρ), which shortens the wall time.

## Appendix. My jobs and files

«JOBS»
