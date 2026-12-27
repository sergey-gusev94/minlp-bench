module

public import Minlp.BandCuts
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.LinearAlgebra.Matrix.Notation
public import Mathlib.Tactic.FinCases
public import Mathlib.Tactic.NormNum

@[expose] public section

/-!
# A band cut separates the Shor and McCormick relaxation

The witness in `report/topics/book-star-cuts/details.tex` is a strictly positive
definite moment matrix. Every McCormick slack is at least 1/400000. Its four
leaves occupy columns 2 to 5 after the constant and the center.
-/

namespace Minlp.BandSeparation

open Matrix BandForms BandCuts

def N : Matrix (Fin 6) (Fin 6) ℤ :=
  !![10000000000, 5898069406, 779780943, 2108359793, 683629389, 654879006;
     5898069406, 4354913824, 59975931, 537977862, 613836624, 654853996;
     779780943, 59975931, 329948035, 537968333, 25000, 59975930;
     2108359793, 537977862, 537968333, 1043312856, 25000, 25000;
     683629389, 613836624, 25000, 25000, 118602003, 174445403;
     654879006, 654853996, 59975930, 25000, 174445403, 325026215]

/-- The rational witness viewed over the reals. -/
noncomputable def witness : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of fun i j => (N i j : ℝ) / 10000000000

private theorem coefficient_checks :
    N 0 0 = 10000000000 ∧ (∀ i j : Fin 6, N i j = N j i) ∧
    ∀ i j : Fin 5, let a := i.succ; let b := j.succ
      25000 ≤ N a b ∧ N a b + 25000 ≤ N 0 a ∧ N a b + 25000 ≤ N 0 b ∧
      N 0 a + N 0 b + 25000 ≤ N 0 0 + N a b := by
  dsimp only
  refine ⟨by rfl, ?_, ?_⟩
  · intro i j
    fin_cases i <;> fin_cases j <;> rfl
  · decide +kernel

def McCormick (M : Matrix (Fin 6) (Fin 6) ℝ) (ε : ℝ) :=
  ∀ i j : Fin 5, let a := i.succ; let b := j.succ
    ε ≤ M a b ∧ M a b + ε ≤ M 0 a ∧ M a b + ε ≤ M 0 b ∧
    M 0 a + M 0 b + ε ≤ 1 + M a b

theorem slacks : McCormick witness (1/400000) := by
  intro i j
  obtain ⟨h₁,h₂,h₃,h₄⟩ := coefficient_checks.2.2 i j
  rw [coefficient_checks.1] at h₄
  simp only [witness, of_apply]
  have H₁ : (25000 : ℝ) ≤ N i.succ j.succ := by exact_mod_cast h₁
  have H₂ : (N i.succ j.succ : ℝ) + 25000 ≤ N 0 i.succ := by exact_mod_cast h₂
  have H₃ : (N i.succ j.succ : ℝ) + 25000 ≤ N 0 j.succ := by exact_mod_cast h₃
  have H₄ : (N 0 i.succ : ℝ) + N 0 j.succ + 25000 ≤ 10000000000 + (N i.succ j.succ : ℝ) :=
    by exact_mod_cast h₄
  constructor
  · linarith only [H₁]
  refine ⟨?_,?_,?_⟩ <;> linarith only [H₂,H₃,H₄]

/-- The triangular forms from exact elimination of N. -/
private def L (x : Fin 6 → ℝ) : Fin 6 → ℝ :=
  ![10000000000*x 0 +
    5898069406*x 1 +
    779780943*x 2 +
    2108359793*x 3 +
    683629389*x 4 +
    654879006*x 5,
   4380957761003403582*x 1 -
    1999721406645064929*x 2 -
    3527736885966896479*x 3 +
    1053136327848313533*x 4 +
    1343009065039854782*x 5,
   126441160872231677107603360*x 2 +
    75221046519994627632818955*x 3 +
    62588255666328947532791083*x 4 +
    192053957385123425266067802*x 5,
   2073723386393870117657604050605*x 3 +
    18301624459940818942062142029*x 4 +
    486055410860096451448104360886*x 5,
   39793523492974082924160468666687479*x 4 +
    14589576767337306463740838318676311*x 5,
   x 5]

