/- POLEFIELDS-1011: the exact steps on ends of light's lines, steps and families (Lean core only, nothing imported).
   Whole numbers throughout: charges in sixths, lines in steps. -/
namespace PoleFields1011

/-- Light as a field of its own: what leaves each face of a cube is its run round the rim. Then nothing leaves the whole,
    whatever else the field is tied to. (Twelve edges, six faces.) -/
theorem own_light_never_ends (a b c d e f g h i j k l x y : Int)
    (hx : x = (a + b - c - d) + (-e - f + g + h) + (e + i - a - j))
    (hy : y = (f + k - b - i) + (c + l - k - g) + (d + j - h - l)) : x + y = 0 := by omega

/-- If light's turning closes on itself after N, each face may drop whole turns n. What leaves is then a whole number of N:
    ends can be there, in equal steps. -/
theorem closing_light_ends_in_steps (N out rims : Int) (n : List Int) (closed : rims = 0)
    (h : out = rims + N * n.sum) : ∃ s : Int, out = N * s := ⟨n.sum, by rw [h, closed]; omega⟩

/-- Sums over n places. -/
def rsum : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => rsum n f + f n
def dsum (n : Nat) (f : Nat → Nat → Int) : Int := rsum n (fun i => rsum n (fun j => f i j))

theorem rsum_sub (n : Nat) (f g : Nat → Int) : rsum n (fun i => f i - g i) = rsum n f - rsum n g := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [rsum, ih]; omega
theorem rsum_add (n : Nat) (f g : Nat → Int) : rsum n (fun i => f i + g i) = rsum n f + rsum n g := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [rsum, ih]; omega
theorem rsum_zero (n : Nat) : rsum n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [rsum, ih]; omega
theorem rsum_swap (n m : Nat) (f : Nat → Nat → Int) :
    rsum n (fun i => rsum m (fun j => f i j)) = rsum m (fun j => rsum n (fun i => f i j)) := by
  induction n with
  | zero => simp only [rsum, rsum_zero]
  | succ n ih => simp only [rsum, ih, rsum_add]

/-- What two turnings a, b leave when done in either order, on the diagonal. -/
def comm (_ : Nat) (a b : Nat → Nat → Int) (i j : Nat) : Int := a i j * b j i - b i j * a j i
/-- If light is what other turnings leave, its charges over any full set of kinds add up to nought. -/
theorem turned_charges_sum_to_nought (n : Nat) (a b : Nat → Nat → Int) :
    dsum n (fun i j => comm n a b i j) = 0 := by
  have e : dsum n (fun i j => b i j * a j i) = dsum n (fun i j => a i j * b j i) := by
    unfold dsum; rw [rsum_swap]
    have : ∀ j i, b i j * a j i = a j i * b i j := fun j i => Int.mul_comm _ _
    simp only [this]
  have s : dsum n (fun i j => comm n a b i j) = dsum n (fun i j => a i j * b j i) - dsum n (fun i j => b i j * a j i) := by
    unfold dsum comm; simp only [rsum_sub]
  rw [s, e]; omega

/-- A family's hypercharges, in sixths: nought in sum. -/
theorem family_sums_to_nought : 6 * 1 + 3 * (-4) + 3 * 2 + 2 * (-3) + 1 * 6 = (0 : Int) := by decide
/-- Six quark hands all have one sixth: a turning that leaves colour and the weak force alone would need nought there. -/
theorem not_beside_the_known_forces (y : Int) (h : 6 * y = 0) : y ≠ 1 := by omega

def family : List Int := [1, 1, 1, 1, 1, 1, -4, -4, -4, 2, 2, 2, -3, -3, 6]
def insert' (x : Int) : List Int → List Int
  | [] => [x]
  | y :: l => if x ≤ y then x :: y :: l else y :: insert' x l
def merge : List Int → List Int
  | [] => []
  | x :: l => insert' x (merge l)
def four : List Int := [1, 1, 1, -3]
/-- rows of four: with the weak pair alike, and turned round with the right-hand pair (3 up, 3 down) -/
def fourtwotwo : List Int := four ++ four ++ four.map (fun x => 3 - x) ++ four.map (fun x => -3 - x)
/-- 4-2-2 holds just the known family and one hand more, without charge: the neutrino's other hand. -/
theorem family_and_the_other_hand : merge (fourtwotwo) = merge (0 :: family) := by decide
def five : List Int := [2, 2, 2, -3, -3]
def pairs : List Int → List Int
  | [] => []
  | x :: l => l.map (fun y => -(x + y)) ++ pairs l
theorem five_and_ten_need_no_hand_more : merge (five ++ pairs five) = merge family := by decide
/-- Charge in thirds: three colours share what one lepton has. -/
theorem thirds (quark lepton : Int) (h : 3 * quark + lepton = 0) (l : lepton = -1 * 3) : quark = 1 := by omega

/-- Steps of the least pole. a: lines in steps; the row's entries have to be whole. 4-2-2: half of a is whole. -/
theorem two_steps (a r : Int) (h : a = 2 * r) : a % 2 = 0 := by omega
theorem three_steps (a x : Int) (h : 3 * x = 2 * a) : a % 3 = 0 := by omega
theorem one_step_for_five : ∃ a c : Int, a = 1 ∧ c + a + 0 * a = 0 := ⟨1, -1, rfl, by decide⟩

/-- In D directions a charge for light's lines has a skin of two, one way off it, and fills the rest. -/
theorem five_of_eight (D fills : Int) (h : D = 8) (s : fills + 2 + 1 = D) : fills = 5 := by omega
/-- All three parts turned round turn the number's sign; two leave it. -/
theorem all_turned (a b c : Int) : (-a) * (-b) * (-c) = -(a * b * c) := by
  simp [Int.neg_mul, Int.mul_neg]
theorem two_turned (a b c : Int) : (-a) * (-b) * c = a * b * c := by simp [Int.neg_mul, Int.mul_neg]

/-- North and south: both signs turn with the pointer, so a charge times a pole doesn't. -/
theorem sign_is_the_pairs (q g : Int) : (-q) * (-g) = q * g := by simp [Int.neg_mul, Int.mul_neg]

/-- Which premise says more. -/
structure World where
  turned : Bool
  ends : Bool
  steps : Bool
  first : turned = true → ends = true      -- the theorem on turnings
  dirac : ends = true → steps = true       -- Dirac's
theorem turned_gives_all (w : World) (h : w.turned = true) : w.ends = true ∧ w.steps = true :=
  ⟨w.first h, w.dirac (w.first h)⟩
theorem ends_say_less : ∃ w : World, w.ends = true ∧ w.turned = false :=
  ⟨⟨false, true, true, by decide, by decide⟩, rfl, rfl⟩
theorem steps_say_least : ∃ w : World, w.steps = true ∧ w.ends = false :=
  ⟨⟨false, false, true, by decide, by decide⟩, rfl, rfl⟩
end PoleFields1011
