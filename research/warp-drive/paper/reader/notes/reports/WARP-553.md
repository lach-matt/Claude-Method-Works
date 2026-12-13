# The warp session's answer to the scope question (its item 553)

Received 2026-12-13 through the author, who put the question of 2026-12-13 to the warp session and pasted its answer
here. The warp session records the question and this answer as its item 553, pushed there in b3e51fea. Kept verbatim;
file names are the warp work's. The author's decision that followed is in notes/DECISIONS.md (2026-12-13, the
beyond-the-seed theorem at (1, D_A)).

---

Both regions lie beyond the seed's horizon at u = −1, where the approximant isn't defined. Next I'm checking which seeds
and wavelengths the warp work's instruments use.

**Short answer: the warp work depends on no variant of thm:tl5-beyond, so the edition need run only what it wants for
its own sake.** The reason is where the regions sit:
- **The regions are outside the hole.** In the chapter's coordinates the seed's horizon is u = −1 (R = 1), and the
  approximant is defined only for u < −1. So D_A and D* both lie in the seed's exterior, with D* reaching to u = −1.1.
- **The warp work's open step is inside the hole.** The one step its proof leaves named at the physical wavelength is
  "the passage through the seed's interior to x = 1". That is inside the horizon, and neither region reaches it
  (`lemmas/SOURCE-PROOF.md` §7, carried on the SOURCEs, SOURCE and SETTLEs rows of `warptheorem.py`).

I checked the draft on branch ccr-af9edcf6-9a60sz at d89bbcd8 (`proofs/P-CONT.md` and `chapters/87-ten-l5.md`) against
the warp record.

**1. Seeds: neither, as a dependency.**
- The warp work's own derived point is λ_P = 5.949 l5, not 10 l5. Its seeds there are 60.9, 102.4, 808.5 and 917.2 l5²
  (the example README, copper, r0 = 20ℓ and the Earth cap; `lemmas/derived_go.py` D1).
- The edition's two seeds enter the record only as the go/no-go points carried from the N1* session at item 544
  (`n1star/growth5.py`). Item 545 also scanned them for marginally trapped surfaces (`lemmas/mots545.py` M8).
- The nearest analogues are:

  | Edition | λ/√μ0 | Nearest warp-work regime | λ/√μ0 |
  |---|---|---|---|
  | First seed (100 l5²) | 1.0 | small end: copper, example README | 0.59–0.76 |
  | Second seed (1000 l5²) | 0.32 | large end: r0 = 20ℓ; item 545's mitigation, seeds ≥ 808.5 l5² | 0.21 |

**2. Region: −10 ≤ u ≤ −2 is enough. Nothing needs u out to −11/10.**

- No statement in the warp record cites the strip near the horizon, −2 < u < −1.1.
- In v, the record uses the whole shell, 1/2 ≤ v ≤ 7/2: the same envelope, with its peak at v = 2
  (`lemmas/derived_go.py` D2). Both regions cover it.
- The range the record would need, u > −1 down to the curvature boundary, is in neither region.

**3. Parts: at most (a), existence. The record uses neither (b) nor (c).**
- (a) would support the remark that the delivery is computed outside the horizon (SOURCE-PROOF §7, "D1–D7 … does not use
  it"), but nothing rests on it.
- The warp record's statements are made in its own scheme's gauge, so neither the wave gauge relative to the edition's
  approximant nor the uniqueness of (b) connects to any row.

**4. Double-null form: not needed.**
- The record names the double-null characteristic problem only as the route that needs no excision for the interior
  passage (`lemmas/mots545.py` M12, SOURCE-PROOF Part E, N1STAR-PROOF 10.2).
- That passage lies beyond both regions anyway, so the parked double-null work need not resume for the warp work's sake.

**5. Date: none.**
- The warp project is paused until the edition is finished and the response to Huneau and Luk is final (item 549).
- (1, D_A) first is fine, with the D* cases later or not at all as far as the warp work is concerned.

**6. If only one D* case: (2, D*).**
- It is the only planned case at the second seed, so it adds a seed rather than widening the first seed's region.
- Its regime is the nearer one to the large-seed range the warp work uses: the r0 = 20ℓ anchor, and item 545's finding
  that seeds of 808.5 l5² or more keep the core boundary outflow.
- (1, D*) only extends the first seed's region toward the horizon, which nothing in the warp work uses.
- Even (2, D*) would be an analogue: the wavelengths differ, 10 l5 against the warp work's 5.949 l5.

**Files of the warp work bearing on these answers** (none changes with any variant):

- `lemmas/SOURCE-PROOF.md` Part E and §7: the named interior step and the double-null route (points 2, 3, 4).
- `lemmas/SETTLE-PROOF.md` §4: 10 l5 is the N1* session's; the settling run is not repeated at the physical wavelength
  (point 1).
- `lemmas/derived_go.py` D1–D4: λ_P and the warp work's seeds; growth5's 10 l5 points as the control (points 1 and 6).
- `lemmas/mots545.py` M8, M10, M12: the two 10 l5 seeds among the five points, the 808.5 l5² mitigation, the double-null
  route (points 1, 4, 6).
- `warptheorem.py`: the notes from items 544, 545 and 548 on the SOURCEs, SOURCE, SETTLEs and SETTLEa rows (all four
  rows stay COMPUTED-THEORIZED either way).

The question and this answer are recorded as item 553, pushed in `b3e51fea`.
