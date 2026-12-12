import Std

/-! CH08.PROP005. Two horizontal letters, no terminal V. -/

namespace Primorial.BirthBands

def wait (x : Nat) : Nat → Nat
  | 0 => x
  | n+1 => 4 * wait x n + 1

/-- The numerators 2 and 4 encode AC and CA by their first letter. -/
def checkPair (t b : Nat) : List (Nat × Nat × Nat) :=
  let x := wait 1 t
  let y := (b*x - 1)/3
  let z := wait y ((38-t)%27)
  let u := ((6-b)*z - 1)/3
  if 3*y+1 = b*x ∧ 3*u+1 = (6-b)*z then [(t,b,u%3)] else []

def rows : Nat → List (Nat × Nat × Nat)
  | 0 => []
  | n+1 => rows n ++ (checkPair (n%27+1) 2 ++ checkPair (n%27+1) 4)

theorem legal_rows :
    rows 27 = [(1,2,2),(6,4,2),(10,2,1),(15,4,1),(19,2,0),(24,4,0)] := by
  decide

theorem repeat_rows (n : Nat) : rows (27+n) = rows 27 ++ rows n := by
  induction n with
  | zero => simp [rows]
  | succ n ih =>
    have h : (27+n)%27 = n%27 := by omega
    rw [← Nat.add_assoc, rows, ih, h, List.append_assoc, rows.eq_2 n]

def hits (n r : Nat) := ((rows n).filter fun a => a.2.2 == r).length

theorem partial_block :
    (hits 11 0, hits 11 1, hits 11 2) = (0,1,2) ∧
    (hits 27 0, hits 27 1, hits 27 2) = (2,2,2) := by
  decide

theorem count_blocks (m r : Nat) :
    hits (11+27*m) r = m * hits 27 r + hits 11 r := by
  induction m with
  | zero => simp
  | succ m ih =>
    have h : 11+27*(m+1) = 27+(11+27*m) := by omega
    have h' (n : Nat) : hits (27+n) r = hits 27 r + hits n r := by
      simp only [hits, repeat_rows n, List.filter_append, List.length_append]
    rw [h, h', ih, Nat.succ_mul]
    omega

theorem counts (m : Nat) :
    (hits (11+27*m) 0, hits (11+27*m) 1, hits (11+27*m) 2) =
      (2*m, 2*m+1, 2*m+2) := by
  have h := partial_block
  simp only [Prod.mk.injEq] at h
  simp only [count_blocks]
  rcases h with ⟨⟨a,b,c⟩,d,e,f⟩
  rw [a,b,c,d,e,f,Nat.mul_comm m 2]
  simp

end Primorial.BirthBands

#print axioms Primorial.BirthBands.legal_rows
#print axioms Primorial.BirthBands.repeat_rows
#print axioms Primorial.BirthBands.partial_block
#print axioms Primorial.BirthBands.count_blocks
#print axioms Primorial.BirthBands.counts
