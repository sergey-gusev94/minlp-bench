module

public import Minlp.ActivationWorkSlabs

@[expose] public section

/-!
# Sizes of the rational inputs to algebraic comparisons

Represent a location as the sum of two expressions c + k sqrt(d).
All comparisons therefore involve at most four square roots, including
the tests between a crossing and a slab index. No precision parameter
for rational gap samples occurs in the bound.
-/

noncomputable section
namespace Minlp.ActivationWork
open Finset ActivationCovers.Regions
open Line

variable {k l N : ℕ}

theorem Small.quot {x y : ℝ} (hx : Small k x) (hy : Small k y) :
    Small (k+k) (x/y) := by
  by_cases h : y = 0
  · rw [h,div_zero]
    exact Small.zero
  exact hx.div hy h

theorem Small.integer {z : ℤ} (h : |z| ≤ 2^k) : Small k (z : ℝ) :=
  ⟨1,⟨one_ne_zero,by rw [abs_one]; exact one_le_pow₀ (by decide)⟩,z,by simp,h⟩

structure RootSize (r : Root) (k : ℕ) : Prop where
  c : Small k r.c
  coeff : Small k r.k
  rad : Small k r.d

theorem RootSize.mono {r : Root} (h : RootSize r k) (le : k ≤ l) : RootSize r l :=
  ⟨h.c.mono le,h.coeff.mono le,h.rad.mono le⟩

theorem RootSize.rational {q : ℚ} (h : Small k q) : RootSize (rat q) k := by
  have z : Small k ((0 : ℚ) : ℝ) := by simpa using (Small.zero (k := k))
  exact ⟨h,z,z⟩

theorem RootSize.scale {q : ℚ} {r : Root} (hr : RootSize r k) (hq : Small k q) :
    RootSize (r.times q) (k+k) :=
  ⟨by simpa [Root.times] using hq.mul hr.c,by simpa [Root.times] using hq.mul hr.coeff,
    hr.rad.mono (Nat.le_add_right _ _)⟩

def LocationSize (p : Location) (k : ℕ) := RootSize p.1 k ∧ RootSize p.2 k

theorem RootSize.single {r : Root} (h : RootSize r k) :
    LocationSize (ActivationCovers.Regions.single r) k :=
  ⟨h,RootSize.rational (by rw [Rat.cast_zero]; exact Small.zero)⟩

/-- Clearing the isolator coefficients gives bounded rational expressions
for either choice of the quadratic root and for the linear case. -/
theorem RootData.radicals {l u : ℚ} {θ : ℝ} (z : RootData k l u θ) :
    RootSize z.code (8*(k+2)+1) := by
  let m := k+2
  have a : Small m ((z.a : ℚ) : ℝ) := by
    rw [Rat.cast_intCast]
    exact (Small.integer z.ha).mono (Nat.le_add_right _ _)
  have b : Small m ((z.b : ℚ) : ℝ) := by
    rw [Rat.cast_intCast]
    exact (Small.integer z.hb).mono (Nat.le_add_right _ _)
  have c : Small m ((z.c : ℚ) : ℝ) := by
    rw [Rat.cast_intCast]
    exact (Small.integer z.hc).mono (Nat.le_add_right _ _)
  have two : Small m 2 := by
    have t := Small.integer (show |(2 : ℤ)| ≤ 2^2 by decide)
    exact_mod_cast t.mono (show 2 ≤ m by omega)
  have four : Small m 4 := by
    have t := Small.integer (show |(4 : ℤ)| ≤ 2^2 by decide)
    exact_mod_cast t.mono (show 2 ≤ m by omega)
  have den := two.mul a
  have hc := (b.neg.mono (Nat.le_add_right m m)).quot den
  have hk := (Small.one (k := m+m)).quot den
  have hK := (Small.one (k := m+m)).neg.quot den
  have hd : Small (8*m+1) ((discrim (z.a : ℚ) z.b z.c : ℚ) : ℝ) := by
    have t := (four.mul a).mul (c.mono (Nat.le_add_right m m))
    simp only [discrim,Rat.cast_sub,Rat.cast_mul,Rat.cast_ofNat,sq]
    exact (((b.mul b).mono (m := m+m+(m+m)) (by omega)).sub t).mono (by omega)
  unfold RootData.code recover
  split
  · apply RootSize.rational
    rw [Rat.cast_div,Rat.cast_neg]
    exact (c.neg.quot b).mono (by unfold m; omega)
  · dsimp only
    split
    · refine ⟨?_,?_,hd⟩
      · simp only [plus,Rat.cast_div,Rat.cast_neg,Rat.cast_mul,Rat.cast_ofNat]
        exact hc.mono (by unfold m; omega)
      · simp only [plus,Rat.cast_div,Rat.cast_one,Rat.cast_mul,Rat.cast_ofNat]
        exact hk.mono (by unfold m; omega)
    · refine ⟨?_,?_,hd⟩
      · simp only [minus,Rat.cast_div,Rat.cast_neg,Rat.cast_mul,Rat.cast_ofNat]
        exact hc.mono (by unfold m; omega)
      · simp only [minus,Rat.cast_div,Rat.cast_neg,Rat.cast_one,Rat.cast_mul,Rat.cast_ofNat]
        exact hK.mono (by unfold m; omega)

