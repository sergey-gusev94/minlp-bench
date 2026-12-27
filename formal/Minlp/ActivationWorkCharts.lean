module

public import Minlp.ActivationWorkBits

@[expose] public section

/-!
# Bit sizes of candidates, tests and comparisons

Use six integer evaluations to recover the lifted coefficients, including
the mixed term. Shared integer scales prevent a sum over a block from
multiplying denominators repeatedly.
-/

noncomputable section

namespace Minlp.ActivationWork
open Finset ActivationCharts ActivationCovers ActivationCovers.Components

variable {I : Type*} [Fintype I] {N k : ℕ} {d : ℤ}

def Grid (h : Plane) := ∀ i, h i = 0 ∨ h i = 1 ∨ h i = -1

theorem Grid.mul {h : Plane} (hh : Grid h) (i : Fin 2) {x : ℝ}
    (hx : Scaled d k x) : Scaled d k (x * h i) := by
  rcases hh i with he|he|he
  · simpa [he] using (Scaled.zero (d := d) (k := k))
  · simpa [he] using hx
  · simpa [he] using hx.neg

/-- Entry heights after clearing one input denominator. The field is
needed only on the small grid used for interpolation. -/
structure Input (P : ActivationCharts.Block I) (d : ℤ) (N : ℕ) : Prop where
  den : Den d N
  size : Fintype.card I ≤ N
  q : ∀ i j, Scaled d (2*N) (P.Q i j)
  lo : ∀ i, Scaled d (2*N) (P.lo i)
  hi : ∀ i, Scaled d (2*N) (P.hi i)
  fee : ∀ i, Scaled d (2*N) (P.c i)
  field : ∀ h, Grid h → ∀ i, Scaled d (2*(N+1)) (P.p i h)

def RowSize (r : Row 5) (k : ℕ) :=
  ∃ d, Den d k ∧ (∀ i, Scaled d k (r.slope i)) ∧ Scaled d k r.intercept

def ChartSize {m : ℕ} (a : Chart 5 m) (k : ℕ) :=
  RowSize a.cost k ∧ ∀ j, RowSize (a.test j) k

theorem RowSize.mono {r : Row 5} {j : ℕ} (hr : RowSize r k) (hle : k ≤ j) :
    RowSize r j := by
  obtain ⟨e,he,hs,hi⟩ := hr
  exact ⟨e,he.mono hle,fun l => (hs l).mono hle,hi.mono hle⟩

theorem RowSize.diff {r s : Row 5} (hr : RowSize r k) (hs : RowSize s k) :
    RowSize ⟨r.slope - s.slope, r.intercept - s.intercept⟩ (k+k+1) := by
  obtain ⟨e,he,es,ei⟩ := hr
  obtain ⟨f,hf,fs,fi⟩ := hs
  exact ⟨e*f,(he.mul hf).mono (Nat.le_succ _),fun l =>
    ((es l).pad hf).sub ((fs l).padLeft he), (ei.pad hf).sub (fi.padLeft he)⟩

private theorem halve {a : ℝ} (ha : Scaled d k (2*a)) : Scaled (2*d) k a := by
  obtain ⟨b,hb,hle⟩ := ha
  refine ⟨b,?_,hle⟩
  push_cast
  rw [← hb]
  ring

/-- The explicit evaluation points fix all six coefficients on the lift. -/
theorem interpolate {r : Row 5} (hd : Den d k)
    (he : ∀ h, Grid h → Scaled d k (r.eval (lift h))) : RowSize r (k+3) := by
  let f (x y : ℝ) := r.eval (lift ![x,y])
  have h0 : Scaled d k (f 0 0) := he _ (by intro i; fin_cases i <;> simp)
  have hx : Scaled d k (f 1 0) := he _ (by intro i; fin_cases i <;> simp)
  have hy : Scaled d k (f 0 1) := he _ (by intro i; fin_cases i <;> simp)
  have hX : Scaled d k (f (-1) 0) := he _ (by intro i; fin_cases i <;> simp)
  have hY : Scaled d k (f 0 (-1)) := he _ (by intro i; fin_cases i <;> simp)
  have hm : Scaled d k (f 1 1) := he _ (by intro i; fin_cases i <;> simp)
  have form (x y) : f x y = r.slope 0 * x + r.slope 1 * y + r.slope 2 * x^2 +
      r.slope 3 * (x*y) + r.slope 4 * y^2 + r.intercept := by
    simp [f, Row.eval, lift, score, Fin.sum_univ_succ, add_assoc]
  have h2 : Den 2 1 := by unfold Den; decide
  refine ⟨2*d,(h2.mul hd).mono (by omega),?_,?_⟩
  · intro i
    apply halve
    fin_cases i
    · change Scaled d (k+3) (2*r.slope 0)
      rw [show 2*r.slope 0 = f 1 0 - f (-1) 0 by simp [form]; ring]
      exact (hx.sub hX).mono (by omega)
    · change Scaled d (k+3) (2*r.slope 1)
      rw [show 2*r.slope 1 = f 0 1 - f 0 (-1) by simp [form]; ring]
      exact (hy.sub hY).mono (by omega)
    · change Scaled d (k+3) (2*r.slope 2)
      rw [show 2*r.slope 2 = f 1 0 + f (-1) 0 - 2 * f 0 0 by simp [form]; ring]
      exact ((hx.add hX).sub h0.twice).mono (by omega)
    · change Scaled d (k+3) (2*r.slope 3)
      rw [show 2*r.slope 3 = 2 * ((f 1 1 + f 0 0) - (f 1 0 + f 0 1)) by simp [form]; ring]
      exact ((hm.add h0).sub (hx.add hy)).twice
    · change Scaled d (k+3) (2*r.slope 4)
      rw [show 2*r.slope 4 = f 0 1 + f 0 (-1) - 2 * f 0 0 by simp [form]; ring]
      exact ((hy.add hY).sub h0.twice).mono (by omega)
  · have h : f 0 0 = r.intercept := by simp [form]
    rw [← h]
    exact (h0.padLeft h2).mono (by omega)

