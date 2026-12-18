# PRESERVE notes

Brief: S/brief_preserve.txt. Staging tree: S/preserve/stage/pipeline/ (to be copied to
research/warp-drive/paper/reader/pipeline/). Started 2026-12-13 04:43 UTC (date -u).

## Progress
- 04:43 read brief; STATUS.md Running/The runs; DECISIONS.md; S-DN-DOUBLE-NULL.md section 4.
- 04:4x read WP-D s7/s9, WP-GF (App. A, s7 plan), WP-L4/R-WP-L4, cplmod/cpf2/cpf/axmod READMEs, prov_p1A README,
  WPH/WPF files tables, PROD-PREP run_s1A layout, bsolv HANDOFF (s1C_r = solver/ at 9d0b8ae8, unchanged to HEAD).

## Versions in force (read from disk and reports)
- wpd: S/wpdp/wpd.py 15288c29 (WP-GF patch/wpd_v1_gf.py, installed 2026-12-12 18:28); wpd.py.v1 = 1477e3e6 =
  S/rwpd/code_fix/wpd.py (S-DN A8 names 1477e3e6: superseded on p1A by 15288c29). run/wpd_run.sh 5ddaf2fa,
  run/worker.sh dfb8bd63, gf/gffix.py 1e5294a6, gf/gphi_gf.py f8d9d1b1. code/ = WP-GF orig_md5.txt list.
- after DONE.json: wpd.py 042da6c7 (S/wpgf/patch/wpd_l4_gf.py), run/worker.sh bf878311 (wpl4 worker.sh.diff),
  l4/letters6.py 82e9bb8c, l4/phic_fast.py 1871c3b7 (= S/rphif/code_fix/phic.py).
- cplmod 2d86d7dd S/cplmod_p1A; cpf2 c097ac5a S/cpfmod2gf_p1A (fallback cpfmod 58dc59e4 S/cpfmod_p1A);
  axmod f99b6236 S/axmod_p1A; prov S/prov_p1A (storeprov 81e6e73f etc.).
- g0 npz (078cdcab, 793bdecf) + g0 jets.py/sources.py tracked at notes/parked/dn/ same md5: not staged.

## Staging layout plan
wpd/ (S/wpdp minus runs/, npz), gf/wpgf/ + gf/rwpgf_code_fix/, l4/wpl4_patch/ + l4/rwpl4_code_fix/, cplmod/, cpf2/,
cpf/, axmod/, prov/ (minus test/ p1Acopy/ pilot/ npz), wpf/wpf + wpf/rwpf_code_fix, wpp/..., wpe/..., wpek/, wph/wph +
wph/rwph_code_fix, prodbg/rphig_code_fix, prod-cfg/ (S/prodprep subset), ref-cfg/ (S/bsolv subset).
Script: S/preserve/stage.sh (file lists in S/preserve/lists/).
- 04:52 staged with stage.py: 1712 files, 19,421,298 bytes, every md5 = source (manifest.tsv; excluded.tsv lists
  what was left out and why). Next: verify each component's own md5 list, write README.md and MD5SUMS.
- 04:53-04:56 added small records so own lists verify (wpek ev/runs*.done, wpp ev/memguard*.max, wpp.py.pre-rwpp,
  wpe rep/files*.tab, prod-cfg check_00 *.sha256.v1). Own-list checks: wpd vs orig_md5.txt 14/14; rwpgf code_fix.md5
  5/5; WP-GF App. A 7/7; axmod 7/7; prov 217/217; cpf2 72/74 and cpf 66/68 (2 npz each, tracked notes/parked/dn);
  cplmod PIN 19/21 (same 2 npz); wpek 143/197 (54 npz); WPF s7 68/68 non-npz (builder), R-WPF 4 fixed files match;
  WPP s7 71/73 (wpp.py now 616559af = R-WPP fix, report's f00184d0 = wpp.py.pre-rwpp; NOTES.md edited later);
  WPE s9 84/84; WPH s7 34/36 (validate.py 82199198 R-WPH fix + its rerun output); l4 MD5SUMS 10/11 by md5 (0f8a467e
  WP-L4's own patched wpd.py superseded, not staged).
- External deps not staged: S/comb27 (encl_s*.npz, records; COMB27 evaluator), S/g0* (G0 runs), S/irule/qdref/line15.npz
  (production REFLINE), S/rig4l2 k3n npz (cost model). Many scripts carry absolute S/ paths: restore to S/<source>.
- Next: README.md, MD5SUMS, hand back.
- 05:00 README.md finished (lines <= 120). MD5SUMS written over 1,726 files (1,725 staged + README.md), md5sum -c all
  OK; MD5SUMS md5 ed1e66e1edfbb9fda357f18fdbed921b. Tree: 1,727 files, 19,588,042 bytes; no file over 1 MB, no .npz,
  nothing under runs/, no __pycache__, no symlinks. Next: hand back (done when this line is followed by nothing).
