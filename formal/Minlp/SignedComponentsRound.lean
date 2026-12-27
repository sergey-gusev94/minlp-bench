module

public import Minlp.SignedComponents
public import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset

@[expose] public section

/-!
# Conditional Bernoulli replacement outside the positive components

At a single box point use the product of the Bernoulli probabilities.
The one- and two-coordinate identities give all means and all edges.
Convexity then combines these replacements over any original finite law.
-/

noncomputable section
namespace Minlp.SignedGraph

open Set Finset
open scoped Classical

variable {V : Type} [Fintype V] {G : SimpleGraph V} {P : Set V}

private def value (b : Bool) : ℝ := if b then 1 else 0

def bern (x : ℝ) (b : Bool) : ℝ := if b then x else 1-x

def probability (x : V → ℝ) (ω : Assignment P) : ℝ :=
  ∏ i : ↥(Pᶜ), bern (x i) (ω i)

theorem probability_nonneg {x : V → ℝ} (hx : x ∈ box V) (ω : Assignment P) :
    0 ≤ probability x ω := by
  apply prod_nonneg
  intro i _
  unfold bern
  split
  · exact (hx i).1
  · exact sub_nonneg.mpr (hx i).2

theorem probability_total (x : V → ℝ) :
    ∑ ω : Assignment P, probability x ω = 1 := by
  unfold probability
  rw [← Fintype.prod_sum (fun i : ↥(Pᶜ) => bern (x i))]
  simp [bern]

private theorem factor (x : V → ℝ) (g : ↥(Pᶜ) → Bool → ℝ) :
    (∑ ω : Assignment P, probability x ω * ∏ i, g i (ω i)) =
      ∏ i : ↥(Pᶜ), ∑ b, bern (x i) b*g i b := by
  rw [Fintype.prod_sum]
  exact sum_congr rfl fun ω _ => (prod_mul_distrib).symm

private def test (i k : ↥(Pᶜ)) (b : Bool) : ℝ := if i = k then value b else 1

private theorem test_prod (i : ↥(Pᶜ)) (ω : Assignment P) :
    (∏ k, test i k (ω k)) = bit ω i := by
  unfold test bit
  rw [prod_ite_eq,ite_eq_left (Finset.mem_univ i),dite_eq_right i.property]
  rfl

omit [Fintype V] in
private theorem test_avg (x : V → ℝ) (i k : ↥(Pᶜ)) :
    (∑ b, bern (x k) b*test i k b) = if i = k then x k else 1 := by
  by_cases h : i = k <;> simp [test,h,bern,value]

private theorem single_bit (x : V → ℝ) (i : ↥(Pᶜ)) :
    ∑ ω : Assignment P, probability x ω * bit ω i = x i := by
  simp_rw [← test_prod i]
  rw [factor]
  simp_rw [test_avg]
  rw [prod_ite_eq,ite_eq_left (Finset.mem_univ i)]

private theorem pair_bits (x : V → ℝ) (i j : ↥(Pᶜ)) (hne : i ≠ j) :
    ∑ ω : Assignment P, probability x ω * (bit ω i * bit ω j) = x i * x j := by
  have hf (k : ↥(Pᶜ)) :
      (∑ b, bern (x k) b*(test i k b * test j k b)) =
        (if i = k then x k else 1) * (if j = k then x k else 1) := by
    by_cases h : i = k
    · subst k
      simp [test,hne.symm,bern,value]
    · simpa only [test,ite_eq_right h,one_mul] using test_avg x j k
  simp_rw [← test_prod i,← test_prod j,← prod_mul_distrib]
  rw [factor x (fun k b => test i k b * test j k b)]
  simp_rw [hf]
  rw [prod_mul_distrib,prod_ite_eq,prod_ite_eq,ite_eq_left (Finset.mem_univ i),ite_eq_left (Finset.mem_univ j)]

/-- Leave positive vertices unchanged at each original atom. -/
def replace (x : V → ℝ) (ω : Assignment P) (i : V) := if i ∈ P then x i else bit ω i

theorem replace_mean (x : V → ℝ) (i : V) :
    ∑ ω : Assignment P, probability x ω * replace x ω i = x i := by
  by_cases hi : i ∈ P
  · simp only [replace,ite_eq_left hi,← sum_mul,probability_total,one_mul]
  · simpa only [replace,ite_eq_right hi] using single_bit x (P := P) ⟨i,hi⟩

theorem replace_edge (x : V → ℝ) {i j : V} (hne : i ≠ j) :
    ∑ ω : Assignment P, probability x ω * (replace x ω i * replace x ω j) = x i * x j := by
  by_cases hi : i ∈ P
  · have he (ω : Assignment P) : replace x ω i = x i := ite_eq_left hi
    simp_rw [he, mul_left_comm _ (x i),← mul_sum,replace_mean]
  by_cases hj : j ∈ P
  · have he (ω : Assignment P) : replace x ω j = x j := ite_eq_left hj
    simp_rw [he,← mul_assoc,← sum_mul,replace_mean]
  · simpa only [replace,ite_eq_right hi,ite_eq_right hj] using
      pair_bits x (P := P) ⟨i,hi⟩ ⟨j,hj⟩ (fun h => hne (congrArg Subtype.val h))

private theorem replace_slice {x : V → ℝ} (hx : x ∈ box V) (ω : Assignment P) :
    Slice G P ω (probability x ω) (probability x ω • atom (replace x ω)) := by
  refine ⟨probability_nonneg hx ω,fun i hi => ?_,fun i j _ hi => ?_,fun i j _ hj => ?_,fun c => ?_⟩
  · exact congrArg (probability x ω * ·) (ite_eq_right hi)
  · change probability x ω*(replace x ω i * replace x ω j) = bit ω i*(probability x ω * replace x ω j)
    rw [show replace x ω i = bit ω i from ite_eq_right hi,mul_left_comm]
  · change probability x ω*(replace x ω i * replace x ω j) = probability x ω*replace x ω i*bit ω j
    rw [show replace x ω j = bit ω j from ite_eq_right hj,mul_assoc]
  · let y (i : Vert c) := x i.1
    have eq (i : Vert c) : replace x ω i.1 = y i := ite_eq_left i.1.2
    refine ⟨atom y,subset_convexHull ℝ _ ⟨y,fun i => hx i.1,rfl⟩,
      fun i => ?_,fun i => ?_,fun i j _ => ?_⟩
    all_goals simp only [Prod.smul_fst,Prod.smul_snd,Pi.smul_apply,atom,eq]

theorem mixture_atom (G : SimpleGraph V) (P : Set V) {x : V → ℝ} (hx : x ∈ box V) :
    Mixture G P (atom x) := by
  refine ⟨probability x,fun ω => probability x ω • atom (replace x ω),
    replace_slice hx,probability_total x,replace_mean x,fun i j e => replace_edge x e.ne,
    fun i hi => ?_⟩
  simp only [Prod.smul_snd,Pi.smul_apply,smul_eq_mul,atom,
    replace,ite_eq_left hi,← sum_mul,probability_total,one_mul]

theorem mixture_of_moments (G : SimpleGraph V) (P : Set V) {u : Point V}
    (hu : u ∈ moments V) : Mixture G P u := by
  apply convexHull_min _ (mixture_convex G P) hu
  rintro _ ⟨x,hx,rfl⟩
  exact mixture_atom G P hx

end Minlp.SignedGraph
