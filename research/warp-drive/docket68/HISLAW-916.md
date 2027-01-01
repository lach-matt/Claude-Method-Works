# Einstein's law with our identity in it: is a bulk at rest still allowed? (item 916, hislaw)

*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means light's pace. (`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-29. Second reader: `CHECK-HISLAW-916.md`; its corrections are worked in and marked Q2.]*
`lemmas/hislaw_916.py` (h1 to h17, own code; 17 broken copies caught; 4 s). `lemmas/HisLaw916.lean` (Lean 4.33, core
only, no gaps; 10 broken copies refused). Print: READ in the record, or recalled. 441, 746 hold. **Words.** *Shape* h:
no unit. *Bend* K: how it goes on, by light's own count; 1/length. *Settled*: one sure answer. *Rest*: both settled.
*Patch*: a piece, s wide. *Weight*: what a law is drawn from (the action). *Own quantum* ħ_g: by how much gravity's
place × push and push × place differ. In D directions **l^(D−2) = ħG/c³**.

**The answer.** **His plain law can't see the Planck length, so our identity can't make it forbid a bulk at rest. The
weight that his law is drawn from can see it. Counted in ħ it holds that one number, and that alone says how far shape
and bend can both be settled.** *But not the identity does the work. One premise does, M's:* **the Planck length is
gravity's own.** With it "never at rest" takes one line. *Without it the identity still gives grade II its size. (Q2)
His plain law forbids it by another road, for the whole: with matter all through our flat, even sky (exact,
`CHECK-HISLAW-916.md`, 1).*
## 0. What goes against it, first
1. **No relation between G, ħ, c and l can make his plain law forbid a bulk at rest.** Three exact reasons. *(a)* A
   number in front of a weight leaves the law as it was (Lean `factor_unseen`). *(b)* 638's shape at rest obeys for l₈ =
   1/1000 as for 50 (h4): its sheets' strengths, counted in ħc, hold 1/l₈⁶, and in the law it goes out again (Lean
   `sheet_unseen`). *(c)* In units with G = ħ = c = 1 the identity reads 1 = 1 (the paper's Corollary 2).
2. **There is no ħ in his law.** The identity writes it in and takes it out: 8πG/c⁴ = 8π l^(4(D−2)/3) G^(−1/3) ħ^(−4/3),
   and l holds just the ħ that cancels this one (exact, h1).
3. **The board's first thought (a) has a gap.** "G and ħ are measured, so the Planck length isn't nought": *that ħ is
   matter's.* A plain gravity that feels only the mean of quantum matter, or only what is recorded, has the same G, ħ, c
   and l, and its shape may rest. In its second form that is still open (`CHECK-QUANTUM-911.md`, 2).
4. **Read strictly, M's 551 says "never at rest" already, with a size.** A ruling is no proof (441).
## 1. What is left in his law
| over ħ | what stays | what goes |
|---|---|---|
| the bend of all directions, summed | 1/(16π l^(D−2)): **l alone** | G, ħ, c |
| the constant, walls, sheets | 1/l^(D−2) and a length each, their bend | G, ħ, c |
| a body; a field | its quantum width ħ/mc; its own bare numbers and lengths | G, ħ, c, *and l* |
- **In the law** (exact): bend side = 8π l^(D−2) × matter/ħc. *With nothing there, or sheets tuned to the bend, l is
  gone. In the weight it stays.* It says how sharp his law is (h5).
- **Shape against bend.** The weight's own pairing gives push/ħ = √h (K^ij − h^ij K)/(16π l^(D−2)) (exact; 3, 4, 7 ways
  of space, h2). So at one spot, with gravity's own quantum:
> **[h_ij, √h (K^kl − h^kl K)] = i · 16π ħ_g G/c³ = i · 16π l^(D−2), if ħ_g = ħ (Q2: times one for like ways, over the
> room of the spot). In words: how far his law lets shape and bend both be settled is the Planck length alone.**
- *Nothing else can stand there:* G, ħ, c make one length only, l (exact, h1), and his pairing holds no other.
- **909's sizes for any D** (exact, h3; least motion, all kinds, a soft ball s wide): **(open shape)² = ½D(D−3) × 16π
  Γ(D/2 − 1) / (2^(D−1) π^((D−1)/2) Γ((D−1)/2)) × (l/s)^(D−2).** In our four 1.60 l_P/s, in five 1.19 (l₅/s)^(3/2), **in
  eight 0.293 (l₈/s)³.** *Any state,* shape × (s × its speed), one kind: at least 1.1 (l_P/s)², 0.32 (l₅/s)³, **0.0071
  (l₈/s)⁶.**
