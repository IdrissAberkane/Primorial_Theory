import Std

/-! CH09.PROP007, CH09.THM014, CH09.COR005. -/
namespace Primorial.OrthogonalLaunch

theorem local_growth (next current prev older B C : Nat)
    (births : next ≥ current + B + C) (hB : B = prev) (hC : C ≥ older) :
    next ≥ current + prev + older := by
  omega

theorem surplus (next current prev older B C : Nat)
    (births : next ≥ current + B + C) (hB : B = prev) (hC : C ≥ older) :
    next = current + prev + older + (C - older) + (next - (current + B + C)) := by
  omega

/-- For nonempty words, keep the compulsory first V implicit.
    Record the completed runs in chronological order and the last run separately. -/
def launch (hs : List Nat) (a : Nat) : List Nat × Nat :=
  (hs.map (fun h => 1+h), hs.sum + a)

def spent (us : List Nat) : Nat := (us.map (fun u => u-1)).sum

def decode (us : List Nat) (y : Nat) : List Nat × Nat :=
  (us.map (fun u => u-1), y - spent us)

theorem read_back (hs : List Nat) (a : Nat) :
    decode (launch hs a).1 (launch hs a).2 = (hs,a) := by
  simp [decode, spent, launch, List.map_map, Function.comp_def, Nat.add_comm]

theorem x_step (hs : List Nat) (a : Nat) :
    launch hs (a+1) = ((launch hs a).1, (launch hs a).2 + 1) := by
  simp [launch, Nat.add_assoc]

theorem v_step (hs : List Nat) (a : Nat) :
    launch (hs ++ [a]) 0 = ((launch hs a).1 ++ [1+a], (launch hs a).2) := by
  simp [launch]

theorem lower_face (hs : List Nat) (a : Nat) :
    (launch hs a).2 = spent (launch hs a).1 ↔ a = 0 := by
  simp [launch, spent, List.map_map, Function.comp_def, Nat.add_comm]

def steps {α : Type} (R : α → α) : Nat → α → α
  | 0, x => x
  | n+1, x => R (steps R n x)

theorem steps_add {α : Type} (R : α → α) (m n : Nat) (x : α) :
    steps R (m+n) x = steps R n (steps R m x) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Nat.add_succ, steps, ih, steps]

theorem ternary {α : Type} (R : α → α) (k : Nat) (x : α) :
    steps R (3^(k+1)) x = steps R (3^k) (steps R (3^k) (steps R (3^k) x)) := by
  have split : 3^(k+1) = 3^k + 3^k + 3^k := by rw [Nat.pow_succ]; omega
  rw [split, steps_add, steps_add]

#print axioms local_growth
#print axioms surplus
#print axioms read_back
#print axioms x_step
#print axioms v_step
#print axioms lower_face
#print axioms steps_add
#print axioms ternary

end Primorial.OrthogonalLaunch
