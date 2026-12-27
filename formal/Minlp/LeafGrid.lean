module

public import Minlp.LeafGridDefs
public import Minlp.LeafBasic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum

@[expose] public section

/-!
# Removing dominated tests from a separating quadratic

Three center evaluations and three evaluations per leaf determine the coefficients. Their sum is
therefore positive on every nonzero valid quadratic. Minimize the
moment pairing divided by that sum on the compact unit sphere of
valid quadratics. A test satisfied by the moment vector cannot be
subtracted from a negative minimizer while preserving validity.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set

private abbrev Node (m : ℕ) := Option (Fin m) × Fin 3

private def grid : Node m → ℝ × X m
  | (none,j) => ((j.val : ℝ) / 2, 0)
  | (some i,j) =>
    if j = 0 then (0, Function.update 0 i 1)
    else if j = 1 then (0, Function.update 0 i (1/2))
    else (1, Function.update 0 i 1)

private theorem axis_mem (i : Fin m) (r : ℝ) (h : r ∈ Icc (0:ℝ) 1) :
    Function.update (0 : X m) i r ∈ box := by
  constructor <;> intro j <;> by_cases e : j = i <;> simp [e,h.1,h.2]

private theorem grid_mem (n : Node m) : grid n ∈ cube := by
  rcases n with ⟨_|i,j⟩
  · change ((j.val : ℝ)/2 ∈ Icc (0:ℝ) 1) ∧ (0 : X m) ∈ box
    have h : (j.val : ℝ) ≤ 2 := by exact_mod_cast (show j.val ≤ 2 by omega)
    exact ⟨⟨by positivity,by linarith⟩,le_rfl,zero_le_one⟩
  · simp only [grid]
    split_ifs <;> exact ⟨by norm_num, axis_mem i _ (by norm_num)⟩

private theorem val_zero_leaf (p : Data m) (t : ℝ) :
    val p t 0 = c p + b p*t + a p*t^2 := by simp [val]

private theorem axis_val (p : Data m) (i : Fin m) (r t : ℝ) :
    val p t (Function.update 0 i r) = val p t 0 + (l p i + k p i*t)*r + d p i*r^2 := by
  simp [leaf_update,grad]

private theorem grid_determines {p : Data m}
    (h : ∀ n : Node m, val p (grid n).1 (grid n).2 = 0) : p = 0 := by
  have h0 := h (none,0)
  have h1 := h (none,1)
  have h2 := h (none,2)
  norm_num [grid,val_zero_leaf] at h0 h1 h2
  have hb : b p = 0 := by linarith
  have ha : a p = 0 := by linarith
  have all (i : Fin m) : l p i = 0 ∧ k p i = 0 ∧ d p i = 0 := by
    have g0 := h (some i,0)
    have g1 := h (some i,1)
    have g2 := h (some i,2)
    norm_num [grid, axis_val, val_zero_leaf, h0, hb, ha] at g0 g1 g2
    exact ⟨by linarith, by linarith, by linarith⟩
  exact Prod.ext h0 (Prod.ext hb (Prod.ext ha (Prod.ext (funext fun i => (all i).1)
    (Prod.ext (funext fun i => (all i).2.1) (funext fun i => (all i).2.2)))))

private def weight (p : Data m) := ∑ n : Node m, val p (grid n).1 (grid n).2

private theorem weight_pos {p : Data m} (hv : Valid p) (hn : p ≠ 0) : 0 < weight p := by
  have h (n : Node m) (_ : n ∈ Finset.univ) : 0 ≤ val p (grid n).1 (grid n).2 :=
    hv _ (grid_mem n).1 _ (grid_mem n).2
  apply lt_of_le_of_ne (Finset.sum_nonneg h)
  intro e
  exact hn (grid_determines fun n => (Finset.sum_eq_zero_iff_of_nonneg h).mp e.symm n
    (Finset.mem_univ _))

private def unitValid := Metric.sphere (0 : Data m) 1 ∩ {p | Valid p}