private noncomputable def weight : Fin 6 → ℝ :=
  ![1/10000000000,
    1/21904788805017017910000000000,
    1/184644461677827749357934934712570070286411840,
    1/314644790764243658085057429972519483269694647975649639360,
    1/82520760294394242231923161246961835465420012570393912818035874795,
    1350613896437393290215707731332310498476/39793523492974082924160468666687479]

set_option maxHeartbeats 1000000 in
private theorem decomposition (x : Fin 6 → ℝ) :
    star x ⬝ᵥ (witness *ᵥ x) = (∑ i, weight i * (L x i)^2) / 10000000000 := by
  simp [dotProduct, mulVec, Fin.sum_univ_succ, L, weight, witness, N]
  ring

private theorem nonsingular (x : Fin 6 → ℝ) (hz : ∀ i, L x i = 0) : x = 0 := by
  have zero (i : Fin 6) : x i = 0 := by
    have h0 := hz 0
    have h1 := hz 1
    have h2 := hz 2
    have h3 := hz 3
    have h4 := hz 4
    have h5 := hz 5
    simp [L] at h0 h1 h2 h3 h4 h5
    fin_cases i <;> norm_num <;> linarith
  exact funext zero

theorem positive_definite : witness.PosDef := by
  apply Matrix.PosDef.of_dotProduct_mulVec_pos
  · apply Matrix.IsHermitian.ext
    intro i j
    simp only [witness, of_apply, star_trivial, coefficient_checks.2.1 j i]
  intro x hx
  rw [decomposition]
  apply div_pos _ (by norm_num)
  have hw (i : Fin 6) : 0 < weight i := by fin_cases i <;> norm_num [weight]
  obtain ⟨i, hi⟩ := not_forall.mp (mt (nonsingular x) hx)
  exact Finset.sum_pos' (fun j _ => mul_nonneg (hw j).le (sq_nonneg _))
    ⟨i, Finset.mem_univ _, mul_pos (hw i) (sq_pos_of_ne_zero hi)⟩

def pageAt (M : Matrix (Fin 6) (Fin 6) ℝ) (i : Fin 6) (scale : ℝ) : Page :=
  ⟨⟨0,scale⟩, M 0 i, M i i, M 1 i⟩

/-- The separating row belongs to the family, with unit hub scales,
complemented first hub and page scales 2, 4, 4, 2. -/
noncomputable def cut (M : Matrix (Fin 6) (Fin 6) ℝ) : ℝ :=
  BandCuts.row (ofThresholds 1 2 3 4 (by norm_num)) (literal 1 true) (literal 1 false)
    (M 0 1) (M 1 1) (pageAt M 2 2) (pageAt M 3 4) (pageAt M 4 4) (pageAt M 5 2)

theorem expansion (M : Matrix (Fin 6) (Fin 6) ℝ) :
    cut M = 7 - 19*M 0 1 + 13*M 1 1 + M 2 2 + 12*M 3 3 + 12*M 4 4 + M 5 5 +
      (2*M 1 2 - M 0 2) + (24*M 1 3 - 18*M 0 3) +
      (12*M 0 4 - 18*M 1 4) + (4*M 0 5 - 5*M 1 5) := by
  norm_num [cut, BandCuts.row, pageAt, literal, ofThresholds, mean,
    Line.minus, Line.sq, Page.term, Line.cross]
  ring

theorem graph (x : Fin 6 → ℝ) (h : x 0 = 1) (box : ∀ i, 0 ≤ x i ∧ x i ≤ 1) :
    0 ≤ cut (Matrix.of fun i j => x i*x j) := by
  unfold cut
  refine (both_families _ (α := 1) (β := 1) false zero_le_one zero_le_one ?_ ?_ ?_ ?_ ?_ ?_).1
  · simpa [h] using box 1
  · simp [h, sq]
  all_goals
    simp [pageAt, Page.valid, h, Line.eval, sq]
    linarith only [(box 2).1, (box 3).1, (box 4).1, (box 5).1]

theorem strict_separation :
    witness 0 0 = 1 ∧ witness.PosDef ∧ McCormick witness (1/400000) ∧
    cut witness = -50583631/10000000000 ∧ cut witness < 0 := by
  refine ⟨?_, positive_definite, slacks, ?_⟩
  · norm_num [witness, N]
  · rw [expansion]
    norm_num [witness, N]

end Minlp.BandSeparation
