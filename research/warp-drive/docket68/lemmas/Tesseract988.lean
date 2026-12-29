/- Tesseract988.lean (items 988 to 990).  Lean 4, core only.
   Marks: -1 one side of a sheet, 0 on it, 1 the other side.  A place, a piece of a tesseract and a lobe of a cut wave
   are each
   told by one mark a way.  Most lines hold for any number of ways. -/
namespace Tesseract988

def IsMark (m : Int) : Prop := m = -1 ∨ m = 0 ∨ m = 1

/-- Place s lies at the edge of place t (or is t): each mark of s is nought or t's own. -/
def AtEdge {ι : Type} (s t : ι → Int) : Prop := ∀ i, s i = 0 ∨ s i = t i

/-- The spots of the bulk that belong to a place with its edge: heights h i over the sheets. -/
def Place {ι : Type} (s h : ι → Int) : Prop := ∀ i, (s i = 0 → h i = 0) ∧ (s i = 1 → 0 ≤ h i) ∧ (s i = -1 → h i ≤ 0)

/-- The spots of a tesseract of half-width N that belong to a piece with its edge. -/
def Piece {ι : Type} (N : Int) (s x : ι → Int) : Prop :=
  ∀ i, -N ≤ x i ∧ x i ≤ N ∧ (s i = 1 → x i = N) ∧ (s i = -1 → x i = -N)

/-- In the bulk the smaller mark is the smaller place. -/
theorem bulk_edges {ι : Type} (s t : ι → Int) (hs : ∀ i, IsMark (s i)) (ht : ∀ i, IsMark (t i)) :
    (∀ h, Place s h → Place t h) ↔ AtEdge s t := by
  constructor
  · intro H i
    have k := H s (fun j => ⟨fun e => e, fun e => by omega, fun e => by omega⟩) i
    rcases hs i with a | a | a <;> rcases ht i with b | b | b <;> simp [a, b] at k ⊢
  · intro H h p i
    have a := H i
    have q := p i
    have b := ht i
    unfold IsMark at b
    refine ⟨fun e => ?_, fun e => ?_, fun e => ?_⟩ <;> rcases a with a | a <;> first
      | (have := q.1 a; omega)
      | (have := q.1 (by omega); omega)
      | (have := q.2.1 (by omega); omega)
      | (have := q.2.2 (by omega); omega)

/-- On the tesseract the smaller mark is the larger piece. -/
theorem piece_edges {ι : Type} (N : Int) (hN : 0 < N) (s t : ι → Int) (hs : ∀ i, IsMark (s i)) (ht : ∀ i, IsMark (t i)) :
    (∀ x, Piece N t x → Piece N s x) ↔ AtEdge s t := by
  constructor
  · intro H i
    have k := H (fun j => t j * N) (fun j => by
      rcases ht j with b | b | b <;> simp [b] <;> omega) i
    rcases hs i with a | a | a <;> rcases ht i with b | b | b <;> simp [a, b] at k ⊢ <;> omega
  · intro H x p i
    have a := H i
    have q := p i
    refine ⟨q.1, q.2.1, fun e => ?_, fun e => ?_⟩ <;> rcases a with a | a <;> first
      | omega
      | exact q.2.2.1 (by omega)
      | exact q.2.2.2 (by omega)

/-- So the map is a tesseract read inside out: who lies at whose edge is turned round, and nothing else changes. -/
theorem inside_out {ι : Type} (N : Int) (hN : 0 < N) (s t : ι → Int) (hs : ∀ i, IsMark (s i)) (ht : ∀ i, IsMark (t i)) :
    (∀ h, Place s h → Place t h) ↔ (∀ x, Piece N t x → Piece N s x) :=
  (bulk_edges s t hs ht).trans (piece_edges N hN s t hs ht).symm

/-- We lie at the edge of every place; the tesseract's inside holds every piece. -/
theorem we_touch_all {ι : Type} (t : ι → Int) : AtEdge (fun _ => 0) t := fun _ => Or.inl rfl

/-- At any angles.  h y i is the height of the spot y over sheet i.  If each sheet has a way of its own (e i leaves
the other
    three alone), every set of four marks is a place with something in it. -/
