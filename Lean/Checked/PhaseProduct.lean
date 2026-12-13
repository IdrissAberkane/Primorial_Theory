import Std

/- ACV · Pascal and Muhammad at common height. Lean 4.36.0, Std only.
   Part I incorporates the clock and word-fibre proofs of ACV_Haar. -/
namespace ACV
set_option autoImplicit false
set_option maxHeartbeats 800000

def q (k : Nat) : Int := 3^k
def Same (k : Nat) (a x : Int) : Prop := q k ∣ x-a

theorem qp (k : Nat) : 0 < q k := Int.pow_pos (by decide)
theorem qs (k : Nat) : q (k+1) = q k * 3 := Int.pow_succ 3 k
theorem castQ (k : Nat) : q k = ((3^k : Nat) : Int) := by
  simp [q, Int.natCast_pow]

theorem self (k : Nat) (x : Int) : Same k x x := by simp [Same]
theorem flip {k : Nat} {a x : Int} (h : Same k a x) : Same k x a := by
  obtain ⟨t,ht⟩ := h
  exact ⟨-t, by grind⟩
theorem join {k : Nat} {a b c : Int} (h : Same k a b) (g : Same k b c) :
    Same k a c := by
  obtain ⟨t,ht⟩ := h
  obtain ⟨u,hu⟩ := g
  exact ⟨t+u, by grind⟩
theorem lower {k l : Nat} {a x : Int} (le : l ≤ k) (h : Same k a x) :
    Same l a x := by
  apply Int.dvd_trans _ h
  rw [castQ, castQ, Int.ofNat_dvd]
  exact Nat.pow_dvd_pow 3 le

/- 1. The clock. A block of 3^k ticks moves forward by exactly
   one new trit, independently of the starting phase. -/
def V (x : Int) : Int := 4*x+1
def tick : Nat → Int → Int
  | 0, x => x
  | n+1, x => V (tick n x)

theorem plus (m n : Nat) (x : Int) :
    tick (m+n) x = tick n (tick m x) := by
  induction n with
  | zero => rfl
  | succ n ih => change V (tick (m+n) x) = V (tick n (tick m x))
                 rw [ih]

theorem triple (d x : Int) :
    let f := fun y : Int => y + d*(3*y+1)
    f (f (f x)) = x + 3*d*(1+3*d+3*d*d)*(3*x+1) := by
  dsimp
  grind

theorem clock (k : Nat) :
    ∃ c : Int, c%3=1 ∧ ∀ x, tick (3^k) x = x + q k*c*(3*x+1) := by
  induction k with
  | zero =>
    refine ⟨1, rfl, fun x => ?_⟩
    change 4*x+1 = x+1*1*(3*x+1)
    omega
  | succ k ih =>
    obtain ⟨c,hc,h⟩ := ih
    let d := q k*c
    refine ⟨c*(1+3*d+3*d*d), ?_, fun x => ?_⟩
    · rw [show c*(1+3*d+3*d*d)=c+3*(c*d+c*d*d) by grind]
      omega
    · rw [qs, Nat.pow_succ, show 3^k*3=3^k+3^k+3^k by omega, plus, plus, h, h, h]
      have ht := triple (q k*c) x
      dsimp [d] at *
      grind

theorem jump (k n : Nat) (x : Int) :
    ∃ t : Int, tick (3^k*n) x - x = q k * (n + 3*t) := by
  obtain ⟨c,hc,h⟩ := clock k
  induction n with
  | zero => exact ⟨0, by simp [tick]⟩
  | succ n ih =>
    obtain ⟨t,ht⟩ := ih
    rw [Nat.mul_succ, plus, h, Int.natCast_succ]
    have eq : c=1+3*(c/3) := by omega
    let y := tick (3^k*n) x
    refine ⟨t+c/3+c*y, ?_⟩
    have d : c*(3*y+1)=1+3*(c/3+c*y) := by grind
    change y+q k*c*(3*y+1)-x=_
    change y-x=_ at ht
    rw [Int.mul_assoc, d]
    grind

theorem period (k p : Nat) (x : Int) :
    Same k x (tick p x) ↔ 3^k ∣ p := by
  induction k with
  | zero => simp [Same,q]
  | succ k ih =>
    constructor
    · intro h
      obtain ⟨n,rfl⟩ := ih.mp (lower (Nat.le_succ k) h)
      obtain ⟨t,ht⟩ := jump k n x
      unfold Same at h
      rw [qs, ht, Int.mul_dvd_mul_iff_left (Int.ne_of_gt (qp k))] at h
      rw [Nat.pow_succ]
      exact Nat.mul_dvd_mul_left _ (show 3 ∣ n by omega)
    · rintro ⟨n,rfl⟩
      obtain ⟨t,ht⟩ := jump (k+1) n x
      exact ⟨_,ht⟩

theorem cover (k : Nat) (x a : Int) :
    ∃ n : Nat, n < 3^k ∧ Same k (tick n x) a := by
  induction k with
  | zero => exact ⟨0, by decide, by simp [Same,q]⟩
  | succ k ih =>
    obtain ⟨n,hn,z,hz⟩ := ih
    let j := (z%3).toNat
    have hj : (j:Int)=z%3 := by unfold j; omega
    have hj' : j ≤ 2 := by omega
    obtain ⟨t,ht⟩ := jump k j (tick n x)
    refine ⟨n+3^k*j, ?_, ?_⟩
    · have hle := Nat.mul_le_mul_left (3^k) hj'
      rw [Nat.pow_succ]
      omega
    · rw [plus]
      have he : z=(j:Int)+3*(z/3) := by omega
      refine ⟨z/3-t, ?_⟩
      rw [qs]
      calc
        _ = (a-tick n x)-(tick (3^k*j) (tick n x)-tick n x) := by omega
        _ = _ := by rw [hz,ht]; grind

theorem noPeriod {p : Nat} (h : ∀ k : Nat, 3^k ∣ p) : p=0 := by
  apply Classical.byContradiction
  intro hp
  have := Nat.le_of_dvd (Nat.pos_of_ne_zero hp) (h p)
  have := Nat.lt_pow_self (n:=p) (a:=3) (by decide)
  omega

/- 2. Legal words. Take preimages of output cylinders one letter at a time. -/
inductive Letter where | A | C | V
abbrev Word := List Letter
def cost : Letter → Nat
  | .V => 0
  | _ => 1
def depth : Word → Nat
  | [] => 0
  | l::w => cost l + depth w
def step : Letter → Int → Int → Prop
  | .V, x, y => y=V x
  | .A, x, y => 3*y=2*x-1
  | .C, x, y => 3*y=4*x-1
def Run : Word → Int → Int → Prop
  | [], x, y => y=x
  | l::w, x, y => ∃ z, step l x z ∧ Run w z y
