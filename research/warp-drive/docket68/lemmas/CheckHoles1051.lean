/- CheckHoles1051.lean (item 1051, second reader). Lean core only. Whole numbers; no amount of physics is proved here. -/
namespace CheckHoles1051

/-- The two colours of a face, and the film run backwards: the order turns round and each colour changes. -/
inductive Face | black | white
  deriving DecidableEq
open Face
def turned : Face → Face | black => white | white => black
def film (s : List Face) : List Face := (s.map turned).reverse

/-- White first stays white first in the film run backwards, and black first black first. So no such mirror takes the
bridge (white, then black) into the trip (black, then white). -/
theorem white_first_stays : film [white, black] = [white, black] := by decide
theorem black_first_stays : film [black, white] = [black, white] := by decide
theorem bridge_isnt_trip_backwards : film [white, black] ≠ [black, white] ∧ [white, black] ≠ [black, white] := by decide

/-- If what happens splits into ours and n's, what stands at n is the same for every README: whatever proves that our
side by itself loses nothing proves LANDS false. -/
theorem closed_side_denies_lands {R U N : Type} (after : R → U × N → U × N) (ours : R → U → U) (theirs : N → N)
    (split : ∀ r p, after r p = (ours r p.1, theirs p.2)) (start : U × N) (r s : R)
    (lands : (after r start).2 ≠ (after s start).2) : False := lands (by rw [split, split])

/-- That all can be read on our side is less: a plain list can stand in both places. -/
theorem read_here_and_there : ∃ f : Bool → Bool × Bool, (∀ r, (f r).1 = r) ∧ (f true).2 ≠ (f false).2 :=
  ⟨fun r => (r, r), fun _ => rfl, by decide⟩

/-- A cold grain near a round hole of five directions: x its distance squared, a the hole's radius squared, b its
(distance times sideways speed over light's) squared. No wall stands in its way if b is a or less: (x-a)(x+b) is never
over x x. Written without minus signs. -/
theorem no_wall (x a b : Nat) (h : b ≤ a) : x * x + x * b ≤ x * x + x * a + a * b := by
  have := Nat.mul_le_mul_left x h; omega
/-- One step over, and somewhere a wall stands. -/
theorem a_wall (a b : Nat) (h : a < b) : ∃ x, x * x + x * a + a * b < x * x + x * b := by
  refine ⟨a * b + 1, ?_⟩
  have h1 : (a * b + 1) * (a + 1) ≤ (a * b + 1) * b := Nat.mul_le_mul_left _ h
  have h2 : (a * b + 1) * (a + 1) = (a * b + 1) * a + (a * b + 1) := Nat.mul_succ _ _
  omega

/-- The halves of a parted hole: what they can share fits into the lesser half of the long one, however roomy they
become; and a README beside p pairs asks room 2 N - p. -/
theorem halves (half room pairs : Nat) (fit : pairs ≤ half) (roomier : half < room) : pairs < room := by omega
theorem room_asked (N glow room pairs : Nat) (led : N + glow ≤ room + pairs) (out : N ≤ glow) : 2 * N - pairs ≤ room := by
  omega

/-- Lines along a long hole. Nothing ends inside, so what a piece keeps when the necks break is what ran in at the one neck
less what ran out at the other. A bead of an even ring or endless thread keeps none; a half with one neck keeps all. -/
theorem bead_keeps_none (net inn out : Int) (kept : net = inn - out) (even : inn = out) : net = 0 := by omega
theorem end_keeps_all (net inn out : Int) (kept : net = inn - out) (free_end : out = 0) : net = inn := by omega

/-- Corners less edges and so on, in five ways: a sky's cut counts 2, a handle 0, joined a + b - 2. -/
def joined (a b : Int) : Int := a + b - 2
theorem no_bridge_out_of_one_sky : joined 2 0 ≠ 2 ∧ joined 2 0 + 2 = 2 := by decide

end CheckHoles1051
#print axioms CheckHoles1051.a_wall
#print axioms CheckHoles1051.closed_side_denies_lands