structure LineSize (i : Line) (k : ℕ) : Prop where
  a : Small k i.a
  b : Small k i.b
  root : RootSize i.t k

def locationBits (k : ℕ) := 16*k+4

namespace LineSize
variable {i j : Line}

theorem slope (hi : LineSize i k) : Small (k+k) i.m := by
  rw [Line.m,Rat.cast_div,Rat.cast_neg]
  exact hi.a.neg.quot hi.b

theorem vertical (hi : LineSize i k) : LocationSize i.vertical (locationBits k) := by
  have f : Small (k+k) ((1/i.a : ℚ) : ℝ) := by
    rw [Rat.cast_div,Rat.cast_one]
    exact Small.one.quot hi.a
  exact (((hi.root.mono (Nat.le_add_right _ _)).scale f).mono (l := locationBits k)
    (by unfold locationBits; omega)).single

theorem intercept (hi : LineSize i k) : LocationSize (ordinate 0 i) (locationBits k) := by
  have f : Small (k+k) ((1/i.b : ℚ) : ℝ) := by
    rw [Rat.cast_div,Rat.cast_one]
    exact Small.one.quot hi.b
  refine ⟨RootSize.rational ?_,((hi.root.mono (Nat.le_add_right _ _)).scale f).mono
    (by unfold locationBits; omega)⟩
  simp only [mul_zero,Rat.cast_zero]
  exact Small.zero

theorem crossing (hi : LineSize i k) (hj : LineSize j k) :
    LocationSize (meet i j) (locationBits k) := by
  have den := hi.slope.sub hj.slope
  have a := (Small.one (k := k)).quot hj.b
  have b := (Small.one (k := k)).neg.quot hi.b
  let m := k+k+(k+k)+1
  have e : k ≤ m+m := by unfold m; omega
  have t : k+k ≤ m := by unfold m; omega
  have ub : m+m+(m+m) ≤ locationBits k := by unfold m locationBits; omega
  constructor
  · apply RootSize.mono _ ub
    apply (hj.root.mono e).scale
    simp only [Rat.cast_div,Rat.cast_one,Rat.cast_sub]
    exact (a.mono t).quot den
  · apply RootSize.mono _ ub
    apply (hi.root.mono e).scale
    simp only [Rat.cast_div,Rat.cast_neg,Rat.cast_one,Rat.cast_sub]
    exact (b.mono t).quot den

theorem events {S : Finset Line} (hs : ∀ i ∈ S, LineSize i k) :
    ∀ z ∈ xList S, LocationSize z (locationBits k) := by
  intro z hz
  rcases mem_union.mp hz with h|h
  · obtain ⟨i,hi,rfl⟩ := mem_image.mp h
    exact (hs _ (mem_filter.mp hi).1).vertical
  obtain ⟨⟨i,j⟩,hij,rfl⟩ := mem_image.mp h
  obtain ⟨hi,hj⟩ := mem_product.mp (mem_filter.mp hij).1
  exact (hs _ (mem_filter.mp hi).1).crossing (hs _ (mem_filter.mp hj).1)

end LineSize
end Minlp.ActivationWork
