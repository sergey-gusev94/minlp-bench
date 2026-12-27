module

public import Minlp.LinkingWorkCodes

@[expose] public section

/-!
# Charges for individual real-algebraic operations

The input to isolation is one coefficient array, the input to a sign
test is one such array and one algebraic scalar. A joint test receives
an integer array in two variables and two algebraic scalars. For fixed
degree we parameterize the polynomial cost and the bit length of a
rational gap sample. No partition, basis or search cost is a primitive.
-/

noncomputable section
namespace Minlp.LinkingOracle.Work

open Expr Polynomial
open scoped Classical

/-- Bit charges for individual calls, indexed by the padded input
width used for that call. The returned mathematical values
are respectively the distinct roots, the order, the supplied gap sample,
the sign at a root and the sign at a pair of roots. -/
structure Charges where
  isolate : ℕ → ℤ[X] → ℕ
  order : ℕ → ℝ → ℝ → ℕ
  between : ℕ → ℝ → ℝ → ℕ
  sign : ℕ → ℤ[X] → ℝ → ℕ
  joint : ℕ → ℕ → (ℕ → ℕ → ℤ) → ℝ → ℝ → ℕ

def rate (c e w : ℕ) := c*(w+1)^e

/-- The external real algebraic geometry hypotheses, for one degree
bound. Their constants may depend on that bound. -/
structure Local (A : Charges) (r : ℝ → ℝ → ℚ) (d c e : ℕ) : Prop where
  samples : Samples r
  isolate : ∀ {w p}, ArrayBound d w p →
    A.isolate w p ≤ rate c e w
  order : ∀ {w x y}, Tag d w x → Tag d w y → A.order w x y ≤ rate c e w
  between : ∀ {w x y}, Tag d w x → Tag d w y → x < y →
    A.between w x y ≤ rate c e w ∧ Fits (rate c e w) (r x y)
  sign : ∀ {w p x}, ArrayBound d w p → Tag d w x →
    A.sign w p x ≤ rate c e w
  joint : ∀ {w F x y}, (∀ i ≤ d, ∀ j ≤ d, |F i j| ≤ (2 : ℤ)^w) →
    Tag d w x → Tag d w y → A.joint w d F x y ≤ rate c e w

/-- Parameters shared by one run. H bounds coefficients and input
scalars. W also covers gap samples. U covers a single elementary call. -/
structure Bounds where
  d : ℕ
  s : ℕ
  t : ℕ
  H : ℕ
  W : ℕ
  U : ℕ

def word (b d w : ℕ) := w+w+(w+w)+1+outWidth b d w

def limits (k N c e : ℕ) : Bounds :=
  let d := degrees k
  let s := exprSize k N
  let h := N+4+width N d s
  let w := h+rate c e h
  let z := word N d w
  ⟨d,s,testCount N,h,w,1+charge d z+rate c e z⟩

/-- Local bounds resulting from the external hypotheses and the chosen
buffer widths. These will be discharged by 'local_bounds' below. -/
structure Enough (A : Charges) (r : ℝ → ℝ → ℚ) (b : ℕ) (L : Bounds) : Prop where
  bits : b+4 ≤ L.H
  inputs : width b L.d L.s ≤ L.H
  le : L.H ≤ L.W
  positive : 1 ≤ L.U
  step : charge L.d (word b L.d L.W) ≤ L.U
  roots : ∀ {p : Expr}, p.degree ≤ L.d → Height L.H p.num p.den → A.isolate L.H p.num ≤ L.U
  compare : ∀ {x y}, Tag L.d L.W x → Tag L.d L.W y → A.order L.W x y ≤ L.U
  gap : ∀ {x y}, Tag L.d L.H x → Tag L.d L.H y → x < y →
    A.between L.H x y ≤ L.U ∧ Fits L.W (r x y)
  sign : ∀ {p : Expr} {x}, p.degree ≤ L.d → Height L.H p.num p.den → Tag L.d L.W x →
    A.sign L.W p.num x ≤ L.U
  joint : ∀ {F x y}, (∀ i ≤ L.d, ∀ j ≤ L.d, |F i j| ≤ (2 : ℤ)^word b L.d L.W) →
    Tag L.d L.W x → Tag L.d L.W y → A.joint (word b L.d L.W) L.d F x y ≤ L.U

variable {A : Charges} {r : ℝ → ℝ → ℚ} {b d s t c e k N : ℕ} {L : Bounds}

theorem charge_mono {s t : ℕ} (h : s ≤ t) : charge d s ≤ charge d t :=
  Nat.mul_le_mul_left _ (school_mono h)

theorem word_big (b d w : ℕ) : w ≤ word b d w := by unfold word; omega

