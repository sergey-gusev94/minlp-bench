module

public import Minlp.ProvenIndicatorActivationCovers

@[expose] public section

/-!
# Integer bounds for the systems defining activation charts

An explicit binary input length bounds the product used to clear denominators.
The determinant estimate applies to the whole system with identity rows for
the fixed variables. All right-hand sides share one denominator after solving.
-/

noncomputable section

namespace Minlp.ActivationWork

open Finset Matrix

def bits (q : ℚ) := (q.num.natAbs.log2 + 1) + (q.den.log2 + 1)

/-- A signed numerator bounded by two to the power k, at a specified scale. -/
def Scaled (d : ℤ) (k : ℕ) (x : ℝ) := ∃ a : ℤ, (d : ℝ) * x = a ∧ |a| ≤ 2 ^ k

def Den (d : ℤ) (k : ℕ) := d ≠ 0 ∧ |d| ≤ 2 ^ k

def Small (k : ℕ) (x : ℝ) := ∃ d, Den d k ∧ Scaled d k x

variable {d e : ℤ} {k m N : ℕ} {x y : ℝ}

theorem Den.mono (hd : Den d k) (h : k ≤ m) : Den d m :=
  ⟨hd.1, hd.2.trans (pow_le_pow_right₀ (by decide) h)⟩

theorem Den.mul (hd : Den d k) (he : Den e m) : Den (d*e) (k+m) := by
  refine ⟨mul_ne_zero hd.1 he.1, ?_⟩
  rw [abs_mul, pow_add]
  exact mul_le_mul hd.2 he.2 (abs_nonneg _) (by positivity)

theorem Scaled.mono (hx : Scaled d k x) (h : k ≤ m) : Scaled d m x := by
  obtain ⟨a,ha,hb⟩ := hx
  exact ⟨a,ha,hb.trans (pow_le_pow_right₀ (by decide) h)⟩

theorem Scaled.zero : Scaled d k 0 := ⟨0, by simp, by simp⟩

theorem Den.one (hd : Den d k) : Scaled d k 1 := ⟨d, by simp, hd.2⟩

theorem Scaled.neg (hx : Scaled d k x) : Scaled d k (-x) := by
  obtain ⟨a,ha,hb⟩ := hx
  exact ⟨-a, by simp [ha], by simpa⟩

theorem Scaled.add (hx : Scaled d k x) (hy : Scaled d k y) : Scaled d (k+1) (x+y) := by
  obtain ⟨a,ha,hb⟩ := hx
  obtain ⟨b,hc,he⟩ := hy
  refine ⟨a+b, by rw [mul_add, ha, hc, Int.cast_add], ?_⟩
  rw [pow_succ, mul_two]
  exact (abs_add_le _ _).trans (add_le_add hb he)

theorem Scaled.sub (hx : Scaled d k x) (hy : Scaled d k y) : Scaled d (k+1) (x-y) := by
  rw [sub_eq_add_neg]
  exact hx.add hy.neg

theorem Scaled.twice (hx : Scaled d k x) : Scaled d (k+1) (2*x) := by
  rw [two_mul]
  exact hx.add hx

theorem Scaled.mul (hx : Scaled d k x) (hy : Scaled e m y) : Scaled (d*e) (k+m) (x*y) := by
  obtain ⟨a,ha,hb⟩ := hx
  obtain ⟨b,hc,he⟩ := hy
  refine ⟨a*b, by rw [Int.cast_mul, mul_mul_mul_comm, ha, hc, Int.cast_mul], ?_⟩
  rw [abs_mul, pow_add]
  exact mul_le_mul hb he (abs_nonneg _) (by positivity)

theorem Scaled.pad (hx : Scaled d k x) (he : Den e m) : Scaled (d*e) (k+m) x := by
  simpa only [mul_one] using hx.mul he.one

theorem Scaled.padLeft (hx : Scaled d k x) (he : Den e m) : Scaled (e*d) (m+k) x := by
  simpa only [one_mul] using he.one.mul hx

