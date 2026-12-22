# P-GRD24: writer's report (sec:tl5-hfpi, the direction-resolved first-order step and the directional constant 𝔨_γ)

(Saved by the coordinator from the agent's hand-back; the harness refused the agent's own write.)

**In short:** the step holds, as SCOPE-D scoped it, at both levels (N = 4 and N ≥ 6). The section has five lemmas, a
definition, two theorems and a remark, built on round 23's thm:tl5-hftheta4 and thm:tl5-hftheta, with 𝔰₁ free as there.
It gains at every computed case:
- level six: +0.084 / +0.078 / +0.148 / +0.146;
- level four: +0.044 / +0.069 / +0.101 / +0.144.

Line numbers are quoted against HEAD dc40126f. HEAD is now bcf1825e, which changes STATUS.md only, and the checks were
rerun on a fresh tree at bcf1825e. Nothing is committed, and the only repository file written is proofs/P-GRD24.md.

## 1. What each part became

- **lem:tl5-hfpi-transport.** The transport along the curves, with D̂_(∂_γ), in every rank r: (𝔲 + 2r|D̂∂_γ| + 2r ℓ_γ)
  |ℒ^J A|² + 𝔲⁻¹|D̂_(∂_γ)ℒ^J A|². It is at most the form of lem:tl5-hfj-forms (a), and r = 2 gives lem:tl5-hfj-forms (b).
  The first-order step applies it with r = 3 to A_B = D̂Ψ_B.
- **lem:tl5-hfpi-dir and eq:tl5-hfpi-dir.**
  - The frame components of ∂_γ: ∂_γ^0 = Ω̂(c−κ′)/√c, ∂_γ^1 = Ω̂(c+κ′)/√c and |∂_γ^∥| = κ′|b̂|e^ζ, with ∂̃_γ = ê₄ + κ′ê₃.
  - The constants: 𝔨_γ = 1 + κ′/c + κ′²b̂²e^(2ζ)/((c+κ′)Ω̂²), which is attained; 𝔨̃_γ = 1 + κ′/c; 𝔨_(E₁); and 𝔨_∥.
  - 𝔨₁/3 ≤ 𝔨_γ ≤ 𝔨₁, and every statement with 𝔨₁ holds with 𝔨_γ in its place.
- **lem:tl5-hfpi-column, eq:tl5-hfpi-kdir and eq:tl5-hfpi-column.**
  - The column D̂²Ψ(∂_γ, ·) of the recovery at a point, with its bound.
  - The leading terms go through 𝔨_dir, given in closed form: the larger eigenvalue of a 2×2 matrix. SCOPE-D found its
    minimum by bisection.
  - Only the couplings, the residual, the nonlinear terms and H keep the whole gradient, and they carry ∂_γ^1 in place of
    |∂_γ|.
- **lem:tl5-hfpi-words and eq:tl5-hfpi-l.**
  - The column over a family of words, through a third energy 𝒟_γ(𝔚), with 𝒟_γ(𝔚)² ≤ 𝔨_dir(1 − κκ′)ε_g.
  - It defines 𝔩_D^Π and 𝔩_J^Π.
  - The column of E₁ is counted exactly: 𝔵^Π := 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ), and the factor (1 − 𝔰₁)⁻¹ is not needed. The ϱ parts
    add up to P_C, since (1−𝔰₁)(1−𝔵^z) + (1−𝔰₁)𝔵^z + 𝔰₁ = 1.
- **lem:tl5-hfpi-c1 and eq:tl5-hfpi-c1.**
  - The first-order step with the bracket min(𝔟_o, 𝔟_Π), taken point by point.
  - C_(1,ϱ)^Π with s_Π, where s_Π = ∂_γ^1 on Σ^Π, the set where the new bracket is the smaller for every family.
  - Each constant is at most its counterpart with index Θ.
- **def:tl5-hfpi-constants and eq:tl5-hfpi-constants.** The constants with index Π, built from the new first-order
  constants, with 𝔨_γ in place of 𝔨₁ in C_S^j, C_S^(f,j) and C_S^(h,j). The definition also gives η_Π, A_Π, B_Π, Y_Π and
  𝔰_*^Π.
