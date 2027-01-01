/- MAGNET-1016: the exact steps (Lean core only, nothing imported).  Whole numbers throughout. -/
namespace Magnet1016

/-- Lines through a flat piece here and through the same piece deeper in: with nothing leaving by the four sides between
    (no part of the field across), and no line that ends, the two counts are one. Six faces of a box, twelve runs along edges. -/
theorem same_at_every_depth (top bottom s1 s2 s3 s4 : Int) (closed : top - bottom + s1 + s2 + s3 + s4 = 0)
    (h1 : s1 = 0) (h2 : s2 = 0) (h3 : s3 = 0) (h4 : s4 = 0) : top = bottom := by omega

/-- If lines may end in between, the counts differ by just the ends. -/
theorem ends_make_the_difference (top bottom ends : Int) (h : top - bottom = ends) : top = bottom ↔ ends = 0 := by omega

/-- Two depths with holds w1, w2 share d1 + d2 lines. What it costs beyond the even share is a square, so the cheapest share
    has d1/w1 = d2/w2: the field alike at both. -/
theorem even_share_is_cheapest (d1 d2 w1 w2 : Int) :
    (d1 * d1 * w2 + d2 * d2 * w1) * (w1 + w2) - (d1 + d2) * (d1 + d2) * (w1 * w2) =
      (d1 * w2 - d2 * w1) * (d1 * w2 - d2 * w1) := by grind

/-- Light's strength here is the bulk's over the room. Strength a/r is unchanged if both are k times larger. -/
theorem only_the_product (a r k : Int) : a * (k * r) = (k * a) * r := by grind

/-- A bulk's two amounts: strength and room. What is measured here: whether bulk strength = measured × room (fractions m/137). -/
structure Bulk where
  a : Nat
  room : Nat
  pos : 0 < room
def strength (b : Bulk) : Nat × Nat := (b.a / Nat.gcd b.a b.room, b.room / Nat.gcd b.a b.room)
theorem two_bulks_one_light : ∃ x y : Bulk, x ≠ y ∧ strength x = strength y :=
  ⟨⟨1, 137, by decide⟩, ⟨2, 274, by decide⟩, by intro h; injection h with h1; omega, by decide⟩

/-- Up: the field here laid down alike at every hidden place. Down: what is read at ours. The round trip gives it back. -/
def up {X Y F : Type} (f : X → F) : X → Y → F := fun x _ => f x
def down {X F : Type} (g : X → Nat → F) : X → F := fun x => g x 0
theorem there_and_back {X F : Type} (f : X → F) : down (up f) = f := rfl
/-- And back and there gives the eight, just if it was alike at every place. -/
theorem back_and_there {X F : Type} (g : X → Nat → F) : up (down g) = g ↔ ∀ x y, g x y = g x 0 := by
  constructor
  · intro h x y; exact (congrFun (congrFun h x) y).symm
  · intro h; funext x y; exact (h x y).symm

/-- A light of the bulk with so many legs keeps its strength in four free of all lengths of four hidden ways only with four. -/
theorem blind_only_with_four_legs (legs : Int) (h : 4 - 2 * (legs - 2) = 0) : legs = 4 := by omega

/-- Whatever gives way, lines never weigh more for it. At the strength m midway between a and b the least is taken by some
    shape v + z m; that shape is open at a and at b, too. -/
theorem least_bends_down (v z a b m fa fb : Int) (mid : a + b = 2 * m) (ha : fa ≤ v + z * a) (hb : fb ≤ v + z * b) :
    fa + fb ≤ 2 * (v + z * m) := by
  have e : 2 * (v + z * m) = (v + z * a) + (v + z * b) := by
    have : z * a + z * b = 2 * (z * m) := by rw [← Int.mul_add, mid]; grind
    grind
  omega

/-- Two ways off our sheet: a field x y is nought here and has no first slope here, and isn't nought. -/
theorem nothing_seen_here : (0 : Int) * 0 = 0 ∧ (∀ x : Int, x * 0 = 0) ∧ (∀ y : Int, 0 * y = 0) ∧ (1 : Int) * 1 ≠ 0 := by
  refine ⟨rfl, ?_, ?_, by decide⟩ <;> intro _ <;> simp

/-- Filling and fading have one answer: from u'' = m u (fading's hold 1/u², like sides: first slope u1 = 0, u0 = 1) the lines'
    first slope here is the same for both. -/
theorem one_answer (chi0 chi1 u0 u1 : Int) (h0 : u0 = 1) (h1 : u1 = 0) : chi1 * u0 - chi0 * u1 = chi1 * u0 * u0 := by
  subst h0; subst h1; simp

end Magnet1016