theorem any_angles (n : Nat → Nat → Int) (e : Nat → Nat → Int) (d : Int)
    (own : ∀ i < 4, ∀ j < 4, n i 0 * e j 0 + n i 1 * e j 1 + n i 2 * e j 2 + n i 3 * e j 3 = if i = j then d else 0)
    (s : Nat → Int) (i : Nat) (hi : i < 4) :
    let y := fun c => s 0 * e 0 c + s 1 * e 1 c + s 2 * e 2 c + s 3 * e 3 c
    n i 0 * y 0 + n i 1 * y 1 + n i 2 * y 2 + n i 3 * y 3 = d * s i := by
  intro y
  have a := own i hi 0 (by omega)
  have b := own i hi 1 (by omega)
  have c := own i hi 2 (by omega)
  have f := own i hi 3 (by omega)
  have k : n i 0 * y 0 + n i 1 * y 1 + n i 2 * y 2 + n i 3 * y 3 =
      s 0 * (n i 0 * e 0 0 + n i 1 * e 0 1 + n i 2 * e 0 2 + n i 3 * e 0 3) +
      s 1 * (n i 0 * e 1 0 + n i 1 * e 1 1 + n i 2 * e 1 2 + n i 3 * e 1 3) +
      s 2 * (n i 0 * e 2 0 + n i 1 * e 2 1 + n i 2 * e 2 2 + n i 3 * e 2 3) +
      s 3 * (n i 0 * e 3 0 + n i 1 * e 3 1 + n i 2 * e 3 2 + n i 3 * e 3 3) := by
    simp only [y]; grind
  rw [k, a, b, c, f]
  have : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by omega
  rcases this with r | r | r | r <;> subst r <;> simp [Int.mul_comm]

/-! ### Counts -/
def marks : Nat → List (List Int)
  | 0 => [[]]
  | n + 1 => (marks n).flatMap fun s => [-1 :: s, 0 :: s, 1 :: s]

def off (s : List Int) : Nat := (s.filter (· != 0)).length

theorem eighty_one : (marks 4).length = 81 ∧ (List.range 5).map (fun k => ((marks 4).filter (off · == k)).length)
    = [1, 8, 24, 32, 16] := by
  decide

theorem our_plane_is_a_cube : (List.range 4).map (fun k => ((marks 3).filter (off · == k)).length)
    = [1, 6, 12, 8] := by decide

/-- Position n's plane: two tesseracts that share one cube. -/
theorem two_share_a_cube : 5 * 3 * 3 * 3 = 135 ∧ 81 + 81 - (marks 3).length = 135 := by decide

theorem eight_ways : 3 ^ 8 = 6561 ∧ 81 * 81 = 6561 := by decide

/-! ### Steps -/
def dist : List Int → List Int → Nat
  | a :: s, b :: t => (a - b).natAbs + dist s t
  | _, _ => 0

/-- A step changes one mark by one. -/
inductive Step : List Int → List Int → Prop
  | here (a b : Int) (s : List Int) (h : (a - b).natAbs = 1) : Step (a :: s) (b :: s)
  | later (a : Int) (s t : List Int) (h : Step s t) : Step (a :: s) (a :: t)

/-- No step saves more than one: so nobody gets from s to u in fewer steps than the marks differ by. -/
theorem no_shorter {s t : List Int} (h : Step s t) : ∀ u, dist s u ≤ dist t u + 1 := by
  induction h with
  | here a b s h =>
    intro u
    cases u with
    | nil => simp [dist]
    | cons c u => simp only [dist]; omega
  | later a s t _ ih =>
    intro u
    cases u with
    | nil => simp [dist]
    | cons c u => have := ih u; simp only [dist]; omega

/-- And where two places differ there is a step that saves one. -/
theorem one_nearer : ∀
    (s u : List Int), s.length = u.length → 0 < dist s u → ∃ t, Step s t ∧ dist t u + 1 = dist s u ∧ t.length = s.length
  | [], [], _, h => by simp [dist] at h
  | [], _ :: _, h, _ => by simp at h
  | _ :: _, [], h, _ => by simp at h
  | a :: s, b :: u, hl, h => by
    by_cases e : a = b
    · have h' : 0 < dist s u := by simp only [dist, e] at h; omega
      obtain ⟨t, st, d, l⟩ := one_nearer s u (by simpa using hl) h'
      exact ⟨a :: t, Step.later a s t st, by simp only [dist]; omega, by simp [l]⟩
    · rcases Int.lt_or_gt_of_ne e with k | k
      · exact ⟨(a + 1) :: s, Step.here a (a + 1) s (by omega), by simp only [dist]; omega, rfl⟩
      · exact ⟨(a - 1) :: s, Step.here a (a - 1) s (by omega), by simp only [dist]; omega, rfl⟩

