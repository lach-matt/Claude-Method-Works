/- HomeMap1067.lean -- item 1067, H. Core Lean 4, no library. Four fields that are angles: rooms, map, one sheet.
   Second reader: CheckHomeMap1067.lean. `rooms` counts rests on one ring; with counts of 1 and 2 all show round one crossing. -/
namespace HomeMap1067

/-- One bend k in every room: a slope that only falls and is k or -k takes two values at most, so one sheet at most. -/
theorem one_sheet (k a b c : Int) (ha : a = k ∨ a = -k) (hb : b = k ∨ b = -k) (hc : c = k ∨ c = -k) :
    ¬ (a > b ∧ b > c) := by omega

/-- Two unlike rooms in turn, bends j and k: three sheets in a row are too many. -/
theorem two_sheets_at_most (j k a b c d : Int) (ha : a = j ∨ a = -j) (hb : b = k ∨ b = -k)
    (hc : c = j ∨ c = -j) (hd : d = k ∨ d = -k) : ¬ (a > b ∧ b > c ∧ c > d) := by omega

/-- and two do stand, if the outer rooms bend harder. -/
theorem two_sheets_can : (2 : Int) > 1 ∧ (1 : Int) > -2 := by decide

/-- One net of half turns: a room is home for the hill if every count times it is a whole number of turns. -/
def halves : List (List Int) :=
  [0, 1].flatMap fun a => [0, 1].flatMap fun b => [0, 1].flatMap fun c => [0, 1].map fun d => [a, b, c, d]
def dot (x y : List Int) : Int := (x.zipWith (· * ·) y).foldl (· + ·) 0
def rooms (Q : List (List Int)) : Nat := (halves.filter fun x => Q.all fun n => dot n x % 2 == 0).length
theorem all_home : rooms [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]] = 1 := by decide
theorem all_two_sided : rooms [[2,0,0,0],[0,2,0,0],[0,0,2,0],[0,0,0,2]] = 16 := by decide
theorem ours_home_walls_not : rooms [[1,0,0,0],[0,2,0,0],[0,0,2,0],[0,0,0,2]] = 8 := by decide
theorem pairs_alone_leave_two : rooms [[1,1,0,0],[1,-1,0,0],[0,0,1,1],[0,0,1,-1],[0,1,1,0]] = 2 := by decide

/-- The 24 waves of pairs carry none of the box g: twice the sum of fourth powers is the square of the length squared. -/
def signs : List Int := [-1, 0, 1]
def waves : List (List Int) :=
  signs.flatMap fun a => signs.flatMap fun b => signs.flatMap fun c => signs.map fun d => [a, b, c, d]
def sq (n : List Int) : Int := (n.map fun x => x * x).foldl (· + ·) 0
def four (n : List Int) : Int := (n.map fun x => x * x * x * x).foldl (· + ·) 0
theorem pairs_carry_no_g :
    (waves.filter fun n => sq n == 2).length = 24 ∧ (waves.filter fun n => sq n == 2).all fun n => 2 * four n == sq n * sq n := by decide
theorem singles_do : (waves.filter fun n => sq n == 1).all fun n => 2 * four n > sq n * sq n := by decide

/-- The map: 81 places. All home leaves 16 kinds, the walls alike 8; the turned hand makes 15 of the 8. -/
def sized (n : List Int) : List Int := n.map fun x => x * x
def off (n : List Int) : Int := (n.drop 1).foldl (fun s x => s + x * x) 0
def ours (n : List Int) : Int := (n.headD 0) * (n.headD 0)
def hand (n : List Int) : Int := n.foldl (fun s x => if x == 0 then s else s * x) 1
theorem places : waves.length = 81 := by decide
theorem kinds_home : (waves.map sized).eraseDups.length = 16 := by decide
theorem regions_stay_eight : (waves.map fun n => (ours n, off n)).eraseDups.length = 8 := by decide
theorem with_the_hand : (waves.map fun n => (ours n, off n, hand n)).eraseDups.length = 15 := by decide
theorem with_our_side_told : (waves.map fun n => (n.headD 0, off n)).eraseDups.length = 12 := by decide
theorem eight_rooms_of_each_hand :
    ((waves.filter fun n => sq n == 4).filter fun n => hand n == 1).length = 8 ∧
    ((waves.filter fun n => sq n == 4).filter fun n => hand n == -1).length = 8 := by decide

end HomeMap1067
