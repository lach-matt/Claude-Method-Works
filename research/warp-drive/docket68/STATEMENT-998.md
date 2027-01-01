# The theorem's own statement (items 998, 1018)
*[2027-01-01. In the theorem's register since item 1018, on M's yes; words mended at 1032, on M's yes (`WORDS-1024.tsv`). Written by one helper, mended by a second, and put
together with the other rows' second reading; what changed in that last step is in part 4.]* It has taken the place of
the quoted block and of the bullets (G) to (R) that stood under "The theorem as it stands" in `WARPTHEOREM.md`.
## 1. One line in front, and the opening
*README: the list that says what a thing is, told in bits. Its hole: a small hole in space with room for that list.
Position n: the place where that hole opens again.*
> **Space has more axes than those we walk along. One of them, in and out, is far wider than the README's hole, and
> empty near it. Light and all we are made of keep to one place on it. Gravity runs along it as one wave, and still
> reaches far in our sky.** *(Item 999, word for word.)*
## 2. The theorem, in plain words
> **A thing's README is its geometry, written in N bits: which atoms there are, and how each is joined, turned and
> linked; no amount of any universe is in it. If light worth 1.01 times the lightest hole with room for N bits is
> gathered evenly along our plane, well within that hole's width (GATHER), it makes a round hole with that room, by
> numbers and before quanta. While magnetic lines hold the hole on our plane (LOADED), the README itself is sent in
> (GATHER, too: at least a third of that weight again), and at least as many bits glow out, nearly all of them on our
> side. What is in
> the hole turns round and stands behind a white face at position n; but for its glow, it goes one way. In a quiet sky
> under 2 in 1,000 of it gets out while that face is white. In the end all of it is out: here, in the bulk and at
> position n together. Where n shared enough with the hole beforehand and gets what the hole then holds, so that it has
> all of it by itself (PAIRS), where the body can stand, and where n's own matter and what has come there turn into
> it (TAKER), it stands there as the object: the same geometry, of n's own matter, in n's own lengths.**

**Under it, and not smaller:** *in a hole of the README's own size (162), filled by a write that keeps its size,
position n by itself
tells none of it, unless it held beforehand a partner for each bit that glowed out: N full pairs at the least, some 2e28
for a body (689, 842, 1010). No sum shows that it does. And pairs alone tell n nothing (exact): what the hole holds when
the write is done has to come out at n and not here, and no row gives that. (On ROOM, CUT and GLOW, and that a hole
stirs what it holds.) Two other ways: room for 2.41 N bits, or a README that comes as one flash of free waves into
a hole with room for N^(4/3) bits and leaves as quickly, for some two million times the energy.*
## 3. The same, formally
**Given:** s a README, N = N(s) ≥ 1e17 (half a microgram; under some 2e14; 2e16 bits no lines can hold the hole, an
estimate); o : Obj, name(o) = s; n the place in whose sky the hole opens white; at(s) what is at n when the hole has
ended, ours(s) what is then here and in the bulk; tells(s) :⇔ ∀ s′ ≠ s, at(s′) and at(s) have nothing in common. *Near
n's face the sky is quiet; n ∈ W(s).* Signs: `SIGNS-998.md`. **Hypotheses, each a claim on the world (15):** WORLD, LAW,
ROOM, GATHER, LOADED, SIDES, THIN, HEAVY, GLOW, TURN, EDGE, NOLOSS, END, and PAIRS: ∀ s, tells(s) (n shared enough
beforehand and gets what the hole holds); TAKER: ∀ s, n ∈ W(s) ∧ tells(s) → name(turn(at(s))) = s. Each is used below,
and no other.

| | clause | on | rows |
|---|---|---|---|
| (N) | ∀ a a′ : Obj, name(a) = name(a′) ⇔ ¬(TABLE ⊢dist a,a′); no amount of any u ∈ 𝒰 occurs in name(a) | none | ENCODE R1 R2 RECON |
| (H) | light of energy 1.01·E(N), even, within a ≪ r_h(N) of one point, in τ ≤ 2β → ∃ H on our plane, M(H) ≥ N, round to 1/100 from 10β on | WORLD LAW ROOM GATHER | SOURCEs ARRIVALs SETTLEs |
| (K) | H stays on our plane while the write lasts | WORLD LAW SIDES THIN LOADED HEAVY | O3s MB, OURS in its second clause |
| (W) | while A is kept, N ≤ bits in ≤ bits out, so T_w ≥ 0.24 N β by free waves if no line crosses H's edge | LAW GLOW ROOM; that N bits are sent in: GATHER | WRITEs |
| (O) | what is in H turns and then stands behind the white face at n; before quanta nothing comes back by ours | TURN | QB O1a M1P2xs |
| (L) | bits out as free waves while that face is white ≤ (0.26 g L)^¼·M^¾; at the end ∀ s ≠ s′, (ours, at)(s) and (ours, at)(s′) have nothing in common | LAW EDGE NOLOSS END | FACE2s RL (told of a hole without lines; with the most lines this one bears, charges that run out along them add 1e-8 of a body's README, an estimate) |
| (R) | ∃ y a body at n: name(y) = s ∧ ¬(TABLE ⊢dist y,o) | PAIRS TAKER | R5 without BLANK's half, R1 R2 |

**Joined:** `lemmas/Statement998.lean`, `the_statement`, each premise a hypothesis. It proves (H)'s room, (W) and (R);
(K), (L)'s end and that N bits are sent in are hypotheses handed on. *Not in Lean, and told so:* every number, «round»,
«white», and (O). Beside it: `pairs_are_needed`, `taker_is_needed`, `how_many_pairs`, `or_room_for_both`. *There
«nothing in common» is told as «unlike».* *No row says* that n isn't our own sky, that we choose it, or that the way
reaches an n of another gravity.
## 4. What changed in the last step
| before | now | why |
|---|---|---|
| «Where position n by itself then has all of it» | PAIRS, a premise with a name; TAKER asks only for a README that n can tell | 689, 842 and 1010 have the sharing first; so the gap shows as a premise and not as a mere "where" |
| «comes out … at position n», TURN: «comes out by a white face» | «stands behind a white face at position n» | as first printed TURN fought RL: next to nothing gets out while that face is white |
| (W) on EDGE | on GLOW | EDGE is for a young hole, and a write is long |
| END: «but for what stays with magnetic lines that have no ends, … the same whatever fell in» | «… but magnetic lines that have no ends, and these keep nothing of what fell in» | the same, shorter; without its last words RL would fall |
| «here and at position n together» | «here, in the bulk and at position n together» | some 2 in 100 of a small hole's glow are gravity's own waves, and go into the bulk |
| for every N ≥ 7.12e9 | for N ≥ 1e17 | smaller holes can't be held: one line is denser than our plane bears, and their warmth shakes them loose (estimate) |
| PAIRS: sharing alone | sharing, and that n gets what the hole holds | pairs alone tell nothing (exact) |
| GATHER: the flash | the flash, and the README itself after it | nothing said that the README is sent in; it costs at least a third of an E(N) more |
| «next to none of it» | «under 2 in 1,000» | it is N^(3/4): 1 in 1,000 at 1e17 bits, under 1 in 100,000 for a body |
## 5. What the old statement claimed beyond this
| its words | what goes | where it is now |
|---|---|---|
| «exactly one static corridor, fixed by N and by our plane's tension» | that it is the only one on our bent bulk; that the push sets ℓ | G0s, second road; B6' is a name |
| «becomes, one way in every aspect and exactly, the object at position 2» | that it is so with nothing asked of what is there; «exactly» beyond the README's list | R5, on BLANK PAIRS TAKER; R1 |
| «its face open only for the README's release whole at the write's end, and holding through it» | all of it: known law ends that face after some 65 beats at the most, and the quickest write along its lines takes 6e18 | nowhere; RL and FACE2s say what does happen |
| (G) the large end, the middle, what settles | not needed for a body's hole, narrow for ℓ over 3.0e-20 m | M1, GMID, SETTLE, SETTLEa |
| (O) «one object», equal weight | that the two faces are one thing | TURN, WEIGHT; O1a, H2 |
| (I) «held whole … released whole», «only information crosses» | all but the count | I1; E1xs |
| (E) «the build uses exactly it» | «exactly»: 6.2e16 J at the most for 70 kg, the rest is left over | E3 |
| (R) «Position 2 builds a copy», «keeps it» | that something builds, that it stays | R5; R6 is a name |