namespace Input
variable [DecidableEq I] {P : ActivationCharts.Block I}

theorem candidates (hP : Input P d N) (s : P.Description) :
    ∃ e, Den e (3*(N+1)^2) ∧ ∀ h, Grid h → ∀ i,
      Scaled e (3*(N+1)^2) (P.candidate s h i) := by
  have ha (i j) : Scaled d (2*(N+1)) (P.matrix s.val i j) := by
    simp only [Block.matrix, Matrix.of_apply, apply_ite Rat.cast, Rat.cast_one, Rat.cast_zero]
    split
    · exact (hP.q _ _).mono (by omega)
    split
    · exact hP.den.one.mono (by omega)
    · exact Scaled.zero
  have hb (h : {x // Grid x}) (i) : Scaled d (2*(N+1)) (P.rhs s.val h i) := by
    unfold Block.rhs
    split
    · exact hP.field _ h.property _
    cases (s.val i) <;> simp only [Status.fixed, Rat.cast_zero]
    · exact Scaled.zero
    · exact (hP.lo _).mono (by omega)
    · exact Scaled.zero
    · exact (hP.hi _).mono (by omega)
  obtain ⟨e,he,h⟩ := systems hP.size hP.den _ s.property ha
    (fun h : {x // Grid x} => P.rhs s.val h) hb
  exact ⟨e,he,fun x hx => h ⟨x,hx⟩⟩

theorem samples (hP : Input P d N) (s : P.Description) :
    ∃ e, Den e (13*(N+1)^2) ∧ ∀ h, Grid h →
      (∀ i j, Scaled e (13*(N+1)^2) (P.test s h i j)) ∧
      Scaled e (13*(N+1)^2) (P.objective h (Block.mask s.val) (P.candidate s h)) := by
  obtain ⟨e,he,hx⟩ := hP.candidates s
  have hN : N+1 ≤ (N+1)^2 := by nlinarith
  refine ⟨d*e*e, ((hP.den.mul he).mul he).mono (by omega), ?_⟩
  intro h hh
  have resp (i : I) : Scaled (d*e) (6*(N+1)^2)
      (∑ j, (P.Q i j : ℝ) * P.candidate s h j) :=
    (Scaled.sum (s := univ) (card_univ.trans_le hP.size)
      (fun j => (hP.q i j).mul (hx h hh j))).mono (by omega)
  have field (i : I) : Scaled (d*e) (6*(N+1)^2) (P.p i h) :=
    ((hP.field h hh i).pad he).mono (by omega)
  have grad (i : I) : Scaled (d*e) (6*(N+1)^2+1) (P.grad h (P.candidate s h) i) :=
    (resp i).sub (field i)
  constructor
  · intro i j
    have lo := ((hP.lo i).pad he).mono (m := 6*(N+1)^2) (by omega)
    have hi := ((hP.hi i).pad he).mono (m := 6*(N+1)^2) (by omega)
    have x := ((hx h hh i).padLeft hP.den).mono (m := 6*(N+1)^2) (by omega)
    suffices ht : Scaled (d*e) (6*(N+1)^2+1) (P.test s h i j) from
      (ht.pad he).mono (by omega)
    unfold Block.test
    cases s.val i <;> simp only [Status.test]
    · exact Scaled.zero
    · split
      · exact Scaled.zero
      · exact grad i
    · split
      · exact hi.sub x
      · exact x.sub lo
    · split
      · exact Scaled.zero
      · exact (grad i).neg
  · have term (i : I) : Scaled (d*e*e) (11*(N+1)^2)
        (P.candidate s h i * ((∑ j, (P.Q i j : ℝ) * P.candidate s h j) - 2 * P.p i h)) := by
      rw [mul_comm (P.candidate s h i)]
      exact ((((resp i).mono (m := 6*(N+1)^2+1) (Nat.le_succ _)).sub (field i).twice).mul
        (hx h hh i)).mono (by omega)
    have ht := (Scaled.sum (s := univ) (card_univ.trans_le hP.size) term).mono
      (m := 12*(N+1)^2) (by omega)
    have hc := Scaled.sum ((card_le_univ (Block.mask s.val)).trans hP.size) hP.fee
    rw [Block.objective, Rat.cast_sum]
    exact (ht.add (((hc.pad he).pad he).mono (by omega))).mono (by omega)

end Input
end Minlp.ActivationWork
