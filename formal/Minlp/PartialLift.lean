module

public import Mathlib.Topology.Algebra.Module.ContinuousLinearMap.Basic
public import Mathlib.Topology.Order.Compact
public import Mathlib.Tactic.Ring
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Algebra.Order.BigOperators.Group.Finset

@[expose] public section

/-!
# Ceilings for bound tightening on selected inputs

The persistence theorem, subset screening and common-witness LP in
`report/theory/partial-lift-obbt-ceilings/method.tex`. Each product's
McCormick interval is expressed by the allowed error relative to the
graph. This makes nesting and the effect of freezing one endpoint explicit.

All data may be real. The fixed rows are written with their input terms
moved to the right. Only the dependence on the lifts and recourse needs
to be linear. We use infima for lower bounds, so the persistence argument
does not need an optimizer. The fixed-input LP minimum is attained.
-/

noncomputable section
namespace Minlp.PartialLift

open Set
open scoped Classical

variable {I E Y A G : Type*}

/-- An input box, indexed by the original variables. -/
structure Box (I : Type*) where
  lo : I → ℝ
  hi : I → ℝ

def Box.Holds (B : Box I) (x : I → ℝ) := B.lo ≤ x ∧ x ≤ B.hi

/-- Endpoint inclusion and equality on coordinates outside S. -/
def Box.Restricts (C B : Box I) (S : Set I) :=
  B.lo ≤ C.lo ∧ C.hi ≤ B.hi ∧ ∀ i ∉ S, C.lo i = B.lo i ∧ C.hi i = B.hi i

def Box.freeze (B : Box I) (S : Set I) (x : I → ℝ) : Box I :=
  ⟨fun i => if i ∈ S then x i else B.lo i, fun i => if i ∈ S then x i else B.hi i⟩

abbrev Pair (E Y : Type*) := (E → ℝ) × (Y → ℝ)

/-- The two maps of the edge index give the endpoints of each product.
The pair in the domain of the row maps consists of the lift and recourse vectors. -/
structure Model (I E Y A G : Type*) where
  left : E → I
  right : E → I
  lb : Y → ℝ
  ub : Y → ℝ
  eqs : Pair E Y →L[ℝ] (A → ℝ)
  ineqs : Pair E Y →L[ℝ] (G → ℝ)
  price : Pair E Y →L[ℝ] ℝ
  rhs : (I → ℝ) → (A → ℝ)
  cap : (I → ℝ) → (G → ℝ)
  base : (I → ℝ) → ℝ

namespace Model

variable (m : Model I E Y A G)

def incident (S : Set I) : Set E := {e | m.left e ∈ S ∨ m.right e ∈ S}

def graph (x : I → ℝ) (e : E) := x (m.left e) * x (m.right e)

/-- Maximum of the two lower planes, written as product minus the
smaller of the two nonnegative margins. -/
def lower (B : Box I) (x : I → ℝ) (e : E) : ℝ :=
  let i := m.left e
  let j := m.right e
  m.graph x e - min ((x i - B.lo i) * (x j - B.lo j)) ((B.hi i - x i) * (B.hi j - x j))

/-- Minimum of the two upper planes, in the same coordinates. -/
def upper (B : Box I) (x : I → ℝ) (e : E) : ℝ :=
  let i := m.left e
  let j := m.right e
  m.graph x e + min ((x i - B.lo i) * (B.hi j - x j)) ((B.hi i - x i) * (x j - B.lo j))

/-- The margin coordinates give the usual four McCormick planes,
including on degenerate boxes. -/
theorem planes (B : Box I) (x : I → ℝ) (e : E) :
    let i := m.left e
    let j := m.right e
    m.lower B x e = max (B.lo i * x j + B.lo j * x i - B.lo i * B.lo j)
      (B.hi i * x j + B.hi j * x i - B.hi i * B.hi j) ∧
    m.upper B x e = min (B.lo i * x j + B.hi j * x i - B.lo i * B.hi j)
      (B.hi i * x j + B.lo j * x i - B.hi i * B.lo j) := by
  dsimp only [lower, upper, graph]
  rw [← max_sub_sub_left, add_min]
  constructor <;> congr 1 <;> ring

def feasible (B : Box I) (x : I → ℝ) (z : Pair E Y) : Prop :=
  B.Holds x ∧ z.1 ∈ Icc (m.lower B x) (m.upper B x) ∧
    z.2 ∈ Icc m.lb m.ub ∧ m.eqs z = m.rhs x ∧ m.ineqs z ≤ m.cap x

