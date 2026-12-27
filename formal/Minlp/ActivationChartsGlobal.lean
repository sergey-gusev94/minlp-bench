module

public import Minlp.ActivationChartsCover
public import Minlp.ActivationChartsModel
public import Minlp.BoxRationalExistence

@[expose] public section

/-!
# Global optimizer for bounded components after deleting two hubs

Every private mask from the certified face enumeration is paired with
the four hub masks. For each pair a rational point and the coordinate
signs of its gradient certify the fixed-mask optimum. Comparing those
rational values suffices for the original problem over all real points.
-/

noncomputable section

namespace Minlp.ActivationCharts.Model
open Finset ActivationCovers

variable {C : Type*} {J : C → Type*} [Fintype C] [∀ i, Fintype (J i)]
  [∀ i, DecidableEq (J i)] (D : Model J) {m : ℕ} (v : Cover D.block m)

def jobs : Finset (Job J) := univ ×ˢ v.masks

theorem jobs_bound : (D.jobs v).card ≤ 4 * faces (Fintype.card C) m := by
  rw [jobs, card_product, card_univ, Fintype.card_finset, Fintype.card_fin]
  exact Nat.mul_le_mul_left _ v.mask_count

/-- Replacement preserves the hub values and hub indicators. All comparisons
are with the original objective on the original boxes. -/
theorem substitute (A : Job J) (x : Coord J → ℝ) (hx : x ∈ D.feasible A) :
    ∃ B ∈ D.jobs v, B.1 = A.1 ∧ ∃ y ∈ D.feasible B,
      (∀ k, y (.inl k) = x (.inl k)) ∧ D.total B y ≤ D.total A x := by
  let h : Plane := fun k => x (.inl k)
  let z : Private J := fun i k => x (atBlock i k)
  have eq : join h z = x := by
    funext k
    cases k <;> rfl
  obtain ⟨hh,hz⟩ := (D.feasible_iff A h z).mp (eq.symm ▸ hx)
  obtain ⟨B, hB, hmin⟩ := v.optimal h
  choose y hy ey using fun i => ((D.block i).attained h (B i)).1
  refine ⟨(A.1,B), mem_product.mpr ⟨mem_univ _,hB⟩, rfl, join h y,
    (D.feasible_iff _ _ _).mpr ⟨hh,hy⟩, fun _ => rfl, ?_⟩
  conv_rhs => rw [← eq]
  rw [split_total, split_total]
  refine add_le_add le_rfl (sum_le_sum fun i _ => ?_)
  exact (ey i).trans_le ((hmin i (A.2 i)).trans
    (((D.block i).attained h (A.2 i)).2 ⟨z i,hz i,rfl⟩))

def price (A : Job J) (y : Coord J → ℚ) : ℚ :=
  BoxRational.value D.Q D.b y + D.charge A

def Checked (r : D.jobs v → Coord J → ℚ) :=
  ∀ j : D.jobs v, BoxRational.Certificate D.Q D.b (D.limit j.val) (r j)

def Winner (r : D.jobs v → Coord J → ℚ) (j : D.jobs v) :=
  ∀ k : D.jobs v, D.price j.val (r j) ≤ D.price k.val (r k)

instance (r : D.jobs v → Coord J → ℚ) : Decidable (D.Checked v r) := by
  unfold Checked
  infer_instance

instance (r : D.jobs v → Coord J → ℚ) (j : D.jobs v) : Decidable (D.Winner v r j) := by
  unfold Winner
  infer_instance

theorem records : ∃ r, D.Checked v r ∧ ∃ j, D.Winner v r j := by
  choose r hr using fun j : D.jobs v =>
    BoxRational.exists_certificate D.Q D.b (D.limit j.val) D.symm (D.limit_nonneg _)
  obtain ⟨A,hA,_⟩ := v.optimal 0
  have he : (univ : Finset (D.jobs v)).Nonempty :=
    ⟨⟨(∅,A),mem_product.mpr ⟨mem_univ _,hA⟩⟩,mem_univ _⟩
  obtain ⟨j,_,hj⟩ := univ.exists_min_image (fun j : D.jobs v => D.price j.val (r j)) he
  exact ⟨r,hr,j,fun k => hj k (mem_univ k)⟩

theorem sound {r : D.jobs v → Coord J → ℚ} (hr : D.Checked v r)
    {j : D.jobs v} (hj : D.Winner v r j) :
    (fun k => (r j k : ℝ)) ∈ D.feasible j.val ∧
    D.total j.val (fun k => (r j k : ℝ)) = (D.price j.val (r j) : ℝ) ∧
    ∀ A x, x ∈ D.feasible A → (D.price j.val (r j) : ℝ) ≤ D.total A x := by
  refine ⟨(hr j).feasible_cast, ?_, ?_⟩
  · rw [total, price, BoxRational.cost_cast, Rat.cast_add]
  intro A x hx
  obtain ⟨B,hB,_,y,hy,_,he⟩ := D.substitute v A x hx
  let k : D.jobs v := ⟨B,hB⟩
  apply (Rat.cast_le.mpr (hj k)).trans
  apply le_trans _ he
  rw [price, Rat.cast_add]
  exact add_le_add_left ((hr k).sound D.symm D.psd hy) _

/-- The sign tree, fixed-mask certificates and a least rational value can
be supplied together. The bound counts solves of full fixed-mask QPs. -/
theorem solve (d : ℕ) (hd : ∀ i, Fintype.card (J i) ≤ d) :
    ∃ (w : Cover D.block d) (r : D.jobs w → Coord J → ℚ) (j : D.jobs w),
      w.record.tests ≤ rows (Fintype.card C) d * (faces (Fintype.card C) d * 3) ∧
      (D.jobs w).card ≤ 4 * faces (Fintype.card C) d ∧
      D.Checked w r ∧ D.Winner w r j ∧
      (fun k => (r j k : ℝ)) ∈ D.feasible j.val ∧
      D.total j.val (fun k => (r j k : ℝ)) = (D.price j.val (r j) : ℝ) ∧
      ∀ A x, x ∈ D.feasible A → (D.price j.val (r j) : ℝ) ≤ D.total A x := by
  obtain ⟨w⟩ := cover_exists D.block hd
  obtain ⟨r,hr,j,hj⟩ := D.records w
  exact ⟨w,r,j,w.test_count,D.jobs_bound w,hr,hj,D.sound w hr hj⟩

end Minlp.ActivationCharts.Model
