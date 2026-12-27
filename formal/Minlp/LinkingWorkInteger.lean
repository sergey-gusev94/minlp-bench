module

public import Minlp.LinkingWorkPrimitives

@[expose] public section

/-!
# Binary search, scalar probes and the cost of a sheet

Each integer endpoint search starts at minus two to the input width.
There are exactly b+2 comparisons, independently of the number of
integers in the box. The same code handles stationary roots and all
other events in the box.
-/

noncomputable section
namespace Minlp.LinkingOracle.Work

open Expr Set
open scoped Classical

variable {I J : Type*} {m : Model I J} {A : Charges} {r : ℝ → ℝ → ℚ}
    {b d N : ℕ} {L : Bounds} {x : ℝ}

def rangeWork (m : Model I J) (A : Charges) (L : Bounds) (x : ℝ) :=
  A.order L.W m.a x + A.order L.W x m.b

/-- Each step forms its midpoint by a shift and addition, compares and
updates the bracket. The last step writes the three neighboring integers. -/
def bisectWork (A : Charges) (L : Bounds) (b : ℕ) (x : ℝ) (z : ℤ) : ℕ → ℕ
  | 0 => 4 * school (b+4)
  | i+1 =>
    let a := z+2^i
    4 * school (b+4) + A.order L.W x a +
      if x < (a : ℝ) then bisectWork A L b x z i else bisectWork A L b x a i

def intsWork (m : Model I J) (A : Charges) (L : Bounds) (b : ℕ) (xs : List ℝ) :=
  loop xs fun x => rangeWork m A L x +
    if x ∈ Icc (m.a : ℝ) m.b then bisectWork A L b x (-(2^b)) (b+2) else 0

def probeWork (m : Model I J) (A : Charges) (L : Bounds) (b : ℕ) (integer : Bool) (xs : List ℝ) :=
  if integer then intsWork m A L b xs else meshWork A L xs

def probeBudget (b : ℕ) (L : Bounds) :=
  meshBudget L + cutCount L * (1+(L.U+L.U+(b+3)*(5*L.U)))

variable (h : Enough A r b L) (hs : m.DataSize b)

include h hs in
theorem range_le (hx : Tag L.d L.W x) : rangeWork m A L x ≤ L.U + L.U := by
  have le : b ≤ L.W := (Nat.le_add_right _ _).trans (h.bits.trans h.le)
  exact Nat.add_le_add (h.compare (Or.inl (hs.a.mono le)) hx)
    (h.compare hx (Or.inl (hs.bnd.mono le)))

include h in
theorem bisection_le (hx : Tag L.d L.W x) (z : ℤ) (i : ℕ)
    (hl : -(2^(b+4)) ≤ z) (hu : z+2^i ≤ 2^(b+4)) :
    bisectWork A L b x z i ≤ (i+1)*(5*L.U) := by
  have sw := h.school (h.bits.trans (h.le.trans (word_big _ _ _)))
  induction i generalizing z with
  | zero =>
    rw [bisectWork]
    omega
  | succ i ih =>
    have ha : z+2^i+2^i ≤ 2^(b+4) := by
      rw [pow_succ] at hu
      linarith
    have lo := hl.trans (le_add_of_nonneg_right (show 0 ≤ (2 : ℤ)^i by positivity))
    have hi := (le_add_of_nonneg_right (show 0 ≤ (2 : ℤ)^i by positivity)).trans ha
    have test := h.compare hx
      (Or.inl ((Fits.integer _ (abs_le.mpr ⟨lo,hi⟩)).mono (h.bits.trans h.le)))
    rw [bisectWork,Nat.succ_mul (i+1)]
    split
    · have le := ih z hl hi
      omega
    · have le := ih _ lo ha
      omega

include hs in
theorem neighbor_width (hx : x ∈ Icc (m.a : ℝ) m.b) {y : ℝ} (hy : y ∈ neighbors b x) :
    Fits (b+4) y := by
  have lo := (abs_le.mp hs.a.magnitude).1.trans hx.1
  have hi := hx.2.trans (abs_le.mp hs.bnd.magnitude).2
  have fl : -((2 : ℤ)^b) ≤ ⌊x⌋ := Int.le_floor.mpr (by push_cast; exact lo)
  have fu : ⌊x⌋ ≤ (2 : ℤ)^b := by exact_mod_cast (Int.floor_le x).trans hi
  rw [neighbors_eq m hs hx] at hy
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hy
  have pos : 0 < (2 : ℤ)^b := by positivity
  rcases hy with rfl|rfl|rfl <;> apply Fits.integer <;>
    rw [abs_le,pow_add] <;> norm_num <;> omega

variable {ps : List Expr} (batch : Batch b L ps)

include h hs batch in
theorem ints_le : intsWork m A L b (cuts m ps) ≤ cutCount L * (1+(L.U+L.U+(b+3)*(5*L.U))) := by
  refine loop_le (fun x hx => ?_) (cuts_length batch m)
  have ht := (cuts_tag h hs batch hx).widen h.le
  refine Nat.add_le_add (range_le h hs ht) ?_
  split
  · refine bisection_le h ht _ _ ?_ ?_
    · exact neg_le_neg (pow_le_pow_right₀ (by decide) (by omega))
    · rw [pow_add,pow_add]
      linarith [show 0 < (2 : ℤ)^b by positivity]
  · exact Nat.zero_le _

