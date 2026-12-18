## 5. Files

All under scratchpad/scopek/ (full path /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopek/).
- **Programs.**
  - `levelJ_f8fc0999.py` (and `levelJ.py`, the same bytes): the writer's program, copied from pgrd25/, untouched.
  - `mkK.py` (md5 4bb8ce9f; its earlier versions `mkK_6dfc849d.py`, `mkK_ed96fa7d.py`): writes `levelK.py` from
    `levelJ_f8fc0999.py` by asserted replacements P1–P12:
    - P1 SK_JNT, the joint 𝔨_dir;
    - P2 SK_ULO, the lower end of υ at N ≥ 6;
    - P3 SK_X1, the remainders of 𝔛₁ (1: 𝔨₀^j in place of 𝔨₂^j; 2: the pointwise (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2));
    - P4 SK_YP, the products;
    - P5 SK_YT, the 𝔜′ test in the text's forms;
    - P6 the joint ratio at the suprema;
    - P7 SK_THC, θ per transfer;
    - P8 a fuller print;
    - P9 and P10, diagnostics at x = 0.05 (what is left in 𝔛₁𝔜₁; the 𝔜 half's certificate);
    - P11 SK_NOCL, diagnostic only: the closing dropped, the ceiling of any lever on S_F and S_M together;
    - P12 SK_NOSM, diagnostic only: the S_M family dropped (S_tot = S_F, 𝔯_M = 𝔯_M⁰ = ε_M = 0), S_F kept, the ceiling of
      any lever on S_M.

    Every SK switch is off by default, and with all of them off levelK.py is levelJ.py (§2.6). Line numbers of
    levelK.py in this report are of bc0651f4, the version before P12; the final version, c0793d46, adds P12's three lines (6, 2331, 2332), so its lines are one later from line 6 and three later from 2330; those of levelJ.py are S-RIG's.
  - `levelK.py` (md5 c0793d46), with copies of each version a run used: `levelK_f429af9a.py`, `_25e8c952`, `_52c57d10`,
    `_6da656ac`, `_bd73ecb2`, `_84e4181f`, `_bc0651f4`, `_c0793d46`. `runs.done` names the version of every run.
  - `runK.sh`, `chainK.sh` (`[JT=secs] chainK.sh WAITPID|none "SUF|ENV|S N U MU|PRE" ...`), `prK.py` (`python3 prK.py
    SUF`: the figure, its gain on the writer's record, what binds, the entries of 𝔰_\*, the SK record), `leafcmp.py`
    (record against record, every number), `chkjoint.py` (the joint constant against brute force).
- **Records** (levelV_s{S}_{N}_{U}_vq_dDK{SUF}.json, logs j_s{S}_N{N}_{U}_vq_dDK{SUF}.log):
  - _ZSY, _ZC: the base checks;
  - _KJ1: J at L4 s1 D_A, L6 s1 D_A[[KJ1D]];
  - _KYB: P[[KYB2]];
  - _KX2: X[[KX22]];
  - _KTH: Θ;
  - _KPK: K[[KPK2]];
  - _KUL: U[[KUL]];
  - [[KYT]][[KDD]]
  - the logs _KD: the joint ratio over the lattice at s2 D_A and both D\*;
  - _KR0: the level-four record of a restricted-grid check that failed (NOTES.md, 07:56), used nowhere; the level-six
    run was stopped before it wrote one (its log is empty).
- **The writer's records**, copied: `p25/` (round 25's _ZSY, _ZSC, _ZC and their logs); `base/` (round 24's _w5s).
- **Notes**: `NOTES.md`, with every run, PID and finding in order. Drafts of this report: `draft_*.md` and `fills.json`, joined by
  `assemble.py` and reflowed by `reflow.py` (which asserts the words unchanged); `edit_ceil.py` made the last rewrite.
