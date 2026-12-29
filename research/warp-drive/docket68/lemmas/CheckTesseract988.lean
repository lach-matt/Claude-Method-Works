/- CheckTesseract988.lean: second reader of TESSERACT-988.  Lean 4, core only.
   Marks: -1 one side of a sheet, 0 on it, 1 the other side.  h i: the height over sheet i.  Any number of ways unless
   said. -/
namespace CheckTesseract988

def IsMark (m : Int) : Prop := m = -1 ∨ m = 0 ∨ m = 1

/-- Place s lies at the edge of place t, or is t. -/
def AtEdge {ι : Type} (s t : ι → Int) : Prop := ∀ i, s i = 0 ∨ s i = t i

/-- Sheets of some width, T i to either side.  A place with its edge: on a sheet, or beyond it on one side. -/
def Wide {ι : Type} (T s h : ι → Int) : Prop :=
  ∀ i, (s i = 0 → -T i ≤ h i ∧ h i ≤ T i) ∧ (s i = 1 → T i ≤ h i) ∧ (s i = -1 → h i ≤ -T i)

/-- Our own place: on all sheets at once.  It is a box. -/
def Ours {ι : Type} (T h : ι → Int) : Prop := ∀ i, -T i ≤ h i ∧ h i ≤ T i

/-- The piece s of that box, with its edge. -/
def Piece {ι : Type} (T s h : ι → Int) : Prop :=
  ∀ i, (-T i ≤ h i ∧ h i ≤ T i) ∧ (s i = 1 → h i = T i) ∧ (s i = -1 → h i = -T i)

/-- With sheets of some width our own place is the tesseract, and every other place touches it along its own piece and
nowhere
    else: the depth's two along a cube, the open rooms at a corner.  Nothing is turned round. -/
theorem starts_on_its_piece {ι : Type} (T s h : ι → Int) (_wide : ∀ i, 0 < T i) (hs : ∀ i, IsMark (s i)) :
    (Wide T s h ∧ Ours T h) ↔ Piece T s h := by
  constructor
  · intro ⟨w, o⟩ i
    have a := w i
    have b := o i
    exact ⟨b, fun e => by have := a.2.1 e; omega, fun e => by have := a.2.2 e; omega⟩
  · intro p
    refine ⟨fun i => ?_, fun i => (p i).1⟩
    have a := p i
    have b := hs i
    exact ⟨fun _ => a.1, fun e => by have := a.2.1 e; omega, fun e => by have := a.2.2 e; omega⟩

/-- Thin sheets and a box of half-width N round us: the piece s crosses the place s at one spot, the piece's own
middle. -/
theorem crosses_at_one_spot {ι : Type} (N : Int) (s h : ι → Int) (hs : ∀ i, IsMark (s i))
    (piece : ∀ i, (s i = 1 → h i = N) ∧ (s i = -1 → h i = -N)) (place : ∀ i, s i = 0 → h i = 0)
        : ∀ i, h i = N * s i := by
  intro i
  rcases hs i with a | a | a
  · rw [(piece i).2 a, a]; omega
  · rw [place i a, a]; omega
  · rw [(piece i).1 a, a]; omega

/-- The partner: place s goes with the piece whose corners are the single ways (i, e) in s.  It keeps the order. -/
theorem partner_keeps_order {ι : Type} (s t : ι → Int) :
    (∀ i e, e ≠ 0 → s i = e → t i = e) ↔ AtEdge s t := by
  constructor
  · intro H i
    by_cases z : s i = 0
    · exact Or.inl z
    · exact Or.inr (H i (s i) z rfl).symm
  · intro H i e ne se
    rcases H i with a | a
    · omega
    · omega

/-- A smooth turn that keeps three sheets keeps all: A is the turn's table (A i j = - A j i), and it leaves three ways
alone. -/
theorem three_sheets_stop_turns (A : Nat → Nat → Int) (turn : ∀ i j, A i j = -A j i)
    (kept : ∀ i, A i 0 = 0 ∧ A i 1 = 0 ∧ A i 2 = 0) : ∀ i < 4, ∀ j < 4, A i j = 0 := by
  intro i hi j hj
  have a := kept i
  have b := kept j
  have c := turn i j
  have d := turn 3 3
  have : j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 := by omega
  have : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by omega
  rcases ‹j = 0 ∨ _› with r | r | r | r <;> rcases ‹i = 0 ∨ _› with q | q | q | q <;> subst r <;> subst q <;> omega

/-- If every field turns (sign b on the one side, -b on the other), hand times signs is the same in every room: any
one room
    tells the middle's whole number. -/
theorem every_room_tells (e1 e2 e3 e4 b1 b2 b3 b4 : Int) (h1 : e1 = 1 ∨ e1 = -1) (h2 : e2 = 1 ∨ e2 = -1)
    (h3 : e3 = 1 ∨ e3 = -1) (h4 : e4 = 1 ∨ e4 = -1) :
    (e1 * e2 * e3 * e4) * ((e1 * b1) * (e2 * b2) * (e3 * b3) * (e4 * b4)) = b1 * b2 * b3 * b4 := by
  rcases h1 with a | a <;> rcases h2 with b | b <;> rcases h3 with c | c <;> rcases h4 with d | d <;> subst a <;>
      subst b <;>
    subst c <;> subst d <;> grind

/-- Each of the sixteen cut waves is alone in its shell with its mirrors.  A = (aw, ax, ay, az) says along which axes
it is cut
    (aw: in/out); w x y z are the powers of any wave of the same shell that is odd and even in the same of our three
    ways. -/
theorem alone_in_its_shell (aw ax ay az w x y z : Nat) (hw : aw ≤ 1) (hx : x % 2 = ax) (hy : y % 2 = ay)
    (hz : z % 2 = az)
    (shell : w + x + y + z = aw + ax + ay + az) : w = aw ∧ x = ax ∧ y = ay ∧ z = az := by
  omega

/-- Four sheets, any two of which cross once, may all meet at three places: x = 0, y = 0, w = 0, x + y + z³ - z = 0.
    On the first with the last there is one y for each z, and all are nought together at z = -1, 0, 1. -/
theorem pairs_once_four_thrice : (∀ z : Int, ∃ y, 0 + y + (z * z * z - z) = 0 ∧ ∀ v, 0 + v + (z * z * z - z)
    = 0 → v = y) ∧
    (∀ z : Int, 0 + 0 + (z * z * z - z) = 0 ↔ z = -1 ∨ z = 0 ∨ z = 1) := by
  constructor
  · intro z
    exact ⟨-(z * z * z - z), by omega, fun v h => by omega⟩
  · intro z
    constructor
    · intro h
      have k : z * ((z - 1) * (z + 1)) = 0 := by
        have : z * ((z - 1) * (z + 1)) = z * z * z - z := by grind
        omega
      rcases Int.mul_eq_zero.mp k with a | a
      · exact Or.inr (Or.inl a)
      · rcases Int.mul_eq_zero.mp a with b | b
        · exact Or.inr (Or.inr (by omega))
        · exact Or.inl (by omega)
    · intro h
      rcases h with a | a | a <;> subst a <;> decide

/-- In empty room the three tides add up to nought, so they are never all of one sign. -/
theorem no_room_and_no_knot_in_empty_room (a b c : Int) (h : a + b + c = 0) :
    ¬ (0 < a ∧ 0 < b ∧ 0 < c) ∧ ¬ (a < 0 ∧ b < 0 ∧ c < 0) := by omega

end CheckTesseract988
