## 5. Files

All under scratchpad/scopel/ unless stated; nothing in the repository was written.
- **Program.** levelL.py (md5 4adf4f75), my copy of SCOPE-K's levelK.py (c0793d46, kept as levelK_c0793d46.py), generated
  by mkL_p13b.py (= mkL_4adf4f75.py) over it. Earlier states are kept as levelL_29b16ea2.py, levelL_0c9cb85a.py and
  levelL_3934132d.py, with their generators. Each switch is off by default, and then every number is levelK's (checked
  by _LDG against _KPK to every printed digit):
  - **P13 SL_DG** = μ,θ₁,θ₂,𝔰_♭,x: S_F term by term at that point of the rule (the rows of §1.1), the α_𝔄 rows at five
    points (the S_F peaks, 𝔰_\*'s, 𝔨_rec's and C₁'s suprema), and **P13b**, the parts of 𝔠^♮_N there. Diagnostic only.
  - **P14 SL_AAS**: every coupling row scaled (not used for a figure).
  - **P15 SL_SCH, SL_K1L2, SL_AAC**: Lemma A. SL_SCH=2 takes the same-level part with the counts m′ and the rest by
    Schur; SL_K1L2=1 takes k₁'s same-level part in l² over Z.
  - **P16 SL_KRS**: the recovery entry scaled (𝔨_rec in C_P at L4; the entries 𝔐^(1), 𝔐^(2) at L6, coupling included).
  - **P17 SL_NWF**: the n rule without the domination requirement.
  - G0U_SFS (levelK's own): S_F scaled in the closing.
- **Runner.** runL.sh and chainL.sh (runK/chainK with levelL); chainA.sh and chainE1.sh–chainE6.sh, chainE2b.sh and
  chainE2c.sh, written by mkchainE.py; runs.done logs every start, end and stop.
- **Readers.** anaL.py (a record: the rule's best, P13, the α rows), prL.py (figures and gains against a base), prS.py
  (the deduced prices of §2.1 by interpolation in log₁₀(S_F + S_M) through K, _LCT, _LF5 and _LF0), dumpn18.py (the
  recovery factors at the supremum).
- **Records.** levelV_s{1,2}_{4,6}_{-2.0,-1.1}_vq_dDK_L*.json, with logs j_s*_N*_*_vq_dDK_L*.log:
  - L4 D_A: _LDG (K with P13), _LF5 (S_F × 0.5), _LF0 (S_F → 0), _LK0 (recovery entry → 0), _LNW (w 0.76), _LNW6 (w
    0.6), _LNF5 (w 0.5 without domination, s1), _LLA (Lemma A, with P13b), _LCT (S_F × 0.641 / × 0.357), _LLAc (_LCT
    with Lemma A);
  - L4 D\*: _LKJ (the base), _LLA, _LK0;
  - L6: _LLA at all four cases, _LK0 at s1 D_A.
  - Bases copied from scopek/: k/ (_KPK, _KNC, _KNS, _KJ1, _ZSY, _ZC) and p25/.
- **Notes.** NOTES.md, the running log of this scope, with every stop and requeue.