def legal (w : Word) (x : Int) := ∃ y, Run w x y
def Out (w : Word) (k : Nat) (a x : Int) :=
  ∃ y, Run w x y ∧ Same k a y
def Cell (k : Nat) (P : Int → Prop) := ∃ r, ∀ x, P x ↔ Same k r x

theorem oddQ (k : Nat) : q k % 2 = 1 := by
  induction k with
  | zero => rfl
  | succ k ih => rw [qs]; omega

theorem cancel2 (k : Nat) (z : Int) : q k ∣ 2*z ↔ q k ∣ z := by
  constructor
  · rintro ⟨t,ht⟩
    have ho := oddQ k
    have he : t=2*(t/2) := by
      have hh : (2*z)%2=(q k)%2*(t%2)%2 := by rw [ht, ← Int.mul_emod]
      rw [ho] at hh
      omega
    refine ⟨t/2, ?_⟩
    rw [he] at ht
    grind
  · rintro ⟨t,ht⟩
    exact ⟨2*t,by grind⟩

theorem twice (k : Nat) (b : Int) : Cell k (fun x => Same k b (2*x)) := by
  have ho := oddQ k
  let r := b*((q k+1)/2)
  have he : 2*r-b=q k*b := by
    have hh : 2*((q k+1)/2)=q k+1 := by omega
    unfold r
    grind
  have hr : Same k b (2*r) := ⟨b,he⟩
  refine ⟨r, fun x => ?_⟩
  have hc : Same k (2*r) (2*x) ↔ Same k r x := by
    unfold Same
    rw [show 2*x-2*r=2*(x-r) by grind, cancel2]
  exact ⟨fun h => hc.mp (join (flip hr) h), fun h => join hr (hc.mpr h)⟩

theorem four (k : Nat) (b : Int) : Cell k (fun x => Same k b (4*x)) := by
  obtain ⟨u,hu⟩ := twice k b
  obtain ⟨r,hr⟩ := twice k u
  refine ⟨r,fun x => ?_⟩
  change Same k b (4*x) ↔ Same k r x
  rw [show 4*x=2*(2*x) by omega]
  exact (hu (2*x)).trans (hr x)

theorem splitX (k : Nat) (a z : Int) :
    (∃ y, 3*y=z-1 ∧ Same k a y) ↔ Same (k+1) (3*a+1) z := by
  constructor
  · rintro ⟨y,hy,t,ht⟩
    exact ⟨t,by rw [qs]; grind⟩
  · rintro ⟨t,ht⟩
    rw [qs] at ht
    exact ⟨a+q k*t,by grind,t,by omega⟩

theorem pull (l : Letter) (k : Nat) (a : Int) :
    Cell (cost l+k) (fun x => ∃ y, step l x y ∧ Same k a y) := by
  cases l with
  | A =>
    simp only [cost, Nat.add_comm 1, step, splitX]
    exact twice (k+1) (3*a+1)
  | C =>
    simp only [cost, Nat.add_comm 1, step, splitX]
    exact four (k+1) (3*a+1)
  | V =>
    obtain ⟨r,hr⟩ := four k (a-1)
    simp only [cost, Nat.zero_add, step, exists_eq_left]
    refine ⟨r,fun x => ?_⟩
    rw [← hr]
    change Same k a (V x) ↔ Same k (a-1) (4*x)
    unfold Same V
    rw [show 4*x+1-a=4*x-(a-1) by omega]

theorem fibre (w : Word) (k : Nat) (a : Int) :
    Cell (depth w+k) (Out w k a) := by
  induction w with
  | nil =>
    simp only [depth, Nat.zero_add]
    exact ⟨a, fun x => by simp [Out,Run]⟩
  | cons l w ih =>
    obtain ⟨u,hu⟩ := ih
    obtain ⟨r,hr⟩ := pull l (depth w+k) u
    rw [depth, Nat.add_assoc]
    refine ⟨r,fun x => ?_⟩
    rw [← hr]
    constructor
    · rintro ⟨y,⟨z,hz,hy⟩,ha⟩
      exact ⟨z,hz,(hu z).mp ⟨y,hy,ha⟩⟩
    · rintro ⟨z,hz,h⟩
      obtain ⟨y,hy,ha⟩ := (hu z).mpr h
      exact ⟨y,⟨z,hz,hy⟩,ha⟩

theorem domain (w : Word) : Cell (depth w) (legal w) := by
  obtain ⟨r,hr⟩ := fibre w 0 0
  exact ⟨r, fun x => by simpa [Out,legal,Same,q] using hr x⟩

/- All trit phases are distinguished by legal continuations. -/
theorem witness (k : Nat) (x : Int) :
    ∃ w, depth w=k ∧ legal w x := by
  induction k generalizing x with
  | zero => exact ⟨[],rfl,x,rfl⟩
  | succ k ih =>
    have go : ∀ l y, cost l=1 → step l x y →
        ∃ w, depth w=k+1 ∧ legal w x := by
      intro l y hl hy
      obtain ⟨w,hd,z,hz⟩ := ih y
      exact ⟨l::w,by rw [depth,hl,hd,Nat.add_comm],z,y,hy,hz⟩
    by_cases h : x%3=2
    · exact go .A ((2*x-1)/3) rfl (by unfold step; omega)
    by_cases g : x%3=1
    · exact go .C ((4*x-1)/3) rfl (by unfold step; omega)
    obtain ⟨w,hd,z,hz⟩ := ih ((4*V x-1)/3)
    refine ⟨.V::.C::w,by simp [depth,cost,hd,Nat.add_comm],z,V x,rfl,
      (4*V x-1)/3,?_,hz⟩
    unfold step V
    omega

def Agree (k : Nat) (x y : Int) :=
  ∀ w, depth w ≤ k → (legal w x ↔ legal w y)

theorem readPhase (k : Nat) (x y : Int) :
    Agree k x y ↔ Same k x y := by
  constructor
  · intro h
    obtain ⟨w,hw,hx⟩ := witness k x
    obtain ⟨a,ha⟩ := domain w
    have hy := (h w (Nat.le_of_eq hw)).mp hx
    rw [← hw]
    exact join (flip ((ha x).mp hx)) ((ha y).mp hy)
  · intro h w hw
    obtain ⟨a,ha⟩ := domain w
    rw [ha,ha]
    exact ⟨fun g => join g (lower hw h),fun g => join g (flip (lower hw h))⟩

theorem quasicrystal (x : Int) :
    (∀ k y, ∃ n : Nat, n<3^k ∧ Agree k (tick n x) y) ∧
    (∀ k p n : Nat, Agree k (tick n x) (tick (n+p) x) ↔ 3^k ∣ p) ∧
    (∀ p : Nat, (∀ k, Agree k x (tick p x)) → p=0) := by
  simp only [readPhase, plus, period]
  exact ⟨fun k y => cover k x y,fun _ _ _ => trivial,fun _ h => noPeriod h⟩


