module

public import Minlp.LinkingRootsDegree

@[expose] public section

/-!
# Degree of the actual trial scalar

The constant-objective branch uses the midpoint of two algebraic
endpoints. It lies in their joint field, so there is no need to replace
the sampled point before reconstructing the original coordinates.
-/

namespace Minlp.LinkingOracle
open LinkingRoots Polynomial IntermediateField

theorem trial_degree (p : Piece) {k : ℕ} (rat : RationalPiece p)
    (hp : p.P.natDegree ≤ k+2) (hq : p.Q.natDegree ≤ k+1)
    (hl : Degree (k+1) p.l) (hu : Degree (k+1) p.u)
    {integer : Bool} {t : ℝ × ℝ} (ht : t ∈ p.trials integer) :
    Degree ((2*k+2)+(k+1)^2) t.1 := by
  cases integer
  · simp only [Piece.trials, Bool.false_eq_true, ite_false] at ht
    obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp ht
    by_cases hz : p.stationary = 0
    · simp only [Piece.realCandidates, hz, ite_true, Finset.mem_filter,
        Finset.mem_singleton] at hx
      obtain ⟨rfl, _⟩ := hx
      have h2 : (2 : ℝ) ∈ ℚ⟮p.l, p.u⟯ := by simp
      have h := hl.joint hu (div_mem (add_mem (mem_adjoin_pair_left ℚ p.l p.u)
        (mem_adjoin_pair_right ℚ p.l p.u)) h2)
      rw [← sq] at h
      exact ⟨h.1, h.2.trans (Nat.le_add_left _ _)⟩
    · simp only [Piece.realCandidates, hz, ite_false] at hx
      have hr := Multiset.mem_toFinset.mp (Finset.mem_filter.mp hx).1
      exact rat.stationary.root hz ((mem_roots hz).mp hr)
        ((p.degree_bound hp hq).trans (Nat.le_add_right _ _))
  · obtain ⟨n, r, rfl⟩ := rat.integer_trial ht
    simpa using Degree.rat (n : ℚ) (d := (2*k+2)+(k+1)^2) (by omega)

end Minlp.LinkingOracle
