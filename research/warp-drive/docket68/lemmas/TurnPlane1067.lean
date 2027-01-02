/- TURNPLANE-1067, core Lean only. Whole numbers stand for amounts in any one unit. -/
namespace TurnPlane1067

theorem sq_nonneg' (e : Int) : 0 ≤ e * e := by
  rcases Int.le_total 0 e with h | h
  · exact Int.mul_nonneg h h
  · have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
    simpa [Int.neg_mul_neg] using this

/-- Where light can't stay out (f below nought) no light faller's own way along the inside stands still. -/
theorem no_stop_inside (e f : Int) (h : f < 0) : e * e - f > 0 := by
  have := sq_nonneg' e; omega

/-- If one does stand still there by its own energy, f isn't below nought: an inner edge has been passed. -/
theorem stop_needs_inner_edge (e f : Int) (h : e * e - f = 0) : 0 ≤ f := by
  have := sq_nonneg' e; omega

/-- Two fallers that stand still at places with one f have energies with one square: else each has its own place. -/
theorem not_as_one (e₁ e₂ f₁ f₂ : Int) (h₁ : e₁ * e₁ - f₁ = 0) (h₂ : e₂ * e₂ - f₂ = 0)
    (hne : e₁ * e₁ ≠ e₂ * e₂) : f₁ ≠ f₂ := by omega

/-- Rates of the round inside's end, doubled: along the line, in and out, and two on our sphere. -/
def p : Nat → Int | 0 => -1 | _ => 1

/-- The doubled wall of way i against the loop of ways j, k. -/
def wall (i j k : Nat) : Int := 2 + p i - p j - p k

def triples : List (Nat × Nat × Nat) :=
  [(0,1,2),(0,1,3),(0,2,3),(1,0,2),(1,0,3),(1,2,3),(2,0,1),(2,0,3),(2,1,3),(3,0,1),(3,0,2),(3,1,2)]

/-- Three walls are open, all of them the line against two ways of the sphere. -/
theorem open_walls : triples.filter (fun t => wall t.1 t.2.1 t.2.2 ≤ 0) = [(0,1,2),(0,1,3),(0,2,3)] := by decide

/-- Ways 2 and 3 lie on our own sphere. Roundness in our three ways leaves no loop of three unlike ways
    that touches them, and with four ways of walking every three do. -/
def touches (t : Nat × Nat × Nat) : Bool := [t.1, t.2.1, t.2.2].any (fun i => i == 2 || i == 3)

theorem round_shuts_all : triples.filter (fun t => !touches t) = [] := by decide

/-- What a load on the plane turns by itself can't be the whole, if its reach is short of the pole. -/
theorem not_the_whole (reach pole : Nat) (h : reach < pole) (turned : Nat → Prop)
    (byload : ∀ a, turned a → a ≤ reach) : ¬ turned pole := by
  intro t; have := byload pole t; omega

end TurnPlane1067