## 2. Which limits let it rest?
| goes | kept | l | what is left (exact by powers, h6) |
|---|---|---|---|
| ħ to 0 | G, c | 0 | his plain law, all plain: rest allowed |
| c without end | G, ħ | 0 | no cone, no waves, Newton: the shape may rest; *matter is open, its pull with it* |
| G to 0 | ħ, c | 0 | space is stiff, nothing pulls: the shape may rest; *the fields don't* |
| **ħ to 0** | **G, l** | **kept** | **light slows to nought, his coupling grows without end: just as open as before** (Q2: with the pairing kept; by the plain law alone every shape may lie there, `PRINT-916.md`, 1) |
- **The last row is no way to rest.** *By a clock outside* all swinging stops, for light stops. By light's own count
  nothing has changed. Spots that light can't join in the time go on alone (the slow-light limit, 1965, recalled). **So
  not "ħ is small" but only "l is nought" lets the shape rest. In M's basis (G, l, ħ) that is the one way.**
> **Theorem (Lean `four_cant_all_hold`). These four can't all hold: (1) things pull, G > 0; (2) light has a finite speed;
> (3) gravity's own motion has a least action, ħ_g > 0; (4) some patch of the bulk is at rest.** *Each of 1 to 3 is
> needed: the table's first three rows are the worlds without it.*
- **1 and 2 are measured. 3 does the work and isn't.** *(Q2) 3 is 909's "if gravity is quantum" by another name.* *It
  hangs on one bare number, ħ_g/ħ: 0 or 1, no third,* for what pushes and is pushed has one quantum (`SAME-911.md`). *So
  gravity's own l is nought or just l_P, to 2 parts in 1e14* (deduced from pull given = pull taken, READ there; h17).
  *Ways out:* jitter, the mean, records.
- **M's words for 3:** *"the primordial quantum gravity field" (606), "sort of a quibit" (551), Q2;* "exists as a bulk
  constant" (811); "a resolution of the difference between the 4D gravity ... and the 8D bulk" (812). *That last is
  exact:* l₈⁶ over our wave's room is l_P² (`ORIGIN-807.md`): one premise for both.
- **Is "gravity has a finest resolution" the same as "gravity is quantum"? No.** It can mean three things. *A. A least
  length.* **Neither gives the other, and it doesn't forbid rest.** On a plain net with a least step a bent shape lies at
  rest and obeys (exact, h9). And a quantum shape can be as sharp as you like, if its bend isn't (h10).
- *B. The finest that can be told.* **It needs no quantum gravity.** A thing's reach as a hole × its quantum width = 2
  l_P²; in eight r⁵w = 5 l₈⁶/2π² (exact, h7; Lean `told_no_finer`). That nothing tells finer than the wider of the two
  is a rule of thumb. *It doesn't forbid rest; it says that nobody inside could ever check it finer than l.* **(Q2) This
  is the one M has confirmed (745: "the smallest length two things can show each other"), and with it A is out.**
- *C. Shape and bend together, in every state.* **It forbids in one line that rest is ever sure (Q2), and is weaker than
  quantum.** A plain gravity that is a cloud of runs, one to each 2πħ of place × push, has the very same floor, ħ/2, for
  ever (exact by the known law that such clouds keep their density, h8). *There the run at rest has odds nought, as in
  any plain chance, and each run is one shape (Q2).* So quantum gravity gives C, C gives "never surely at rest", and
  neither step runs back.
## 3. What his law is made of
- **Premises** (1995; READ, `A4-geometry.md`). **P1:** every small cut shares one count η per area. **P2:** heat = warmth
  × change of count, warmth ħ × speeding-up/2πc. **P3:** each spot in balance. **P4:** energy kept. **P5:** a smooth
  shape.
- **Own derivation, any D.** A sheet of light shrinks by the bend along it, whatever D is. So η × bend = (2π/ħc) ×
  matter, along every way of light. Then the two agree but for a multiple of the shape (exact for 4, 5, 8, h11), and P4
  with the law's own identity fixes that, up to a constant. **That is his law, with G_D = c³/(4ħη).** *2015's small ball
  gives the same* (exact for 4, 5, 8, h12). **With η = 1/(4 l^(D−2)) it is our identity** (Lean): 0.36 bits to each l₈⁶.