/- 3. Exact endpoint labels along any repeated legal continuation. -/
theorem deterministic {w : Word} {x y z : Int} (a : Run w x y) (b : Run w x z) :
    y = z := by
  induction w generalizing x with
  | nil => simp only [Run] at *; omega
  | cons l w ih =>
    obtain ⟨u,hu,ru⟩ := a
    obtain ⟨v,hv,rv⟩ := b
    have e : u = v := by cases l <;> simp only [step] at hu hv <;> omega
    subst v
    exact ih ru rv

theorem first (w : Word) (x : Int) :
    ∃ r : Nat, r < 3^depth w ∧ legal w (tick r x) := by
  obtain ⟨b,hb⟩ := domain w
  obtain ⟨r,hr,h⟩ := cover (depth w) x b
  exact ⟨r,hr,(hb _).mpr (flip h)⟩

theorem legalGap {w : Word} {x : Int} (h : legal w x) (t : Nat) :
    legal w (tick t x) ↔ 3^depth w ∣ t := by
  obtain ⟨b,hb⟩ := domain w
  have g := (hb _).mp h
  rw [hb, ← period _ _ x]
  exact ⟨fun p => join (flip g) p,fun p => join g p⟩

theorem gap {w : Word} {x y z : Int} {t : Nat}
    (a : Run w x y) (b : Run w (tick t x) z) (k : Nat) :
    Same k y z ↔ 3^(depth w+k) ∣ t := by
  obtain ⟨r,hr⟩ := fibre w k y
  have h := (hr x).mp ⟨y,a,self k y⟩
  rw [← period _ _ x]
  constructor
  · intro g
    exact join (flip h) ((hr _).mp ⟨z,b,g⟩)
  · intro p
    obtain ⟨v,hv,g⟩ := (hr _).mpr (join h p)
    rw [deterministic hv b] at g
    exact g

def Stream (w : Word) (x : Int) (f : Nat → Int) : Prop :=
  ∀ i, Run w (tick (3^depth w*i) x) (f i)

theorem streamExists {w : Word} {x : Int} (h : legal w x) :
    ∃ f, Stream w x f :=
  Classical.axiomOfChoice (fun i => (legalGap h (3^depth w*i)).mpr ⟨i,rfl⟩ :
    ∀ i : Nat, ∃ y, Run w (tick (3^depth w*i) x) y)

theorem isometry {w : Word} {x : Int} {f : Nat → Int} (hf : Stream w x f)
    (k i d : Nat) : Same k (f i) (f (i+d)) ↔ 3^k ∣ d := by
  have h := hf (i+d)
  rw [Nat.mul_add, plus] at h
  rw [gap (hf i) h k, Nat.pow_add]
  exact ⟨Nat.dvd_of_mul_dvd_mul_left (Nat.pow_pos (by decide)),Nat.mul_dvd_mul_left _⟩

theorem tickIso (k s : Nat) (x y : Int) :
    Same k (tick s x) (tick s y) ↔ Same k x y := by
  induction s with
  | zero => rfl
  | succ s ih =>
    change q k ∣ 4*tick s y+1-(4*tick s x+1) ↔ _
    rw [show 4*tick s y+1-(4*tick s x+1)=2*(2*(tick s y-tick s x)) by omega,
      cancel2,cancel2]
    exact ih

/- Moving ticks to a later gap keeps all trit distances. -/
theorem exchange {w : Word} {x : Int} {f : Nat → Int} (hf : Stream w x f)
    (hw : 0 < depth w) (i d s k : Nat) :
    Same k (tick (s+3^depth w*d) (f i)) (tick s (f (i+d))) ↔ 3^k ∣ d := by
  rw [Nat.add_comm s, plus, tickIso]
  induction k with
  | zero => simp [Same,q]
  | succ k ih =>
    have corr : 3^k ∣ d → Same (k+1) (f i) (tick (3^depth w*d) (f i)) := by
      intro h
      rw [period, Nat.pow_succ, Nat.mul_comm (3^k)]
      exact Nat.mul_dvd_mul (by simpa using Nat.pow_dvd_pow 3 hw) h
    constructor
    · intro g
      have u := corr (ih.mp (lower (Nat.le_succ k) g))
      exact (isometry hf _ _ _).mp (join u g)
    · intro h
      have u := corr (Nat.dvd_trans (Nat.pow_dvd_pow _ (Nat.le_succ k)) h)
      exact join (flip u) ((isometry hf _ _ _).mpr h)

/- A bounded, injective list of N residues is a permutation of the entire range. -/
theorem allLabels (N : Nat) (f : Nat → Nat) (bound : ∀ i, f i < N)
    (inj : ∀ i j, i < j → j < N → f i ≠ f j) :
    ((List.range N).map f).Perm (List.range N) := by
  have nd : ((List.range N).map f).Nodup := by
    unfold List.Nodup
    rw [List.pairwise_map]
    exact List.Pairwise.imp_of_mem
      (fun {i j} _ hj h => inj i j h (List.mem_range.mp hj)) List.pairwise_lt_range
  have sub : (List.range N).map f ⊆ List.range N := by
    intro a ha
    obtain ⟨i,_,rfl⟩ := List.mem_map.mp ha
    exact List.mem_range.mpr (bound i)
  apply (List.perm_ext_iff_of_nodup nd List.nodup_range).mpr
  intro a
  refine ⟨fun h => sub h,fun h => ?_⟩
  apply Classical.byContradiction
  intro g
  have n := List.nodup_cons.mpr (And.intro g nd)
  have ss : a :: (List.range N).map f ⊆ List.range N := by
    intro t ht
    rcases List.mem_cons.mp ht with rfl|u
    · exact h
    · exact sub u
  have c := n.length_le_of_subset ss
  simp at c
  omega

def phase (k : Nat) (x : Int) := (x % q k).toNat
theorem phaseEq (k : Nat) (x y : Int) : phase k x = phase k y ↔ Same k x y := by
  have hx := Int.emod_nonneg x (Int.ne_of_gt (qp k))
  have hy := Int.emod_nonneg y (Int.ne_of_gt (qp k))
  unfold phase Same
  rw [Int.dvd_iff_emod_eq_zero, ← Int.emod_eq_emod_iff_emod_sub_eq_zero]
  omega

theorem cellPerm (k : Nat) (f : Nat → Int)
    (h : ∀ i d, i+d < 3^k → Same k (f i) (f (i+d)) → 3^k ∣ d) :
    ((List.range (3^k)).map (fun i => phase k (f i))).Perm (List.range (3^k)) := by
  apply allLabels
  · intro i
    have hp := qp k
    have hu := Int.emod_lt_of_pos (f i) hp
    rw [castQ] at hu hp
    unfold phase
    rw [castQ]
    omega
  · intro i j lt hj eq
    obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt lt)
    have le := Nat.le_of_dvd (show 0 < d by omega) (h i d hj ((phaseEq _ _ _).mp eq))
    omega

