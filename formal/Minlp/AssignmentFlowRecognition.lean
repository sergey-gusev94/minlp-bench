module

public import Minlp.AssignmentFlowNetwork
public import Mathlib.Logic.Relation

@[expose] public section

/-!
# Recognizing assignment-flow objectives

The vertices are Boolean choices. Each belongs to exactly one item row.
After collecting like terms and folding squares, `q a b` records the
coefficient of the unordered pair in both orders. Its diagonal is unused.
Positive connected components give the canonical group labels.
-/

noncomputable section
namespace Minlp.AssignmentFlow
open Finset
open scoped Classical

variable {V I G : Type*} (row : V → I) (q : V → V → ℚ)

/-- A representation of the pair coefficients, before restricting to feasible points. -/
structure Grouped (label : V → G) (b : G → ℚ) : Prop where
  nonneg : ∀ g, 0 ≤ b g
  unique : ∀ a c, row a = row c → label a = label c → a = c
  pair : ∀ a c, a ≠ c → q a c = if label a = label c then b (label a) else 0

def Connected := Relation.EqvGen (fun a c => a ≠ c ∧ 0 < q a c)

variable [Fintype V]

def component (a : V) := univ.filter (Connected q a)

def Recognized : Prop :=
  (∀ a c, a ≠ c → 0 ≤ q a c) ∧
  ∀ a, ∃ price : ℚ, 0 ≤ price ∧
    ∀ u ∈ component q a, ∀ v ∈ component q a, u ≠ v →
      row u ≠ row v ∧ 0 < price ∧ q u v = price

variable {row q} {label : V → G} {b : G → ℚ}

theorem mem_component {a c : V} : c ∈ component q a ↔ Connected q a c := by
  simp [component]

theorem self_mem_component (q : V → V → ℚ) (a : V) : a ∈ component q a :=
  mem_component.mpr (.refl _)

theorem component_eq {a c : V} (h : Connected q a c) : component q a = component q c := by
  ext v
  rw [mem_component, mem_component]
  exact ⟨fun p => .trans _ _ _ (.symm _ _ h) p, fun p => .trans _ _ _ h p⟩

omit [Fintype V] in
private theorem Grouped.connected (h : Grouped row q label b) {a c : V} (p : Connected q a c) :
    label a = label c ∧ (a ≠ c → 0 < b (label a)) := by
  induction p with
  | rel u v e =>
    have pos := e.2
    rw [h.pair _ _ e.1] at pos
    split at pos
    · exact ⟨by assumption, fun _ => pos⟩
    · exact (lt_irrefl _ pos).elim
  | refl => exact ⟨rfl, fun ne => (ne rfl).elim⟩
  | symm u v _ ih => exact ⟨ih.1.symm, fun ne => ih.1 ▸ ih.2 ne.symm⟩
  | trans u v w _ _ left right =>
    refine ⟨left.1.trans right.1, fun ne => ?_⟩
    by_cases eq : u = v
    · subst v
      exact right.2 ne
    · exact left.2 eq

theorem Grouped.recognized (h : Grouped row q label b) : Recognized row q := by
  constructor
  · intro a c ne
    rw [h.pair _ _ ne]
    split
    · exact h.nonneg _
    · exact le_rfl
  · intro a
    refine ⟨b (label a), h.nonneg _, fun u hu v hv ne => ?_⟩
    have p := mem_component.mp hu
    have t := mem_component.mp hv
    have l := (h.connected p).1
    have d := h.connected (show Connected q u v from .trans _ _ _ (.symm _ _ p) t)
    rw [l, h.pair u v ne, ite_eq_left d.1]
    exact ⟨fun e => ne (h.unique _ _ e d.1), d.2 ne, rfl⟩

