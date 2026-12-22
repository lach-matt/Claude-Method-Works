# S-DN: the double-null form, parked

Written by S-DN, a scoping analyst, on 2026-12-13 (finished 04:39 UTC, `date -u`). The parking document itself is
`S/sdn/DOUBLE-NULL.md`, written to stand alone at `research/warp-drive/paper/reader/notes/parked/DOUBLE-NULL.md` in place
of the placeholder there. No repository file was edited and nothing was committed. S below is the session's scratchpad.

Read at: `chapters/87-ten-l5.md` md5 102eaeba528380ac7603eeddbef2c08b, `proofs/P-APPC2.md` md5
a0e957744ba5f030344d021d992104e3 (both unchanged from start to finish); `proofs/P-CONT.md` md5 606cabd5 (it arrived on
the branch at eeb34c03 while I worked); branch ccr-af9edcf6-9a60sz, HEAD eeb34c03 at the end; checkpoint branch head
cbc0bcb6 (`git ls-remote` only).

## What was found

1. **The statement.** A corollary `cor:tl5-beyond-dn` after P-CONT's `thm:tl5-beyond`: for each case, if the constants
   of `thm:tl5-dn`'s two families, formed for the case's ĝ, satisfy the theorem's inequalities with ε̄ := ε_𝔰 𝔰_*^ℵ in
   place of ε, then g̃ = (Ψ⁻¹)*g is in the paper's double-null gauge on [−10, u* − η] × [1/2, 7/2 − η] × S³, and with
   the seed below v = 1/2 it is the unique solution of `def:tl5-problem` on [−10, u* − η] × [0, 7/2 − η] × S³
   (`cor:tl5-cip-staged` (c)). The region would be about [−10, −2.08] × [0, 3.42] for D_A and [−10, −1.189] × [0, 3.411]
   for D*, less 3η₀^in. It would turn into claims the first and third of the four things P-CONT's new `rem:tl5-beyond`
   disclaims (a solution of `def:tl5-problem`; joining the seed across v = 1/2), and the other two (agreement with the
   strip solution; the (1, D_A) and (1, D*) metrics agreeing) would follow by the same uniqueness. Wording in §1.2.
2. **The obligations.** Thirteen items, D1–D13 (§2.2). D1–D5 and D7 are met by the continuation statement once its own
   markers close. D6 (a collar of width ρ outside the box where the background is defined, R > 0), D8 (a value of ε_*),
   D9 (the constants L, L₂, Λ₀, Λ₀′, Λ₁, Λ₂, M₁, Ĵ, Ĵ⁻, b_min, b_∞ of both families), D10–D12 (the inequalities) and the
   two numbers of D13 (ε_𝔰 and 𝔰_*^ℵ) are new. 𝔰_*^ℵ is a by-product of H's planned run on the final store; nothing
   else is.
3. **Unstated in the text** (§2.3): no route or size for `thm:tl5-dn`'s hypotheses (87:4769–4770); the monotonicity of
   η₀, η₁, η₂ in ε, needed to check the hypotheses through the bound ε̄, is true but not said; ε_* has no value; the
   collar ρ has no source; ε_𝔰 is never evaluated; Appendix C does not mention any of it.
4. **The main finding.** As `thm:tl5-dn` and `lem:tl5-hf-conversions` (b) stand, the obligation cannot be met by any
   computation: it needs 𝔰_*^ℵ of about 10⁻¹⁷ for (1, D_A) and below 10⁻¹⁰⁰ for D*, against a budget of about
   9 × 10⁻⁵ and 4 × 10⁻⁵. The causes are ε_𝔰 ≈ 2.7 × 10⁴ (the coordinate C²-distance weighs angular second derivatives
   by R⁴, R up to 11.7), and the ingoing family's Grönwall rate: the coordinate angular velocity of a perturbed ingoing
   generator grows as Ω̂²/R², and near D*'s edge the lapse grows toward the horizon at u = −1, with seed 1's shift of
   order one there. So resuming starts with text (a sharpened `sec:tl5-dn` or another route), not with a run.

## What was measured

FLOAT only, no enclosure. Script `S/sdn/dnconst.py` with copies of G0's `jets.py` and `sources.py` in `S/sdn/lib/`,
over G0's interpolants `S/g0/appC_R528_264_40_48.npz` and `appC2_R528_264_40_48.npz` (read only) and the exact seed, on
a 24 × 17 × 13 grid of the box in (u, v, ϑ). Results in `S/sdn/r_*.json` and `t_*.json`, re-solved in log space by
`solve.py`. log₁₀ 𝔰_req, as the text stands / with a time-dependent rate / with that and a weight λ on the slopes:

- (1, D_A), seed 1: −16.8 / −15.6 / −11.5 (budget −4.05)
- (2, D*), seed 2: −108.8 / −18.5 / −15.8 (budget −4.41)
- (1, D*), seed 1: −158.7 / −20.7 / −19.2

Two more sharpenings are not measured: a frame form of ε (removes ε_𝔰, 4.4 decades) and a time-dependent weight on the
angular slope. By estimate they might close (1, D_A) and leave one to four decades for D*; that is undecided and is the
first step of a resumption (T0, about one CPU-hour). Checks: 𝔑(ĝ) = (0, β̂) to about 10⁻²⁰; Λ₀, M₁ and the D* rate
checked by hand against the seed's closed form; two grids agree to a factor of 1.1. Eight runs, each about 2 minutes, one
at a time at nice 19 under a 2.5 GB limit with more than 8 GB available; about 0.35 CPU-hour in all.

## Cost, if resumed

Text first: T1 (sharpened `sec:tl5-dn` and its conversion) 4–8 pages, or T2 (a geometric route) 10–20 pages, each with
two readings; the corollary and its sites about one page. Then enclosures through `wpd.py addq` on the jets pass's store:
about 2–8 CPU-hours for (1, D_A) and 3–20 for each D* case, plus half again for reruns. All estimated.

## Storage

§4 of the document lists A1–A13. Scratch only and needed, to move into the repository: A3 (`S/sdn/`, about 70 KB, md5s in
`S/sdn/MD5SUMS`), A4 (the two G0 tables, 2.6 MB), A6's configuration file, A7 (`prodbg.py` and the provider files), A8
(the fixed jets-pass code and engines), A10 (the provider and H, code and small records), A11 (the data checks). A9 (the
jets pass's store) goes to the checkpoint branch through WP-D's `finish` and `move`, as planned. A12 (P-CONT's draft) is
now on the branch. The checkpoint branch (about 3 GB) must be kept while this is parked, and cloned on its own, never
fetched into a working clone.

## Disclosures

- I listed `S/wpdp/runs/p1A` and read its `config.json` early on, to see what the store holds; nothing was written there
  and no process was signalled. I read G0's tables in `S/g0/` and copied G0's two library files into `S/sdn/lib/`.
- `python3 -I` ignores `PYTHONDONTWRITEBYTECODE`, so a `__pycache__` was written in `S/sdn/lib/`; I removed it.
- Two runs failed once with an overflow at small λ in D*; the exponential was capped and both were rerun.

## Left open

- Whether a frame form and a time-dependent weight close the gap (T0).
- Whether Appendix C's partition of unity is defined below v = 1/2 (D6).
- The production ĝ against G0's interpolants (§2.4 used the interpolants).
- Whether the production configuration file is on the checkpoint branch (A6), and whether a copy of `prodbg.py` is in
  its saved state 5de4ed47 (A7): not checked, since the branch may not be fetched here.
- The author's decisions in §5: whether to claim the form at all and for which cases, T1 or T2, and whether the
  checkpoint branch may be deleted after certification.
