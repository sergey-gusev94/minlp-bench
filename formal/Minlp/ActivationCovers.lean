module

public import Mathlib.Combinatorics.SetFamily.Shatter
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.LinearAlgebra.Dimension.Finite
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Topology.Algebra.Ring.Real
public import Mathlib.Topology.Order.Compact
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Activation masks from signed features

The value-cover theorem for the first class in
`report/theory/indicator-activation-covers/method.tex`. A greatest minimizer
in a block is monotone in its own scalar score. For the count, we compare
two opposite labels of a shattered set. Their feature difference witnesses
linear independence of the corresponding score vectors. Sauer–Shelah bounds
the entire image, including masks chosen at ties and on lower-dimensional
core domains. The complexity of enumeration is a separate question.
-/

noncomputable section

namespace Minlp.ActivationCovers
open Finset

variable {I : Type*} [DecidableEq I]

/-- The scalar score of a private block, allowing signed directions. -/
def score {d : ℕ} (v h : Fin d → ℝ) : ℝ := ∑ j, v j * h j

section Count
variable [Fintype I] {d : ℕ} (v : I → Fin d → ℝ) (m : (Fin d → ℝ) → Finset I)

open scoped Classical in
/-- All masks chosen by the rule, including its decisions on ties. -/
def reached : Finset (Finset I) := univ.filter (fun A => ∃ h, m h = A)

omit [DecidableEq I] in
@[simp] theorem mem_reached {A : Finset I} : A ∈ reached m ↔ ∃ h, m h = A := by
  classical
  simp [reached]

/-- A coordinate turning off must have seen a strict decrease of score. -/
def Consistent : Prop :=
  ∀ i h k, i ∈ m h → i ∉ m k → score (v i) k < score (v i) h

private theorem labels {S : Finset I} (hs : (reached m).Shatters S)
    (P : S → Prop) [DecidablePred P] :
    ∃ h, ∀ i : S, i.val ∈ m h ↔ P i := by
  let T := (S.attach.filter P).image Subtype.val
  have sub : T ⊆ S := by
    intro a ha
    obtain ⟨i, _, rfl⟩ := mem_image.mp ha
    exact i.property
  obtain ⟨A, hA, e⟩ := hs sub
  obtain ⟨h, rfl⟩ := (mem_reached m).mp hA
  refine ⟨h, fun i => ?_⟩
  have hi : i.val ∈ S ∩ m h ↔ i.val ∈ T := by rw [e]
  constructor
  · intro hm
    obtain ⟨j, hj, e⟩ := mem_image.mp (hi.mp (mem_inter.mpr ⟨i.property, hm⟩))
    exact (Subtype.ext e : j = i) ▸ (mem_filter.mp hj).2
  · intro hp
    exact (mem_inter.mp (hi.mpr (mem_image.mpr
      ⟨i, mem_filter.mpr ⟨mem_attach _ _, hp⟩, rfl⟩))).2

