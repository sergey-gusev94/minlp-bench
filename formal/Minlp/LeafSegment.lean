module

public import Minlp.LeafBoundary
public import Minlp.LeafStation
public import Minlp.FiniteFarkas

@[expose] public section

/-!
# Extension along stationary segments

At the last stationary zero, keep only the leaf movements that lower
the mixed terms as the center increases. The resulting line has zero
constant and linear terms. Testing it at any nonzero step therefore
determines the sign at the target. At the right endpoint we use a
negative step, which is possible because all moving leaves are interior.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set Filter
open scoped Topology

variable {p : Data m} {r : ℝ} {u : X m}

private theorem interval_step {x : ℝ} (hx : x ∈ Icc (0:ℝ) 1) (w : ℝ)
    (hl : x = 0 → 0 ≤ w) (hu : x = 1 → w ≤ 0) :
    ∀ᶠ s in 𝓝[>] (0:ℝ), x + s*w ∈ Icc (0:ℝ) 1 := by
  have h := small_step (1-x) (-w) (sub_nonneg.mpr hx.2)
    (fun he => neg_nonneg.mpr (hu (sub_eq_zero.mp he).symm))
  filter_upwards [small_step x w hx.1 hl, h] with s hs hs'
  exact ⟨hs, by linarith⟩

private theorem feasible_step (hr : r ∈ Icc (0:ℝ) 1) (hu : u ∈ box)
    {t : ℝ} (ht : 1 < t) {v : X m} (hv : v ∈ box)
    (hin : r = 1 → ∀ i, v i ≠ u i → u i ∈ Ioo (0:ℝ) 1) :
    ∃ s : ℝ, s ≠ 0 ∧ r+s*(t-r) ∈ Icc (0:ℝ) 1 ∧
      (fun i => u i + s*(v i-u i)) ∈ box := by
  let σ : ℝ := if r = 1 then -1 else 1
  have hc := interval_step hr (σ*(t-r))
    (fun h => by simp [σ,h,ht.le.trans' zero_le_one])
    (fun h => by simp [σ,h,ht.le])
  have hj : ∀ᶠ s in 𝓝[>] (0:ℝ), ∀ i, u i + s*(σ*(v i-u i)) ∈ Icc (0:ℝ) 1 := by
    apply eventually_all.mpr
    intro i
    by_cases he : v i = u i
    · simp only [he,sub_self,mul_zero,add_zero]
      exact Eventually.of_forall fun _ => ⟨hu.1 i,hu.2 i⟩
    apply interval_step ⟨hu.1 i,hu.2 i⟩
    · intro h
      have e : r ≠ 1 := fun e => (hin e i he).1.ne h.symm
      simp [σ,e,h,show 0 ≤ v i from hv.1 i]
    · intro h
      have e : r ≠ 1 := fun e => (hin e i he).2.ne h
      simp [σ,e,h,show v i ≤ 1 from hv.2 i]
  obtain ⟨s,hs,hs',hs''⟩ :=
    ((eventually_mem_set.mpr self_mem_nhdsWithin).and (hc.and hj)).exists
  refine ⟨s*σ, mul_ne_zero (ne_of_gt hs) (by unfold σ; split <;> simp), ?_, ?_⟩
  · rwa [mul_assoc]
  · simp only [mul_assoc]
    exact ⟨fun i => (hs'' i).1,fun i => (hs'' i).2⟩

private theorem along (h : Stationary p r u) (t s : ℝ) (v : X m)
    (hgrad : ∀ i, grad p r u i * (v i-u i) = 0) :
    val p (r+s*(t-r)) (fun i => u i + s*(v i-u i)) = s^2 * val p t v := by
  have heq : val p (r+s*(t-r)) (fun i => u i + s*(v i-u i)) =
      s^2 * val p t v + (1-s^2)*val p r u +
        (s-s^2)*((t-r)*dt p r u + ∑ i, grad p r u i*(v i-u i)) := by
    have leaf (i : Fin m) :
        l p i*(u i+s*(v i-u i)) + k p i*(r+s*(t-r))*(u i+s*(v i-u i)) +
          d p i*(u i+s*(v i-u i))^2 =
        s^2*(l p i*v i + k p i*t*v i + d p i*v i^2) +
          (1-s^2)*(l p i*u i + k p i*r*u i + d p i*u i^2) +
          (s-s^2)*((t-r)*(k p i*u i) + grad p r u i*(v i-u i)) := by
      unfold grad
      ring
    simp only [val,dt,leaf,Finset.sum_add_distrib,← Finset.mul_sum]
    ring
  simpa only [h.zero,h.slope,hgrad,Finset.sum_const_zero,mul_zero,add_zero] using heq

/-- A tight star quadratic stays nonnegative beyond the upper center bound. -/
theorem Tight.upper (h : Tight p) (t : ℝ) (ht : 1 < t) (y : X m) (hy : y ∈ box) :
    0 ≤ val p t y := by
  obtain ⟨r,u,s⟩ := h.exists_last
  have hin (i : Fin m) := s.inward h i (y i) ⟨hy.1 i,hy.2 i⟩
  let v : X m := fun i => if k p i*(y i-u i) < 0 then y i else u i
  have hv : v ∈ box := by
    have hi (i : Fin m) : v i ∈ Icc (0:ℝ) 1 := by
      unfold v
      split
      · exact ⟨hy.1 i,hy.2 i⟩
      · exact ⟨s.point.1 i,s.point.2 i⟩
    exact ⟨fun i => (hi i).1,fun i => (hi i).2⟩
  have hgrad (i : Fin m) : grad p r u i * (v i-u i) = 0 := by
    unfold v
    split
    next hk => rw [(hin i hk).1,zero_mul]
    next => rw [sub_self,mul_zero]
  have hi : r = 1 → ∀ i, v i ≠ u i → u i ∈ Ioo (0:ℝ) 1 := by
    intro e i he
    by_cases hk : k p i*(y i-u i) < 0
    · exact (hin i hk).2 e
    · exact (he (ite_eq_right hk)).elim
  obtain ⟨z,hz,hc,hj⟩ := feasible_step s.time s.point ht hv hi
  have htest := h.valid _ hc _ hj
  rw [along s.toStationary t z v hgrad] at htest
  refine (nonneg_of_mul_nonneg_right htest (sq_pos_of_ne_zero hz)).trans ?_
  apply add_le_add_right
  apply Finset.sum_le_sum
  intro i _
  unfold v
  split
  · exact le_rfl
  next hk =>
    have g := s.toStationary.grad_nonneg h.valid i (y i) ⟨hy.1 i,hy.2 i⟩
    unfold grad at g
    have mixed := mul_nonneg (sub_nonneg.mpr (s.time.2.trans ht.le)) (not_lt.mp hk)
    linarith only [g,mixed,mul_nonneg (h.d_nonneg i) (sq_nonneg (y i-u i))]

end Minlp.Leaf
