module

public import Minlp.PartialLift
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Attainment on rebuilt McCormick boxes

The persistence bounds in `PartialLift` use infima. For continuous input
terms these infima are minima on every nonempty relaxation. Compactness
of the input box gives uniform bounds for each moving lift interval.
-/

noncomputable section
namespace Minlp.PartialLift.Model

open Set

variable {I E Y A G : Type*} {m : Model I E Y A G} {B : Box I}

/-- The input terms may be nonlinear. Continuity suffices for attainment,
and no bound on the number of rebuilds is needed. -/
theorem bound_attained (rhs : Continuous m.rhs) (cap : Continuous m.cap)
    (base : Continuous m.base) (hne : (m.values B).Nonempty) :
    IsLeast (m.values B) (m.bound B) := by
  have lo : Continuous (m.lower B) := continuous_pi fun e => by
    simp only [lower, graph]
    fun_prop
  have hi : Continuous (m.upper B) := continuous_pi fun e => by
    simp only [upper, graph]
    fun_prop
  have box : IsCompact (Icc B.lo B.hi) := isCompact_Icc
  choose l hl using fun e => (box.image ((continuous_apply e).comp lo)).bddBelow
  choose u hu using fun e => (box.image ((continuous_apply e).comp hi)).bddAbove
  let F := {p : (I → ℝ) × Pair E Y | m.feasible B p.1 p.2}
  have compact : IsCompact F := by
    apply (box.prod ((isCompact_Icc (a := l) (b := u)).prod
      (isCompact_Icc (a := m.lb) (b := m.ub)))).of_isClosed_subset
    · simp only [F, feasible, Box.Holds, Set.mem_Icc, Set.ofPred_and]
      repeat' apply IsClosed.inter
      all_goals first | apply isClosed_le | apply isClosed_eq
      all_goals fun_prop
    · rintro ⟨x,z⟩ ⟨hx,⟨hlow,hhigh⟩,hy,_⟩
      exact ⟨hx, ⟨fun e => (hl e ⟨x,hx,rfl⟩).trans (hlow e),
        fun e => (hhigh e).trans (hu e ⟨x,hx,rfl⟩)⟩, hy⟩
  have value_set : m.values B = (fun p => m.value p.1 p.2) '' F := by
    ext v
    exact ⟨fun ⟨x,z,h,e⟩ => ⟨(x,z),h,e.symm⟩, fun ⟨p,h,e⟩ => ⟨p.1,p.2,h,e.symm⟩⟩
  have compact_values : IsCompact (m.values B) := by
    rw [value_set]
    exact compact.image ((base.comp continuous_fst).add (m.price.continuous.comp continuous_snd))
  obtain ⟨v, hv⟩ := compact_values.exists_isLeast hne
  rw [bound, hv.csInf_eq]
  exact hv

/-- Extending the slice value by infinity makes the cutoff criterion
valid for empty slices as well. A finite value gives the gain ceiling
for every restricted run whenever it meets the cutoff. -/
theorem common_value {x : I → ℝ} (hx : B.Holds x) (S : Set I) :
    ∃ V : WithTop ℝ, (V = ⊤ ↔ m.slice B S x = ∅) ∧
      (∀ U : ℝ, V ≤ ↑U ↔ ∃ z, (∀ D : Box I, D.Restricts B S → D.Holds x →
        m.feasible D x z) ∧ m.value x z ≤ U) ∧
      ∀ (v : ℝ) C U L, V = ↑v → C 0 = B → m.Run S U C →
        L ∈ lowerBounds (m.values B) → v ≤ U → ∀ k, m.ceiling C U L v k := by
  simp_rw [← slice_iff_common hx]
  rcases (m.slice B S x).eq_empty_or_nonempty with h | h
  · exact ⟨⊤, by simp [h]⟩
  obtain ⟨z, _, _, test, gain⟩ := best_slice h
  refine ⟨↑(m.value x z), by simp [h.ne_empty], fun U => ?_, ?_⟩
  · rw [WithTop.coe_le_coe, test]
  intro v C U L hv
  obtain rfl := WithTop.coe_injective hv
  exact gain C U L

