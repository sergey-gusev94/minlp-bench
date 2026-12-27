module

public import Minlp.RecourseFactorWork
public import Minlp.AllocationWorkModel
public import Minlp.RecourseChart

@[expose] public section

/-!
# Linear programs used to construct the recourse chart and its cells

The external operation is rational linear optimization on a compact
polyhedron, possibly empty. Its successful answer must be a basic optimum.
We bound the size of that point from a square subsystem, then charge the
dense query, recomputation of the objective and the comparison separately.
-/

noncomputable section
namespace Minlp.RecourseWork

open Finset RationalElimination BorderedZ AllocationWork ReachableCurvature.Model
open scoped Classical Matrix

variable {K V D : Type} [Fintype V] [Fintype D] {n b : ℕ}

def liftQ (x : V → ℚ) : V → ℝ := fun i => x i

def linear (a : V → ℚ) : (V → ℝ) →ₗ[ℝ] ℝ where
  toFun := lin a
  map_add' _ _ := by simp [lin,mul_add,sum_add_distrib]
  map_smul' _ _ := by
    simp only [lin,Pi.smul_apply,smul_eq_mul,RingHom.id_apply,mul_sum]
    exact sum_congr rfl fun i _ => by ring

/-- Columns are stored by their chart index. -/
def chartMap (T : D → V → ℚ) : (D → ℝ) →L[ℝ] (V → ℝ) :=
  (LinearMap.pi (fun i => linear (fun j => T j i))).toContinuousLinearMap

omit [Fintype V] in
theorem chart_apply (T : D → V → ℚ) (y : D → ℝ) (i : V) :
    chartMap T y i = ∑ j, (T j i : ℝ) * y j := rfl

omit [Fintype V] in
theorem chart_sum (T : D → V → ℚ) (y : D → ℝ) :
    chartMap T y = ∑ j, y j • liftQ (T j) := by
  ext i
  simp [chart_apply,Finset.sum_apply,liftQ,mul_comm]

def dot (a x : V → ℚ) := total fun i => mul (read (a i)) (read (x i))

theorem dot_cast (a x : V → ℚ) : ((dot a x).result : ℝ) = lin a (liftQ x) := by
  simp [dot,mul,binary,AllocationWork.read,lin,liftQ]

theorem dot_size {a x : V → ℚ} (hn : Fintype.card V ≤ n)
    (ha : ∀ i, Small b (a i)) (hx : ∀ i, Small b (x i)) :
    Sized b (n*4+1) (dot a x) :=
  Sized.sum hn fun i => (Sized.input (ha i)).times (Sized.input (hx i))

structure Poly (K V : Type) where
  A : Matrix K V ℚ
  rhs : K → ℚ

namespace Poly

variable (P : Poly K V)

def rows : Rows K (V → ℝ) := ⟨fun i => linear (P.A i), fun i => P.rhs i⟩

theorem mem {x : V → ℝ} :
    x ∈ P.rows.domain ↔ ∀ i, lin (P.A i) x ≤ (P.rhs i : ℝ) := Iff.rfl

theorem closed : IsClosed P.rows.domain := by
  unfold Rows.domain
  rw [Set.ofPred_forall]
  exact isClosed_iInter fun i => isClosed_le (P.rows.lhs i).continuous_of_finiteDimensional
    continuous_const

def Fits (L : ℕ) := (∀ i j, Small L (P.A i j)) ∧ (∀ i, Small L (P.rhs i))

/-- A square subsystem of active constraints uniquely determines the answer. -/
def Basic (x : V → ℚ) : Prop :=
  ∃ f : V → K, ∀ y : V → ℚ, (P.A.submatrix f id *ᵥ y = P.rhs ∘ f) ↔ y = x

theorem point_size {x : V → ℚ} (hp : P.Fits b) (hn : Fintype.card V ≤ n)
    (hx : P.Basic x) (j : V) : Small (solveBits (n+1) b) (x j) := by
  obtain ⟨f,hf⟩ := hx
  have e := (hf _).mp (solve_consistent _ _ ⟨x,(hf x).mpr rfl⟩)
  rw [← e]
  apply (solve_small (A := P.A.submatrix f id) (b := P.rhs ∘ f)
    (fun i k => hp.1 (f i) k) (fun i => hp.2 (f i)) j).mono
  unfold solveBits detBits
  gcongr

end Poly

/-- Only the individual LP solver has an external polynomial work hypothesis.
All bounds are uniform in the dimensions, row count and rational widths. -/
structure LP where
  coefficient : ℕ
  degree : ℕ
  run : ∀ {K V : Type} [Fintype K] [Fintype V],
    Poly K V → (V → ℚ) → Option (V → ℚ) × ℕ
  correct : ∀ {K V : Type} [Fintype K] [Fintype V] (P : Poly K V) (c : V → ℚ),
    IsCompact P.rows.domain →
    match (run P c).1 with
    | none => P.rows.domain = ∅
    | some x => P.Basic x ∧ liftQ x ∈ P.rows.domain ∧
        ∀ y ∈ P.rows.domain, lin c y ≤ lin c (liftQ x)
  cost : ∀ {K V : Type} [Fintype K] [Fintype V] (P : Poly K V) (c : V → ℚ)
    (N L : ℕ), IsCompact P.rows.domain → Fintype.card V ≤ N → Fintype.card K ≤ N →
    P.Fits L → (∀ i, Small L (c i)) → (run P c).2 ≤ coefficient * (1+N+L)^degree

