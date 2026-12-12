# COMB27: Appendix C's level-four targets with rounds 26–27 and DZ-FIX2's proved inputs together

S = the scratchpad. All work is in S/comb27/. No repository file was edited and nothing was committed. S/pgrd27/,
S/dzfix/ and S/scopel/ were only read; S/bsolv/, S/prodprep/ and S/rig4l2/ were not touched. Nothing under method/,
drive/, extracted/ or recovered/ was read. No Workflow tool and no subagents. The notes are in S/comb27/NOTES.md.
`python3 S/comb27/tab27.py` prints every level-four figure below from the records, `python3 S/comb27/tab27.py 6` the
level-six ones, `python3 S/comb27/add27.py` the 2 × 2 at the optimum and `python3 S/comb27/why27.py` the leaves of §2.

Labels: **(computed)** means read from a run record or computed from records. **(deduced)** means argued from the
records, the code or the reports cited.

## 0. Result

- **Every present pin holds, with room.** Level four, every lever of rounds 26 and 27 on and DZ-FIX2's per-point
  proved inputs (DZ_PATCH=dz1pt,ztpt,dz2,zfr), each case at round 26/27's μ with the rest of the optimum re-chosen
  (computed):

  | case | present pin ϱ_t / f | new ρ/10 / f/10 | new, rounded down |
  |---|---|---|---|
  | (1, D_A) | −20.79 / −21.17 | −20.46780 / −20.61750 | **−20.47 / −20.62** |
  | (2, D_A) | −20.14 / −20.18 | −19.40808 / −19.52882 | **−19.41 / −19.53** |
  | (1, D*) | −27.87 / −28.04 | −27.52847 / −27.69710 | **−27.53 / −27.70** |
  | (2, D*) | −24.88 / −24.92 | −24.69048 / −24.69334 | **−24.70 / −24.70** |

  All four are in ZSC (SH_YCON off). ZSY gives the same figures to every printed digit in three cases and is
  1.5 × 10⁻⁴ decade worse in (1, D_A), so ZSC is the better configuration throughout (computed). Round 24's (2, D*)
  pair, −24.75 / −24.96, is also below the new (2, D*) figures (computed; that pair belongs to round 24's own
  evaluation, which was not re-run here, see §1).
- **The movement against the pins' records** is f +0.54 / +0.64 / +0.34 / +0.22 and ρ +0.32 / +0.73 / +0.34 / +0.19
  decades (computed, §2).
- **The two pieces of work add.** In the 2 × 2 (patch off/on × levers off/on, every cell re-optimised) the interaction
  in f is +0.023, −0.024, +0.0015 and +0.0035 decades, against gains of +0.22 to +0.64 (computed, §2).
  - In D*, f follows the recovery entry 𝔨_rec of 𝔰_*. The patch lowers it by 0.30 / 0.20 decades and Lemma A by
    0.03 / 0.02; the count and round 26's switches lower only S_F, which does not bind there (computed, §2).
  - In D_A, the closing binds and f follows log(S_F + S_M). The patch lowers both S_F and S_M, the levers mainly S_F.
    At one (θ, θ₂, s_b, split) the interaction is −0.004 at seed 1, whose +0.023 at the optimum comes from re-choosing
    θ₂, and −0.026 at seed 2, an overlap in S_F (computed, §2).
- **What binds** (computed, §3): in D_A the closing, with 𝔰_* 0.011 / 0.009 decade away (through 𝔨_rec); in D*
  𝔰_* through 𝔨_rec, with the closing 0.716 / 1.000 away. f is the stricter target in all four, ρ above it by 0.150 /
  0.121 / 0.169 / 0.003.
- **Both checks pass** (computed, §5): the patched levelM with DZ_PATCH empty reproduces round 27's _MA record at
  (1, D_A) in every one of 5,704 common leaves; with every round-26/27 switch off it reproduces DZ-FIX2's ZSC_PT record
  (f/10 −20.75729), rule identical.
- **Level six**, for the record (computed, §4): f/10 −26.79381 / −25.02685 / −36.13855 / −31.61087, ρ/10 −25.78890 /
  −24.43105 / −31.05282 / −28.56834; 𝔰_* binds through 𝔐^(2) in all four.

## 1. The new targets

Level four, every lever on and the patch (DZ_PATCH=dz1pt,ztpt,dz2,zfr), at round 26/27's μ, the rest of the optimum
re-chosen by the evaluation's rule on the full grids. A target holds if the new bound/10 is not stricter than the
printed one. All figures computed.

