/- Givens1044: what the fifteen givens say together, and who follows from whom (item 1044). Lean 4, core only.
   Bits are whole numbers; a README is a whole number; "nothing in common" is told as "unlike", as in Statement998.lean.
   Not in Lean, and told so in GIVENS-1044.md: every measured number, and that a real hole stirs what it holds. -/
namespace Givens1044

def Tells {State : Type} (atN : Nat → State) (s : Nat) : Prop := ∀ s', atN s = atN s' → s = s'

/-- 1. The last sentence of the statement asks for two givens only: PAIRS and TAKER (and that n shares the README). -/
theorem two_say_the_end {Obj State : Type} (same : Obj → Obj → Prop) (name : Obj → Nat)
    (code : ∀ a b, name a = name b ↔ same a b) (stands : Nat → Prop) (atN : Nat → State) (turn : State → Obj)
    (pairs : ∀ s, Tells atN s) (taker : ∀ s, stands s → Tells atN s → name (turn (atN s)) = s) (o : Obj) (walls : stands (name o)) :
    same (turn (atN (name o))) o := (code _ _).1 (taker _ walls (pairs _))

/-- 2. The formal lines of Statement998.lean don't fight: here is a world with all of them true at once, for endlessly many
    READMEs, each of them with bits, in a hole of just its own room, and as many bits glowing out as come in. -/
theorem the_formal_lines_fit : ∃ (name : Nat → Nat) (size : Nat → Nat) (gathered held stands : Nat → Prop)
    (room inn out : Nat → Nat) (ours atN : Nat → Nat) (turn : Nat → Nat),
    (∀ a b, name a = name b ↔ a = b) ∧ (∀ s, 0 < size s) ∧ (∀ s, gathered s) ∧ (∀ s, gathered s → size s = room s) ∧
    (∀ s, gathered s → held s) ∧ (∀ s, held s → inn s = size s ∧ inn s ≤ out s) ∧
    (∀ s s', (ours s, atN s) = (ours s', atN s') → s = s') ∧ (∀ s, Tells atN s) ∧
    (∀ s, stands s → Tells atN s → name (turn (atN s)) = s) ∧ (∀ s, stands s) :=
  ⟨id, fun s => s + 1, fun _ => True, fun _ => True, fun _ => True, fun s => s + 1, fun s => s + 1, fun s => s + 1, fun _ => 0, id, id,
   fun _ _ => Iff.rfl, fun s => Nat.succ_pos s, fun _ => trivial, fun _ _ => rfl, fun _ _ => trivial,
   fun _ _ => ⟨rfl, Nat.le_refl _⟩, fun _ _ h => congrArg Prod.snd h, fun _ _ h => h, fun _ _ _ => rfl, fun _ => trivial⟩

/-- 3. But their words carry amounts. Pairs whose halves are sent into the hole after it has begun (`late`), BESIDE the README, cost as
    many bits of glow as they spare. `first`: pairs that the hole has from its beginning. Then README and glow want room for two READMEs, less `first`. -/
theorem late_pairs_dont_help (N late first here room : Nat) (glow : late + N ≤ here)
    (ledger : N + here ≤ room + (first + late)) : 2 * N ≤ room + first := by omega

/-- But if the README is borne BY the halves, what comes in and what glows out is `late` and no more. Then a hole that begins empty, with
    room for just N, does it, and only such a one. (Second reader.) -/
theorem borne_by_halves (N late first room : Nat) : (N + late ≤ room + (first + late)) ↔ (N ≤ room + first) := by omega

/-- So with the README beside the halves a hole with room for 1.02 N bits that begins with pairs for under a tenth of N can't do it (GATHER's flash brings 1 in 7 million). -/
theorem flash_and_pairs_fight (N late first here room : Nat) (some_ : 0 < N) (glow : late + N ≤ here) (own : 100 * room ≤ 102 * N)
    (few : 10 * first ≤ N) (ledger : N + here ≤ room + (first + late)) : False := by omega

/-- With room for two the amounts close, and no pair is asked. With all pairs there from the start they close at own size. -/
theorem two_ways_out (N : Nat) : (N + N ≤ 2 * N + (0 + 0)) ∧ (N + N ≤ N + (N + 0)) := by omega

