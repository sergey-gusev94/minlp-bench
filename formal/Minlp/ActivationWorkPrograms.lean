module

public import Minlp.ActivationWorkLP
public import Minlp.RationalPolytopeQPEquality

@[expose] public section

/-!
# Short witnesses for the original linearly constrained QPs

Fix the zero side of each complementary pair at an existing solution.
Stationarity, primal and dual feasibility and these zero conditions form
a rational linear system. The nonnegative-system bound therefore controls
the size of a complete optimality certificate. A normalized Farkas vector
handles the alternative of infeasibility.
-/

noncomputable section
namespace Minlp.ActivationWork
open Finset RationalPolytopeQP

variable {I J : Type*} {k : ℕ}

structure ProgramSize (P : Program I J) (k : ℕ) : Prop where
  lhs : ∀ j i, Small k (P.rows.lhs j i)
  rhs : ∀ j, Small k (P.rows.rhs j)
  q : ∀ i l, Small k (P.Q i l)
  b : ∀ i, Small k (P.b i)
  constant : Small k P.k

def qpBits (r n k : ℕ) :=
  replySize (r+(r+(r+(n+n)))) (n+r) k + replySize r n k

section KKT
variable [DecidableEq J] (P : Program I J) (active : J → Bool)

abbrev Conditions (I J : Type*) := J ⊕ J ⊕ J ⊕ I ⊕ I

private def kktRow : Conditions I J → I ⊕ J → ℚ
  | .inl j => Sum.elim (P.rows.lhs j) 0
  | .inr (.inl j) => Sum.elim 0 (Pi.single j 1)
  | .inr (.inr (.inl j)) =>
      if active j then Sum.elim (fun i => -P.rows.lhs j i) 0
      else Sum.elim 0 (Pi.single j (-1))
  | .inr (.inr (.inr (.inl i))) => Sum.elim (P.Q i) (fun j => -P.rows.lhs j i)
  | .inr (.inr (.inr (.inr i))) => Sum.elim (fun l => -P.Q i l) (fun j => P.rows.lhs j i)

private def right : Conditions I J → ℚ
  | .inl j => P.rows.rhs j
  | .inr (.inl _) => 0
  | .inr (.inr (.inl j)) => if active j then -P.rows.rhs j else 0
  | .inr (.inr (.inr (.inl i))) => P.b i
  | .inr (.inr (.inr (.inr i))) => -P.b i

private theorem lhs_size (h : ProgramSize P k) (r : Conditions I J) (l : I ⊕ J) :
    Small k (kktRow P active r l) := by
  have z : Small k ((0 : ℚ) : ℝ) := by simpa using (Small.zero (k := k))
  have u : Small k ((1 : ℚ) : ℝ) := by simpa using (Small.one (k := k))
  rcases r with j|j|j|i|i
  · cases l
    · exact h.lhs _ _
    · exact z
  · rcases l with i|i
    · exact z
    · simp only [kktRow,Sum.elim_inr,Pi.single_apply]
      split <;> first | exact z | exact u
  · cases e : active j <;> cases l <;> simp only [kktRow,e,Bool.false_eq_true,
      ↓reduceIte,Sum.elim_inl,Sum.elim_inr,Pi.single_apply,Rat.cast_neg]
    · exact z
    · split
      · simpa using (Small.one (k := k)).neg
      · exact z
    · exact (h.lhs _ _).neg
    · exact z
  · cases l
    · exact h.q _ _
    · simp only [kktRow,Sum.elim_inr,Rat.cast_neg]
      exact (h.lhs _ _).neg
  · cases l
    · simp only [kktRow,Sum.elim_inl,Rat.cast_neg]
      exact (h.q _ _).neg
    · exact h.lhs _ _

omit [DecidableEq J] in
private theorem right_size (h : ProgramSize P k) (r : Conditions I J) :
    Small k (right P active r) := by
  rcases r with j|j|j|i|i
  · exact h.rhs _
  · simpa [right] using (Small.zero (k := k))
  · cases e : active j
    · simpa [right,e] using (Small.zero (k := k))
    · simpa [right,e] using (h.rhs j).neg
  · exact h.b _
  · simpa [right] using (h.b i).neg

variable [Fintype I] [Fintype J]

