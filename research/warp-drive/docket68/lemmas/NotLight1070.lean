/- NOTLIGHT-1070: the finite parts. Lean core only.
   Kinds of charge on a magnetic line: q is the list of their charges, v how much of each sways.
   Light's own pull gives each kind a push back of q_i times the whole charge that sways. -/
namespace NotLight1070

def net : List Int → List Int → Int
  | q :: qs, v :: vs => q * v + net qs vs
  | _, _ => 0

/-- no push back on any kind, and one kind has a charge: then the wave brings no net charge -/
theorem weightless_brings_no_net (q v : List Int)
    (free : ∀ a ∈ q, a * net q v = 0) (some_charge : ∃ a ∈ q, a ≠ 0) : net q v = 0 := by
  obtain ⟨a, ha, h0⟩ := some_charge
  rcases Int.mul_eq_zero.mp (free a ha) with h | h
  · exact absurd h h0
  · exact h

/-- and the other way: what brings no net charge feels no push back -/
theorem no_net_is_free (q v : List Int) (h : net q v = 0) : ∀ a ∈ q, a * net q v = 0 := by
  intro a _; rw [h]; exact Int.mul_zero a

/-- so one sign alone always has a push back -/
theorem one_sign_has_weight (q v : List Int) (h : net q v ≠ 0) (c : ∃ a ∈ q, a ≠ 0) :
    ∃ a ∈ q, a * net q v ≠ 0 := by
  obtain ⟨a, ha, h0⟩ := c
  exact ⟨a, ha, fun e => (Int.mul_eq_zero.mp e).elim h0 h⟩

/-- electron and positron sway alike: free; an electron alone: not -/
example : net [-1, 1] [5, 5] = 0 := by decide
example : net [-1, 1] [5, 0] ≠ 0 := by decide

/-- the W on 2k lines turns with k - 1, so it has one lane less than there are lines -/
theorem w_has_one_lane_less (k : Nat) (h : 1 ≤ k) : 2 * (k - 1) + 1 = 2 * k - 1 := by omega

/-- lanes a line in the bubble, in sixths: (how many alike) times (six times the hypercharge) -/
def outward : Nat := 6 * 1 + 3 * 2 + 1 * 6       -- quark pair left, down right, electron right
def inward  : Nat := 3 * 4 + 2 * 3               -- up right, lepton pair left
def ofW     : Nat := 2 * 0                       -- W of either sign: no hypercharge
theorem three_lanes_a_family : outward = 3 * 6 ∧ inward = 3 * 6 ∧ ofW = 0 := by decide

/-- a carrier that holds has to last; one that is torn out at once doesn't; weightless ones are torn out -/
theorem like_light_or_hold {C : Type} (weightless lasts holds : C → Prop)
    (need : ∀ c, holds c → lasts c) (torn : ∀ c, weightless c → ¬ lasts c) :
    ∀ c, ¬ (weightless c ∧ holds c) := fun c h => torn c h.1 (need c h.2)

end NotLight1070
