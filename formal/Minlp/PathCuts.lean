module

public import Minlp.BandCuts
public import Minlp.Quadratic
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.LinearAlgebra.Matrix.Notation
public import Mathlib.Tactic.FinCases
public import Mathlib.Tactic.NormNum

@[expose] public section

/-!
# Fan cuts on a path

The `quadratic-path-cuts` inequalities use the fan form from Shaked-Monderer,
Lemma 7.1 of arXiv:1604.02172v3. We verify validity with slack squares, exact
uniform-scale pricing, and strict separation with all four triple laws.
-/

noncomputable section
namespace Minlp.PathCuts
open BandCuts Matrix

abbrev Moments := Matrix (Fin 5) (Fin 5) ℝ

def fan (a b g d e : ℝ) : ℝ :=
  a^2 + b^2 + g^2 + d^2 + e^2 - 2*a*b - 2*b*g - 2*g*d - 2*d*e + 2*a*g + 2*b*d + 2*g*e

theorem copositive {a b g d e : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hg : 0 ≤ g)
    (hd : 0 ≤ d) (he : 0 ≤ e) : 0 ≤ fan a b g d e := by
  unfold fan
  rcases le_total a e with h | h
  · linarith only [sq_nonneg (b-g+d-e), sq_nonneg a, mul_nonneg ha hg,
      mul_nonneg (sub_nonneg.mpr h) hb]
  · linarith only [sq_nonneg (a-b+g-d), sq_nonneg e, mul_nonneg he hg,
      mul_nonneg (sub_nonneg.mpr h) hd]

/-- Row on the four first moments, four squares and three path products.
Column 0 denotes the constant. The lines absorb the scales of the literals. -/
def row (M : Moments) (a b d e : Line) (g : ℝ) : ℝ :=
  g^2 + a.sq (M 0 1) (M 1 1) + b.sq (M 0 2) (M 2 2) +
  d.sq (M 0 3) (M 3 3) + e.sq (M 0 4) (M 4 4) +
  2*g*(a.eval (M 0 1) - b.eval (M 0 2) - d.eval (M 0 3) + e.eval (M 0 4)) -
  2*a.cross b (M 0 1) (M 0 2) (M 1 2) + 2*b.cross d (M 0 2) (M 0 3) (M 2 3) -
  2*d.cross e (M 0 3) (M 0 4) (M 3 4)

/-- Arbitrary affine substitutions nonnegative at the point are allowed,
including scaled literals and their complements via `BandCuts.literal_nonneg`. -/
theorem valid {M : Moments} {a b d e : Line} {g : ℝ} (hg : 0 ≤ g)
    (ha : 0 ≤ a.eval (M 0 1)) (hb : 0 ≤ b.eval (M 0 2))
    (hd : 0 ≤ d.eval (M 0 3)) (he : 0 ≤ e.eval (M 0 4))
    (sq : ∀ i : Fin 4, (M 0 i.succ)^2 ≤ M i.succ i.succ)
    (hab : M 1 2 = M 0 1 * M 0 2) (hbd : M 2 3 = M 0 2 * M 0 3)
    (hde : M 3 4 = M 0 3 * M 0 4) : 0 ≤ row M a b d e g := by
  have h := copositive ha hb hg hd he
  unfold fan at h
  rw [row, hab, hbd, hde, Line.cross_eq, Line.cross_eq, Line.cross_eq]
  have A : (a.eval (M 0 1))^2 ≤ a.sq (M 0 1) (M 1 1) := a.square_le (sq 0)
  have B : (b.eval (M 0 2))^2 ≤ b.sq (M 0 2) (M 2 2) := b.square_le (sq 1)
  have D : (d.eval (M 0 3))^2 ≤ d.sq (M 0 3) (M 3 3) := d.square_le (sq 2)
  have E : (e.eval (M 0 4))^2 ≤ e.sq (M 0 4) (M 4 4) := e.square_le (sq 3)
  linarith only [h,A,B,D,E]

def scale (u : ℝ) (a : Line) : Line := ⟨u * a.c, u * a.k⟩

def uniform (M : Moments) (a b d e : Line) (u : ℝ) : ℝ :=
  row M (scale u a) (scale u b) (scale u d) (scale u e) 1