/-- Shattering forces independence of the loading directions, even if
the scalar threshold tests are non-strict or some scores are constant. -/
theorem independent (hm : Consistent v m) {S : Finset I}
    (hs : (reached m).Shatters S) :
    LinearIndependent ℝ (fun i : S => v i.val) := by
  rw [Fintype.linearIndependent_iff]
  intro c hc i
  obtain ⟨x, hx⟩ := labels m hs (fun j => 0 < c j)
  obtain ⟨y, hy⟩ := labels m hs (fun j => c j < 0)
  have pos (j : S) (hj : c j ≠ 0) :
      0 < c j * (score (v j) x - score (v j) y) := by
    rcases hj.lt_or_gt with neg | pos
    · exact mul_pos_of_neg_of_neg neg (sub_neg.mpr
        (hm j y x ((hy j).mpr neg) (mt (hx j).mp (not_lt.mpr neg.le))))
    · exact mul_pos pos (sub_pos.mpr
        (hm j x y ((hx j).mpr pos) (mt (hy j).mp (not_lt.mpr pos.le))))
  by_contra hi
  have gt : 0 < ∑ j : S, c j * (score (v j) x - score (v j) y) := by
    refine sum_pos' (fun j _ => ?_) ⟨i, mem_univ _, pos i hi⟩
    by_cases e : c j = 0
    · simp [e]
    exact (pos j e).le
  have eval (u : Fin d → ℝ) : ∑ j : S, c j * score (v j) u = 0 := by
    simp only [score, mul_sum, ← mul_assoc]
    rw [sum_comm]
    apply sum_eq_zero
    intro k _
    rw [← sum_mul]
    have zero := congrFun hc k
    simp only [sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at zero
    rw [zero, zero_mul]
  simp only [mul_sub, sum_sub_distrib, eval, sub_self, lt_self_iff_false] at gt

theorem card_le (hm : Consistent v m) :
    (reached m).card ≤ ∑ k ∈ Iic d, (Fintype.card I).choose k := by
  have vc : (reached m).vcDim ≤ d := by
    refine Finset.sup_le fun S hS => ?_
    have c := (independent v m hm (mem_shatterer.mp hS)).fintype_card_le_finrank
    simpa only [Fintype.card_coe, Module.finrank_pi, Fintype.card_fin] using c
  exact (card_le_card_shatterer _).trans (card_shatterer_le_sum_vcDim.trans
    (sum_le_sum_of_subset_of_nonneg (Iic_subset_Iic.mpr vc) fun _ _ _ => Nat.zero_le _))

theorem planar_card (v : I → Fin 2 → ℝ) (m : (Fin 2 → ℝ) → Finset I)
    (hm : Consistent v m) :
    (reached m).card ≤ 1 + Fintype.card I * (Fintype.card I + 1) / 2 := by
  have hi : Iic (2 : ℕ) = {0,1,2} := by decide
  let n := Fintype.card I
  have hc : n.choose 1 + n.choose 2 = n * (n+1) / 2 := by
    rw [← Nat.choose_succ_succ n 1, Nat.choose_two_right, Nat.succ_sub_one, Nat.mul_comm]
  have h := card_le v m hm
  rw [hi] at h
  simpa [← hc, n, add_assoc] using h
end Count

/-- A block of indicator-bounded variables. The mask argument needs
the off-diagonal signs but does not require positive semidefiniteness. -/
structure Block (I : Type*) where
  lo : I → ℝ
  hi : I → ℝ
  lo_nonneg : ∀ i, 0 ≤ lo i
  bounds : ∀ i, lo i ≤ hi i
  r : I → I → ℝ
  z : ∀ i j, i ≠ j → r i j ≤ 0
  a : I → ℝ
  load : ∀ i, 0 ≤ a i
  b : I → ℝ
  c : I → ℝ

namespace Block

variable (p : Block I)

def box (A : Finset I) : Set (I → ℝ) :=
  Set.Icc (fun i => if i ∈ A then p.lo i else 0) (fun i => if i ∈ A then p.hi i else 0)

theorem nonempty (A : Finset I) : (p.box A).Nonempty := by
  apply Set.nonempty_Icc.mpr
  intro i
  dsimp only
  split
  · exact p.bounds i
  exact le_rfl

private theorem box_lattice {A B : Finset I} {x y : I → ℝ}
    (hx : x ∈ p.box A) (hy : y ∈ p.box B) :
    x ⊓ y ∈ p.box (A ∩ B) ∧ x ⊔ y ∈ p.box (A ∪ B) := by
  have both (i : I) :
      ((if i ∈ A ∩ B then p.lo i else 0) ≤ min (x i) (y i) ∧
        min (x i) (y i) ≤ (if i ∈ A ∩ B then p.hi i else 0)) ∧
      ((if i ∈ A ∪ B then p.lo i else 0) ≤ max (x i) (y i) ∧
        max (x i) (y i) ≤ (if i ∈ A ∪ B then p.hi i else 0)) := by
    have l := p.lo_nonneg i
    have lx := hx.1 i
    have ux := hx.2 i
    have ly := hy.1 i
    have uy := hy.2 i
    by_cases ia : i ∈ A <;> by_cases ib : i ∈ B <;>
      simp [ia, ib, min_def, max_def] at lx ux ly uy ⊢ <;> grind
  exact ⟨⟨fun i => (both i).1.1, fun i => (both i).1.2⟩,
    ⟨fun i => (both i).2.1, fun i => (both i).2.2⟩⟩

variable [Fintype I]

def cost (s : ℝ) (A : Finset I) (y : I → ℝ) : ℝ :=
  (∑ i, ∑ j, p.r i j * (y i * y j)) +
  ∑ i, (-2 * (p.b i + s * p.a i) * y i + if i ∈ A then p.c i else 0)

omit [Fintype I] in
private theorem cross (i j : I) (x y : I → ℝ) :
    p.r i j * (min (x i) (y i) * min (x j) (y j)) +
    p.r i j * (max (x i) (y i) * max (x j) (y j)) ≤
    p.r i j * (x i * x j) + p.r i j * (y i * y j) := by
  rw [← mul_add, ← mul_add]
  by_cases e : i = j
  · subst j
    rcases le_total (x i) (y i) with h|h
    · rw [min_eq_left h, max_eq_right h]
    · rw [min_eq_right h, max_eq_left h, add_comm]
  apply mul_le_mul_of_nonpos_left _ (p.z i j e)
  rcases le_total (x i) (y i) with a|a <;> rcases le_total (x j) (y j) with b|b
  · rw [min_eq_left a, min_eq_left b, max_eq_right a, max_eq_right b]
  · rw [min_eq_left a, min_eq_right b, max_eq_right a, max_eq_left b]
    linarith [mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b)]
  · rw [min_eq_right a, min_eq_left b, max_eq_left a, max_eq_right b]
    linarith [mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b)]
  · rw [min_eq_right a, min_eq_right b, max_eq_left a, max_eq_left b, add_comm]

