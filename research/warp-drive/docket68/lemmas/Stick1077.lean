/- Item 1077, K. Core Lean only. What carries weight in STICK-1077.md and is finite.
   Words: a line has two ends, a start (+1) and an end (-1). Surplus: starts less ends in a place. -/
namespace Stick1077

/-- What a line adds to a sky in which both its ends lie, and in which only its start lies. -/
inductive Line | within | leaves
def count : Line → Int | .within => 1 + (-1) | .leaves => 1
def surplus (L : List Line) : Int := (L.map count).foldr (· + ·) 0
def leaving (L : List Line) : Int := (L.map (fun l => match l with | .within => (0:Int) | .leaves => 1)).foldr (· + ·) 0

/-- A sky's charge is the number of its lines that run out of it. -/
theorem charge_is_what_leaves (L : List Line) : surplus L = leaving L := by
  induction L with
  | nil => rfl
  | cons l t ih => cases l <;> simp [surplus, leaving, count] at * <;> omega

/-- So a sky that no line can leave has as much plus as minus. -/
theorem closed_sky_is_even (L : List Line) (h : ∀ l ∈ L, l = .within) : surplus L = 0 := by
  induction L with
  | nil => rfl
  | cons l t ih =>
    have h1 := h l (by simp)
    have h2 := ih (fun m hm => h m (by simp [hm]))
    subst h1; simp [surplus, count] at *; omega

/-- Light kept to its plane: what the hole has too much is the number of our lines that run to it.
    Once our side has let go there is none; so it has no surplus of ours. -/
theorem let_go_is_even (surplusOfHole ourLinesIntoIt : Int) (gauss : surplusOfHole = ourLinesIntoIt)
    (letGo : ourLinesIntoIt = 0) : surplusOfHole = 0 := by omega
theorem surplus_keeps_our_side (surplusOfHole ourLinesIntoIt : Int) (gauss : surplusOfHole = ourLinesIntoIt)
    (s : surplusOfHole ≠ 0) : ourLinesIntoIt ≠ 0 := by omega

/-- One surplus, two like planes. Here it bears p of the weight w and lets go: p < w. There n's push is a/b of ours: its
    pull is p·√(a/b), and the slope past it 1 + 2a/b times as steep. Squared and cleared: it never holds there. -/
theorem lets_go_here_never_holds_there (p w a b : Nat) (hb : 0 < b) (go : p < w) :
    ¬ ((w * w) * ((b + 2 * a) * (b + 2 * a)) ≤ (p * p) * (a * b)) := by
  intro h
  have h1 : p * p ≤ w * w := Nat.mul_le_mul (Nat.le_of_lt go) (Nat.le_of_lt go)
  have h2 : (p * p) * (a * b) ≤ (w * w) * (a * b) := Nat.mul_le_mul_right _ h1
  have h3 : a * b < (b + 2 * a) * (b + 2 * a) := by
    have e : (b + 2 * a) * (b + 2 * a) = b * b + 4 * (a * b) + 4 * (a * a) := by grind
    have : 0 < b * b := Nat.mul_pos hb hb
    omega
  have h4 : 0 < w * w := by
    have : 0 < w := by omega
    exact Nat.mul_pos this this
  have h5 := Nat.mul_lt_mul_of_pos_left h3 h4
  omega

/-- A README with every sign turned has the turned surplus; an even one stays even. So «inverse» as a list of turned
    signs and «inverse» as more of one sign are two things. -/
def over (R : List Int) : Int := R.foldr (· + ·) 0
theorem turned_surplus (R : List Int) : over (R.map (fun s => -s)) = - over R := by
  induction R with
  | nil => rfl
  | cons s t ih => simp [over] at *; omega
theorem even_stays_even (R : List Int) (h : over R = 0) : over (R.map (fun s => -s)) = 0 := by
  rw [turned_surplus, h]; rfl

/-- Drawn in and drawn back alike: nothing is kept. Kept is just what the stuff there takes up. -/
theorem kept_is_what_is_lost (gainIn lossOut heat : Int) (book : lossOut = gainIn + heat) : lossOut - gainIn = heat := by omega

/-- Our rope of f weights helps and doesn't do it: whatever f ≤ 1 (here f = m/n), the hole still asks at least its own
    weight of n's plane. Paces as y/z ≤ 1: 1 - f(1 - x) ≥ x. -/
theorem a_rope_that_lets_go_is_never_enough (m n y z : Nat) (f : m ≤ n) (x : y ≤ z) :
    n * y + m * (z - y) ≤ n * z := by
  have h1 : m * (z - y) ≤ n * (z - y) := Nat.mul_le_mul_right _ f
  have h2 : n * y + n * (z - y) = n * z := by rw [← Nat.mul_add]; congr 1; omega
  omega

end Stick1077
