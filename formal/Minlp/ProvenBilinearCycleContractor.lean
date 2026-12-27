module

public import Minlp.BilinearCycle

@[expose] public section

/-!
# Cost and outward rounding of bilinear cycle products

For the enclosure in `report/theory/bilinear-cycle-contractor/method.tex`, count
one operation for each interval sum, difference, signed scaling or product.
The coefficients are exact scalars. Each interval operation may widen its
result, without any requirement that the widening rule be monotone.
-/

noncomputable section
namespace Minlp.BilinearCycle

/-- Apply the rounding rule to the result of one interval operation. -/
def countedOperation (widen : Band → Band) (result : Band) : StateM ℕ Band :=
  fun n => (widen result, n + 1)

/-- Right multiplication by one step matrix. The two entries that use the
shifted residual band share its computation. -/
def countedStep (widen : Band → Band) (P : Box) (e : Row) : StateM ℕ Box := do
  let op := countedOperation widen
  let r ← op (e.band - NonemptyInterval.pure e.d)
  let A ← op ((← op (scale (-e.b) P.A)) + (← op (scale e.a P.B)))
  let B ← op ((← op (corners r P.A)) + (← op (scale e.c P.B)))
  let C ← op ((← op (scale (-e.b) P.C)) + (← op (scale e.a P.D)))
  let D ← op ((← op (corners r P.C)) + (← op (scale e.c P.D)))
  return ⟨A, B, C, D⟩

/-- Compute the enclosure and count the scalar interval operations. -/
def countedProduct (widen : Band → Band) : List Row → Box × ℕ
  | [] => (⟨1, 0, 0, 1⟩, 0)
  | e :: es =>
    let (P, n) := countedProduct widen es
    (countedStep widen P e).run n

/-- The exact evaluator gives the same four intervals as the cycle filter. -/
theorem countedProduct_exact (es : List Row) : (countedProduct id es).1 = product es := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    rw [product, ← ih]
    rfl

/-- One subtraction, six scalings, two interval products and four additions
per row. This counts interval operations, independently of endpoint bit sizes. -/
theorem countedProduct_cost (widen : Band → Band) (es : List Row) :
    (countedProduct widen es).2 = 13 * es.length := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    change (countedProduct widen es).2 + 13 = _
    rw [ih, List.length_cons, Nat.mul_succ]

private lemma scale_mono (x : ℝ) {I J : Band} (h : I ≤ J) : scale x I ≤ scale x J := by
  apply NonemptyInterval.coe_subset_coe.mp
  change Set.uIcc (x * I.fst) (x * I.snd) ⊆ Set.uIcc (x * J.fst) (x * J.snd)
  rw [← Set.image_const_mul_uIcc, ← Set.image_const_mul_uIcc,
    Set.uIcc_of_le I.fst_le_snd, Set.uIcc_of_le J.fst_le_snd]
  exact Set.image_mono (NonemptyInterval.coe_subset_coe.mpr h)

private lemma corners_comm (I J : Band) : corners I J = corners J I := by
  unfold corners scale
  rw [mul_comm I.fst J.fst, mul_comm I.fst J.snd, mul_comm I.snd J.fst,
    mul_comm I.snd J.snd, sup_sup_sup_comm]

