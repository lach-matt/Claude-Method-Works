# WP-PROV report: the provider between the jets-pass store and E, F, G and H

**Ground rules held.** I edited no repository file and committed nothing. I read the branch ccr-af9edcf6-9a60sz from
ea00afcd (HEAD is now 1d5f2e7e) and wrote only under `S/wpprov/`, with a running log in `S/wpprov/NOTES.md`.
S = `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. I ran nothing
against p1A, took no claim there and wrote nothing under `S/wpdp/`; I listed p1A's files and copied its config, its
level-0 plan, its complete chunks c00000–c00028 (each checked: the `.npz`'s sha256 equals its `.sha256`) and its one
gphi record into `S/wpprov/p1Acopy`. Every job ran alone, at nice 19 with one thread, under 2.5 GB (the largest
1,225 MB, before a fix; since then under 660 MB). No job of mine is still running.

## Summary

- **Inventory (§1).** Every per-cell and per-element input E, F, G and H read from the store is read at leaves only,
  and once p1A and its four install steps are complete every one is PROVED about the production background, except
  𝒞_f (its records are proved, but SLAB-G's 𝒮₀ step that forms 𝒞_f from them is not built). Outside the store, the
  rates, the row constants G and F do not yet form (r_Mρ, r_M0, C_ρε, c_εM, s_ρ, s_η0), the 𝒮₀ step and WP-I's B3
  keep every final figure FLOAT. The store replaces P-RES2's 2.187 and R-PHI-C's 0.27 with element (2,1)'s gphi record.
  One input is in a direction the store never produces: F reads ϖ′'s lower end, which falls to 0; measured, that does
  not change W.
- **The provider (§2, §3).** `S/wpprov/prov/storeprov.py` reads leaves only and refuses, naming the file, cell or
  element, on: a config or case digest that does not match; a plan, chunk, sidecar or record whose checksum fails; a
  sidecar by a module outside the accepted set (cpl 2d86d7dd; cpf2 c097ac5a or cpf 58dc59e4; ax f99b6236; L4/CF of
  042da6c7) or bound to other chunk bytes; a missing leaf, chunk or quantity; a hole of the cover; an interior-flagged
  record at a leaf. It labels every value and never upgrades FLOAT, and it treats boxes as closed. The proof that a
  served value encloses its input over the whole cell (§3): the consumer's box is mapped outward in 200-bit arb; the
  plans are checked to tile each element exactly; every point of the box in D^κ lies in a kept leaf, because a cell is
  dropped only when it is proved outside D^κ at its lower-left corner and a kept hole refuses; the value is the maximum
  (minimum) over kept leaves. The selftest: 61 checks, 0 failed, each with a negative control (§6).
- **Connections (§4).** E through SLAB-G's provider interface (`adapters.SlabStore`), F and W-L2's final W through
  WPF's chart-cell providers (`adapters.ChartLetters`), G through the base provider under `WPPProvider`, H through its
  case file (`h_conv.py`). Each is switched by `WPPROV_STORE`; unset, each consumer runs its own stub and reproduces the
  adopted figures bit for bit: E's max λ 0.9970788149732, F's W 11.928497971430534 with all 41 arrays identical, G's
  S_F and every statistic of `e2e_s1_-2.0_K50_SF.json`, H's pins (−20.47, −20.62) (§5.1).
- **End-to-end run (§5).** On the tB2b pilot and the p1A copy, in hybrid mode (store where it serves, stub elsewhere,
  labelled FLOAT): every traced value passed through unchanged (E 60, 60, 48, 60; G 60; F 120). Refusals shown end to
  end on five damaged copies of the pilot: a flipped bit (`checksum`, 1,176 asks), an unaccepted module (`md5`, 792), an
  interior record at a leaf (`interior`, 256), a missing sidecar (`missing-leaf`) and a hole (`gap`, +294); in pure
  mode E refuses at its first cell. A finding: E's hybrid reads its stub on the store's 16 x pieces, which by itself
  gives λ 1.00653 against 0.99708, and G's S_F +0.007 and +0.008 decades (F has none). Hybrid figures are
  comparisons, not the adopted figures.
- **Resolution (§7).** At level 0 the leaves are not tight enough for E, for F's ϖ′ or for G. Computed on the pilot and
  the p1A copy: E's λ is 4.45–4.95 at the pilot's three served cells (the couplings decide it); F's W rises 0.393 decades and G's S_F
  1.127 (outer, net of the partition effect) with only element (1,1)'s level-0 letters served; K₃ over element (1,1)'s level 0 is at least
  1.39·10⁷ against the case's 2,750, and the case's 𝔰₁ is set by K₃ = 2,750. With F's and G's moves, H's pins fall
  to (−21.33, −21.48). ℳ^ℵ, 𝒜^Ξ (WP-AX) and Λ₄ (WP-L4) are adequate at level 0 for (1, D_A). The planner
  (`prov/planner.py`) refines named leaves only, by wpd's own bisection and chunking, and its dry run on the p1A copy
  is accepted by the provider's tiling check; it prices about 1,500 CPU-s per refined leaf per level with every addq
  and 630 with cpf2. How many levels are needed is not known: no level-1 letters exist yet.
- **One run of H, one 𝔰₁ (§8).** Following R-T-87 (item 15): WPH §2.1's monotonicity is false for ϱ_t (measured: 76
  instances, at most 1.4·10⁻¹⁰ decades at R-WPH's records), feeding H upper ends is sound by lem:appc-closing, and the
  condition is that ϱ_t, f, η₀^♯ and ε^♯ come from one run of H with one fixed 𝔰₁^Ξ. The provider enforces it: a
  store digest taken before and after every read that reaches H (`rundigest.py`, `drun.sh`, `h_conv.py`), and
  `hbind.py`, which binds H's output to that digest and 𝔰₁ and refuses a certificate checked against another run's
  targets or another 𝔰₁ (selftest 23 checks, 0 failed; on the p1A copy the stub set's certificate is refused
  against the p1A set as `mixed runs`, and its values, re-held, fail ϱ, f and δ_w).
- **Run plan (§9).** Census and digest; K₃ from the provider; 𝔰₁^Ξ from K₃ with `h.py s1`; E pure; the R2 loop of
  named leaves for E, F's W cells and G's S_F cells; F and G at 𝔰₁^Ξ through `drun.sh`; H with `--store` and `--s1`;
  bind; check every certificate against the one set.
- **What is left (§11)** is led by p1A itself (39 of 96 level-0 chunks written at 21:37 UTC), the refinement loop and its unknown
  cost, wpd's `refine-named` (the owner's change), the 𝒮₀ step, the unbuilt row constants, and F's and G's 𝔰₁.

Every figure below is labelled: PROVED (with its inputs), computed (run here, FLOAT unless said), FLOAT, or estimated.