theorem exchangeCell {w : Word} {x : Int} {f : Nat → Int} (hf : Stream w x f)
    (hw : 0 < depth w) (k a S : Nat) (hs : 3^depth w*(3^k-1) ≤ S) :
    ((List.range (3^k)).map (fun i =>
      phase k (tick (S-3^depth w*i) (f (a+i))))).Perm (List.range (3^k)) := by
  apply cellPerm k (fun i => tick (S-3^depth w*i) (f (a+i)))
  intro i d hb h
  have hc := Nat.mul_le_mul_left (3^depth w) (show i+d ≤ 3^k-1 by omega)
  rw [Nat.mul_add] at hc
  rw [← Nat.add_assoc a, show S-3^depth w*i=S-3^depth w*(i+d)+3^depth w*d by
    rw [Nat.mul_add]; omega] at h
  exact (exchange hf hw (a+i) d _ k).mp h


/- 4. Actual dyadic bands. The intercept accounts for a slope exactly on
   a power-of-two boundary, where the subtracted constant matters. -/
def Band (n : Nat) (x : Int) := (2:Int)^n ≤ x ∧ x < (2:Int)^(n+1)
def height (x : Int) := x.toNat.log2

theorem bandHeight {n : Nat} {x : Int} (h : Band n x) : height x = n := by
  obtain ⟨hl,hu⟩ := h
  have hp : (0:Int) < 2^n := Int.pow_pos (by decide)
  apply (Nat.log2_eq_iff (show x.toNat ≠ 0 by omega)).mpr
  rw [← Int.ofNat_le, ← Int.ofNat_lt, Int.toNat_of_nonneg (by omega),
    Int.natCast_pow, Int.natCast_pow]
  exact ⟨hl,hu⟩

theorem bandV {x : Int} {n : Nat} (h : Band n x) : Band (n+2) (V x) := by
  unfold Band V at *
  rw [Int.pow_succ] at h
  rw [Int.pow_succ 2 (n+2),Int.pow_add 2 n 2,show (2:Int)^2=4 by decide]
  omega

theorem bandTick {x : Int} {n : Nat} (h : Band n x) (t : Nat) :
    Band (n+2*t) (tick t x) := by
  induction t with
  | zero => simpa [tick]
  | succ t ih =>
    rw [show n+2*(t+1)=n+2*t+2 by omega]
    exact bandV ih

theorem zTick (x : Int) (n : Nat) : 3*tick n x+1=4^n*(3*x+1) := by
  induction n with
  | zero => simp [tick]
  | succ n ih => rw [tick,V,Int.pow_succ]; grind

/- 5. A complete row of actual odd endpoints at one and the same height. -/
theorem oneX {l : Letter} (hl : cost l = 1) :
    ∃ b : Int, 0 < b ∧ b+3 < 9 ∧
      ∀ x y, Run [l] x y → 9*y+(b+3)=b*(3*x+1) := by
  cases l with
  | V => contradiction
  | A =>
    refine ⟨2,by decide,by decide,?_⟩
    simp only [Run,step]
    rintro x y ⟨z,h,rfl⟩
    omega
  | C =>
    refine ⟨4,by decide,by decide,?_⟩
    simp only [Run,step]
    rintro x y ⟨z,h,rfl⟩
    omega

theorem singleBand {l : Letter} {x y z : Int} {n t : Nat}
    (hl : cost l = 1) (a : Run [l] x y) (b : Run [l] (tick t x) z)
    (hy : Band n y) : Band (n+2*t) z := by
  obtain ⟨u,hp,hu,h⟩ := oneX hl
  have e := h _ _ a
  have g := h _ _ b
  rw [zTick] at g
  have eq : 9*z+(u+3)=(9*y+(u+3))*4^t := by rw [e,g]; grind
  have p : (0:Int) < 4^t := Int.pow_pos (by decide)
  have pl := Int.mul_le_mul_of_nonneg_right
    (show 9*(2:Int)^n ≤ 9*y+(u+3) from by have := hy.1; omega) (Int.le_of_lt p)
  have ph := Int.mul_lt_mul_of_pos_right
    (show 9*y+(u+3) < 9*(2:Int)^(n+1) from by have := hy.2; omega) p
  rw [← eq,Int.mul_assoc] at pl ph
  unfold Band
  rw [show n+2*t+1=n+1+2*t by omega,Int.pow_add 2 n,Int.pow_add 2 (n+1),
    Int.pow_mul (a:=(2:Int)) (n:=2),show (2:Int)^2=4 by decide]
  omega

theorem sameHeightCell {l : Letter} {x : Int} {n : Nat} {f : Nat → Int}
    (hl : cost l = 1) (hf : Stream [l] x f) (hn : Band n (f 0))
    (k S : Nat) (hs : 3*(3^k-1) ≤ S) :
    let row := fun i => tick (S-3*i) (f i)
    (∀ i, i < 3^k → Band (n+2*S) (row i)) ∧
    ((List.range (3^k)).map (fun i => phase k (row i))).Perm (List.range (3^k)) := by
  have hd : depth [l] = 1 := by simp [depth,hl]
  intro row
  constructor
  · intro i hi
    have a := hf 0
    have b := hf i
    simp only [Nat.mul_zero,tick] at a
    rw [hd,Nat.pow_one] at b
    have band := bandTick (singleBand hl a b hn) (S-3*i)
    rw [show n+2*(3*i)+2*(S-3*i)=n+2*S by omega] at band
    exact band
  · have hh := exchangeCell hf (by omega) k 0 S (by rw [hd,Nat.pow_one];exact hs)
    simpa only [hd,Nat.pow_one,Nat.zero_add,row] using hh

/- 6. The high binary digits. A word with r X and exponent E
   sends [a + 3^r n] to [w(a) + 2^E n], with no carry from w(a). -/
def energy : Word → Nat
 | [] => 0
 | .A :: w => 1 + energy w
 | .V :: w => 2 + energy w
 | .C :: w => 2 + energy w

theorem translateRun {w : Word} {x y : Int} (h : Run w x y) (t : Int) :
    Run w (x+q (depth w)*t) (y+2^energy w*t) := by
  induction w generalizing x t with
  | nil => simp only [Run,depth,q,energy] at *;grind
  | cons l w ih =>
    obtain ⟨z,hz,g⟩ := h
    cases l with
    | V =>
      have u := ih g (4*t)
      refine ⟨z+q (depth w)*(4*t),?_,?_⟩
      · simp only [step,V,depth,cost,Nat.zero_add] at hz ⊢
        grind
      · rw [energy,Int.pow_add,show (2:Int)^2=4 by decide]
        grind
    | A =>
      have u := ih g (2*t)
      refine ⟨z+q (depth w)*(2*t),?_,?_⟩
      · simp only [step,depth,cost,Nat.add_comm 1,qs] at hz ⊢
        grind
      · rw [energy,Int.pow_add,Int.pow_one]
        grind
    | C =>
      have u := ih g (4*t)
      refine ⟨z+q (depth w)*(4*t),?_,?_⟩
      · simp only [step,depth,cost,Nat.add_comm 1,qs] at hz ⊢
        grind
      · rw [energy,Int.pow_add,show (2:Int)^2=4 by decide]
        grind

