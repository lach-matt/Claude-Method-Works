/- Item 1028: is all that four directions show an interaction between fields of the bulk?  Lean core only.
   allfields_1028.py --lean checks it, and that the false copies are refused.  Second reader: CheckAllFields1028.lean; changed
   here: even_wave_one_strength (each kind its own measure), the count of ways, chain_falls_short. -/
namespace AllFields1028

/-- A sum over the first n places (or waves). -/
def S : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => S n f + f n

theorem S_mul (k : Int) (n : Nat) (f : Nat → Int) : k * S n f = S n (fun i => k * f i) := by
  induction n with
  | zero => simp [S]
  | succ n ih => simp only [S, Int.mul_add, ih]
theorem S_add (n : Nat) (f g : Nat → Int) : S n (fun i => f i + g i) = S n f + S n g := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [S, ih]; omega
theorem S_zero (n : Nat) : S n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [S, ih]; rfl
theorem S_swap (n m : Nat) (f : Nat → Nat → Int) :
    S n (fun i => S m (fun a => f i a)) = S m (fun a => S n (fun i => f i a)) := by
  induction n with
  | zero => simp only [S]; exact (S_zero m).symm
  | succ n ih => simp only [S, ih, S_add]

/-- The overlap.  Three fields are laid out in waves: x a of shape u a, y b of shape v b, z c of shape w c.  The bulk ties
    them place by place with t i.  Then here the waves are tied with the sum over the places of the shapes multiplied:
    for any number of places, hung together in any number of ways, and of waves. -/
theorem overlap (N A B C : Nat) (t : Nat → Int) (x y z : Nat → Int) (u v w : Nat → Nat → Int) :
    S N (fun i => t i * (S A (fun a => x a * u a i) * (S B (fun b => y b * v b i) * S C (fun c => z c * w c i))))
      = S A (fun a => S B (fun b => S C (fun c => x a * y b * z c * S N (fun i => t i * (u a i * (v b i * w c i)))))) := by
  have place : ∀ i, t i * (S A (fun a => x a * u a i) * (S B (fun b => y b * v b i) * S C (fun c => z c * w c i)))
      = S A (fun a => S B (fun b => S C (fun c => x a * y b * z c * (t i * (u a i * (v b i * w c i)))))) := by
    intro i
    rw [Int.mul_comm (S A _), S_mul, S_mul]
    congr 1; funext a
    rw [Int.mul_comm (S B _ * S C _), Int.mul_comm (S B _), S_mul, S_mul, S_mul]
    congr 1; funext b
    rw [Int.mul_comm (S C _), S_mul, S_mul, S_mul]
    congr 1; funext c
    grind
  rw [show (fun i => _) = _ from funext place, S_swap]
  congr 1; funext a
  rw [S_swap]
  congr 1; funext b
  rw [S_swap]
  congr 1; funext c
  rw [S_mul]

/-- A wave that is even across is felt alike by all kinds: two kinds of any shape, each counting a place by a measure of its
    own (r, q), whose squares fill one and the same sum, have one strength with it. -/
theorem even_wave_one_strength (N : Nat) (r q u v : Nat → Int) (f0 : Int)
    (alike : S N (fun i => r i * (u i * u i)) = S N (fun i => q i * (v i * v i))) :
    S N (fun i => f0 * (r i * (u i * u i))) = S N (fun i => f0 * (q i * (v i * v i))) := by
  rw [← S_mul, ← S_mul, alike]

/-- Gravity's own forces, as turnings that leave the hidden shape as it is, closed or not: a spot is carried round in as many
    ways as there are turnings, less those that hold it still.  Of colour's eight at most four do; of light's one none, for a
    turning that held every spot would do nothing.  So colour and light alone take five ways. -/
theorem colour_and_light_take_five (ways hold col circ : Nat) (orbit : 9 ≤ ways + hold) (parts : hold ≤ col + circ)
    (hc : col ≤ 4) (hl : circ = 0) : 5 ≤ ways := by omega
/-- All twelve: beside colour's four at most one more holds a spot still.  Seven. -/
theorem twelve_take_seven (ways hold col rest : Nat) (orbit : 12 ≤ ways + hold) (parts : hold ≤ col + rest)
    (hc : col ≤ 4) (hr : rest ≤ 1) : 7 ≤ ways := by omega

/-- A chain of places in plain four falls short of four thirds, link by link, by the step squared. -/
theorem chain_falls_short (f g : Int) : 3 * ((f + g) * (f + g)) + (f - g) * (f - g) = 4 * (f * f + f * g + g * g) := by grind

/-- As many electric parts as magnetic ones: in four directions and in no other number. -/
theorem as_many_only_in_four (k : Nat) (h : 2 * (k + 1) = (k + 1) * k) : k + 2 = 4 := by
  have : (k + 1) * 2 = (k + 1) * k := by omega
  have := Nat.eq_of_mul_eq_mul_left (Nat.succ_pos k) this
  omega

/-- Each part of light makes the other: the beat squared is the product of the two ties. -/
theorem pace_is_both_ties (w k a b E B : Int) (h1 : w * B = a * (k * E)) (h2 : w * E = b * (k * B)) :
    w * (w * E) = a * b * (k * k) * E := by
  have : w * (w * E) = b * k * (w * B) := by rw [h2]; grind
  rw [this, h1]; grind
/-- Cut the one tie, and a part that is there has no beat. -/
theorem cut_one_and_it_stops (w k E B : Int) (h2 : w * E = 0 * (k * B)) (there : E ≠ 0) : w = 0 := by
  have h : w * E = 0 := by simpa using h2
  exact (Int.mul_eq_zero.mp h).resolve_right there

/-- Equally strong for everyone: whoever moves along at v mixes the two, and their squares stay as far apart as they were,
    but for a common factor; so if they are equal for one they are equal for all. -/
theorem squares_apart (E B v : Int) :
    (E - v * B) * (E - v * B) - (B - v * E) * (B - v * E) = (1 - v * v) * (E * E - B * B) := by grind

/-- The blend that the third field gives no weight, and light's resistance as the sum of the two. -/
theorem blend_weighs_nothing (g g' s : Int) : g * (g' * s) - g' * (g * s) = 0 := by grind
theorem resistances_add (e2 a b : Int) (h : e2 * (a + b) = a * b) : e2 * a + e2 * b = a * b := by grind

/-- Two laws side by side: what becomes of the gauge never hangs on the thing, however long one waits. -/
def run {X M : Type} (law : X × M → X × M) : Nat → X × M → X × M
  | 0, s => s
  | n + 1, s => law (run law n s)
theorem unjoined_is_unseen {X M : Type} (f : X → X) (g : M → M) (n : Nat) (x x' : X) (m : M) :
    (run (fun s => (f s.1, g s.2)) n (x, m)).2 = (run (fun s => (f s.1, g s.2)) n (x', m)).2 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [run, ih]

/-- Two lists with values fixed beforehand never agree by more than 2; nature's pairs do (2.42 measured). -/
theorem fixed_lists (p o r q : Bool) :
    let v := fun b : Bool => if b then (1 : Int) else -1
    v p * v r - v p * v q + v o * v r + v o * v q ≤ 2 := by
  cases p <;> cases o <;> cases r <;> cases q <;> decide

end AllFields1028