namespace LP
variable [Fintype K] (O : LP) (P : Poly K V) (c : V → ℚ)

def point := (O.run P c).1.getD 0

theorem optimum (hc : IsCompact P.rows.domain) (hne : P.rows.domain.Nonempty) :
    P.Basic (O.point P c) ∧ liftQ (O.point P c) ∈ P.rows.domain ∧
      ∀ y ∈ P.rows.domain, lin c y ≤ lin c (liftQ (O.point P c)) := by
  have h := O.correct P c hc
  unfold point
  cases e : (O.run P c).1 <;> rw [e] at h
  · exact (hne.ne_empty h).elim
  exact h

theorem small (hp : P.Fits b) (hn : Fintype.card V ≤ n) (hc : IsCompact P.rows.domain)
    (j : V) : Small (solveBits (n+1) b) (O.point P c j) := by
  have h := O.correct P c hc
  unfold point
  cases e : (O.run P c).1 <;> rw [e] at h
  · exact Small.zero _
  exact P.point_size hp hn h.1 j

/-- Compare an optimum to a threshold. Empty domains always give false. -/
def above (t : ℚ) := (O.run P c).1.isSome = true ∧ t < (dot c (O.point P c)).result

theorem above_iff (hc : IsCompact P.rows.domain) (t : ℚ) :
    O.above P c t ↔ ∃ y ∈ P.rows.domain, (t : ℝ) < lin c y := by
  have h := O.correct P c hc
  unfold above
  cases e : (O.run P c).1 <;> rw [e] at h
  · change P.rows.domain = ∅ at h
    simp [h]
  rename_i x
  have ep : O.point P c = x := by simp [point,e]
  rw [ep,← Rat.cast_lt (K := ℝ),dot_cast]
  exact ⟨fun u => ⟨_,h.2.1,u.2⟩,fun ⟨y,hy,hv⟩ => ⟨rfl,hv.trans_le (h.2.2 y hy)⟩⟩

/-- One copy or sign change for every field, including objective, RHS and
threshold. The input rows of each LP are assembled from stored coefficients. -/
def queryWork (t : ℚ) :=
  (O.run P c).2 +
  (∑ i : K, ((∑ j, unitCost (width (P.A i j))) + unitCost (width (P.rhs i)))) +
  (∑ j, unitCost (width (c j))) + unitCost (width t) +
  bitWork (dot c (O.point P c)).trace +
  charge t (dot c (O.point P c)).result + unitCost 0

def queryBound (N L : ℕ) :=
  let H := ((L+solveBits (N+1) L)+1)*(N*4+1)
  O.coefficient * (1+N+L)^O.degree + N*(N*unitCost L + unitCost L) +
    N*unitCost L + unitCost L + (N*4+1)*unitCost H + unitCost H + unitCost 0

theorem query_bound (t : ℚ) (hc : IsCompact P.rows.domain)
    (hv : Fintype.card V ≤ n) (hk : Fintype.card K ≤ n) (hp : P.Fits b)
    (ho : ∀ j, Small b (c j)) (ht : Small b t) :
    O.queryWork P c t ≤ O.queryBound n b := by
  let B := b + solveBits (n+1) b
  have hb : b ≤ B := Nat.le_add_right _ _
  have val := dot_size hv (fun j => (ho j).mono hb)
    (fun j => (O.small P c hp hv hc j).mono (Nat.le_add_left _ b))
  have ht' : b ≤ (B+1)*(n*4+1) := hb.trans <| (Nat.le_succ _).trans <|
    Nat.le_mul_of_pos_right _ (by omega)
  have copies {I : Type} [Fintype I] (f : I → ℕ) (h : Fintype.card I ≤ n) {a : ℕ}
      (each : ∀ i, f i ≤ a) : (∑ i, f i) ≤ n*a := by
    exact (by simpa using (sum_le_sum (s := univ) (fun i _ => each i) :
      ∑ i, f i ≤ ∑ _ : I, a) : (∑ i, f i) ≤ Fintype.card I*a).trans (Nat.mul_le_mul_right _ h)
  unfold queryWork queryBound
  exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add (Nat.add_le_add (O.cost P c n b hc hv hk hp ho)
      (copies _ hk fun i => Nat.add_le_add
        (copies _ hv fun j => unitCost_mono (width_le (hp.1 i j)))
        (unitCost_mono (width_le (hp.2 i)))))
      (copies _ hv fun j => unitCost_mono (width_le (ho j)))) (unitCost_mono (width_le ht)))
    val.paid.bits) (charge_le (ht.mono ht') val.small)) le_rfl

end LP
end Minlp.RecourseWork
