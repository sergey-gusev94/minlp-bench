module

public import Minlp.ReciprocalResource

@[expose] public section

/-!
# Computing and checking the least priced selector

Each evaluation of a reciprocal cost plus the price times the quantity uses
one division, one multiplication and one addition. Count these operations
and comparisons of field values. Selector lists are already in index order.
-/

namespace Minlp.ReciprocalResource

variable {I F : Type*} [LinearOrder F]

/-- Keep the earlier index on a tie and cache the winning value. -/
def scan (cost : I → F) (i : I) : List I → (I × F) × ℕ
  | [] => ((i, cost i), 3)
  | j :: js =>
    let best := scan cost j js
    let v := cost i
    (if v ≤ best.1.2 then (i, v) else best.1, best.2 + 4)

/-- Recompute every price and compare it with the proposed bound. -/
def recheck (cost : I → F) (v : F) : List I → Bool × ℕ
  | [] => (true, 0)
  | i :: is =>
    let rest := recheck cost v is
    (decide (v ≤ cost i) && rest.1, rest.2 + 4)

theorem recheck_spec (cost : I → F) (v : F) (is : List I) :
    ((recheck cost v is).1 = true ↔ ∀ i ∈ is, v ≤ cost i) ∧
      (recheck cost v is).2 = 4 * is.length := by
  induction is with
  | nil => simp [recheck]
  | cons i is ih => simp [recheck, ih.1, ih.2, Nat.mul_add]

theorem scan_spec [LinearOrder I] (cost : I → F) (i : I) (is : List I)
    (sorted : (i :: is).Pairwise (· < ·)) :
    ∃ j ∈ i :: is, scan cost i is = ((j, cost j), 4 * is.length + 3) ∧
      ∀ k ∈ i :: is, cost j ≤ cost k ∧ (cost j = cost k → j ≤ k) := by
  induction is generalizing i with
  | nil => exact ⟨i, by simp, rfl, by simp⟩
  | cons k ks ih =>
    obtain ⟨hi, ht⟩ := List.pairwise_cons.mp sorted
    obtain ⟨j, hj, he, hm⟩ := ih k ht
    rw [scan, he]
    by_cases h : cost i ≤ cost j
    · refine ⟨i, by simp, by simp [h, Nat.mul_add, Nat.add_assoc], ?_⟩
      refine List.forall_mem_cons.mpr ⟨by simp, fun l hl => ?_⟩
      exact ⟨h.trans (hm l hl).1, fun _ => (hi l hl).le⟩
    · refine ⟨j, List.mem_cons_of_mem _ hj, by simp [h, Nat.mul_add, Nat.add_assoc], ?_⟩
      exact List.forall_mem_cons.mpr ⟨⟨(lt_of_not_ge h).le,
        fun eq => (h eq.ge).elim⟩, hm⟩

namespace Model

variable {R : Type*} {K : R → Type*} [Fintype R] [∀ r, Fintype (K r)]
  [∀ r, LinearOrder (K r)] [Field F]

/-- Across all groups the two passes use eight operations per selector
less one comparison per group. This count excludes reading the model and
checking the complete point. -/
theorem pricing_passes (P : Model F R K) (p : F) (hp : 0 ≤ p)
    (first : ∀ r, K r) (rest : ∀ r, List (K r))
    (order : ∀ r, (first r :: rest r).Pairwise (· < ·))
    (all : ∀ r k, k ∈ first r :: rest r) :
    let best := fun r => scan (P.priced p r) (first r) (rest r)
    let check := fun r => recheck (P.priced p r) (best r).1.2 (first r :: rest r)
    P.Checked p (fun r => (best r).1.2) ∧
    (∀ r, (check r).1 = true ∧ (best r).1.2 = P.priced p r (best r).1.1 ∧
      ∀ k, (best r).1.2 = P.priced p r k → (best r).1.1 ≤ k) ∧
    (∑ r, ((best r).2 + (check r).2)) + Fintype.card R =
      8 * ∑ r, Fintype.card (K r) := by
  intro best check
  have spec (r) := scan_spec (P.priced p r) (first r) (rest r) (order r)
  have correct (r) (k : K r) : (best r).1.2 ≤ P.priced p r k := by
    obtain ⟨j, _, he, hm⟩ := spec r
    unfold best
    rw [he]
    exact (hm k (all r k)).1
  refine ⟨⟨hp, correct⟩, ?_, ?_⟩
  · intro r
    refine ⟨(recheck_spec ..).1.mpr (fun k _ => correct r k), ?_⟩
    obtain ⟨j, _, he, hm⟩ := spec r
    unfold best
    rw [he]
    exact ⟨rfl, fun k => (hm k (all r k)).2⟩
  · have card : Fintype.card R = ∑ _r : R, 1 := by simp
    rw [card, ← Finset.sum_add_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl fun r _ => ?_
    have distinct : (first r :: rest r).Nodup :=
      (order r).imp ne_of_lt
    have full : (first r :: rest r).toFinset = Finset.univ := by
      ext k
      simp only [List.mem_toFinset, all r k, Finset.mem_univ]
    have size := List.toFinset_card_of_nodup distinct
    rw [full, Finset.card_univ, List.length_cons] at size
    obtain ⟨j, _, he, _⟩ := spec r
    unfold check best
    rw [(recheck_spec ..).2, he, size, List.length_cons]
    simp only
    omega

end Model
end Minlp.ReciprocalResource
