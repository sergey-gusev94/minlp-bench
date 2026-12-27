module

public import Minlp.HubCertificateTest

@[expose] public section

/-!
# The positive definite block in the activation equality model

See the last proposition in `report/theory/indicator-activation-covers/method.tex`.
The full matrix has two hubs, their two private neighbors and a diagonal
block of arbitrary size for the selection variables.
-/

noncomputable section
namespace Minlp.ActivationEquality

open Sum Finset
variable {I : Type*}

/-- The three groups of coordinates are indexed by hub, private neighbor
and selection index, respectively. -/
abbrev Index (I : Type*) := Bool ⊕ Bool ⊕ I

def field : Index I → ℚ
  | inr (inr _) => 1
  | _ => 0

def width : Index I → ℚ
  | inr (inr _) => 1
  | _ => 2

variable [DecidableEq I]

def Q : Index I → Index I → ℚ
  | inl p, inl q => if p = q then 2 else 1
  | inr (inl p), inr (inl q) => if p = q then 2 else -1/10
  | inl p, inr (inl q) | inr (inl p), inl q => if p = q then -1 else 0
  | inr (inr i), inr (inr j) => if i = j then 1 else 0
  | _, _ => 0

def model (I : Type*) [DecidableEq I] : TwoHub.Data (Bool ⊕ I) where
  Q := Q
  b := field
  c := fun _ => 1
  u := width
  symm := by rintro (p|p|i) (q|q|j) <;> simp [Q,eq_comm]
  nonneg := by rintro (p|p|i) <;> norm_num [width]
  ha := by norm_num [Q]
  hb := by norm_num [Q]
  hc := by norm_num [Q]
  det := by norm_num [Q]
  cross := by
    rintro p (q|i) <;> simp [Q]
    split <;> norm_num
  off := by
    rintro (p|i) (q|j) h <;> simp at h <;> norm_num [Q,h]

theorem bounds (i : Index I) :
    0 ≤ (model I).b i ∧ (model I).u i ≤ 2 ∧ (model I).c i = 1 := by
  rcases i with p|p|i <;> norm_num [model,field,width]

theorem only_positive (i j : Index I) (h : i ≠ j) :
    0 < Q i j ↔ (i = inl false ∧ j = inl true) ∨ (i = inl true ∧ j = inl false) := by
  rcases i with (_|_) | (_|_) | i <;> rcases j with (_|_) | (_|_) | j <;>
    simp at h <;> norm_num [Q,h]

theorem negative_path :
    Q (I := I) (inl false) (inr (inl false)) < 0 ∧
    Q (I := I) (inr (inl false)) (inr (inl true)) < 0 ∧
    Q (I := I) (inr (inl true)) (inl true) < 0 := by
  norm_num [Q]

/-- Deleting the hubs leaves exactly one edge and isolated selections. -/
theorem remaining_edge (i j : Bool ⊕ I) (h : i ≠ j) :
    Q (inr i) (inr j) ≠ 0 ↔
      (i = inl false ∧ j = inl true) ∨ (i = inl true ∧ j = inl false) := by
  rcases i with (_|_) | i <;> rcases j with (_|_) | j <;>
    simp at h <;> norm_num [Q,h]

/-- Divide the determinant-scaled Schur form by the hub determinant. -/
theorem schur_entries (p q : Bool) :
    (model I).schur (inl p) (inl q) / 3 = if p = q then 4/3 else 7/30 := by
  cases p <;> cases q <;> norm_num [model,TwoHub.Data.schur,Q]

def hub (h k : ℝ) := 2*h^2 + 2*h*k + 2*k^2

def schur (y z : ℝ) := 4/3*y^2 + 2*(7/30)*y*z + 4/3*z^2

def gadget (h k y z : ℝ) :=
  hub h k - 2*h*y - 2*k*z + 2*y^2 - 2*(1/10)*y*z + 2*z^2

def response (y z : ℝ) := (2*y-z)/3

theorem complete_square (h k y z : ℝ) :
    gadget h k y z = hub (h - response y z) (k - response z y) + schur y z := by
  unfold gadget hub response schur
  ring

theorem hub_bound (h k : ℝ) : h^2 + k^2 ≤ hub h k := by
  unfold hub
  nlinarith [sq_nonneg (h+k)]

theorem schur_bound (y z : ℝ) : y^2 + z^2 ≤ schur y z := by
  unfold schur
  nlinarith [sq_nonneg (y+z),sq_nonneg y,sq_nonneg z]

theorem response_min (h k y z : ℝ) :
    gadget (response y z) (response z y) y z ≤ gadget h k y z := by
  rw [complete_square,complete_square,sub_self,sub_self]
  have ht := hub_bound (h - response y z) (k - response z y)
  have h0 : hub 0 0 = 0 := by norm_num [hub]
  rw [h0]
  exact add_le_add_left ((add_nonneg (sq_nonneg _) (sq_nonneg _)).trans ht) _

theorem gadget_nonneg (h k y z : ℝ) : 0 ≤ gadget h k y z := by
  rw [complete_square]
  exact add_nonneg ((add_nonneg (sq_nonneg _) (sq_nonneg _)).trans (hub_bound _ _))
    ((add_nonneg (sq_nonneg _) (sq_nonneg _)).trans (schur_bound _ _))

theorem gadget_zero (h k y z : ℝ) (e : gadget h k y z = 0) :
    h = 0 ∧ k = 0 ∧ y = 0 ∧ z = 0 := by
  rw [complete_square] at e
  have hh := (add_nonneg (sq_nonneg _) (sq_nonneg _)).trans
    (hub_bound (h-response y z) (k-response z y))
  have ss := schur_bound y z
  have hy : y = 0 := by nlinarith [sq_nonneg z]
  have hz : z = 0 := by nlinarith [sq_nonneg y]
  subst y z
  norm_num [response,schur] at e
  have b := hub_bound h k
  exact ⟨by nlinarith [sq_nonneg k],by nlinarith [sq_nonneg h],rfl,rfl⟩

variable [Fintype I]

def block (x : Index I → ℝ) := gadget (x (inl false)) (x (inl true))
  (x (inr (inl false))) (x (inr (inl true)))

theorem quadratic (x : Index I → ℝ) :
    (∑ i, x i * ∑ j, (Q i j : ℝ) * x j) =
      block x + ∑ i, x (inr (inr i))^2 := by
  simp [Fintype.sum_sum_type,Q,block,gadget,hub,apply_ite Rat.cast,ite_mul,sq]
  ring

/-- Positive definiteness on all real directions, without imposing the bounds. -/
theorem positive_definite (x : Index I → ℝ) (hx : x ≠ 0) :
    0 < ∑ i, x i * ∑ j, (Q i j : ℝ) * x j := by
  rw [quadratic]
  have hb : 0 ≤ block x := gadget_nonneg _ _ _ _
  have hs (i : I) (_ : i ∈ univ) : 0 ≤ x (inr (inr i))^2 := sq_nonneg _
  refine lt_of_le_of_ne (add_nonneg hb (sum_nonneg hs)) fun e => hx ?_
  obtain ⟨e₁,e₂⟩ := (add_eq_zero_iff_of_nonneg hb (sum_nonneg hs)).mp e.symm
  obtain ⟨h,k,y,z⟩ := gadget_zero _ _ _ _ e₁
  have t := (sum_eq_zero_iff_of_nonneg hs).mp e₂
  funext i
  rcases i with (_|_) | (_|_) | i
  · exact h
  · exact k
  · exact y
  · exact z
  exact sq_eq_zero_iff.mp (t i (mem_univ _))

end Minlp.ActivationEquality