/-- The coefficient test is necessary and sufficient. Vertices with no
positive neighbors form singleton groups. -/
theorem recognized_iff :
    Recognized row q ↔ ∃ b, Grouped row q (component q) b := by
  refine ⟨fun h => ?_, fun ⟨_, g⟩ => g.recognized⟩
  have prices (S : Finset V) : ∃ p : ℚ, 0 ≤ p ∧
      ∀ a, component q a = S → ∀ v ∈ S, a ≠ v → row a ≠ row v ∧ q a v = p := by
    by_cases e : ∃ u, component q u = S
    · obtain ⟨u, rfl⟩ := e
      obtain ⟨p,hp,c⟩ := h.2 u
      refine ⟨p,hp,fun a ha v hv ne => ?_⟩
      have t := c a (ha ▸ self_mem_component q a) v hv ne
      exact ⟨t.1,t.2.2⟩
    · exact ⟨0,le_rfl,fun a ha => (e ⟨a,ha⟩).elim⟩
  choose b hb using prices
  refine ⟨b, fun S => (hb S).1, fun a c r l => ?_, fun a c ne => ?_⟩
  · by_contra ne
    exact ((hb _).2 a l c (self_mem_component q c) ne).1 r
  · split
    · rename_i e
      exact ((hb _).2 a rfl c (e.symm ▸ self_mem_component q c) ne).2
    · rename_i e
      exact le_antisymm (le_of_not_gt (fun pos => e (component_eq (.rel a c ⟨ne,pos⟩))))
        (h.1 a c ne)

/-- Omit unused labels, so that the group type contains only actual components. -/
abbrev Component (q : V → V → ℚ) := ↥(univ.image (component q))

def groupOf (q : V → V → ℚ) (v : V) : Component q :=
  ⟨component q v, mem_image_of_mem _ (mem_univ _)⟩

theorem group_count (q : V → V → ℚ) : Fintype.card (Component q) ≤ Fintype.card V := by
  rw [Fintype.card_coe, ← card_univ]
  exact card_image_le

theorem canonical (r : Recognized row q) :
    ∃ p, Grouped row q (groupOf q) p ∧ ∀ S, S.val.card = 1 → p S = 0 := by
  obtain ⟨b, h⟩ := recognized_iff.mp r
  let p := fun S : Component q => if S.val.card = 1 then 0 else b S.val
  refine ⟨p, ⟨fun S => ?_, fun a c hr hl => h.unique a c hr (congrArg Subtype.val hl),
    fun a c ne => ?_⟩, fun S one => by simp [p, one]⟩
  · unfold p
    split
    · exact le_rfl
    · exact h.nonneg _
  · rw [h.pair a c ne]
    have e : groupOf q a = groupOf q c ↔ component q a = component q c :=
      ⟨fun l => congrArg Subtype.val l, fun l => Subtype.ext l⟩
    by_cases l : component q a = component q c
    · have many : (component q a).card ≠ 1 := by
        intro one
        exact ne (card_le_one.mp one.le _ (self_mem_component q a) _
          (l.symm ▸ self_mem_component q c))
      rw [ite_eq_left l, ite_eq_left (e.mpr l)]
      exact (ite_eq_right many).symm
    · rw [ite_eq_right l, ite_eq_right (mt e.mp l)]

/-- A set lists precisely the Boolean variables with value one. -/
def OneHot (row : V → I) (T : Finset V) := ∀ i, (T.filter (fun a => row a = i)).card = 1

/-- Each symmetric coefficient is counted twice in the ordered sum. -/
def quadratic (q : V → V → ℚ) (C : ℚ) (c : V → ℚ) (T : Finset V) :=
  C + (∑ a ∈ T, c a) + ∑ a ∈ T, (∑ u ∈ T.erase a, q a u) / 2

def Grouped.toModel (h : Grouped row q label b) (rows : Function.Surjective row)
    (C : ℚ) (c : V → ℚ) : Model I G where
  allowed i := (univ.filter (fun a => row a = i)).image label
  unary i g := ∑ a ∈ univ.filter (fun v => row v = i ∧ label v = g), c a
  pair := b
  constant := C
  options i := by
    obtain ⟨a, ha⟩ := rows i
    exact ⟨label a, mem_image_of_mem _ (mem_filter.mpr ⟨mem_univ _, ha⟩)⟩
  nonneg := h.nonneg

variable (h : Grouped row q label b) (rows : Function.Surjective row) (C : ℚ) (c : V → ℚ)

