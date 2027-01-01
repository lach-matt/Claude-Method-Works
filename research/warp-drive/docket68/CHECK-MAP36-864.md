# CHECK-MAP36-864: second reader of "The 36 places" on the map of the bulk (`bulkmap.html`, `id="cells"`; 864, 865)

*[Item 1033, which light is meant here. Its sums use: the electric pull (made by charge that is there; no light on its
way); a magnet's lines (charge that moves, and spin; no light on its way). Elsewhere the word means small weight, a way
of speaking or light's strength, 1/137 with us. «Light a quarter as strong» means a weaker electric pull in the atom.
(`LIGHTKINDS-1033.md`)]*

*[A helper who didn't make the section, 2026-12-28.]* Script: `lemmas/check_map36_864.py` (own code; 10 broken copies,
all caught; `--patch IN OUT` makes the 36 changes in a copy). **Verdict.** *It stands:* the 25, the ten and the one, the
eleven cards, the pictures' laws, gravity's square. No word that M ruled out. **Six things are wrong and go first (0);
the rest is wording.** The patched copy reads clean in all 11 universes at every step of the slider, and the page's two
scripts pass on it.
## 0. What goes against it, first (changes in brackets)
1. **The button "four and six gone" shows "1.1e+2 millionths"** (seen; 20 steps of the slider in every universe). (1)
2. **"They do here what 0.02 tesla would do with us" is wrong for the ten.** Six and four go by light's *fourth* power,
   orbits by its square (exact, m4): 0.46 T for b(n), 0.48, not 0.04, for e(n). The fold-out errs alike. (2, 20)
3. **Hydrogen's 2s is wrong at the strong end:** 4.78 and 4.97 eV, not 4.59 and 4.53 (own sum, m6). The rest is right to
   0.02 eV; 3d passes 2s at 2.87e4 T. Make change 3 in `cells_864.py` and `data/cells_864.json` too.
4. **a(n)'s card** (m8): "0.078 as deep, 3.3 times as wide" sets its magnesium against our sodium; like for like it is
   1/16 and 4. "None" stands at five places that its elements do fill. The chart shows H, Li, Na: a(n) has none. One
   electron alone has the four deeper. (6 to 10, 26, 27)
5. **"How fast clocks go: less by 1.4 × 10⁻⁹":** clocks lose half, 7 × 10⁻¹⁰ (exact; `CHECK-PARTS-864.md`, 1). (11)
6. **e(n) and b(n) leave out what 866 found:** a thicker plane thins the strong force too, the bulk's light is one for
   all, and no law here turns light down alone. (28, 29, 35)
## 1. What stands, and what is too strong (m1 to m9)
- *The ten:* the short form is the full sum to 3 in a million; 27 lowest; 4.1 millionths; 0.107 T. But the seven steps
  are uneven by 16 in 100 at 0.3 T, 10 at the button: not "exact". Two of the ten cross at eight strengths, 0.026 to 0.13
  T, and all are apart from 0.0007 T, not 0.01. (12 to 14, 21 to 24)
- *Scaling, buttons, axes:* right; each button lands in its stretch. *Cards:* depth, width, element and who is first are
  right. 2b's "4 parts in 10³⁴" is 2P's, 2b has 1 (m9); 2c lacks "if its push fits". (30 to 32)
- *Gravity:* 12 kinds × 36, mirrors, pushes, counts, 81 regions, the trip: as in `PARTS-864.md` (m7). *Look, 1100 and 390
  wide, light and dark:* nothing cut, nothing unreadable.