/-- 4. A hole that is full of pairs from its first moment has no room for the pairs that an empty edge bears: EDGE says nothing of it. -/
theorem full_from_the_start (pairs new room : Nat) (full : pairs = room) (fits : pairs + new ≤ room) : new = 0 := by omega

/-- 5. LOADED read long: the hole stays here to its end and all that it held comes out here. Then nothing is left for n. -/
theorem the_long_reading_fights_pairs (held here atN : Nat) (all_here : here = held) (once : here + atN ≤ held) : atN = 0 := by omega

/-- 6. SIDES. `L1`, `L2`: the bulk's constant on the two sides, as bend squared. One constant gives one bend. -/
theorem one_constant_one_bend (k1 k2 L1 L2 : Int) (h1 : k1 * k1 = L1) (h2 : k2 * k2 = L2) (p1 : 0 < k1) (p2 : 0 < k2)
    (one : L1 = L2) : k1 = k2 := by
  have e : (k1 - k2) * (k1 + k2) = 0 := by
    have : (k1 - k2) * (k1 + k2) = k1 * k1 - k2 * k2 := by rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm k2 k1]; omega
    rw [this, h1, h2, one]; omega
  cases Int.mul_eq_zero.mp e with
  | inl h => omega
  | inr h => omega

/-- An even law gives one constant at both places of rest; so does a field that comes back to one place. -/
theorem even_law (V : Int → Int) (even : ∀ x, V (-x) = V x) (v : Int) : V v = V (-v) := (even v).symm

/-- A law that isn't even can part them: then the sides are unlike, and nothing else is broken. -/
theorem uneven_law : ∃ (V : Int → Int) (k1 k2 : Int), 0 < k1 ∧ 0 < k2 ∧ k1 * k1 = V 1 ∧ k2 * k2 = V (-1) ∧ k1 ≠ k2 :=
  ⟨fun x => if x = 1 then 9 else 4, 3, 2, by decide, by decide, by decide, by decide, by decide⟩

/-- 7. ROOM's "no more", from heat's law: face and outside together never fall. `out`: the glow while `inn` went in. -/
theorem no_more_from_heat (inn out room held : Nat) (heat : inn ≤ room + out) (count : held + out = inn) : held ≤ room := by omega

/-- 8. Who follows from whom. ONE: one bulk constant on both sides. HEAT: heat's second law with the hole's face counted. -/
structure W where
  (WORLD LAW ROOM GATHER LOADED SIDES THIN HEAVY GLOW TURN EDGE NOLOSS END PAIRS TAKER ONE HEAT : Bool)

def Rules (w : W) : Prop := (w.WORLD && w.LAW && w.ONE → w.SIDES) ∧ (w.HEAT && w.LAW → w.GLOW) ∧ (w.HEAT && w.LAW && w.NOLOSS → w.ROOM)
def Fewer (w : W) : Prop := w.WORLD && w.LAW && w.GATHER && w.LOADED && w.THIN && w.HEAVY && w.TURN && w.EDGE && w.NOLOSS && w.END &&
  w.PAIRS && w.TAKER && w.ONE && w.HEAT
def Fifteen (w : W) : Prop := w.WORLD && w.LAW && w.ROOM && w.GATHER && w.LOADED && w.SIDES && w.THIN && w.HEAVY && w.GLOW && w.TURN &&
  w.EDGE && w.NOLOSS && w.END && w.PAIRS && w.TAKER

theorem fourteen_give_fifteen (w : W) (r : Rules w) (f : Fewer w) : Fifteen w := by
  simp only [Rules, Fewer, Fifteen, Bool.and_eq_true] at *
  simp_all

/-- Not the other way: the fifteen don't give ONE or HEAT back by these rules. -/
theorem and_not_back : ∃ w : W, Rules w ∧ Fifteen w ∧ ¬ Fewer w :=
  ⟨⟨true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false, false⟩, by simp [Rules], by simp [Fifteen], by simp [Fewer]⟩

end Givens1044
