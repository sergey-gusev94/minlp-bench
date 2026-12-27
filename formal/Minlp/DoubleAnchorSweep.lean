module

public import Minlp.DoubleAnchorBase
public import Minlp.Quadratic

@[expose] public section

/-!
# Rational tests for the mixed square and reciprocal bounds

Each cell starts at the left endpoint or an atom. The coefficients use the
four prefix and suffix moments. Endpoints and a possible rational vertex
suffice for the whole closed cell, including atoms on either boundary.
-/

namespace Minlp.DoubleAnchor.Sweep

open AnchorEnvelope Finset Set
noncomputable section

variable (S : Finset ℚ) (p : ℚ → ℚ) (a b v t l : ℚ)

def lo := S.filter fun x => x ≤ l
def hi := S.filter fun x => l < x

def mass := ∑ x ∈ S, p x
def moment := ∑ x ∈ S, p x*x
def square := ∑ x ∈ S, p x*x^2
def recip := ∑ x ∈ S, p x/x

def first : Quadratic ℚ :=
  ⟨mass (lo S l) p + a*recip (hi S l) p - a*t,
    2*(a*mass (lo S l) p - moment (lo S l) p),
    v - a*moment (lo S l) p - square (hi S l) p⟩

def second : Quadratic ℚ :=
  ⟨b*t - b*recip (lo S l) p - mass (hi S l) p,
    2*(moment (hi S l) p - b*mass (hi S l) p),
    -v + square (lo S l) p + b*moment (hi S l) p⟩

def nextAtom : ℚ :=
  (insert b (hi S l)).min' (insert_nonempty _ _)

def liftQ (q : Quadratic ℚ) : Quadratic ℝ := ⟨q.a,q.b,q.c⟩

private theorem split_sum (f : ℚ → ℝ) :
    ∑ x ∈ S, f x = (∑ x ∈ lo S l, f x) + ∑ x ∈ hi S l, f x := by
  simpa only [lo,hi,not_le] using (sum_filter_add_sum_filter_not S (fun x => x ≤ l) f).symm

