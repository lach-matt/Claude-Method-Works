
## G0s.5 Caveats

- **One C₁^k(ΓB) for every B.** The code's family constants depend on a family only through its count. So C₁^l(ΓB) is
  the count-7 constant for every |B| ≤ 2, as C₁^l({ZB}) was in G0r §G0r.4. A constant that also saw the length of ZB
  could differ; the lemma needs only C₁^k(ΓB) ≤ K_rec C₁^l(ΓB), which holds (computed).
- **ω(p)** is rounded up to G0r's refined grid (18 values), which is conservative, as C₁ is nondecreasing in ω. At the
  operative points the rounding costs 0.003–0.010 of ω (0.457 → 0.46, 0.684 → 0.70, 0.611 → 0.62).
- **𝔞_𝔄^k(ΓB)** is the code's stacked-rows bound with the rows weighted, as in round 16 (G0r §G0r.6), not the operator
  norm. Kind 3 was 0.3–1.5 % of C₁^(Γ,l) at level 4 (G0r §G0r.4, record), so this is worth ≤ 0.003 decades there.
  I did not measure the kinds at level 6.
- **The θ-weighted supremum** is formed with the code's μ^(−N/2)e^(φ/2) at the optimum's pair (ϑ₁, ϑ₂). The diagnostics
  of §G0s.2 are at that pair and the optimum's x. The per-(pair, x) record of every run (`patt[N][μ]['ssup']`) carries the
  same lead and margin at every grid point.
- **The prices** (÷ 2, × 2) are scalings of one term each, not proved bounds.
  - In the 𝔰₁^v prices, x follows 𝔰₁^v through 𝔵^z = 𝔰₁^v k₃(5/8)(1 − 𝔰₁^v)⁻¹. That is the cost through 𝔵^z the writer
    names.
  - The code clamps 𝔵^z at 1/4, the top of the x grid. The two × 2 prices meet the clamp where the true 𝔵^z would be
    0.27–0.31, so they are upper figures. A doubled 𝔰₁^v also breaks 𝔵 = 𝔰₁^v sup k₃ ≤ 1/4 (87:6357, 6488), which the
    absorptions use.
  - Lever C is run with k₃ × 0.6257 = (5/8)/0.999 in the threshold, so that 𝔵^z ≤ 0.2498 < 1/4 at every 𝔰₁^v ≤ 10⁻³.
  - The x grid steps from 0.17 to 0.25. At seed 1 D_A, 𝔰₁^v × 1.26 gives 𝔵^z = 0.197, charged at 0.25, so that price
    is pessimistic by the grid step.
  - 𝔨_♯ and (1 − 𝔰₁^v)⁻¹ are kept at h = HMAX, which is below the doubled 𝔰₁^v in some rows of the outright × 2. 𝔨_♯(h)
    changes by less than 10⁻³ there (deduced from its form at h ≤ 10⁻⁴).
- **η₀** is at its largest admissible value (the code's convention since G0m), as in G0r.
- **The runner during the run.** `runS.sh` was replaced through `mv`, never rewritten in place, three times: variants
  added, and a skip check on flag files.
  - Queue C skipped the joint price (flag `skip_c1kc1e`) and the D\* cases of lever C with 𝔰_♭ raised (`skip_k3sb_-1.1`),
    so that no background command passed 100 minutes. Each skip is logged as "skipped" in `schedC.out`.
  - Queue D then ran the joint price, with the first flag removed.
  - `levelS.py` was rebuilt once while queue A ran, through `mv`, to add the named-point ratios of the diagnostic
    (`G0S_DG` only), before any job that uses them started. The jobs then running had already read the file.

## G0s.6 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0s/`)

- **The texts.**
  - `P-GRD17_076b34f2.md` (md5 10d83c5c): the draft that was implemented.
  - `P-GRD17_b19817d3.md` (md5 abb90f19): the confirmed copy.
  - `P-GRD17_report.md`: the writer's report.
- **The program.** `patchS.py` builds `levelS_tail.py` from `g0r/levelR_tail.py`. `levelS.py` = `g0l/levelZ_head.py` +
  `g0p/levelL_mid.py` + `levelS_tail.py`. `ceq.py` is G0m's.
- **Switches.**
  - `G0S_N17`: round 17 at N ≥ 6 (default on).
  - Prices: `G0S_C1K` (C₁^k(ΓB) in 𝔨_rec^n), `G0S_KS` (𝔨_♯ in 𝔨_rec^n), `G0S_C1E` (the one-word C₁ at level 6),
    `G0S_K3S` (k₃ in the threshold), `G0S_S1M` (𝔰₁^v after its caps), `G0S_K1W` (level 4: kind 1 takes ω).
  - `G0S_DG=t1,t2,x`: the full diagnostic at that pair and x.
  - All of G0r's switches still work. Every run sets `G0R_K16=1` with G0r's refined `G0R_OMG` grid.
- **The runner.** `runS.sh SEED N U* VARIANT [MU [DG]]` runs one case at nice 19. Its variants are `main`, `off`,
  `smoke`, `smoff`, `dg`, `c1k`, `ks`, `k3`, `k3sb`, `s1m`, `c1e`, `c1kc1e`, `ksc1e` and `k1w`.
- **The queues.** `schedS.sh QUEUE` runs a queue two at a time: `jobs0.txt` (smoke), `jobsA.txt` (main and the checks),
  `jobsB.txt` (made by `mkB.py`: the diagnostics and the first prices) and `jobsC.txt` (the 𝔰₁^v and C₁ prices).
- **The printers.**
  - `ruleS.py TAG [N]`: targets, what binds, the caps of 𝔰₁^v, the lead of 𝔰_\*'s supremum, the round-17 ratios.
  - `dgS.py`: §G0s.2 at the operative and the named points.
  - `sumS.py`: every variant against G0r and against the main run.
  - `item5.py`: §G0s.4.
- **The records.** `levelV_s<seed>_<N>_<u*>_s<variant>.json` (main: `_s`) and logs `r_*.log`.
- The report's parts are `G0s_head.md`, `G0s_body.md`, `G0s_prices.md`, `G0s_item5.md` and `G0s_tail.md`.