private theorem compact_unit : IsCompact (unitValid (m := m)) := by
  apply (isCompact_sphere _ _).inter_right
  simp only [Valid, ofPred_forall]
  exact isClosed_iInter fun t => isClosed_iInter fun _ =>
    isClosed_iInter fun y => isClosed_iInter fun _ =>
      isClosed_le continuous_const (continuous_eval t y)

private theorem normalize {p : Data m} (hv : Valid p) (hn : p ≠ 0) (z : Data m) :
    ∃ r ∈ unitValid, pair r z / weight r = pair p z / weight p := by
  have hp := norm_pos_iff.mpr hn
  refine ⟨‖p‖⁻¹ • p, ⟨?_,?_⟩,?_⟩
  · rw [Metric.mem_sphere,dist_zero_right,norm_smul,Real.norm_eq_abs,
      abs_of_pos (inv_pos.mpr hp),inv_mul_cancel₀ hp.ne']
  · intro t ht y hy
    rw [val_smul]
    exact mul_nonneg (inv_pos.mpr hp).le (hv _ ht _ hy)
  · simp only [weight,pair_smul,val_smul,← Finset.mul_sum]
    exact mul_div_mul_left _ _ (inv_pos.mpr hp).ne'

private theorem nonzero_of_neg {p z : Data m} (h : pair p z < 0) : p ≠ 0 := by
  intro e
  have : pair p z = 0 := by simp [e,pair,c,b,a,l,k,d]
  exact h.ne this

theorem minimize (z : Data m) (bad : ∃ p, Valid p ∧ pair p z < 0) : ∃ p, Minimal z p := by
  obtain ⟨q,hq,hneg⟩ := bad
  obtain ⟨r,hr,he⟩ := normalize hq (nonzero_of_neg hneg) z
  have hpw (p : Data m) (hp : p ∈ unitValid) : 0 < weight p := by
    apply weight_pos hp.2
    have heq := hp.1
    rw [Metric.mem_sphere,dist_zero_right] at heq
    exact norm_pos_iff.mp (heq.symm ▸ zero_lt_one : 0 < ‖p‖)
  have hw : Continuous (weight (m := m)) := continuous_finsetSum _ fun _ _ => continuous_eval _ _
  obtain ⟨p,hp,hm⟩ := compact_unit.exists_isMinOn ⟨r,hr⟩
    ((continuous_pair z).continuousOn.div hw.continuousOn (fun u hu => (hpw u hu).ne'))
  have hlt : pair p z / weight p < 0 :=
    lt_of_le_of_lt (hm hr) (he.trans_lt (div_neg_of_neg_of_pos hneg
      (weight_pos hq (nonzero_of_neg hneg))))
  have hpneg : pair p z < 0 := by simpa using (div_lt_iff₀ (hpw p hp)).mp hlt
  refine ⟨p,hp.2,hpneg,?_⟩
  rintro v hv hvz hvn ⟨ε,hε,hdom⟩
  have valid : Valid (p - ε • v) := by
    intro t ht y hy
    rw [val_sub,val_smul]
    exact sub_nonneg.mpr (hdom _ ht _ hy)
  have le : pair (p - ε • v) z ≤ pair p z := by
    rw [pair_sub,pair_smul]
    exact sub_le_self _ (mul_nonneg hε.le hvz)
  have hn := nonzero_of_neg (le.trans_lt hpneg)
  obtain ⟨s,hs,es⟩ := normalize valid hn z
  have ge : pair p z / weight p ≤ pair (p - ε • v) z / weight (p - ε • v) :=
    (hm hs).trans_eq es
  have lt : weight (p - ε • v) < weight p := by
    simp only [weight,val_sub,val_smul,Finset.sum_sub_distrib,← Finset.mul_sum]
    exact sub_lt_self _ (mul_pos hε (weight_pos hv hvn))
  exact (not_lt_of_ge ((div_le_div_iff₀ (hpw p hp) (weight_pos valid hn)).mp ge))
    ((mul_le_mul_of_nonneg_right le (hpw p hp).le).trans_lt
      (mul_lt_mul_of_neg_left lt hpneg))

end Minlp.Leaf