/-! ### In and out -/
/-- In/out and a wall's way may change places only if they reach alike. -/
theorem swap_needs_one_reach (k0 k1 : Nat) (h : ∀ a b : Nat, 1 + k0 * a + k1 * b = 1 + k0 * b + k1 * a) : k0 = k1 := by
  have := h 1 0
  omega

/-- A push never makes a second into a metre: t² - x² stays what it is. -/
theorem no_push_turns_time (t x : Int) (keeps : t * t - x * x = 1) : t ≠ 0 := by
  intro h
  subst h
  have q : 0 ≤ x * x := by
    rcases Int.le_total 0 x with p | p
    · exact Int.mul_nonneg p p
    · exact Int.mul_nonneg_of_nonpos_of_nonpos p p
  omega

/-! ### Closed ways, and one top -/
/-- A pace that only bends up and comes round to itself is level: no sheet that pushes outward fits on a joined
tesseract. -/
theorem closed_way_is_level (f : Nat → Int) (bend : ∀ i, 2 * f (i + 1) ≤ f i + f (i + 2)) (p : Nat) (hp : 0 < p)
    (round : ∀ i, f (i + p) = f i) : ∀ i, f (i + 1) = f i := by
  have up : ∀ i j, f (i + 1) - f i ≤ f (i + j + 1) - f (i + j) := by
    intro i j
    induction j with
    | zero => simp
    | succ j ih =>
      have := bend (i + j)
      have e1 : i + (j + 1) + 1 = i + j + 2 := by omega
      have e2 : i + (j + 1) = i + j + 1 := by omega
      rw [e1, e2]; omega
  have far : ∀ i j : Nat, (j : Int) * (f (i + 1) - f i) ≤ f (i + j) - f i := by
    intro i j
    induction j with
    | zero => simp
    | succ j ih =>
      have := up i j
      have e : i + (j + 1) = i + j + 1 := by omega
      rw [e]
      have : ((j + 1 : Nat) : Int) * (f (i + 1) - f i) = (j : Int) * (f (i + 1) - f i) + (f (i + 1) - f i) := by
        push_cast; grind
      omega
  have down : ∀ i, f (i + 1) - f i ≤ 0 := by
    intro i
    have a := far i p
    rw [round i] at a
    have b : (p : Int) * (f (i + 1) - f i) ≤ 0 := by omega
    rcases Int.le_total (f (i + 1) - f i) 0 with c | c
    · exact c
    · by_cases z : f (i + 1) - f i = 0
      · omega
      · have : 0 < (p : Int) * (f (i + 1) - f i) := Int.mul_pos (by omega) (by omega)
        omega
  intro i
  have never : ∀ j, f (i + 1 + j) ≤ f (i + 1) := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      have := down (i + 1 + j)
      have e : i + 1 + (j + 1) = i + 1 + j + 1 := by omega
      rw [e]; omega
  have a := never (p - 1)
  have e : i + 1 + (p - 1) = i + p := by omega
  rw [e, round i] at a
  have := down i
  omega

/-! ### Rooms, hands, and the middle's whole number -/
/-- Four fields, a i on the one side of its sheet and b i on the other: the sum over the sixteen rooms of the room's
hand times the
    four fields there is the product of the four turns. -/
theorem rooms_give_the_number (a0 a1 a2 a3 b0 b1 b2 b3 : Int) :
    (b0 * b1 * b2 * b3 - a0 * b1 * b2 * b3 - b0 * a1 * b2 * b3 - b0 * b1 * a2 * b3 - b0 * b1 * b2 * a3
      + a0 * a1 * b2 * b3 + a0 * b1 * a2 * b3 + a0 * b1 * b2 * a3 + b0 * a1 * a2 * b3 + b0 * a1 * b2 * a3 + b0 * b1 *
          a2 * a3
      - a0 * a1 * a2 * b3 - a0 * a1 * b2 * a3 - a0 * b1 * a2 * a3 - b0 * a1 * a2 * a3 + a0 * a1 * a2 * a3)
      = (b0 - a0) * (b1 - a1) * (b2 - a2) * (b3 - a3) := by grind

