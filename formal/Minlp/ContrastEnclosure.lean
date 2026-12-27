module

public import Minlp.ContrastBounds
public import Minlp.DiagonalAttainment
public import Mathlib.Data.Nat.Log
public import Mathlib.Data.Nat.Sqrt
public import Mathlib.Data.Rat.Floor

@[expose] public section

/-!
# Rational evaluation of a radial kernel

For the axis search in `radial-contrast-bounds`, evaluate the profile at a
rational squared distance. All loop lengths and precision choices use
rational arithmetic and natural numbers. The analytic bounds are needed
only in the proofs.
-/

namespace Minlp.ContrastEnclosure
open Finset Real RadialContrast RadialKernels ContrastBounds

/-- Round the square root down to a multiple of the requested spacing. -/
def root (s δ : ℚ) : ℚ := Nat.sqrt ⌊s / δ^2⌋₊ * δ

theorem root_spec {s δ : ℚ} (hs : 0 ≤ s) (hd : 0 < δ) :
    0 ≤ root s δ ∧ |(root s δ : ℝ) - √(s : ℝ)| ≤ δ := by
  let n := ⌊s / δ^2⌋₊
  let m := Nat.sqrt n
  have lo : (m : ℚ)^2 ≤ s / δ^2 :=
    (show (m : ℚ)^2 ≤ (n : ℚ) by exact_mod_cast Nat.sqrt_le' n).trans
      (Nat.floor_le (by positivity))
  have hi : s / δ^2 ≤ ((m : ℚ)+1)^2 :=
    (Nat.lt_floor_add_one _).le.trans
      (by exact_mod_cast show n + 1 ≤ (m+1)^2 from Nat.lt_succ_sqrt' n)
  have hlo : (root s δ)^2 ≤ s := by
    change ((m : ℚ) * δ)^2 ≤ s
    rw [mul_pow]
    exact (le_div_iff₀ (by positivity)).mp lo
  have hhi : s ≤ (root s δ + δ)^2 := by
    change s ≤ ((m : ℚ)*δ+δ)^2
    rw [← add_one_mul, mul_pow]
    exact (div_le_iff₀ (by positivity)).mp hi
  have hp : 0 ≤ root s δ := by unfold root; positivity
  have h₁ : (root s δ : ℝ) ≤ √(s : ℝ) := (Real.le_sqrt (by positivity)
    (by positivity)).mpr (by exact_mod_cast hlo)
  have h₂ : √(s : ℝ) ≤ (root s δ : ℝ) + δ :=
    Real.sqrt_le_iff.mpr ⟨by positivity, by exact_mod_cast hhi⟩
  exact ⟨hp, by rw [abs_of_nonpos (sub_nonpos.mpr h₁)]; linarith⟩

/-- A power of two strictly larger than the requested factor. -/
def bits (x : ℚ) : ℕ := Nat.log 2 ⌈x⌉₊ + 1

private theorem bits_bound (x : ℚ) : (x : ℝ) ≤ 2 ^ bits x := by
  have h := Nat.lt_pow_succ_log_self (b := 2) (by decide) ⌈x⌉₊
  exact_mod_cast (Nat.le_ceil x).trans
    (show (⌈x⌉₊ : ℚ) ≤ 2 ^ bits x by exact_mod_cast h.le)

def series (x : ℚ) (n : ℕ) : ℚ := ∑ i ∈ range n, x^i / i.factorial

private theorem series_bound {x μ : ℚ} (hx : 0 ≤ x) (hx' : x ≤ 1/2) (hμ : 0 < μ) :
    let S : ℝ := series x (bits (2/μ))
    1 ≤ S ∧ S ≤ exp x ∧ exp x - S ≤ μ := by
  let n := bits (2/μ)
  have nn : 0 < n := Nat.zero_lt_succ _
  have lower : (1 : ℚ) ≤ series x n := by
    change 1 ≤ ∑ i ∈ range n, x^i / i.factorial
    simpa using single_le_sum (s := range n) (f := fun i => x^i / i.factorial)
      (fun i _ => by positivity) (mem_range.mpr nn)
  have hxr : 0 ≤ (x : ℝ) := by exact_mod_cast hx
  have hx₂ : (x : ℝ) ≤ 1/2 := by simpa using (Rat.cast_le (K := ℝ)).mpr hx'
  have hx₁ : (x : ℝ) < 1 := by linarith
  have he := DiagonalAttainment.exp_tail hxr hx₁ n
  have heq : (series x n : ℝ) = ∑ i ∈ range n, (x : ℝ)^i / i.factorial := by
    simp [series]
  refine ⟨by exact_mod_cast lower, ?_, ?_⟩
  · rw [show bits (2/μ) = n from rfl, heq]
    exact sub_nonneg.mp he.1
  rw [show bits (2/μ) = n from rfl, heq]
  refine he.2.trans ?_
  have den : 1/2 ≤ 1 - (x : ℝ) / (n+1) := by
    have hn : 0 ≤ (n : ℝ) := by positivity
    have hr : (x : ℝ) / (n+1) ≤ 1/2 := (div_le_iff₀ (by positivity)).mpr (by linarith)
    linarith
  have small : (2 : ℝ) / μ ≤ 2^n := by
    simpa using bits_bound (2/μ)
  calc
    _ ≤ ((1/2 : ℝ)^n / 1) / (1/2) :=
      div_le_div₀ (by positivity) (div_le_div₀ (by positivity)
        (pow_le_pow_left₀ hxr hx₂ n) one_pos
        (by exact_mod_cast Nat.factorial_pos n)) (by norm_num) den
    _ = 2 / (2 : ℝ)^n := by rw [one_div, inv_pow, div_one]; field_simp
    _ ≤ μ := (div_le_iff₀ (by positivity)).mpr (by
      rw [mul_comm]; exact (div_le_iff₀ (by positivity)).mp small)

/-- On the unit interval each successive power uses at most one more
copy of the original absolute error. -/
private theorem pow_bound {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hb : b ≤ 1) (n : ℕ) :
    b^n - a^n ≤ n * (b-a) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ, add_mul, one_mul, pow_succ, pow_succ]
    have h₁ := mul_le_of_le_one_right
      (sub_nonneg.mpr (pow_le_pow_left₀ ha hab n)) hb
    have h₂ := mul_le_of_le_one_left (sub_nonneg.mpr hab)
      (pow_le_one₀ ha (hab.trans hb) (n := n))
    linarith only [ih, h₁, h₂]

/-- Divide the argument by a power of two, invert the positive partial
sum and raise to the same power to bound the decaying exponential. -/
def decay (x δ : ℚ) : ℚ :=
  let n : ℕ := 2 ^ bits (2*x)
  (series (x/n) (bits (2/(δ/n))))⁻¹ ^ (n : ℕ)

theorem decay_spec {x δ : ℚ} (hx : 0 ≤ x) (hd : 0 < δ) :
    |(decay x δ : ℝ) - exp (-(x : ℝ))| ≤ δ := by
  let n : ℕ := 2 ^ bits (2*x)
  have hn : 0 < n := by unfold n; positivity
  have hn' : (0 : ℝ) < n := by positivity
  let y : ℚ := x / n
  let μ : ℚ := δ / n
  have hy : 0 ≤ y := by unfold y; positivity
  have hy' : y ≤ 1/2 := by
    have h : (2:ℝ)*x ≤ n := by simpa [n] using bits_bound (2*x)
    have h' : 2*x ≤ (n : ℚ) := by exact_mod_cast h
    exact (div_le_iff₀ (by positivity : 0 < (n:ℚ))).mpr (by linarith)
  have hm : 0 < μ := by unfold μ; positivity
  let S : ℝ := series y (bits (2/μ))
  obtain ⟨hS, hE, he⟩ := series_bound hy hy' hm
  change (1:ℝ) ≤ S at hS
  change S ≤ exp y at hE
  change exp y - S ≤ (μ:ℝ) at he
  have hSp := zero_lt_one.trans_le hS
  have hEp := exp_pos y
  have hi : (exp y)⁻¹ ≤ S⁻¹ := inv_anti₀ hSp hE
  have hi' : S⁻¹ ≤ 1 := inv_le_one_of_one_le₀ hS
  have err : S⁻¹ - (exp y)⁻¹ ≤ (μ:ℝ) := by
    calc
      _ = (exp y - S) / (S * exp y) := by field_simp
      _ ≤ exp y - S := div_le_self (sub_nonneg.mpr hE) (one_le_mul_of_one_le_of_one_le hS (hS.trans hE))
      _ ≤ _ := he
  have heq : exp (-(x:ℝ)) = ((exp y)⁻¹)^n := by
    rw [inv_pow, ← exp_nat_mul, exp_neg]
    dsimp only [y]
    push_cast
    rw [mul_div_cancel₀ _ hn'.ne']
  change |(((series y (bits (2/μ)))⁻¹ ^ n : ℚ) : ℝ) - exp (-(x:ℝ))| ≤ δ
  rw [Rat.cast_pow, Rat.cast_inv, heq]
  have pos : 0 ≤ (exp y)⁻¹ := by positivity
  rw [abs_of_nonneg (sub_nonneg.mpr (pow_le_pow_left₀ pos hi n))]
  refine (pow_bound pos hi hi' n).trans ((mul_le_mul_of_nonneg_left err hn'.le).trans_eq ?_)
  dsimp only [μ]
  push_cast
  rw [mul_div_cancel₀ _ hn'.ne']

/-- Split the error equally between the distance and the exponential.
The profile derivative bound controls the first error. The polynomial
factor is known exactly at the rounded distance. -/
def approx (a b s δ : ℚ) : ℚ :=
  let L := max ((a^2-2*b)/a) (2*b/a)
  let r := root s (δ/2/L)
  let p := 1 + a*r + b*r^2
  p * decay (a*r) (δ/2/p)

theorem approx_spec (a b s δ : ℚ) (h : Parameters a b) (hs : 0 ≤ s) (hd : 0 < δ) :
    |(approx a b s δ : ℝ) - profile a b (√(s : ℝ))| ≤ δ := by
  let L := max ((a^2-2*b)/a) (2*b/a)
  have hL : (L : ℝ) = L₀ a b := by simp [L, L₀]
  have hL' : 0 < L := by
    exact_mod_cast (hL.symm ▸ L₀_pos h : (0:ℝ) < (L:ℝ))
  let r := root s (δ/2/L)
  obtain ⟨hr, hr'⟩ := root_spec hs (show 0 < δ/2/L by positivity)
  change 0 ≤ r at hr
  change |(r : ℝ) - √(s : ℝ)| ≤ ((δ/2/L : ℚ) : ℝ) at hr'
  have h₁ : |profile a b r - profile a b (√(s:ℝ))| ≤ (δ:ℝ)/2 := by
    refine (profile_lipschitz h (by positivity) (sqrt_nonneg _)).trans ?_
    rw [← hL, mul_comm, ← le_div_iff₀ (by positivity)]
    push_cast at hr'
    exact hr'
  let p := 1 + a*r + b*r^2
  have ha : 0 < a := by exact_mod_cast h.ha
  have hb : 0 < b := by exact_mod_cast h.hb
  have hp : 0 < p := by unfold p; positivity
  have h₂ : |(approx a b s δ : ℝ) - profile a b r| ≤ (δ:ℝ)/2 := by
    have hd' := decay_spec (show 0 ≤ a*r by positivity) (show 0 < δ/2/p by positivity)
    have hp' : (p:ℝ) = 1 + a*(r:ℝ) + b*(r:ℝ)^2 := by simp [p]
    change |((p * decay (a*r) (δ/2/p) : ℚ) : ℝ) - profile a b r| ≤ (δ:ℝ)/2
    rw [Rat.cast_mul, profile, ← hp', ← mul_sub, abs_mul, abs_of_pos (by positivity : (0:ℝ) < p),
      mul_comm, ← le_div_iff₀ (by positivity)]
    push_cast at hd'
    exact hd'
  exact (abs_sub_le _ (profile a b r) _).trans (by linarith only [h₁, h₂])

end Minlp.ContrastEnclosure
