## 8. H fed with ends: monotonicity, soundness and one run per target set

**The question (the coordinator's note).** WPH.md §2.1 says every target and budget is monotone in each constant (the
sentence is at line 235), so H can hold an upper-bounded constant at its upper end and a lower-bounded one at its lower
end. Does every target H prints stay no larger than the target at the true inputs when each input is replaced by its
end in the direction §1 gives it? And if not, what must H and the provider do?

**8.1 The claim is false for ϱ_t, measured.** By reading h.py (f9c4165b), `chain()`:
- ε̄ = min(ε_cl, ε_s) falls as K_c, S_F, S_M or W rises; f_t = sp·ε̄/C_f/10 falls as any of those or C_f rises.
- η₀^♯ = min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/(4 s_η0)) falls as R₀, r_M0 or s_η0 rises.
- ϱ_t = min(rt1, rt2, rt3)/10 with rt2 = (r/2)/(R_ρ + r_Mρ) and rt3 = 𝔰₁/(4 s_ρ), both monotone, but
  rt1 = (1 − sp)·ε̄/(c_r C_ρε + c_εM·η₀^♯). A larger upper end of R₀, r_M0 or s_η0 lowers η₀^♯, which lowers rt1's
  denominator and **raises** rt1. Where rt1 binds, the printed ϱ_t is larger than the ϱ_t at the true constants.

R-T-87 (item 15) reaches the same result from Appendix C's own formulas: η₀^♯ falls as c_𝔯^η = R₀ + r_M0 or
c_𝔰^η = L_η/4 rises, ϱ^♯'s first term (1 − s_ℵ)ε^♯/(c_ε + c_M η₀^♯) then rises, and ϱ^♯ is also not monotone in 𝔰₁
(𝔰₁ enters η₀^♯ and rt3 in opposite senses).

Size at R-WPH's own records (computed). `S/wpprov/cons/wph/mono.py` imports R-WPH's h.py unchanged. For every row with
T5 formed and every upper-bounded constant, it takes the case value as the upper end and the value scaled by 1/2 and by
1/10 as the "true" one, reruns the chain and compares. Three case files: 1DA_form_cr1, 2Ds_form_cr1, 1DA_form_cr0.1
(2.5 CPU-s).
- 76 instances where a printed target exceeds the one at the truer constant. All are ϱ_t, all through R₀ or r_M0
  (the term (r/2)/(R₀ + r_M0) decides η₀^♯ at these rows; s_η0's term does not bind here, so it shows no instance,
  though it can). f_t and η₀^♯ show none.
- The largest is 1.36·10⁻¹⁰ decades: 1DA_form_cr0.1, row θ = 0.75, R₀ at 1/10 of the case value. A typical instance:
  1DA_form_cr1, row θ = 0.625, R₀ halved: ϱ_t = 5.456032660833135·10⁻²¹ at the end against 5.456032660826363·10⁻²¹ at
  the truer value (5.4·10⁻¹³ decades), with η₀^♯ 1.104·10⁻¹⁸ against 2.208·10⁻¹⁸.
- It is small because c_εM·η₀^♯ is about 3·10⁻¹² of c_r C_ρε at these rows (c_εM 5.25·10⁷, η₀^♯ ≈ 2·10⁻¹⁸, C_ρε 40).
  No pin moved in any of the 76.
- The bound over unknown truths is the case where η₀^♯ reaches its cap 𝔰₁/2: the excess is then
  log₁₀[(c_r C_ρε + c_εM 𝔰₁/2)/(c_r C_ρε + c_εM η₀^♯)], 0.82 to 1.89 decades over the seven rows of 1DA_form_cr1.
  That needs R₀ + r_M0 smaller than its upper end by a factor of about 5·10¹³, so it is a bound, not an expectation.

**8.2 Feeding H upper ends is still sound, by lem:appc-closing.** The reason is R-T-87's, and it replaces the one in
WPH §2.1. Every inequality of eq:appc-split (P-APPC2.md line 1238 at 1d5f2e7e) bounds a constant from above by an
expression that increases in its coefficient, because ϱ, η₀ and 𝔜 are nonnegative. So coefficients formed from upper
ends of their inputs are valid coefficients. lem:appc-closing (line 1288) takes any positive numbers satisfying
eq:appc-split, forms eq:appc-budgets (line 1248) from them, and proves (a) and (c) of thm:tl5-hfaleph4 from the four
hypotheses ϱ ≤ ϱ^♯/10, 𝒮 ≤ s_ℵε^♯/10, δ_w ≤ ε^♯ and η₀ ≤ η₀^♯. It never compares the budgets of one set of
coefficients with those of another. So the budgets H forms from the provider's ends are budgets the lemma applies to,
whether they are larger or smaller than those the exact constants would give. My earlier argument (H checks A1 at the
targets with the ends, and each A1 check is monotone in the constants and in f, ϱ, η₀) is consistent with this and
measured (in all 76 instances the row admissible at the end is admissible at the truer constants), but it is not the
guarantee; the lemma is.

