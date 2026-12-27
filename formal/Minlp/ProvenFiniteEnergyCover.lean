module

public import Minlp.EnergyCoverChords

@[expose] public section

/-!
# One elimination order for all chord assignments

A leaf order depends only on the tree columns. Count the two possible bit
tests, the residual updates on the nonzero entries, and the final row
tests. An early rejection avoids the charges for all remaining steps.
-/

noncomputable section
namespace Minlp.EnergyCover.Chords
open Finset
open scoped Classical

variable {V E : Type*} [DecidableEq E] {A : V → E → ℝ} {T : Finset E}

/-- Each entry specifies a tree edge and the row used to determine it. -/
inductive Schedule (A : V → E → ℝ) : Finset E → List (E × V) → Prop
  | done : Schedule A ∅ []
  | step {S : Finset E} {e : E} {v : V} {tail : List (E × V)} :
      Leaf A S e v → Schedule A (S.erase e) tail → Schedule A S ((e,v) :: tail)

theorem schedule (forest : Forest A T) : ∃ order, Schedule A T order := by
  induction T using Finset.strongInductionOn with
  | _ S ih =>
    rcases S.eq_empty_or_nonempty with rfl | ne
    · exact ⟨_, .done⟩
    obtain ⟨e,v,leaf⟩ := forest S Subset.rfl ne
    obtain ⟨tail,rest⟩ := ih (S.erase e) (erase_ssubset leaf.1)
      (fun R sub => forest R (sub.trans (erase_subset e _)))
    exact ⟨_, .step leaf rest⟩

variable [Fintype V]

def incident (A : V → E → ℝ) (e : E) := univ.filter (fun v => A v e ≠ 0)

def subtractEdge (A : V → E → ℝ) (e : E) (a : Bool) (b : V → ℝ) (v : V) :=
  if v ∈ incident A e then b v - A v e * bit a else b v

omit [DecidableEq E] in
theorem subtractEdge_eq (A : V → E → ℝ) (e : E) (a : Bool) (b : V → ℝ) :
    subtractEdge A e a b = fun v => b v - A v e * bit a := by
  funext v
  by_cases h : A v e = 0 <;> simp [subtractEdge, incident, h]

/-- Count a test of each bit at a visited leaf. A nonzero entry costs
one residual update. The last pass tests every remaining residual. -/
def run (A : V → E → ℝ) :
    List (E × V) → (V → ℝ) → (E → Bool) → Option (E → Bool) × ℕ
  | [], b, z => (if ∀ v, b v = 0 then some z else none, Fintype.card V)
  | (e,v) :: tail, b, z =>
    if h : ∃ a, A v e * bit a = b v then
      let r := run A tail (subtractEdge A e h.choose b) (Function.update z e h.choose)
      (r.1, 2 + (incident A e).card + r.2)
    else (none, 2)

theorem Schedule.run_spec {order : List (E × V)} (plan : Schedule A T order)
    (sparse : ∀ e, (incident A e).card ≤ 2) (b : V → ℝ) (z : E → Bool) :
    Trace A T b z (run A order b z).1 ∧
      (run A order b z).2 ≤ Fintype.card V + 4 * T.card := by
  induction plan generalizing b z with
  | done =>
    rw [run]
    split
    · exact ⟨.finish (by assumption), by simp⟩
    next h => exact ⟨.fail (not_forall.mp h), by simp⟩
  | @step S e v tail leaf _ ih =>
    rw [run]
    split
    next h =>
      obtain ⟨ht,hn⟩ := ih (subtractEdge A e h.choose b) (Function.update z e h.choose)
      refine ⟨.step leaf h.choose_spec (by rw [subtractEdge_eq] at ht ⊢; exact ht), ?_⟩
      dsimp only
      have := sparse e
      rw [card_erase_of_mem leaf.1] at hn
      have := card_pos.mpr (show S.Nonempty from ⟨e,leaf.1⟩)
      omega
    next h =>
      refine ⟨.reject leaf (not_exists.mp h), ?_⟩
      dsimp only
      have := card_pos.mpr (show S.Nonempty from ⟨e,leaf.1⟩)
      omega

/-- Load the initial bits by visiting the incident rows of one chord at a time. -/
def subtractChords (A : V → E → ℝ) (edges : List E) (b : V → ℝ) (z : E → Bool) :=
  edges.foldl (fun r e => subtractEdge A e (z e) r) b

theorem subtractChords_eq (A : V → E → ℝ) (edges : List E) (nd : edges.Nodup)
    (b : V → ℝ) (z : E → Bool) :
    subtractChords A edges b z = fun v => b v - load A edges.toFinset z v := by
  induction edges generalizing b with
  | nil => simp [subtractChords, load]
  | cons e edges ih =>
    obtain ⟨ne,tail⟩ := List.nodup_cons.mp nd
    change subtractChords A edges (subtractEdge A e (z e) b) z = _
    rw [ih tail, subtractEdge_eq]
    funext v
    simp [load, ne, sub_add_eq_sub_sub]

variable [Fintype E]

/-- Charge the initial chord loads by their nonzero entries. -/
def trial (A : V → E → ℝ) (T : Finset E) (order : List (E × V))
    (b : V → ℝ) (u : ↥(Tᶜ) → Bool) :=
  let r := run A order (subtractChords A (Tᶜ).toList b (seed u)) (seed u)
  (r.1, (∑ e ∈ Tᶜ, (incident A e).card) + r.2)

/-- All the assignments can share one schedule. The bound counts sparse
updates and comparisons, independently of the costs of screening other
rows and evaluating an objective on the surviving full assignments. -/
theorem enumeration_work (forest : Forest A T) (sparse : ∀ e, (incident A e).card ≤ 2)
    (b : V → ℝ) :
    ∃ order, Schedule A T order ∧
      (∀ u, (trial A T order b u).1 = extend forest b u) ∧
      (∑ u, (trial A T order b u).2) ≤
        2 ^ (Tᶜ).card * (Fintype.card V + 4 * Fintype.card E) := by
  obtain ⟨order,plan⟩ := schedule forest
  have init (u : ↥(Tᶜ) → Bool) : subtractChords A (Tᶜ).toList b (seed u) =
      fun v => b v - load A Tᶜ (seed u) v := by
    rw [subtractChords_eq _ _ (nodup_toList _), toList_toFinset]
  simp only [trial,init]
  have spec (u : ↥(Tᶜ) → Bool) :=
    plan.run_spec sparse (fun v => b v - load A Tᶜ (seed u) v) (seed u)
  refine ⟨order,plan,fun u => ?_,?_⟩
  · have h := (spec u).1
    have g := (total forest (fun v => b v - load A Tᶜ (seed u) v) (seed u)).choose_spec
    apply Option.ext
    intro x
    exact (h.correct x).trans (g.correct x).symm
  · rw [← trials T, ← card_univ, ← smul_eq_mul, ← sum_const]
    refine sum_le_sum fun u _ => ?_
    have h := (spec u).2
    have hc := card_add_card_compl T
    have hc' : (∑ e ∈ Tᶜ, (incident A e).card) ≤ (Tᶜ).card * 2 := by
      simpa using sum_le_sum (s := Tᶜ) (fun e _ => sparse e)
    omega

end Minlp.EnergyCover.Chords