namespace SharedFloor

open scoped Classical

variable {E I : Type*} [Fintype E] (l r : E → I) (t : ℝ)

def total (E : Type*) [Fintype E] : Pair E Unit →L[ℝ] ℝ where
  toFun z := ∑ e, z.1 e
  map_add' _ _ := by simp [Finset.sum_add_distrib]
  map_smul' _ _ := by simp [Finset.mul_sum]
  cont := by fun_prop

/-- Every input is fixed at the midpoint t of [0,2t]. The objective is
the sum of all lifts and one common inequality requires a sum of at least
t². The graph and the number of products are arbitrary. -/
def model : Model I E Unit I Unit where
  left := l
  right := r
  lb := 0
  ub := 0
  eqs := 0
  ineqs := (-total E).smulRight 1
  price := total E
  rhs x := x - fun _ => t
  cap _ _ := -(t*t)
  base _ := 0

def initial (t : ℝ) : Box I := ⟨0, fun _ => t+t⟩

def tightened (t : ℝ) (S : Set I) : Box I := (initial t).freeze S fun _ => t

/-- Thus whenever the cutoff relaxation is nonempty, exact coordinate
tightening simply fixes the selected coordinates at t. -/
theorem fixed_input {B : Box I} {x : I → ℝ} {z : Pair E Unit}
    (h : (model l r t).feasible B x z) : x = fun _ => t :=
  sub_eq_zero.mp h.2.2.2.1.symm

private theorem feasible_lifts (ht : 0 ≤ t) (S : Set I) (z : Pair E Unit) :
    (model l r t).feasible (tightened t S) (fun _ => t) z ↔
      (∀ e, 0 ≤ z.1 e) ∧ (∀ e, z.1 e ≤ t*t + t*t) ∧ z.2 = 0 ∧
      t*t ≤ ∑ e, z.1 e ∧ ∀ e ∈ (model l r t).edges S, z.1 e = t*t := by
  have hx : (initial t : Box I).Holds (fun _ => t) :=
    ⟨fun _ => ht, fun _ => le_add_of_nonneg_right ht⟩
  rw [tightened, ← slice_iff_freeze hx]
  simp only [edges, Finset.mem_filter, Finset.mem_univ, true_and]
  simp [slice, feasible, graph, lower, upper, model, initial, Box.Holds,
    Pi.le_def, ht, total, and_assoc]

variable [Nonempty E]