def value (x : I → ℝ) (z : Pair E Y) := m.base x + m.price z

def values (B : Box I) : Set ℝ := {v | ∃ x z, m.feasible B x z ∧ v = m.value x z}

def bound (B : Box I) := sInf (m.values B)

/-- Rebuilding may drop only inputs that have no feasible extension under U. -/
structure Run (S : Set I) (U : ℝ) (C : ℕ → Box I) : Prop where
  restrict : ∀ k, (C (k+1)).Restricts (C k) S
  retain : ∀ k x z, m.feasible (C k) x z → m.value x z ≤ U → (C (k+1)).Holds x

variable {m} {B D : Box I} {S T : Set I} {x : I → ℝ} {z : Pair E Y}
  {C : ℕ → Box I} {U L : ℝ}

theorem Run.restricts (r : m.Run S U C) (k : ℕ) : (C k).Restricts (C 0) S := by
  induction k with
  | zero => exact ⟨le_rfl, le_rfl, fun _ _ => ⟨rfl, rfl⟩⟩
  | succ k ih =>
    obtain ⟨a,b,c⟩ := r.restrict k
    exact ⟨ih.1.trans a, b.trans ih.2.1, fun i hi =>
      ⟨(c i hi).1.trans (ih.2.2 i hi).1, (c i hi).2.trans (ih.2.2 i hi).2⟩⟩

/-- Every McCormick margin shrinks under a nested box at retained inputs. -/
theorem feasible_mono (d : D.Restricts B S) (h : m.feasible D x z) : m.feasible B x z := by
  obtain ⟨⟨l,u⟩, ⟨lo,hi⟩, rest⟩ := h
  have left (i) := sub_le_sub_left (d.1 i) (x i)
  have right (i) := sub_le_sub_right (d.2.1 i) (x i)
  have ll (i) := sub_nonneg.mpr (l i)
  have uu (i) := sub_nonneg.mpr (u i)
  refine ⟨⟨d.1.trans l, u.trans d.2.1⟩, ⟨fun e => le_trans ?_ (lo e), fun e => (hi e).trans ?_⟩, rest⟩
  · exact sub_le_sub_left (min_le_min
      (mul_le_mul (left _) (left _) (ll _) ((ll _).trans (left _)))
      (mul_le_mul (right _) (right _) (uu _) ((uu _).trans (right _)))) _
  · exact add_le_add_right (min_le_min
      (mul_le_mul (left _) (right _) (uu _) ((ll _).trans (left _)))
      (mul_le_mul (right _) (left _) (ll _) ((uu _).trans (right _)))) _

/-- The slice keeps untouched lifts free inside their old intervals. -/
def slice (m : Model I E Y A G) (B : Box I) (S : Set I) (x : I → ℝ) : Set (Pair E Y) :=
  {z | m.feasible B x z ∧ ∀ e ∈ m.incident S, z.1 e = m.graph x e}

private theorem graph_mem (m : Model I E Y A G) (hx : B.Holds x) (e : E) :
    m.lower B x e ≤ m.graph x e ∧ m.graph x e ≤ m.upper B x e := by
  have hl (i) := sub_nonneg.mpr (hx.1 i)
  have hu (i) := sub_nonneg.mpr (hx.2 i)
  exact ⟨sub_le_self _ (le_min (mul_nonneg (hl _) (hl _)) (mul_nonneg (hu _) (hu _))),
    le_add_of_nonneg_right (le_min (mul_nonneg (hl _) (hu _)) (mul_nonneg (hu _) (hl _)))⟩

theorem slice_survives (s : z ∈ m.slice B S x) (d : D.Restricts B S) (hx : D.Holds x) :
    m.feasible D x z := by
  have each (e) : m.lower D x e ≤ z.1 e ∧ z.1 e ≤ m.upper D x e := by
    by_cases hit : e ∈ m.incident S
    · rw [s.2 e hit]
      exact graph_mem m hx e
    · obtain ⟨i,j⟩ := not_or.mp hit
      obtain ⟨il,iu⟩ := d.2.2 _ i
      obtain ⟨jl,ju⟩ := d.2.2 _ j
      simpa only [lower, upper, il, iu, jl, ju] using
        And.intro (s.1.2.1.1 e) (s.1.2.1.2 e)
  exact ⟨hx, ⟨fun e => (each e).1, fun e => (each e).2⟩, s.1.2.2⟩

