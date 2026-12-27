module

public import Minlp.Hoffman
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.LinearAlgebra.FiniteDimensional.Basic
public import Mathlib.Analysis.Convex.Hull

@[expose] public section

/-!
# Maximum flow and violation of the projected provenance cuts

A return arc of prescribed value reduces the auxiliary maximum-flow problem
to Hoffman's theorem. This gives equality of the attained maximum and the
minimum cut even when no lift exists. The difference from the target is
then the violation of a row in the original columns. A linear decoder
connects this test to the original signature map at nullity one.
-/

noncomputable section
namespace Minlp.Provenance
open Finset
open scoped Classical

variable {V E K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

namespace Network
variable (N : Network E V)

private def terminals : Network (Option (E ⊕ V ⊕ V)) (Option (Option V)) where
  src
    | none => none
    | some (.inl e) => some (some (N.src e))
    | some (.inr (.inl _)) => some none
    | some (.inr (.inr v)) => some (some v)
  dst
    | none => some none
    | some (.inl e) => some (some (N.dst e))
    | some (.inr (.inl v)) => some (some v)
    | some (.inr (.inr _)) => none

private def arcs (M : K) (y : E → K) (p q : V → K) (a : Option (E ⊕ V ⊕ V)) : K :=
  a.elim M (Sum.elim y (Sum.elim p q))

variable [Fintype E] [Fintype V] {lo hi : E → K}

/-- All values attainable in the two-terminal network after subtracting
the lower bounds. The set includes only flows respecting all capacities. -/
def values (lo hi : E → K) : Set K := {M |
  ∃ (y : E → K) (p q : V → K), (∀ e, 0 ≤ y e ∧ y e ≤ hi e - lo e) ∧
    (∀ v, 0 ≤ p v ∧ p v ≤ N.supply lo v) ∧ (∀ v, 0 ≤ q v ∧ q v ≤ N.demand lo v) ∧
    (∀ v, N.net y v = p v - q v) ∧ ∑ v, p v = M}

theorem value_le_capacity {M : K} (h : M ∈ N.values lo hi) (S : Finset V) :
    M ≤ N.capacity lo hi S := by
  obtain ⟨y, p, q, hy, hp, hq, bal, rfl⟩ := h
  have hnet := N.net_sum y S
  simp_rw [bal, sum_sub_distrib] at hnet
  have hout := sum_le_sum (s := N.outgoing S) fun e _ => (hy e).2
  have hin := sum_nonneg (s := N.incoming S) fun e _ => (hy e).1
  have hs := sum_le_sum (s := Sᶜ) fun v _ => (hp v).2
  have hd := sum_le_sum (s := S) fun v _ => (hq v).2
  unfold capacity
  linarith only [hout, hin, hs, hd, hnet, sum_add_sum_compl S p]

/-- A cut in the network with the fixed return arc can bind only if its
complement contains the supersource and excludes the supersink. -/
private theorem attained {M : K} (box : ∀ e, lo e ≤ hi e) (hm : 0 ≤ M)
    (cut : ∀ S, M ≤ N.capacity lo hi S) : M ∈ N.values lo hi := by
  let L := arcs M (0 : E → K) (0 : V → K) 0
  let U := arcs M (hi - lo) (N.supply lo) (N.demand lo)
  have nonneg (e) : 0 ≤ U e := by
    rcases e with _ | (e | (v | v))
    · exact hm
    · exact sub_nonneg.mpr (box e)
    · exact le_max_left _ _
    · exact le_max_left _ _
  have hbox (e) : L e ≤ U e := by
    cases e with
    | none => exact le_rfl
    | some e =>
      rcases e with e | (v | v) <;> exact nonneg _
  have hcut (W : Set (Option (Option V))) :
      (∑ a ∈ N.terminals.outgoing W, L a) ≤ ∑ a ∈ N.terminals.incoming W, U a := by
    have left : (∑ a ∈ N.terminals.outgoing W, L a) =
        if none ∈ W ∧ some none ∉ W then M else 0 := by
      rw [outgoing, sum_filter, Fintype.sum_option]
      simp [L, arcs, terminals]
    rw [left]
    split
    · next h =>
      let S := univ.filter fun v => some (some v) ∉ W
      have eq : (∑ a ∈ N.terminals.incoming W, U a) = N.capacity lo hi S := by
        rw [incoming, sum_filter, Fintype.sum_option]
        simp [outgoing, capacity, sum_filter, U, arcs,
          terminals, Fintype.sum_sum_type, h.1, h.2, S, add_assoc]
        rw [← sum_sub_distrib]
        exact sum_congr rfl fun _ _ => by split <;> simp
      exact (cut S).trans_eq eq.symm
    · exact sum_nonneg fun e _ => nonneg e
  obtain ⟨z, bal, hz⟩ := N.terminals.hoffman L U hbox hcut
  have back : z none = M := (hz none).2.antisymm (hz none).1
  have he := (N.terminals.balanced_iff z).mp bal
  refine ⟨fun e => z (some (.inl e)), fun v => z (some (.inr (.inl v))),
    fun v => z (some (.inr (.inr v))), fun e => hz (some (.inl e)),
    fun v => hz (some (.inr (.inl v))), fun v => hz (some (.inr (.inr v))), ?_, ?_⟩
  · intro v
    have eq := he (some (some v))
    simp [net, terminals, Fintype.sum_option, Fintype.sum_sum_type] at eq
    simp only [net, sum_sub_distrib]
    linarith only [eq]
  · have eq := he (some none)
    simp [net, terminals, Fintype.sum_option, Fintype.sum_sum_type, back] at eq
    linarith only [eq]

/-- The minimum cut is the attained maximum over all feasible values.
This includes arbitrary rational bounds with no integrality hypothesis. -/
theorem maximum_flow (box : ∀ e, lo e ≤ hi e) :
    ∃ S : Finset V, (∀ T, N.capacity lo hi S ≤ N.capacity lo hi T) ∧
      IsGreatest (N.values lo hi) (N.capacity lo hi S) := by
  obtain ⟨S, _, hs⟩ := univ.exists_min_image (N.capacity lo hi) univ_nonempty
  have least T := hs T (mem_univ _)
  have zero : 0 ∈ N.values lo hi :=
    ⟨0, 0, 0, fun e => ⟨le_rfl, sub_nonneg.mpr (box e)⟩,
      fun _ => ⟨le_rfl, le_max_left _ _⟩, fun _ => ⟨le_rfl, le_max_left _ _⟩,
      by simp [net], by simp⟩
  exact ⟨S, least, N.attained box (N.value_le_capacity zero S) least,
    fun _ hx => N.value_le_capacity hx S⟩

end Network

namespace Data
variable {J H X : Type*} [AddCommGroup X] [Module K X]
    (m : Data E J H X K) (N : Network E V) [Fintype E] [Fintype J]

/-- Every choice of attaining affine pieces gives the same violation,
including ties. Each resulting row remains valid on all lifts. -/
theorem selected_cut (x : X) (W : Set V) (l u : E → X →ₗ[K] K)
    (hl : ∀ e ∈ N.outgoing W, l e ∈ m.lowers e ∧ l e x = m.lo x e)
    (hu : ∀ e ∈ N.incoming W, u e ∈ m.uppers e ∧ u e x = m.hi x e) :
    ((∑ e ∈ N.outgoing W, l e x) - ∑ e ∈ N.incoming W, u e x =
      (∑ e ∈ N.outgoing W, m.lo x e) - ∑ e ∈ N.incoming W, m.hi x e) ∧
    ∀ y, m.Lift N y → (∑ e ∈ N.outgoing W, l e y) ≤ ∑ e ∈ N.incoming W, u e y := by
  refine ⟨congrArg₂ (· - ·) (sum_congr rfl fun e he => (hl e he).2)
    (sum_congr rfl fun e he => (hu e he).2), ?_⟩
  intro y hy
  obtain ⟨z, hz, he⟩ := ((m.projection N y).mp hy).2.2.2
  calc
    _ ≤ ∑ e ∈ N.outgoing W, z e := sum_le_sum fun e h =>
      (le_sup' (fun f : X →ₗ[K] K => f y) (hl e h).1).trans (he e).1
    _ = ∑ e ∈ N.incoming W, z e := hz W
    _ ≤ _ := sum_le_sum fun e h =>
      (he e).2.trans (inf'_le (fun f : X →ₗ[K] K => f y) (hu e h).1)

/-- After the local tests, the attained maximum either reaches the target
and gives a lift or falls short by exactly the violation of a valid row. -/
theorem maximum_flow_test [Fintype V] (x : X) (hs : m.spanRows x)
    (hb : N.balanced (fun e => m.g e x)) (hf : ∀ e, m.fixed x e)
    (hi : ∀ e, m.lo x e ≤ m.hi x e) :
    ∃ M, IsGreatest (N.values (m.lo x) (m.hi x)) M ∧
      ((M = N.target (m.lo x) ∧ m.Lift N x) ∨
       (M < N.target (m.lo x) ∧ ∃ row : X →ₗ[K] K, (∀ y, m.Lift N y → row y ≤ 0) ∧
         row x = N.target (m.lo x) - M)) := by
  obtain ⟨S, least, best⟩ := N.maximum_flow hi
  refine ⟨_, best, ?_⟩
  rcases lt_or_ge (N.capacity (m.lo x) (m.hi x) S) (N.target (m.lo x)) with gap | ok
  · obtain ⟨row, valid, he, _⟩ := m.separation_of_cut N x S gap
    exact Or.inr ⟨gap, row, valid, he⟩
  have le : N.capacity (m.lo x) (m.hi x) S ≤ N.target (m.lo x) := by
    obtain ⟨_, p, _, _, hp, _, _, he⟩ := best.1
    exact he.symm.trans_le (sum_le_sum fun v _ => (hp v).2)
  have full := (N.fullFlow_iff_min_cut hi least).mpr ok
  exact Or.inl ⟨le.antisymm ok, (m.projection N x).mpr
    ⟨hs, hb, hf, (N.circulation_iff_fullFlow _ _).mpr full⟩⟩

end Data

/-- Native signatures and the original label bounds before a basis is chosen. -/
structure Source (E J H X K : Type*) [Field K] [AddCommGroup X] [Module K X] where
  B : (J → K) →ₗ[K] (H → K)
  h : E → X →ₗ[K] (H → K)
  lower : E → J → X →ₗ[K] K
  upper : E → J → X →ₗ[K] K

namespace Source

variable {J H X : Type*} [AddCommGroup X] [Module K X]
    (s : Source E J H X K) (N : Network E V)

/-- Feasibility with the unmodified signature map. -/
def Lift [Fintype E] (x : X) : Prop :=
  ∃ w : E → J → K, N.balanced w ∧ ∀ e, s.B (w e) = s.h e x ∧
    ∀ i, 0 ≤ w e i ∧ s.lower e i x ≤ w e i ∧ w e i ≤ s.upper e i x

variable [Fintype J]

omit [IsStrictOrderedRing K] in
/-- Nullity zero gives a decoder on all signatures. Re-encoding its output
tests the span equations without choosing independent rows. -/
theorem nullity_zero [Fintype E] (hk : Module.finrank K s.B.ker = 0) :
    ∃ T : (H → K) →ₗ[K] (J → K), (∀ w, T (s.B w) = w) ∧
      ∀ x, s.Lift N x ↔ (∀ e, s.B (T (s.h e x)) = s.h e x) ∧
        N.balanced (fun e => s.h e x) ∧
        ∀ e i, 0 ≤ T (s.h e x) i ∧ s.lower e i x ≤ T (s.h e x) i ∧
          T (s.h e x) i ≤ s.upper e i x := by
  obtain ⟨T, hid⟩ := s.B.exists_leftInverse_of_injective (Submodule.finrank_eq_zero.mp hk)
  have ht (w) : T (s.B w) = w := LinearMap.congr_fun hid w
  refine ⟨T, ht, fun x => ?_⟩
  constructor
  · rintro ⟨w, hw, he⟩
    have eq (e) : T (s.h e x) = w e := by rw [← (he e).1, ht]
    refine ⟨fun e => by rw [eq, (he e).1], fun W => ?_, fun e i => ?_⟩
    · simp_rw [← fun e => (he e).1, ← map_sum, hw W]
    · rw [eq]
      exact (he e).2 i
  · rintro ⟨hs, hb, hr⟩
    exact ⟨fun e => T (s.h e x), fun W => by simp only [← map_sum, hb W],
      fun e => ⟨hs e, hr e⟩⟩

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- Pick any nonzero coordinate of a kernel generator. Appending this
coordinate to the signature gives an injective map with a linear left
inverse, hence a decoder and a normalized null vector. -/
theorem decoder (hk : Module.finrank K s.B.ker = 1) :
    ∃ (j : J) (T : (H → K) →ₗ[K] (J → K)) (v : J → K),
      s.B v = 0 ∧ v j = 1 ∧ ∀ w, T (s.B w) + (w j) • v = w := by
  obtain ⟨d, hd⟩ := Module.finrank_pos_iff_exists_ne_zero.mp (show 0 < Module.finrank K s.B.ker by
    rw [hk]; exact Nat.zero_lt_one)
  obtain ⟨j, hj⟩ : ∃ j, d.val j ≠ 0 := by
    by_contra! he
    exact hd (Subtype.ext (funext he))
  let v := (d.val j)⁻¹ • d.val
  have hv : s.B v = 0 := by
    unfold v
    rw [map_smul, LinearMap.mem_ker.mp d.property, smul_zero]
  have hvj : v j = 1 := inv_mul_cancel₀ hj
  let P := s.B.prod (LinearMap.proj j)
  have hinj : P.ker = ⊥ := by
    refine eq_bot_iff.mpr fun w hw => ?_
    have he : (s.B w, w j) = (0, 0) := LinearMap.mem_ker.mp hw
    have hw₀ : w ∈ s.B.ker := LinearMap.mem_ker.mpr (congrArg Prod.fst he)
    obtain ⟨c, hc⟩ := (finrank_eq_one_iff_of_nonzero' d hd).mp hk ⟨w, hw₀⟩
    have hcw : c • d.val = w := congrArg Subtype.val hc
    have hcz : c * d.val j = 0 := (congrFun hcw j).trans (congrArg Prod.snd he)
    rw [← hcw, (mul_eq_zero.mp hcz).resolve_right hj, zero_smul]
    exact Submodule.zero_mem _
  obtain ⟨D, hid⟩ := P.exists_leftInverse_of_injective hinj
  have hdw (w) : D (s.B w, w j) = w := LinearMap.congr_fun hid w
  have hvd := hdw v
  rw [hv, hvj] at hvd
  refine ⟨j, D.comp (LinearMap.inl K _ _), v, hv, hvj, fun w => ?_⟩
  change D (s.B w, 0) + w j • v = w
  rw [← hvd, ← map_smul, ← map_add]
  simpa using hdw w

/-- Retain all label indices. The extra scalar is a copy of label j, so
its repeated bound adds no new restriction. -/
def decodedData (j : J) (T : (H → K) →ₗ[K] (J → K)) (v : J → K) : Data E J H X K where
  basis := LinearEquiv.refl K _
  free := -v
  recover := s.B
  g e := T.comp (s.h e)
  h := s.h
  lower e i := s.lower e (i.getD j)
  upper e i := s.upper e (i.getD j)

omit [IsStrictOrderedRing K] in
/-- The circulation test applies directly to any signature map of nullity
one. The pivot and the decoder are shared by all query points. -/
theorem nullity_one [Fintype E] (hk : Module.finrank K s.B.ker = 1) :
    ∃ (j : J) (T : (H → K) →ₗ[K] (J → K)) (v : J → K),
      s.B v = 0 ∧ v j = 1 ∧ ∀ x, s.Lift N x ↔ (s.decodedData j T v).Lift N x := by
  obtain ⟨j, T, v, hv, hj, ht⟩ := s.decoder hk
  refine ⟨j, T, v, hv, hj, fun x => ?_⟩
  have recover (w : J → K) (z : K) : s.B (w + z • (-v)) = s.B w := by
    rw [map_add, map_smul, map_neg, hv, neg_zero, smul_zero, add_zero]
  constructor
  · rintro ⟨w, hw, he⟩
    refine ⟨w, fun e => w e j, hw, fun W => ?_, fun e => ⟨?_, ?_, (he e).2 j, (he e).2⟩⟩
    · simpa only [Finset.sum_apply] using congrFun (hw W) j
    · change w e + w e j • (-v) = T (s.h e x)
      rw [← (he e).1, smul_neg, ← sub_eq_add_neg, sub_eq_iff_eq_add]
      exact (ht (w e)).symm
    · exact (recover _ _).trans (he e).1
  · rintro ⟨w, z, hw, _, he⟩
    refine ⟨w, hw, fun e => ⟨?_, (he e).2.2.2⟩⟩
    exact (recover (w e) (z e)).symm.trans (he e).2.1

/-- A signature with a locally feasible choice of source amounts. -/
def localSet (e : E) : Set X :=
  {x | ∃ w, s.B w = s.h e x ∧ ∀ j, 0 ≤ w j ∧
    s.lower e j x ≤ w j ∧ w j ≤ s.upper e j x}

/-- For independent labels, local hulls suffice whenever all their
generators admit label amounts satisfying the specified arc bounds. -/
theorem local_hulls [Fintype E] (hk : Module.finrank K s.B.ker = 0)
    {P : E → Set X} (valid : ∀ e, P e ⊆ s.localSet e) {x : X}
    (hx : ∀ e, x ∈ convexHull K (P e)) (hb : N.balanced fun e => s.h e x) :
    s.Lift N x := by
  have convex (e) : Convex K (s.localSet e) := by
    rintro y ⟨p, hp, hlo⟩ z ⟨q, hq, hhi⟩ a b ha hb' _
    refine ⟨a • p + b • q, ?_, fun j => ?_⟩
    · simp only [map_add, map_smul, hp, hq]
    · simp only [map_add, map_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      exact ⟨add_nonneg (mul_nonneg ha (hlo j).1) (mul_nonneg hb' (hhi j).1),
        add_le_add (mul_le_mul_of_nonneg_left (hlo j).2.1 ha)
          (mul_le_mul_of_nonneg_left (hhi j).2.1 hb'),
        add_le_add (mul_le_mul_of_nonneg_left (hlo j).2.2 ha)
          (mul_le_mul_of_nonneg_left (hhi j).2.2 hb')⟩
  obtain ⟨T, hid, iff⟩ := s.nullity_zero N hk
  choose w hw using fun e => convexHull_min (valid e) (convex e) (hx e)
  have he (e) : T (s.h e x) = w e := by rw [← (hw e).1, hid]
  exact (iff x).mpr ⟨fun e => by rw [he, (hw e).1], hb,
    fun e j => by rw [he]; exact (hw e).2 j⟩

end Source

namespace Network

variable (N : Network E V) [Fintype E]

private def ins (v : V) := univ.filter fun e => N.dst e = v
private def outs (v : V) := univ.filter fun e => N.src e = v

private theorem net_eq {M : Type*} [AddCommGroup M] (w : E → M) (v : V) :
    N.net w v = (∑ e ∈ N.outs v, w e) - ∑ e ∈ N.ins v, w e := by
  rw [net, outs, ins, sum_filter, sum_filter, sum_sub_distrib]

variable [Fintype V]

private theorem close_boundary {M : Type*} [AddCommGroup M] (w : E → M) (root : V)
    (h : ∀ v, v ≠ root → (∑ e ∈ N.outs v, w e) = ∑ e ∈ N.ins v, w e) :
    N.balanced w := by
  have hz (v) (hv : v ≠ root) : N.net w v = 0 := by rw [net_eq, h v hv, sub_self]
  have ht : ∑ v, N.net w v = 0 := by rw [N.net_sum]; simp [outgoing, incoming]
  rw [sum_eq_single root (fun v _ hv => hz v hv) (by simp)] at ht
  exact (N.balanced_iff _).mpr fun v => if hv : v = root then hv.symm ▸ ht else hz v hv

/-- Supply labels propagate through perfect mixers in a topological order.
Arc endpoints at the accounting vertex are excluded from this order.
The proportionality equation includes zero inflow, where division by zero
in the field returns zero. Tighter route bounds need a separate check. -/
theorem acyclic_lift {J H : Type*} [Fintype J] (root : V) (rank : E → ℕ)
    (order : ∀ e, N.src e ≠ root → ∀ i, N.dst i = N.src e → rank i < rank e)
    (B : (J → K) →ₗ[K] (H → K)) (vol : H) (volume : ∀ w, B w vol = ∑ j, w j)
    (h : E → H → K) (hn : ∀ e, 0 ≤ h e vol) (hb : N.balanced h)
    (mix : ∀ e, N.src e ≠ root → h e =
      (h e vol / ∑ i with N.dst i = N.src e, h i vol) • ∑ i with N.dst i = N.src e, h i)
    (receipt : E → J → K)
    (hr : ∀ e, N.src e = root → B (receipt e) = h e ∧ ∀ j, 0 ≤ receipt e j) :
    ∃ w : E → J → K, N.balanced w ∧ (∀ e, N.src e = root → w e = receipt e) ∧
      ∀ e, B (w e) = h e ∧ ∀ j, 0 ≤ w e j ∧ w e j ≤ h e vol := by
  let total (v) := ∑ i ∈ N.ins v, h i vol
  let next (w : E → J → K) (e : E) := if N.src e = root then receipt e else
    (h e vol / total (N.src e)) • ∑ i ∈ N.ins (N.src e), w i
  have construct (n : ℕ) : ∃ w, ∀ e, rank e < n →
      w e = next w e ∧ B (w e) = h e ∧ ∀ j, 0 ≤ w e j := by
    induction n with
    | zero => exact ⟨0, fun _ he => (Nat.not_lt_zero _ he).elim⟩
    | succ n ih =>
      obtain ⟨w, hw⟩ := ih
      refine ⟨next w, fun e he => ?_⟩
      by_cases head : N.src e = root
      · simpa [next, head] using hr e head
      have prev (i) (hi : i ∈ N.ins (N.src e)) := hw i
        (lt_of_lt_of_le (order e head i (mem_filter.mp hi).2) (Nat.le_of_lt_succ he))
      refine ⟨?_, ?_, ?_⟩
      · have eq := sum_congr (s₁ := N.ins (N.src e)) rfl fun i hi => (prev i hi).1
        rw [show next w e = _ from ite_eq_right head,
          show next (next w) e = _ from ite_eq_right head, eq]
      · rw [show next w e = _ from ite_eq_right head, map_smul, map_sum]
        rw [sum_congr rfl fun i hi => (prev i hi).2.1]
        exact (mix e head).symm
      · intro j
        rw [show next w e = _ from ite_eq_right head, Pi.smul_apply, sum_apply]
        exact mul_nonneg (div_nonneg (hn e) (sum_nonneg fun i _ => hn i))
          (sum_nonneg fun i hi => (prev i hi).2.2 j)
  obtain ⟨w, hw⟩ := construct (univ.sup rank + 1)
  have spec (e) := hw e (Nat.lt_succ_of_le (le_sup (f := rank) (mem_univ e)))
  refine ⟨w, N.close_boundary w root ?_, ?_, ?_⟩
  · intro v hv
    let incoming := ∑ e ∈ N.ins v, w e
    have eq : (∑ e ∈ N.outs v, w e) =
        ((∑ e ∈ N.outs v, h e vol) / total v) • incoming := by
      rw [sum_div, sum_smul]
      refine sum_congr rfl fun e he => ?_
      rw [(spec e).1]
      simp only [next, (mem_filter.mp he).2, ite_eq_right hv, incoming]
    have conservation := (N.balanced_iff h).mp hb v
    rw [net_eq] at conservation
    have hvv : (∑ e ∈ N.outs v, h e vol) = total v := by
      simpa only [sum_apply] using congrFun (sub_eq_zero.mp conservation) vol
    rw [eq, hvv]
    by_cases hzero : total v = 0
    · have signed : ∑ j, incoming j = 0 := by
        rw [← volume]
        unfold incoming
        rw [map_sum, sum_apply]
        exact (sum_congr rfl fun i _ => congrFun (spec i).2.1 vol).trans hzero
      have pos (j) : 0 ≤ incoming j := by
        unfold incoming
        rw [sum_apply]
        exact sum_nonneg fun i _ => (spec i).2.2 j
      have hi : incoming = 0 := funext fun j =>
        (sum_eq_zero_iff_of_nonneg (fun i _ => pos i)).mp signed j (mem_univ j)
      change _ = incoming
      rw [hi, smul_zero]
    · rw [div_self hzero, one_smul]
  · intro e he
    exact (spec e).1.trans (ite_eq_left he)
  · intro e
    refine ⟨(spec e).2.1, fun j => ⟨(spec e).2.2 j, ?_⟩⟩
    rw [← (spec e).2.1, volume]
    exact single_le_sum (fun i _ => (spec e).2.2 i) (mem_univ j)

end Network

end Minlp.Provenance
