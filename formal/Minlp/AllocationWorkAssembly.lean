module

public import Minlp.AllocationWorkLift

@[expose] public section

/-!
# Sparse rational data for the constructed allocation lift

For each tuple record one acceptance flag and a table of coefficients
on the face coordinates, its vertex labels and the constant one. A row
that uses an absent coordinate has a zero coefficient in this block.
The table includes products that can be dropped for a particular graph.
-/

noncomputable section
namespace Minlp.AllocationWork
open BorderedZ RationalElimination Finset AllocationSupport AllocationSupport.Rational Sum
open scoped Classical

variable {V J : Type*} [DecidableEq V] [Fintype V] [DecidableEq J] [Fintype J]
    {E : V → V → Prop} {k r : ℕ} (A : J → V → ℚ) (h : J → ℚ) (u : V → ℚ)

/-- The absent index means the constant one. -/
abbrev Address (a : BlockId E k r) := Option (localVars a ⊕ Fin (r+1))

abbrev Slot (a : BlockId E k r) := (Fin (r+1) × Fin (r+1)) × Address a × Address a

abbrev Full (E : V → V → Prop) (k r : ℕ) := Option (V ⊕ (BlockId E k r × Fin (r+1)))

def locate (a : BlockId E k r) : Full E k r → Option (Address a)
  | none => some none
  | some (inl v) => if hv : v ∈ a.1.val ∪ a.2.1.val.biUnion id then some (some (inl ⟨v,hv⟩)) else none
  | some (inr (b,i)) => if a = b then some (some (inr i)) else none

def component (a : BlockId E k r) (i : Fin (r+1)) : Address a → Run ℚ
  | none => read 1
  | some (inl v) => (vertices A h u a).alloc (a.2.2 i).val v
  | some (inr j) => read (if i = j then 1 else 0)

def entry (a : BlockId E k r) (p : Slot a) :=
  mul (component A h u a p.1.1 p.2.1) (component A h u a p.1.2 p.2.2)

def buildBlock (a : BlockId E k r) : Run (Bool × (Slot a → ℚ)) :=
  ⟨((passes A h u a).result,fun p => (entry A h u a p).result),
    (passes A h u a).trace ++ visits (fun p => (entry A h u a p).trace)⟩

def construct (E : V → V → Prop) (k r : ℕ) :
    Run ((a : BlockId E k r) → Bool × (Slot a → ℚ)) :=
  ⟨fun a => (buildBlock A h u a).result,visits (fun a : BlockId E k r => (buildBlock A h u a).trace)⟩

def coefficient (a : BlockId E k r) (data : Slot a → ℚ) (i j : Fin (r+1))
    (p q : Full E k r) : ℚ :=
  match locate a p,locate a q with
  | some x,some y => data ((i,j),x,y)
  | _,_ => 0

theorem kept (a : BlockId E k r) :
    ((construct A h u E k r).result a).1 = true ↔ a ∈ retained A h u E k r := by
  simp [construct,buildBlock,retained]

theorem component_eq (a : BlockId E k r) (i : Fin (r+1)) (p : Full E k r) :
    (locate a p).elim 0 (fun x => ((component A h u a i x).result : ℝ)) =
      probe p (Blocks.vertex (corner A h u) a i) := by
  rcases p with _ | (v | ⟨b,j⟩)
  · simp [locate,component,probe]
  · by_cases hv : v ∈ a.1.val ∪ a.2.1.val.biUnion id <;>
      simp only [locate,hv,dite_true,dite_false,Option.elim_some,Option.elim_none,
        component,probe,Blocks.vertex,corner,allocation,pad,localPoint,point,vertices]
  · by_cases eq : a = b
    · subst b
      by_cases e : i = j <;> simp [locate,component,probe,Blocks.vertex,e]
    simp [locate,probe,Blocks.vertex,eq]