theorem local_bounds (lib : Local A r (degrees k) c e) (h : b ≤ N) :
    Enough A r b (limits k N c e) := by
  let d := degrees k
  let s := exprSize k N
  let t := N+4+width N d s
  let w := t+rate c e t
  let z := word N d w
  have tw : t ≤ w := Nat.le_add_right _ _
  have wz : w ≤ z := word_big _ _ _
  have tz := tw.trans wz
  have bz : word b d w ≤ z := by
    unfold z word outWidth
    gcongr
  have le {a : ℕ} (ha : a ≤ z) : rate c e a ≤ 1+charge d z+rate c e z := by
    refine le_trans ?_ (Nat.le_add_left _ _)
    unfold rate
    gcongr
  refine ⟨?_,?_,tw,by dsimp [limits];omega,
    (charge_mono bz).trans (by change charge d z ≤ 1+charge d z+rate c e z;omega),?_,?_,?_,?_,?_⟩
  · change b+4 ≤ N+4+width N d s
    omega
  · change width b d s ≤ N+4+width N d s
    exact (Nat.mul_le_mul_left s (show b+b+d+2 ≤ N+N+d+2 by omega)).trans (Nat.le_add_left _ _)
  · intro p hp hp'
    exact (lib.isolate ⟨p.num_degree.trans hp,hp'.2.2⟩).trans (le tz)
  · exact fun hx hy => (lib.order hx hy).trans (le wz)
  · intro x y hx hy lt
    obtain ⟨u,v⟩ := lib.between hx hy lt
    exact ⟨u.trans (le tz),v.mono (Nat.le_add_left _ _)⟩
  · intro p x hp hp' hx
    exact (lib.sign ⟨p.num_degree.trans hp,(hp'.mono tw).2.2⟩ hx).trans (le wz)
  · intro F x y hf hx hy
    exact (lib.joint hf (hx.widen (word_big _ _ _)) (hy.widen (word_big _ _ _))).trans (le bz)

/-- A left-to-right pass charges a visit as well as the body, including
duplicate entries. -/
def loop {α : Type*} (xs : List α) (f : α → ℕ) := (xs.map fun a => 1+f a).sum

theorem loop_le {α : Type*} {xs : List α} {f : α → ℕ}
    (h : ∀ x ∈ xs, f x ≤ s) (hx : xs.length ≤ t) : loop xs f ≤ t*(1+s) := by
  apply le_trans _ (Nat.mul_le_mul_right (1+s) hx)
  clear hx
  induction xs with
  | nil => simp [loop]
  | cons x xs ih =>
    have h₀ := h x List.mem_cons_self
    have h₁ := ih (fun y hy => h _ (List.mem_cons_of_mem _ hy))
    rw [List.length_cons,Nat.succ_mul]
    simp only [loop,List.map_cons,List.sum_cons] at *
    omega

def cutCount (L : Bounds) := L.t*L.d+2
def probeCount (L : Bounds) := cutCount L * cutCount L + 4 * cutCount L

def rootsWork (A : Charges) (L : Bounds) (b : ℕ) (ps : List Expr) :=
  loop ps fun p => cost b L.d p + A.isolate L.H p.num

def signWork (A : Charges) (L : Bounds) (ps : List Expr) (x : ℝ) := loop ps fun p => A.sign L.W p.num x

def meshWork (A : Charges) (L : Bounds) (xs : List ℝ) :=
  loop xs fun x => loop xs fun y => A.order L.W x y + if x < y then A.between L.H x y else 0

def rootBudget (L : Bounds) := L.t*(1+(L.s*L.U+L.U))
def signBudget (L : Bounds) := L.t*(1+L.U)
def meshBudget (L : Bounds) := cutCount L*(1+cutCount L*(1+(L.U+L.U)))

structure Batch (b : ℕ) (L : Bounds) (ps : List Expr) : Prop where
  length : ps.length ≤ L.t
  good : ∀ p ∈ ps, Good b L.d L.s p

variable {I J : Type*} {m : Model I J} (h : Enough A r b L)
    (hs : m.DataSize b) {ps : List Expr} (batch : Batch b L ps)

include h

theorem Enough.raw {p : Expr} (g : Good b L.d L.s p) : Height L.H p.num p.den :=
  g.packet.mono h.inputs

theorem Enough.price {p : Expr} (g : Good b L.d L.s p) : cost b L.d p ≤ L.s*L.U :=
  (cost_bound g).trans (Nat.mul_le_mul_left _
    ((charge_mono (h.inputs.trans (h.le.trans (word_big _ _ _)))).trans h.step))

theorem Enough.school {w : ℕ} (hw : w ≤ word b L.d L.W) : school w ≤ L.U := by
  apply le_trans _ h.step
  exact (school_mono hw).trans (le_mul_of_one_le_left (Nat.zero_le _) (by
    have : 0 < 16*(L.d+2)^2 := by positivity
    exact this))

include batch

/-- Each actual root or sign call can use the computed integer array.
The fixed buffer also covers the intermediate arithmetic on its tree. -/
theorem batch_arrays {p : Expr} (hp : p ∈ ps) :
    Stored (width b L.d p.size) p ∧ ArrayBound L.d L.H p.num ∧
    (∀ x, x ∈ orderedRoots p.num ↔ x ∈ p.poly.roots) ∧
    (∀ x, (0 ≤ (asReal p.num).eval x ↔ 0 ≤ p.poly.eval x) ∧
      ((asReal p.num).eval x ≤ 0 ↔ p.poly.eval x ≤ 0)) := by
  have g := batch.good p hp
  have arr := h.raw g
  exact ⟨stored g.1 g.2.1 le_rfl,⟨p.num_degree.trans g.2.1,arr.2.2⟩,
    fun _ => integer_roots arr,integer_sign arr⟩

theorem roots_le : rootsWork A L b ps ≤ rootBudget L := by
  refine loop_le (fun p hp => ?_) batch.length
  have g := batch.good p hp
  exact Nat.add_le_add (h.price g) (h.roots g.2.1 (h.raw g))

theorem signs_le {x : ℝ} (hx : Tag L.d L.W x) : signWork A L ps x ≤ signBudget L := by
  refine loop_le (fun p hp => ?_) batch.length
  have g := batch.good p hp
  exact h.sign g.2.1 (h.raw g) hx

omit h in
theorem cuts_length (m : Model I J) : (cuts m ps).length ≤ cutCount L := by
  have len : (zeros ps).length ≤ ps.length*L.d := by
    apply flat_length
    intro p hp
    rw [Finset.length_toList]
    exact root_count (batch.good p hp).2.1
  rw [cuts,List.length_cons,List.length_cons]
  exact Nat.add_le_add_right (len.trans (Nat.mul_le_mul_right _ batch.length)) 2

include hs

theorem cuts_tag {x : ℝ} (hx : x ∈ cuts m ps) : Tag L.d L.H x := by
  rw [cuts,List.mem_cons,List.mem_cons] at hx
  have le := h.bits
  rcases hx with rfl|rfl|hx
  · exact Or.inl (hs.a.mono (by omega))
  · exact Or.inl (hs.bnd.mono (by omega))
  obtain ⟨p,hp,hx⟩ := mem_zeros.mp hx
  have g := batch.good p hp
  exact root_tag g.2.1 (h.raw g) hx

theorem mesh_tag {x : ℝ} (hx : x ∈ mesh r (cuts m ps)) : Tag L.d L.W x := by
  rcases List.mem_append.mp hx with he|he
  · exact (cuts_tag h hs batch he).widen h.le
  obtain ⟨u,hu,hu'⟩ := List.mem_flatMap.mp he
  obtain ⟨v,hv,hv'⟩ := List.mem_flatMap.mp hu'
  split at hv'
  next lt =>
    rw [List.mem_singleton] at hv'
    subst x
    exact Or.inl (h.gap (cuts_tag h hs batch hu) (cuts_tag h hs batch hv) lt).2
  contradiction

theorem mesh_le : meshWork A L (cuts m ps) ≤ meshBudget L := by
  have len := cuts_length batch m
  refine loop_le (fun x hx => loop_le (fun y hy => ?_) len) len
  have u := cuts_tag h hs batch hx
  have v := cuts_tag h hs batch hy
  refine Nat.add_le_add (h.compare (u.widen h.le) (v.widen h.le)) ?_
  split
  next lt => exact (h.gap u v lt).1
  exact Nat.zero_le _

omit h hs in
theorem mesh_length (r : ℝ → ℝ → ℚ) (m : Model I J) :
    (mesh r (cuts m ps)).length ≤ probeCount L := by
  have len := cuts_length batch m
  let xs := cuts m ps
  have le : (xs.flatMap fun x => xs.flatMap fun y => if x < y then [(r x y : ℝ)] else []).length
      ≤ cutCount L * cutCount L := by
    apply le_trans _ (Nat.mul_le_mul_right _ len)
    apply flat_length
    intro x _
    have hx := flat_length (s := 1) (L := xs)
      (f := fun y => if x < y then [(r x y : ℝ)] else [])
      (fun _ _ => by split <;> simp)
    rw [mul_one] at hx
    exact hx.trans len
  rw [mesh,List.length_append]
  unfold xs at le
  unfold probeCount
  omega

end Minlp.LinkingOracle.Work