**8.3 The condition: one run of H, one 𝔰₁.** The lemma needs one set of coefficients throughout. So ϱ_t and f (which
the certificates are held against) and η₀^♯ and ε^♯ (which the data are checked against: η₀ ≤ η₀^♯, δ_w ≤ ε^♯) must
all come from the same run of H, with one fixed 𝔰₁^Ξ used everywhere. Mixing runs is unsound in general. The one
non-monotone dependence is exactly between ϱ_t and η₀^♯: take ϱ_t from a run on a refined store, where a tighter
R₀ + r_M0 has raised η₀^♯ and lowered rt1, together with η₀^♯ from an earlier run, and neither run's lemma covers the
pair. A tighter upper end can lower a target, so a certificate that passed one run's ϱ_t cannot be presumed to pass a
later run's. Either the earlier run's whole set (ϱ_t, f, η₀^♯, ε^♯) is kept and used as it stands, or the certificates
are held again against the later set. 𝔰₁ is one number because ϱ^♯ is not monotone in it: a lower end in one place and
another value elsewhere would not be safe.

**8.4 How the provider enforces it.** Three pieces, all in `S/wpprov/`:
- `prov/rundigest.py` computes a store's digest: the sha256 of a sorted listing of (sha256, path) for every file the
  provider can read (config.json, levels/Lnn.npz, every chunk and sidecar, every gphi and CF record). A file enters
  only if its .sha256 is present and agrees; a file without one, or with a disagreeing one, is not complete, the
  provider never serves it, and it is named under `incomplete` and left out. A new chunk, level or record changes the
  digest.
- `cons/wph/h_conv.py` takes the digest before and after it reads the store. If the two differ, the read is refused
  (`REFUSED store-moved`, exit 3) and no case file is written. Otherwise the digest goes into the case file's
  `provider` block and into OUT.prov.json. h.py ignores the block. `--s1 EXACT` sets every row's 𝔰₁ to the one fixed
  𝔰₁^Ξ (formed first from the provider's K₃ by `h.py s1`), so H forms every budget with it.
- `cons/wph/hbind.py` binds and checks. `bind` re-runs h.py (md5 f9c4165b checked) on the converted case and refuses
  unless the result equals H's output file; refuses unless the store's digest now equals the one h_conv read; refuses
  unless each consumer run named with `--input` (F's W, G's S_F) read that same digest before and after it ran; and
  refuses unless each consumer named with `--s1-used NAME=EXACT` formed its constant with the set's 𝔰₁; and
  writes a target set: the store digest, the picked row, its exact 𝔰₁ (and s_flat), ϱ_t and f_t as exact rationals
  (the printed budgets divided by 10), η₀^♯ and ε^♯ (H's `eta0_budget` and `delta_budget`), the pins, the label, the
  element targets, and `set_id`, the sha256 of all of it. `check` holds a certificate against one set. It refuses
  (exit 3) a set whose content no longer gives its `set_id`, a certificate that names another `set_id` ("mixed
  runs"), an 𝔰₁ other than the set's, and a certificate missing any of ϱ, f, η₀, δ_w (the lemma needs all four). It
  then compares each value exactly: ϱ ≤ ϱ_t, f ≤ f_t, η₀ ≤ η₀^♯, δ_w ≤ ε^♯ (exit 0 if all hold, 1 if any exceeds).
  With `--store` it also reports whether the store has moved since the set was bound. That is a note, not a refusal:
  the earlier set stays usable as a whole, and to use the later run, H is run on it, a new set is bound and the
  certificate is held again against that set.

hbind's selftest and the demonstration on the p1A copy are in §5.5. A stub run (no store) binds with `store: null`;
its set cannot be mixed with a store-bound set, because the `set_id`s differ.

**8.5 What the record should say.** WPH §2.1's sentence should be corrected as R-T-87 proposes: the targets are not
monotone in R₀ + r_M0, L_η and 𝔰₁, and H is sound because it forms every budget from one set of upper ends (with one
fixed, lower-bounded 𝔰₁^Ξ) and lem:appc-closing applies to that set. I do not recommend capping rt1 at 𝔰₁/2 to restore
monotonicity: it costs 0.82–1.89 decades of ϱ_t at 1DA_form_cr1 and the lemma does not need it.