theorem coefficient_eq (a : BlockId E k r) (i j : Fin (r+1)) (p q : Full E k r) :
    (coefficient a ((construct A h u E k r).result a).2 i j p q : ℝ) =
      probe p (Blocks.vertex (corner A h u) a i) * probe q (Blocks.vertex (corner A h u) a j) := by
  rw [← component_eq,← component_eq]
  unfold coefficient
  cases locate a p <;> cases locate a q <;>
    simp [construct,buildBlock,entry]

/-- One table works for all matrix inputs and all the affine rows. This
includes the mass row, both kinds of observed moments and the means. -/
theorem assembled (E : V → V → Prop) (k r : ℕ) :
    let data := (construct A h u E k r).result
    let C := matrices A h u E k r
    ∃ label : C → BlockId E k r, ∃ index : (s : C) → s.val → Fin (r+1),
      (∀ s, (data (label s)).1 = true) ∧
      ∀ (p q : Full E k r) (W : MomentBlocks C), blockMoment W (probe p) (probe q) =
        ∑ s : C, ∑ i : s.val, ∑ j : s.val, W s i j *
          (coefficient (label s) (data (label s)).2 (index s i) (index s j) p q : ℝ) := by
  let C := matrices A h u E k r
  have each (s : C) : ∃ a : BlockId E k r, ((construct A h u E k r).result a).1 = true ∧
      ∀ x : s.val, ∃ i, Blocks.vertex (corner A h u) a i = x.val := by
    obtain ⟨a,ha,e⟩ := Blocks.from_family _ _ s.property
    refine ⟨a,(kept A h u a).mpr ha,fun x => Blocks.from_block _ ?_⟩
    rw [e]
    exact x.property
  choose label ok all using each
  choose idx ht using all
  refine ⟨label,idx,ok,fun p q W => ?_⟩
  simp only [blockMoment,coefficient_eq,ht,mul_assoc]

variable {A h u} {b : ℕ}

def slotCount (k r : ℕ) := (r+1)^2 * (localOrder k r+2)^2

omit [DecidableEq J] [Fintype J] in
theorem slot_bound (a : BlockId E k r) : Fintype.card (Slot a) ≤ slotCount k r := by
  have ha : Fintype.card (Address a) ≤ localOrder k r + 2 := by
    rw [Fintype.card_option,Fintype.card_sum,Fintype.card_fin,Fintype.card_coe]
    have hc := (card_union_le _ _).trans
      (Nat.add_le_add (mem_small.mp a.1.property).2 (union_size a.2.1.property))
    unfold localOrder
    omega
  simp only [Slot,Fintype.card_prod,Fintype.card_fin,slotCount,sq]
  exact Nat.mul_le_mul_left _ (Nat.mul_le_mul ha ha)

def blockFactor (k r : ℕ) := (k+1)*(r+1)*tupleCount r

omit [DecidableEq J] [Fintype J] in
theorem blocks_bound [Nonempty V] (E : V → V → Prop) (k r : ℕ) :
    Fintype.card (BlockId E k r) ≤ blockFactor k r * scale (Fintype.card V) (edges E).card k r := by
  refine (block_limit E k r).trans ?_
  refine (Nat.mul_le_mul_right _ (choices_product Fintype.card_pos k r (edges E).card)).trans_eq ?_
  unfold blockFactor
  ac_rfl

omit [DecidableEq J] [Fintype J] in
/-- The sparse table count includes entries in rejected blocks. -/
theorem table_size [Nonempty V] (E : V → V → Prop) (k r : ℕ) :
    (∑ a : BlockId E k r, (Fintype.card (Slot a) + 1)) ≤
      blockFactor k r * (slotCount k r + 1) * scale (Fintype.card V) (edges E).card k r := by
  refine (sum_le_card_nsmul _ _ _ (fun (a : BlockId E k r) _ => Nat.succ_le_succ (slot_bound a))).trans ?_
  rw [card_univ,smul_eq_mul,Nat.succ_eq_add_one]
  refine (Nat.mul_le_mul_right _ (blocks_bound E k r)).trans_eq ?_
  ac_rfl

open Problem (solveNodes keepNodes)