/-- Ordered submodularity simultaneously in the masks, box variables,
and scalar scores. Arbitrary unary coefficients and fixed charges are allowed. -/
theorem ordered {s t : ℝ} (hst : s ≤ t) (A B : Finset I) (x y : I → ℝ) :
    p.cost s (A ∩ B) (x ⊓ y) + p.cost t (A ∪ B) (x ⊔ y) ≤ p.cost s A x + p.cost t B y := by
  unfold cost
  rw [add_add_add_comm, add_add_add_comm (∑ i, ∑ j, p.r i j * (x i * x j))]
  apply add_le_add
  · rw [← sum_add_distrib, ← sum_add_distrib]
    refine sum_le_sum fun i _ => ?_
    rw [← sum_add_distrib, ← sum_add_distrib]
    exact sum_le_sum fun j _ => p.cross i j x y
  rw [← sum_add_distrib, ← sum_add_distrib]
  refine sum_le_sum fun i _ => ?_
  rw [add_add_add_comm, add_add_add_comm (-2 * (p.b i + s * p.a i) * x i)]
  apply add_le_add
  · change -2 * _ * min (x i) (y i) + -2 * _ * max (x i) (y i) ≤ _
    rcases le_total (x i) (y i) with h|h
    · rw [min_eq_left h, max_eq_right h]
    · rw [min_eq_right h, max_eq_left h]
      linarith [mul_nonneg (mul_nonneg (sub_nonneg.mpr hst) (p.load i)) (sub_nonneg.mpr h)]
  · by_cases ia : i ∈ A <;> by_cases ib : i ∈ B <;> simp [ia, ib]

def value (s : ℝ) (A : Finset I) : ℝ := sInf (p.cost s A '' p.box A)

private theorem continuous_cost (A : Finset I) :
    Continuous (fun z : ℝ × (I → ℝ) => p.cost z.1 A z.2) := by
  unfold cost
  fun_prop

theorem continuous_value (A : Finset I) : Continuous fun s => p.value s A :=
  (isCompact_Icc (α := I → ℝ)).continuous_sInf (f := fun s => p.cost s A)
    (p.continuous_cost A)

theorem attained (s : ℝ) (A : Finset I) :
    ∃ x ∈ p.box A, p.value s A = p.cost s A x ∧
      ∀ y ∈ p.box A, p.cost s A x ≤ p.cost s A y :=
  isCompact_Icc.exists_sInf_image_eq_and_le (p.nonempty A)
    ((p.continuous_cost A).comp (continuous_const.prodMk continuous_id)).continuousOn

theorem value_le (s : ℝ) (A : Finset I) {x : I → ℝ} (hx : x ∈ p.box A) :
    p.value s A ≤ p.cost s A x := by
  obtain ⟨y, _, eq, low⟩ := p.attained s A
  exact eq.le.trans (low x hx)