- **thm:tl5-hfpi4 and thm:tl5-hfpi.**
  - thm:tl5-hfpi4 (N = 4, route (𝔰), closing eq:tl5-hfpi-closing4 with S_F^Π + S_M^Π).
  - thm:tl5-hfpi (N ≥ 6, either route and either option, closing eq:tl5-hfpi-closing).
  - In both, Y_σ ≤ Y_Π. Each constant is at most its index-Θ counterpart, with equality when 𝔨₁ is taken for 𝔨_γ and 𝔟_o
    for the minimum. The hypotheses of the Θ theorems imply theirs.
- **rem:tl5-hfpi-what.** What changes. At the coordinator's request it adds how lem:tl5-hfxi-theta carries over:
  - it holds for thm:tl5-hfpi4 and thm:tl5-hfpi with index Π in place of index Θ;
  - in its (a), 𝔵^Π is formed with 𝔵^(ψ,Ξ);
  - the proof of lem:tl5-hfpi-words closes with 𝔵^(ψ,Ξ), 𝔵^(z,Ξ) and X^(Θ,Ξ), as (iii) and (iv) of that lemma's proof do;
  - **one thing changes, in its (c):** s_Π need not be monotone, because Σ^Π moves with the constants. (c) holds with s_Π
    replaced by any s that lem:tl5-hfpi-c1 (a) allows for each 𝔰₁ considered, for example |∂_γ|, or ∂_γ^1 on a set where
    𝔟_Π ≤ 𝔟_o throughout.
  - In the runs Σ^Π is the whole face at every point evaluated, so this costs nothing there.

**Differences from SCOPE-D, all stated in Comparison §1:**
- the transport is extended to rank r;
- the column of E₁ is counted exactly (SCOPE-D counted 𝔵^ψ + 𝔥 over 1 − 𝔵^z, with (1 − 𝔰₁^v)⁻¹);
- 𝔨_dir is in closed form;
- SCOPE-D's 𝔏_γ is named 𝔨_𝒳, with the map 𝒳_γ;
- the selection is made precise through Σ^Π and s_Π;
- item (c) of P-GRD21's list is obtained inside the step.

## 2. File, labels, containment, checks

**File.** research/warp-drive/paper/reader/proofs/P-GRD24.md, md5 ca2a15915036fce4b6747578420710d0, 693 lines, copied
once. It has four parts:
- chapter text, lines 1–403;
- ### Placement at 405;
- ### Comparison at 472;
- ### Crosswalk rows at 674.

The drafts and notes are in the scratchpad's pgrd24/, with NOTES.md there. The runs are in the scratchpad's p24n/,
logged in runs.done.

**Placement.**
- **Where:** at the end of ch:ten-l5, after rem:tl5-hfxi-what. This changes no number already printed, and the chapter
  stays in merge order.
- **Pointer line:** one line appended to rem:tl5-hfxi-what, after 87:10466 (87:10465–10466 are quoted exactly):
  "[[sec:tl5-hfpi]] sharpens the first-order step and the directional constants ([[thm:tl5-hfpi4]], [[thm:tl5-hfpi]])."
  It is 115 characters, 107 once resolved.
- **New numbers:**
  - Section 57.39;
  - Lemmas 57.307–57.311;
  - Definition 57.312;
  - Theorems 57.313 (thm:tl5-hfpi4) and 57.314 (thm:tl5-hfpi);
  - Remark 57.315;
  - displays (57.219)–(57.226).
- **After the merge:** the chapter has 10,871 lines (md5 67669204a62cfce15852e0ae02cf0d35), with the section at
  87:10469–10871.
- **The other place** (between rem:tl5-hftheta-what and sec:tl5-hfxi), given in item 4 and not chosen:
  - this section would become 57.38 (57.298–57.306, displays (57.216)–(57.223));
  - sec:tl5-hfxi would become 57.39 (57.307–57.315, with lem:tl5-hfxi-theta as 57.314, displays (57.224)–(57.226)), its
    heading moving from 9897 to 10302;
  - the pointer lines would swap, and the references would point forward.
- **P-RES2** (item 5): if P-RES2 adds a section at the end first, this one goes after it, with the pointer moved into its
  closing remark. The residual enters this section only through ϱ.

**Index Π, label prefix tl5-hfpi.** After 87:3650, capital Π occurs only as a product sign (87:4327 and 87:9134). None
of the new symbols occurs in chapter 87, and no label has this prefix (checked by grep).