/-- The original relaxation pays for one product. Once a nonempty
collection of products is incident to the selected coordinates, the
minimum pays exactly for that collection. -/
theorem exact_value (ht : 0 ≤ t) (S : Set I) :
    IsLeast ((model l r t).values (tightened t S))
      (max 1 (((model l r t).edges S).card : ℝ) * (t*t)) := by
  let H := (model l r t).edges S
  have sq := mul_self_nonneg t
  obtain ⟨T, sub, card⟩ : ∃ T : Finset E, H ⊆ T ∧ (T.card : ℝ) = max 1 (H.card : ℝ) := by
    rcases H.eq_empty_or_nonempty with e | h
    · obtain ⟨i⟩ := ‹Nonempty E›
      exact ⟨{i}, by simp [e]⟩
    have one : (1 : ℝ) ≤ H.card := by exact_mod_cast Finset.card_pos.mpr h
    exact ⟨H, Finset.Subset.rfl, (max_eq_right one).symm⟩
  let w : E → ℝ := fun e => if e ∈ T then t*t else 0
  have sumw : (∑ e, w e) = max 1 (H.card : ℝ) * (t*t) := by
    rw [← card]
    unfold w
    rw [Finset.sum_ite_mem Finset.univ T (fun _ => t*t), Finset.univ_inter,
      Finset.sum_const, nsmul_eq_mul]
  constructor
  · refine ⟨fun _ => t, (w,0), (feasible_lifts l r t ht S _).mpr ?_, ?_⟩
    · refine ⟨fun e => ?_, fun e => ?_, rfl, ?_, fun e he => ite_eq_left (sub he)⟩
      · dsimp only [w]
        split <;> simp [sq]
      · dsimp only [w]
        split <;> linarith
      · exact sumw.ge.trans' (le_mul_of_one_le_left sq (le_max_left _ _))
    · exact sumw.symm.trans (zero_add _).symm
  rintro _ ⟨x,z,h,rfl⟩
  obtain rfl := fixed_input l r t h
  obtain ⟨lo,_,_,minSum,exactOn⟩ := (feasible_lifts l r t ht S z).mp h
  change max 1 (H.card : ℝ) * (t*t) ≤ 0 + ∑ e, z.1 e
  rw [zero_add]
  rcases le_total (H.card : ℝ) 1 with h | h
  · simpa only [max_eq_left h, one_mul] using minSum
  rw [max_eq_right h]
  have exactSum : (∑ e ∈ H, z.1 e) = H.card * (t*t) := by
    rw [Finset.sum_congr rfl exactOn, Finset.sum_const, nsmul_eq_mul]
  exact exactSum.ge.trans (Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ H)
    fun e _ _ => lo e)

/-- Two coordinate sets that each hit one distinct product yield a
strict violation of submodularity. A cutoff of 2t² admits every minimum
in the comparison. -/
theorem complementary (ht : 0 < t) (S T : Set I)
    (hs : ((model l r t).edges S).card = 1) (ht' : ((model l r t).edges T).card = 1)
    (hd : Disjoint ((model l r t).edges S) ((model l r t).edges T)) :
    let L := fun W => (model l r t).bound (tightened t W)
    L ∅ = t*t ∧ L S = t*t ∧ L T = t*t ∧ L (S ∪ T) = 2*(t*t) ∧ L (S ∩ T) = t*t ∧
      L S + L T < L (S ∪ T) + L (S ∩ T) := by
  intro L
  have val (W : Set I) : L W = max 1 (((model l r t).edges W).card : ℝ) * (t*t) :=
    (exact_value l r t ht.le W).csInf_eq
  have union : (model l r t).edges (S ∪ T) =
      (model l r t).edges S ∪ (model l r t).edges T := by
    ext e
    have mem (W : Set I) : e ∈ (model l r t).edges W ↔ l e ∈ W ∨ r e ∈ W :=
      ⟨fun h => (Finset.mem_filter.mp h).2, fun h => Finset.mem_filter.mpr ⟨Finset.mem_univ e,h⟩⟩
    rw [Finset.mem_union, mem, mem, mem, Set.mem_union, Set.mem_union]
    tauto
  have count : ((model l r t).edges (S ∪ T)).card = 2 := by
    rw [union, Finset.card_union_of_disjoint hd, hs, ht']
  have zero : (model l r t).edges ∅ = ∅ := by ext e; simp [edges, incident]
  have common : (model l r t).edges (S ∩ T) = ∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro e he
    have both := (Finset.mem_filter.mp he).2
    exact Finset.disjoint_left.mp hd
      (Finset.mem_filter.mpr ⟨Finset.mem_univ e, Or.imp (fun h => h.1) (fun h => h.1) both⟩)
      (Finset.mem_filter.mpr ⟨Finset.mem_univ e, Or.imp (fun h => h.2) (fun h => h.2) both⟩)
  rw [val ∅, val S, val T, val (S ∪ T), val (S ∩ T), count, hs, ht', zero, common]
  norm_num
  linarith [mul_pos ht ht]

end SharedFloor

end Minlp.PartialLift.Model
