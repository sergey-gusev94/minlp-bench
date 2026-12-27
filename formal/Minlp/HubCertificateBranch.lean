module

public import Minlp.HubCertificateQP
public import Minlp.SubmodularDual

@[expose] public section

/-!
# Sparse certificates for the two-hub branches

For each listed order we request its nonempty prefixes. The empty prefix
is shared by all orders. At most `1 + n * (n + 1)` box witnesses are used
per branch. All checks and the displayed lower bound use rational arithmetic.
-/

namespace Minlp.TwoHub.Data

open GreedySubmod Finset
variable {ι : Type*} [Fintype ι]

/-- A single shared empty query and one query per nonempty prefix. -/
abbrev Query (S : Finset (OrderIndex ι)) := Option (S × Fin (Fintype.card ι))

variable {S : Finset (OrderIndex ι)}

def pattern : Query S → ι → Bool
  | none => fun _ => false
  | some (σ,k) => fun i => decide ((σ.val i).val < k.val + 1)

def prior (σ : S) (k : Fin (Fintype.card ι)) : Query S :=
  if h : k.val = 0 then none else some (σ, ⟨k.val - 1,by omega⟩)

theorem prior_set (σ : S) (k : Fin (Fintype.card ι)) :
    {i | pattern (prior σ k) i} = first σ.val k.val := by
  unfold prior
  split
  · next h => simp [h,first_zero,pattern]
  · next h => simp [pattern,Nat.sub_add_cancel (show 1 ≤ k.val by omega),first]

/-- Only the listed orders have fields in the certificate. -/
structure Mixture (ι : Type*) [Fintype ι] where
  orders : Finset (OrderIndex ι)
  weight : orders → ℚ
  point : Query orders → (Bool ⊕ ι) → ℚ

namespace Mixture
variable (D : Data ι) (δ : Bool × Bool) (M : Mixture ι)

def Valid : Prop :=
  M.orders.card ≤ Fintype.card ι + 1 ∧
  (∀ σ, 0 ≤ M.weight σ) ∧ (∑ σ, M.weight σ) = 1 ∧
  ∀ q, BoxRational.Certificate D.Q D.b (D.limit δ (pattern q)) (M.point q)

instance : Decidable (Valid D δ M) := by unfold Valid; infer_instance

def evaluate (q : Query M.orders) : ℚ := D.total δ (pattern q) (M.point q)

def difference (σ : M.orders) (i : ι) : ℚ :=
  M.evaluate D δ (some (σ,σ.val i)) - M.evaluate D δ (prior σ (σ.val i))

def lowerBound : ℚ :=
  M.evaluate D δ none + ∑ i, min 0 (∑ σ, M.weight σ * M.difference D δ σ i)

theorem query_count (valid : M.Valid D δ) :
    Fintype.card (Query M.orders) ≤ Fintype.card ι * (Fintype.card ι + 1) + 1 := by
  simp only [Query, Fintype.card_option, Fintype.card_prod, Fintype.card_coe, Fintype.card_fin]
  rw [mul_comm]
  exact Nat.add_le_add_right (Nat.mul_le_mul_left _ valid.1) _

open scoped Classical

private theorem sum_support {R : Type*} [AddCommMonoid R] (g : OrderIndex ι → R)
    (zero : ∀ σ ∉ S, g σ = 0) : (∑ σ : S, g σ.val) = ∑ σ, g σ := by
  rw [← Finset.sum_subtype S (fun _ => Iff.rfl) g]
  exact sum_subset (subset_univ _) fun σ _ h => zero σ h

noncomputable def extend (σ : OrderIndex ι) : ℚ :=
  if h : σ ∈ M.orders then M.weight ⟨σ,h⟩ else 0

theorem bound_eq (psd : BoxRational.PSD D.Q) (valid : M.Valid D δ) :
    (M.lowerBound D δ : ℝ) = bound (D.branch δ) M.extend := by
  have eq (q : Query M.orders) : (M.evaluate D δ q : ℝ) = D.branch δ {i | pattern q i} :=
    (D.certified δ psd (valid.2.2.2 q)).symm
  have diff (σ : M.orders) (i : ι) :
      (M.difference D δ σ i : ℝ) = greedy (D.branch δ) σ.val i := by
    rw [difference,Rat.cast_sub,eq,eq,prior_set,greedy_first]
    simp [pattern,first]
  have row (i : ι) : (∑ σ : M.orders, (M.weight σ : ℝ) * greedy (D.branch δ) σ.val i) =
      ∑ σ, (M.extend σ : ℝ) * greedy (D.branch δ) σ i := by
    rw [← sum_support (S := M.orders) _ (by intro σ h; simp [extend,h])]
    simp [extend]
  simp only [lowerBound,Rat.cast_add,eq,Rat.cast_sum,Rat.cast_min,Rat.cast_zero,
    Rat.cast_mul,diff,row,bound]
  simp [pattern]

theorem lower (psd : BoxRational.PSD D.Q) (sub : D.problem.Submodular)
    (valid : M.Valid D δ) (A : Set ι) : (M.lowerBound D δ : ℝ) ≤ D.branch δ A := by
  rw [M.bound_eq D δ psd valid]
  apply GreedySubmod.lower _ (D.branch_submodular δ sub)
  · intro σ
    unfold extend
    split
    · exact valid.2.1 _
    exact le_rfl
  rw [← sum_support (S := M.orders) _ (by intro σ h; simp [extend,h])]
  simpa [extend] using valid.2.2.1

/-- A sharp rational branch certificate always exists. -/
theorem complete (psd : BoxRational.PSD D.Q) (sub : D.problem.Submodular) :
    ∃ M : Mixture ι, M.Valid D δ ∧ IsLeast (Set.range (D.branch δ)) (M.lowerBound D δ : ℝ) := by
  obtain ⟨m,hpos,hsum,hcard,least⟩ :=
    certificate _ (D.branch_submodular δ sub) (D.branch_rational δ psd)
  let S := univ.filter fun σ => m σ ≠ 0
  have zero (σ) (h : σ ∉ S) : m σ = 0 := by simpa [S] using h
  choose point cert using fun q : Query S => BoxRational.exists_certificate D.Q D.b _
    D.symm (D.limit_nonneg δ (pattern q))
  let W : Mixture ι := ⟨S,fun σ => m σ.val,point⟩
  have valid : W.Valid D δ :=
    ⟨hcard,fun σ => hpos σ.val,(sum_support m zero).trans hsum,cert⟩
  have ext : W.extend = m := by
    funext σ
    by_cases h : σ ∈ S
    · simp [extend,W,h]
    simp [extend,W,h,zero σ h]
  refine ⟨W, valid, ?_⟩
  rw [W.bound_eq D δ psd valid,ext]
  exact least

end Mixture
end Minlp.TwoHub.Data
