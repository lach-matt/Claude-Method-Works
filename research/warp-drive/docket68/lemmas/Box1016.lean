/- BOX-1016: what values in four directions settle of a field in eight.  Lean core only.
   box_1016.py --lean checks it, and that eight false copies of it are refused. -/
namespace Box1016

/-! 1. A wave shut in across two ways is a thing with weight along the free way.  w: swings, k: waves a metre along the
    free way, u: swings at which it can't run (the cut-off), all with light's speed 1. -/

/-- What someone on the free way reads off swings and wave alone is the cut-off, whoever moves. -/
theorem weight_from_swings (w k u : Int) (h : w * w = k * k + u * u) : w * w - k * k = u * u := by omega

/-! 2. One hidden way: field and slope on the sheet settle every further slope, so the field beside it. -/

/-- A wave law with one hidden way gives each slope from the one two steps before. -/
theorem two_values_settle_one_way (q : Nat → Int) (s t : Nat → Int)
    (hs : ∀ n, s (n + 2) = q n * s n) (ht : ∀ n, t (n + 2) = q n * t n)
    (h0 : s 0 = t 0) (h1 : s 1 = t 1) : ∀ n, s n = t n ∧ s (n + 1) = t (n + 1) := by
  intro n
  induction n with
  | zero => exact ⟨h0, h1⟩
  | succ n ih => exact ⟨ih.2, by rw [hs n, ht n, ih.1]⟩

/-- Two hidden ways or more: x² - y² obeys the law (its two bends cancel), is nought at our place with all its slopes,
    and isn't nought beside it.  So field and slope no longer settle it. -/
def saddle (x y : Int) : Int := x * x - y * y
theorem saddle_keeps_the_law (x y : Int) :
    (saddle (x + 1) y + saddle (x - 1) y - 2 * saddle x y) + (saddle x (y + 1) + saddle x (y - 1) - 2 * saddle x y) = 0 := by
  unfold saddle; grind
theorem saddle_unseen : saddle 0 0 = 0 ∧ saddle 1 0 - saddle (-1) 0 = 0 ∧ saddle 0 1 - saddle 0 (-1) = 0 ∧ saddle 2 1 = 3 := by
  decide

/-- In four hidden ways the free numbers at order n are (n+1)²: products of n letters out of four, less the law's own.
    Six times the count: (n+1)(n+2)(n+3) less (n-1)n(n+1). -/
theorem free_numbers_in_four_ways (n : Int) :
    (n + 1) * (n + 2) * (n + 3) - (n - 1) * n * (n + 1) = 6 * ((n + 1) * (n + 1)) := by grind

/-! 3. Two hidden shapes of four ways, rolled up, with one list and one strength at every place, and unlike.
    A wave there is a row of four whole numbers w x y z that is in the net; its weight squared is
    (a w² + b x² + c y² + d z²)/12, for any four sizes a b c d.  s = 9 gives the one net, s = 3 the other (mod 12). -/

/-- The net: (s - S) v is nought mod 12, S as in the page; s = 3 or s = 9 (that is -3).  A minus is told as 11 times. -/
def net (s w x y z : Nat) : Bool :=
  Nat.beq ((s * w + 11 * (x + y + z)) % 12) 0 && Nat.beq ((w + s * x + y + 11 * z) % 12) 0 &&
  Nat.beq ((w + 11 * x + s * y + z) % 12) 0 && Nat.beq ((w + x + 11 * y + s * z) % 12) 0
def one (s w x y z : Nat) : Nat := cond (net s w x y z) 1 0
/-- a letter with its sign turned, mod 12 -/
def g (n : Nat) : Nat := 12 - n
/-- How many of the eight choices of signs for x y z lie in the net.  (All four signs turned: in the net as before.) -/
def signs (s w x y z : Nat) : Nat :=
  one s w x y z + one s w x y (g z) + one s w x (g y) z + one s w x (g y) (g z) +
  one s w (g x) y z + one s w (g x) y (g z) + one s w (g x) (g y) z + one s w (g x) (g y) (g z)
def all7 (f : Nat → Bool) : Bool := f 0 && f 1 && f 2 && f 3 && f 4 && f 5 && f 6
/-- For every four sizes of the letters (mod 12, sign aside: 0 to 6) both nets have as many waves.  The weight hangs on
    the letters' sizes only, whatever a b c d are: so one list of weights, each as often. -/
theorem same_list : (all7 fun w => all7 fun x => all7 fun y => all7 fun z =>
    Nat.beq (signs 3 w x y z) (signs 9 w x y z)) = true := by decide +kernel

/-- weight squared times 12 for the sizes 1, 7, 13, 19 -/
def sq (v : Int × Int × Int × Int) : Int := v.1 * v.1 + 7 * (v.2.1 * v.2.1) + 13 * (v.2.2.1 * v.2.2.1) + 19 * (v.2.2.2 * v.2.2.2)
def add (u v : Int × Int × Int × Int) : Int × Int × Int × Int := (u.1 + v.1, u.2.1 + v.2.1, u.2.2.1 + v.2.2.1, u.2.2.2 + v.2.2.2)
def inNet (s : Int) (v : Int × Int × Int × Int) : Bool :=
  (s * v.1 - v.2.1 - v.2.2.1 - v.2.2.2) % 12 == 0 && (v.1 + s * v.2.1 + v.2.2.1 - v.2.2.2) % 12 == 0 &&
  (v.1 - v.2.1 + s * v.2.2.1 + v.2.2.2) % 12 == 0 && (v.1 + v.2.1 - v.2.2.1 + s * v.2.2.2) % 12 == 0
def I9 : List Int := [-9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
def I3 : List Int := [-3, -2, -1, 0, 1, 2, 3]
def I2 : List Int := [-2, -1, 0, 1, 2]
/-- all waves of the net s with weight squared n (enough room for n up to 8: w² ≤ 96, 7x² ≤ 96, 13y² ≤ 96, 19z² ≤ 96) -/
def waves (s n : Int) : List (Int × Int × Int × Int) :=
  (I9.flatMap fun w => I3.flatMap fun x => I2.flatMap fun y => I2.map fun z => (w, x, y, z)).filter
    fun v => sq v == 12 * n && inNet s v
/-- pairs of waves of weight² 4 and 8 that join to a wave of weight² 8 -/
def joins (s : Int) : Nat :=
  ((waves s 4).flatMap fun u => (waves s 8).filter fun v => sq (add u v) == 96).length
/-- As many waves of each weight, and yet they join unlike: the two shapes are unlike, and the joining tells. -/
theorem same_waves_join_unlike :
    (waves 3 4).length = (waves (-3) 4).length ∧ (waves 3 8).length = (waves (-3) 8).length ∧ joins 3 ≠ joins (-3) := by
  decide +kernel

/-! 4. How three waves join gives the angle between two hidden ways: three weights, one corner. -/
theorem corner_from_three_weights (a b c d : Int) :
    ((a + c) * (a + c) + (b + d) * (b + d)) - (a * a + b * b) - (c * c + d * d) = 2 * (a * c + b * d) := by grind

/-! 5. A product measured is a product: strength over room. -/
theorem only_the_quotient (g room t k : Int) (h : g = k * room) : t * g = k * (t * room) := by
  subst h; grind

end Box1016
