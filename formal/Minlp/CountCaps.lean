module

public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Order.ConditionallyCompleteLattice.Finset
public import Mathlib.Order.GaloisConnection.Basic

@[expose] public section

/-!
# One-pass caps on parallel-unit counts

See `report/theory/canonical-count-caps/method.tex`. Positive count levels can
have gaps. A zero processing coefficient represents an absent row. The
profile and the least counts supporting a time vector are adjoints once
we restrict time vectors to those supported by the domain maxima.

The cap is computed on the entire product of count domains. The vector
of maxima need not satisfy the count-only restrictions or physical boxes.
-/

noncomputable section
namespace Minlp.CountCaps

open Set

variable {I J : Type*}

/-- Separate positive count domains before count-only restrictions. -/
structure Domains (J : Type*) where
  levels : J → Set ℝ
  finite : ∀ j, (levels j).Finite
  nonempty : ∀ j, (levels j).Nonempty
  pos : ∀ j, ∀ q ∈ levels j, 0 < q

namespace Domains

variable (D : Domains J)

def Valid (d : J → ℝ) := ∀ j, d j ∈ D.levels j

def upper (j : J) : ℝ := sSup (D.levels j)

theorem greatest (j : J) : IsGreatest (D.levels j) (D.upper j) :=
  (D.nonempty j).isGreatest_csSup (D.finite j)

theorem valid_upper : D.Valid D.upper := fun j => (D.greatest j).1

theorem le_upper {d : J → ℝ} (h : D.Valid d) : d ≤ D.upper :=
  fun j => (D.greatest j).2 (h j)

/-- Intersect each domain with the half-line below a retained count. -/
def truncate (v : J → ℝ) (hv : D.Valid v) : Domains J where
  levels j := D.levels j ∩ Iic (v j)
  finite j := (D.finite j).inter_of_left _
  nonempty j := ⟨v j, hv j, mem_Iic.mpr le_rfl⟩
  pos j q h := D.pos j q h.1

theorem valid_truncate {d v : J → ℝ} (hv : D.Valid v) :
    (D.truncate v hv).Valid d ↔ D.Valid d ∧ d ≤ v :=
  ⟨fun h => ⟨fun j => (h j).1, fun j => (h j).2⟩, fun h j => ⟨h.1 j, h.2 j⟩⟩

theorem upper_truncate {v : J → ℝ} (hv : D.Valid v) :
    (D.truncate v hv).upper = v := by
  funext j
  exact ((D.truncate v hv).greatest j).unique ⟨⟨hv j, mem_Iic.mpr le_rfl⟩, fun _ h => h.2⟩

end Domains

structure Processing (I J : Type*) where
  floor : I → ℝ
  time : I → J → ℝ
  positive : ∀ i, 0 < floor i
  nonneg : ∀ i j, 0 ≤ time i j

namespace Processing

variable [Finite J] [Nonempty J]
variable (P : Processing I J) (D : Domains J)

def profile (d : J → ℝ) (i : I) := max (P.floor i) (⨆ j, P.time i j / d j)

def threshold (t : I → ℝ) (j : J) := ⨆ i, P.time i j / t i

/-- The profile comparison is exactly the time floors and processing rows. -/
theorem profile_le_iff {d : J → ℝ} (hd : D.Valid d) (t : I → ℝ) :
    P.profile d ≤ t ↔ P.floor ≤ t ∧ ∀ i j, P.time i j ≤ t i * d j := by
  simp only [Pi.le_def, profile, max_le_iff, ciSup_le_iff (finite_range _).bddAbove,
    div_le_iff₀ (D.pos _ _ (hd _)), forall_and]

theorem antitone_profile {d e : J → ℝ} (hd : D.Valid d) (h : d ≤ e) :
    P.profile e ≤ P.profile d := by
  intro i
  apply max_le_max le_rfl
  exact ciSup_le fun j => le_ciSup_of_le (finite_range _).bddAbove j
    (div_le_div_of_nonneg_left (P.nonneg i j) (D.pos j _ (hd j)) (h j))

variable [Finite I] [Nonempty I]

/-- A count is large enough for a given cycle time precisely when it
meets the largest ratio in its column. -/
theorem threshold_iff {d : J → ℝ} (hd : D.Valid d) {t : I → ℝ} (ht : P.floor ≤ t) :
    P.threshold t ≤ d ↔ P.profile d ≤ t := by
  rw [P.profile_le_iff D hd, and_iff_right ht]
  have pos (i : I) : 0 < t i := (P.positive i).trans_le (ht i)
  simp only [Pi.le_def, threshold, ciSup_le_iff (finite_range _).bddAbove,
    div_le_iff₀ (pos _)]
  exact ⟨fun h i j => by rw [mul_comm]; exact h j i,
    fun h j i => by rw [mul_comm]; exact h i j⟩

/-- The first allowed level meeting each threshold. Only used where a
supporting count vector exists. -/
def support (t : I → ℝ) (j : J) : ℝ :=
  sInf {q ∈ D.levels j | P.threshold t j ≤ q}