theorem ordered_value {s t : ℝ} (hst : s ≤ t) (A B : Finset I) :
    p.value s (A ∩ B) + p.value t (A ∪ B) ≤ p.value s A + p.value t B := by
  obtain ⟨x, hx, ex, _⟩ := p.attained s A
  obtain ⟨y, hy, ey, _⟩ := p.attained t B
  obtain ⟨hmin,hmax⟩ := p.box_lattice hx hy
  rw [ex, ey]
  exact (add_le_add (p.value_le s _ hmin) (p.value_le t _ hmax)).trans
    (p.ordered hst A B x y)

def Optimal (s : ℝ) (A : Finset I) := ∀ B, p.value s A ≤ p.value s B

/-- Joining minimizers in increasing score order minimizes at the larger score. -/
theorem join_optimal {s t : ℝ} {A B : Finset I} (hst : s ≤ t)
    (ha : p.Optimal s A) (hb : p.Optimal t B) : p.Optimal t (A ∪ B) := by
  intro C
  exact le_trans (b := p.value t B) (by
    linarith only [p.ordered_value hst A B, ha (A ∩ B)]) (hb C)

theorem exists_greatest (s : ℝ) :
    ∃ A, p.Optimal s A ∧ ∀ B, p.Optimal s B → B ⊆ A := by
  classical
  let F := univ.filter (p.Optimal s)
  have ne : F.Nonempty := by
    obtain ⟨A, -, h⟩ := univ.exists_min_image (p.value s) univ_nonempty
    exact ⟨A, mem_filter.mpr ⟨mem_univ _, fun B => h B (mem_univ _)⟩⟩
  obtain ⟨A, hA, big⟩ := F.exists_max_image Finset.card ne
  have ha := (mem_filter.mp hA).2
  refine ⟨A, ha, fun B hb => ?_⟩
  have hjoin := p.join_optimal le_rfl ha hb
  have eq := eq_of_subset_of_card_le (subset_union_left (s₂ := B))
    (big _ (mem_filter.mpr ⟨mem_univ _, hjoin⟩))
  exact union_eq_left.mp eq.symm

def greatest (s : ℝ) := (p.exists_greatest s).choose

theorem greatest_optimal (s : ℝ) : p.Optimal s (p.greatest s) :=
  (p.exists_greatest s).choose_spec.1

theorem greatest_mono : Monotone p.greatest := by
  intro s t h
  exact subset_union_left.trans ((p.exists_greatest t).choose_spec.2 _
    (p.join_optimal h (p.greatest_optimal s) (p.greatest_optimal t)))

/-- A coordinate can be on in some minimizer iff it is on in the greatest one.
Its activation set is closed by compactness and finiteness of the masks. -/
theorem closed_active (i : I) : IsClosed {s | i ∈ p.greatest s} := by
  let F := univ.filter (fun A : Finset I => i ∈ A)
  have eq : {s | i ∈ p.greatest s} = ⋃ A ∈ F, {s | p.Optimal s A} := by
    ext s
    simp only [F, Set.mem_iUnion, mem_filter, mem_univ, true_and, Set.mem_ofPred_eq]
    constructor
    · exact fun hi => ⟨p.greatest s, hi, p.greatest_optimal s⟩
    · rintro ⟨A, hA, opt⟩
      exact (p.exists_greatest s).choose_spec.2 A opt hA
  rw [eq]
  refine isClosed_biUnion_finset fun A _ => ?_
  simp only [Optimal, Set.ofPred_forall]
  exact isClosed_iInter fun B => isClosed_le (p.continuous_value A) (p.continuous_value B)

/-- At most one threshold per private coordinate. At a finite switch
the greatest minimizer already includes that coordinate. -/
theorem threshold (i : I) :
    (∀ s, i ∉ p.greatest s) ∨ (∀ s, i ∈ p.greatest s) ∨
      ∃ θ : ℝ, ∀ s, i ∈ p.greatest s ↔ θ ≤ s := by
  by_cases on : ∃ s, i ∈ p.greatest s
  · right
    by_cases off : ∃ s, i ∉ p.greatest s
    · right
      obtain ⟨u, hu⟩ := off
      let V := {s | i ∈ p.greatest s}
      have lb : BddBelow V := ⟨u, fun _ hs => le_of_not_gt fun e =>
        hu (p.greatest_mono e.le hs)⟩
      have mem : i ∈ p.greatest (sInf V) := (p.closed_active i).csInf_mem on lb
      exact ⟨sInf V, fun _ => ⟨fun h => csInf_le lb h, fun h => p.greatest_mono h mem⟩⟩
    exact Or.inl (fun s => by_contra fun h => off ⟨s,h⟩)
  exact Or.inl (fun s h => on ⟨s,h⟩)