## 2. Code to change (old → new, each old text there once; 4, 5, 15 to 17 are small slips)
1 `(sp * 1e6).toPrecision(2).replace('.0', '')` → `+(sp * 1e6).toPrecision(2)` · 2 `cu !== 'x' && L2 < 1` → `b >= 1e3 &&
L2 < 1` · 3 `4.59],[705000.0,31.69,19.14,15.16,4.53]` → `4.78],[705000.0,31.69,19.14,15.16,4.97]` · 4 `b > 2.23e5` → `b >
2.178e5` · 5 `: 'in '}` → `: t.w === 'halfway' ? '' : 'in '}` · 6 `` too small to show.") : ` `` → `` too small to
show.") : cu === 'a' ? `A sixteenth as deep and four times as wide${o ? ' as in our magnesium' : ''}.` : ` `` · 7 `'None.
Its elements are only our even ones.'` → `` `None of its own. ${o[2]} fills it along with a neighbour.` `` · 8 `so here
it is one electron alone.` → `so this is ours, made to its measure.` · 9 `"el">${EL[r + ',' + c]}<` → `"el"
data-e="${EL[r + ',' + c]}"><` · 10 `const drawX = () => {` → `const drawX = () => {
$('wall').querySelectorAll('.el').forEach(e => e.textContent = cu === 'a' &&
/^(H|Li|B|N|F|Na|Al|P|Cl)$/.test(e.dataset.e) ? '–' : e.dataset.e);` · 11 `sup('-' + e))]` → `sup('-' + e)).replace('it
holds for', 'its reach is').replace(' um', ' µm') + (pn ? '' : '. Clocks lose half of that.')]` · 12 `b > .107 *` → `b >
.3 *` · 13 `b < .01 * L2` → `b < 7e-4 * L2` · 14 `b < .01 * z` → `b < 7e-4 * z` · 15 `${o[2]} fills it first` → `${cu ===
'c' ? 'anti-' : ''}${o[2]} fills it first` · 16 `, in ${q[2]}` → `, in ${cu === 'c' ? 'anti' : ''}${q[2]}` · 17 ``
electrons lost` : '' `` → `` electrons lost${cn === 33 ? " (NIST's estimate)" : ''}` : '' ``
## 3. Words to change
18 `Yes, eleven of them.</b>` → `Yes, but for one law.</b> Each of the 36 has a name of its own, and there are five
reasons. Eleven can be traced.` · 19 `(by you, 865).</p>` → `(by you, 865). The missing law is z(n)'s (866).</p>` · 20
`ours (exact law). Dead` → `ours. The six and the four go by its fourth power, 0.0087 (exact laws). If the lines run the
other way, read column 12 for column 3. Dead` · 21 `each on a level of its own.` → `and at eight strengths on the way two
of them cross.` · 22 `lie on seven even steps.` → `lie on seven steps, nearly even.` · 23 `into seven even steps` → `into
seven steps, nearly even` · 24 `seven even steps, three of them shared by two (exact).` → `seven steps, nearly even, and
three of them nearly shared by two.` · 25 `neutron stars only` → `neutron stars` · 26 `in hydrogen (computed)` → `in
hydrogen (computed; a(n) has none)` · 27 `The electron's charge, half of ours.` → `The electron has half a proton's
charge: read it as light a quarter as strong and a proton of two steps (803).` · 28 `Why it is 0.31 is open.` → `Why it
is 0.31 is open, and so is how light goes down while the strong force stays, as its nuclei need (866).` · 29 `: a plane
five times as thick, or a weaker light in the bulk.` → `. What turns it down is open: a thicker plane thins the strong
force too, and the bulk's light is one for all (866).` · 30 `at most 4 parts in 10³⁴` → `at most 1 part in 10³⁴` · 31 `by
its own Planck length.` → `by its own Planck length. In an atom that is at most 4 parts in 10³⁴.` · 32 `copper come
first.` → `copper come first. As built its sky falls in at once. This holds if its push fits.` · 33 `pair of directions.
They` → `pair of directions, each with itself too. They` · 34 `and tap a part.` → `and tap a part. In the trip <i>ours
1</i> leads outward from the hole.` · 35 `Neither is worked.</li>` → `Neither is worked.</li><li>What lets light go down
while the strong force stays, as y(n), e(n), b(n) need (866).</li>` · 36 `CELLS-864 and PARTS-864,` → `CELLS-864,
PARTS-864, NEUTRON-866 and AXIS-866,`
*Least sure:* calcium's 14,000 T, one paper's. *Left:* past "held" the hole is open still, but its lean reads "nought".