theorem Grouped.unary (a : V) :
    (h.toModel rows C c).unary (row a) (label a) = c a := by
  have e : univ.filter (fun v => row v = row a ∧ label v = label a) = {a} := by
    ext v
    simp only [mem_filter, mem_univ, true_and, mem_singleton]
    exact ⟨fun t => h.unique v a t.1 t.2, by rintro rfl; exact ⟨rfl,rfl⟩⟩
  simp [toModel, e]

def Selects (row : V → I) (T : Finset V) (y : I → V) : Prop :=
  ∀ i, T.filter (fun a => row a = i) = {y i}

variable {T : Finset V} {y : I → V}

omit [Fintype V] in
theorem Selects.row_eq (s : Selects row T y) (i : I) : row (y i) = i :=
  (mem_filter.mp (show y i ∈ T.filter (fun a => row a = i) by simp [s i])).2

omit [Fintype V] in
theorem Selects.onehot (s : Selects row T y) : OneHot row T :=
  fun i => card_eq_one.mpr ⟨y i,s i⟩

theorem Grouped.valid (s : Selects row T y) : (h.toModel rows C c).valid (label ∘ y) :=
  fun i => mem_image_of_mem _ (mem_filter.mpr ⟨mem_univ _, s.row_eq i⟩)

variable [Fintype I]

omit [Fintype V] in
theorem Selects.sum {A : Type*} [AddCommMonoid A] (s : Selects row T y) (w : V → A) :
    ∑ a ∈ T, w a = ∑ i, w (y i) := by
  rw [← sum_fiberwise T row w]
  simp only [s _, sum_singleton]

theorem Grouped.lift {x : I → G} (hx : (h.toModel rows C c).valid x) :
    ∃ T y, Selects row T y ∧ label ∘ y = x := by
  have choices (i : I) : ∃ a, row a = i ∧ label a = x i := by
    obtain ⟨a,ha,e⟩ := mem_image.mp (hx i)
    exact ⟨a,(mem_filter.mp ha).2,e⟩
  choose y hy using choices
  refine ⟨univ.image y, y, fun i => ?_, funext fun i => (hy i).2⟩
  ext v
  rw [mem_filter, mem_singleton]
  constructor
  · rintro ⟨hv,e⟩
    obtain ⟨j,_,rfl⟩ := mem_image.mp hv
    exact congrArg y ((hy j).1.symm.trans e)
  · rintro rfl
    exact ⟨mem_image_of_mem _ (mem_univ i), (hy i).1⟩

omit [Fintype V] in
private theorem Selects.count (s : Selects row T y) (label : V → G) (g : G) :
    (T.filter (fun a => label a = g)).card = Model.count (label ∘ y) g := by
  simpa only [card_filter, Model.count, Function.comp_def] using
    s.sum (fun a => if label a = g then (1 : ℕ) else 0)

include h in
omit [Fintype V] [Fintype I] in
private theorem Grouped.pairSum (a : V) (ha : a ∈ T) :
    (∑ u ∈ T.erase a, q a u) =
      b (label a) * (((T.filter (fun u => label u = label a)).card : ℚ) - 1) := by
  calc
    _ = ∑ u ∈ T.erase a, if label u = label a then b (label a) else 0 := by
      apply sum_congr rfl
      intro u hu
      rw [h.pair a u (mem_erase.mp hu).1.symm]
      simp only [@eq_comm _ (label a)]
    _ = _ := by
      rw [sum_erase_eq_sub ha, ← sum_filter, sum_const, nsmul_eq_mul, ite_eq_left rfl]
      ring

variable [Fintype G]

