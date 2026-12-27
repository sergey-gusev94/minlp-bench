module

public import Minlp.DualGap

@[expose] public section

/-!
# Prefix enumeration and publication for dual-gap budgets

A trace records a completed branch for every non-pruned child. Values pruned
by closing a side must lie beyond a failed test on that side of the true
vertex. A failed value inside a vertex enclosure can only exclude itself.
Cutoffs may shrink, and any certified underestimate of the dual value works.
-/

namespace Minlp.DualGap
open Matrix Finset
open scoped Matrix
noncomputable section

abbrev Tuple (n : ℕ) := Fin n → ℤ
variable {n r : ℕ} {B : Budget n r}

def realTuple (x : Tuple n) : Vec n := fun i => x i

def agrees (k : ℕ) (p x : Tuple n) := ∀ j : Fin n, j.val < k → p j = x j

def assigned (n k : ℕ) : Finset (Fin n) := univ.filter (fun i => i.val < k)

namespace Proposal

variable (P : Proposal B)

def term (i : Fin n) (x : Tuple n) :=
  B.D i * (B.M *ᵥ (realTuple x - P.center)) i ^ 2 + B.boundCost i (x i)

def spent (k : ℕ) (x : Tuple n) := ∑ i ∈ assigned n k, P.term i x

def offset (i : Fin n) (p : Tuple n) :=
  (B.M *ᵥ (realTuple p - P.center)) i - p i

def cost (i : Fin n) (p : Tuple n) (z : ℝ) :=
  B.D i * (z + P.offset i p) ^ 2 + B.boundCost i z

def vertex (i : Fin n) (p : Tuple n) :=
  -P.offset i p - (B.lo i - B.hi i) / (2 * B.D i)

/-- All dependence on the unassigned coordinates cancels. -/
theorem offset_eq {i : Fin n} {p x : Tuple n} (h : agrees i.val p x) :
    P.offset i p = P.offset i x := by
  let v (y : Tuple n) (j : Fin n) := B.M i j * (realTuple y j - P.center j)
  have hh : (∑ j ∈ univ.erase i, v p j) = ∑ j ∈ univ.erase i, v x j := by
    refine sum_congr rfl fun j hj => ?_
    rcases lt_or_gt_of_ne (mem_erase.mp hj).1 with hji|hij
    · simp only [v, realTuple, h j hji]
    · have hm : B.M i j = 0 := B.lower hij
      simp [v, hm]
  change (∑ j, v p j) - p i = (∑ j, v x j) - x i
  rw [← add_sum_erase _ _ (mem_univ i), ← add_sum_erase _ (v x) (mem_univ i), hh]
  simp only [v, B.unit, realTuple, one_mul]
  ring

theorem cost_at {i : Fin n} {p x : Tuple n} (h : agrees i.val p x) :
    P.cost i p (x i) = P.term i x := by
  rw [cost, P.offset_eq h, offset, add_sub_cancel, term]