private theorem freeze_mem (hx : B.Holds x) (S : Set I) :
    (B.freeze S x).Restricts B S ∧ (B.freeze S x).Holds x := by
  simp only [Box.Restricts, Box.Holds, Box.freeze, Pi.le_def]
  have hl := hx.1
  have hu := hx.2
  exact ⟨⟨fun i => by split <;> simp [hl i], fun i => by split <;> simp [hu i],
    fun i hi => by simp [hi]⟩, fun i => by split <;> simp [hl i], fun i => by split <;> simp [hu i]⟩

/-- The common witnesses are precisely the feasible points of the smallest box. -/
theorem slice_iff_freeze (hx : B.Holds x) :
    z ∈ m.slice B S x ↔ m.feasible (B.freeze S x) x z := by
  obtain ⟨d,h⟩ := freeze_mem hx S
  refine ⟨fun s => slice_survives s d h, fun hz => ⟨feasible_mono d hz, ?_⟩⟩
  intro e hit
  have lo := hz.2.1.1 e
  have hi := hz.2.1.2 e
  rcases hit with i | j
  · simp [lower, upper, Box.freeze, i] at lo hi
    exact le_antisymm hi lo
  · simp [lower, upper, Box.freeze, j] at lo hi
    exact le_antisymm hi lo

theorem slice_iff_common (hx : B.Holds x) :
    z ∈ m.slice B S x ↔ ∀ D : Box I, D.Restricts B S → D.Holds x → m.feasible D x z := by
  obtain ⟨d,h⟩ := freeze_mem hx S
  exact ⟨fun s _ => slice_survives s, fun all => (slice_iff_freeze hx).mpr (all _ d h)⟩

/-- A single repaired point certifies all future bounds. -/
def ceiling (m : Model I E Y A G) (C : ℕ → Box I) (U L V : ℝ) (k : ℕ) : Prop :=
  m.bound (C 0) ≤ m.bound (C k) ∧ m.bound (C k) ≤ V ∧
  0 ≤ m.bound (C k) - m.bound (C 0) ∧ m.bound (C k) - m.bound (C 0) ≤ V - L ∧
  U - V ≤ U - m.bound (C k)

theorem persist_slice (r : m.Run S U C) (cert : L ∈ lowerBounds (m.values (C 0)))
    (s : z ∈ m.slice (C 0) S x) (cut : m.value x z ≤ U) (k : ℕ) :
    m.feasible (C k) x z ∧ m.ceiling C U L (m.value x z) k := by
  have feas : m.feasible (C k) x z := by
    induction k with
    | zero => exact s.1
    | succ n ih => exact slice_survives s (r.restricts _) (r.retain n x z ih cut)
  have sub : m.values (C k) ⊆ m.values (C 0) := by
    rintro _ ⟨x',z',f,rfl⟩
    exact ⟨x', z', feasible_mono (r.restricts k) f, rfl⟩
  have member : m.value x z ∈ m.values (C k) := ⟨x, z, feas, rfl⟩
  have cert0 : L ≤ m.bound (C 0) := le_csInf ⟨_, sub member⟩ cert
  have lo : m.bound (C 0) ≤ m.bound (C k) :=
    le_csInf ⟨_, member⟩ fun _ h => csInf_le ⟨L, cert⟩ (sub h)
  have hi : m.bound (C k) ≤ m.value x z :=
    csInf_le (show BddBelow (m.values (C k)) from ⟨L, fun _ h => cert (sub h)⟩) member
  exact ⟨feas, lo, hi, sub_nonneg.mpr lo, sub_le_sub hi cert0, sub_le_sub_left hi _⟩

/-- Lift correction at a given point. Outside the incident edges this is zero. -/
def defect (m : Model I E Y A G) (S : Set I) (x : I → ℝ) (z : Pair E Y) (e : E) : ℝ :=
  if e ∈ m.incident S then m.graph x e - z.1 e else 0

theorem repair_mem (f : m.feasible B x z) (d : Pair E Y)
    (lifts : d.1 = m.defect S x z) (eq : m.eqs d = 0)
    (box : z.2 + d.2 ∈ Icc m.lb m.ub) (cost : m.ineqs d ≤ m.cap x - m.ineqs z) :
    z + d ∈ m.slice B S x := by
  have hits (e) (he : e ∈ m.incident S) : (z + d).1 e = m.graph x e := by
    change z.1 e + d.1 e = _
    rw [lifts, defect, ite_eq_left he, add_sub_cancel]
  have each (e) : m.lower B x e ≤ (z + d).1 e ∧ (z + d).1 e ≤ m.upper B x e := by
    by_cases hit : e ∈ m.incident S
    · rw [hits e hit]
      exact graph_mem m f.1 e
    · have keep : (z + d).1 e = z.1 e := by
        change z.1 e + d.1 e = _
        rw [lifts, defect, ite_eq_right hit, add_zero]
      rw [keep]
      exact ⟨f.2.1.1 e, f.2.1.2 e⟩
  refine ⟨⟨f.1, ⟨fun e => (each e).1, fun e => (each e).2⟩, box, ?_, ?_⟩, hits⟩
  · rw [map_add, eq, add_zero, f.2.2.2.1]
  · rw [map_add, add_comm]
    exact fun i => le_sub_iff_add_le.mp (cost i)

