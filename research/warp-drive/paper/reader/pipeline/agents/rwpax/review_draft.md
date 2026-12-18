# R-WP-AX: review of WP-AX (WPF's couplings at index ℵ, enclosed per cell for the jets pass's store)

Reader: R-WP-AX. Written ⟦TIME⟧ (date -u).

Paths: S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, B = S/wpax
(the builder's directory, read only), R = S/rwpax (this reader's directory), P = S/wpdp (the jets pass, read only).

**Inputs.**
- The report: notes/reports/WP-AX.md, md5 ea7b691cc910bfc06d53f8e0b5cc787c (679 lines; "l.N" below is a line of it), in
  the repository at 7b36a4d9.
- The brief: S/brief_rwpax.txt, and the coordinator's addition of 15:41 UTC on WP-CPF2's module (notes/reports/WP-CPF2.md
  at 3c165f17; frozen copy S/wpcpf2/cpfmod2_p1A, cpfmod2.py fb70b41cc9df79489f84a386790cdbc2).
- The text: chapters/87-ten-l5.md (134adfed): def:tl5-hfxi-terms (10052–10072), lem:tl5-hfxi-couplings (10074–10103)
  with eq:tl5-hfxi-recursion, lem:tl5-hf-recovery (4216), lem:tl5-hfaleph-level (11883), 𝔯₀ (4488), k₁ (4490, 5313,
  5645), 𝔨_rec (6412), 𝔯_♯ (6627), the ℵ recursion constant (6666, 8683).
- Everything under B: code/ (axmod.py 995444fe66510aab0f526104f014d42d, axmem.py 5c565352, axcheck.py 68140042,
  axself.py 5aef7eda, axfloat.py 42c53f8c, cmpax.py deafc97c, axval.py 732d9c92), val/, cmp/, wpfx/ (wpfrun.py 5b973392),
  mods/, pilot/, logs/, NOTES.md and the drivers. Every md5 the report's §10 states was checked and agrees.
- Also read: WPF.md and R-WPF.md (the stub and the provider), WP-Z.md and R-WP-Z.md (the margins and the pin step),
  WP-CPL.md and R-WP-CPL.md, WP-CPF.md and R-WP-CPF.md (its p1A settings, MMAX = 3, and block B of its order),
  WP-CPF2.md (cpfmod2's interior +∞), R-WP-L4.md (§9's order and the fixed wpd.py c0bb1c5a), S/cplmod_p1A,
  S/cpfmod_p1A, S/cpfmod2_p1A, P/wpd.py (1477e3e6) and p1A's config.json and chunks.log (read only, with cat).

Labels follow the report: PROVED, computed, FLOAT, estimated.

**What this reader did not do.** Nothing in the repository was edited or committed. Nothing ran on S/wpdp/runs/p1A or
wrote into S/wpdp or any other agent's directory, and its STOP file was not touched. No process this reader did not start
was signalled. Every job ran through R/job.sh, one at a time (autogroup 10, oom_score_adj 800, nice 19, one BLAS thread,
no bytecode, refused at 4,000 MB available or less, a timeout on every job). The jobs took about ⟦CPU⟧ CPU-s in all;
the largest VmHWM was ⟦HWM⟧ MB. R holds ⟦SIZE⟧ MB. The store tests ran on this reader's own fresh copies of
S/wpd/pilot/s2 and tB2 and S/rwpcpl/fixrun/pilot/s1x (in R/pilot), never on WP-AX's copies.

⟦VERDICT⟧