theorem spent_eq {k : ℕ} {p x : Tuple n} (h : agrees k p x) :
    P.spent k p = P.spent k x := by
  apply sum_congr rfl
  intro i hi
  have hi' : i.val < k := (mem_filter.mp hi).2
  have he : agrees i.val p x := fun j hj => h j (hj.trans hi')
  rw [← P.cost_at (show agrees i.val p p from fun _ _ => rfl), h i hi', P.cost_at he]

theorem spent_next (i : Fin n) {p x : Tuple n} (h : agrees i.val p x) :
    P.spent i.val p + P.cost i p (x i) = P.spent (i.val + 1) x := by
  have hs : assigned n (i.val+1) = insert i (assigned n i.val) := by
    ext j
    simp only [assigned, mem_filter, mem_univ, true_and, mem_insert, Fin.ext_iff]
    omega
  rw [P.spent_eq h, P.cost_at h, spent, spent, hs, sum_insert (by simp [assigned]), add_comm]

/-- The prefix omits nonnegative row costs and the remaining pivots and bound costs. -/
theorem prefix_le {x : Tuple n} (hb : B.inBox (realTuple x)) (hs : B.side (realTuple x))
    (k : ℕ) : P.value + P.spent k x ≤ B.obj (realTuple x) := by
  have he : P.spent k x ≤ ∑ i, P.term i x := by
    apply sum_le_sum_of_subset_of_nonneg (subset_univ _)
    intro i _ _
    exact add_nonneg (mul_nonneg (B.pivot i).le (sq_nonneg _)) (B.bound_nonneg hb i)
  refine (add_le_add_right he P.value).trans ?_
  rw [P.identity, B.squares, Budget.slack]
  unfold term
  rw [sum_add_distrib]
  have hr := B.row_nonneg hs
  simp only [realTuple] at *
  linarith only [hr]

theorem growth (i : Fin n) (p : Tuple n) (a z : ℝ) :
    P.cost i p z - P.cost i p a = B.D i * (z-a) * (z+a-2*P.vertex i p) := by
  unfold cost vertex Budget.boundCost
  have h := B.pivot i
  field_simp
  ring

/-- A certificate can close a side only when its enclosure puts the tested
value beyond the vertex. Taking a = z always permits an individual test. -/
def skipped (T Δ : ℝ) (i : Fin n) (p : Tuple n) (z : ℤ) : Prop :=
  ∃ a W dual : ℝ, T ≤ W ∧ dual ≤ P.value ∧
    W + Δ < dual + P.spent i.val p + P.cost i p a ∧
    ((z : ℝ) = a ∨ (P.vertex i p ≤ a ∧ a ≤ z) ∨ (a ≤ P.vertex i p ∧ (z : ℝ) ≤ a))

theorem skipped_iff {T Δ : ℝ} {i : Fin n} {p : Tuple n} {z : ℤ} :
    P.skipped T Δ i p z ↔ T + Δ < P.value + P.spent i.val p + P.cost i p z := by
  refine ⟨fun hs => ?_, fun h => ⟨z,T,P.value,le_rfl,le_rfl,h,Or.inl rfl⟩⟩
  obtain ⟨a,W,d,hW,hd,hfail,ha⟩ := hs
  have hc : P.cost i p a ≤ P.cost i p z := by
    apply sub_nonneg.mp
    rw [P.growth, mul_assoc]
    apply mul_nonneg (B.pivot i).le
    rcases ha with e | ⟨e,f⟩ | ⟨e,f⟩
    · rw [e, sub_self, zero_mul]
    · exact mul_nonneg (sub_nonneg.mpr f) (by linarith only [e,f])
    · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr f) (by linarith only [e,f])
  linarith only [hW,hd,hfail,hc]

theorem skip_safe {T Δ : ℝ} {i : Fin n} {p x : Tuple n}
    (h : agrees i.val p x) (hs : P.skipped T Δ i p (x i))
    (hb : B.inBox (realTuple x)) (hr : B.side (realTuple x)) :
    T + Δ < B.obj (realTuple x) := by
  have hs' := P.skipped_iff.mp hs
  have hp := P.prefix_le hb hr (i.val+1)
  rw [← P.spent_next i h] at hp
  linarith only [hs',hp]

end Proposal

/-- The additional tests at leaves may include arbitrary nonlinear rows.
They are the relaxed tests, so a leaf passing them need not be exactly feasible. -/
def eligible (B : Budget n r) (rows : Tuple n → Prop) (x : Tuple n) :=
  B.inBox (realTuple x) ∧ B.side (realTuple x) ∧ rows x

/-- Every integer value either has a pruning certificate or a child trace.
A leaf can use the unshrunk cutoff and an objective underestimate. -/
inductive Trace (P : Proposal B) (rows : Tuple n → Prop) (T Δ : ℝ)
    (L : Finset (Tuple n)) : ℕ → Tuple n → Prop
  | leaf (p : Tuple n) (test : p ∈ L ∨ ¬eligible B rows p ∨
      ∃ W lb : ℝ, T ≤ W ∧ lb ≤ B.obj (realTuple p) ∧ W + Δ < lb) :
      Trace P rows T Δ L n p
  | step (i : Fin n) (p : Tuple n)
      (next : ∀ z : ℤ, B.l i ≤ z → z ≤ B.u i → ¬P.skipped T Δ i p z →
        Trace P rows T Δ L (i.val + 1) (Function.update p i z)) :
      Trace P rows T Δ L i.val p

variable {P : Proposal B} {rows : Tuple n → Prop} {T Δ : ℝ} {L : Finset (Tuple n)}

theorem Trace.reach {k : ℕ} {p x : Tuple n} (tr : Trace P rows T Δ L k p)
    (hp : agrees k p x) (hx : eligible B rows x) (ho : B.obj (realTuple x) ≤ T + Δ) :
    x ∈ L := by
  induction tr with
  | leaf p test =>
    have he : p = x := funext (fun j => hp j j.isLt)
    subst p
    rcases test with ht|ht|⟨W,lb,ht,hl,hcut⟩
    · exact ht
    · exact (ht hx).elim
    · linarith only [ho, ht, hl, hcut]
  | step i p _ ih =>
    have hb : (B.l i : ℝ) ≤ x i ∧ (x i : ℝ) ≤ B.u i := hx.1 i
    have hi : B.l i ≤ x i ∧ x i ≤ B.u i := by exact_mod_cast hb
    apply ih (x i) hi.1 hi.2 (fun h => ho.not_gt (P.skip_safe hp h hx.1 hx.2.1))
    intro j hj
    by_cases e : j = i
    · subst j
      exact Function.update_self _ _ _
    · rw [Function.update_of_ne e]
      exact hp j (by omega)

theorem Trace.complete {x : Tuple n} (tr : Trace P rows T Δ L 0 0)
    (hx : eligible B rows x) (ho : B.obj (realTuple x) ≤ T + Δ) :
    x ∈ L :=
  tr.reach (fun _ h => by omega) hx ho

theorem Trace.enlarge {k : ℕ} {p : Tuple n} {L' : Finset (Tuple n)}
    (tr : Trace P rows T Δ L k p) (h : L ⊆ L') : Trace P rows T Δ L' k p := by
  induction tr with
  | leaf p ht => exact .leaf p (ht.imp_left (fun hp => h hp))
  | step i p _ ih => exact .step i p ih

open scoped Classical in
/-- An exact finite enumeration. The trace also permits other orders, stronger
objective enclosures at the leaves and shrinking the cutoff during a round. -/
def enumerate (P : Proposal B) (rows : Tuple n → Prop) (T Δ : ℝ)
    (k : ℕ) (p : Tuple n) : Finset (Tuple n) :=
  if h : k < n then
    let i : Fin n := ⟨k,h⟩
    ((Icc (B.l i) (B.u i)).filter (fun z => ¬P.skipped T Δ i p z)).biUnion
      (fun z => enumerate P rows T Δ (k+1) (Function.update p i z))
  else if eligible B rows p ∧ B.obj (realTuple p) ≤ T + Δ then {p} else ∅
termination_by n-k

theorem enumeration (P : Proposal B) (rows : Tuple n → Prop) (T Δ : ℝ)
    (k : ℕ) (p : Tuple n) (hk : k ≤ n) :
    Trace P rows T Δ (enumerate P rows T Δ k p) k p := by
  classical
  rw [enumerate]
  split
  · next h =>
    let i : Fin n := ⟨k,h⟩
    apply Trace.step i
    intro z hl hu hs
    apply (enumeration P rows T Δ (k+1) (Function.update p i z) h).enlarge
    exact fun y hy => mem_biUnion.mpr ⟨z, mem_filter.mpr ⟨mem_Icc.mpr ⟨hl,hu⟩,hs⟩,hy⟩
  · have : k = n := by omega
    subst k
    apply Trace.leaf
    split
    · exact Or.inl (mem_singleton_self p)
    · next he =>
      by_cases hr : eligible B rows p
      · exact Or.inr <| Or.inr ⟨T,B.obj (realTuple p),le_rfl,le_rfl,
          lt_of_not_ge (fun h => he ⟨hr,h⟩)⟩
      · exact Or.inr (Or.inl hr)
termination_by n-k

theorem enumerate_sound {k : ℕ} {p x : Tuple n} (h : x ∈ enumerate P rows T Δ k p) :
    eligible B rows x ∧ B.obj (realTuple x) ≤ T + Δ := by
  rw [enumerate] at h
  split at h
  · obtain ⟨z,_,hz⟩ := mem_biUnion.mp h
    exact enumerate_sound hz
  · split at h
    · next ht => exact mem_singleton.mp h ▸ ht
    · exact (notMem_empty _ h).elim
termination_by n-k

theorem enumerate_iff (x : Tuple n) : x ∈ enumerate P rows T Δ 0 0 ↔
    eligible B rows x ∧ B.obj (realTuple x) ≤ T + Δ :=
  ⟨enumerate_sound, fun h => (enumeration P rows T Δ 0 0 (Nat.zero_le n)).complete h.1 h.2⟩

/-- All distinct nonempty prefixes of the integer box, including pruned children. -/
abbrev Prefix (B : Budget n r) :=
  Σ i : Fin n, (j : {j : Fin n // j ≤ i}) → ↥(Icc (B.l j.val) (B.u j.val))

theorem prefix_count (visit : Finset (Prefix B)) :
    visit.card ≤ ∑ i : Fin n, ∏ j : {j : Fin n // j ≤ i},
      (B.u j.val + 1 - B.l j.val).toNat := by
  refine (card_le_univ visit).trans_eq ?_
  simp only [Prefix, Fintype.card_sigma, Fintype.card_pi, Fintype.card_coe, Int.card_Icc]

/-- Inserting the cutoff plus the allowance implements the empty-survivor
case without extended-real subtraction. -/
def capped (B : Budget n r) (T Δ : ℝ) (L : Finset (Tuple n)) :=
  (insert (T+Δ) (L.image (fun x => B.obj (realTuple x)))).min' (insert_nonempty _ _)

theorem capped_le : capped B T Δ L ≤ T + Δ := min'_le _ _ (mem_insert_self _ _)

theorem capped_le_leaf {x : Tuple n} (hx : x ∈ L) :
    capped B T Δ L ≤ B.obj (realTuple x) :=
  min'_le _ _ (mem_insert_of_mem (mem_image_of_mem _ hx))

theorem no_survivor (h : ∀ x ∈ L, T + Δ ≤ B.obj (realTuple x)) :
    capped B T Δ L - Δ = T := by
  have he : capped B T Δ L = T + Δ := by
    apply le_antisymm capped_le
    apply le_min'
    intro z hz
    rcases mem_insert.mp hz with e|hm
    · exact e.ge
    · obtain ⟨x,hx,rfl⟩ := mem_image.mp hm
      exact h x hx
  rw [he,add_sub_cancel_right]

/-- Acceptance is represented by the rounded tuple x and the reported value z.
All row checks admit x, and the objective allowance applies below the cutoff. -/
theorem Trace.paid {x : Tuple n} {z : ℝ} (tr : Trace P rows T Δ L 0 0)
    (cover : z < T → eligible B rows x ∧ B.obj (realTuple x) ≤ z + Δ) :
    capped B T Δ L - Δ ≤ z := by
  rcases lt_or_ge z T with h|h
  · obtain ⟨hx,ho⟩ := cover h
    have hm := tr.complete hx (ho.trans (add_le_add_left h.le _))
    linarith only [ho, capped_le_leaf (B := B) (T := T) (Δ := Δ) hm]
  · linarith only [h, capped_le (B := B) (L := L) (T := T) (Δ := Δ)]

theorem Trace.stored {x : Tuple n} (tr : Trace P rows T Δ L 0 0) (hd : 0 ≤ Δ)
    (hx : eligible B rows x) : min T (capped B T Δ L) ≤ B.obj (realTuple x) := by
  rcases lt_or_ge (B.obj (realTuple x)) T with h|h
  · exact (min_le_right _ _).trans <| capped_le_leaf <|
      tr.complete hx (h.le.trans (le_add_of_nonneg_right hd))
  · exact (min_le_left _ _).trans h

theorem Trace.optimal {exactRows : Tuple n → Prop} {x : Tuple n}
    (tr : Trace P rows T Δ L 0 0) (hd : 0 ≤ Δ)
    (cover : ∀ y, exactRows y → eligible B rows y)
    (hx : exactRows x) (hT : B.obj (realTuple x) ≤ T)
    (best : ∀ y ∈ L, B.obj (realTuple x) ≤ B.obj (realTuple y)) :
    exactRows x ∧ IsMinOn (fun y => B.obj (realTuple y)) {y | exactRows y} x := by
  have hc : B.obj (realTuple x) ≤ capped B T Δ L := by
    apply le_min'
    intro z hz
    rcases mem_insert.mp hz with e|hm
    · exact (hT.trans (le_add_of_nonneg_right hd)).trans e.ge
    · obtain ⟨y,hy,rfl⟩ := mem_image.mp hm
      exact best y hy
  exact ⟨hx, fun y hy => (le_min hT hc).trans (tr.stored hd (cover y hy))⟩

/-- Ties are included, hence the conclusion covers the incumbent itself. -/
theorem Trace.fixing {U : ℝ} {x : Tuple n} (tr : Trace P rows T Δ L 0 0)
    (hU : U ≤ T) (only : ∀ y ∈ L, B.obj (realTuple y) ≤ U + Δ → y = x)
    {y : Tuple n} (hy : eligible B rows y) {z : ℝ}
    (ho : B.obj (realTuple y) ≤ z + Δ) (hz : z ≤ U) : y = x := by
  have h := ho.trans (add_le_add_left hz _)
  exact only y (tr.complete hy (h.trans (add_le_add_left hU _))) h

theorem Trace.unique_optimum {U : ℝ} {x incumbent : Tuple n} {exactRows : Tuple n → Prop}
    (tr : Trace P rows T Δ L 0 0) (hU : U ≤ T)
    (only : ∀ y ∈ L, B.obj (realTuple y) ≤ U + Δ → y = x)
    (cover : ∀ y, exactRows y → eligible B rows y) (hx : exactRows x)
    (hi : eligible B rows incumbent) (hu : B.obj (realTuple incumbent) ≤ U + Δ) :
    exactRows x ∧ incumbent = x ∧ ∀ y, exactRows y → y ≠ x → B.obj (realTuple x) < B.obj (realTuple y) := by
  have e := tr.fixing hU only hi hu le_rfl
  refine ⟨hx,e, ?_⟩
  rw [e] at hu
  intro y hy hne
  apply lt_of_not_ge
  intro h
  exact hne (tr.fixing hU only (cover y hy) (h.trans hu) le_rfl)

end
end Minlp.DualGap
