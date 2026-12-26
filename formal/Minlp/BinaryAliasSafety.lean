module

public import Minlp.BinaryAliases

@[expose] public section

/-!
# Binary elimination length and margins

The scan and global-margin arguments in `report/topics/binary-aliases/`.
All objective, error and gap quantities are expressed in the same scaled
units. The native evaluation error and model-specific movement bounds
are inputs to the final transfer theorem.
-/

namespace Minlp.BinaryAliases
open Finset BooleanDP
open scoped Classical

variable {V : Type*} [Fintype V] {m : Qubo V} {r : Rule V} {rs : List (Rule V)}
  {x : Bits V}

/-! ## Each step permanently removes a variable -/

/-- A bit is free if the objective is independent of its value. -/
def Free (m : Qubo V) (i : V) : Prop :=
  ∀ (x : Bits V) (b : Bool), m.objective (Function.update x i b) = m.objective x

omit [Fintype V] in
private theorem target_same {i : V} (h : r.parent ≠ some i) (x : Bits V) (b : Bool) :
    r.target (Function.update x i b) = r.target x := by
  unfold Rule.target
  cases e : r.parent with
  | none => rfl
  | some j =>
    have ne : j ≠ i := fun eq => h (by rw [e, eq])
    simp [ne]

private theorem distinct (t : Strict m r) : r.parent ≠ some r.index := by
  cases t with
  | field => simp
  | bond _ _ ne => simpa using ne

/-- A strict relation cannot mention any free bit. Otherwise changing
only that bit in an optimizer would break the forced relation. -/
theorem Strict.avoids (t : Strict m r) {i : V} (free : Free m i) :
    r.index ≠ i ∧ r.parent ≠ some i := by
  obtain ⟨y, _, opt⟩ := attain ∅ m.objective (fun _ => false)
  have best : Best m y := fun z => opt z (by simp [Agree])
  have other : Best m (Function.update y i (!(y i))) := by
    intro z
    rw [free]
    exact best z
  have h := t.forced best
  have g := t.forced other
  unfold Rule.holds at h g
  constructor
  · intro e
    subst i
    rw [Function.update_self, target_same (distinct t), ← h] at g
    exact Bool.not_ne_self _ g
  · intro e
    have ne : r.index ≠ i := fun eq => distinct t (eq.symm ▸ e)
    rw [Function.update_of_ne ne] at g
    simp only [Rule.target, e, Function.update_self] at h g
    have eq := g.symm.trans h
    cases u : r.flip <;> cases v : y i <;> simp [u, v] at eq

theorem Strict.removes (t : Strict m r) : Free (substitute m r) r.index := by
  intro y b
  rw [substitution, substitution]
  simp [Rule.lift, target_same (distinct t)]

theorem Strict.preserves (t : Strict m r) {i : V} (free : Free m i) :
    Free (substitute m r) i := by
  intro y b
  obtain ⟨ne, parent⟩ := t.avoids free
  rw [substitution, substitution, Rule.lift, Rule.lift, target_same parent,
    Function.update_comm ne.symm, free]

theorem Chain.avoids (c : Chain m rs) {i : V} (free : Free m i) :
    i ∉ rs.map Rule.index := by
  induction c with
  | nil => simp
  | cons test _ ih =>
    simp [Ne.symm (test.avoids free).1, ih (test.preserves free)]

theorem Chain.distinct_indices (c : Chain m rs) : (rs.map Rule.index).Nodup := by
  induction c with
  | nil => simp
  | cons test next ih =>
    exact List.nodup_cons.mpr ⟨next.avoids test.removes, ih⟩

theorem Chain.length_le (c : Chain m rs) : rs.length ≤ Fintype.card V := by
  simpa [List.toFinset_card_of_nodup c.distinct_indices] using
    card_le_univ (rs.map Rule.index).toFinset

/-! ## Strict improvement despite a comparison margin -/

noncomputable def gap (m : Qubo V) (r : Rule V) : ℤ :=
  match r.parent with
  | none => |m.field r.index| - ∑ k ∈ univ.erase r.index, |m.coupling r.index k|
  | some j => |m.coupling r.index j| - |m.field r.index| -
      ∑ k ∈ (univ.erase r.index).erase j, |m.coupling r.index k|

omit [Fintype V] in
private theorem rest_bound (m : Qubo V) (i : V) (x : Bits V) (S : Finset V) :
    -(∑ k ∈ S, |m.coupling i k|) ≤
      spin (x i) * (∑ k ∈ S, m.coupling i k * spin (x k)) := by
  rw [mul_sum, ← sum_neg_distrib]
  refine sum_le_sum fun k _ => ?_
  cases x i <;> cases x k <;> simp [spin, abs_eq_max_neg] <;> omega