def passCount (k r : ℕ) := (r+1+1)*(keepNodes (localOrder k r)+1)
def entryCount (k r : ℕ) := (solveNodes (localOrder k r)+1) + (solveNodes (localOrder k r)+1) + 1
def blockWork (k r : ℕ) := passCount k r + slotCount k r * entryCount k r
def blockBits (b k r : ℕ) := (b+1)*(passCount k r + entryCount k r)

omit [DecidableEq J] in
theorem vertex_order (hj : Fintype.card J ≤ r) (a : BlockId E k r) :
    Fintype.card (localVars a ⊕ J) ≤ localOrder k r :=
  (system_order a.1.property a.2.1.property).trans (Nat.add_le_add_left hj _)

theorem DataSize.passes (ha : DataSize A h u b) (hj : Fintype.card J ≤ r) (a : BlockId E k r) :
    Checked b (passCount k r) (AllocationWork.passes A h u a) :=
  Checked.all (le_of_eq (Fintype.card_fin _)) fun _ =>
    (ha.zeroCost _ _).keep _ (vertex_order hj a)

theorem DataSize.component (ha : DataSize A h u b) (hj : Fintype.card J ≤ r)
    (a : BlockId E k r) (i : Fin (r+1)) (p : Address a) :
    Sized b (solveNodes (localOrder k r) + 1) (AllocationWork.component A h u a i p) := by
  rcases p with _ | (v | j)
  · exact (Sized.input (Small.one b)).mono (Nat.succ_pos _)
  · exact ((ha.zeroCost _ _).alloc _ (vertex_order hj a) v).mono (Nat.le_succ _)
  · exact (Problem.indicator b _).mono (Nat.succ_pos _)

theorem DataSize.entry (ha : DataSize A h u b) (hj : Fintype.card J ≤ r)
    (a : BlockId E k r) (p : Slot a) :
    Sized b (entryCount k r) (AllocationWork.entry A h u a p) :=
  (ha.component hj a _ _).times (ha.component hj a _ _)

theorem DataSize.buildBlock (ha : DataSize A h u b) (hj : Fintype.card J ≤ r) (a : BlockId E k r) :
    Budget (blockWork k r) (blockBits b k r) (AllocationWork.buildBlock A h u a).trace := by
  have h1 := Budget.mono (ha.passes hj a) le_rfl
    (Nat.mul_le_mul_left (b+1) (Nat.le_add_right _ (entryCount k r)))
  have h2 := Budget.copies (fun p : Slot a => (AllocationWork.entry A h u a p).trace)
    (fun p => (ha.entry hj a p).paid)
  exact h1.append (h2.mono (Nat.mul_le_mul_right _ (slot_bound a))
    (Nat.mul_le_mul_left _ (Nat.le_add_left _ _)))

/-- Counting every status test and every emitted product separately gives
the required construction bound without any arithmetic between blocks. -/
theorem construct_budget [Nonempty V] (ha : DataSize A h u b) (hj : Fintype.card J ≤ r)
    (E : V → V → Prop) (k : ℕ) :
    Budget (blockFactor k r * blockWork k r * scale (Fintype.card V) (edges E).card k r)
      (blockBits b k r) (construct A h u E k r).trace := by
  refine (Budget.copies (fun a : BlockId E k r => (buildBlock A h u a).trace)
    (ha.buildBlock hj)).mono ?_ le_rfl
  refine (Nat.mul_le_mul_right _ (blocks_bound E k r)).trans_eq ?_
  ac_rfl

theorem construct_work [Nonempty V] (ha : DataSize A h u b) (hj : Fintype.card J ≤ r)
    (E : V → V → Prop) (k : ℕ) :
    let trace := (construct A h u E k r).trace
    let count := blockFactor k r * blockWork k r * scale (Fintype.card V) (edges E).card k r
    trace.length ≤ count ∧ bitWork trace ≤ count * (1000*(blockBits b k r+2)^3) := by
  have hb := construct_budget ha hj E k
  exact ⟨hb.count,hb.bits⟩

end Minlp.AllocationWork