- **What is settled on one side of a cut shares nothing across it** (exact; Lean `settled_shares_nothing`, h14): what two
  sides have in common, squared, is at most spread × spread, and one spread is nought. **With η nought the line reads 0 ×
  bend = matter: no law.** Any bend will do, and nothing with energy along light may be there (Lean `no_share_no_law`).
> **c³/4G = ħ × η: trembling × sharing. The left side is a plain measured number, 1.0e35 kg a second in our four. At
> rest nothing is shared, and the count is nought (Q2: ħ stays). So *if* his law holds because of sharing, no patch of
> the bulk is at rest with its fields; its shape may lie (Q2).**
- **If so, his plain law was never the law of a bulk at rest.** Let ħ go to nought and keep his law: the count doesn't
  vanish, it grows without end (exact, h13). *It is that of a bulk that trembles ever finer and shares ever more.*
- **909's last way out, a gravity that feels the mean only, isn't shut by this:** the derivation works with means. There
  the *shape* of a patch may rest, the fields can't; the whole's shape can't either, with matter all through our sky
  (Q2). By 817 ("comprised entirely of movement amongst fields") such a bulk isn't at rest. *That needs no sharing:* the
  fields never rest, if they are those we measure (843; 909). *Sharing adds why his law needs it.*
- **Hard on it.** *One way only:* the law can hold without being made so, if space has a stiffness of its own. *The count
  hangs on a finest grain,* put in, not found. *Print:* one η for all is assumed, some fields don't fit, and past small
  changes the law "does not appear to follow from it in all generality" (READ, `LITERATURE-729.md`, 3). *A law made like
  heat's holds on the mean: this road and one that asks for "every single run" pull apart.*
## 4. On 638's own shape
- **What the identity can't touch: all of it, taken as his plain law has it** (0.1). Walls, plane and constant are bends.
  Only ratios like a/l₈ count, and the identity gives none. *A flat bulk with nothing in it* obeys at rest, too.
- **What it does say: how good a tool one sharp shape is.** (l₈/a)⁶ = (2/15)(l₅/a)³ at any ℓ, a the walls' reach (exact,
  h16): for a = 1.53 l₅ and 6 l₅ that is 1.7 and 3.4 grains l₈. Over them the shape is open by 0.057 and 0.0073 at its
  least motion, and shape × (a × speed) in any state by 2.7e-4 and 4.4e-6 or more (estimate).
## 5. The verdict
- **One length in both halves (new here).** A plain gravity that answers each thing as it is has to shake, and the
  identity says how much: **√(blur × shake) ≥ 2π l^(D−2) × unlikeness.** *Blur:* how fast, by length, a thing's two ways
  cease to go together. *Shake:* half the bend² gained by length. *Unlikeness* of the two ways, in ħc (exact for a shake
  without memory, h15; `SAME-911.md`'s ħg/4). **This l is the measured one, by matter's ħ.**
- **(I) unchanged; the identity buys nothing.** *"The bulk isn't at rest: our sky grows, gravity's waves run."*
- **(II) gets a size, one for both ways.** *"Nor can its shape be, if gravity answers each thing as it is. The Planck
  length says how far it stays open: l₈⁶ between shape and bend if gravity is quantum, l₈⁶ between shake and blur if it
  isn't. A gravity that feels the mean alone lets the shape of a patch rest, but not what moves in it."* *(Q2: nor the
  whole.)*
- **(III) gets its reason in one premise, ħ_g = ħ.** *"The bulk is never at rest, because the Planck length is gravity's
  own: shape and bend are never both settled, by 16π l₈⁶. So it is a superposition."*
- **In place of "Einstein's plain law allows a bulk at rest":** *"His plain law allows a bulk at rest, whatever the
  Planck length, but not one like ours, with matter all through its flat, even sky (Q2)."* *One way only: "If sharing
  makes his law, no bulk at rest can have it."*
- **Wrong if** gravity feels the mean only. *Surest:* 0.1, 0.2, the pairing, h14. *Least sure:* premise 3; P1.

**For M, in plain words** *(Q2, one text for the four pages)*. You were right to send us back to his law. It does allow
a bulk at rest, but not ours. A sum from the work on your 804 shows it: planes, walls and the bulk's constant can't hold
a flat, even sky at rest with matter all through it. So while matter fills our sky, the bulk as a whole can't rest, not
even if gravity feels only averages. A piece may, for a while. Your identity doesn't give this "never". It gives the
size: how far shape and bend stay open, or how hard a plain gravity must shake. "Because it is many shapes at once"
follows if his law holds every single time, not only on average. That isn't measured. What your Planck length means you
told us at 745. One question: may the new text go on both maps?
