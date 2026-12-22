import sys, re
fn = sys.argv[1]
t = open(fn).read()
def rep(old, new, count=1):
    global t
    n = t.count(old)
    if n != count:
        raise SystemExit('expected %d, found %d: %r' % (count, n, old[:80]))
    t = t.replace(old, new)

# header block: lines from "> **Fixed copy by R-WP-GF**" to "Code: no change."
i = t.index('> **Fixed copy by R-WP-GF**'); j = t.index('Code: no change.') + len('Code: no change.')
t = t[:i] + '''> **Fixed copy by R-WP-GF** (review S/reader/reviews/R-WP-GF.md). The report as committed (457a8929) with these changes
> only: §0 and §6 the cost of superseding the 8 further residue-bearing chunks (m4); §1.4 the sign of R² rests on the
> enclosures, not on FLOAT (m5); §4.3 which frozen modules accept the patched wpd.py (m1); §4.4 the move's crash window
> (m2) and the cold residue cells that stand (m4); §5 the count of negative controls (n2); §6 the cost comparison and
> b54's agreement (n3, n4); §7 the plan: a new step 0, the processes checked in step 1 (M1, n1), an atomic install (M1),
> step 4 with R-WP-GF's revised supersede.py, a backup and a rollback (m2, m3, m4), the failure path (n5), the order after
> DONE.json with the modules p1A now runs (m1) and a K₃ note (m4); §8 updated. Code: R-WP-GF's code_fix/gf/supersede.py
> (fea0d29d: `--all-residue`, and a move that copies, checks and records each chunk before it removes it) and
> code_fix/rollback.sh (51d0a502), in S/rwpgf/code_fix/.''' + t[j:]

rep('''residue-free batches are kept (policy B). The L00 chunks still to write (52 pending, plus the 12 superseded): about
44,000 CPU-s.''', '''residue-free batches are kept (policy B). The L00 chunks still to write (52 pending, plus the 12 superseded): about
44,000 CPU-s, and about 5,700 more for the 8 further residue-bearing chunks that §7 step 4 supersedes too (R-WP-GF).''')

rep('''Move the 12 written chunks whose
residue cells failed or came out hot to RUN/superseded_gf/.''', '''Move the 12 written chunks whose
residue cells failed or came out hot to RUN/superseded_gf/, and with them the 8 whose residue cells came out cold (§4.4).''')

rep('''§7 step 4 therefore copies
the 12 chunks aside first and checks the counts after the move.''', '''§7 step 4 therefore copies
the chunks aside first, checks the counts after the move, and uses R-WP-GF's revised move (below).''')

rep('''21,745 s: 25, 26, 28, 30, 32, 33, 34, 35, 37, 38, 40, 42 (computed).
''', '''21,745 s: 25, 26, 28, 30, 32, 33, 34, 35, 37, 38, 40, 42 (computed).

The residue cells that came out cold stand under this rule: 240 cells in chunks 24, 27, 29, 31, 36, 39, 41 and 43. They
are valid enclosures but not uniformly tight. Rewritten under the fix (R-WP-GF, computed), c00039's cells 1200–1207 fall
from k3 3,184.63 to 1,264.59 (ratios down to 0.397) and their ψν from 65.15 to 29.30, while c00036's 24 residue cells
move by at most 2.2·10⁻¹² relative. None of them can set K₃ (RIG-LIE2: K₃ ≥ L = 3,791.25 for this case, above 3,184.63),
and on the written chunks none exceeds the cold non-residue cells in k3^ψ(μ) (4.271 against 4.375). In k3^ψ(ν) four do:
c00039's 1200, 1201 and 1207 and c00027's 847 (65.15, 52.12, 50.93, 52.68) against 49.17 for the largest cold
non-residue cell written so far, so the sup that `verify` prints may be up to 1.325× loose unless a cell still to come
exceeds them. R-WP-GF's code_fix/gf/supersede.py (fea0d29d) adds `--all-residue`, under which every written chunk with a
residue cell and no `gf_md5` qualifies: 20 chunks, 616 cells, original CPU 27,493 s (computed). It also replaces the two
renames by a copy of both files, a check of the copy's sha256 against the store's record, the ledger row (flushed and
synced), and only then the removal from the store, checksum first: a crash leaves each original whole in superseded_gf/
or in the store (tested with a forced crash after the first removal). §7 step 4 uses it.
''')

rep('''L00 (estimated): 1,544 cells pending plus 360 superseded, at about 23 CPU-s per cell, is 44,000 CPU-s.''',
    '''L00 (estimated): 1,544 cells pending plus 360 superseded, at about 23 CPU-s per cell, is 44,000 CPU-s. With §7 step 4's
`--all-residue` the 256 cells of the 8 further chunks add about 5,700 CPU-s (their original 5,748; R-WP-GF's reruns of
c00036 and c00039 took 687 and 677 CPU-s).''')

rep('''     <(cd $P/code && find . -type f -name '*.py' | sort | xargs md5sum) && echo "code copy identical"
''', '''     <(cd $P/code && find . -type f -name '*.py' | sort | xargs md5sum) && echo "code copy identical"
C=$S/rwpgf/code_fix; md5sum $C/gf/supersede.py $C/rollback.sh $C/wpd.py $C/gf/gffix.py
#   fea0d29d65e5bb970b79904e50f96fa5  51d0a50287373e23e0178f76e6b4b660  1477e3e67e2d9cec31da0fd2adf4995b
#   1e5294a6cd539fb42718318bf71e1f88  (R-WP-GF's revised supersede.py runs in this tree: v1 wpd.py, code/ as P/code)
diff <(cd $C/code && find . -type f -name '*.py' | sort | xargs md5sum) \\
     <(cd $P/code && find . -type f -name '*.py' | sort | xargs md5sum) && echo "code_fix copy identical"
''')