theorem remainderBound {w : Word} {x y B : Int} (h : Run w x y)
    (lo : 0 ≤ x) (hi : x < q (depth w)*B) : 0 ≤ y ∧ y < 2^energy w*B := by
  induction w generalizing x B with
  | nil => simpa [Run,energy,depth,q] using
      (show 0 ≤ y ∧ y < 1*B by simp [Run,depth,q] at h hi;omega)
  | cons l w ih =>
    obtain ⟨z,hz,g⟩ := h
    cases l with
    | V =>
      simp only [depth,cost,Nat.zero_add] at hi
      simp only [step,V] at hz
      have u := ih (B:=4*B) g (by omega) (by
        rw [show q (depth w)*(4*B)=4*(q (depth w)*B) by grind]; omega)
      rw [energy,Int.pow_add,show (2:Int)^2=4 by decide]
      grind
    | A =>
      simp only [depth,cost,Nat.add_comm 1,qs] at hi
      simp only [step] at hz
      have u := ih (B:=2*B) g (by omega) (by
        rw [Int.mul_assoc,Int.mul_left_comm] at hi
        rw [show q (depth w)*(2*B)=2*(q (depth w)*B) by grind]; omega)
      rw [energy,Int.pow_add,Int.pow_one]
      grind
    | C =>
      simp only [depth,cost,Nat.add_comm 1,qs] at hi
      simp only [step] at hz
      have u := ih (B:=4*B) g (by omega) (by
        rw [Int.mul_assoc,Int.mul_left_comm] at hi
        rw [show q (depth w)*(4*B)=4*(q (depth w)*B) by grind]; omega)
      rw [energy,Int.pow_add,show (2:Int)^2=4 by decide]
      grind

theorem quotientLaw {w : Word} {x y : Int} (h : Run w x y) :
    y / (2:Int)^energy w = x / q (depth w) := by
  let t := x/q (depth w)
  have g := translateRun h (-t)
  have a : x+q (depth w)*(-t) = x%q (depth w) := by
    rw [Int.mul_neg];unfold t
    have := Int.emod_add_mul_ediv x (q (depth w))
    omega
  rw [a] at g
  have p := qp (depth w)
  have z := remainderBound (B:=1) g (Int.emod_nonneg _ (Int.ne_of_gt p))
    (by rw [Int.mul_one]; exact Int.emod_lt_of_pos _ p)
  rw [Int.mul_neg,Int.mul_one] at z
  have pos : (0:Int)<2^energy w := Int.pow_pos (by decide)
  change _ = t
  have lo : t ≤ y/2^energy w := (Int.le_ediv_iff_mul_le pos).mpr (by
    rw [Int.mul_comm]; omega)
  have hi : y/2^energy w < t+1 := (Int.ediv_lt_iff_lt_mul pos).mpr (by
    rw [Int.add_mul,Int.one_mul,Int.mul_comm t];omega)
  omega

theorem exactHeight {w : Word} {x y : Int} {n : Nat}
    (h : Run w x y) (b : Band n (x/q (depth w))) :
    Band (n+energy w) y := by
  rw [← quotientLaw h] at b
  have pos : (0:Int)<2^energy w := Int.pow_pos (by decide)
  have lo := (Int.le_ediv_iff_mul_le pos).mp b.1
  have hi := (Int.ediv_lt_iff_lt_mul pos).mp b.2
  unfold Band
  rw [show n+energy w+1=n+1+energy w by omega,Int.pow_add 2 n,Int.pow_add 2 (n+1)]
  exact ⟨lo,hi⟩


/- 7. A legal Pascal box. Each child may use its own next starting tick.
   The final slot trades three ticks per legal index to fix the exact band. -/
abbrev Record := List Nat × Int
def prepend (a : Nat) (r : Record) : Record := (a :: r.1,r.2)
def lastRow (f : Nat → Int) (S k : Nat) (i : Nat) : Record :=
  let y := tick (S-3*i) (f i)
  ([phase k y],y)

inductive Box : Int → Nat → List Nat → List Record → Prop where
 | last {x : Int} {t n k S : Nat} {l : Letter} {f : Nat → Int}
    (hl : cost l = 1) (run : Stream [l] (tick t x) f)
    (band : Band n (f 0)) (room : 3*(3^k-1) ≤ S) :
    Box x (n+2*S) [k] ((List.range (3^k)).map (lastRow f S k))
 | next {x : Int} {t n k : Nat} {ks : List Nat} {l : Letter}
    {f : Nat → Int} {children : Nat → List Record}
    (hl : cost l = 1) (run : Stream [l] (tick t x) f)
    (rest : ∀ i, i < 3^k → Box (f i) n ks (children i)) :
    Box x n (k::ks) ((List.range (3^k)).flatMap fun i =>
      (children i).map (prepend (phase k (f i))))

def labelOk : List Nat → List Nat → Prop
 | [], [] => True
 | k::ks, a::as => a < 3^k ∧ labelOk ks as
 | _,_ => False

def hits (u : List Nat) (D : List Record) := D.countP (fun r => r.1 == u)

theorem prependHits (b a : Nat) (u : List Nat) (D : List Record) :
    hits (a::u) (D.map (prepend b)) = if b=a then hits u D else 0 := by
  induction D with
  | nil => simp [hits]
  | cons r rs ih =>
    unfold hits at *
    rw [List.map_cons,List.countP_cons,ih,List.countP_cons]
    by_cases h : b=a
    · simp [prepend,h]
    · simp [prepend,h]

theorem sumIndicators (g : Nat → Nat) (a : Nat) (I : List Nat) :
    (I.map (fun i => if g i = a then 1 else 0)).sum = (I.map g).count a := by
  induction I with
  | nil => simp
  | cons i l ih =>
    rw [List.map_cons,List.sum_cons,ih,List.map_cons,List.count_cons]
    simp [Nat.add_comm]

theorem lastHits (f : Nat → Int) (S k a : Nat) (I : List Nat) :
    hits [a] (I.map (lastRow f S k)) =
    (I.map (fun i => phase k (tick (S-3*i) (f i)))).count a := by
  induction I with
  | nil => simp [hits]
  | cons i l ih =>
    unfold hits at *
    rw [List.map_cons,List.countP_cons,ih,List.map_cons,List.count_cons]
    simp [lastRow]