/-- Persistence with an aggregate correction to the recourse variables. -/
theorem persistence (r : m.Run S U C) (cert : L ∈ lowerBounds (m.values (C 0)))
    (f : m.feasible (C 0) x z) (a : Y → ℝ)
    (eq : m.eqs (m.defect S x z, a) = 0)
    (box : z.2 + a ∈ Icc m.lb m.ub)
    (slack : m.ineqs (m.defect S x z, a) ≤ m.cap x - m.ineqs z)
    (cut : m.value x (z + (m.defect S x z, a)) ≤ U) (k : ℕ) :
    m.feasible (C k) x (z + (m.defect S x z, a)) ∧
      m.ceiling C U L (m.value x (z + (m.defect S x z, a))) k :=
  persist_slice r cert (repair_mem f _ rfl eq box slack) cut k

private theorem slice_compact (hx : B.Holds x) : IsCompact (m.slice B S x) := by
  let D := B.freeze S x
  have form : m.slice B S x =
      (Icc (m.lower D x) (m.upper D x) ×ˢ Icc m.lb m.ub) ∩
      ({z | m.eqs z = m.rhs x} ∩ {z | m.ineqs z ≤ m.cap x}) := by
    ext z
    rw [slice_iff_freeze hx]
    simp only [feasible, mem_inter_iff, mem_prod, mem_ofPred_eq, (freeze_mem hx S).2,
      true_and, and_assoc, D]
  rw [form]
  exact (isCompact_Icc.prod isCompact_Icc).inter_right
    ((isClosed_eq m.eqs.continuous continuous_const).inter
      (isClosed_le m.ineqs.continuous continuous_const))

/-- The fixed-input LP has a best common witness whenever nonempty.
Its value decides cutoff feasibility and supplies the sharpest such ceiling. -/
theorem best_slice (nonempty : (m.slice B S x).Nonempty) :
    ∃ z ∈ m.slice B S x, IsMinOn (m.value x) (m.slice B S x) z ∧
    (∀ U, (∃ w ∈ m.slice B S x, m.value x w ≤ U) ↔ m.value x z ≤ U) ∧
    ∀ C U L, C 0 = B → m.Run S U C → L ∈ lowerBounds (m.values B) →
      m.value x z ≤ U → ∀ k, m.ceiling C U L (m.value x z) k := by
  obtain ⟨w, hw⟩ := nonempty
  have cont : Continuous (m.value x) := continuous_const.add m.price.continuous
  obtain ⟨z, hz, opt⟩ := (slice_compact hw.1.1).exists_isMinOn ⟨w, hw⟩ cont.continuousOn
  refine ⟨z, hz, opt, fun U => ⟨?_, fun h => ⟨z, hz, h⟩⟩, ?_⟩
  · rintro ⟨v,hv,cut⟩
    exact (opt hv).trans cut
  · intro C U L h0 r cert cut k
    subst B
    exact (persist_slice r cert hz cut k).2

section Screening

variable [DecidableEq E]

/-- The change to one lift and its compensating recourse, computed with K. -/
def column (m : Model I E Y A G) (K : (A → ℝ) →ₗ[ℝ] (Y → ℝ))
    (x : I → ℝ) (z : Pair E Y) (e : E) : Pair E Y :=
  let u : Pair E Y := (Pi.single e 1, 0)
  (m.graph x e - z.1 e) • (u - (0, K (m.eqs u)))

/-- The column check D K Hₑ = Hₑ yields equality repair, even when the
signed error in the lifted product is negative. -/
theorem column_repair (K : (A → ℝ) →ₗ[ℝ] (Y → ℝ)) (e : E)
    (h : m.eqs (0, K (m.eqs (Pi.single e 1, 0))) = m.eqs (Pi.single e 1, 0)) :
    (m.column K x z e).1 = Pi.single e (m.graph x e - z.1 e) ∧
      m.eqs (m.column K x z e) = 0 := by
  constructor
  · ext i
    simp [column, Pi.single_apply, mul_ite]
  · simp only [column, map_smul, map_sub, h, sub_self, smul_zero]