**Labels (18):**
- sec:tl5-hfpi
- lem:tl5-hfpi-transport, lem:tl5-hfpi-dir, eq:tl5-hfpi-dir
- lem:tl5-hfpi-column, eq:tl5-hfpi-kdir, eq:tl5-hfpi-column
- lem:tl5-hfpi-words, eq:tl5-hfpi-l
- lem:tl5-hfpi-c1, eq:tl5-hfpi-c1
- def:tl5-hfpi-constants, eq:tl5-hfpi-constants
- thm:tl5-hfpi4, eq:tl5-hfpi-closing4
- thm:tl5-hfpi, eq:tl5-hfpi-closing
- rem:tl5-hfpi-what

**Containment.** With the same choices, each new theorem contains the one it extends, and through it every earlier
theorem at its levels.
- 𝔨_γ ≤ 𝔨₁ at every point. 𝔨₁ enters the Θ constants only through C_S^j, C_S^(f,j) and C_S^(h,j), always with
  nonnegative coefficients. A grep finds 𝔨₁ on 49 lines of chapter 87, every one as the constant of |D̂_(∂_γ)Ψ|².
- min(𝔟_o, 𝔟_Π) ≤ 𝔟_o, and s_Π ≤ |∂_γ|.
- Every constant is nondecreasing in its inputs, so Y_Π ≤ Y_Θ and 𝔰_*^Π ≤ 𝔰_*^Θ.
- With 𝔰₁ = 𝔰₁^v the chain reduces further to sec:tl5-hfpsi.

**Checks** (fresh tree from `git archive` of HEAD bcf1825e, whose chapter 87 is that of dc40126f, md5 bc1425dd; merged
as the Placement says):
- `lint.py --chapters`: 62 files, 5,458 labels, 0 hits;
- `assemble.py --check`: 0 problems;
- the in-memory check: `[] 0`;
- no line over 121 characters, before or after labels resolve;
- no wrapped line starts with a forbidden prefix;
- the chapter text has no file or program names.

**Crosswalk rows** (18, at `paper/reader/proofs/P-GRD24.md@PENDING:<line>`, ASCII, tab-separated, in chapter order), at
lines 1, 24, 38, 43, 82, 102, 108, 156, 165, 200, 213, 298, 311, 313, 320, 351, 358 and 371.

## 3. Gains (computed)

**Assumption:** every supremum is taken at one point. The gains are figures of these runs at the parameters named, and
the upper figures hold only at those parameters.

**The runs.**
- levelI.py (md5 f285cc9d) is SCOPE-D's levelD.py (md5 22ef6e30) with round 23's switches added (mkH, asserted against
  levelH md5 20ad723f).
- They use round 23's headline settings and μ grids (records `_vq_d_w5s`).
- Base check: with SCOPE-D's switches off, the program reproduces round 23's headline (10,935 leaves, 164 differing by at
  most 3.6e−15, target −26.7902 in both).
- The program's bracket bounds the text's from above, and HMAX is at least every 𝔰₁ the runs take.

Columns are seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*.

| | Result | Gain on round 23 | Round 23's headline |
|---|---|---|---|
| level six | −26.706 / −24.520 / −35.744 / −30.986 | **+0.084 / +0.078 / +0.148 / +0.146** | −26.790 / −24.598 / −35.891 / −31.132 |
| level four | −20.544 / −19.475 / −27.150 / −23.952 | **+0.044 / +0.069 / +0.101 / +0.144** | −20.588 / −19.544 / −27.251 / −24.096 |

**Level six.**
- Against G0w's headline the gains are +0.838 / +0.792 / +0.729 / +0.918. SCOPE-D's DK on G0w gave +0.084 / +0.078 /
  +0.142 / +0.143.
- The optimum is round 23's in all four cases.
- 𝔰_* binds, with the closing 2.89 / 2.25 / 4.88 / 4.53 decades away.
- C_P⁰ now leads by 0.207 / 0.132 / 0.060 / 0.028 over the entry 𝔐^(2). In round 23 it led by 0.012 / 0.002 in D_A, and
  the entry led by 0.048 / 0.049 in D*.
