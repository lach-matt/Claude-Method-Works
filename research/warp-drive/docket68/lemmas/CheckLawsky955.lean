/-
CheckLawsky955.lean: what the second reader proves beside LAW-955 and SKY-951.  Lean 4, core only.  Whole numbers stand
for amounts told in a fine enough unit.
-/
namespace CheckLawsky955

/-! ## 1. The hole in the law of light: a round sky that falls in and then grows -/

/-- Time and place told so that light runs at 45 degrees; q is a quarter turn, the far sky lies at time q, the other end
of the round room at 2 q.  A ball's skin at place x, h before the turn, is a trap just when q - x < h (a sum by hand,
tried in p02).  Then its light is at the other end before time q: it gets to all of the far sky. -/
theorem out_of_a_trap (q x h : Int) (trap : q - x < h) : -h + (2 * q - x) < q := by omega

/-- and the other way round: if the front gets to the other end in time, the skin is a trap -/
theorem and_only_then (q x h : Int) (whole : -h + (2 * q - x) < q) : q - x < h := by omega

/-! ## 2. The law with what it needs, and the join at one moment -/

/-- What is used of a sky.  lit K f: light from the room K gets to the far spot f. -/
structure Sky (Event Room : Type) where
  reach : Event → Event → Prop
  onward : ∀ p q r, reach p q → reach q r → reach p r
  far : Event → Prop
  trap : Room → Prop
  holds : Room → Event → Prop
  lit : Room → Event → Prop
  /-- all light from a place that K holds is light from K -/
  through : ∀ K p f, holds K p → reach p f → lit K f
  /-- the law with its premise told: a trap whose light leaves a part of the far sky dark lights none of it -/
  law : ∀ K, trap K → (∃ f, far f ∧ ¬ lit K f) → ∀ g, far g → ¬ lit K g

variable {Event Room : Type}

/-- light gets away from an event -/
def Sky.away (S : Sky Event Room) (p : Event) : Prop := ∃ f, S.far f ∧ S.reach p f

theorem no_trap_holds_it (S : Sky Event Room) (K : Room) (p : Event) (dark : ∃ f, S.far f ∧ ¬ S.lit K f)
    (h : S.away p) : ¬ (S.trap K ∧ S.holds K p) := by
  intro ⟨t, k⟩
  obtain ⟨g, fg, r⟩ := h
  exact S.law K t dark g fg (S.through K p g k r)

/-- THE JOIN AT ONE MOMENT.  Slide along light's way out, across the far sky and back along the other's way, and let each
spot e down a clock's track to its foot d at this moment.  From every such foot light gets away.  So the feet make a way
from the one place to the other, all at this moment, on which no trap holds anything. -/
theorem every_foot_is_free (S : Sky Event Room) (d e : Event) (foot : S.reach d e) (on_the_way : S.away e) :
    S.away d := by
  obtain ⟨f, ff, r⟩ := on_the_way
  exact ⟨f, ff, S.onward d e f foot r⟩

/-! ## 3. The bulk's weight on our sky, one depth -/

/-- From his law across our plane (F: how the pace of growth bends, plus pace squared; p: the press) and along it (B, E: all
that our plane weighs and pushes; s: what it sheds), units with (his constant)²/36 = 1, u = 1/reach²:
the change of (pace² - B² + u) x size⁴, a part of size⁴, is 4 B s - 2 pace x press.  Nothing else is left. -/
theorem weight_law (H B E u p s F dB : Int) (across : F = -(B * (B + 3 * E)) - 2 * u - p)
    (along : dB = -(3 * H * (B + E)) - 2 * s) :
    2 * H * F - 2 * B * dB - 4 * H * (B * B) + 4 * H * u = 4 * (B * s) - 2 * (H * p) := by
  subst across; subst along; grind

/-- HELD OR FED.  hw: pace x weight, hP: pace x reach x press, q: what our plane sheds.  To thin as matter does without a
pull on our plane, our plane has to shed: twice q is at least pace x weight. -/
theorem held_or_fed (hw q hP : Int) (as_matter : hw = 2 * q - 2 * hP) (pull : 0 ≤ hP) : hw ≤ 2 * q := by omega

end CheckLawsky955