variable [Fintype E]

def edges (m : Model I E Y A G) (S : Set I) : Finset E :=
  Finset.univ.filter (· ∈ m.incident S)

omit [DecidableEq E] [Fintype E] in
private theorem positive_sum {s t : Finset E} (h : t ⊆ s) (p : E → ℝ) :
    ∑ e ∈ t, p e ≤ ∑ e ∈ s, max (p e) 0 :=
  (Finset.sum_le_sum (s := t) fun e _ => le_max_left (p e) 0).trans
    (Finset.sum_le_sum_of_subset_of_nonneg h fun _ _ _ => le_max_right _ _)

/-- Screen every subset of S using one set of positive-part tests.
The first ceiling retains signed contributions, the second is uniform.
The column assumptions also allow a separately chosen repair for each edge. -/
theorem screen_subsets (f : m.feasible (C 0) x z) (cert : L ∈ lowerBounds (m.values (C 0)))
    (c : E → Pair E Y)
    (cols : ∀ e ∈ m.edges S, (c e).1 = Pi.single e (m.graph x e - z.1 e) ∧ m.eqs (c e) = 0)
    (low : ∀ i, m.lb i ≤ z.2 i - ∑ e ∈ m.edges S, max (-(c e).2 i) 0)
    (high : ∀ i, z.2 i + ∑ e ∈ m.edges S, max ((c e).2 i) 0 ≤ m.ub i)
    (rows : ∀ i, ∑ e ∈ m.edges S, max (m.ineqs (c e) i) 0 ≤ m.cap x i - m.ineqs z i)
    (cut : m.value x z + ∑ e ∈ m.edges S, max (m.price (c e)) 0 ≤ U)
    (sub : T ⊆ S) (r : m.Run T U C) (k : ℕ) :
    m.bound (C k) - m.bound (C 0) ≤
      m.value x z - L + ∑ e ∈ m.edges T, m.price (c e) ∧
    m.bound (C k) - m.bound (C 0) ≤
      m.value x z - L + ∑ e ∈ m.edges S, max (m.price (c e)) 0 := by
  have h : m.edges T ⊆ m.edges S := by
    intro e he
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ e,
      Or.imp (fun i => sub i) (fun j => sub j) (Finset.mem_filter.mp he).2⟩
  let d := ∑ e ∈ m.edges T, c e
  have lifts : d.1 = m.defect T x z := by
    dsimp only [d]
    rw [Prod.fst_sum, Finset.sum_congr rfl (fun e he => (cols e (h he)).1)]
    ext e
    simp [Finset.sum_apply, Pi.single_apply, edges, defect]
  have eq : m.eqs d = 0 := by
    unfold d
    rw [map_sum]
    exact Finset.sum_eq_zero fun e he => (cols e (h he)).2
  have box : z.2 + d.2 ∈ Icc m.lb m.ub := by
    unfold d
    rw [Prod.snd_sum]
    constructor
    · intro i
      have neg := positive_sum h (fun e => -(c e).2 i)
      rw [Finset.sum_neg_distrib] at neg
      rw [Pi.add_apply, Finset.sum_apply]
      exact (low i).trans ((sub_le_sub_left neg _).trans_eq (sub_neg_eq_add _ _))
    · intro i
      rw [Pi.add_apply, Finset.sum_apply]
      exact (add_le_add_right (positive_sum h (fun e => (c e).2 i)) _).trans (high i)
  have slack : m.ineqs d ≤ m.cap x - m.ineqs z := by
    intro i
    unfold d
    rw [map_sum, Finset.sum_apply]
    exact (positive_sum h (fun e => m.ineqs (c e) i)).trans (rows i)
  have price : m.value x (z + d) = m.value x z + ∑ e ∈ m.edges T, m.price (c e) := by
    simp only [value, d, map_add, map_sum, add_assoc]
  have up := positive_sum h (fun e => m.price (c e))
  have accepted : m.value x (z + d) ≤ U := price.trans_le ((add_le_add_right up _).trans cut)
  have gain := (persist_slice r cert (repair_mem f d lifts eq box slack) accepted k).2.2.2.2.1
  rw [price, ← sub_add_eq_add_sub] at gain
  exact ⟨gain, gain.trans (add_le_add_right up _)⟩

end Screening
end Model
end Minlp.PartialLift
