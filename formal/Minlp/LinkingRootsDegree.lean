module

public import Minlp.LinkingRoots
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Basic

@[expose] public section

/-!
# Algebraic bounds for linking-oracle outputs

A selected scalar generates a single finite extension of ℚ. Evaluating
all coordinates and products stays inside that field. Comparing two
candidates requires at most the product of the respective degrees.
-/

noncomputable section
namespace Minlp.LinkingRoots
open LinkingOracle Polynomial IntermediateField

/-- The integrality clause rules out transcendental numbers, whose
minimal polynomial would have degree zero by convention. -/
def Degree (d : ℕ) (x : ℝ) : Prop := IsIntegral ℚ x ∧ (minpoly ℚ x).natDegree ≤ d

variable {x y z : ℝ} {d e : ℕ} {K : IntermediateField ℚ ℝ} {p q : ℝ[X]}

theorem RationalPoly.root (h : RationalPoly p) (hp : p ≠ 0) (zero : p.eval x = 0)
    (hd : p.natDegree ≤ d) : Degree d x := by
  obtain ⟨r, rfl⟩ := h
  have hn : r ≠ 0 := fun eq => hp (by simp [eq])
  rw [eval_map_algebraMap] at zero
  rw [natDegree_map] at hd
  refine ⟨(show IsAlgebraic ℚ x from ⟨r, hn, zero⟩).isIntegral, ?_⟩
  exact (natDegree_le_of_dvd (minpoly.dvd ℚ x zero) hn).trans hd

theorem event_degree {T : Finset ℝ[X]} (rat : ∀ p ∈ T, RationalPoly p)
    (hd : ∀ p ∈ T, p.natDegree ≤ d) (hx : x ∈ events T) : Degree d x := by
  obtain ⟨p, hp, hx⟩ := Finset.mem_biUnion.mp hx
  obtain ⟨hn, hz⟩ := mem_roots'.mp (Multiset.mem_toFinset.mp hx)
  exact (rat p hp).root hn hz (hd p hp)

theorem Degree.of_mem [FiniteDimensional ℚ K] (hd : Module.finrank ℚ K ≤ d)
    (hx : x ∈ K) : Degree d x := by
  have hi : IsIntegral ℚ x := IntermediateField.isIntegral_iff.mp
    (Algebra.IsIntegral.isIntegral (R := ℚ) (⟨x, hx⟩ : K))
  refine ⟨hi, ?_⟩
  rw [← IntermediateField.adjoin.finrank hi]
  exact (finrank_le_of_le_right (adjoin_simple_le_iff.mpr hx)).trans hd

theorem Degree.rat (r : ℚ) (hd : 1 ≤ d) : Degree d r := by
  apply Degree.of_mem (K := ⊥) _ (IntermediateField.algebraMap_mem _ r)
  simpa using hd

theorem Degree.generated (hx : Degree d x) (hz : z ∈ ℚ⟮x⟯) : Degree d z := by
  let := IntermediateField.adjoin.finiteDimensional hx.1
  exact Degree.of_mem ((IntermediateField.adjoin.finrank hx.1).le.trans hx.2) hz

theorem Degree.joint (hx : Degree d x) (hy : Degree e y) (hz : z ∈ ℚ⟮x, y⟯) :
    Degree (d*e) z := by
  let := finiteDimensional_adjoin_pair hx.1 hy.1
  refine Degree.of_mem ?_ hz
  rw [← Set.singleton_union, adjoin_union]
  apply (finrank_sup_le _ _).trans
  rw [IntermediateField.adjoin.finrank hx.1, IntermediateField.adjoin.finrank hy.1]
  exact Nat.mul_le_mul hx.2 hy.2

theorem RationalPoly.eval_mem (hp : RationalPoly p) (hx : x ∈ K) : p.eval x ∈ K := by
  obtain ⟨r, rfl⟩ := hp
  rw [eval_map_algebraMap]
  have eq := aeval_algHom_apply K.val (⟨x, hx⟩ : K) r
  exact eq.symm ▸ (aeval (⟨x, hx⟩ : K) r).property

theorem RationalPoly.quotient (hp : RationalPoly p) (hq : RationalPoly q)
    (hx : Degree d x) : Degree d (p.eval x / q.eval x) := by
  have h := mem_adjoin_simple_self ℚ x
  exact hx.generated (div_mem (hp.eval_mem h) (hq.eval_mem h))

theorem RationalPoly.at_rat (hp : RationalPoly p) (r : ℚ) : ∃ a : ℚ, (a : ℝ) = p.eval (r : ℝ) :=
  mem_bot.mp (hp.eval_mem (K := ⊥) (IntermediateField.algebraMap_mem _ r))

theorem RationalPoly.integer (hp : RationalPoly p) (hq : RationalPoly q) (n : ℤ) :
    ∃ r : ℚ, (r : ℝ) = p.eval (n : ℝ) / q.eval (n : ℝ) := by
  have hn : (n : ℝ) ∈ (⊥ : IntermediateField ℚ ℝ) := intCast_mem _ n
  exact mem_bot.mp (div_mem (hp.eval_mem hn) (hq.eval_mem hn))