def price (M : Moments) (a b d e : Line) : Quadratic ℝ :=
  ⟨a.sq (M 0 1) (M 1 1) + b.sq (M 0 2) (M 2 2) +
    d.sq (M 0 3) (M 3 3) + e.sq (M 0 4) (M 4 4) -
    2*a.cross b (M 0 1) (M 0 2) (M 1 2) + 2*b.cross d (M 0 2) (M 0 3) (M 2 3) -
    2*d.cross e (M 0 3) (M 0 4) (M 3 4),
   2*(a.eval (M 0 1) - b.eval (M 0 2) - d.eval (M 0 3) + e.eval (M 0 4)), 1⟩

theorem uniform_eq (M : Moments) (a b d e : Line) (u : ℝ) :
    uniform M a b d e u = (price M a b d e).eval u := by
  simp only [uniform, price, scale, row, Quadratic.eval, Line.sq, Line.cross, Line.eval]
  ring

/-- A path and its reversal have the same uniform-scale value. -/
theorem uniform_reverse (M : Moments) (hs : M.IsSymm) (a b d e : Line) (u : ℝ) :
    let p : Fin 5 → Fin 5 := ![0,4,3,2,1]
    uniform (M.submatrix p p) e d b a u = uniform M a b d e u := by
  intro p
  simp [uniform, row, p, Line.cross]
  rw [hs.apply 3 4, hs.apply 2 3, hs.apply 1 2]
  ring

/-- Uniform-scale pricing needs only the two endpoints and, for positive
curvature, a vertex strictly inside the interval. -/
theorem uniform_minimum (M : Moments) (a b d e : Line) :
    let q := price M a b d e
    ∃ u ∈ Set.Icc (0 : ℝ) 8, (u = 0 ∨ u = 8 ∨ (0 < q.a ∧ u = q.vertex ∧ u ∈ Set.Ioo 0 8)) ∧
      ∀ v ∈ Set.Icc (0 : ℝ) 8, uniform M a b d e u ≤ uniform M a b d e v := by
  intro q
  simp only [uniform_eq]
  by_cases h : 0 < q.a ∧ q.vertex ∈ Set.Ioo 0 8
  · exact ⟨q.vertex, Set.Ioo_subset_Icc_self h.2, Or.inr (Or.inr ⟨h.1,rfl,h.2⟩),
      fun v _ ↦ q.fromVertex h.1 v⟩
  have hmin : ∀ v ∈ Set.Icc (0 : ℝ) 8, min (q.eval 0) (q.eval 8) ≤ q.eval v := by
    apply (q.lower_Icc_iff (by norm_num : (0 : ℝ) ≤ 8) _).mpr
    refine ⟨min_le_left _ _, min_le_right _ _, ?_⟩
    rintro ha ⟨hl,hr⟩
    have heq : q.vertex = 0 ∨ q.vertex = 8 := by
      by_contra! hn
      exact h ⟨ha, lt_of_le_of_ne hl hn.1.symm, lt_of_le_of_ne hr hn.2⟩
    rcases heq with h₀ | h₈
    · rw [h₀]; exact min_le_left _ _
    · rw [h₈]; exact min_le_right _ _
  rcases le_total (q.eval 0) (q.eval 8) with h | h
  · rw [min_eq_left h] at hmin
    exact ⟨0, by norm_num, Or.inl rfl, hmin⟩
  · rw [min_eq_right h] at hmin
    exact ⟨8, by norm_num, Or.inr (Or.inl rfl), hmin⟩

/-! ## A simultaneous separating point -/

/-- The numerator after mixing the two laws in the supplement. -/
def numer : Matrix (Fin 5) (Fin 5) ℤ :=
  !![1000000, 105395, 276224, 276224, 105395;
     105395,   60190,  95155,    250,  10240;
     276224,   95155, 181069,    250,    250;
     276224,     250,    250, 181069,  95155;
     105395,   10240,    250,  95155,  60190]

def witness : Moments := Matrix.of fun i j => (numer i j : ℝ) / 1000000

def McCormick (M : Moments) (ε : ℝ) :=
  ∀ i j : Fin 4, let a := i.succ; let b := j.succ
    ε ≤ M a b ∧ M a b + ε ≤ M 0 a ∧ M a b + ε ≤ M 0 b ∧
    M 0 a + M 0 b + ε ≤ 1 + M a b