end Block

abbrev Plane := Fin 2 → ℝ
abbrev Test := Plane × ℝ

/-- Thresholds use a closed half-plane to include switches at equality. -/
def signature (L : Finset Test) (h : Plane) : Finset L :=
  univ.filter fun e => e.val.2 ≤ score e.val.1 h

private theorem signature_card (L : Finset Test) :
    (reached (signature L)).card ≤ 1 + L.card * (L.card + 1) / 2 := by
  have con : Consistent (fun i : L => i.val.1) (signature L) := by
    intro i h k ha hb
    simp only [signature, mem_filter, mem_univ, true_and, not_le] at ha hb
    exact hb.trans_le ha
  simpa only [Fintype.card_coe] using planar_card _ _ con

/-- Equal direction-threshold pairs can be shared, and constant bits
need no test. The resulting set of tests specifies every mask. -/
theorem compress [Fintype I] (m : Plane → Finset I) (v : I → Plane)
    (tests : ∀ i, (∀ h, i ∈ m h ↔ i ∈ m 0) ∨ (∃ θ, ∀ h, i ∈ m h ↔ θ ≤ score (v i) h)) :
    ∃ (L : Finset Test) (decode : Finset L → Finset I),
      L.card ≤ Fintype.card I ∧
      (∀ h, decode (signature L h) = m h) ∧
      (reached m).card ≤ 1 + L.card * (L.card + 1) / 2 := by
  classical
  let S := univ.filter fun i => ¬ ∀ h, i ∈ m h ↔ i ∈ m 0
  have test (i : S) := (tests i.val).resolve_left (mem_filter.mp i.property).2
  choose θ he using test
  let f : S → Test := fun i => (v i.val, θ i)
  let L := univ.image f
  let ind : S → L := fun i => ⟨f i, mem_image_of_mem f (mem_univ i)⟩
  let decode : Finset L → Finset I := fun z => univ.filter fun i =>
    if hi : i ∈ S then ind ⟨i,hi⟩ ∈ z else i ∈ m 0
  have eq (h : Plane) : decode (signature L h) = m h := by
    ext i
    simp only [decode, mem_filter, mem_univ, true_and]
    by_cases hi : i ∈ S
    · rw [dite_eq_left hi]
      exact (mem_filter.trans (and_iff_right (mem_univ _))).trans (he ⟨i,hi⟩ h).symm
    · rw [dite_eq_right hi]
      simp only [S, mem_filter, mem_univ, true_and, not_not] at hi
      exact (hi h).symm
  refine ⟨L, decode, ?_, eq, ?_⟩
  · exact card_image_le.trans (by simpa using S.card_le_univ)
  · have sub : reached m ⊆ (reached (signature L)).image decode := by
      intro M hM
      obtain ⟨h, rfl⟩ := (mem_reached m).mp hM
      exact mem_image.mpr ⟨signature L h, (mem_reached _).mpr ⟨h, rfl⟩, eq h⟩
    exact (card_le_card sub).trans (card_image_le.trans (signature_card L))

section Assembly

variable {B : Type*} [Fintype B] [DecidableEq B]
    {J : B → Type*} [∀ b, Fintype (J b)] [∀ b, DecidableEq (J b)]
    (p : ∀ b, Block (J b)) (v : B → Plane)

/-- A complete private mask on the disjoint union of the blocks. -/
def mask (h : Plane) : Finset (Sigma J) :=
  univ.sigma fun b => (p b).greatest (score (v b) h)

def part (M : Finset (Sigma J)) (b : B) : Finset (J b) :=
  univ.filter (fun i => (⟨b, i⟩ : Sigma J) ∈ M)

@[simp] theorem part_mask (h : Plane) (b : B) :
    part (mask p v h) b = (p b).greatest (score (v b) h) := by
  ext i
  simp [part, mask]

def Feasible (M : Finset (Sigma J)) (x : ∀ b, J b → ℝ) : Prop :=
  ∀ b, x b ∈ (p b).box (part M b)

def total (h : Plane) (M : Finset (Sigma J)) (x : ∀ b, J b → ℝ) : ℝ :=
  ∑ b, (p b).cost (score (v b) h) (part M b) (x b)

