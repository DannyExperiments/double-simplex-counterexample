import Std

namespace Simplex

def shifts : List Nat := [1, 2, 4, 8, 15]
def masks : List Nat := [0, 1, 3, 7, 5]

def pairing (a b : Nat) : Nat :=
  ((List.range 4).filter fun i => a.testBit i && b.testBit i).length % 2

theorem maskFixesSign :
    (masks.zip shifts).all (fun (a, s) => pairing a s == 0) = true := by
  decide

theorem pairSigns :
    (masks.zip shifts).all (fun (a, s) =>
      (masks.zip shifts).all (fun (b, t) =>
        s == t || (pairing a t + pairing b s) % 2 == 1)) = true := by
  decide

theorem triangleFreeShifts :
    shifts.all (fun s => shifts.all fun t => !(shifts.contains (Nat.xor s t))) = true := by
  decide

theorem fiveCycle :
    [(0, 1), (1, 3), (3, 7), (7, 15), (15, 0)].all
      (fun (u, v) => shifts.contains (Nat.xor u v)) = true := by
  decide

#print axioms maskFixesSign
#print axioms pairSigns
#print axioms triangleFreeShifts
#print axioms fiveCycle

end Simplex