private theorem margins : ∀ i j : Fin 4, let a := i.succ; let b := j.succ
    250 ≤ numer a b ∧ numer a b + 250 ≤ numer 0 a ∧ numer a b + 250 ≤ numer 0 b ∧
    numer 0 a + numer 0 b + 250 ≤ 1000000 + numer a b := by decide +kernel

theorem slacks : McCormick witness (1/4000) := by
  intro i j
  obtain ⟨h₁,h₂,h₃,h₄⟩ := margins i j
  simp only [witness, of_apply]
  have a : (250 : ℝ) ≤ numer i.succ j.succ := by exact_mod_cast h₁
  have b : (numer i.succ j.succ : ℝ) + 250 ≤ numer 0 i.succ := by exact_mod_cast h₂
  have c : (numer i.succ j.succ : ℝ) + 250 ≤ numer 0 j.succ := by exact_mod_cast h₃
  have d : (numer 0 i.succ : ℝ) + numer 0 j.succ + 250 ≤ 1000000 + (numer i.succ j.succ : ℝ) :=
    by exact_mod_cast h₄
  exact ⟨by linarith only [a], by linarith only [b], by linarith only [c], by linarith only [d]⟩

private def L (x : Fin 5 → ℝ) : Fin 5 → ℝ :=
  ![1000000*x 0 + 105395*x 1 + 276224*x 2 + 276224*x 3 + 105395*x 4,
    9826205*x 1 + 13221696*x 2 - 5778304*x 3 - 173795*x 4,
    156448927*x 2 - 366033058*x 3 - 272404675*x 4,
    114447329*x 3 + 115389155*x 4,
    x 4]

private def weight : Fin 5 → ℝ :=
  ![1/1000000, 999/1965241000000, 999/1537299228732035,
    999/17905161820065983, 11749688550/114447329]

set_option maxHeartbeats 700000 in
private theorem decomposition (x : Fin 5 → ℝ) :
    star x ⬝ᵥ (witness *ᵥ x) = (∑ i, weight i * (L x i)^2) / 1000000 := by
  simp [dotProduct, mulVec, Fin.sum_univ_succ, L, weight, witness, numer]
  ring

private theorem nonsingular (x : Fin 5 → ℝ) (hz : ∀ i, L x i = 0) : x = 0 := by
  have zero (i : Fin 5) : x i = 0 := by
    have h0 := hz 0
    have h1 := hz 1
    have h2 := hz 2
    have h3 := hz 3
    have h4 := hz 4
    simp [L] at h0 h1 h2 h3 h4
    fin_cases i <;> norm_num <;> linarith
  exact funext zero

theorem positive_definite : witness.PosDef := by
  apply Matrix.PosDef.of_dotProduct_mulVec_pos
  · have symm (i j : Fin 5) : numer i j = numer j i := by fin_cases i <;> fin_cases j <;> rfl
    apply Matrix.IsHermitian.ext
    intro i j
    simp only [witness, of_apply, star_trivial, symm j i]
  intro x hx
  rw [decomposition]
  apply div_pos _ (by norm_num)
  have hw (i : Fin 5) : 0 < weight i := by fin_cases i <;> norm_num [weight]
  obtain ⟨i, hi⟩ := not_forall.mp (mt (nonsingular x) hx)
  exact Finset.sum_pos' (fun j _ => mul_nonneg (hw j).le (sq_nonneg _))
    ⟨i, Finset.mem_univ _, mul_pos (hw i) (sq_pos_of_ne_zero hi)⟩

/-- Uniform scale three and all four positive literals. -/
def cut (M : Moments) : ℝ :=
  let l := literal 3 false
  row M l l l l 1

/-- The same row that separates the witness holds on the entire box. -/
theorem graph (x : Fin 5 → ℝ) (h : x 0 = 1) (hx : ∀ i, x i ∈ Set.Icc (0 : ℝ) 1) :
    0 ≤ cut (Matrix.of fun i j => x i * x j) := by
  unfold cut
  refine valid (by norm_num) ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_
  all_goals simp only [of_apply, h, one_mul, sq, le_refl, implies_true]
  all_goals exact literal_nonneg (by norm_num : (0 : ℝ) ≤ 3) (hx _) false