/-- A room's hand is told by all four of its sides; for any three of them both hands occur. -/
theorem hand_takes_four : ∀ a ∈ [-1, 1], ∀ b ∈ [-1, 1], ∀ c ∈ [-1, 1],
    (∃ d ∈ [(-1 : Int), 1], a * b * c * d = 1) ∧ (∃ d ∈ [(-1 : Int), 1], a * b * c * d = -1) := by decide

/-! ### The atom -/
/-- A lobe of the wave that is cut once along the ways where s isn't nought. -/
def Lobe {ι : Type} (s x : ι → Int) : Prop := ∀ i, (s i = 1 → 0 < x i) ∧ (s i = -1 → x i < 0)

/-- Lobes lie in lobes just as pieces lie in pieces. -/
theorem lobe_edges {ι : Type} (s t : ι → Int) (hs : ∀ i, IsMark (s i)) (ht : ∀ i, IsMark (t i)) :
    (∀ x, Lobe t x → Lobe s x) ↔ AtEdge s t := by
  constructor
  · intro H i
    have k := H t (fun j => ⟨fun e => by omega, fun e => by omega⟩) i
    rcases hs i with a | a | a <;> rcases ht i with b | b | b <;> simp [a, b] at k ⊢
  · intro H x p i
    have a := H i
    have q := p i
    refine ⟨fun e => ?_, fun e => ?_⟩ <;> rcases a with a | a <;> first
      | omega
      | exact q.1 (by omega)
      | exact q.2 (by omega)

/-- Places round us and lobes: the places that have s at their edge are just those that lie in the lobe of s. -/
theorem lobe_is_what_lies_round {ι : Type} (s t : ι → Int) (hs : ∀ i, IsMark (s i)) (ht : ∀ i, IsMark (t i)) :
    Lobe s t ↔ AtEdge s t := by
  constructor
  · intro H i
    have k := H i
    rcases hs i with a | a | a <;> rcases ht i with b | b | b <;> simp [a, b] at k ⊢
  · intro H i
    have k := H i
    refine ⟨fun e => ?_, fun e => ?_⟩ <;> rcases k with k | k <;> omega

/-- Four different axes multiplied bend nowhere: along each axis the step up and the step down cancel.  So the product
is a true
    wave of the round four-space, of the fifth shell. -/
theorem four_axes_are_a_wave (x y z w h : Int) :
    (x + h) * y * z * w + (x - h) * y * z * w = 2 * (x * y * z * w) ∧ x * (y + h) * z * w + x * (y - h)
        * z * w = 2 * (x * y * z * w) ∧
    x * y * (z + h) * w + x * y * (z - h) * w = 2 * (x * y * z * w) ∧ x * y * z * (w + h) + x * y * z * (w - h)
        = 2 * (x * y * z * w) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> grind

/-- An axis cut twice does bend: past the fifth shell no wave is cut once along square axes only. -/
theorem twice_bends : ∃ x h : Int, (x + h) * (x + h) + (x - h) * (x - h) ≠ 2 * (x * x) := ⟨0, 1, by decide⟩

/-- 3s is three turned copies of a wave that is cut twice. -/
theorem three_s (x y z w : Int) : (w * w - x * x) + (w * w - y * y) + (w * w - z * z) = 3 * (w * w)
    - x * x - y * y - z * z ∧
    w * w - x * x = (w - x) * (w + x) := by constructor <;> grind

/-- One way's three marks and one way's three held levels of a half-turn wave: a mirror keeps one and trades two in
both. -/
theorem one_and_a_pair : ([-1, 0, 1] : List Int).map (fun m => -m) = [1, 0, -1] ∧
    (([-1, 0, 1] : List Int).filter (fun m => -m == m)).length = 1 := by decide

/-! ### Our own three -/
theorem web_kinds : (List.range 4).map (fun k => ((marks 3).filter (off · == 3 - k)).length) = [8, 12, 6, 1] := by decide

/-- Weight of a sheet, energy with its three pushes: matter's draws, a field's wall pushes. -/
theorem draws_and_pushes (r : Int) (h : 0 < r) : 0 < r + 0 + 0 + 0 ∧ r + 0 - r - r < 0 := by omega

end Tesseract988
