module

public import Minlp.BudgetSearchCells

@[expose] public section

/-!
# Affine recovery and quadratic substitution for the budget-star oracle

There are just two extra halfspaces on a closed cell. In the mixed case
they bound the residual leaf. Otherwise they enforce the budget equality.
-/

noncomputable section
open Finset Minlp.PolygonMin
open scoped Classical

namespace Minlp.BudgetStar.Model

variable {ι : Type*} [Fintype ι] [DecidableEq ι] (M : Model ι)

def clipRow (u : ↥M.regions) (i : ι) : Row :=
  if .inr (i,false) ∈ u.val then ⟨0,0,0⟩
  else if .inr (i,true) ∈ u.val then
    ⟨-M.e i / (2*M.d i), -M.w i / (2*M.d i), -M.f i / (2*M.d i)⟩
  else ⟨0,0,1⟩

theorem clipRow_eval {u : ↥M.regions} {p : ℝ × ℝ} (hp : M.Patch u p)
    (i : ι) (hi : 0 < M.d i) : (M.clipRow u i).eval p = M.clip p.1 p.2 i := by
  have h (t : Bool) := hp (.inr (i,t)) (mem_union_right _
    (mem_map.mpr ⟨(i,t),mem_product.mpr ⟨mem_filter.mpr ⟨mem_univ _,hi⟩,mem_univ _⟩,rfl⟩))
  have h₀ := h false
  have h₁ := h true
  have pos : 0 < 2*M.d i := by positivity
  simp only [boundary,Row.eval,Bool.false_eq_true,↓reduceIte] at h₀ h₁
  unfold clipRow clip linear
  split
  · next he =>
    rw [ite_eq_left he] at h₀
    rw [max_eq_left (div_nonpos_of_nonpos_of_nonneg (by linarith) pos.le),min_eq_right zero_le_one]
    simp [Row.eval]
  · next he =>
    rw [ite_eq_right he] at h₀
    rw [max_eq_right (div_nonneg (by linarith) pos.le)]
    split
    · next h' =>
      rw [ite_eq_left h'] at h₁
      rw [min_eq_right ((div_le_iff₀ pos).mpr (by linarith))]
      simp only [Row.eval,div_eq_mul_inv]
      ring
    · next h' =>
      rw [ite_eq_right h'] at h₁
      rw [min_eq_left ((le_div_iff₀ pos).mpr (by linarith))]
      simp [Row.eval]

def baseRows (u : ↥M.regions) (S : Finset ι) (i : ι) : Row :=
  if 0 < M.d i then M.clipRow u i else ⟨0,0,if i ∈ S then 1 else 0⟩

def gap (X : ι → Row) : Row :=
  ⟨M.γ - ∑ i, M.w i * (X i).a, -(∑ i, M.w i * (X i).b), M.β - ∑ i, M.w i * (X i).c⟩

def forced (j : ι) (X : ι → Row) : Row :=
  ⟨(M.gap X).a / M.w j, (M.gap X).b / M.w j, (M.gap X).c / M.w j⟩

omit [DecidableEq ι] in
theorem gap_eval (X : ι → Row) (p : ℝ × ℝ) :
    (M.gap X).eval p = M.budget p.1 - M.weight (fun i => (X i).eval p) := by
  simp only [gap,Row.eval,budget,weight,mul_add,sum_add_distrib,sub_mul,sum_mul,neg_mul,
    ← mul_assoc]
  ring

private theorem baseRows_eval {u : ↥M.regions} {p : ℝ × ℝ} (hp : M.Patch u p) (S : Finset ι) :
    (fun i => (M.baseRows u S i).eval p) = M.base p.1 p.2 S := by
  funext i
  unfold baseRows base
  split
  · exact M.clipRow_eval hp i ‹_›
  · simp [Row.eval]

theorem forced_eval {u : ↥M.regions} {p : ℝ × ℝ} (hp : M.Patch u p) (j : ι) (S : Finset ι) :
    (M.forced j (M.baseRows u S)).eval p = M.residual p.1 p.2 j S := by
  rw [residual, ← M.baseRows_eval hp S, ← M.gap_eval]
  simp only [forced,Row.eval,div_eq_mul_inv]
  ring

abbrev Choice := Option (↥M.nonpos × M.Counts)

def choices : Finset M.Choice :=
  if M.nonpos.Nonempty then univ.image some else {none}

theorem choices_card :
    M.choices.card = if M.nonpos.Nonempty then
      M.nonpos.card * ∏ v ∈ M.groups, (M.classSize v + 1) else 1 := by
  unfold choices
  split
  · rw [card_image_of_injective _ (Option.some_injective _),card_univ,M.num_choices]
  · exact card_singleton _

theorem convex_of_none (hn : none ∈ M.choices) : ∀ i, 0 < M.d i := by
  have h : ¬M.nonpos.Nonempty := by
    intro h
    simp [choices,h] at hn
  exact fun i => lt_of_not_ge fun hi => h ⟨i,mem_filter.mpr ⟨mem_univ _,hi⟩⟩

def leafRows (u : ↥M.regions) : M.Choice → ι → Row
  | none => M.clipRow u
  | some (j,c) =>
    let X := M.baseRows u (M.selected u j c)
    Function.update X j.val (M.forced j X)

def liftPoint (u : ↥M.regions) (c : M.Choice) (p : ℝ × ℝ) (i : ι) :=
  (M.leafRows u c i).eval p

theorem lift_convex {u : ↥M.regions} {p : ℝ × ℝ} (hp : M.Patch u p)
    (hn : none ∈ M.choices) : M.liftPoint u none p = M.clip p.1 p.2 :=
  funext fun i => M.clipRow_eval hp i (M.convex_of_none hn i)

theorem lift_mixed {u : ↥M.regions} {p : ℝ × ℝ} (hp : M.Patch u p)
    (j : ↥M.nonpos) (c : M.Counts) :
    M.liftPoint u (some (j,c)) p = M.recover p.1 p.2 j (M.selected u j c) := by
  funext i
  simp only [liftPoint,leafRows,recover]
  by_cases he : i = j.val
  · rw [he,Function.update_self,Function.update_self,M.forced_eval hp]
  · rw [Function.update_of_ne he,Function.update_of_ne he]
    exact congrFun (M.baseRows_eval hp _) i

def opposite (r : Row) : Row := ⟨-r.a,-r.b,-r.c⟩

def side (u : ↥M.regions) (t : Cut ι) :=
  if t ∈ u.val then M.boundary t else opposite (M.boundary t)

def rectangle : Finset Row :=
  {⟨1,0,-M.L⟩,⟨-1,0,M.U⟩,⟨0,1,M.bound⟩,⟨0,-1,M.bound⟩}

def budgetRows (u : ↥M.regions) : M.Choice → Finset Row
  | none =>
    let r := M.gap (M.clipRow u)
    {r,opposite r}
  | some (j,c) =>
    let r := M.forced j (M.baseRows u (M.selected u j c))
    {r,⟨-r.a,-r.b,1-r.c⟩}

def constraints (u : ↥M.regions) (c : M.Choice) :=
  ((M.verticals ∪ M.breaks).image (M.side u) ∪ M.rectangle) ∪ M.budgetRows u c

private theorem opposite_eval (r : Row) (p : ℝ × ℝ) :
    (opposite r).eval p = -r.eval p := by
  simp only [opposite,Row.eval]; ring

omit [DecidableEq ι] in
private theorem rectangle_iff (p : ℝ × ℝ) :
    p ∈ polygon M.rectangle ↔ p.1 ∈ Set.Icc M.L M.U ∧ p.2 ∈ Set.Icc (-M.bound) M.bound := by
  simp only [polygon,Set.mem_ofPred_eq,rectangle,forall_mem_insert,mem_singleton,forall_eq,
    Row.eval, Set.mem_Icc]
  constructor
  · rintro ⟨_,_,_,_⟩; exact ⟨⟨by linarith,by linarith⟩,by linarith,by linarith⟩
  · rintro ⟨⟨_,_⟩,_,_⟩; exact ⟨by linarith,by linarith,by linarith,by linarith⟩

private theorem patch_iff (u : ↥M.regions) (p : ℝ × ℝ) :
    p ∈ polygon ((M.verticals ∪ M.breaks).image (M.side u)) ↔ M.Patch u p := by
  simp only [polygon,Set.mem_ofPred_eq,forall_mem_image,side,Patch]
  refine forall_congr' fun t => forall_congr' fun _ => ?_
  split
  · rfl
  · rw [opposite_eval,neg_nonneg]

private theorem budgetRows_iff {u : ↥M.regions} {p : ℝ × ℝ} (hp : M.Patch u p)
    (hy : p.1 ∈ Set.Icc M.L M.U) {c : M.Choice} (hc : c ∈ M.choices) :
    p ∈ polygon (M.budgetRows u c) ↔ M.feasible p.1 (M.liftPoint u c p) := by
  rcases c with _|⟨j,c⟩
  · have eq : M.weight (M.liftPoint u none p) = M.weight (M.clip p.1 p.2) := by
      rw [M.lift_convex hp hc]
    have box (i : ι) : M.clip p.1 p.2 i ∈ Set.Icc (0:ℝ) 1 :=
      ⟨le_min zero_le_one (le_max_left _ _), min_le_left _ _⟩
    simp only [polygon,Set.mem_ofPred_eq,budgetRows,forall_mem_insert,mem_singleton,forall_eq,
      opposite_eval,gap_eval,neg_nonneg,feasible,hy,M.lift_convex hp hc,box,implies_true,true_and]
    change 0 ≤ M.budget p.1 - M.weight (M.liftPoint u none p) ∧
      M.budget p.1 - M.weight (M.liftPoint u none p) ≤ 0 ↔ _
    rw [eq,← le_antisymm_iff,eq_comm,sub_eq_zero,eq_comm]
  · rw [M.lift_mixed hp, M.feasible_recover_iff j.property (M.cheapest_selected hp j c)]
    let r := M.forced j (M.baseRows u (M.selected u j c))
    have e : (Row.mk (-r.a) (-r.b) (1-r.c)).eval p = 1-r.eval p := by
      simp only [Row.eval]; ring
    simp only [polygon,Set.mem_ofPred_eq,budgetRows,forall_mem_insert,mem_singleton,forall_eq,
      hy,true_and]
    rw [e,sub_nonneg]
    unfold r
    rw [M.forced_eval hp]
    rfl

theorem constraints_iff (u : ↥M.regions) {c : M.Choice} (hc : c ∈ M.choices) (p : ℝ × ℝ) :
    p ∈ polygon (M.constraints u c) ↔
      M.Patch u p ∧ p.2 ∈ Set.Icc (-M.bound) M.bound ∧ M.feasible p.1 (M.liftPoint u c p) := by
  have union (A B : Finset Row) : p ∈ polygon (A ∪ B) ↔ p ∈ polygon A ∧ p ∈ polygon B := by
    simp only [polygon,Set.mem_ofPred_eq,forall_mem_union]
  rw [constraints,union,union,M.patch_iff,M.rectangle_iff]
  constructor
  · rintro ⟨⟨hp,hy,hμ⟩,hb⟩
    exact ⟨hp,hμ,(M.budgetRows_iff hp hy hc).mp hb⟩
  · rintro ⟨hp,hμ,hf⟩
    exact ⟨⟨hp,hf.1,hμ⟩,(M.budgetRows_iff hp hf.1 hc).mpr hf⟩

theorem polygon_compact (u : ↥M.regions) {c : M.Choice} (hc : c ∈ M.choices) :
    IsCompact (polygon (M.constraints u c)) := by
  refine (isCompact_Icc.prod isCompact_Icc).of_isClosed_subset
    (s := Set.Icc M.L M.U ×ˢ Set.Icc (-M.bound) M.bound) ?_ ?_
  · simp only [polygon, Set.ofPred_forall]
    exact isClosed_iInter fun r => isClosed_iInter fun _ =>
      isClosed_le continuous_const (show Continuous r.eval by unfold Row.eval; fun_prop)
  · intro p hp
    obtain ⟨_,hμ,hf⟩ := (M.constraints_iff u hc p).mp hp
    exact ⟨hf.1,hμ⟩


def leafQuad (i : ι) (r : Row) : Quad :=
  ⟨M.d i*r.a*r.a + M.e i*r.a, 2*M.d i*r.a*r.b + M.e i*r.b, M.d i*r.b*r.b,
    2*M.d i*r.a*r.c + M.e i*r.c + M.f i*r.a, 2*M.d i*r.b*r.c + M.f i*r.b,
    M.d i*r.c*r.c + M.f i*r.c⟩

def objective (u : ↥M.regions) (c : M.Choice) : Quad :=
  let Q := fun i => M.leafQuad i (M.leafRows u c i)
  ⟨M.a₂ + ∑ i, (Q i).xx, ∑ i, (Q i).xy, ∑ i, (Q i).yy, M.a₁ + ∑ i, (Q i).x,
    ∑ i, (Q i).y, M.a₀ + ∑ i, (Q i).c⟩

omit [Fintype ι] [DecidableEq ι] in
private theorem leafQuad_eval (i : ι) (r : Row) (p : ℝ × ℝ) :
    (M.leafQuad i r).eval p = M.leaf p.1 i (r.eval p) := by
  simp only [leafQuad,Row.eval,Quad.eval,leaf,linear]
  ring

theorem objective_eval (u : ↥M.regions) (c : M.Choice) (p : ℝ × ℝ) :
    (M.objective u c).eval p = M.obj p.1 (M.liftPoint u c p) := by
  simp only [objective,obj,liftPoint,← M.leafQuad_eval,Quad.eval,add_mul,sum_mul,sum_add_distrib]
  ring

theorem constraints_card (u : ↥M.regions) (c : M.Choice) :
    (M.constraints u c).card ≤ M.verticals.card + 2*M.positive.card + 4 + 2 := by
  have h : M.breaks.card = 2*M.positive.card := by simp [breaks,mul_comm]
  rw [← h]
  unfold constraints
  apply (card_union_le _ _).trans
  apply Nat.add_le_add
  · apply (card_union_le _ _).trans
    apply Nat.add_le_add (card_image_le.trans (card_union_le _ _))
    unfold rectangle
    repeat' first
      | apply (card_insert_le _ _).trans; apply Nat.add_le_add_right
      | exact (card_singleton _).le
  · rcases c with _|⟨j,c⟩ <;> simp only [budgetRows] <;>
      exact (card_insert_le _ _).trans (by rw [card_singleton])

end Minlp.BudgetStar.Model