theorem violated : cut witness = -64183/500000 ∧ cut witness < 0 := by
  norm_num [cut, witness, numer, literal, row, Line.sq, Line.cross, Line.eval]

/-- A law with at most six atoms matching every moment on the triple
that omits variable `k`. Coordinate zero is the constant one. -/
def TripleLaw (M : Moments) (k : Fin 4) : Prop :=
  ∃ (p : Fin 6 → ℝ) (z : Fin 6 → Fin 5 → ℝ),
    (∀ t, 0 ≤ p t ∧ z t 0 = 1 ∧ ∀ i, z t i ∈ Set.Icc (0 : ℝ) 1) ∧
    (∑ t, p t) = 1 ∧
    ∀ i j, i ≠ k.succ → j ≠ k.succ → (∑ t, p t * z t i * z t j) = M i j

private abbrev Atom := ℚ × (Fin 5 → ℚ)

private def atom (p a b d e : ℚ) : Atom := (999/1000*p, ![1,a,b,d,e])

private def center : Atom := (1/1000, ![1,1/2,1/2,1/2,1/2])

private def firstLaw : Fin 6 → Atom :=
  ![atom (147/800) (4/7) (19/21) 0 0,
    atom (578163/1468000) 0 (367/1317) 0 0,
    atom (9522/22625) 0 0 (181/276) 0,
    atom (102571/66427000) 0 0 0 0,
    atom 0 0 0 0 0, center]

private def secondLaw : Fin 6 → Atom :=
  ![atom (361/2275) (91/152) 1 0 0,
    atom (4/125) (5/16) 0 0 1,
    atom (14247122/23102625) 0 (2031/10676) 0 0,
    atom (5329/28000) 0 0 0 (28/73),
    atom (131297/56868000) 0 0 0 0, center]

private def reflect (u : Atom) : Atom :=
  (u.1, ![1,u.2 4,u.2 3,u.2 2,u.2 1])

private def law (k : Fin 4) : Fin 6 → Atom :=
  ![reflect ∘ firstLaw, reflect ∘ secondLaw, secondLaw, firstLaw] k

private def total (f : Fin 6 → ℚ) : ℚ := f 0 + f 1 + f 2 + f 3 + f 4 + f 5

private lemma mass_and_box : ∀ k : Fin 4,
    (∀ t, 0 ≤ (law k t).1 ∧ (law k t).2 0 = 1 ∧
      ∀ i, 0 ≤ (law k t).2 i ∧ (law k t).2 i ≤ 1) ∧
    total (fun t => (law k t).1) = 1 := by decide +kernel

private lemma entries : ∀ (k : Fin 4) (i j : Fin 5), i ≠ k.succ → j ≠ k.succ →
    total (fun t => (law k t).1 * (law k t).2 i * (law k t).2 j) = (numer i j : ℚ) / 1000000 := by
  decide +kernel

private theorem cast_total (f : Fin 6 → ℚ) : (∑ t, (f t : ℝ)) = (total f : ℝ) := by
  simp [Fin.sum_univ_succ, total, add_assoc]

theorem triple_law (k : Fin 4) : TripleLaw witness k := by
  obtain ⟨hb, hm⟩ := mass_and_box k
  refine ⟨fun t ↦ (law k t).1, fun t i ↦ (law k t).2 i, ?_, ?_, ?_⟩
  · intro t
    obtain ⟨h, h₀, h₁⟩ := hb t
    dsimp only
    refine ⟨by exact_mod_cast h, by exact_mod_cast h₀, ?_⟩
    intro i
    exact ⟨by exact_mod_cast (h₁ i).1, by exact_mod_cast (h₁ i).2⟩
  · rw [cast_total, hm, Rat.cast_one]
  · intro i j hi hj
    simp only [← Rat.cast_mul, cast_total, entries k i j hi hj, witness, of_apply]
    norm_cast

theorem strict_separation :
    witness 0 0 = 1 ∧ witness.PosDef ∧ McCormick witness (1/4000) ∧
    (∀ k, TripleLaw witness k) ∧ cut witness < 0 :=
  ⟨by norm_num [witness,numer], positive_definite, slacks, triple_law, violated.2⟩

end Minlp.PathCuts