theorem Grouped.value (s : Selects row T y) :
    quadratic q C c T = (h.toModel rows C c).value (label ∘ y) := by
  let x := label ∘ y
  have unary : (∑ a ∈ T, c a) = ∑ i, (h.toModel rows C c).unary i (x i) := by
    rw [s.sum]
    refine sum_congr rfl fun i _ => ?_
    simpa only [x, Function.comp_apply, s.row_eq i] using (h.unary rows C c (y i)).symm
  let w := fun g => b g * ((Model.count x g : ℚ) - 1) / 2
  rw [quadratic, unary, Model.value]
  refine congrArg₂ (· + ·) rfl ?_
  calc
    _ = ∑ a ∈ T, w (label a) := by
      refine sum_congr rfl fun a ha => ?_
      rw [h.pairSum a ha, s.count]
    _ = ∑ g, w g * (Model.count x g : ℚ) := (s.sum _).trans (Model.price_sum x w)
    _ = _ := by
      refine sum_congr rfl fun g _ => ?_
      change w g * (Model.count x g : ℚ) =
        b g * Model.count x g * ((Model.count x g : ℚ) - 1) / 2
      unfold w
      ring

/-- Every feasible Boolean objective value is attained by an assignment
and conversely. Hence the grouping preserves the entire optimization problem. -/
theorem Grouped.attainable (z : ℚ) :
    (∃ T, OneHot row T ∧ quadratic q C c T = z) ↔
    ∃ x, (h.toModel rows C c).valid x ∧ (h.toModel rows C c).value x = z := by
  constructor
  · rintro ⟨T, one, rfl⟩
    choose y hy using fun i => card_eq_one.mp (one i)
    exact ⟨_, h.valid rows C c hy, (h.value rows C c hy).symm⟩
  · rintro ⟨x, valid, rfl⟩
    obtain ⟨T, y, s, rfl⟩ := h.lift rows C c valid
    exact ⟨T, s.onehot, h.value rows C c s⟩

/-- A checked price certificate solves the original one-hot quadratic. -/
theorem Grouped.optimal {x : I → G} {p : G → ℚ}
    (hx : (h.toModel rows C c).valid x) (cert : (h.toModel rows C c).Certificate x p) :
    ∃ T, OneHot row T ∧ quadratic q C c T = (h.toModel rows C c).bound p ∧
      ∀ U, OneHot row U → quadratic q C c T ≤ quadratic q C c U := by
  obtain ⟨eq, minimal⟩ := (h.toModel rows C c).certificate hx cert
  obtain ⟨T, ht, val⟩ := (h.attainable rows C c _).mpr ⟨x,hx,eq⟩
  refine ⟨T, ht, val, fun U hu => ?_⟩
  obtain ⟨y, hy, vy⟩ := (h.attainable rows C c _).mp ⟨U,hu,rfl⟩
  rw [val, ← eq, ← vy]
  exact minimal y hy

omit [Fintype G] in
/-- One group choice per original Boolean variable. -/
theorem Grouped.choice_count :
    (∑ i, ((h.toModel rows C c).allowed i).card) = Fintype.card V := by
  have eq (i : I) : ((h.toModel rows C c).allowed i).card =
      (univ.filter (fun a => row a = i)).card := by
    apply card_image_of_injOn
    intro a ha u hu e
    exact h.unique a u ((mem_filter.mp ha).2.trans (mem_filter.mp hu).2.symm) e
  simp only [eq, card_filter]
  rw [sum_comm]
  simp

/-- Exact optimization from the coefficient test. The returned set contains
one choice per item, with equality between its true cost and the price bound. -/
theorem solve_recognized (r : Recognized row q) (rows : Function.Surjective row) (C : ℚ)
    (c : V → ℚ) :
    ∃ (b : Component q → ℚ) (grouped : Grouped row q (groupOf q) b),
      let M := grouped.toModel rows C c
      (∃ f, M.network.Run (Fintype.card I) f) ∧
      ∀ f, M.network.Run (Fintype.card I) f →
        ∃ T p, OneHot row T ∧ quadratic q C c T = M.bound p ∧
          ∀ U, OneHot row U → quadratic q C c T ≤ quadratic q C c U := by
  obtain ⟨b, grouped, _⟩ := canonical r
  let M := grouped.toModel rows C c
  refine ⟨b, grouped, M.run_exists, fun f run => ?_⟩
  obtain ⟨x, p, d, cert, _⟩ := M.solve run
  obtain ⟨T, ht, val, opt⟩ := grouped.optimal rows C c d.allowed cert
  exact ⟨T, p, ht, val, opt⟩

end Minlp.AssignmentFlow