def Conditional (h : Plane) (M : Finset (Sigma J)) : Prop :=
  ∃ x, Feasible p M x ∧ ∀ N y, Feasible p N y → total p v h M x ≤ total p v h N y

theorem conditional (h : Plane) : Conditional p v h (mask p v h) := by
  choose x hx heq _ using fun b =>
    (p b).attained (score (v b) h) ((p b).greatest (score (v b) h))
  refine ⟨x, fun b => by rw [part_mask]; exact hx b, fun N y hy => ?_⟩
  refine sum_le_sum fun b _ => ?_
  rw [part_mask, ← heq]
  exact ((p b).greatest_optimal _ _).trans ((p b).value_le _ _ (hy b))

/-- The signed two-feature activation-mask cover. The actual set of
different threshold tests has size at most the total number of indicators.
Every feature point, including points on any number of threshold lines,
has a conditional minimizer with one of the listed masks. -/
theorem cover :
    ∃ (L : Finset Test) (decode : Finset L → Finset (Sigma J)),
      L.card ≤ ∑ b, Fintype.card (J b) ∧
      (∀ h, decode (signature L h) = mask p v h) ∧
      (reached (mask p v)).card ≤ 1 + L.card * (L.card + 1) / 2 ∧
      ∀ h, ∃ A ∈ reached (mask p v), Conditional p v h A := by
  have tests (i : Sigma J) :
      (∀ h, i ∈ mask p v h ↔ i ∈ mask p v 0) ∨
      (∃ θ, ∀ h, i ∈ mask p v h ↔ θ ≤ score (v i.1) h) := by
    obtain ⟨b,i⟩ := i
    rcases (p b).threshold i with never | always | ⟨θ,hθ⟩
    · left; simp [mask, never]
    · left; simp [mask, always]
    · right; exact ⟨θ, by simp [mask,hθ]⟩
  obtain ⟨L,dec,hn,hd,hc⟩ := compress (mask p v) (fun i => v i.1) tests
  rw [Fintype.card_sigma] at hn
  exact ⟨L, dec, hn, hd, hc, fun h =>
    ⟨mask p v h, (mem_reached _).mpr ⟨h,rfl⟩, conditional p v h⟩⟩

/-- Every sublevel test reduces to the fixed-mask programs. This also
preserves infeasibility and any attained optimum. The feature map, core
cost and feasibility conditions can be arbitrary and may depend on the mode. -/
theorem reduce {T X : Type*} [Fintype T] (domain : T → Set X) (feature : T → X → Plane)
    (base : T → X → ℝ) :
    ∃ (K : ℕ) (jobs : Finset (T × Finset (Sigma J))),
      K ≤ ∑ b, Fintype.card (J b) ∧
      jobs.card ≤ Fintype.card T * (1 + K * (K+1) / 2) ∧
      ∀ r : ℝ,
        (∃ t w M x, w ∈ domain t ∧ Feasible p M x ∧
          base t w + total p v (feature t w) M x ≤ r) ↔
        (∃ j ∈ jobs, ∃ w ∈ domain j.1, ∃ x, Feasible p j.2 x ∧
          base j.1 w + total p v (feature j.1 w) j.2 x ≤ r) := by
  obtain ⟨L, _, hn, _, hc, opt⟩ := cover p v
  refine ⟨L.card, univ ×ˢ reached (mask p v), hn, ?_, fun r => ⟨?_, ?_⟩⟩
  · rw [card_product, card_univ]
    exact Nat.mul_le_mul_left _ hc
  · rintro ⟨t,w,M,x,hw,hx,hcost⟩
    obtain ⟨A,hA,y,hy,best⟩ := opt (feature t w)
    exact ⟨(t,A), mem_product.mpr ⟨mem_univ _,hA⟩, w,hw,y,hy,
      (add_le_add le_rfl (best M x hx)).trans hcost⟩
  · rintro ⟨⟨t,M⟩, -,w,hw,x,hx,hcost⟩
    exact ⟨t,w,M,x,hw,hx,hcost⟩

end Assembly

/-! ## Bounded components

Use affine tests on lifted parameters. Each component has a finite
table of descriptions, with a fixed number of validity inequalities.
Different table sizes can be padded by always-invalid descriptions.
For two hubs the lift is the two coordinates and their three quadratic
monomials. There are at most four statuses per private variable and
two validity inequalities per variable.
-/

