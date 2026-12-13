# WP-PROV2: R-WP-PROV's run-plan gaps closed in a new copy of the provider

Work ran from 22:46Z on 2026-12-12 to 05:17Z on 2026-12-13 (UTC), when this report was assembled.

**Ground rules held.**
- No repository file was edited and nothing was committed. I read branch ccr-af9edcf6-9a60sz at 932f31a2.
- I wrote only under `S/wpprov2/`, plus this report. A running log is in `S/wpprov2/NOTES.md`.
- S = `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.
- Nothing ran against `S/wpdp/runs/p1A`: no claim taken, no STOP touched, nothing written under `S/wpdp/`. From p1A I
  listed files and copied, into `S/wpprov2/p1Asnap`, its config, `chunks.log`, level-0 plan, 45 complete level-0
  chunks, gphi record of element (1,1), and `superseded_gf/` (the tsv and the 20 copies). Each chunk was checked: the
  `.npz`'s sha256 equals its `.sha256`.
- `S/prov_p1A` was not edited. Its `code.md5` still checks 217 of 217.
- Every compute job ran alone, at nice 19 with one thread, after `free -m` showed more than 4,000 MB available. The
  largest VmHWM was 888 MB, W-L2 through the provider, under the 2.5 GB limit.
- Reads and refusals of a few CPU-s ran beside the one compute job: prechecks, short selftests and G's refusal while
  the pilot's job ran, and later the comparison tools and the sidecar test (under 1 CPU-s each) while G and the point
  job ran.
- `S/wpprov2` is 25 MB at the end (the 229 MB build cache of item 6 was deleted after its run, its sha256 kept), under the 300 MB limit.
- No process of anyone else's was signalled. I stopped one process of my own: W-L2's run through the provider (§6).

**Labels.**
- PROVED: with its inputs named.
- computed: a run's output, exact or as printed.
- FLOAT: a floating-point figure without an enclosure.
- estimated: an extrapolation.

## Summary

- **Step 2c (m4, m5).** F, W-L2's final W and G read one exact s1 from a file (`prov/s1file.py`, schema
  `WPPROV-S1/1`: the value as p/q and a binary64, its `.sha256`, its id, and the digest of the H run it comes from).
  Each prints the exact s1 it used and records it.
  - At the s1 each consumer takes now, the figures reproduce bit for bit: F on the stub (11.928497971430534), F on the
    p1A copy (12.321921895471224), and W-L2 on the stub through its deep query (query 11.435774124039838, deep 11.406814498097589, with every
    leaf of its REF steps, points and nodes). W-L2's final covq figure (11.402180695328438) is not yet reproduced: an
    outside memory-cgroup OOM killed the run inside that query, and a rerun did not fit here (§2).
  - G on the p1A copy, hybrid: SF_o 15.69463915381859 and SF_i 15.335546470780345, bit for bit, with all 644 numeric
    leaves of WP-PROV's G output, the provider's account among them. G on the stub was not run (about 640 CPU-s).
  - At another s1 (a real H run, 2.30939 × 10⁻⁸), F's W moves by −0.00131 decades and is labelled NOT equal to the
    dump. G refuses (exit 3), because SLAB-G's dump is at the old s1.
  - Step 5 now hashes F's W file and step 6's G output exists.
- **m3.** hbind and h_conv bind F's and G's output files by digest, rc and sha256, require `--input` and `--s1-used`,
  and bind eps_sharp to ε̄ only under policy delta = eps_bar. Selftests: h_conv 14/14, hbind 37/37.
- **m6, m2.** `prov/precheck.py` (15/15) checks DONE.json's complete flag and refine.log's last line before step 1.
  drun writes only to `out/pass_k/` and never overwrites (8/8). Every plan step has an undo.
- **m9.** Chunk engine records are bound. On the p1A copy, c00000–c00023 are v1 (1477e3e6), all residue-free and
  unsuperseded, so they are accepted; c00024–c00044 are gf. No chunk is refused. Damaged copies are refused (provider
  selftest 90/90).
- **m11.** W-L2's ad_wpf through the provider, on the p1A copy in hybrid mode, at `s1_dump.json`: query 11.730099,
  REF step 5 11.714308, deep 11.688213 (all FLOAT). F's W through the provider is 12.321921895471224. W-L2's deep figure
  stands 0.634 decades below F's, against 0.522 on the stub. The final covq query was not reached: at the 7 CPU-s a
  minute a nice-19 job got, it could not finish inside the job's limit, so I stopped my run inside it (§6).
- **n2, n3, n4.** The empty-`.sha256` fix holds. A parent with a +∞ letter can be named. set_id ignores paths.
- **Contraction tool** (`prov/contract.py`). Read only. It gives quantiles of child/parent (stored and raw) for Λ₁–Λ₃, Λ^R_0–Λ^R_3 and every
  cpl and cpf2 column, and child/point and parent/point against the engine's float path at the child's centre. It was
  tested on a real level 1, R-WP-D's s1 store, which wpd itself refined and computed: 6/6 with one point (226 CPU-s).
  Median child/parent there runs from 0.36 (Λ₃) to 0.79 (Λ^R_1). The cpl and cpf2 columns are tested on synthetic
  sidecars (6/6), because no store here has a computed level 1 with sidecars.
- **refine-named** (`prov/refine_named.py`; wpd.py unchanged at 042da6c7). Selftest 21/21. Run live on the pilot: it wrote level 1 through `wpd.write_level` and set DONE.json aside, and
  wpd's own `next` hands that level out. The pilot's pass 0 had run end to end with the frozen post-passes. The level-1
  chunks (about 2,100 CPU-s), their post-passes, the tiling check on the refined pilot and the contraction there were not
  run (§9, §12).

## 1. Item 1: the copy

`cp -a S/prov_p1A S/wpprov2/prov_p1A2` at 22:46:48Z on 2026-12-12; its `code.md5` checked 217 of 217 before any
change. The five scripts that named `S/wpprov` (`job.sh`, `drun.sh`, `grun.sh`, `eref.sh`, `cons/wph/hdemo.sh`) were
pointed at the copy by `sed`, so `job.sh` is 2d08820d where R-WP-PROV's fixed one is 4d33b1e3 (the path is the only
difference). Every later change is listed in §11 with the original's md5; an original changed here is kept beside it
as `FILE.<md5[:8]>`, and an original not kept here (`storeprov.py`, `selftest.py`, `README.txt`) is in `S/prov_p1A`.
`code.md5` is regenerated over the copy (§11).
