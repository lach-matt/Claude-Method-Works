/- CheckHomeMap1067.lean -- second reader of HOMEMAP-1067 (XH). Core Lean 4, no library. -/
namespace CheckHomeMap1067

def dot (x y : List Int) : Int := (x.zipWith (· * ·) y).foldl (· + ·) 0
def corners : List (List Int) :=
  [0, 1].flatMap fun a => [0, 1].flatMap fun b => [0, 1].flatMap fun c => [0, 1].map fun d => [a, b, c, d]
/-- Four square waves that tie all four angles; the table is its own turned-over table, and four times its own inverse. -/
def tied : List (List Int) := [[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]
/-- The state of the room at corner u: where its angles stand, in quarter turns. -/
def state (u : List Int) : List Int := tied.map fun n => dot n u % 4
/-- Sixteen rooms stand round one crossing, and only twelve states are among them ... -/
theorem twelve_seen : (corners.map state).eraseDups.length = 12 := by decide
/-- ... though the ring has sixteen lowest places (four angles in quarter turns). -/
def quarters : List (List Int) :=
  [0, 1, 2, 3].flatMap fun a => [0, 1, 2, 3].flatMap fun b => [0, 1, 2, 3].flatMap fun c => [0, 1, 2, 3].map fun d => [a, b, c, d]
set_option maxRecDepth 20000 in
theorem sixteen_there : (quarters.filter fun t => tied.all fun n => dot n t % 4 == 0).length = 16 := by decide
/-- Three waves a turn on our way: three states, two of them seen round one crossing. -/
theorem three_there_two_seen : ([0, 1, 2].filter fun t : Int => 3 * t % 3 == 0).length = 3 ∧ ([0, 1].map fun u : Int => u % 3).eraseDups.length = 2 := by decide

/-- One bend in four rooms round a crossing (kk: bend squared; kx, ky, xx, yy, xy: products of the slope and the two steps): the steps are square to each other. -/
theorem crossing_is_square (kk kx ky xx yy xy : Int) (h1 : kk = kk + 2 * kx + xx) (h2 : kk = kk + 2 * ky + yy)
    (h3 : kk = kk + 2 * kx + 2 * ky + 2 * xy + xx + yy) : xy = 0 := by omega
/-- Two sheets side by side, both pushing outward: the room between would need its slope over nought and under it. -/
theorem no_second (s p q : Int) (hp : 0 < p) (hq : 0 < q) (h1 : s = p) (h2 : s = -q) : False := by omega

/-- Box g that a family of waves carries at our place, heights over nought: - (-1)^(sum n) (2 sum n^4 - |n|^4), sign only. -/
def sum4 (n : List Int) : Int := (n.map fun x => x * x * x * x).foldl (· + ·) 0
def sq (n : List Int) : Int := (n.map fun x => x * x).foldl (· + ·) 0
def par (n : List Int) : Int := if (n.foldl (· + ·) 0) % 2 == 0 then 1 else -1
def box (n : List Int) : Int := -(par n) * (2 * sum4 n - sq n * sq n)
theorem single_right : 0 < box [1,0,0,0] := by decide
theorem pair_none : box [1,1,0,0] = 0 := by decide
theorem triple_wrong : box [1,1,1,0] < 0 := by decide
theorem four_right : 0 < box [1,1,1,1] := by decide

/-- The map's kinds with a sign told: only our field's turn carries it, 12; all four carry it, 15. -/
def signs : List Int := [-1, 0, 1]
def places : List (List Int) :=
  signs.flatMap fun a => signs.flatMap fun b => signs.flatMap fun c => signs.map fun d => [a, b, c, d]
def off (n : List Int) : Int := (n.drop 1).foldl (fun s x => s + x * x) 0
def hand (n : List Int) : Int := n.foldl (fun s x => if x == 0 then s else s * x) 1
theorem nothing_turned : (places.map fun n => (n.headD 0 * n.headD 0, off n)).eraseDups.length = 8 := by decide
theorem ours_carries_it : (places.map fun n => (n.headD 0 * n.headD 0, off n, n.headD 0)).eraseDups.length = 12 := by decide
theorem all_carry_it : (places.map fun n => (n.headD 0 * n.headD 0, off n, hand n)).eraseDups.length = 15 := by decide

end CheckHomeMap1067