| case | present pin ϱ_t / f | pins' record ρ/10 / f/10 | new ρ/10 / f/10, ZSC (_XSC) | ZSY (_XSY) | movement ρ / f | new, rounded down | target |
|---|---|---|---|---|---|---|---|
| (1, D_A) | −20.79 / −21.17 | −20.78804 / −21.16075 | −20.46780 / −20.61750 | −20.46795 / −20.61765 | +0.32024 / +0.54325 | −20.47 / −20.62 | holds |
| (2, D_A) | −20.14 / −20.18 | −20.13792 / −20.17133 | −19.40808 / −19.52882 | identical | +0.72984 / +0.64251 | −19.41 / −19.53 | holds |
| (1, D*) | −27.87 / −28.04 | −27.86434 / −28.03298 | −27.52847 / −27.69710 | identical | +0.33588 | −27.53 / −27.70 | holds |
| (2, D*), the rule's optimum | −24.88 / −24.92 | −24.87698 / −24.91580 | −24.69048 / −24.69334 | identical | +0.18650 / +0.22246 | −24.70 / −24.70 | holds |
| (2, D*), at the pins' choice | (same) | (same) | −24.65616 / −24.69498 | identical | +0.22082 | −24.66 / −24.70 | holds |
| round 24's (2, D*) pair | −24.75 / −24.96 | −24.74040 / −24.95153 | not re-run | | | | the new (2, D*) figures lie above it |

Notes on the rows:
- **The pins' records** are S/pgrd25/levelV_s{1,2}_4_-2.0_vq_dDK_ZSC.json (D_A) and
  S/scopeh/levelV_s{1,2}_4_-1.1_vq_dDK_ZS.json (D*).
- **(2, D*).** The rule takes θ = 0.875 (split 0.9, x 0.45), as round 27, DZ-FIX and DZ-FIX2 did. Its record's row at
  θ = 0.8125 carries the pins' own choice (θ₂ 0.03, s_b 10⁻⁴, split 0.95, x 0.8) and gives ρ 0.034 higher for f 0.0016
  lower: −24.66 / −24.70 rounded down, at least as good in both figures. Either row may be pinned (computed).
- **Round 24's pair** belongs to round 24's own evaluation (levelJ, no SH switches, four μ values), which DZ-FIX ran
  and this round did not. The new (2, D*) figures lie above both of its numbers, but that compares figures of two
  evaluations; it is not a re-run of round 24's (deduced).
- **ZSY.** In (2, D_A) the ZSY record differs from the ZSC one only in two environment leaves. In D* the figures and
  the choice are the same, and SH_YCON moves only leaves that do not bind (the closing gap by at most 1.5 × 10⁻⁴, S_M by
  at most 4.4 × 10⁻⁴, the second ρ route). In (1, D_A) the choice is the same and both figures are 1.5 × 10⁻⁴ lower
  (computed).

**The choice behind each figure** (computed; the same in ZSC and ZSY; c_r = 1, the rule's key 1|-):

| case | θ | ϑ₁ | θ₂ | r | s_b | μ | split | x | 𝔰₁ | η |
|---|---|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 0.6875 | 0.005613 | 0.03 | 0.001 | 3 × 10⁻⁴ | 10⁻⁵ | 0.99 | 0.2 | 1.164 × 10⁻⁴ | 0.969 |
| (2, D_A) | 0.75 | 0.001871 | 0.01 | 0.001 | 10⁻⁴ | 3 × 10⁻⁵ | 0.99 | 0.25 | 4.872 × 10⁻⁵ | 0.989 |
| (1, D*) | 0.75 | 0.004297 | 0.1 | 0.001 | 10⁻³ | 10⁻⁶ | 0.95 | 0.65 | 1.736 × 10⁻⁴ | 0.899 |
| (2, D*) | 0.875 | 0.001289 | 0.03 | 0.001 | 10⁻⁴ | 3 × 10⁻⁶ | 0.9 | 0.45 | 5.012 × 10⁻⁵ | 0.969 |

- **Against round 27's _MA:** the choice is the same in three cases; in (2, D_A) x moves 0.3 → 0.25 (𝔰₁ 5.85 → 4.87 ×
  10⁻⁵). Against the pins: (1, D_A) θ₂ 0.01 → 0.03, s_b 10⁻⁴ → 3 × 10⁻⁴, x 0.14 → 0.2; (2, D_A) θ 0.8125 → 0.75, θ₂
  0.003 → 0.01, x 0.06 → 0.25; (1, D*) unchanged; (2, D*) θ 0.8125 → 0.875, split 0.95 → 0.9, x 0.8 → 0.45 (computed).