namespace Components

variable {d q : ℕ} {C D : Type*} [Fintype C] [Fintype D]

structure Row (d : ℕ) where
  slope : Fin d → ℝ
  intercept : ℝ

def Row.eval (r : Row d) (h : Fin d → ℝ) : ℝ := score r.slope h + r.intercept

structure Chart (d q : ℕ) where
  cost : Row d
  test : Fin q → Row d

def Valid (a : Chart d q) (h : Fin d → ℝ) : Prop := ∀ i, 0 ≤ (a.test i).eval h

variable (a : C → D → Chart d q)

/-- One description per component is valid and of minimum cost. -/
def Best (h : Fin d → ℝ) (x : C → D) : Prop :=
  ∀ i, Valid (a i (x i)) h ∧
    ∀ j, Valid (a i j) h → (a i (x i)).cost.eval h ≤ (a i j).cost.eval h

private abbrev Index (C D : Type*) (q : ℕ) := C × D × (Fin q ⊕ D)

/-- One Boolean test per validity row and per ordered comparison.
Both directions of a comparison are present, so ties are retained. -/
private def row (i : Index C D q) : Row d :=
  let r := a i.1 i.2.1
  match i.2.2 with
  | .inl k => r.test k
  | .inr j =>
    let t := a i.1 j
    ⟨t.cost.slope - r.cost.slope, t.cost.intercept - r.cost.intercept⟩

private def signs (h : Fin d → ℝ) : Finset (Index C D q) :=
  univ.filter fun i => 0 ≤ (row a i).eval h

private theorem mem_test {i : C} {x : D} {h : Fin d → ℝ} {k : Fin q} :
    (i, x, Sum.inl k) ∈ signs a h ↔ 0 ≤ ((a i x).test k).eval h := by
  rw [signs, mem_filter, and_iff_right (mem_univ _)]
  rfl

private theorem mem_cmp {i : C} {x y : D} {h : Fin d → ℝ} :
    (i, x, Sum.inr y) ∈ signs a h ↔ (a i x).cost.eval h ≤ (a i y).cost.eval h := by
  rw [signs, mem_filter, and_iff_right (mem_univ _)]
  simp only [row, Row.eval, score,
    Pi.sub_apply, sub_mul, sum_sub_distrib]
  rw [sub_add_sub_comm, sub_nonneg]

private theorem transfer {h k : Fin d → ℝ} (heq : signs a h = signs a k)
    {x : C → D} (hx : Best a h x) : Best a k x := by
  intro i
  have valid (j) : Valid (a i j) h ↔ Valid (a i j) k := by
    unfold Valid
    exact forall_congr' fun l => by rw [← mem_test, ← mem_test, heq]
  refine ⟨(valid _).mp (hx i).1, fun j hj => ?_⟩
  rw [← mem_cmp, ← heq, mem_cmp]
  exact (hx i).2 j ((valid _).mpr hj)

omit [Fintype C] in
private theorem exists_best (h : Fin d → ℝ) (good : ∀ i, ∃ j, Valid (a i j) h) :
    ∃ x, Best a h x := by
  classical
  have one (i : C) : ∃ j, Valid (a i j) h ∧
      ∀ l, Valid (a i l) h → (a i j).cost.eval h ≤ (a i l).cost.eval h := by
    let S := univ.filter fun j => Valid (a i j) h
    obtain ⟨j,hj⟩ := good i
    obtain ⟨x,hx,hmin⟩ := S.exists_min_image (fun l => (a i l).cost.eval h)
      ⟨j, mem_filter.mpr ⟨mem_univ _,hj⟩⟩
    exact ⟨x, (mem_filter.mp hx).2, fun l hl => hmin l (mem_filter.mpr ⟨mem_univ _,hl⟩)⟩
  choose x hx using one
  exact ⟨x,hx⟩