variable {b a : Piece}

theorem RationalPiece.value_mem (hb : RationalPiece b) (hx : x ∈ K) :
    b.value x ∈ K := div_mem (hb.P.eval_mem hx) (hb.Q.eval_mem hx)

theorem RationalPiece.value_degree (hb : RationalPiece b) (hx : Degree d x) :
    Degree d (b.value x) := hb.P.quotient hb.Q hx

theorem RationalPiece.compare_degree (hb : RationalPiece b) (ha : RationalPiece a)
    (hx : Degree d x) (hy : Degree e y) :
    Degree (d*e) (b.value x - a.value y) :=
  hx.joint hy (sub_mem (hb.value_mem (mem_adjoin_pair_left ℚ x y))
    (ha.value_mem (mem_adjoin_pair_right ℚ x y)))

theorem RationalPiece.integer_trial (hb : RationalPiece b) {t : ℝ × ℝ}
    (ht : t ∈ b.trials true) :
    ∃ (n : ℤ) (r : ℚ), t = ((n : ℝ), (r : ℝ)) := by
  obtain ⟨⟨_, hn⟩, eq⟩ := b.trials_valid true ht
  obtain ⟨n, he⟩ := hn rfl
  obtain ⟨r, hr⟩ := hb.P.integer hb.Q n
  exact ⟨n, r, Prod.ext he.symm (eq.symm.trans ((congrArg b.value he.symm).trans hr.symm))⟩

/-- A common degree bound applies simultaneously to all basic and
nonbasic coordinates and their products with the scalar. -/
theorem RationalBasis.outputs {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J]
    {B : Basis I J} (h : RationalBasis B) (hx : x ∈ K) :
    (∀ i, B.coordinates x i ∈ K ∧ x * B.coordinates x i ∈ K) ∧
    (∀ j, (B.r j).eval x / x ∈ K ∧ x * ((B.r j).eval x / x) ∈ K) ∧
    B.numerator.eval x / B.denominator.eval x ∈ K := by
  refine ⟨fun i => ?_, fun j => ?_, div_mem (h.numerator.eval_mem hx) (h.denominator.eval_mem hx)⟩
  · have hi := div_mem ((h.basic i).eval_mem hx) (h.denominator.eval_mem hx)
    exact ⟨hi, mul_mem hx hi⟩
  · have hj := div_mem ((h.r j).eval_mem hx) hx
    exact ⟨hj, mul_mem hx hj⟩

/-- Each bounded-degree real occurs among the roots of an explicit nonzero
rational polynomial with that degree bound. -/
theorem Degree.polynomial (hx : Degree d x) :
    ∃ p : ℝ[X], RationalPoly p ∧ p ≠ 0 ∧ p.natDegree ≤ d ∧ p.eval x = 0 := by
  refine ⟨(minpoly ℚ x).map (algebraMap ℚ ℝ), ⟨_, rfl⟩, ?_, ?_, ?_⟩
  · exact Polynomial.map_ne_zero (minpoly.ne_zero hx.1)
  · rw [natDegree_map]
    exact hx.2
  · rw [eval_map_algebraMap]
    exact minpoly.aeval ℚ x

/-- In a constant piece one can replace the midpoint of two algebraic
endpoints by a rational sample. Thus the output needs only degree 2k+2
even if the two endpoints belong to different fields. -/
theorem RationalPiece.real_trial (hb : RationalPiece b) {k : ℕ}
    (hp : b.P.natDegree ≤ k+2) (hq : b.Q.natDegree ≤ k+1)
    {t : ℝ × ℝ} (ht : t ∈ b.trials false) :
    ∃ x ∈ Set.Ioo b.l b.u, b.value x = t.2 ∧ Degree (2*k+2) x ∧ Degree (2*k+2) t.2 := by
  obtain ⟨⟨hi, _⟩, he⟩ := b.trials_valid false ht
  suffices ∃ x ∈ Set.Ioo b.l b.u, b.value x = t.2 ∧ Degree (2*k+2) x by
    obtain ⟨x, hx, eq, hd⟩ := this
    exact ⟨x, hx, eq, hd, eq ▸ hb.value_degree hd⟩
  by_cases hz : b.stationary = 0
  · obtain ⟨r, hl, hu⟩ := exists_rat_btwn (hi.1.trans hi.2)
    exact ⟨r, ⟨hl, hu⟩, (b.constant hz ⟨hl, hu⟩ hi).trans he, Degree.rat _ (by omega)⟩
  simp only [Piece.trials, Bool.false_eq_true, ite_false, Piece.realCandidates, hz] at ht
  obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp ht
  have hr := Multiset.mem_toFinset.mp (Finset.mem_filter.mp hx).1
  exact ⟨x, hi, rfl, hb.stationary.root hz ((mem_roots hz).mp hr) (b.degree_bound hp hq)⟩

end Minlp.LinkingRoots