theorem Scaled.sum {I : Type*} {s : Finset I} {f : I → ℝ}
    (hs : s.card ≤ m) (h : ∀ i, Scaled d k (f i)) : Scaled d (k+m) (∑ i ∈ s, f i) := by
  unfold Scaled at h
  choose a ha hb using h
  refine ⟨∑ i ∈ s, a i, by simp only [mul_sum, ha, Int.cast_sum], ?_⟩
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_card_nsmul _ _ _ (fun i _ => hb i)).trans ?_)
  rw [nsmul_eq_mul, pow_add, mul_comm (2^k)]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hs.trans Nat.lt_two_pow_self.le)
    (by positivity)

theorem Small.mono (hx : Small k x) (h : k ≤ m) : Small m x := by
  obtain ⟨d,hd,hx⟩ := hx
  exact ⟨d,hd.mono h,hx.mono h⟩

theorem Small.sub (hx : Small k x) (hy : Small k y) : Small (k+k+1) (x-y) := by
  obtain ⟨d,hd,hx⟩ := hx
  obtain ⟨e,he,hy⟩ := hy
  exact ⟨d*e,(hd.mul he).mono (Nat.le_succ _), (hx.pad he).sub (hy.padLeft hd)⟩

/-- A product over all denominators suffices, including for an empty input. -/
theorem clear {I : Type*} [Fintype I] (q : I → ℚ) (hlen : ∑ i, bits (q i) ≤ N) :
    ∃ d, Den d N ∧ ∀ i, Scaled d (2*N) (q i) := by
  classical
  let den (i : I) := (q i).den
  let D := ∏ i, den i
  have pos (s : Finset I) : 0 < ∏ i ∈ s, den i := prod_pos (fun i _ => (q i).den_pos)
  have hD : D ≤ 2 ^ N := by
    calc
      D ≤ ∏ i, 2 ^ bits (q i) := prod_le_prod fun i _ =>
        Nat.lt_log2_self.le.trans (Nat.pow_le_pow_right (by decide) (Nat.le_add_left _ _))
      _ ≤ _ := by rw [prod_pow_eq_pow_sum]; exact Nat.pow_le_pow_right (by decide) hlen
  have hpos : 0 < D := pos _
  refine ⟨D,⟨by positivity, by rw [abs_of_nonneg (by positivity)]; exact_mod_cast hD⟩,?_⟩
  intro i
  let a := ∏ j ∈ univ.erase i, den j
  have he : a * (q i).den = D := prod_erase_mul _ den (mem_univ i)
  have ha : a ≤ 2 ^ N := (Nat.le_mul_of_pos_right a (q i).den_pos).trans (he.trans_le hD)
  have hi : (q i).num.natAbs.log2 + 1 ≤ N :=
    (Nat.le_add_right _ ((q i).den.log2 + 1)).trans
      ((single_le_sum (f := fun j => bits (q j)) (fun _ _ => Nat.zero_le _) (mem_univ i)).trans hlen)
  have hb : (q i).num.natAbs ≤ 2 ^ N :=
    Nat.lt_log2_self.le.trans (Nat.pow_le_pow_right (by decide) hi)
  refine ⟨(a : ℤ)*(q i).num, ?_, ?_⟩
  · rw [← he, Rat.cast_def]
    push_cast
    have h : ((q i).den : ℝ) ≠ 0 := by exact_mod_cast (q i).den_pos.ne'
    field_simp
  · rw [abs_mul, ← Int.natCast_natAbs (q i).num, abs_of_nonneg (Int.natCast_nonneg _),
      two_mul, pow_add]
    exact_mod_cast Nat.mul_le_mul ha hb

variable {I : Type*} [Fintype I] [DecidableEq I]