- **The ρ route** is route 0 in all four (computed).
- **Every switch**, ZSC: SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 (round 25's level-four set, SH_YCON off),
  SK_YT=1 SK_YP=1 SK_X1=2 SK_JNT=1 (round 26), P27_S4=1 P27_S2=1 (round 27's count), SL_SCH=2 SL_K1L2=1 (Lemma A),
  DZ_PATCH=dz1pt,ztpt,dz2,zfr. ZSY adds SH_YCON=1. Every run also carries runC.sh's fixed settings and variant q_dDK
  (§6), unchanged from round 27.

## 2. Movement, and whether the gains add

**Against the pins, DZ-FIX2 alone and round 27 alone** (decades; ρ / f; ZSC; computed):

| case | against the pins' record | against the printed pin | against DZ-FIX2 alone | against round 27 alone (_MA) |
|---|---|---|---|---|
| (1, D_A) | +0.32024 / +0.54325 | +0.32220 / +0.55250 | −0.08322 / +0.13979 (PT); −0.08238 / +0.13979 (_PSC) | +0.42637 |
| (2, D_A) | +0.72984 / +0.64251 | +0.73192 / +0.65118 | +0.50723 / +0.41989 (PT); +0.50223 / +0.41489 (_PSC) | +0.31242 / +0.20328 |
| (1, D*) | +0.33588 | +0.34153 / +0.34290 | +0.03336 (PTG) | +0.30404 |
| (2, D*) | +0.18650 / +0.22246 | +0.18952 / +0.22666 | +0.01941 (PTG, re-optimised); +0.01856 at the pins' choice | +0.20655 |

- **DZ-FIX2 alone** is its reported figure: PT (dz1pt, ztpt, dz2, zfrmax) in D_A (S/dzfix/…_ZSC_PT.json), PTG
  (… zfr) in D* (…_ZSC_PTG.json, equal to PT there). DZ-FIX2 ran no PTG in D_A, so _PSC here is the patch alone with
  exactly the patch of this round: (1, D_A) −20.38542 / −20.75729 (f equal to PT's; s_b re-chosen 10⁻⁴ → 3 × 10⁻⁴),
  (2, D_A) −19.91031 / −19.94371 (pure Gram adds +0.005 in f at μ = 3 × 10⁻⁵ and nothing at 10⁻⁵, as DZ-FIX2 found
  on P).
- **Round 27 alone** is its _MA record (ZSY). The levers alone in ZSC (_LSC) equal it: to every printed digit in three
  cases and to 7 × 10⁻⁵ in (1, D_A).
- **Why ρ falls against DZ-FIX2 alone in (1, D_A).** At one choice ρ and f move together: in every pair of records
  compared here at the same choice, the two movements agree to every printed digit. So ρ − f is a property of the
  choice. The levers move the choice to θ₂ 0.03, x 0.2 (𝔰₁ 7.5 × 10⁻⁵ → 1.16 × 10⁻⁴), which raises the ρ route's 𝔰₁
  term (log₁₀ c_r·c_v 1.380 → 1.602) and narrows ρ − f from 0.372 (_PSC) to 0.150. The rule maximises min(f, ρ) = f, so
  it takes that choice: f gains 0.140 and ρ gives up 0.083 (computed).

**The 2 × 2.** Gains against the base (the pins' record in ZSC, round 25's ZSY record in ZSY), each cell re-optimised;
interaction = both − patch − levers (0: the gains add; < 0: they overlap; > 0: they reinforce). All computed
(add27.py).

| case | config | f: patch / levers / both / interaction | ρ: patch / levers / both / interaction |
|---|---|---|---|
| (1, D_A) | ZSC | +0.40346 / +0.11695 / +0.54325 / **+0.02284** | +0.40262 / −0.10606 / +0.32024 / +0.02367 |
| (1, D_A) | ZSY | +0.39209 / +0.25278 / +0.67900 / +0.03413 | +0.39209 / +0.39389 / +0.82011 / +0.03413 |
| (2, D_A) | ZSC | +0.22761 / +0.43923 / +0.64251 / **−0.02433** | +0.22761 / +0.41742 / +0.72984 / +0.08481 |
| (2, D_A) | ZSY | +0.18883 / +0.57289 / +0.77616 / +0.01445 | +0.27777 / +0.33602 / +0.64844 / +0.03465 |
| (1, D*) | ZSC and ZSY | +0.30252 / +0.03184 / +0.33588 / **+0.00152** | the same |
| (2, D*) | ZSC and ZSY | +0.20305 / +0.01591 / +0.22246 / **+0.00350** | +0.16709 / −0.02006 / +0.18650 / +0.03946 |

**So the gains add**, to within 0.025 decades in f against gains of 0.22 to 0.64 (computed). In D* the ZSY cells equal
the ZSC ones (the patch alone in ZSY, _PSY, equals DZ-FIX2's PTG to every printed digit). In D_A they differ only
because ZSY's base, round 25's ZSY optimum, is lower; the combined figure is the same (§1).

**Why, from the leaves** (`why27.py`, computed unless marked):
- **D*: 𝔰_* binds through 𝔨_rec, and the two pieces act on 𝔨_rec separately.**
  - At a fixed choice f moves exactly as −log₁₀ 𝔨_rec: at every θ row where all four cells share one choice (seven
    rows in each seed) the two movements agree to every printed digit.
  - (1, D*), at the optimum (one choice in all four cells): 𝔨_rec 20.411 → 20.108 with the patch, → 20.379 with the
    levers, → 20.075 with both. The interaction is +0.0015, and +0.0015 to +0.0017 over the seven θ rows.
  - (2, D*), at θ = 0.875 (one choice): 16.478 → 16.275 / 16.462 / 16.256; interaction +0.0032, and +0.0029 to
    +0.0034 over the seven rows.
  - The patch lowers 𝔨_rec through its per-point inputs; of the levers only Lemma A reaches it (P-GRD27: the D* gain is
    Lemma A's alone), through C₁ (20.114 → 20.093 alone, 19.813 → 19.792 with the patch: −0.021 both times). Two
    corrections to different factors add in the logarithm (deduced). The small positive residue says the part of
    𝔨_rec that Lemma A lowers is a slightly larger share after the patch (deduced).
  - The count and round 26's switches lower S_F by 0.54 / 0.70 decades in D*, but S_F does not bind there: the closing
    moves from 0.178 / 0.298 to 0.716 / 1.000 decades away.
- **D_A: the closing binds, and f follows log₁₀(S_F + S_M).**
  - At the optima the f gains equal the gains in −log₁₀(S_F + S_M) up to a small residue that goes with the choice:
    at (1, D_A) 0.003 for the patch, 0.016 for the levers and 0.016 for both; at (2, D_A) 0, 0.005 and 0.005. At one
    (θ, θ₂, s_b, split), below, the residue is 0.
  - So f's interaction is the log-sum's, +0.020 / −0.024 at seed 1 / seed 2 (plus the patch's 0.003 at seed 1), and
    it sits in S_F: +0.047 / −0.036, while S_M adds (−0.002 / −0.004).
  - After the patch S_F and S_M are level: 13.633 / 13.643 at seed 1 and 12.569 / 12.575 at seed 2 (log₁₀). So a cut
    in S_F alone is now worth about half its size in log(S_F + S_M) (deduced: d log(a + b) = a/(a + b) d log a).
  - The levers re-choose θ₂ and x (§1); the patch alone does not. So the D_A interaction mixes the change of choice
    with the change of S_F at one choice. At (1, D_A)'s θ = 1 row, the one row of the records where all four cells
    share a choice (𝔰_* binds there), the interaction is +0.0016 in f, +0.006 in S_F and −0.005 in log(S_F + S_M).
  - **At one (θ, θ₂, s_b, split)**, the combined optimum's, with 𝔰₁ and x re-chosen in each cell (base _BF and patch
    alone _PF from chainR.sh's restricted grids; levers alone _LSC and both _XSC, whose optima carry the same θ, θ₂,
    s_b and split), f moves exactly as −log₁₀(S_F + S_M) in all four cells (computed, why27f.py):

    | case | f: patch / levers / both / interaction | S_F interaction | S_M interaction | x: base / patch / levers /
    both | |---|---|---|---|---| | (1, D_A) | +0.43048 / +0.19189 / +0.61819 / **−0.00418** | +0.008 | −0.005 | 0.12 /
    0.14 / 0.2 / 0.2 | | (2, D_A) | +0.22944 / +0.45011 / +0.65339 / **−0.02616** | −0.038 | −0.006 | 0.09 / 0.09 / 0.3
    / 0.25 |

  - **Seed 1: the gains add at one choice** (−0.004). The +0.023 at the optima belongs to the choice: re-choosing θ₂
    (0.03 → 0.01, with s_b and x) is worth 0.075 to the base and only 0.048 to the patch alone (computed).
  - **Seed 2: an overlap of −0.026 remains**, all in S_F. On top of the levers the patch lowers S_F by 0.209 decade;
    alone, by 0.247. A plausible reading is that both act on the same part of S_F: the count's kinds 𝔠^(v) and 𝔠^(𝔷)
    carry 𝔨_B = max(𝔷, 𝔤₁) (P-GRD27 §4), which the patch's 𝔷 and DZ1 enter (deduced; not separated further). 𝔰₁ and
    x still differ between the cells (the levers admit x 0.3 where the base takes 0.09).

## 3. What binds, and the runner-up

All computed; margins in decades. ϱ is the margin of ρ above f.

| case | what binds | runner-up and margin |
|---|---|---|
| L4 (1, D_A) | the closing | 𝔰_* 0.011 away (through 𝔨_rec, which leads C_P⁰ by 0.105); ϱ 0.150 |
| L4 (2, D_A) | the closing | 𝔰_* 0.009 away (𝔨_rec leads C_P⁰ by 0.144); ϱ 0.121 |
| L4 (1, D*) | 𝔰_* through 𝔨_rec (0.283 over C₁) | ϱ 0.169; the closing 0.716 |
| L4 (2, D*) | 𝔰_* through 𝔨_rec (0.335 over C₁) | ϱ 0.003; the closing 1.000 |

- **Against round 27** (P-GRD27's table): what binds is the same in all four. In D_A 𝔰_* has come closer, 0.044 /
  0.065 → 0.011 / 0.009 decade. The patch alone lowers S_F + S_M by 0.41 / 0.23 decade and 𝔨_rec by 0.39 / 0.22, and
  at seed 2 x is re-chosen (0.3 → 0.25). 𝔨_rec's lead is 0.105 / 0.144 / 0.283 / 0.335 (round 27: 0.049 / 0.175 /
  0.285 / 0.338).
- **What is left (deduced).** In D_A a further cut of S_F + S_M pays at most about 0.01 decade at this choice before 𝔰_*
  binds, and an S_F-only lever about half its size. In D* and at level six only a lower recovery entry pays, up to
  about its lead. At (2, D*) the ϱ figure is 0.003 above f at the rule's choice; the pins' choice (θ = 0.8125) keeps
  ϱ 0.039 above f.

## 4. Level six, for the record

Round 27's _LUA settings (SH_ROT=1 SH_CSTAR=0.375 SK_JNT=1 SK_ULO=0.11181 SL_SCH=2 SL_K1L2=1) with
DZ_PATCH=dz1pt,ztpt,dz2,zfr, at the same μ; record _XLU. All computed.

| case | _LUA ρ/10 / f/10 | _XLU ρ/10 / f/10 | movement ρ / f | rounded down | binds | closing | choice (θ 1, r 0.001 throughout) |
|---|---|---|---|---|---|---|---|
| (1, D_A) | −25.81381 / −27.47443 | −25.78890 / −26.79381 | +0.02492 / +0.68063 | −25.79 / −26.80 | 𝔰_* through 𝔐^(2) (0.173 over C_P⁰) | 2.899 | θ₂ 0.03, s_b 3 × 10⁻⁴, split 0.999, x 0.95 |
| (2, D_A) | −24.47210 / −25.37569 | −24.43105 / −25.02685 | +0.04105 / +0.34884 | −24.44 / −25.03 | 𝔰_* through 𝔐^(2) (0.214 over C_P⁰) | 2.183 | θ₂ 0.03, s_b 3 × 10⁻⁴, split 0.999, x 0.95 |
| (1, D*) | −30.40473 / −36.63061 | −31.05282 / −36.13855 | −0.64809 / +0.49206 | −31.06 / −36.14 | 𝔰_* through 𝔐^(2) (0.287 over C₁) | 4.944 | θ₂ 0.1 (was 0.03), s_b 3 × 10⁻⁴, split 0.999, x 0.95 (was 0.4) |
| (2, D*) | −28.59998 / −31.93444 | −28.56834 / −31.61087 | +0.03164 / +0.32357 | −28.57 / −31.62 | 𝔰_* through 𝔐^(2) (0.345 over C₁) | 4.598 | θ₂ 0.03, s_b 10⁻⁴, split 0.999, x 0.95 |

- f is the stricter figure at level six by 1.005 / 0.596 / 5.086 / 3.043 decades, so ρ's fall at (1, D*) costs
  nothing: the rule takes the larger θ₂ for f (computed).
- 𝔐^(2)'s lead over the runner-up entry is 0.173 / 0.214 / 0.287 / 0.345 (round 27: 0.114 / 0.236 / 0.286 / 0.351).
- Runs took 3–5 minutes, peak 1,055 MB in D_A and 1,846 MB in D*.

## 5. Checks

**Check 1: DZ_PATCH empty reproduces round 27** (computed). levelM_dz.py with round 27's _MA environment and no
DZ_PATCH, (1, D_A), μ = 10⁻⁵ → _C1. Against S/pgrd27/levelV_s1_4_-2.0_vq_dDK_MA.json (cmp27.py, every leaf): 5,704
common leaves, **0 differ** (exact equality), 0 only in the reference. Five only in the new record, all diagnostic:
dzfix/DZ1, DZ1_rec, ZT, dom and encl. f/10 −21.04387 (f = −20.0439 as log₁₀ of the bound), ρ/10 −20.89417, choice
identical. **PASS.**

**Check 2: every round-26/27 switch off reproduces DZ-FIX2** (computed). ZSC, DZ_PATCH=dz1pt,ztpt,dz2,zfrmax, (1, D_A)
→ _C2, against S/dzfix/levelV_s1_4_-2.0_vq_dDK_ZSC_PT.json: rule, rule_th and levels **identical**; f/10 −20.75729,
ρ/10 −20.38458, same choice, 𝔰_* binding with the closing 0.013 away. Of 5,035 common leaves five differ: the path of
the enclosure file, and four n18 diagnostics in the last bit (at most 1.4 × 10⁻¹⁵ relative). 123 leaves are only in
the new record (sh/4/stat/sk/p10x and sl/env, record keys that levelJ does not write). **PASS.**
- zfrmax, not zfr, because DZ-FIX2 has no (1, D_A) record with zfr: its ZSC_PT is the record the brief's f/10
  −20.75729 belongs to. The zfr branch was checked as well: (1, D*), DZ_PATCH=dz1pt,ztpt,dz2,zfr → _C2G, against
  S/dzfix/levelV_s1_4_-1.1_vq_dDK_ZSC_PTG.json: 5,035 common leaves, only the enclosure path differs; f/10 −27.73046,
  ρ/10 −27.56183. **PASS.**
- **Base** (computed; beyond the brief). levelM_dz.py with every round-26/27 switch off and DZ_PATCH empty, ZSC,
  (1, D_A) → _B0, against the pins' record S/pgrd25/levelV_s1_4_-2.0_vq_dDK_ZSC.json: rule, rule_th and levels
  **identical** (f/10 −21.16075, ρ/10 −20.78804). 20 of 4,963 common leaves differ, all diagnostics (patt, sd, u1n) at
  most 5.2 × 10⁻¹⁴ relative; 128 leaves only in the new record (dzfix, sh/4/stat, sl/env). So the copy reproduces all
  three corners it can be checked against: the base, round 27 and DZ-FIX2.

**The patch in the combined runs** (computed, from the records' dzfix block). The evaluation's own |T| and |D̂T| lie
inside the enclosures at all 26,640 points in both directions, relative deviation at most 5.5 × 10⁻¹³, in every run.
The per-point values are those of DZ-FIX2: max|D̂Z| from 1.41421 to 2.11659 / 1.94783 / 2.55265 / 2.19209 and |D̂T| up
to 0.32261 / 0.18684 / 1.41221 / 0.92451 over the evaluation's set; the old DZ2 over the proved one, median 1.995 /
2.074 / 2.131 / 2.214; the old 𝔷 over Gram, median 1.0099 / 1.0036 / 1.0296 / 1.0237.

## 6. What was run

**Build** (computed; S/comb27/):
- levelM_ref.py is a byte copy of S/pgrd27/levelM.py (53d00325). dzpatch.py (80bdeab0), encl_s1.npz (8d96b812),
  encl_s2.npz (597f3ac6) are byte copies from S/dzfix/; ceq.py (4e52c6af), which the program imports from its
  directory, from S/pgrd27/.
- `cd S/comb27 && python3 dzpatch.py levelM_ref.py levelM_dz.py` writes levelM_dz.py (38c26247), with ENCL_DIR the
  directory of dzpatch.py, i.e. S/comb27/. **All eleven anchors occur exactly once in levelM.py; no hunk needed
  porting.** The 70 changed lines equal DZ-FIX2's levelL_ref → levelL_dz byte for byte once the enclosure path is masked
  (dL.txt, dM.txt).
- The same module applied to a copy of S/scopel/levelL.py with ENCL_DIR = S/dzfix gives f50425ca, DZ-FIX2's
  levelL_dz.py, byte for byte (check file deleted).
- Round 27's own hunks add no direct use of DZ1, ZT, DZ2, zfr or the point |D̂T|; the use counts equal levelL_dz's
  except kB, 10 against 8, both new uses in round 27's count (a quantity formed per point already) (computed;
  deduced that the patch reaches round 27's terms exactly as it reaches levelL's).

**Runners.** runC.sh is S/pgrd27/runM.sh with G = S/comb27 and the program from C27_PY (default levelM_dz.py),
settings unchanged: θ ∈ {0.5, 0.625, 0.6875, 0.75, 0.8125, 0.875, 1} and s_b ∈ {0.01, 10⁻³, 3 × 10⁻⁴, 10⁻⁴, 10⁻⁶}
at N = 4 (θ = 1 and s_b ∈ {10⁻³, 3 × 10⁻⁴, 10⁻⁴, 10⁻⁶} at N = 6); θ₂ ∈ {0.0003, 0.001, 0.003, 0.01, 0.03, 0.1};
r ∈ {0.001, 0.003}; c_r ∈ {1, 0.1}; 15 splits; 31 x; variant q_dDK; nice 19, one thread, `timeout`. chainC.sh runs
jobs one at a time, each after `free -m` shows more than 4,000 MB available, under a chain budget below 100 minutes,
with the autogroup / oom prefix. chainR.sh is the same with a fifth field for runC.sh's restricted grids.

**Commands** (each chain started as `echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj;` then, in
S/comb27/):
```
./chainC.sh "_C1|$C1|1 4 -2.0 1e-05|600" "_C2|$C2|1 4 -2.0 1e-05|600" "_C2G|$C2G|1 4 -1.1 1e-06|900"
./chainC.sh "_XSC|$ZSC_X|1 4 -2.0 1e-05|600" ... (the four cases), then "_XSY|$ZSY_X|..." (the four cases)
BUDGET=4800 timeout 4900 ./chainC.sh "_XLU|$L6_X|1 6 -2.0 1e-05|600" ... (four cases at N = 6), then _LSC x4,
            _PSC x2 (D_A), _PSY x4
BUDGET=2400 timeout 2500 ./chainR.sh "_B0|$B|1 4 -2.0 1e-05|300|" "_BF|$B|1 4 -2.0 1e-05|300|$R1"
            "_PF|$P|1 4 -2.0 1e-05|300|$R1" "_BF|$B|2 4 -2.0 3e-05|300|$R2" "_PF|$P|2 4 -2.0 3e-05|300|$R2"
```
Each job is `env G0V_ENV="<environment>" G0V_SUF=<suffix> ./runC.sh S N U q_dDK MU`.

**Environments** (S/comb27/envs.txt):

| name | environment |
|---|---|
| ZSC_X (_XSC) | SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_JNT=1 P27_S4=1 P27_S2=1 SL_SCH=2 SL_K1L2=1 DZ_PATCH=dz1pt,ztpt,dz2,zfr |
| ZSY_X (_XSY) | ZSC_X with SH_YCON=1 |
| L6_X (_XLU) | SH_ROT=1 SH_CSTAR=0.375 SK_JNT=1 SK_ULO=0.11181 SL_SCH=2 SL_K1L2=1 DZ_PATCH=dz1pt,ztpt,dz2,zfr |
| C1 (_C1) | ZSY_X without DZ_PATCH (round 27's _MA environment) |
| C2 (_C2) | SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 DZ_PATCH=dz1pt,ztpt,dz2,zfrmax |
| C2G (_C2G), PSC (_PSC), P (_PF) | SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 DZ_PATCH=dz1pt,ztpt,dz2,zfr |
| PSY (_PSY) | PSC with SH_YCON=1 |
| LSC (_LSC) | ZSC_X without DZ_PATCH |
| B (_B0, _BF) | SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_CSTAR=0.375 |
| R1, R2 (runC.sh grids) | G0V_TH=0.6875 G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.99; G0V_TH=0.75 G0V_TH2=0.01 G0V_SB=1e-4 G0V_SPL=0.99 |

Cases (S N U MU): 1 4 -2.0 1e-05, 2 4 -2.0 3e-05, 1 4 -1.1 1e-06, 2 4 -1.1 3e-06; level six the same with N = 6.

**Records** (S/comb27/): levelV_s{S}_{N}_{U}_vq_dDK_{SUF}.json, with logs j_s{S}_N{N}_{U}_vq_dDK_{SUF}.log, for SUF in
C1, C2, C2G, XSC, XSY, XLU, LSC, PSC, PSY, B0, BF, PF. The figures of §0 and §1 are in
levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json; md5s in §8. runs.done logs every start, end, return code and peak RSS.

## 7. Caveats

Carried from DZ-FIX2, not repeated in detail:
1. **A maximum over grid points of proved point values is not a proved supremum over the set.** The per-point DZ1, ZT,
   DZ2 and 𝔷 are proved at their grid points (on thin boxes); the evaluation's suprema over them are sampled. This is
   true of every figure here.
2. **The approximant's own |D̂T| is used in three places:** in ϰ₀, in the SH balance (sh_w2's DT2_), and in the old
   form of 𝔷 inside zfrmax. Under zfr, the patch used for every new figure here, the third is gone; the first two
   remain. The program's |D̂T| lies inside the enclosures at every grid point (§5), so it understates the proved upper
   end by at most the box's relative width, 4.8 × 10⁻⁶ (DZ-FIX2).
3. **The evaluation's set is a proper superset of D^κ**, and the per-point values are valid at every point it looks at.
   **Its faces are u-slices, not the text's tilted faces τ₁ = t**; whether its face integrals bound the text's is not
   settled here either.
4. **The per-point switches used here (dz1pt, ztpt, dz2, zfr) are tied to the evaluation's grid and chart**, not to κ
   or u*. DZ-FIX2's open item, whether dzpatch.py applies to round 27's program, is closed: its anchor check passes on
   levelM.py (§6).

Of this round:
5. **The rule maximises min(f, ρ), which is f in every case**, so ρ's movement depends on the choice the rule makes for
   f. A different choice can trade f for ρ, as at (2, D*) (§1).
6. **Round 24's (2, D*) pair was not re-run** with the levers and the patch. It is shown for comparison only.
7. **The D_A attribution at one (θ, θ₂, s_b, split) still re-chooses 𝔰₁ and x in each cell.** No run fixes the whole
   choice, because the evaluation takes x as the smallest grid value above a quantity proportional to 𝔰₁, and that
   quantity differs between switch sets (deduced, from the code).

## 8. Files (S/comb27/)

- **Evaluator:** levelM_ref.py (53d00325), levelM_dz.py (38c26247), levelL_ref.py (4adf4f75, for the module check),
  dzpatch.py (80bdeab0), encl_s1.npz (8d96b812), encl_s2.npz (597f3ac6), ceq.py (4e52c6af); dL.txt / dM.txt.
- **Runners:** runC.sh (651f1f0e), chainC.sh (2889f82d), chainR.sh (0fc8d953), envs.txt, cases.sh (round 27's, unused).
- **Records:** levelV_s{S}_{N}_{U}_vq_dDK_{SUF}.json (md5, first eight digits): level four XSC 957e33e6 / 78a135c4 /
  cd280b4c / 69c73bb4 and XSY 5a49b798 / 1e609676 / a0da5d4b / cd05c30a, in the order (1, D_A), (2, D_A), (1, D*), (2,
  D*); level six XLU 36654b6a / 2cf1844e / 74dc8fab / e6e9767b; checks C1 37b1098f, C2 687e4305, C2G 3aad2139, B0
  5938d8d8; attribution LSC 96e8e356 / d2f9a777 / bbf5e1c9 / 21d8623f, PSC 8e5ca8ba / cd4da8b8, PSY d9ae1db6 / c9989bac
  / 1bec7ffb / 2b3beebb, BF cb4263b6 / e9cb97df, PF 2d2dcf4b / 5b4be23b. Logs j_*.log.
- **Comparison:** cmp27.py (47d1296f), leafcmp.py, lsrec.py, prM.py, tab27.py (2303313e), add27.py (f5ebedbc),
  why27.py (c08496b9; output why27.out), why27f.py (67a3f59c; output why27f.out).
- **Run log:** runs.done; chain*.out / chain*.pid; failed/ (the two logs of the first chain, which stopped at once on a
  missing ceq.py).
- **Notes:** NOTES.md.