/-- A list of simultaneous optimal descriptions covers every parameter
at which each component has a valid description. With two hubs, use
d = 5, q = 2m and |D| = 4^m for a maximum of m private coordinates.
The bound counts Boolean comparison patterns directly. -/
theorem cover :
    ∃ L : Finset (C → D),
      L.card ≤ ∑ k ∈ Iic d,
        (Fintype.card C * (Fintype.card D * (q + Fintype.card D))).choose k ∧
      ∀ h, (∀ i, ∃ j, Valid (a i j) h) → ∃ x ∈ L, Best a h x := by
  classical
  have hm : Consistent (fun i => (row a i).slope) (signs a) := by
    intro i h k hh hk
    rw [signs,mem_filter,and_iff_right (mem_univ _)] at hh
    rw [signs,mem_filter,and_iff_right (mem_univ _),not_le] at hk
    exact lt_of_add_lt_add_right (hk.trans_le hh)
  have bound := card_le _ _ hm
  let S := (reached (signs a)).filter (fun s => ∃ h x, signs a h = s ∧ Best a h x)
  have witnesses (s : S) := (mem_filter.mp s.property).2
  choose h x spec using witnesses
  refine ⟨univ.image x, ?_, ?_⟩
  · have le : S.card ≤ (reached (signs a)).card := card_filter_le _ _
    refine card_image_le.trans ?_
    rw [card_univ, Fintype.card_coe]
    apply le.trans
    simpa only [Index, Fintype.card_prod, Fintype.card_sum, Fintype.card_fin] using bound
  · intro u good
    obtain ⟨y,hy⟩ := exists_best a u good
    let s : S := ⟨signs a u, mem_filter.mpr
      ⟨(mem_reached _).mpr ⟨u,rfl⟩, u,y,rfl,hy⟩⟩
    exact ⟨x s, mem_image_of_mem _ (mem_univ s), transfer a (spec s).1 (spec s).2⟩


/-- Linear and quadratic monomials of the two hub values. -/
def lift (h : Plane) (j : Fin 5) : ℝ :=
  match j.val with
  | 0 => h 0
  | 1 => h 1
  | 2 => h 0 ^ 2
  | 3 => h 0 * h 1
  | _ => h 1 ^ 2

/-- Given sound and complete private active-set tables, a common list
of masks attains every conditional minimum on the hub domain. Soundness
only requires a valid chart to bound its mask value from above. The matching
lower bound comes from completeness. -/
theorem two_hub {M : C → Type*} [∀ i, Nonempty (M i)] (m : ℕ)
    (table : C → Fin (4^m) → Chart 5 (2*m))
    (ind : ∀ i, Fin (4^m) → M i) (value : ∀ i, Plane → M i → ℝ) (domain : Set Plane)
    (sound : ∀ h ∈ domain, ∀ i j, Valid (table i j) (lift h) →
      value i h (ind i j) ≤ (table i j).cost.eval (lift h))
    (complete : ∀ h ∈ domain, ∀ i (A : M i), ∃ j,
      Valid (table i j) (lift h) ∧ ind i j = A ∧ (table i j).cost.eval (lift h) ≤ value i h A) :
    ∃ L : Finset (∀ i, M i),
      L.card ≤ ∑ k ∈ Iic 5, (Fintype.card C * (2*m*4^m + 16^m)).choose k ∧
      ∀ h ∈ domain, ∃ A ∈ L, ∀ B : ∀ i, M i,
        ∑ i, value i h (A i) ≤ ∑ i, value i h (B i) := by
  classical
  obtain ⟨S,hcount,hcover⟩ := cover table
  let decode := fun x : C → Fin (4^m) => fun i => ind i (x i)
  refine ⟨S.image decode, card_image_le.trans ?_, fun h hh => ?_⟩
  · have hsize : 4^m * (2*m + 4^m) = 2*m*4^m + (16:ℕ)^m := by
      rw [Nat.mul_add, ← mul_pow, Nat.mul_comm (4^m) (2*m), show (4:ℕ) * 4 = 16 by rfl]
    simpa only [Fintype.card_fin, hsize] using hcount
  · have good (i : C) : ∃ j, Valid (table i j) (lift h) := by
      obtain ⟨j,hj,_⟩ := complete h hh i (Classical.arbitrary (M i))
      exact ⟨j,hj⟩
    obtain ⟨x,hx,opt⟩ := hcover (lift h) good
    refine ⟨decode x, mem_image_of_mem decode hx, fun B => sum_le_sum fun i _ => ?_⟩
    obtain ⟨j,hj,_,le⟩ := complete h hh i (B i)
    exact (sound h hh i (x i) (opt i).1).trans (((opt i).2 j hj).trans le)

end Components
end Minlp.ActivationCovers
