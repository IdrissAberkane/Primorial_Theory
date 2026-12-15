import Std

/-! CH09. The original two-direction construction:
    legal waits, the charge, and an exact list of the plans under a cap. -/
namespace Primorial.Mountain

/-- After n vertical steps, u mod 3 has fallen by n. -/
def rise (u : Int) : Nat → Int
  | 0 => u
  | n+1 => 4 * rise u n - 1

theorem clock (u : Int) (n : Nat) :
    rise u n % 3 = (u - (n : Int)) % 3 := by
  induction n with
  | zero => simp [rise]
  | succ n ih =>
    rw [rise, Int.natCast_succ]
    omega

/-- The required input trit is a = 0 for A or a = 1 for C. -/
def first (u a : Int) : Nat := ((u-a) % 3).toNat

theorem first_range (u a : Int) : first u a < 3 := by
  unfold first
  omega

theorem waits (u a : Int) (n : Nat) :
    rise u n % 3 = a % 3 ↔ ∃ j : Nat, n = first u a + 3*j := by
  rw [clock]
  unfold first
  constructor
  · intro h
    exact ⟨n / 3, by omega⟩
  · rintro ⟨j,h⟩
    omega

theorem recover (u a : Int) (j : Nat) : (first u a + 3*j)/3 = j := by
  have := first_range u a
  omega

theorem charge (q j m n t w : Nat) (hq : n < q) (ht : t < 3)
    (hw : w ≤ 2*j + 3*m) :
    1 + w + (t + 3*n) ≤ 3*q + 2*j + 3*m := by
  omega

/-- The arithmetic launch isometry is an input. Truncating at q
    legal launches gives one output in every target class. -/
theorem one_launch (q b : Nat) (hb : b < q) (y : Nat → Nat)
    (iso : ∀ i j, y i % q = y j % q → i % q = j % q) :
    ∃ i, i < q ∧ y i % q = b ∧ ∀ j, j < q → y j % q = b → j = i := by
  let row := (List.range q).map (fun i => y i % q)
  have simple : row.Nodup := by
    unfold row List.Nodup
    rw [List.pairwise_map]
    exact List.nodup_range.imp_of_mem (by
      intro i j hi hj ne eq
      apply ne
      have h := iso i j eq
      rwa [Nat.mod_eq_of_lt (List.mem_range.mp hi), Nat.mod_eq_of_lt (List.mem_range.mp hj)] at h)
  have filled : b ∈ row := by
    apply Classical.byContradiction
    intro miss
    have nd : (b :: row).Nodup := List.nodup_cons.mpr ⟨miss,simple⟩
    have sub : b :: row ⊆ List.range q := by
      intro c hc
      apply List.mem_range.mpr
      rcases List.mem_cons.mp hc with heq | hm
      · exact heq.symm ▸ hb
      · obtain ⟨i,_,rfl⟩ := List.mem_map.mp hm
        exact Nat.mod_lt _ (by omega)
    have h := nd.length_le_of_subset sub
    simp [row] at h; omega
  obtain ⟨i,hi,hy⟩ := List.mem_map.mp filled
  have hlt := List.mem_range.mp hi
  refine ⟨i,hlt,hy,?_⟩
  intro j hj hjy
  have h := iso j i (hjy.trans hy.symm)
  rwa [Nat.mod_eq_of_lt hj, Nat.mod_eq_of_lt hlt] at h

/-- One step is the exact relation 3*(out-c) = m*(in-c).
    Pair (2,0) gives A. Pair (4,1) gives C. -/
inductive Pure (m c : Nat) : Nat → Nat → Nat → Prop
  | nil (u) : Pure m c 0 u u
  | cons (a n z) : Pure m c n (m*a + c) z → Pure m c (n+1) (3*a + c) z