private theorem margin (t : Strict m r) (bad : ¬r.holds x) :
    gap m r ≤ spin (x r.index) * m.localField r.index x := by
  cases t with
  | field i _ =>
    have eq : spin (x i) * m.field i = |m.field i| := by
      by_cases h : m.field i < 0
      · cases e : x i <;> simp [Rule.holds, Rule.target, e, h, spin, abs_of_neg h] at *
      · cases e : x i <;>
          simp [Rule.holds, Rule.target, e, h, spin, abs_of_nonneg (le_of_not_gt h)] at *
    simp only [gap]
    rw [SpinReduction.Model.localField, mul_add, eq]
    exact sub_le_iff_le_add.mpr (by have := rest_bound m i x (univ.erase i); omega)
  | bond i j ne _ =>
    have eq : spin (x i) * (m.coupling i j * spin (x j)) = |m.coupling i j| := by
      by_cases h : 0 < m.coupling i j
      · cases e : x i <;> cases d : x j <;>
          simp [Rule.holds, Rule.target, e, d, h, spin, abs_of_pos h] at *
      · cases e : x i <;> cases d : x j <;>
          simp [Rule.holds, Rule.target, e, d, h, spin, abs_of_nonpos (le_of_not_gt h)] at *
    have field : -|m.field i| ≤ spin (x i) * m.field i := by
      cases x i <;> simp [spin, abs_eq_max_neg]
      omega
    have hj : j ∈ univ.erase i := mem_erase.mpr ⟨ne, mem_univ _⟩
    simp only [gap]
    rw [SpinReduction.Model.localField, ← sum_erase_add _ _ hj, mul_add, mul_add, eq]
    have := rest_bound m i x ((univ.erase i).erase j)
    omega

/-- A failed relation gives an objective improvement of at least half
the strict gap. The factor two accounts for the spin expansion of 4F. -/
theorem Strict.improvement (t : Strict m r) (bad : ¬r.holds x) :
    gap m r ≤ 2 * (m.objective x - (substitute m r).objective x) := by
  have opposite : spin (r.target x) = -spin (x r.index) := by
    unfold Rule.holds at bad
    cases u : r.target x <;> cases v : x r.index <;> simp [u, v, spin] at *
  have diff : 4 * (m.objective x - (substitute m r).objective x) =
      2 * (spin (x r.index) * m.localField r.index x) := by
    rw [mul_sub, m.expansion, m.isolate x r.index, isolate_lift, opposite]
    ring
  have := margin t bad
  omega

/-- The dominance test must beat twice the required objective movement
because the spin objective is 4F and a spin flip contributes a factor two. -/
def Clears (δ : ℤ) (m : Qubo V) : List (Rule V) → Prop
  | [] => True
  | r :: rs => 2 * δ < gap m r ∧ Clears δ (substitute m r) rs

/-- A rounded point that breaks even a late relation loses more than the
required margin against every original minimizer. -/
theorem Chain.loss {δ : ℤ} (c : Chain m rs) (clear : Clears δ m rs)
    (bad : ¬ keeps rs x) {z : Bits V} (best : Best m z) :
    m.objective z + δ < m.objective x := by
  induction c with
  | nil => simp [keeps] at bad
  | @cons m r rs test next ih =>
    rw [Clears] at clear
    by_cases held : r.holds x
    · have forced := test.forced best
      have reduced : Best (substitute m r) z := by
        intro y
        rw [substitution, substitution, Rule.lift_eq forced]
        exact best _
      have later : ¬ keeps rs x := by
        intro keeps_tail
        apply bad
        intro a ha
        rcases List.mem_cons.mp ha with rfl | ha
        · exact held
        · exact keeps_tail _ ha
      have step := ih clear.2 later reduced
      rwa [substitution, substitution, Rule.lift_eq held, Rule.lift_eq forced] at step
    · have step := test.improvement held
      rw [substitution] at step
      have := best (r.lift x)
      omega

/-- Transfer a private lower bound to an accepted point in the global
margin regime. Here `x` is the rounding, `D` bounds movement, `2E` bounds
evaluation error, and `T` is the tighter movement bound on retained points. -/
theorem Chain.transfer (c : Chain m rs) {D E T B EQ native : ℤ}
    (hd : 0 ≤ D) (he : 0 ≤ E) (ht : 0 ≤ T)
    (clear : Clears (2 * (D + E)) m rs)
    (lower : ∀ y, keeps rs y → B - EQ ≤ (quotient m rs).objective y)
    (global : m.objective x ≤ native + D + 2 * E)
    (refined : keeps rs x → m.objective x ≤ native + T + 2 * E) :
    B - EQ - min (2 * (D + E)) (T + 2 * E) ≤ native := by
  by_cases kept : keeps rs x
  · have bound := lower x kept
    rw [quotient_eq m kept] at bound
    have := refined kept
    omega
  · obtain ⟨z, _, opt⟩ := attain ∅ m.objective x
    have best : Best m z := fun y => opt y (by simp [Agree])
    have hz := (chain c best).1
    have bound := lower z hz
    rw [quotient_eq m hz] at bound
    have := c.loss clear kept best
    omega

end Minlp.BinaryAliases