i = t.index('**Step 4. Supersede the 12 chunks**'); j = t.index("or copy $B's 24 files back into store/L00.") + len("or copy $B's 24 files back into store/L00.")
t = t[:i] + '''**Step 4. Supersede the residue-bearing chunks** (supersede.py refuses while a worker lives or a listed chunk is
claimed). R-WP-GF's revised supersede.py with `--all-residue` moves the 12 chunks of §4.4 and the 8 whose residue cells
came out cold, and copies, checks and records each chunk before it removes it from the store. The 20 chunks (about
0.6 MB) are copied aside first as well:
```
F=$S/rwpgf/code_fix/gf/supersede.py
python3 $F $RUN | head -1                              # "... level 0: 12 written chunks qualify: [25, 26, 28, 30, 32, 33, 34, 35, 37, 38, 40, 42]"
python3 $F $RUN --all-residue | head -1                # "... level 0: 20 written chunks qualify: [24, 25, 26, ..., 42, 43]"
B=$S/p1A_supersede_backup; mkdir $B || exit 1
for c in $(seq 24 43); do f=$(printf 'c%05d.npz' $c); cp -p $RUN/store/L00/$f $RUN/store/L00/$f.sha256 $B/; done
(cd $B && for f in c*.npz; do test "$(sha256sum < $f | cut -d' ' -f1)" = "$(cut -d' ' -f1 $f.sha256)" || echo "BAD $f"; done; ls c*.npz | wc -l)   # 20, no BAD line
python3 $F $RUN --move --all-residue | tail -1         # "moved 20 chunks to .../superseded_gf/L00 (ledger ...); they are pending again"
ls $RUN/store/L00/*.npz | wc -l; ls $RUN/store/L00/*.sha256 | wc -l    # 24 and 24
wc -l < $RUN/superseded_gf/superseded.tsv              # 21 (header + 20)
```
If the move stops part-way it says why, and nothing is lost: each original is whole in superseded_gf/L00/ (with its
ledger row) or still in the store, and a bare .npz left in the store is pending and will be rewritten. Rerun the move
line. It refuses a chunk whose copy superseded_gf/ already holds while the store still holds it complete; compare the two
sha256 with the ledger and remove the store's pair by hand if they agree. To undo step 4 (before step 6 only, while no
worker has rewritten a chunk): `bash $S/rwpgf/code_fix/rollback.sh $RUN`, which refuses a claimed chunk or one the store
holds complete, checks each copy and its checksum against the ledger row, copies both back, and sets the ledger and the
copies aside together, so a later move starts clean; or copy $B's 40 files back into store/L00. Without the code fix:
the same backup of the 12, then `cd $G/fix/gf && python3 supersede.py $RUN --move` moves the 12, and c00027 and c00039
stand with letters that may loosen k3^ψ(ν) (§4.4).''' + t[j:]

rep('''counts `.sha256` files, so L00 falls from 44 to 32 at step 4 and then climbs.''',
    '''counts `.sha256` files, so L00 falls from 44 to 24 at step 4 (32 with the frozen selection) and then climbs.''')
rep('''about 21,700 CPU-s. `progress` reads''', '''about 27,500 CPU-s (21,700 with the frozen selection). `progress` reads''')
rep('''for the K₃ hand-off (see the K₃ check in 8 first).''', '''for the K₃ hand-off (item 8: nothing to check first).''')
rep('''8. The K₃ check (R-WP-GF m4): «K3CHECK»''', '''8. K₃ needs no check (R-WP-GF m4): RIG-LIE2 proves K₃ ≥ L = 3,791.25 for this case, above the k3 of every residue
   cell the original blend wrote (the largest 3,184.63), and after step 4's `--all-residue` no letters of the original
   blend on a residue cell remain, so k3^ψ(μ) and k3^ψ(ν) are free of them too. If step 4 used the frozen selection,
   read `verify`'s k3^ψ(ν) knowing that c00027's and c00039's letters may set it (§4.4).''')

i = t.index('## 8. What is left'); j = t.index('## Appendix A.')
t = t[:i] + '''## 8. What is left

- Λ₄ and 𝒞_f under the fix are tested by WP-L4's selftest (65 of 65, stand-ins) and, by R-WP-GF, on one cell each: cell
  784's jets at N = 6 through letters6's call (original radii 10⁹–10¹², every field straddling 0; fixed, centres bit for
  bit and radii 10⁻⁵–10⁻⁴), and cell 128 of (1,2)'s cover through `cmd_cf`'s route with phic_fast at μ = 1·10⁻⁵
  (refused without the fix, bounded with it, no halving). No full L4 record or CF slice was run in a scratch copy.
- The 152 blend-strip hot cells carry no residue weight (R-WP-GF's census, all 152); refinement handles them.
- (2,1)'s per-batch bounds (31.06 at b62 under the fix, 62.33 at b54 under either engine) exceed (1,1)'s element bound
  (10.5557) three- to sixfold, so (2,1)'s G^ρ will be at least 62.33. Valid; tightness unknown. It feeds only the
  element's target radius ϱ_ij, not W.
- Policy A (recommended) or B is the coordinator's choice; both are sound and give the same G^ρ.
- The agents whose scripts run $P/wpd.py and the readers (coupling, ℱ, ax) must be told of the changed wpd.py md5s and
  the `gf_md5` key.
- chunks.log double-counts the superseded chunks in status's totals.
- `Robust`'s split has never been needed on a real cell: the three failing batches complete under plain `gphi_cells`
  (R-WP-GF); it is proved, and tested only with a stand-in engine.
- Refinement cost is not estimated.

''' + t[j:]
open(fn, 'w').write(t)
print('ok')