theorem pascalJoint {x : Int} {n : Nat} {ks : List Nat} {D : List Record}
    (b : Box x n ks D) :
    (∀ r ∈ D, Band n r.2) ∧ (∀ u, labelOk ks u → hits u D = 1) := by
  induction b with
  | @last x t n k S l f hl run band room =>
    obtain ⟨hb,p⟩ := sameHeightCell hl run band k S room
    constructor
    · intro r hr
      obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hr
      exact hb i (List.mem_range.mp hi)
    · intro u hu
      match u with
      | [] => contradiction
      | a::b::us => simp [labelOk] at hu
      | [a] =>
        have ha : a < 3^k := hu.1
        rw [lastHits,p.count_eq,List.count_range,ite_eq_left ha]
  | @next x t n k ks l f children hl run rest ih =>
    have perm := cellPerm k f (fun i d _ => (isometry run k i d).mp)
    constructor
    · intro r hr
      obtain ⟨i,hi,mem⟩ := List.mem_flatMap.mp hr
      obtain ⟨z,hz,rfl⟩ := List.mem_map.mp mem
      exact (ih i (List.mem_range.mp hi)).1 z hz
    · intro u hu
      match u with
      | [] => contradiction
      | a::as =>
        have ha : a < 3^k := hu.1
        have htail : labelOk ks as := hu.2
        unfold hits
        rw [List.countP_flatMap]
        have e : ((List.range (3^k)).map (fun i =>
            hits (a::as) ((children i).map (prepend (phase k (f i)))))) =
            ((List.range (3^k)).map (fun i => if phase k (f i) = a then 1 else 0)) := by
          apply List.map_congr_left
          intro i hi
          rw [prependHits,(ih i (List.mem_range.mp hi)).2 as htail]
        have s := sumIndicators (fun i => phase k (f i)) a (List.range (3^k))
        rw [perm.count_eq,List.count_range,ite_eq_left ha,← e] at s
        exact s


/- 8. Exact physical rise of an eight-X Muhammad block. -/
theorem splitEight {x : Int} {d : Nat} (b : Band d (x/q 8)) :
    Band (d+12) x ∨ Band (d+13) x := by
  have l := (Int.le_ediv_iff_mul_le (qp 8)).mp b.1
  have u := (Int.ediv_lt_iff_lt_mul (qp 8)).mp b.2
  rw [show q 8=6561 by decide] at l u
  rw [Int.pow_succ] at u
  unfold Band
  rw [show d+12+1=d+13 by omega,show d+13+1=d+14 by omega,
    Int.pow_add 2 d 12,Int.pow_add 2 d 13,Int.pow_add 2 d 14,
    show (2:Int)^12=4096 by decide,show (2:Int)^13=8192 by decide,
    show (2:Int)^14=16384 by decide]
  have : (0:Int)<2^d := Int.pow_pos (by decide)
  omega

theorem bandOfPositive {x : Int} (hx : 0 < x) : Band (height x) x := by
  have lo := Nat.log2_self_le (show x.toNat ≠ 0 by omega)
  have hi := Nat.lt_log2_self (n:=x.toNat)
  rw [← Int.ofNat_le,Int.toNat_of_nonneg (by omega),Int.natCast_pow] at lo
  rw [← Int.ofNat_lt,Int.toNat_of_nonneg (by omega),Int.natCast_pow] at hi
  exact ⟨lo,hi⟩

def chooseC (x : Int) := height x - (height (x/q 8) + 8)
theorem twoCounts {x : Int} (hx : 6561 ≤ x) :
    (chooseC x = 4 ∨ chooseC x = 5) ∧
    height (x/q 8) + 8 + chooseC x = height x := by
  have pos : 0 < x/q 8 := by
    have le : 1 ≤ x/q 8 := (Int.le_ediv_iff_mul_le (qp 8)).mpr (by
      rw [Int.one_mul,show q 8=6561 by decide];exact hx)
    omega
  unfold chooseC
  rcases splitEight (bandOfPositive pos) with h|h <;> have := bandHeight h <;> omega

theorem lockedRise {x y : Int} {v : Nat} {w : Word} (hx : 6561 ≤ x)
    (h : Run w x y) (hd : depth w = 8)
    (he : energy w = 2*v+8+chooseC x) : height y = height x + 2*v := by
  have pos : 0 < x/q 8 := by
    rw [show q 8=6561 by decide]
    omega
  have b := bandOfPositive pos
  rw [← hd] at b
  have e := bandHeight (exactHeight h b)
  rw [hd,he] at e
  have := (twoCounts hx).2
  omega

def births (k v : Nat) (x y : Int) (a : Nat) : Prop :=
  ∃ (w : Word) (l : Letter), cost l=1 ∧
    depth (w++[l])=8 ∧ (w++[l]).countP (fun L => decide (cost L=0))=v ∧
    energy (w++[l])=2*v+8+chooseC x ∧ Run (w++[l]) x y ∧ phase k y=a

def Supply (k v : Nat) := ∀ x : Int, 6561 ≤ x →
  ∀ a : Nat, a < 3^k → ∃ y, births k v x y a

inductive Trace (k v : Nat) : Int → List Nat → Int → Prop
 | nil (x : Int) : Trace k v x [] x
 | step {x y z : Int} {a : Nat} {t : List Nat} :
     births k v x y a → Trace k v y t z → Trace k v x (a::t) z

theorem fullTrace {k v : Nat} (hv : 0 < v) (h : Supply k v) (u : List Nat)
    (valid : ∀ a ∈ u, a < 3^k) (x : Int) (hx : 6561 ≤ x) :
    ∃ z, Trace k v x u z ∧ height z = height x + 2*v*u.length := by
  induction u generalizing x with
  | nil => exact ⟨x,.nil x,by simp⟩
  | cons a t ih =>
    obtain ⟨y,hy⟩ := h x hx a (valid a List.mem_cons_self)
    have e : height y = height x + 2*v := by
      obtain ⟨w,l,_,hd,_,he,run,_⟩ := hy
      exact lockedRise hx run hd he
    have big : 6561 ≤ y := by
      obtain ⟨w,l,_,hd,_,he,run,_⟩ := hy
      have pos : 0 < x / q (depth (w++[l])) := by
        rw [hd,show q 8=6561 by decide]
        omega
      have bo := exactHeight run (bandOfPositive pos)
      have t := (twoCounts hx).1
      have yl := Nat.pow_le_pow_right (n:=2) (by decide)
        (show 13 ≤ height (x/q (depth (w++[l]))) + energy (w++[l]) by omega)
      rw [← Int.ofNat_le,Int.natCast_pow] at yl
      have lo : (8192:Int) ≤ 2^(height (x/q (depth (w++[l]))) + energy (w++[l])) := yl
      have := bo.1
      omega
    obtain ⟨z,hz,ez⟩ := ih (fun i hi => valid i (List.mem_cons_of_mem _ hi)) y big
    exact ⟨z,.step hy hz,by rw [List.length_cons,Nat.mul_succ];omega⟩