theorem first_slack (ha : 0 < a) {z : ℝ} (hl : a ≤ l)
    (hz : z ∈ Icc (l : ℝ) (nextAtom S b l : ℝ)) :
    (liftQ (first S p a v t l)).eval z =
      v - (a : ℝ)*z^2*t - ∑ x ∈ S, (p x : ℝ)*A a z x := by
  rw [split_sum S l]
  have low (x) (hx : x ∈ lo S l) :
      (p x : ℝ)*A a z x =
      (2*z+a)*(p x*x : ℚ) - (z^2+2*a*z)*(p x : ℝ) := by
    rw [A, ite_eq_left ((Rat.cast_le.mpr (mem_filter.mp hx).2).trans hz.1)]
    push_cast
    ring
  have high (x) (hx : x ∈ hi S l) :
      (p x : ℝ)*A a z x = (p x*x^2 : ℚ) - (a : ℝ)*z^2*(p x/x : ℚ) := by
    have hxz : z ≤ x := hz.2.trans (Rat.cast_le.mpr
      (min'_le (insert b (hi S l)) x (mem_insert_of_mem hx)))
    have hzx : (a : ℝ) ≤ z := (Rat.cast_le.mpr hl).trans hz.1
    have h : A a z x = (x : ℝ)^2-a*z^2/x := by
      rcases hxz.eq_or_lt with rfl | h
      · exact A_eq_mid (Rat.cast_pos.mpr ha) hzx
      · simp [A, not_le.mpr h]
    rw [h]
    push_cast
    ring
  rw [sum_congr rfl low, sum_congr rfl high]
  simp only [liftQ, first, Quadratic.eval, mass, moment, square, recip,
    sum_sub_distrib, ← mul_sum, Rat.cast_add, Rat.cast_sub, Rat.cast_mul,
    Rat.cast_ofNat, Rat.cast_sum]
  ring

theorem second_slack (ha : 0 < a) {z : ℝ} (hl : a ≤ l)
    (hz : z ∈ Icc (l : ℝ) (nextAtom S b l : ℝ)) :
    (liftQ (second S p b v t l)).eval z =
      - (v : ℝ) + (b : ℝ)*z^2*t - ∑ x ∈ S, (p x : ℝ)*B b z x := by
  rw [split_sum S l]
  have low (x) (hx : x ∈ lo S l) :
      (p x : ℝ)*B b z x = -(↑(p x*x^2 : ℚ) : ℝ) + (b : ℝ)*z^2*(p x/x : ℚ) := by
    rw [B, ite_eq_left ((Rat.cast_le.mpr (mem_filter.mp hx).2).trans hz.1)]
    push_cast
    ring
  have high (x) (hx : x ∈ hi S l) :
      (p x : ℝ)*B b z x =
      (-2*z-b)*(p x*x : ℚ) + (z^2+2*b*z)*(p x : ℝ) := by
    have hxz : z ≤ x := hz.2.trans (Rat.cast_le.mpr
      (min'_le (insert b (hi S l)) x (mem_insert_of_mem hx)))
    have hzx : (a : ℝ) ≤ z := (Rat.cast_le.mpr hl).trans hz.1
    have hzb : z ≤ b := hz.2.trans (Rat.cast_le.mpr (min'_le _ _ (mem_insert_self _ _)))
    have h : B b z x = (-2*z-b)*x+z^2+2*b*z := by
      rcases hxz.eq_or_lt with rfl | h
      · exact B_eq_mid ((Rat.cast_pos.mpr ha).trans_le hzx) hzb
      · simp [B, not_le.mpr h]
    rw [h]
    push_cast
    ring
  rw [sum_congr rfl low, sum_congr rfl high]
  simp only [liftQ, second, Quadratic.eval, mass, moment, square, recip,
    sum_add_distrib, sum_neg_distrib, ← mul_sum, Rat.cast_add, Rat.cast_sub,
    Rat.cast_mul, Rat.cast_neg, Rat.cast_ofNat, Rat.cast_sum]
  ring

/-- At most three rational arguments per quadratic, including both endpoints. -/
def probes (l u : ℚ) (q : Quadratic ℚ) : Finset ℚ :=
  if 0 < q.a ∧ l ≤ q.vertex ∧ q.vertex ≤ u then {l, u, q.vertex} else {l, u}

theorem probes_card (l u : ℚ) (q : Quadratic ℚ) : (probes l u q).card ≤ 3 := by
  unfold probes
  split
  · apply (card_insert_le _ _).trans
    apply Nat.succ_le_succ
    simpa using (card_insert_le u ({q.vertex} : Finset ℚ))
  · exact (card_insert_le l ({u} : Finset ℚ)).trans (by simp)

private theorem probe_mem {u x : ℚ} {q : Quadratic ℚ} (hlu : l ≤ u)
    (h : x ∈ probes l u q) : (x : ℝ) ∈ Icc (l : ℝ) (u : ℝ) := by
  simp only [probes] at h
  split at h
  · next hh =>
    simp only [Finset.mem_insert,Finset.mem_singleton] at h
    rcases h with rfl|rfl|rfl <;> simp [hlu,hh.2.1,hh.2.2]
  · simp only [Finset.mem_insert,Finset.mem_singleton] at h
    rcases h with rfl|rfl <;> simp [hlu]

private theorem lift_eval (q : Quadratic ℚ) (x : ℚ) :
    (liftQ q).eval (x : ℝ) = ↑(q.eval x) := by
  simp [liftQ, Quadratic.eval]

theorem probes_exact {u : ℚ} (hlu : l ≤ u) (q : Quadratic ℚ) :
    (∀ x ∈ probes l u q, 0 ≤ q.eval x) ↔
    ∀ x ∈ Icc (l : ℝ) (u : ℝ), 0 ≤ (liftQ q).eval x := by
  constructor
  · intro h
    rw [Quadratic.lower_Icc_iff _ (Rat.cast_le.mpr hlu)]
    have nonneg (x) (hx : x ∈ probes l u q) : 0 ≤ (liftQ q).eval (x : ℝ) := by
      rw [lift_eval]
      exact Rat.cast_nonneg.mpr (h _ hx)
    refine ⟨nonneg _ (by unfold probes; split <;> simp),
      nonneg _ (by unfold probes; split <;> simp), ?_⟩
    have hv : (liftQ q).vertex = (q.vertex : ℝ) := by simp [liftQ, Quadratic.vertex]
    rw [hv]
    intro ha hx
    apply nonneg
    have hi : 0 < q.a ∧ l ≤ q.vertex ∧ q.vertex ≤ u :=
      ⟨Rat.cast_pos.mp ha, Rat.cast_le.mp hx.1, Rat.cast_le.mp hx.2⟩
    simp [probes, hi]
  · intro h x hx
    have := h _ (probe_mem l hlu hx)
    rwa [lift_eval, Rat.cast_nonneg] at this

private theorem next_bounds (hl : l ≤ b) :
    l ≤ nextAtom S b l ∧ nextAtom S b l ≤ b := by
  refine ⟨?_,min'_le (insert b (hi S l)) b (Finset.mem_insert_self _ _)⟩
  have h : nextAtom S b l ∈ insert b (hi S l) := min'_mem _ _
  rcases Finset.mem_insert.mp h with h | h
  · exact hl.trans_eq h.symm
  · exact (mem_filter.mp h).2.le

private theorem cover {z : ℝ} (hz : z ∈ Icc (a : ℝ) (b : ℝ)) :
    ∃ l ∈ insert a S, z ∈ Icc (l : ℝ) (nextAtom S b l : ℝ) := by
  let T := (insert a S).filter fun x : ℚ => (x : ℝ) ≤ z
  have hn : T.Nonempty := ⟨a, mem_filter.mpr ⟨Finset.mem_insert_self _ _, hz.1⟩⟩
  let r := T.max' hn
  obtain ⟨hm,hr⟩ := mem_filter.mp (show r ∈ T from max'_mem _ _)
  refine ⟨r,hm,hr,?_⟩
  have h : nextAtom S b r ∈ insert b (hi S r) := min'_mem _ _
  rcases Finset.mem_insert.mp h with h | h
  · rw [h]; exact hz.2
  obtain ⟨hx,hxr⟩ := mem_filter.mp h
  by_contra! hl
  exact hxr.not_ge (le_max' T _ (mem_filter.mpr ⟨Finset.mem_insert_of_mem hx,hl.le⟩))

/-- Two finite rational tests per cell. -/
def scan : Prop := ∀ x ∈ insert a S,
  (∀ z ∈ probes x (nextAtom S b x) (first S p a v t x), 0 ≤ (first S p a v t x).eval z) ∧
  (∀ z ∈ probes x (nextAtom S b x) (second S p b v t x), 0 ≤ (second S p b v t x).eval z)

theorem scan_iff {μ : Law} (ha : 0 < a) (hab : a ≤ b)
    (hint : ∀ x ∈ S, x ∈ Icc a b)
    (he : ∀ f : ℝ → ℝ, μ.expect f = ∑ x ∈ S, (p x : ℝ)*f x) :
    scan S p a b v t ↔ Tests a b v t μ := by
  have hcell (x) (hx : x ∈ insert a S) : x ∈ Icc a b :=
    (Finset.mem_insert.mp hx).elim (fun h => h.symm ▸ left_mem_Icc.mpr hab) (hint x)
  constructor
  · intro hs z hz
    obtain ⟨x,hx,hz'⟩ := cover S a b hz
    have hi := hcell x hx
    have hu := (next_bounds S b x hi.2).1
    have h₁ := (probes_exact x hu _).mp (hs x hx).1 z hz'
    have h₂ := (probes_exact x hu _).mp (hs x hx).2 z hz'
    rw [first_slack S p a b v t x ha hi.1 hz', sub_nonneg, ← he] at h₁
    rw [second_slack S p a b v t x ha hi.1 hz', sub_nonneg, ← he] at h₂
    exact ⟨h₁,h₂⟩
  · intro ht x hx
    have hi := hcell x hx
    have hu := next_bounds S b x hi.2
    have valid (z) (hz : z ∈ Icc (x : ℝ) (nextAtom S b x : ℝ)) :=
      ht z ⟨(Rat.cast_le.mpr hi.1).trans hz.1, hz.2.trans (Rat.cast_le.mpr hu.2)⟩
    rw [probes_exact x hu.1, probes_exact x hu.1]
    constructor
    · intro z hz
      rw [first_slack S p a b v t x ha hi.1 hz, sub_nonneg, ← he]
      exact (valid z hz).1
    · intro z hz
      rw [second_slack S p a b v t x ha hi.1 hz, sub_nonneg, ← he]
      exact (valid z hz).2

/-- A failed scan supplies a rational mixed direction with strict violation. -/
theorem rejected {μ : Law} (ha : 0 < a) (hab : a ≤ b)
    (hint : ∀ x ∈ S, x ∈ Icc a b)
    (he : ∀ f : ℝ → ℝ, μ.expect f = ∑ x ∈ S, (p x : ℝ)*f x)
    (hn : ¬ scan S p a b v t) :
    ∃ z : ℚ, (z : ℝ) ∈ Icc (a : ℝ) (b : ℝ) ∧
      ((v : ℝ)-a*(z : ℝ)^2*t < μ.expect (A a z) ∨
       -(v : ℝ)+b*(z : ℝ)^2*t < μ.expect (B b z)) := by
  unfold scan at hn
  push Not at hn
  obtain ⟨x,hx,hfail⟩ := hn
  have hi : x ∈ Icc a b :=
    (Finset.mem_insert.mp hx).elim (fun h => h.symm ▸ left_mem_Icc.mpr hab) (hint x)
  have hu := next_bounds S b x hi.2
  have valid {z : ℝ} (hz : z ∈ Icc (x : ℝ) (nextAtom S b x : ℝ)) :
      z ∈ Icc (a : ℝ) (b : ℝ) :=
    ⟨(Rat.cast_le.mpr hi.1).trans hz.1, hz.2.trans (Rat.cast_le.mpr hu.2)⟩
  by_cases h : ∀ z ∈ probes x (nextAtom S b x) (first S p a v t x),
      0 ≤ (first S p a v t x).eval z
  · obtain ⟨z,hz,hneg⟩ := hfail h
    have hcell := probe_mem x hu.1 hz
    refine ⟨z,valid hcell,Or.inr ?_⟩
    have eq := second_slack S p a b v t x ha hi.1 hcell
    rw [lift_eval, ← he] at eq
    exact sub_neg.mp (eq.symm.trans_lt (by exact_mod_cast hneg))
  · push Not at h
    obtain ⟨z,hz,hneg⟩ := h
    have hcell := probe_mem x hu.1 hz
    refine ⟨z,valid hcell,Or.inl ?_⟩
    have eq := first_slack S p a b v t x ha hi.1 hcell
    rw [lift_eval, ← he] at eq
    exact sub_neg.mp (eq.symm.trans_lt (by exact_mod_cast hneg))

/-- All four cumulative moments use the same one-atom update. -/
theorem prefix_update {u : ℚ} (hu : u ∈ S) (hlu : l < u) (hn : u = nextAtom S b l)
    (f : ℚ → ℚ) : (∑ x ∈ lo S u, f x) = f u + ∑ x ∈ lo S l, f x := by
  have h : lo S u = insert u (lo S l) := by
    ext x
    simp only [lo,mem_filter,Finset.mem_insert]
    constructor
    · rintro ⟨hx,hu'⟩
      rcases le_or_gt x l with hxl | hxl
      · exact Or.inr ⟨hx,hxl⟩
      · refine Or.inl (hu'.antisymm ?_)
        rw [hn]
        exact min'_le _ _ (Finset.mem_insert_of_mem (mem_filter.mpr ⟨hx,hxl⟩))
    · rintro (rfl|⟨hx,hxl⟩)
      · exact ⟨hu,le_rfl⟩
      · exact ⟨hx,hxl.trans hlu.le⟩
  rw [h,sum_insert (by simp [lo,hlu.not_ge])]

end
end Minlp.DoubleAnchor.Sweep