- K lowers C_P⁰ by 0.083–0.099 (𝔨_γ/𝔨₁ is 0.340–0.342 in D_A and 0.340–0.373 in D*). D lowers the entry by 0.17–0.28 and
  C₁ by 0.20–0.30.

**Level four.**
- The closing takes S_F + S_M. This section lowers S_F and leaves S_M.
- **D_A:** the closing binds, with 𝔰_* 0.010 / 0.015 decades away. The gain equals the fall of the sum (log₁₀ 14.925 →
  14.881 and 13.898 → 13.829). S_M is the larger part before and after.
- **Seed 1 D*:** 𝔰_* bound in round 23, with the closing 0.012 away. Now the closing binds, with 𝔰_* 0.017 away. The gain
  is 0.012 + 0.089.
- **Seed 2 D*:** 𝔰_* binds, with the closing 0.079 away (0.161 in round 23).
- **Optimum:** it is round 23's in seed 2 D_A and moves in the other three cases: x and 𝔰₁ in each, θ in seed 1 D_A, and
  𝔰_♭ and the split in seed 2 D*. μ and the pair are round 23's throughout.
- C_P⁰ leads 𝔨_rec by 0.287 / 0.213 / 0.094 / 0.035.

**Selection.** The new bracket is the smaller at every point of every first-order constant. The largest ratio of new
root to old is:
- 0.43 / 0.47 / 0.42 / 0.45 at level six (4,677 calls);
- 0.237 / 0.329 / 0.239 / 0.434 at level four (4,305 calls, and 5,740 in seed 2 D*).

So Σ^Π is the whole face wherever it was evaluated.

**Root, new/old (log₁₀, median):** about −0.64 to −0.72 at both levels. The share of 𝔨_dir^(1/2) is 0.56–0.84.

**D alone and K alone** were not run.
- At level six they are deduced: K alone gives at most +0.012 / +0.002 / 0 / 0, and D alone at most 0 / 0 / +0.048 /
  +0.049. Each removes the other's ceiling.
- At level four they are not deduced.

## 4. What is left open

- **Level six:** a lower C_P⁰ pays at most its lead, +0.207 / +0.132 / +0.060 / +0.028. C_S^(h,j) leads C_P⁰ at every
  point, so the next lever is the zeroth-order step of the word h. Not scoped.
- **Level four:**
  - In the three cases where the closing binds, S_M is the larger part, by 0.205 / 0.263 / 0.158. S_M was already the
    larger part on round 23's headline in both D_A seeds; the writer's own earlier notes were wrong to say it became
    larger.
  - The products with no factor at a point (𝔜^l_(1,t), 𝔛^u_(2,t)) could take the same column step. That is the lever on
    the closing, but it pays at most 0.010–0.017 before 𝔰_* binds. Not drafted.
- **The joint form of 𝔨_dir** would be smaller by at most κ′/c relative (at most 0.01 decade). Not drafted.
- **The exact bookkeeping** of the column of E₁ is in the text but not in the evaluator, which keeps SCOPE-D's larger
  form. Its price is not computed.
- **lem:tl5-hfxi-theta (c)** with index Π needs the replaced s, as the remark states. The reader may want to check that
  sentence against 87:10281–10442, where (iii) and (iv) are at 87:10350–10362.

## Process

- The writer followed the brief: no Workflow tool and no subagents; every computation prefixed with the autogroup line,
  at nice 19, one at a time, each background command under 100 minutes; bsolv, prodprep, the solver and rule processes,
  g0x and gres3 not touched.
- Re-based twice at the coordinator's messages (50f7165b, then dc40126f), with every quote verified exactly.
- Kills, each by exact PID: chain shells 2793 and 7464 (their jobs continued), and 27856 (a waiting chain shell).
- **One run was lost, through the writer's own error.** Chain E1 spent about 52 minutes waiting on earlier runs, and
  that wait counted against its time limit. It reached the limit at 19:37 and was stopped together with its job:
  level-four seed 1 D*, 48 minutes in, at its last μ. That job was rerun on its own (19:39–20:28), then seed 2 D* on its
  own (20:29–21:23). This cost about 50 minutes.
- An out-of-memory kill earlier hit a process that was not the writer's. The writer's job survived.
- The write of a report file to the scratchpad was refused, so the hand-back is the report.
- No job of the writer's is still running.