end ACV
#print axioms ACV.quasicrystal
#print axioms ACV.exchange
#print axioms ACV.sameHeightCell
#print axioms ACV.pascalJoint
#print axioms ACV.translateRun
#print axioms ACV.remainderBound
#print axioms ACV.quotientLaw
#print axioms ACV.exactHeight
#print axioms ACV.twoCounts
#print axioms ACV.lockedRise
#print axioms ACV.fullTrace


/-! Chapter 9. Ordered lists retain address multiplicity. Every transition
ends at a V, with zero or more forced horizontal steps in front of it. -/
namespace Primorial.BirthPotential

variable {α : Type}

def credit (f : α → Nat) : Option α → Nat
  | none => 0
  | some b => f b

def block (V : α → α) (X : α → Option α) : Nat → α → List α
  | 0, _ => []
  | i+1, a => V a :: match X a with
    | none => []
    | some b => block V X i b

def mass (f : α → Nat) (xs : List α) := (xs.map f).sum

def gen (F : α → List α) : Nat → α → List α
  | 0, a => [a]
  | t+1, a => (gen F t a).flatMap F

variable {V : α → α} {X : α → Option α} {f : α → Nat}
  {F : α → List α} {m R p q : Nat}

theorem mass_cons (a : α) (xs : List α) :
    mass f (a :: xs) = f a + mass f xs := by simp [mass]

theorem mass_append (xs ys : List α) :
    mass f (xs ++ ys) = mass f xs + mass f ys := by simp [mass]

theorem mass_bound (upper : ∀ a, f a ≤ R) (xs : List α) :
    mass f xs ≤ R * xs.length := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    rw [mass_cons, List.length_cons, Nat.mul_succ]
    have := upper a
    omega

theorem credit_mono {g h : α → Nat} (le : ∀ a, g a ≤ h a) (o : Option α) :
    credit g o ≤ credit h o := by
  cases o with
  | none => exact Nat.le_refl 0
  | some a => exact le a

theorem block_mass (i : Nat) (a : α) :
    mass f (block V X (i+1) a) =
      f (V a) + credit (fun b => mass f (block V X i b)) (X a) := by
  cases e : X a <;> simp [block, mass, e, credit]

theorem lower_table (g : Nat → α → Nat) (h0 : ∀ a, g 0 a = 0)
    (step : ∀ i a, g (i+1) a ≤ f (V a) + credit (g i) (X a)) (i : Nat) (a : α) :
    g i a ≤ mass f (block V X i a) := by
  induction i generalizing a with
  | zero => simp [h0]
  | succ i ih =>
    rw [block_mass]
    exact Nat.le_trans (step i a) (Nat.add_le_add_left (credit_mono ih (X a)) _)

theorem stopped_or_long (lo : ∀ a, m ≤ f a)
    (step : ∀ a, p*f a ≤ q*f (V a) + p*credit f (X a)) (i : Nat) (a : α) :
    p*f a ≤ q*mass f (block V X i a) ∨ i*m ≤ mass f (block V X i a) := by
  induction i generalizing a with
  | zero => right; simp
  | succ i ih =>
    rw [block_mass, Nat.mul_add, Nat.succ_mul]
    have h := step a
    cases e : X a with
    | none =>
      left
      simp [e, credit] at h ⊢
      exact h
    | some b =>
      simp only [e, credit] at h ⊢
      rcases ih b with h' | h'
      · left; omega
      · right
        have := lo (V a)
        omega

theorem stop_bound (lo : ∀ a, m ≤ f a) (hi : ∀ a, f a ≤ R)
    (step : ∀ a, p*f a ≤ q*f (V a) + p*credit f (X a))
    (i : Nat) (cap : p*R ≤ q*(i*m)) (a : α) :
    p*f a ≤ q*mass f (block V X i a) := by
  rcases stopped_or_long lo step i a with h | h
  · exact h
  · exact Nat.le_trans (Nat.mul_le_mul_left p (hi a)) (Nat.le_trans cap (Nat.mul_le_mul_left q h))

theorem transport (step : ∀ a, p*f a ≤ q*mass f (F a)) (xs : List α) :
    p*mass f xs ≤ q*mass f (xs.flatMap F) := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    rw [List.flatMap_cons, mass_append, mass_cons, Nat.mul_add, Nat.mul_add]
    exact Nat.add_le_add (step a) ih

theorem iterate (step : ∀ a, p*f a ≤ q*mass f (F a)) (t : Nat) (a : α) :
    p^t * f a ≤ q^t * mass f (gen F t a) := by
  induction t with
  | zero => simp [gen, mass]
  | succ t ih =>
    have h := Nat.mul_le_mul_left (q^t) (transport step (gen F t a))
    rw [gen, Nat.pow_succ, Nat.pow_succ]
    calc
      _ = p * (p^t * f a) := by ac_rfl
      _ ≤ p * (q^t * mass f (gen F t a)) := Nat.mul_le_mul_left p ih
      _ = q^t * (p * mass f (gen F t a)) := by ac_rfl
      _ ≤ _ := by rw [Nat.mul_assoc (q^t) q]; exact h

theorem capacity (hi : ∀ a, f a ≤ R) (step : ∀ a, p*f a ≤ q*mass f (F a))
    (t : Nat) (a : α) :
    p^t * f a ≤ q^t * (R * (gen F t a).length) :=
  Nat.le_trans (iterate step t a) (Nat.mul_le_mul_left _ (mass_bound hi _))

theorem short_bound (g : Nat → α → Nat) (h0 : ∀ a, g 0 a = 0)
    (step : ∀ i a, g (i+1) a ≤ f (V a) + credit (g i) (X a))
    (cap : ∀ a, 29*f a ≤ 10*g 19 a) (a : α) :
    29*f a ≤ 10*mass f (block V X 19 a) :=
  Nat.le_trans (cap a) (Nat.mul_le_mul_left 10 (lower_table g h0 step 19 a))

theorem large_count (g : Nat → α → Nat) (h0 : ∀ a, g 0 a = 0)
    (step : ∀ i a, g (i+1) a ≤ f (V a) + credit (g i) (X a))
    (cap : ∀ a, 29*f a ≤ 10*g 19 a) (hi : ∀ a, f a ≤ 46512)
    (t : Nat) (a : α) :
    29^t * f a ≤ 10^t * (46512 * (gen (block V X 19) t a).length) :=
  capacity hi (short_bound g h0 step cap) t a

theorem constants :
    29*46512 ≤ 10*(62*2208) ∧ 46512 < 22*2208 ∧ 46512 < 7*6740 := by decide

/-! Full hand certificate in the positive half-coordinate. -/
def vert (u : Nat) := 4*u-1
def horiz (u : Nat) : Option Nat :=
  if u % 3 = 0 then some (2*u/3)
  else if u % 3 = 1 then some ((4*u-1)/3) else none