include h hs batch in
theorem probe_le (integer : Bool) :
    probeWork m A L b integer (cuts m ps) ≤ probeBudget b L := by
  cases integer
  · exact (mesh_le h hs batch).trans (Nat.le_add_right _ _)
  · exact (ints_le h hs batch).trans (Nat.le_add_left _ _)

include h hs batch in
theorem probe_tag {integer : Bool} (hx : x ∈ probes m r b integer (cuts m ps)) :
    Tag L.d L.W x := by
  cases integer
  · exact mesh_tag h hs batch hx
  obtain ⟨t,_,ht⟩ := List.mem_flatMap.mp hx
  split at ht
  next g => exact Or.inl ((neighbor_width hs g ht).mono (h.bits.trans h.le))
  contradiction

include batch in
theorem probe_length (m : Model I J) (r : ℝ → ℝ → ℚ) (integer : Bool) :
    (probes m r b integer (cuts m ps)).length ≤ probeCount L := by
  cases integer
  · exact mesh_length batch r m
  have le : (ints m b (cuts m ps)).length ≤ (cuts m ps).length * 3 := by
    apply flat_length
    intro x _
    split <;> simp [neighbors]
  unfold probes
  rw [ite_eq_left rfl]
  unfold probeCount
  have len := cuts_length batch m
  omega

variable [Fintype I] [Fintype J]

/-- In addition to the denominator and objective, store numerators of
the leaves and their products with the common factor. -/
def buildWork (m : Model I J) (b d : ℕ) (B : Sheet J) :=
  cost b d B.Q + cost b d (B.objective m) +
    loop Finset.univ.toList fun j => cost b d (B.Z j) + cost b d (indet.times (B.Z j))

def sheetWork (m : Model I J) (A : Charges) (L : Bounds) (r : ℝ → ℝ → ℚ) (b : ℕ)
    (integer : Bool) (B : Sheet J) :=
  let ps := B.second m
  let xs := cuts m ps
  buildWork m b L.d B + rootsWork A L b ps + probeWork m A L b integer xs +
    loop (probes m r b integer xs) fun x => rangeWork m A L x + signWork A L ps x

def buildBudget (N : ℕ) (L : Bounds) :=
  L.s*L.U + L.s*L.U + N*(1+(L.s*L.U + L.s*L.U))

def sheetBudget (N : ℕ) (L : Bounds) :=
  buildBudget N L + rootBudget L + probeBudget N L +
    probeCount L * (1+(L.U+L.U+signBudget L))

/-- Sizes of the arrays actually used in the search and in the output. -/
structure Ready (m : Model I J) (b : ℕ) (L : Bounds) (B : Sheet J) : Prop where
  batch : Batch b L (B.second m)
  den : Good b L.d L.s B.Q
  obj : Good b L.d L.s (B.objective m)
  vars : ∀ j, Good b L.d L.s (B.Z j) ∧ Good b L.d L.s (indet.times (B.Z j))

variable {B : Sheet J} (ok : Ready m b L B)

include h ok in
theorem build_le (hn : Fintype.card J ≤ N) :
    buildWork m b L.d B ≤ buildBudget N L := by
  refine Nat.add_le_add (Nat.add_le_add (h.price ok.den) (h.price ok.obj)) ?_
  refine loop_le (fun j _ => Nat.add_le_add (h.price (ok.vars j).1) (h.price (ok.vars j).2)) ?_
  simpa only [Finset.length_toList,Finset.card_univ] using hn

include h hs ok in
theorem sheet_le (hn : Fintype.card J ≤ N) (hb : b ≤ N) (integer : Bool) :
    sheetWork m A L r b integer B ≤ sheetBudget N L := by
  have le : probeBudget b L ≤ probeBudget N L := by unfold probeBudget; gcongr
  refine Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (build_le h ok hn) (roots_le h ok.batch))
    ((probe_le h hs ok.batch integer).trans le)) ?_
  refine loop_le (fun x hx => ?_) (probe_length ok.batch m r integer)
  have tag := probe_tag h hs ok.batch hx
  exact Nat.add_le_add (range_le h hs tag) (signs_le h ok.batch tag)

include ok in
theorem collect_length (r : ℝ → ℝ → ℚ) (integer : Bool) :
    (collect m r b integer B).length ≤ probeCount L := by
  rw [collect,List.length_map]
  exact (List.length_filter_le _ _).trans (probe_length ok.batch m r integer)

variable [DecidableEq I]

include hs in
theorem generated (hn : Fintype.card J + Fintype.card I ≤ N) (c e : ℕ)
    (σ : I ↪ J ⊕ I) (y : ℝ) :
    Ready m b (limits (Fintype.card I) N c e) (sheet m σ y) := by
  obtain ⟨hq,hz⟩ := sheet_good hs σ hn y
  obtain ⟨u,v,z⟩ := outputs_good hs hn hq hz
  exact ⟨⟨second_length hn _,fun _ hp => second_good hs hn hq hz hp⟩,u,v,z⟩

end Minlp.LinkingOracle.Work
