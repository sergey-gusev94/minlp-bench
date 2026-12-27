module

public import Minlp.DoubleAnchorBase
public import Mathlib.Analysis.Convex.Mul

@[expose] public section

/-! # The common law and necessary inequalities of the joint hull -/

namespace Minlp.DoubleAnchor
open AnchorEnvelope
noncomputable section

variable {n : ℕ} {a b m v t : ℝ} {q w : Fin n → ℝ} {μ : Law}

/-- A finite convex combination gives one law with both moments, including
all selections for the leaf and product coordinates. -/
theorem hull_law (h : (m,v,t,q,w) ∈ convexHull ℝ (graph n a b)) :
    ∃ ρ : Law, ρ.Fits a b m q w ∧ ρ.expect (fun x => x^2) = v ∧
      ρ.expect (fun x => 1/x) = t := by
  classical
  obtain ⟨ι,_,p,z,hp,hp1,hz,he⟩ := mem_convexHull_iff_exists_fintype.mp h
  let e := (Fintype.equivFin ι).symm
  let ρ : Law := ⟨Fintype.card ι,fun i => p (e i),fun i => (z (e i)).1⟩
  refine ⟨ρ, ⟨fun i => ⟨hp _,(hz _).1⟩, (e.sum_comp p).trans hp1,?_,fun j => ?_⟩,?_,?_⟩
  · refine (e.sum_comp fun i => p i*(z i).1).trans ?_
    simpa [Prod.fst_sum] using congrArg Prod.fst he
  · refine ⟨fun i => ρ.p i*(z (e i)).2.2.2.1 j,fun i => ⟨mul_nonneg (hp _)
      ((hz _).2.2.2 j).1.1,mul_le_of_le_one_right (hp _) ((hz _).2.2.2 j).1.2⟩,?_,?_⟩
    · refine (e.sum_comp fun i => p i*(z i).2.2.2.1 j).trans ?_
      simpa [Prod.fst_sum,Prod.snd_sum,Finset.sum_apply] using
        congrArg (fun y : Point n => y.2.2.2.1 j) he
    · refine (e.sum_comp fun i => p i*(z i).2.2.2.1 j*(z i).1).trans ?_
      have hmul (i : ι) : p i*(z i).2.2.2.1 j*(z i).1 = p i*(z i).2.2.2.2 j := by
        rw [((hz i).2.2.2 j).2]; ring
      simp_rw [hmul]
      simpa [Prod.snd_sum,Finset.sum_apply] using congrArg (fun y : Point n => y.2.2.2.2 j) he
  · refine (e.sum_comp fun i => p i*(z i).1^2).trans ?_
    have eq (i : ι) := (hz i).2.1
    simpa [Prod.snd_sum,Prod.fst_sum,eq] using congrArg (fun y : Point n => y.2.1) he
  · refine (e.sum_comp fun i => p i*(1/(z i).1)).trans ?_
    have eq (i : ι) := (hz i).2.2.1
    simpa [Prod.snd_sum,Prod.fst_sum,eq] using congrArg (fun y : Point n => y.2.2.1) he

/-- Linear combinations of expectations can use pointwise minorants. -/
theorem expect_le (h : μ.Valid a b) {f g ψ : ℝ → ℝ} {c d : ℝ}
    (hle : ∀ x ∈ Set.Icc a b, ψ x ≤ c*f x + d*g x) :
    μ.expect ψ ≤ c*μ.expect f + d*μ.expect g := by
  unfold Law.expect
  rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  refine (mul_le_mul_of_nonneg_left (hle _ (h i).2) (h i).1).trans_eq ?_
  ring

/-- Necessity for any law that realizes the call envelope. -/
theorem necessary (ha : 0 < a) (hab : a < b)
    (hμ : μ.Fits a b m q w) (he : μ.Envelope m q w)
    (h : (m,v,t,q,w) ∈ convexHull ℝ (graph n a b)) :
    (μ.expect (fun x => x^2) ≤ v ∧ v ≤ secantValue a b m (fun x => x^2)) ∧
    (μ.expect (fun x => 1/x) ≤ t ∧ t ≤ secantValue a b m (fun x => 1/x)) ∧ Tests a b v t μ := by
  obtain ⟨ν,hν,rfl,rfl⟩ := hull_law h
  have hsq := (Even.convexOn_pow (𝕜 := ℝ) even_two).subset
    (Set.subset_univ (Set.Icc a b)) (convex_Icc _ _)
  have hr := (reciprocal (m := m) ha hab).1
  refine ⟨⟨he.least hab hsq hμ hν,upper hab hsq hν⟩,
    ⟨he.least hab hr hμ hν,upper hab hr hν⟩,fun z hz => ⟨?_,?_⟩⟩
  · refine (he.least hab (A_convex ha hab hz) hμ hν).trans ?_
    rw [sub_eq_add_neg,← neg_mul,← one_mul (ν.expect (fun x => x^2))]
    apply expect_le hν.1
    intro x hx
    exact (A_le ha hab hz hx).trans_eq (by ring)
  · refine (he.least hab (B_convex ha hab hz) hμ hν).trans ?_
    rw [← neg_one_mul (ν.expect (fun x => x^2))]
    apply expect_le hν.1
    intro x hx
    exact (B_le ha hab hz hx).trans_eq (by ring)

/-- Lift atomwise feasible moments while retaining the original leaf
fractions. The hull closure under finite convex combinations suffices. -/
theorem lift (h : μ.Fits a b m q w) (f g : ℝ → ℝ)
    (hfg : ∀ x ∈ Set.Icc a b, ∀ y : Fin n → ℝ, (∀ j, y j ∈ Set.Icc 0 1) →
      (x,f x,g x,y,fun j => x*y j) ∈ convexHull ℝ (graph n a b)) :
    (m,μ.expect f,μ.expect g,q,w) ∈ convexHull ℝ (graph n a b) := by
  obtain ⟨z,hz,he,hx⟩ := AnchorEnvelope.points h f
  let u (i : Fin μ.size) : Point n := ((z i).1,(z i).2.1,g (μ.x i),(z i).2.2)
  have hu (i : Fin μ.size) : u i ∈ convexHull ℝ (graph n a b) := by
    have hw : (z i).2.2.2 = fun j => (z i).1*(z i).2.2.1 j := funext fun j => ((hz i).2.2 j).2
    unfold u
    rw [(hz i).2.1,← hx i]
    change (_, _, _, (z i).2.2.1, (z i).2.2.2) ∈ _
    rw [hw]
    exact hfg _ (hz i).1 (z i).2.2.1 (fun j => ((hz i).2.2 j).1)
  have hs : ∑ i, μ.p i • u i = (m,μ.expect f,μ.expect g,q,w) := by
    refine Prod.ext ?_ (Prod.ext ?_ (Prod.ext ?_ ?_))
    · simpa [u,Prod.fst_sum] using congrArg Prod.fst he
    · simpa [u,Prod.snd_sum,Prod.fst_sum] using congrArg (fun p => p.2.1) he
    · simp [u,Prod.snd_sum,Prod.fst_sum,Law.expect]
    · simpa [u,Prod.snd_sum] using congrArg (fun p => p.2.2) he
  rw [← hs]
  exact (convex_convexHull ℝ _).sum_mem (fun i _ => (h.1 i).1) h.2.1 (fun i _ => hu i)

end
end Minlp.DoubleAnchor