def tab (u : Nat) : Nat := [90,138,48,69,108,61,135,109,48][u%9]?.getD 0

theorem bounds (u : Nat) : 48 ≤ tab u ∧ tab u ≤ 138 := by
  have t : ∀ j : Fin 9, 48 ≤ tab j.val ∧ tab j.val ≤ 138 := by decide
  simpa [tab] using t ⟨u%9, Nat.mod_lt _ (by decide)⟩

theorem vperiod (u : Nat) (hu : 1 ≤ u) : tab (vert (u+27)) = tab (vert u) := by
  have h : (4*(u+27)-1)%9 = (4*u-1)%9 := by omega
  simp [tab, vert, h]

theorem xperiod (u : Nat) : credit tab (horiz (u+27)) = credit tab (horiz u) := by
  unfold horiz
  have h₀ : (u+27)%3 = u%3 := by omega
  have h₁ : (2*(u+27)/3)%9 = (2*u/3)%9 := by
    have e : 2*(u+27)/3 = 2*u/3 + 18 := by omega
    rw [e]
    omega
  rw [h₀]
  split
  · simp [credit, tab, h₁]
  · split
    · have h₂ : ((4*(u+27)-1)/3)%9 = ((4*u-1)/3)%9 := by
        have e : (4*(u+27)-1)/3 = (4*u-1)/3 + 36 := by omega
        rw [e]
        omega
      simp [credit, tab, h₂]
    · rfl

theorem local9 (u : Nat) : 9*tab u ≤ 4*tab (vert u) + 9*credit tab (horiz u) := by
  by_cases h : u ≤ 27
  · have t : ∀ j : Fin 28, 9*tab j.val ≤ 4*tab (vert j.val) +
        9*credit tab (horiz j.val) := by decide
    exact t ⟨u, by omega⟩
  · have h' : u = (u-27)+27 := by omega
    have t := local9 (u-27)
    have h'' : tab ((u-27)+27) = tab (u-27) := by
      have e : ((u-27)+27)%9 = (u-27)%9 := by omega
      simp [tab, e]
    rw [h', h'', vperiod _ (by omega), xperiod]
    exact t
termination_by u

theorem small_count (t : Nat) :
    9^t * 69 ≤ 4^t * (138 * (gen (block vert horiz 7) t 3).length) :=
  capacity (fun a => (bounds a).2)
    (stop_bound (fun a => (bounds a).1) (fun a => (bounds a).2)
      local9 7 (by decide)) t 3

#print axioms mass_cons
#print axioms mass_append
#print axioms mass_bound
#print axioms credit_mono
#print axioms block_mass
#print axioms lower_table
#print axioms stopped_or_long
#print axioms stop_bound
#print axioms transport
#print axioms iterate
#print axioms capacity
#print axioms short_bound
#print axioms large_count
#print axioms constants
#print axioms bounds
#print axioms vperiod
#print axioms xperiod
#print axioms local9
#print axioms small_count

end Primorial.BirthPotential

namespace ACV
/- 9. Two simplex cutoffs, including the integer floors. -/
theorem pascalShell (n j u h : Nat)
    (low : 6*u+2 ≤ h+j) (high : h ≤ 6*u+5*j+1) :
    (h ≤ n → u ≤ (n+j-2)/6) ∧ (u+j ≤ (n+j-2)/6 → h ≤ n) := by
  omega

theorem birthShell (v j u used : Nat) (hv : 1 ≤ v)
    (low : 3*u+1 ≤ used) (high : used ≤ 3*u+2*j+1) :
    (used ≤ v → u ≤ (v-1)/3) ∧ (u+j ≤ (v-1)/3 → used ≤ v) := by omega

theorem tileCore (R D j u w : Nat) (core : u+D ≤ R)
    (same : w+j ≤ u+D) : w+j ≤ R := by omega

/-- Count a selected joint fibre by induction across stages. -/
def follow : List (Nat × Nat) → Nat → Nat
 | [], n => n
 | p::ps,n => follow ps (n * p.1 * p.2)
def choices : List (Nat × Nat) → Nat
 | [] => 1
 | p::ps => p.1 * choices ps
def copies : List (Nat × Nat) → Nat
 | [] => 1
 | p::ps => p.2 * copies ps

theorem multiplied (stages : List (Nat × Nat)) (n : Nat) :
    follow stages n = choices stages * (n * copies stages) := by
  induction stages generalizing n with
  | nil => simp [follow,choices,copies]
  | cons p ps ih =>
    rw [follow,ih,choices,copies]
    simp only [Nat.mul_left_comm, Nat.mul_comm]

theorem worked :
    follow [(27,5),(27,5),(27,5)] 9 = 22143375 ∧
    6740*29^20 > (256480788:Nat)*(46512*10^20) ∧
    6740*29^20 ≤ (256480789:Nat)*(46512*10^20) ∧
    256480789 * copies [(27,5),(27,5),(27,5)] = 32060098625 := by decide
end ACV
#print axioms ACV.pascalShell
#print axioms ACV.birthShell
#print axioms ACV.multiplied
#print axioms ACV.worked


namespace ACV
/- 10. The last two horizontal moves. Separate full and possible
   intervals of 9q splits from the earlier packet costs. -/
theorem splitBounds (q l d v W u : Nat) (hq : 0 < q)
    (lo : 3*u ≤ W) (hi : W ≤ 3*u+2*d) :
    (3*u+9*q*l+(2*d+9*q-1) ≤ v → W+9*q*(l+1) ≤ v+1) ∧
    (W+9*q*l ≤ v → 3*u+9*q*l ≤ v) := by
  rw [Nat.mul_succ]
  omega

theorem lastPairCell {l : Letter} {x : Int} {f : Nat → Int}
    (hl : cost l = 1) (hf : Stream [l] x f)
    (k a S : Nat) (hs : 3*(3^(k+1)-1) ≤ S) :
    ((List.range (3^(k+1))).map (fun i =>
     phase (k+1) (tick (S-3*i) (f (a+i))))).Perm (List.range (3^(k+1))) := by
  have hd : depth [l] = 1 := by simp [depth,hl]
  have u := exchangeCell hf (by omega) (k+1) a S (by rw [hd,Nat.pow_one];exact hs)
  simpa only [hd,Nat.pow_one] using u

theorem forcedPrefixC {w : Word} {x y : Int} {v c : Nat} (h : Run w x y)
    (he : energy w=2*v+depth w+c) (rise : height y=height x+2*v)
    (pos : 0 < x/q (depth w)) :
    c + depth w + height (x/q (depth w)) = height x := by
  have hband := bandHeight (exactHeight h (bandOfPositive pos))
  omega
end ACV
#print axioms ACV.splitBounds
#print axioms ACV.lastPairCell
#print axioms ACV.forcedPrefixC
