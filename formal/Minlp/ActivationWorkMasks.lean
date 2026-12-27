module

public import Minlp.ActivationWorkPrograms

@[expose] public section

/-!
# Mask rows, objective values and the equality variant

A fixed mask introduces only signed unit rows, bounds and a constant
charge. The polynomial certificate size for a rational program therefore
applies to any number of extra linear equalities, in particular the one
in the subset-sum construction.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset RationalPolytopeQP

variable {I J K : Type*} {k : ℕ} {x y : ℝ}

theorem Small.add (hx : Small k x) (hy : Small k y) : Small (k+k+1) (x+y) := by
  simpa using hx.sub hy.neg

theorem Small.mul (hx : Small k x) (hy : Small k y) : Small (k+k) (x*y) := by
  obtain ⟨d,hd,hx⟩ := hx
  obtain ⟨e,he,hy⟩ := hy
  exact ⟨d*e,hd.mul he,hx.mul hy⟩

theorem Small.abs (hx : Small k x) : Small k |x| := by
  rcases le_total 0 x with h|h
  · rwa [abs_of_nonneg h]
  rw [abs_of_nonpos h]
  exact hx.neg

theorem Small.rat (q : ℚ) (h : bits q ≤ k) : Small k q := by
  have hi : q.num.natAbs ≤ 2^k := Nat.lt_log2_self.le.trans (Nat.pow_le_pow_right
    (by decide) ((Nat.le_add_right _ _).trans h))
  have hd : q.den ≤ 2^k := Nat.lt_log2_self.le.trans (Nat.pow_le_pow_right
    (by decide) ((Nat.le_add_left _ _).trans h))
  have hp := q.den_pos
  refine ⟨q.den,⟨by positivity,by rw [abs_of_nonneg (by positivity)]; exact_mod_cast hd⟩,
    q.num,?_,by rw [← Int.natCast_natAbs]; exact_mod_cast hi⟩
  rw [Rat.cast_def]
  push_cast
  field_simp

def maskBits (m k : ℕ) := (k+m*k+m)+(k+m*k+m)+1

theorem ProgramSize.mask [Fintype K] [DecidableEq K] [DecidableEq I]
    {P : Program I J} (hp : ProgramSize P k) (coord : K → I)
    {lo hi fee : K → ℚ} (hl : ∀ j, Small k (lo j)) (hu : ∀ j, Small k (hi j))
    (hf : ∀ j, Small k (fee j)) (M : Finset K) :
    ProgramSize (P.mask coord lo hi fee M) (maskBits (Fintype.card K) k) := by
  let n := Fintype.card K
  have hk : k ≤ maskBits n k := by unfold maskBits; omega
  have z : Small k ((0 : ℚ) : ℝ) := by simpa using (Small.zero (k := k))
  have u : Small k ((1 : ℚ) : ℝ) := by simpa using (Small.one (k := k))
  constructor
  · intro j i
    refine Small.mono ?_ hk
    rcases j with j|j|j
    · exact hp.lhs j i
    · simp only [Program.mask,Sum.elim_inl,Sum.elim_inr,Pi.single_apply]
      split <;> first | exact u | exact z
    · simp only [Program.mask,Sum.elim_inr,Pi.single_apply]
      split
      · simpa using (Small.one (k := k)).neg
      · exact z
  · intro j
    refine Small.mono ?_ hk
    rcases j with j|j|j
    · exact hp.rhs _
    · simp only [Program.mask,Sum.elim_inl,Sum.elim_inr]
      split
      · exact hl _
      · exact z
    · simp only [Program.mask,Sum.elim_inr,Rat.cast_neg]
      apply Small.neg
      split
      · exact hu _
      · exact z
  · exact fun i j => (hp.q i j).mono hk
  · exact fun i => (hp.b i).mono hk
  · obtain ⟨d,hd,hs⟩ := common _ hf
    have feeSum : Small (n*k+n) (∑ i ∈ M, (fee i : ℝ)) :=
      ⟨d,hd.mono (Nat.le_add_right _ _), Scaled.sum M.card_le_univ hs⟩
    simp only [Program.mask,Rat.cast_add,Rat.cast_sum]
    exact (hp.constant.mono (m := k+n*k+n) (by omega)).add (feeSum.mono (by omega))

def evalBits (n k : ℕ) := 3*((n*n+(n+(n+1)))*k) + 2*n + 4

