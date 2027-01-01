/- GEOMSHARE-1010: one geometry from unlike amounts. Lean 4, core only.
   U: universes, each its amounts. S: strings (READMEs). Geo: geometries. G u s: what string s comes to in universe u, or none.
   What the sums need of probability and quanta (shared bits = the disorder of the class's name; glow) is tried in geomshare_1010.py. -/

section Relation
variable {U S Geo : Type}

/-- Both can hold the body of s, and it has one geometry. -/
def Same (G : U → S → Option Geo) (s : S) (u v : U) : Prop := ∃ g, G u s = some g ∧ G v s = some g

theorem same_symm {G : U → S → Option Geo} {s u v} (h : Same G s u v) : Same G s v u :=
  let ⟨g, a, b⟩ := h; ⟨g, b, a⟩
theorem same_trans {G : U → S → Option Geo} {s u v w} (h : Same G s u v) (k : Same G s v w) : Same G s u w := by
  obtain ⟨g, a, b⟩ := h; obtain ⟨g', c, d⟩ := k
  rw [b] at c; cases c; exact ⟨g, a, d⟩
/-- A universe is related to itself just if the body can stand there: a(n) isn't. -/
theorem same_self {G : U → S → Option Geo} {s u} : Same G s u u ↔ ∃ g, G u s = some g :=
  ⟨fun ⟨g, a, _⟩ => ⟨g, a⟩, fun ⟨g, a⟩ => ⟨g, a, a⟩⟩

/-- Moves of the amounts that leave every geometry as it is (rulers; the atom's own units): all that they reach lies in one class. -/
inductive Reach (moves : List (U → U)) : U → U → Prop
  | stay (u) : Reach moves u u
  | step {u v} (f : U → U) (h : f ∈ moves) (r : Reach moves u v) : Reach moves u (f v)
theorem moves_stay_in_class {G : U → S → Option Geo} {moves : List (U → U)} (keep : ∀ f ∈ moves, ∀ u s, G (f u) s = G u s)
    {u v} (r : Reach moves u v) (s : S) : G v s = G u s := by
  induction r with
  | stay => rfl
  | step f h _ ih => rw [keep f h, ih]

/-- Another make on n's side (what it is built of) changes nothing, if the geometry read off it is the same. -/
theorem make_is_free {A B B' : Type} (geoA : A → Geo) (geoB : B → Geo) (geoB' : B' → Geo) (c : B → B') (k : ∀ b, geoB' (c b) = geoB b)
    (a : A) (b : B) : geoA a = geoB b ↔ geoA a = geoB' (c b) := by rw [k]

/-- Where unlike strings have unlike geometries on both sides, "one geometry" ties the strings one to one. -/
theorem one_to_one (Gu Gv : S → Geo) (iu : ∀ s t, Gu s = Gu t → s = t) (iv : ∀ s t, Gv s = Gv t → s = t) {s s' t t' : S}
    (h : Gu s = Gv t) (k : Gu s' = Gv t') : s = s' ↔ t = t' := by
  constructor
  · intro e; subst e; exact iv _ _ (h.symm.trans k)
  · intro e; subst e; exact iu _ _ (h.trans k.symm)

/-- A law that is the same for every README can't tell two of them apart, whatever is made of it. -/
theorem law_names_none {L X : Type} (law : S → L) (one : ∀ s t, law s = law t) (f : L → X) (s t : S) : f (law s) = f (law t) := by
  rw [one s t]
end Relation

/-- "Nearly alike" isn't such a relation ... -/
theorem near_is_no_class : ∃ a b c : Nat, (a ≤ b + 1 ∧ b ≤ a + 1) ∧ (b ≤ c + 1 ∧ c ≤ b + 1) ∧ ¬ (a ≤ c + 1 ∧ c ≤ a + 1) :=
  ⟨0, 1, 2, by omega⟩
/-- ... told by rooms it is. -/
theorem rooms_are (d a b c : Nat) (h : a / d = b / d) (k : b / d = c / d) : a / d = c / d := h.trans k

/-- Strict walls leave play: between an amount p/q and a wall r/t above it lies another, (p+r)/(q+t). So no amount has to be equal. -/
theorem walls_leave_play (p q r t : Nat) (h : p * t < r * q) :
    p * (q + t) < (p + r) * q ∧ (p + r) * t < r * (q + t) := by
  constructor <;> simp only [Nat.mul_add, Nat.add_mul] <;> omega

/- Two two-way things; weights a, b, c, d of both 0; 0,1; 1,0; both 1. "Alike": unmoved by the sign of the product. "Alike when both
   are turned": unmoved by turning both. -/
/-- Both relations at once: one state only, a full pair; then each single value is open, as many for as against, in both looks. -/
theorem two_relations (a b c d : Int) (alike1 : b = -b) (alike2 : c = -c) (turned : a = d) :
    b = 0 ∧ c = 0 ∧ d = a ∧ (a * a + b * b) - (c * c + d * d) = 0 ∧ a * c + b * d + c * a + d * b = 0 := by
  have hb : b = 0 := by omega
  have hc : c = 0 := by omega
  subst hb hc turned; refine ⟨rfl, rfl, rfl, ?_, ?_⟩ <;> simp
/-- One relation alone holds as well in states that are no pair: both 0, every single value settled. -/
theorem one_relation_is_not_enough : ∃ a b c d : Int, b = -b ∧ c = -c ∧ (a * a + b * b) - (c * c + d * d) = 1 := ⟨1, 0, 0, 0, by decide⟩

/-- What S8's sum asks: a whole that holds the list and as much disorder as the glow has needs place for both. -/
theorem ties_needed (told glow room ties : Nat) (place : told + glow ≤ room + ties) : told + glow - room ≤ ties := by omega
/-- At the README's own size the ties needed are the glow's count, whatever the code's length. -/
theorem own_size (n glow ties : Nat) (place : n + glow ≤ n + ties) : glow ≤ ties := by omega
/-- Room for string and glow: none needed. -/
theorem roomy (told glow room : Nat) (h : told + glow ≤ room) : told + glow - room = 0 := by omega
/-- A shorter string in the same hole needs fewer ties, one for each bit saved (the glow held). -/
theorem shorter_string (n n' glow room : Nat) (h : n' ≤ n) (k : room ≤ n' + glow) :
    (n + glow - room) - (n' + glow - room) = n - n' := by omega