/-- The exponent follows from the permutation formula, without pivot choices. -/
theorem det_bound (hn : Fintype.card I ≤ N) (A : Matrix I I ℤ)
    (hA : ∀ i j, |A i j| ≤ 2 ^ (2*(N+1))) : |A.det| ≤ 2 ^ (3*(N+1)^2) := by
  let n := Fintype.card I
  have term (σ : Equiv.Perm I) :
      |Equiv.Perm.sign σ • ∏ i, A (σ i) i| ≤ (2 ^ (2*(N+1)) : ℤ)^n := by
    have hh : |∏ i, A (σ i) i| ≤ (2 ^ (2*(N+1)) : ℤ)^n := by
      rw [abs_prod]
      simpa [n] using prod_le_prod₀ (s := univ) (fun i _ => abs_nonneg (A (σ i) i))
        (fun i _ => hA (σ i) i)
    rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simpa [h] using hh
  rw [det_apply]
  refine (abs_sum_le_sum_abs _ _).trans
    ((sum_le_card_nsmul _ _ _ (fun σ _ => term σ)).trans ?_)
  rw [card_univ, Fintype.card_perm, nsmul_eq_mul]
  have hf : n.factorial ≤ (2^(N+1))^n :=
    (Nat.factorial_le_pow n).trans (Nat.pow_le_pow_left
      ((hn.trans (Nat.le_succ _)).trans Nat.lt_two_pow_self.le) _)
  have h : n.factorial * (2 ^ (2*(N+1)))^n ≤ 2^(3*(N+1)^2) := by
    refine (Nat.mul_le_mul_right _ hf).trans ?_
    rw [← pow_mul, ← pow_mul, ← pow_add]
    apply Nat.pow_le_pow_right (by decide)
    change n ≤ N at hn
    nlinarith
  exact_mod_cast h

/-- Cramer's rule bounds the common denominator and all numerators by the
same expression. No assertion about the cost of evaluating determinants by
the permutation formula is needed. -/
theorem systems {H : Type*} (hn : Fintype.card I ≤ N) (hd : Den d N)
    (A : Matrix I I ℚ) (hdet : IsUnit A.det)
    (hA : ∀ i j, Scaled d (2*(N+1)) (A i j))
    (b : H → I → ℝ) (hb : ∀ h i, Scaled d (2*(N+1)) (b h i)) :
    ∃ e, Den e (3*(N+1)^2) ∧ ∀ h i,
      Scaled e (3*(N+1)^2) (((Rat.castHom ℝ).mapMatrix A⁻¹ *ᵥ b h) i) := by
  unfold Scaled at hA hb
  choose a ea ha using hA
  choose c ec hc using hb
  let M := Matrix.of a
  let B := M.map (Int.cast : ℤ → ℝ)
  let C := (Rat.castHom ℝ).mapMatrix (m := I)
  have he : B = (d : ℝ) • C A := by
    ext i j
    exact (ea i j).symm
  have hnz : M.det ≠ 0 := by
    have eq : (M.det : ℝ) = (d : ℝ) ^ Fintype.card I * (A.det : ℝ) := by
      rw [Int.cast_det, show M.map (Int.cast : ℤ → ℝ) = _ from he, det_smul]
      exact congrArg (_ * ·) ((Rat.castHom ℝ).map_det A).symm
    have nz : (M.det : ℝ) ≠ 0 := eq ▸ mul_ne_zero (pow_ne_zero _ (by exact_mod_cast hd.1))
      (by exact_mod_cast hdet.ne_zero)
    exact_mod_cast nz
  refine ⟨M.det,⟨hnz,det_bound hn M ha⟩,?_⟩
  intro h i
  let x := C A⁻¹ *ᵥ b h
  have hx : B *ᵥ x = (Int.cast : ℤ → ℝ) ∘ c h := by
    rw [he, smul_mulVec]
    unfold x
    rw [mulVec_mulVec, ← map_mul, A.mul_nonsing_inv hdet, map_one, one_mulVec]
    exact funext (ec h)
  refine ⟨(M.updateCol i (c h)).det, ?_, det_bound hn _ ?_⟩
  · rw [Int.cast_det (M.updateCol i (c h)), map_updateCol, ← cramer_apply, ← hx, cramer_eq_adjugate_mulVec,
      mulVec_mulVec, adjugate_mul, smul_mulVec, one_mulVec, Int.cast_det]
    rfl
  · intro j k
    rw [updateCol_apply]
    split
    · exact hc h j
    · exact ha j k

end Minlp.ActivationWork
