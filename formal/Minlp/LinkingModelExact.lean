module

public import Minlp.LinkingModelCells
public import Minlp.LinkingModelSearch
public import Minlp.LinkingPartition

@[expose] public section

/-!
# Exact search for a bounded common factor with linking rows

For k linking rows and n leaves the test and output counts are bounded
by explicit polynomials in n for fixed k. The oracle handles continuous
and integer factors, without a dependence of these counts on the length
of the integer interval. The estimates concern the mathematical search
and do not include bit costs of real algebraic arithmetic.
-/

noncomputable section
namespace Minlp.LinkingOracle.Model
open Set IntermediateField
open LinkingRoots (Degree)

variable {I J : Type*} (m : Model I J) [Fintype I] [DecidableEq I] [Fintype J]

/-- Both partition endpoints and all stationary points have bounded
degree. A midpoint may use two endpoint fields. -/
def degreeBound (k : ℕ) := 2*k + 2 + (k+1)^2

def pieceBound (n k : ℕ) := partitionBound (n * 16 + 3) k (n+k)

def trialBound (n k : ℕ) := pieceBound n k + pieceBound n k * (4*k+6)

def outputBound (n k : ℕ) := trialBound n k * (n+k)^k

/-- The original model supplies every hypothesis of the interval
construction, including compactness and the initial cells. -/
theorem cover (integer : Bool) :
    ∃ B E, Cover B E integer (m.attained integer) ∧
      B.card ≤ pieceBound (Fintype.card J) (Fintype.card I) ∧
      E.card ≤ pieceBound (Fintype.card J) (Fintype.card I) ∧
      (∀ p ∈ B, p.P.natDegree ≤ Fintype.card I+2 ∧ p.Q.natDegree ≤ Fintype.card I+1) ∧
      (tests B E integer).card ≤ trialBound (Fintype.card J) (Fintype.card I) ∧
      ∀ t ∈ tests B E integer, Degree (degreeBound (Fintype.card I)) t.1 := by
  have ha : (m.a : ℝ) ∈ m.cuts := Finset.mem_insert_self _ _
  have hb : (m.b : ℝ) ∈ m.cuts := Finset.mem_insert_of_mem (Finset.mem_insert_self _ _)
  obtain ⟨B,E,c,b,e,d,t,deg⟩ := cover_of_cells ha hb (m.compact integer)
    (fun _ h => h.1) (fun _ _ _ _ => m.ready integer) (m.cut_degree (by omega))
  have le : partitionBound m.cuts.card (Fintype.card I) (Fintype.card (J ⊕ I)) ≤
      pieceBound (Fintype.card J) (Fintype.card I) := by
    rw [Fintype.card_sum]
    exact Nat.add_le_add m.cut_count (Nat.mul_le_mul_right _ m.cut_count)
  exact ⟨B,E,c,b.trans le,e.trans le,d,t.trans (Nat.add_le_add le (Nat.mul_le_mul_right _ le)),deg⟩

/-- The factor, every leaf and product, and the objective have the
specified arithmetic property. -/
def values (P : ℝ → Prop) (t : Point J) : Prop :=
  P t.1 ∧ (∀ j, P (t.2.1 j)) ∧ (∀ j, P (t.2.2 j)) ∧ P (m.pay t)

def arithmetic (integer : Bool) (t : Point J) : Prop :=
  m.values (Degree (degreeBound (Fintype.card I))) t ∧
    (integer = true → m.values (fun x => ∃ r : ℚ, (r : ℝ) = x) t)

theorem solveAt_values {K : IntermediateField ℚ ℝ} {P : ℝ → Prop}
    (hp : ∀ y ∈ K, P y) {x : ℝ} (hx : x ∈ K)
    {t : Point J} (ht : t ∈ m.solveAt x) : m.values P t := by
  unfold solveAt at ht
  split at ht
  · obtain ⟨z,hz,rfl⟩ := Finset.mem_image.mp ht
    obtain ⟨hz,hw,hv⟩ := LinkingRoots.endpoint_mem m hx hz
    exact ⟨hp _ hx,fun j => hp _ (hz (.inl j)),fun j => hp _ (hw j),hp _ hv⟩
  simp at ht

theorem pool_arithmetic {integer : Bool} {T : Finset (ℝ × ℝ)}
    (valid : (T : Set (ℝ × ℝ)) ⊆ m.attained integer)
    (degree : ∀ p ∈ T, Degree (degreeBound (Fintype.card I)) p.1)
    {t : Point J} (ht : t ∈ m.pool T) : m.arithmetic integer t := by
  obtain ⟨p,hp,hs⟩ := Finset.mem_biUnion.mp ht
  refine ⟨m.solveAt_values (fun _ h => (degree p hp).generated h)
    (mem_adjoin_simple_self ℚ p.1) hs, fun hi => ?_⟩
  obtain ⟨n,hn⟩ := (valid hp).2.1 hi
  have mem : p.1 ∈ (⊥ : IntermediateField ℚ ℝ) := hn ▸ intCast_mem _ n
  exact m.solveAt_values (fun _ h => mem_bot.mp h) mem hs

/-- An exact finite oracle. Every returned point is feasible and has
the stated arithmetic type. An empty list certifies infeasibility, and
a minimum of the list is a global optimum, also on the convex hull. -/
theorem oracle (integer : Bool) :
    ∃ B E, Cover B E integer (m.attained integer) ∧
      (tests B E integer).card ≤ trialBound (Fintype.card J) (Fintype.card I) ∧
      let T := m.pool (tests B E integer)
      T.card ≤ outputBound (Fintype.card J) (Fintype.card I) ∧
      (∀ t ∈ T, t ∈ m.original integer ∧ m.arithmetic integer t) ∧
      (T = ∅ ↔ m.original integer = ∅) ∧
      ∀ t ∈ T, (∀ s ∈ T, m.pay t ≤ m.pay s) →
        IsMinOn m.pay (m.original integer) t ∧
        IsMinOn m.pay (convexHull ℝ (m.original integer)) t := by
  obtain ⟨B,E,c,_,_,_,sz,d⟩ := m.cover integer
  obtain ⟨valid,empty,opt⟩ := m.pool_spec c
  exact ⟨B,E,c,sz,(m.pool_count _).trans (Nat.mul_le_mul_right _ sz),
    fun _ ht => ⟨valid ht,m.pool_arithmetic c.valid d ht⟩,empty,opt⟩

theorem optimum (integer : Bool) :
    m.original integer = ∅ ∨ ∃ t ∈ m.original integer,
      m.arithmetic integer t ∧ IsMinOn m.pay (m.original integer) t ∧
      IsMinOn m.pay (convexHull ℝ (m.original integer)) t := by
  obtain ⟨B,E,_,_,_,valid,empty,opt⟩ := m.oracle integer
  rcases (m.pool (tests B E integer)).eq_empty_or_nonempty with he|hn
  · exact .inl (empty.mp he)
  obtain ⟨t,ht,best⟩ := Finset.exists_min_image _ m.pay hn
  exact .inr ⟨t,(valid _ ht).1,(valid _ ht).2,opt t ht best⟩

end Minlp.LinkingOracle.Model