private theorem kkt (x : I → ℚ) (u : J → ℚ) :
    (∀ r, right P active r ≤ ∑ t, kktRow P active r t * Sum.elim x u t) ↔
      (∀ j, 0 ≤ P.rows.residual x j) ∧ (∀ j, 0 ≤ u j) ∧
      (∀ j, if active j then P.rows.residual x j ≤ 0 else u j ≤ 0) ∧
      ∀ i, BoxRational.slope P.Q P.b x i = ∑ j, P.rows.lhs j i * u j := by
  simp only [Sum.forall,Fintype.sum_sum_type]
  refine and_congr ?_ (and_congr ?_ (and_congr ?_ ?_))
  · simp [right,kktRow,Rows.residual]
  · simp [right,kktRow,Pi.single_apply,ite_mul]
  · apply forall_congr'
    intro j
    cases e : active j <;> simp [right,kktRow,e,Rows.residual,Pi.single_apply,ite_mul]
  · rw [← forall_and]
    apply forall_congr'
    intro i
    simp only [right,kktRow,Sum.elim_inl,Sum.elim_inr,neg_mul,sum_neg_distrib,BoxRational.slope]
    constructor
    · rintro ⟨a,b⟩; linarith
    · intro eq; constructor <;> linarith

end KKT

variable [Fintype I] [Fintype J] {P : Program I J}

theorem ProgramSize.check (h : ProgramSize P k) (symm : ∀ i j, P.Q i j = P.Q j i)
    (bound : Bornology.IsBounded P.rows.domain) :
    ∃ w, P.Check w ∧ (∀ i, Small (qpBits (Fintype.card J) (Fintype.card I) k) (w.x i)) ∧
      ∀ j, Small (qpBits (Fintype.card J) (Fintype.card I) k) (w.u j) := by
  classical
  obtain ⟨⟨f,x,u⟩,hw⟩ := P.check_exists symm bound
  cases f
  · change P.rows.homogeneous.Dual u at hw
    obtain ⟨v,hv,sv⟩ := dual P.rows.homogeneous (fun _ => rfl) h.lhs h.rhs ⟨u,hw⟩
    refine ⟨⟨false,0,v⟩,hv,?_,fun j => (sv j).mono (Nat.le_add_left _ _)⟩
    intro i
    change Small _ ((0 : ℚ) : ℝ)
    rw [Rat.cast_zero]
    exact Small.zero
  change P.rows.Certificate P.Q P.b x u at hw
  let tag := fun j => decide (P.rows.residual x j = 0)
  have he : ∀ r, right P tag r ≤ ∑ t, kktRow P tag r t * Sum.elim x u t := by
    apply (kkt _ _ _ _).mpr
    refine ⟨hw.1,hw.2.1,fun j => ?_,hw.2.2.2⟩
    simp only [tag,decide_eq_true_eq]
    split
    · next e => exact e.le
    · next e => exact ((mul_eq_zero.mp (hw.2.2.1 j)).resolve_right e).le
  obtain ⟨v,hv,sv⟩ := primal (kktRow P tag) (right P tag) (lhs_size P tag h)
    (right_size P tag h) ⟨_,he⟩
  let y := fun i => v (.inl i)
  let w := fun j => v (.inr j)
  have eq : Sum.elim y w = v := by funext t; cases t <;> rfl
  have ok := (kkt P tag y w).mp (by rw [eq]; exact hv)
  simp only [Conditions,Fintype.card_sum] at sv
  refine ⟨⟨true,y,w⟩,?_,fun i => (sv (.inl i)).mono (Nat.le_add_right _ _),
    fun j => (sv (.inr j)).mono (Nat.le_add_right _ _)⟩
  change P.rows.Certificate P.Q P.b y w
  refine ⟨ok.1,ok.2.1,fun j => ?_,ok.2.2.2⟩
  have ht := ok.2.2.1 j
  split at ht
  · exact mul_eq_zero_of_right _ (ht.antisymm (ok.1 j))
  · exact mul_eq_zero_of_left (ht.antisymm (ok.2.1 j)) _

/-- Real feasibility below a threshold admits a short rational certificate,
including when equalities are represented by pairs of opposing rows. -/
theorem ProgramSize.threshold (h : ProgramSize P k)
    (symm : ∀ i j, P.Q i j = P.Q j i) (psd : BoxRational.PSD P.Q)
    (bound : Bornology.IsBounded P.rows.domain) (r : ℚ) :
    (∃ y ∈ P.rows.domain, P.eval y ≤ (r : ℝ)) ↔
      ∃ x : I → ℚ, (∀ j, 0 ≤ P.rows.residual x j) ∧ P.value x ≤ r ∧
        ∀ i, Small (qpBits (Fintype.card J) (Fintype.card I) k) (x i) := by
  constructor
  · rintro ⟨y,hy,le⟩
    obtain ⟨w,hw,hx,_⟩ := h.check symm bound
    obtain ⟨yes,hv⟩ := hw.lower symm psd hy
    rw [Program.Check,ite_eq_left yes] at hw
    exact ⟨w.x,hw.1,Rat.cast_le.mp (hv.trans le),hx⟩
  · rintro ⟨x,hx,le,_⟩
    exact (P.threshold symm bound r).mpr ⟨x,hx,le⟩

end Minlp.ActivationWork