private lemma corners_mono {I J I' J' : Band} (hi : I ≤ I') (hj : J ≤ J') :
    corners I J ≤ corners I' J' := by
  calc
    _ ≤ corners I J' := sup_le_sup (scale_mono _ hj) (scale_mono _ hj)
    _ ≤ _ := by
      rw [corners_comm I, corners_comm I']
      exact sup_le_sup (scale_mono _ hi) (scale_mono _ hi)

private def Encloses (P Q : Box) : Prop :=
  Q.A ≤ P.A ∧ Q.B ≤ P.B ∧ Q.C ≤ P.C ∧ Q.D ≤ P.D

private lemma product_encloses (widen : Band → Band) (hw : ∀ I, I ≤ widen I) (es : List Row) :
    Encloses (countedProduct widen es).1 (product es) := by
  have add {I J I' J' : Band} (hi : I ≤ I') (hj : J ≤ J') :
      I + J ≤ widen (widen I' + widen J') := by
    have hu := hi.trans (hw _)
    have hv := hj.trans (hw _)
    exact le_trans ⟨add_le_add hu.1 hv.1, add_le_add hu.2 hv.2⟩ (hw _)
  induction es with
  | nil => exact ⟨le_rfl, le_rfl, le_rfl, le_rfl⟩
  | cons e es ih =>
    obtain ⟨hA, hB, hC, hD⟩ := ih
    have hr := hw (e.band - NonemptyInterval.pure e.d)
    exact ⟨add (scale_mono (-e.b) hA) (scale_mono e.a hB),
      add (corners_mono hr hA) (scale_mono e.c hB),
      add (scale_mono (-e.b) hC) (scale_mono e.a hD),
      add (corners_mono hr hC) (scale_mono e.c hD)⟩

/-- Widening after each arithmetic operation in the matrix product retains
every starting value compatible with the residual bands. -/
theorem rounded_projection (widen : Band → Band) (hw : ∀ I, I ≤ widen I)
    {I : Band} {t : ℝ} {es : List Row} (ht : t ∈ I) (h : Fits t es t) :
    t ∈ retained I (countedProduct widen es).1 := by
  obtain ⟨hA, hB, hC, hD⟩ := product_encloses widen hw es
  exact projection_of_enclosure ht h hA hB hC hD

/-! ## Exact product triangles

A triangle already admits empty outputs and isolated points. At zero the
quadratic may hold even though the original equations are inconsistent.
-/

/-- The exact equation `u * v = p`. -/
def productRow (p : ℝ) : Row := ⟨1, 0, 0, -p, 0⟩

def triangle (p q r : ℝ) : List Row := [productRow p, productRow q, productRow r]

/-- For a triangle, compare the filter with the true projection, allowing
unrestricted intermediate coordinates. At zero both incident products must
vanish, whereas the quadratic only forces one of them to vanish. -/
theorem triangle_projection (I : Band) (p q r x : ℝ) :
    (x ∈ retained I (product (triangle p q r)) ↔ x ∈ I ∧ q * x ^ 2 = p * r) ∧
    (Fits x (triangle p q r) x ↔
      (x ≠ 0 ∧ q * x ^ 2 = p * r) ∨ (x = 0 ∧ p = 0 ∧ r = 0)) := by
  have zero : (0 : Band) = NonemptyInterval.pure 0 := rfl
  have one : (1 : Band) = NonemptyInterval.pure 1 := rfl
  have sc (s t : ℝ) : scale s (NonemptyInterval.pure t) = NonemptyInterval.pure (s * t) :=
    sup_idem _
  have co (s t : ℝ) : corners (NonemptyInterval.pure s) (NonemptyInterval.pure t) =
      NonemptyInterval.pure (s * t) := (sup_idem _).trans (sc s t)
  constructor
  · simp only [retained, Set.mem_ofPred_eq, triangle, productRow, product, appendStep, zero, one,
      sc, co, NonemptyInterval.pure_add_pure, NonemptyInterval.pure_sub_pure,
      NonemptyInterval.mem_pure, neg_zero, mul_zero, zero_mul, mul_one, one_mul, zero_add,
      add_zero, sub_self, zero_sub, neg_neg]
    rw [eq_comm (a := (0 : ℝ)), sub_eq_zero, mul_comm _ q]
  · simp only [triangle, Fits, productRow, Row.residual, zero, NonemptyInterval.mem_pure,
      zero_mul, one_mul, add_zero, ← sub_eq_add_neg, sub_eq_zero, exists_eq_right]
    constructor
    · rintro ⟨y, hp, z, hq, hr⟩
      by_cases hx : x = 0
      · right
        exact ⟨hx, by simpa [hx] using hp.symm, by simpa [hx] using hr.symm⟩
      left
      refine ⟨hx, ?_⟩
      rw [← hp, ← hq, ← hr]
      ring
    · rintro (⟨hx, he⟩ | ⟨rfl, rfl, rfl⟩)
      · refine ⟨p / x, by rw [mul_comm, div_mul_cancel₀ _ hx], r / x, ?_, div_mul_cancel₀ _ hx⟩
        rw [div_mul_div_comm, ← sq, ← he, mul_div_cancel_right₀ _ (pow_ne_zero 2 hx)]
      · exact ⟨1, zero_mul _, q, one_mul _, mul_zero _⟩

/-- Both an empty output and a spurious singleton occur with exact data. -/
theorem triangle_degenerate {I : Band} (hI : 0 ∈ I) {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    (∀ r < 0, retained I (product (triangle p q r)) = ∅) ∧
    retained I (product (triangle p q 0)) = {0} ∧
    ∀ x, ¬Fits x (triangle p q 0) x := by
  have quad (x : ℝ) : q * x ^ 2 = p * 0 ↔ x = 0 := by
    simp [mul_eq_zero, hq.ne']
  refine ⟨?_, ?_, ?_⟩
  · intro r hr
    apply Set.eq_empty_of_forall_notMem
    intro x hx
    have h := ((triangle_projection I p q r x).1.mp hx).2
    exact (mul_neg_of_pos_of_neg hp hr).not_ge (h ▸ mul_nonneg hq.le (sq_nonneg x))
  · ext x
    rw [(triangle_projection I p q 0 x).1, quad]
    rw [Set.mem_singleton_iff]
    exact ⟨And.right, fun h => ⟨h.symm ▸ hI, h⟩⟩
  · intro x
    rw [(triangle_projection I p q 0 x).2, quad]
    simp [hp.ne']

end Minlp.BilinearCycle
