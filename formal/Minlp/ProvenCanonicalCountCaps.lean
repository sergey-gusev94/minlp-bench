module

public import Minlp.CountCaps
public import Mathlib.Analysis.SpecialFunctions.Pow.Continuity

@[expose] public section

/-!
# Attainment and computation of parallel-unit caps

For the model in `report/theory/canonical-count-caps/method.tex`, the physical
constraints cut a compact set out of the boxes. The investment cost attains
its minimum on any feasible node. Cap preservation itself only needs strict
increase of the cost in the counts at fixed physical variables.
-/

noncomputable section
namespace Minlp.CountCaps

open Set

variable {I J Y : Type*}

/-- The three coordinates are cycle times, batch sizes and volumes. -/
abbrev Settings (I J : Type*) := (I → ℝ) × (I → ℝ) × (J → ℝ)

/-- The production horizon is closed on the box because batch sizes
are bounded away from zero. Volume rows may be absent. -/
theorem compact_batch [Fintype I] (lo hi : Settings I J)
    (hb : ∀ i, 0 < lo.2.1 i) (Q : I → ℝ) (H : ℝ)
    (E : Set (I × J)) (s : I → J → ℝ) :
    IsCompact ((Icc lo hi ∩ {y | (∑ i, Q i * y.1 i / y.2.1 i) ≤ H}) ∩
      {y | ∀ i j, (i,j) ∈ E → s i j * y.2.1 i ≤ y.2.2 j}) := by
  have hc : ContinuousOn (fun y : Settings I J => ∑ i, Q i * y.1 i / y.2.1 i)
      (Icc lo hi) := by
    apply continuousOn_finsetSum
    intro i _
    exact ContinuousOn.div (by fun_prop) (by fun_prop)
      (fun y hy => ((hb i).trans_le (hy.1.2.1 i)).ne')
  refine (isCompact_Icc.of_isClosed_subset
    (hc.preimage_isClosed_of_isClosed isClosed_Icc (isClosed_Iic (a := H)))
    inter_subset_left).inter_right ?_
  simp only [ofPred_forall]
  exact isClosed_iInter fun i => isClosed_iInter fun j => isClosed_iInter fun _ =>
    isClosed_le (by fun_prop) (by fun_prop)

namespace Node

variable (N : Node I J Y) (P : Processing I J) (D : Domains J)

/-- A finite union over the allowed count vectors suffices even when the
count restrictions are arbitrary. -/
theorem exists_optimal [Fintype J] [TopologicalSpace Y]
    (hp : IsCompact {y | N.physical y}) (ht : Continuous N.time) (hv : Continuous N.volume)
    (hne : ∃ d y, N.Feasible P D d y) : ∃ d y, N.Optimal P D d y := by
  let A := {d | D.Valid d ∧ d ∈ N.allowed}
  have ha : A.Finite := (Set.Finite.pi' D.finite).subset fun _ h => h.1
  let F := {x : (J → ℝ) × Y | N.Feasible P D x.1 x.2}
  have hk : IsCompact F := by
    have eq : F = ⋃ d ∈ A, ({d} ×ˢ ({y | N.physical y} ∩ N.time ⁻¹' Ici (P.profile d))) := by
      ext ⟨d,y⟩
      simp [F, A, Feasible, and_assoc, and_left_comm, and_comm]
    rw [eq]
    exact ha.isCompact_biUnion fun d _ =>
      isCompact_singleton.prod (hp.inter_right (isClosed_Ici.preimage ht))
  have hc : ContinuousOn (fun x : (J → ℝ) × Y => N.cost x.2 x.1) F := by
    unfold cost
    apply continuousOn_finsetSum
    intro j _
    apply ContinuousOn.mul (by fun_prop)
    exact ((continuous_apply j).comp (hv.comp continuous_snd)).continuousOn.rpow_const
      (fun x hx => Or.inl (N.volume_pos x.2 hx.2.2.1 j).ne')
  obtain ⟨d,y,hy⟩ := hne
  obtain ⟨⟨e,z⟩,hz,hm⟩ := hk.exists_isMinOn ⟨(d,y),hy⟩ hc
  exact ⟨e,z,hz,fun a b hab => hm (a := (a,b)) hab⟩

/-- Strict increase on the actual count domains suffices for any objective.
There is no continuity requirement for this preservation result. -/
theorem optimal_iff_strictMonoOn [Finite I] [Nonempty I] [Fintype J] [Nonempty J]
    (hk : N.Downward D) (g : Y → (J → ℝ) → ℝ)
    (hg : ∀ y, N.physical y → StrictMonoOn (g y) {d | D.Valid d})
    (d : J → ℝ) (y : Y) :
    (N.Feasible P D d y ∧ ∀ e z, N.Feasible P D e z → g y d ≤ g z e) ↔
      N.Feasible P (P.reduced D) d y ∧
        ∀ e z, N.Feasible P (P.reduced D) e z → g y d ≤ g z e := by
  constructor
  · rintro ⟨hd,hm⟩
    refine ⟨?_, fun e z h => hm e z (N.of_reduced P D h)⟩
    have h := N.replacement P D hk hd
    have eq : P.canonical D d = d := by
      by_contra hne
      exact (hg y hd.2.2.1 (P.valid_canonical D hd.1) hd.1
        (lt_of_le_of_ne (P.canonical_le D hd.1) hne)).not_ge (hm _ _ (N.of_reduced P D h))
    rwa [eq] at h
  · rintro ⟨hd,hm⟩
    refine ⟨N.of_reduced P D hd, fun e z h => ?_⟩
    exact (hm _ _ (N.replacement P D hk h)).trans ((hg z h.2.2.1).monotoneOn
      (P.valid_canonical D h.1) h.1 (P.canonical_le D h.1))

end Node

namespace Processing

/-- Each incidence contributes one value to a running maximum at its key. -/
def scan {E K : Type*} [DecidableEq K] (key : E → K) (value : E → ℝ)
    (init : K → ℝ) (rows : List E) : K → ℝ :=
  rows.foldl (fun v e => Function.update v (key e) (max (v (key e)) (value e))) init

private theorem scan_le {E K : Type*} [DecidableEq K] (key : E → K) (value : E → ℝ)
    (init : K → ℝ) (rows : List E) (u : K → ℝ) :
    scan key value init rows ≤ u ↔ init ≤ u ∧ ∀ e ∈ rows, value e ≤ u (key e) := by
  induction rows generalizing init with
  | nil => simp [scan]
  | cons e rows ih =>
    change scan key value (Function.update init (key e) (max (init (key e)) (value e))) rows ≤ u ↔ _
    rw [ih, update_le_iff, max_le_iff, List.forall_mem_cons]
    constructor
    · rintro ⟨⟨⟨ha,hb⟩,hc⟩,hd⟩
      refine ⟨fun i => ?_,hb,hd⟩
      by_cases hi : i = key e
      · exact hi.symm ▸ ha
      · exact hc i hi
    · rintro ⟨ha,hb,hc⟩
      exact ⟨⟨⟨ha _, hb⟩, fun i _ => ha i⟩,hc⟩

variable (P : Processing I J) (D : Domains J) [Finite I] [Nonempty I] [Finite J] [Nonempty J]

/-- Two traversals of the processing incidences produce the exact profile
and thresholds. The list may omit every zero coefficient. -/
theorem two_scans [DecidableEq I] [DecidableEq J] (rows : List (I × J))
    (covers : ∀ i j, P.time i j ≠ 0 → (i,j) ∈ rows) :
    let t := scan Prod.fst (fun e => P.time e.1 e.2 / D.upper e.2) P.floor rows
    let r := scan Prod.snd (fun e => P.time e.1 e.2 / t e.1) (fun _ => 0) rows
    t = P.profile D.upper ∧ r = P.threshold (P.profile D.upper) := by
  intro t r
  have ht : t = P.profile D.upper := by
    apply le_antisymm
    · refine (scan_le _ _ _ _ _).mpr ⟨fun _ => le_max_left _ _, fun e _ => ?_⟩
      exact le_max_of_le_right (le_ciSup (finite_range fun j => P.time e.1 j / D.upper j).bddAbove e.2)
    · have h := (scan_le _ _ _ _ t).mp (le_refl t)
      intro i
      refine max_le (h.1 i) (ciSup_le fun j => ?_)
      by_cases hz : P.time i j = 0
      · rw [hz, zero_div]
        exact (P.positive i).le.trans (h.1 i)
      · exact h.2 (i,j) (covers i j hz)
  refine ⟨ht, ?_⟩
  rw [← ht]
  apply le_antisymm
  · refine (scan_le _ _ _ _ _).mpr ⟨fun j => ?_, fun e _ => ?_⟩
    · obtain ⟨i⟩ := ‹Nonempty I›
      have hi : 0 < t i := ht.symm ▸ (P.positive i).trans_le (le_max_left _ _)
      exact le_ciSup_of_le (finite_range _).bddAbove i
        (div_nonneg (P.nonneg i j) hi.le)
    · exact le_ciSup (finite_range fun i => P.time i e.2 / t i).bddAbove e.1
  · have h := (scan_le _ _ _ _ r).mp (le_refl r)
    intro j
    apply ciSup_le
    intro i
    by_cases hz : P.time i j = 0
    · rw [hz, zero_div]
      exact h.1 j
    · exact h.2 (i,j) (covers i j hz)

/-- A nonnegative fraction whose numerator and positive denominator
each fit in at most `b` bits. Reduction to lowest terms is unnecessary. -/
def Fits (b : ℕ) (x : ℝ) : Prop :=
  ∃ n d : ℕ, n < 2 ^ b ∧ d < 2 ^ b ∧ 0 < d ∧ x = (n : ℝ) / d

theorem Fits.div {b c : ℕ} {x y : ℝ} (hx : Fits b x) (hy : Fits c y) (pos : 0 < y) :
    Fits (b + c) (x / y) := by
  obtain ⟨m,d,hm,hd,hpd,rfl⟩ := hx
  obtain ⟨n,e,hn,he,_,rfl⟩ := hy
  have hp : 0 < n := Nat.pos_of_ne_zero (by intro h; simp [h] at pos)
  refine ⟨m * e, d * n, ?_, ?_, Nat.mul_pos hpd hp, ?_⟩
  · rw [pow_add]
    exact Nat.mul_lt_mul_of_lt_of_lt hm he
  · rw [pow_add]
    exact Nat.mul_lt_mul_of_lt_of_lt hd hn
  · rw [div_div_div_eq, Nat.cast_mul, Nat.cast_mul]

private theorem Fits.sup {K : Type*} [Finite K] [Nonempty K] {b : ℕ} {f : K → ℝ}
    (hf : ∀ i, Fits b (f i)) : Fits b (⨆ i, f i) := by
  obtain ⟨i,hi⟩ := exists_eq_ciSup_of_finite (f := f)
  exact hi ▸ hf i

/-- If the input fractions use at most `b` bits per component, the ratios
in the two scans need at most `2b` and `3b` bits per component, respectively.
The final cap is itself an input level. -/
theorem fraction_sizes (b : ℕ) (hf : ∀ i, Fits b (P.floor i))
    (hp : ∀ i j, Fits b (P.time i j)) (hd : ∀ j q, q ∈ D.levels j → Fits b q) :
    (∀ i, Fits (2 * b) (P.profile D.upper i)) ∧
    (∀ j, Fits (3 * b) (P.threshold (P.profile D.upper) j)) ∧
    ∀ j, Fits b (P.caps D j) := by
  have ht (i : I) : Fits (2 * b) (P.profile D.upper i) := by
    unfold profile
    rw [two_mul]
    rcases le_total (P.floor i) (⨆ j, P.time i j / D.upper j) with h | h
    · rw [max_eq_right h]
      exact Fits.sup fun j => (hp i j).div (hd j _ (D.valid_upper j))
        (D.pos j _ (D.valid_upper j))
    · rw [max_eq_left h]
      obtain ⟨n,d,hn,hd',hpd,eq⟩ := hf i
      have le : 2 ^ b ≤ (2 : ℕ) ^ (b + b) :=
        Nat.pow_le_pow_right (by decide) (Nat.le_add_right _ _)
      exact ⟨n,d,hn.trans_le le,hd'.trans_le le,hpd,eq⟩
  refine ⟨ht,fun j => ?_,fun j => hd j _ (P.valid_canonical D D.valid_upper j)⟩
  rw [show 3 * b = b + 2 * b by omega]
  exact Fits.sup fun i => (hp i j).div (ht i) ((P.positive i).trans_le (le_max_left _ _))

end Processing
end Minlp.CountCaps