theorem ProgramSize.value [Fintype I] {P : Program I J} (hp : ProgramSize P k)
    {x : I → ℚ} (hs : ∀ i, Small k (x i)) :
    Small (evalBits (Fintype.card I) k) (P.value x) := by
  let z : I × I ⊕ I ⊕ I ⊕ Unit → ℝ :=
    Sum.elim (fun p => P.Q p.1 p.2)
      (Sum.elim (fun i => P.b i) (Sum.elim (fun i => x i) (fun _ => P.k)))
  have all (i) : Small k (z i) := by
    rcases i with ⟨i,j⟩|i|i|_
    · exact hp.q i j
    · exact hp.b i
    · exact hs i
    · exact hp.constant
  obtain ⟨d,hd,h⟩ := common _ all
  simp only [Fintype.card_sum,Fintype.card_prod,Fintype.card_unit] at hd h
  let n := Fintype.card I
  let T := (n*n+(n+(n+1)))*k
  have term (i : I) : Scaled (d*(d*d)) (3*T+n+2)
      ((x i : ℝ) * ((∑ j, (P.Q i j : ℝ) * x j) - 2 * P.b i)) := by
    have a : Scaled (d*d) (2*T+n+1) (∑ j, (P.Q i j : ℝ) * x j) := by
      refine (Scaled.sum (s := univ) (card_univ.le)
        (fun j => (h (.inl (i,j))).mul (h (.inr (.inr (.inl j)))))).mono ?_
      unfold T n; omega
    have b : Scaled (d*d) (2*T+n+1) (2*(P.b i : ℝ)) :=
      ((h (.inr (.inl i))).twice.pad hd).mono (by unfold T n; omega)
    exact ((h (.inr (.inr (.inl i)))).mul (a.sub b)).mono (by unfold T n; omega)
  have v := Scaled.sum (s := univ) card_univ.le term
  simp only [Program.value,BoxRational.value,Rat.cast_add,Rat.cast_sum,Rat.cast_mul,
    Rat.cast_sub,Rat.cast_ofNat]
  refine ⟨_,(hd.mul (hd.mul hd)).mono (by unfold evalBits; omega),?_⟩
  exact (v.add (((h (.inr (.inr (.inr ())))).pad (hd.mul hd)).mono
    (by unfold T n; omega))).mono (by unfold T n evalBits; omega)

variable [Fintype I] [Fintype K] [DecidableEq I]

/-- The certificate exponent is independent of the dimensions. The input
parameter k can be the maximum binary length of any rational entry. -/
theorem equality_witness (Q : I → I → ℚ) (b lo hi fee : I → ℚ)
    (E : Rows I K) (symm : ∀ i j, Q i j = Q j i) (psd : BoxRational.PSD Q)
    (hQ : ∀ i j, Small k (Q i j)) (hb : ∀ i, Small k (b i))
    (hl : ∀ i, Small k (lo i)) (hu : ∀ i, Small k (hi i)) (hf : ∀ i, Small k (fee i))
    (hL : ∀ j i, Small k (E.lhs j i)) (hR : ∀ j, Small k (E.rhs j))
    (M : Finset I) (r : ℚ)
    (yes : ∃ y : I → ℝ, (∀ j, (∑ i, (E.lhs j i : ℝ) * y i) = (E.rhs j : ℝ)) ∧
      (∀ i, y i ∈ Set.Icc (if i ∈ M then (lo i : ℝ) else 0)
        (if i ∈ M then (hi i : ℝ) else 0)) ∧
      BoxRational.cost Q b y + ∑ i ∈ M, (fee i : ℝ) ≤ (r : ℝ)) :
    let n := Fintype.card I
    ∃ x : I → ℚ, (∀ j, (∑ i, E.lhs j i * x i) = E.rhs j) ∧
      (∀ i, x i ∈ Set.Icc (if i ∈ M then lo i else 0) (if i ∈ M then hi i else 0)) ∧
      BoxRational.value Q b x + ∑ i ∈ M, fee i ≤ r ∧
      ∀ i, Small (qpBits (Fintype.card K+Fintype.card K+(n+n)) n (maskBits n k)) (x i) := by
  intro n
  let A : Rows I Empty := ⟨Empty.elim,Empty.elim⟩
  let P : Program I (Empty ⊕ K ⊕ K) := ⟨A.withEqualities E,Q,b,0⟩
  let B := P.mask id lo hi fee M
  have base : ProgramSize P k := by
    refine ⟨?_,?_,hQ,hb,by simpa [P] using (Small.zero (k := k))⟩
    · rintro (_|j|j) i
      · contradiction
      · exact hL _ _
      · simpa [P,Rows.withEqualities] using (hL j i).neg
    · rintro (_|j|j)
      · contradiction
      · exact hR _
      · simpa [P,Rows.withEqualities] using (hR j).neg
  have size := base.mask id hl hu hf M
  have bound : Bornology.IsBounded B.rows.domain :=
    P.mask_bounded id lo hi fee M (fun i => Or.inr ⟨i,rfl⟩)
  have mem (y : I → ℝ) : y ∈ B.rows.domain ↔
      (∀ j, (∑ i, (E.lhs j i : ℝ) * y i) = (E.rhs j : ℝ)) ∧
      ∀ i, y i ∈ Set.Icc (if i ∈ M then (lo i : ℝ) else 0)
        (if i ∈ M then (hi i : ℝ) else 0) := by
    rw [show B = P.mask id lo hi fee M from rfl, Program.mask_domain]
    change (_ ∈ (A.withEqualities E).domain ∧ _) ↔ _
    rw [Rows.mem_withEqualities]
    simp [Rows.domain]
  obtain ⟨y,hy,box,le⟩ := yes
  obtain ⟨x,hx,hw,hs⟩ := (size.threshold symm psd bound r).mp
    ⟨y,(mem _).mpr ⟨hy,box⟩,by simpa [P,Program.mask,Program.eval] using le⟩
  have h := mem (fun i => (x i : ℝ))
  rw [Rows.mem_domain] at h
  simp only [Rows.slack_cast,Rat.cast_nonneg] at h
  have xok := h.mp hx
  simp only [Set.mem_Icc,← Rat.cast_mul,← Rat.cast_sum,Rat.cast_inj,← Rat.cast_zero (α := ℝ),
    ← apply_ite (Rat.cast : ℚ → ℝ),Rat.cast_le] at xok
  exact ⟨x,xok.1,xok.2,by simpa [Program.value,Program.mask,P] using hw,
    by simpa only [n,Fintype.card_sum,Fintype.card_empty,zero_add] using hs⟩

end Minlp.ActivationWork
