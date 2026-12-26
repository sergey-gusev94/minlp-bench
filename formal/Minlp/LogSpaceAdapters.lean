module

public import Minlp.LogSpace
public import Minlp.LogSpaceTables

@[expose] public section

/-!
# Residual allowances and the common logarithmic lift

These inequalities use the evaluation enclosures in the appendix of
`log-space-monomials` as hypotheses. In particular the checked values may
differ from the stored values. The physical objective is retained.
-/

namespace Minlp.LogSpace
noncomputable section
open Real Finset FiniteLog

/-- The direct row uses l = 1 - β, h = 1 + β. A rewritten row can have a
different multiplier on each side. No upper bound on either term is needed. -/
theorem denominator {P m P₀ m₀ A l h : ℝ} (hl : 0 < l) (hh : 0 < h)
    (hA : 0 ≤ A) (hP : 0 < P) (hp : P₀ ≤ P) (hm : m₀ ≤ m)
    (ha : l * P ≤ h * m + A) (hd : 0 < max m₀ ((l * P₀ - A) / h)) :
    let d := max m₀ ((l * P₀ - A) / h)
    d ≤ m ∧ log (P / m) ≤ log ((h + A / d) / l) := by
  let d := max m₀ ((l * P₀ - A) / h)
  have hdm : d ≤ m := max_le hm ((div_le_iff₀ hh).mpr
    (by linarith only [ha, mul_le_mul_of_nonneg_left hp hl.le]))
  have hm' := hd.trans_le hdm
  refine ⟨hdm, log_le_log (div_pos hP hm') ?_⟩
  rw [le_div_iff₀ hl, div_mul_eq_mul_div]
  apply le_trans _ (add_le_add_right (div_le_div_of_nonneg_left hA hd hdm) h)
  rw [add_div' _ _ _ hm'.ne', div_le_div_iff_of_pos_right hm']
  linarith only [ha]

theorem normalize {P m g G A β : ℝ} (hg : 0 ≤ g) (hG : g ≤ G) (hA : 0 ≤ A)
    (ha : (1 - β) * P ≤ (1 + β) * m + A) :
    (1 - β) * (g * P) ≤ (1 + β) * (g * m) + A * G := by
  linarith only [mul_le_mul_of_nonneg_left ha hg, mul_le_mul_of_nonneg_left hG hA]

/-- A signed hybrid row, after rescaling so the factor on its negative
terms stays below or equal to one. -/
theorem hybrid {P m A β : ℝ} (hb : 0 ≤ β) (hb' : β < 1/2)
    (ha : P - m ≤ A + β * (P + m)) :
    let s := (1 - 2*β)/(1 + β)
    0 < s ∧ (1 - β)*s*P - (1 - 2*β)*m ≤ A*s := by
  let s := (1 - 2*β)/(1 + β)
  have hp : 0 < 1 + β := by linarith
  have hs : 0 < s := div_pos (by linarith) hp
  have he : s*(1 + β) = 1 - 2*β := div_mul_cancel₀ _ hp.ne'
  refine ⟨hs, ?_⟩
  change (1 - β)*s*P - (1 - 2*β)*m ≤ A*s
  linarith only [mul_le_mul_of_nonneg_right ha hs.le, congrArg (fun x => x*m) he]

/-- An equality can tolerate a nonzero residual. The bound accounts for
the unknown magnitude on both sides. -/
theorem definition_error {U V V₀ β b : ℝ} (hV : 0 < V₀) (hV' : V₀ ≤ V)
    (hb : 0 ≤ b) (hβ : 0 ≤ β) (hβ' : β < 1) (he : |U - V| ≤ b + β * (U + V)) :
    |U/V - 1| ≤ (b/V₀ + 2*β) / (1 - β) := by
  have hv := hV.trans_le hV'
  rw [div_sub_one hv.ne']
  have h : |U - V| * (1 - β) ≤ b + 2*β*V := by
    linarith only [he, mul_le_mul_of_nonneg_left (le_abs_self (U - V)) hβ]
  rw [abs_div, abs_of_pos hv, le_div_iff₀ (sub_pos.mpr hβ'), div_mul_eq_mul_div]
  apply le_trans _ (add_le_add_left (div_le_div_of_nonneg_left hb hV hV') (2*β))
  rw [div_add' _ _ _ hv.ne', div_le_div_iff_of_pos_right hv]
  linarith only [h]

theorem log_residual {r q : ℝ} (hr : |r - 1| ≤ q) (hq : q < 1) :
    |log r| ≤ -log (1 - q) := by
  obtain ⟨hl,hu⟩ := abs_le.mp hr
  have hp : 0 < 1 - q := sub_pos.mpr hq
  have hlo : 1 - q ≤ r := by linarith
  refine abs_le.mpr ⟨by simpa using log_le_log hp hlo, ?_⟩
  rw [← log_inv]
  apply log_le_log (hp.trans_le hlo)
  rw [← one_div, le_div_iff₀ hp]
  nlinarith only [mul_le_mul_of_nonneg_right hu hp.le, sq_nonneg q]

/-- Log error at an auxiliary column combines its own definition residual
and the errors in earlier definitions, weighted by the signed exponents. -/
theorem propagate {I : Type*} [Fintype I] (a : I → ℝ) {z z₀ e : I → ℝ}
    (hz : ∀ i, |z i - z₀ i| ≤ e i) {q r w w₀ : ℝ}
    (hr : |r - 1| ≤ q) (hq : q < 1)
    (he : w - w₀ = log r + (value a z - value a z₀)) :
    |w - w₀| ≤ -log (1 - q) + ∑ i, |a i| * e i := by
  rw [he]
  exact (abs_add_le _ _).trans (add_le_add (log_residual hr hq) (value_error a hz))

/-- Transfer a factorable row back to the true variables. The two
enclosures include the matching coefficient margins and the accumulated
auxiliary errors. -/
theorem rewritten {P m P' m' s s₀ b β δ L₁ L₂ : ℝ}
    (hs : 0 < s₀) (hs' : s₀ ≤ s) (hb : 0 ≤ b) (hβ : 0 ≤ β) (hβ' : β < 1)
    (hp : s * ((1 - δ) * exp (-L₁) * P) ≤ P')
    (hm : m' ≤ s * ((1 + δ) * exp L₂ * m))
    (ha : (1 - β)*P' ≤ (1 + β)*m' + b) :
    (1 - β) * (1 - δ) * exp (-L₁) * P ≤ (1 + β) * (1 + δ) * exp L₂ * m + b/s₀ := by
  apply le_trans _ (add_le_add_right (div_le_div_of_nonneg_left hb hs hs') _)
  rw [← sub_le_iff_le_add', le_div_iff₀ (hs.trans_le hs')]
  linarith only [mul_le_mul_of_nonneg_left hp (sub_nonneg.mpr hβ'.le),
    mul_le_mul_of_nonneg_left hm (show 0 ≤ 1 + β by linarith), ha]

/-- The source evaluation error is charged to the entire signed objective.
Here E bounds the aggregate error in the scaled comparison. -/
theorem objective {P M p E τ ε : ℝ} (hp : p ≤ P) (hPM : 0 ≤ P + M)
    (he : 0 ≤ ε) (he' : ε ≤ 1/1000)
    (hE : E ≤ (16*ε/(1 - 16*ε))*(2 + 2*(128*ε))*(P + M)/4 + τ/4) :
    ((1 - 128*ε)*p - (1 + 128*ε)*M)/4 + E ≤ (P - M)/4 + τ/4 := by
  have h : (16*ε/(1 - 16*ε))*(2 + 2*(128*ε)) ≤ 128*ε := by
    rw [div_mul_eq_mul_div, div_le_iff₀ (show 0 < 1 - 16*ε by linarith)]
    nlinarith only [he, mul_le_mul_of_nonneg_right he' he]
  linarith only [hE, mul_le_mul_of_nonneg_right h hPM,
    mul_le_mul_of_nonneg_left hp (show 0 ≤ 1 - 128*ε by linarith)]

/-- An integer coordinate rounded to a positive integer has checked
value at least one. Its stored value still has a positive lower bound. -/
theorem rounded_log {x y δ : ℝ} (hy : 1 ≤ y) (hδ : δ ≤ 1/2) (he : |x - y| ≤ δ) :
    0 < x ∧ |log x - log y| ≤ 2*δ := by
  obtain ⟨hl, hu⟩ := abs_le.mp he
  have hx : 1/2 ≤ x := by linarith
  have hδ' := (abs_nonneg _).trans he
  have upper {p q : ℝ} (hp : 0 < p) (hq : 1/2 ≤ q) (h : p - q ≤ δ) :
      log p - log q ≤ 2*δ := by
    have hq' : 0 < q := by linarith
    rw [← log_div hp.ne' hq'.ne']
    apply (log_le_sub_one_of_pos (div_pos hp hq')).trans
    rw [div_sub_one hq'.ne', div_le_iff₀ hq']
    linarith only [h, mul_le_mul_of_nonneg_left hq hδ']
  have hx' : 0 < x := by linarith
  have hlow := upper (show 0 < y by linarith) hx (by linarith only [hl])
  exact ⟨hx', abs_le.mpr ⟨by linarith only [hlow], upper hx' (by linarith) hu⟩⟩

/-- Take e = 2δ on integer columns and zero on unchanged columns.
The correction multiplies the nonlinear term at the checked point y
before comparing with the original objective at the stored point x. -/
theorem term_minorant {I : Type*} [Fintype I] (m : Atom I) {x y e : I → ℝ}
    (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i)
    (he : ∀ i, |log (x i) - log (y i)| ≤ e i) :
    (1 - ∑ i, |m.power i| * e i) * m.eval y ≤ m.eval x := by
  have ev (z : I → ℝ) (hz : ∀ i, 0 < z i) : m.eval z = exp (m.lin (log ∘ z)) := by
    have h : (fun i => exp ((log ∘ z) i)) = z := funext fun i => exp_log (hz i)
    exact (congrArg m.eval h).symm.trans (m.eval_exp _)
  rw [ev x hx, ev y hy]
  let E := ∑ i, |m.power i| * e i
  have ht : -E + m.lin (log ∘ y) ≤ m.lin (log ∘ x) := by
    have h := (abs_le.mp (value_error m.power (x := log ∘ x) (k := log ∘ y) he)).1
    change -E ≤ value m.power (log ∘ x) - value m.power (log ∘ y) at h
    unfold Atom.lin affine
    unfold value at h
    linarith only [h]
  apply le_trans _ (exp_le_exp.mpr ht)
  rw [exp_add]
  exact mul_le_mul_of_nonneg_right (by linarith only [add_one_le_exp (-E)]) (exp_pos _).le

/-- A GP adapter records separately the lower bounds on the two terms
and the absolute and relative allowances. -/
structure Adapter (I K : Type*) where
  terms : Finset K
  nonempty : terms.Nonempty
  num : K → Atom I
  den : Atom I
  pmin : ℝ
  mmin : ℝ
  l : ℝ
  h : ℝ
  A : ℝ
  lpos : 0 < l
  hpos : 0 < h
  nonneg : 0 ≤ A
  dpos : 0 < max mmin ((l * pmin - A) / h)

def Adapter.slack {I K : Type*} (r : Adapter I K) :=
  log ((r.h + r.A / max r.mmin ((r.l * r.pmin - r.A) / r.h)) / r.l)

variable {I K : Type*} [Fintype I]

def Adapter.accepts (r : Adapter I K) (x : I → ℝ) : Prop :=
  let p := ∑ k ∈ r.terms, (r.num k).eval x
  let m := r.den.eval x
  r.pmin ≤ p ∧ r.mmin ≤ m ∧ r.l * p ≤ r.h * m + r.A

theorem Adapter.contains (r : Adapter I K) {x : I → ℝ} (hx : ∀ i, 0 < x i)
    (ha : r.accepts x) : gp r.terms r.num r.den (log ∘ x) ≤ r.slack := by
  let u := log ∘ x
  have he (m : Atom I) : m.eval x = exp (m.lin u) := by
    have h : (fun i => exp (u i)) = x := funext fun i => exp_log (hx i)
    exact (congrArg m.eval h).symm.trans (m.eval_exp u)
  have hp : 0 < ∑ k ∈ r.terms, (r.num k).eval x := by
    apply sum_pos _ r.nonempty
    intro k _
    rw [he]
    exact exp_pos _
  have hd := (denominator r.lpos r.hpos r.nonneg hp ha.1 ha.2.1 ha.2.2 r.dpos).2
  simp only [he, div_eq_mul_inv, sum_mul] at hd
  simpa only [gp, lse, exp_sub, div_eq_mul_inv, Adapter.slack] using hd

/-- A table has its own finite code type, decoded values, and interprets
one checked coordinate. Taking K to be the direct count domain gives
the ordinary one-hot case. -/
structure CountTable (I K : Type*) where
  column : I
  v : K → ℝ
  radius : ℝ
  floor : ℝ

omit [Fintype I] in
def CountTable.accepts (t : CountTable I K) (x : I → ℝ) (i : K) : Prop :=
  |x t.column - t.v i| ≤ t.radius ∧ t.floor ≤ x t.column ∧
  0 < max (t.v i - t.radius) t.floor

omit [Fintype I] in
def CountTable.installed [Fintype K] (t : CountTable I K) (x u : I → ℝ) (w : K → ℝ) : Prop :=
  Weights w ∧ |x t.column - value t.v w| ≤ t.radius ∧
  value (fun i => log (max (t.v i - t.radius) t.floor)) w ≤ u t.column ∧
  u t.column ≤ value (fun i => log (t.v i + t.radius)) w

omit [Fintype I] in
theorem CountTable.contains [Fintype K] (t : CountTable I K) (x : I → ℝ) (i : K)
    (h : t.accepts x i) : t.installed x (log ∘ x) (choice i) := by
  obtain ⟨w, hw, rfl, ht⟩ := tube t.v i h.1 h.2.1 h.2.2
  exact ⟨hw, ht⟩

/-- Projection of the augmented feasible set, paired with the unchanged
physical objective. The point X includes all stored and checked values.
Every table selects its interpreted code and every added row sees the same
identity lift. Extra rows can include valid log bounds, hybrid inequalities,
objective comparisons or constraints on the interpreted bits. -/
theorem additive {X C R : Type*} {D : C → Type*} [∀ c, Fintype (D c)]
    (accept : X → Prop) (cost : X → ℝ) (stored checked : X → I → ℝ)
    (r : R → Adapter I K) (t : ∀ c, CountTable I (D c)) (code : X → ∀ c, D c)
    (κ ι : I → ℝ) (extra : X → (I → ℝ) → (∀ c, D c → ℝ) → Prop)
    (hk : ∀ i, 0 ≤ κ i)
    (hx : ∀ x, accept x → ∀ i, 0 < checked x i ∧ checked x i ≤ stored x i + ι i)
    (hr : ∀ x, accept x → ∀ j, (r j).accepts (checked x))
    (ht : ∀ x, accept x → ∀ c, (t c).accepts (checked x) (code x c))
    (ho : ∀ x, accept x → extra x (log ∘ checked x) (fun c => choice (code x c))) :
    {p : X × ℝ | ∃ u w, accept p.1 ∧ cost p.1 = p.2 ∧
      (∀ i, exp (u i - κ i) ≤ stored p.1 i + ι i) ∧
      (∀ j, gp (r j).terms (r j).num (r j).den u ≤ (r j).slack) ∧
      (∀ c, (t c).installed (checked p.1) u (w c)) ∧ extra p.1 u w} =
    {p : X × ℝ | accept p.1 ∧ cost p.1 = p.2} := by
  ext ⟨x, f⟩
  constructor
  · rintro ⟨u, w, ha, he, _⟩
    exact ⟨ha, he⟩
  · rintro ⟨ha, he⟩
    refine ⟨log ∘ checked x, fun c => choice (code x c), ha, he, fun i => ?_,
      fun j => (r j).contains (fun i => (hx x ha i).1) (hr x ha j),
      fun c => (t c).contains _ _ (ht x ha c), ho x ha⟩
    apply le_trans _ (hx x ha i).2
    exact (le_log_iff_exp_le (hx x ha i).1).mp (sub_le_self _ (hk i))

end
end Minlp.LogSpace