theorem immediate (m c n a : Nat) : Pure m c n (3^n*a + c) (m^n*a + c) := by
  induction n generalizing a with
  | zero => simp only [Nat.pow_zero,Nat.one_mul]; exact .nil _
  | succ n ih =>
    rw [Nat.pow_succ', Nat.mul_assoc,Nat.pow_succ,Nat.mul_assoc]
    apply Pure.cons
    rw [Nat.mul_left_comm m]
    exact ih (m*a)

/-- The final direction costs no free budget. Each earlier direction
    has a packet count and costs two plus three per packet. -/
inductive Plan
  | last (a : Bool)
  | more (a : Bool) (j : Nat) (tail : Plan)
  deriving DecidableEq

open Plan

def cost : Plan → Nat
  | last _ => 0
  | more _ j p => 2 + 3*j + cost p

def packet : Plan → Plan
  | last a => last a
  | more a j p => more a (j+1) p

theorem packet_inj (p q : Plan) (h : packet p = packet q) : p = q := by
  cases p <;> cases q <;> simp_all [packet]

theorem free_iff (p : Plan) : cost p = 0 ↔ ∃ a, p = last a := by
  cases p with
  | last a => simp [cost]
  | more a j p =>
    simp [cost]

def finals : List Plan := [last false, last true]

def grow (xs ys : List Plan) : List Plan :=
  (xs.map (more false 0) ++ xs.map (more true 0)) ++ ys.map packet

theorem sole (p : Plan) : p ∈ finals ↔ cost p = 0 := by
  rw [free_iff]
  cases p with
  | last a => cases a <;> simp [finals]
  | more a j p => simp [finals]

theorem last_in (xs ys : List Plan) (a : Bool) :
    last a ∈ grow xs ys ↔ last a ∈ ys := by
  simp [grow]
  constructor
  · rintro ⟨p,hp,h⟩
    have := packet_inj p (last a) h
    exact this ▸ hp
  · exact fun h => ⟨last a,h,rfl⟩

theorem no_packet (xs ys : List Plan) (a : Bool) (p : Plan) :
    more a 0 p ∈ grow xs ys ↔ p ∈ xs := by
  have no (q : Plan) : packet q ≠ more a 0 p := by
    cases q <;> simp [packet]
  cases a <;> simp_all [grow]

theorem with_packet (xs ys : List Plan) (a : Bool) (j : Nat) (p : Plan) :
    more a (j+1) p ∈ grow xs ys ↔ more a j p ∈ ys := by
  simp [grow]
  constructor
  · rintro ⟨q,hq,h⟩
    have := packet_inj q (more a j p) h
    exact this ▸ hq
  · exact fun h => ⟨more a j p,h,rfl⟩

theorem mapped {xs : List Plan} (h : xs.Nodup) (f : Plan → Plan)
    (inj : ∀ a b, f a = f b → a = b) : (xs.map f).Nodup := by
  unfold List.Nodup at *
  rw [List.pairwise_map]
  exact h.imp (fun {a b} hne he => hne (inj a b he))

theorem grow_nodup (xs ys : List Plan) (hx : xs.Nodup) (hy : ys.Nodup) :
    (grow xs ys).Nodup := by
  unfold grow
  rw [List.nodup_append,List.nodup_append]
  refine ⟨⟨mapped hx _ ?_, mapped hx _ ?_, ?_⟩, mapped hy _ packet_inj, ?_⟩
  · simp
  · simp
  · intro a ha b hb
    obtain ⟨p,_,rfl⟩ := List.mem_map.mp ha
    obtain ⟨q,_,rfl⟩ := List.mem_map.mp hb
    simp
  · intro a ha b hb
    obtain ⟨q,_,rfl⟩ := List.mem_map.mp hb
    rcases List.mem_append.mp ha with h | h <;>
      obtain ⟨p,_,rfl⟩ := List.mem_map.mp h <;> cases q <;> simp [packet]

def plans : Nat → List Plan
  | 0 => finals
  | 1 => finals
  | 2 => grow finals finals
  | n+3 => grow (plans (n+1)) (plans n)

theorem no_repetition : ∀ n : Nat, (plans n).Nodup
  | 0 => by decide
  | 1 => by decide
  | 2 => by decide
  | n+3 => grow_nodup _ _ (no_repetition (n+1)) (no_repetition n)

theorem inventory : ∀ (n : Nat) (p : Plan), p ∈ plans n ↔ cost p ≤ n
  | 0,p => by rw [plans,sole]; omega
  | 1,p => by
    rw [plans,sole]
    cases p <;> simp [cost] <;> omega
  | 2,last a => by rw [plans,last_in,sole,cost]; decide
  | 2,more a 0 p => by rw [plans,no_packet,sole,cost]; omega
  | 2,more a (j+1) p => by rw [plans,with_packet,sole,cost,cost]; omega
  | n+3,last a => by rw [plans,last_in,inventory n,cost]; omega
  | n+3,more a 0 p => by rw [plans,no_packet,inventory (n+1),cost]; omega
  | n+3,more a (j+1) p => by rw [plans,with_packet,inventory n,cost,cost]; omega

theorem recurrence (n : Nat) :
    (plans (n+3)).length = 2 * (plans (n+1)).length + (plans n).length := by
  rw [plans]
  simp [grow]
  omega

def fib : Nat → Int
  | 0 => 0
  | 1 => 1
  | n+2 => fib (n+1) + fib n

def lower (n : Nat) : Int := 4 * fib n + 2 * (-1)^n

theorem lower_rec (n : Nat) : lower (n+3) = 2 * lower (n+1) + lower n := by
  unfold lower
  rw [fib.eq_3 (n+1), fib.eq_3 n, Int.pow_succ, Int.pow_succ, Int.pow_succ]
  omega

theorem size : ∀ n : Nat, ((plans n).length : Int) = lower n
  | 0 => by decide
  | 1 => by decide
  | 2 => by decide
  | n+3 => by
    rw [recurrence, Int.natCast_add, Int.natCast_mul, size (n+1), size n, lower_rec]
    rfl

theorem fibonacci (n : Nat) :
    ((plans n).length : Int) = 4 * fib n + 2 * (-1)^n := size n

#print axioms waits
#print axioms charge
#print axioms one_launch
#print axioms immediate
#print axioms no_repetition
#print axioms inventory
#print axioms fibonacci

#print axioms first_range
end Primorial.Mountain