theorem least_support {t : I → ℝ} (ht : P.profile D.upper ≤ t) (j : J) :
    IsLeast {q ∈ D.levels j | P.threshold t j ≤ q} (P.support D t j) := by
  have hf := ((P.profile_le_iff D D.valid_upper t).mp ht).1
  have hr := (P.threshold_iff D D.valid_upper hf).mpr ht
  exact Set.Nonempty.isLeast_csInf ⟨D.upper j, D.valid_upper j, hr j⟩
    ((D.finite j).subset (fun _ h => h.1))

private def times (d : {d // D.Valid d}) : {t // P.profile D.upper ≤ t}ᵒᵈ :=
  OrderDual.toDual ⟨P.profile d.val, P.antitone_profile D d.property (D.le_upper d.property)⟩

private def counts (t : {t // P.profile D.upper ≤ t}ᵒᵈ) : {d // D.Valid d} :=
  ⟨P.support D (OrderDual.ofDual t).val,
    fun j => (P.least_support D (OrderDual.ofDual t).property j).1.1⟩

private theorem adjunction : GaloisConnection (P.counts D) (P.times D) := by
  intro t d
  let s := OrderDual.ofDual t
  have hf := ((P.profile_le_iff D D.valid_upper s.val).mp s.property).1
  change P.support D s.val ≤ d.val ↔ P.profile d.val ≤ s.val
  rw [← P.threshold_iff D d.property hf]
  exact ⟨fun h j => (P.least_support D s.property j).1.2.trans (h j),
    fun h j => (P.least_support D s.property j).2 ⟨d.property j, h j⟩⟩

def canonical (d : J → ℝ) := P.support D (P.profile d)

theorem valid_canonical {d : J → ℝ} (hd : D.Valid d) : D.Valid (P.canonical D d) :=
  (P.counts D (P.times D ⟨d, hd⟩)).property

theorem canonical_le {d : J → ℝ} (hd : D.Valid d) : P.canonical D d ≤ d :=
  (P.adjunction D).l_u_le ⟨d, hd⟩

theorem canonical_mono {d e : J → ℝ} (hd : D.Valid d) (he : D.Valid e) (h : d ≤ e) :
    P.canonical D d ≤ P.canonical D e :=
  (P.adjunction D).monotone_l_comp_u (a := ⟨d, hd⟩) (b := ⟨e, he⟩) h

theorem same_profile {d : J → ℝ} (hd : D.Valid d) :
    P.profile (P.canonical D d) = P.profile d :=
  congrArg (fun t => (OrderDual.ofDual t).val) ((P.adjunction D).u_l_u_eq_u ⟨d, hd⟩)

theorem idempotent {d : J → ℝ} (hd : D.Valid d) :
    P.canonical D (P.canonical D d) = P.canonical D d :=
  congrArg (P.support D) (P.same_profile D hd)

theorem least_counts {d : J → ℝ} (hd : D.Valid d) :
    IsLeast {e | D.Valid e ∧ P.profile e = P.profile d} (P.canonical D d) := by
  refine ⟨⟨P.valid_canonical D hd, P.same_profile D hd⟩, ?_⟩
  rintro e ⟨he, heq⟩
  change P.support D (P.profile d) ≤ e
  rw [← heq]
  exact P.canonical_le D he

def caps := P.canonical D D.upper

def reduced := D.truncate (P.caps D) (P.valid_canonical D D.valid_upper)

theorem valid_reduced {d : J → ℝ} :
    (P.reduced D).Valid d ↔ D.Valid d ∧ d ≤ P.caps D :=
  D.valid_truncate _

theorem reduced_upper : (P.reduced D).upper = P.caps D := D.upper_truncate _

theorem one_pass : P.caps (P.reduced D) = P.caps D := by
  have h := P.least_counts (P.reduced D) (P.reduced D).valid_upper
  have hv := (P.valid_reduced D).mp h.1.1
  refine hv.2.antisymm ((P.least_counts D D.valid_upper).2 ⟨hv.1, ?_⟩)
  exact h.1.2.trans ((congrArg P.profile (P.reduced_upper D)).trans
    (P.same_profile D D.valid_upper))

/-- A stage without processing rows drops to its smallest allowed level. -/
theorem idle_stage (j : J) (h : ∀ i, P.time i j = 0) :
    IsLeast (D.levels j) (P.caps D j) := by
  have hs := P.least_support D (t := P.profile D.upper) le_rfl j
  refine ⟨hs.1.1, fun q hq => hs.2 ⟨hq, ?_⟩⟩
  simpa [threshold, h] using (D.pos j q hq).le

/-- On an integer interval the successor query is a ceiling clipped from below. -/
theorem integer_cap (j : J) (L U : ℕ)
    (hlevels : D.levels j = (fun q : ℕ => (q : ℝ)) '' Icc L U) :
    P.caps D j = ↑(max L ⌈P.threshold (P.profile D.upper) j⌉₊) := by
  have hs := P.least_support D (t := P.profile D.upper) le_rfl j
  let m := max L ⌈P.threshold (P.profile D.upper) j⌉₊
  have hm : P.threshold (P.profile D.upper) j ≤ m := Nat.ceil_le.mp (le_max_right _ _)
  have hmem := hs.1.1
  rw [hlevels] at hmem
  obtain ⟨n, hn, he⟩ := hmem
  have hmn : m ≤ n := max_le hn.1 (Nat.ceil_le.mpr (hs.1.2.trans_eq he.symm))
  change P.support D (P.profile D.upper) j = ↑m
  refine le_antisymm (hs.2 ⟨?_, hm⟩) (le_trans (Nat.cast_le.mpr hmn) he.le)
  rw [hlevels]
  exact ⟨m, ⟨le_max_left _ _, hmn.trans hn.2⟩, rfl⟩

end Processing

/-- The physical variables in `Y` include the cycle times, batch sizes and
volumes. All boxes, volume rows and the horizon are count-independent. -/
structure Node (I J Y : Type*) where
  allowed : Set (J → ℝ)
  time : Y → I → ℝ
  volume : Y → J → ℝ
  physical : Y → Prop
  volume_pos : ∀ y, physical y → ∀ j, 0 < volume y j
  coefficient : J → ℝ
  coefficient_pos : ∀ j, 0 < coefficient j
  exponent : ℝ

namespace Node

variable {Y : Type*} (N : Node I J Y) (P : Processing I J) (D : Domains J)
variable {d : J → ℝ} {y : Y}

def Downward := ∀ {d e}, D.Valid d → D.Valid e → d ≤ e → e ∈ N.allowed → d ∈ N.allowed

def Feasible (d : J → ℝ) (y : Y) :=
  D.Valid d ∧ d ∈ N.allowed ∧ N.physical y ∧ P.profile d ≤ N.time y

variable [Finite I] [Nonempty I] [Fintype J] [Nonempty J]

/-- Every feasible point has a replacement in the smaller domain with
the same physical variables and an unchanged minimum time profile. -/
theorem replacement (hk : N.Downward D) (h : N.Feasible P D d y) :
    N.Feasible P (P.reduced D) (P.canonical D d) y := by
  obtain ⟨hd, ha, hy, ht⟩ := h
  have hc := P.valid_canonical D hd
  exact ⟨(P.valid_reduced D).mpr ⟨hc, P.canonical_mono D hd D.valid_upper (D.le_upper hd)⟩,
    hk hc hd (P.canonical_le D hd) ha, hy, by rwa [P.same_profile D hd]⟩

theorem of_reduced (h : N.Feasible P (P.reduced D) d y) : N.Feasible P D d y :=
  ⟨((P.valid_reduced D).mp h.1).1, h.2⟩

theorem feasible_iff (hk : N.Downward D) :
    (∃ d, N.Feasible P D d y) ↔ ∃ d, N.Feasible P (P.reduced D) d y :=
  ⟨fun ⟨_, h⟩ => ⟨_, N.replacement P D hk h⟩, fun ⟨_, h⟩ => ⟨_, N.of_reduced P D h⟩⟩

def cost (y : Y) (d : J → ℝ) :=
  ∑ j, N.coefficient j * d j * N.volume y j ^ N.exponent

omit [Finite I] [Nonempty I] [Nonempty J] in
theorem investment_strictMono (hy : N.physical y) : StrictMono (N.cost y) := by
  intro d e h
  obtain ⟨hle, j, hj⟩ := Pi.lt_def.mp h
  have hv (k : J) := Real.rpow_pos_of_pos (N.volume_pos y hy k) N.exponent
  unfold cost
  refine Fintype.sum_strictMono <| Pi.lt_def.mpr ⟨fun k => ?_, j, ?_⟩
  · exact mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left (hle k) (N.coefficient_pos k).le) (hv k).le
  · exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left hj (N.coefficient_pos j)) (hv j)

def Optimal (d : J → ℝ) (y : Y) :=
  N.Feasible P D d y ∧ ∀ e z, N.Feasible P D e z → N.cost y d ≤ N.cost z e

theorem minimizer_fixed (hk : N.Downward D) (h : N.Optimal P D d y) :
    P.canonical D d = d := by
  have hc := N.of_reduced P D (N.replacement P D hk h.1)
  by_contra hne
  exact (N.investment_strictMono h.1.2.2.1
    (lt_of_le_of_ne (P.canonical_le D h.1.1) hne)).not_ge (h.2 _ _ hc)

/-- The two nodes have exactly the same minimizers, even if the allowed
set is empty or the physical constraints are infeasible. -/
theorem optimal_iff (hk : N.Downward D) :
    N.Optimal P D d y ↔ N.Optimal P (P.reduced D) d y := by
  constructor
  · intro h
    refine ⟨?_, fun _ _ he => h.2 _ _ (N.of_reduced P D he)⟩
    simpa only [N.minimizer_fixed P D hk h] using N.replacement P D hk h.1
  · intro h
    refine ⟨N.of_reduced P D h.1, fun e z he => ?_⟩
    exact (h.2 _ _ (N.replacement P D hk he)).trans
      ((N.investment_strictMono he.2.2.1).monotone (P.canonical_le D he.1))

end Node
end Minlp.CountCaps
