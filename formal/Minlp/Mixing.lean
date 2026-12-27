module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Mixing records, exclusive gates and conditional quality hulls

The pointwise hypotheses in the mixing chapter hold at every point in the
acceptance relaxation. A gate keeps the same rounded literal for every
packing row, leakage bound and product specification. The hull rules keep
the stock event attached to its own record.
-/

noncomputable section
namespace Minlp.Mixing
open Finset

variable {I J K : Type*} {x S w β γ G σ : ℝ}

/-- A chosen gate row with its literal, rounded bit and normalized allowances. -/
structure Gate (w : ℝ) where
  z : ℝ
  bit : ℝ
  U : ℝ
  δ : ℝ
  ε : ℝ
  binary : bit = 0 ∨ bit = 1
  near : |z - bit| ≤ δ
  nonneg : 0 ≤ U
  error : 0 ≤ ε
  row : w ≤ U * z + ε

namespace Gate

def leak (g : Gate w) : ℝ := g.U * g.δ + g.ε

theorem leak_nonneg (g : Gate w) : 0 ≤ g.leak :=
  add_nonneg (mul_nonneg g.nonneg ((abs_nonneg _).trans g.near)) g.error

theorem off (g : Gate w) (hb : g.bit = 0) : w ≤ g.leak := by
  have hz := (abs_le.mp g.near).2
  rw [hb, sub_zero] at hz
  exact g.row.trans (add_le_add_left (mul_le_mul_of_nonneg_left hz g.nonneg) _)

/-- A fixed zero upper bound with slack can be treated as an always-off gate. -/
def fixed {e : ℝ} (he : 0 ≤ e) (hw : w ≤ e) : Gate w :=
  ⟨0, 0, 0, 0, e, Or.inl rfl, by simp, le_rfl, he, by simpa⟩

def Packed {v : ℝ} (g : Gate w) (f : Gate v) : Prop :=
  ∃ ε, g.z + f.z ≤ 1 + ε ∧ ε + g.δ + f.δ < 1

theorem packed_off {v : ℝ} {g : Gate w} {f : Gate v} (hp : g.Packed f)
    (hb : g.bit = 1) : f.bit = 0 := by
  obtain ⟨ε, row, margin⟩ := hp
  rcases f.binary with h₀ | h₁
  · exact h₀
  linarith only [row, margin, hb, h₁, (abs_le.mp g.near).1, (abs_le.mp f.near).1]

theorem exclusive {v : ℝ} {g : Gate w} {f : Gate v} (hp : g.Packed f)
    (hw : g.leak < w) : v ≤ f.leak :=
  f.off (packed_off hp (g.binary.resolve_left fun h₀ => hw.not_ge (g.off h₀)))

/-- Normalize the specification on the near-one branch for either sign of a.
The same literal supplies the off-branch leakage. -/
theorem branches (g : Gate w) {a b ρ ε : ℝ} (ha : a ≠ 0) (sign : |a| * σ = a)
    (spec : a * x + b * g.z ≤ ρ + ε) :
    w ≤ g.leak ∨ σ * x ≤ (ρ - b + |b| * g.δ + ε) / |a| := by
  rcases g.binary with hb | hb
  · exact Or.inl (g.off hb)
  right
  rw [le_div_iff₀ (abs_pos.mpr ha), mul_comm, ← mul_assoc, sign]
  have near := g.near
  rw [hb] at near
  have err : -(b * (g.z - 1)) ≤ |b| * g.δ := by
    refine (neg_le_abs _).trans ?_
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left near (abs_nonneg _)
  linarith only [spec, err]

end Gate

/-- Bounds certificate for an affine group. With zero slacks the weight is
nonnegative. Applied to the stock it gives nonnegative padded stock. -/
theorem affine_lower {P : Finset I} {a p b : I → ℝ} {c : ℝ} (hc : 0 ≤ c)
    (ha : ∀ i ∈ P, 0 ≤ a i) (hp : ∀ i ∈ P, -(b i) ≤ p i) :
    -(∑ i ∈ P, a i * b i) ≤ c + ∑ i ∈ P, a i * p i := by
  rw [← sum_neg_distrib]
  refine le_add_of_nonneg_of_le hc (sum_le_sum fun i hi => ?_)
  rw [← mul_neg]
  exact mul_le_mul_of_nonneg_left (hp i hi) (ha i hi)

/-- Flatten the positive members of all other groups into F. The lack of a
constant in these groups is essential in the stock row. The bit implication
comes from `packed_off` or the fixed upper bound. -/
theorem exclusive_lower {P : Finset I} {N : Finset J} {F : Finset K}
    {a p b : I → ℝ} {d o : J → ℝ} {u f : K → ℝ}
    (go : ∀ j, Gate (o j)) (gf : ∀ k, Gate (f k))
    {c ε : ℝ} (hc : 0 ≤ c) (ha : ∀ i ∈ P, 0 ≤ a i)
    (hp : ∀ i ∈ P, -(b i) ≤ p i) (hd : ∀ j ∈ N, 0 ≤ d j)
    (hu : ∀ k ∈ F, 0 ≤ u k)
    (pack : ∀ j ∈ N, ∀ k ∈ F, (go j).bit = 1 → (gf k).bit = 0)
    (weight : G = c + (∑ i ∈ P, a i * p i) - ∑ j ∈ N, d j * o j)
    (stock : -β ≤ S) (balance : |S - (G + ∑ k ∈ F, u k * f k)| ≤ ε) :
    -max (ε + β + ∑ k ∈ F, u k * (gf k).leak)
      ((∑ j ∈ N, d j * (go j).leak) + ∑ i ∈ P, a i * b i) ≤ G := by
  rw [neg_le]
  by_cases allOff : ∀ j ∈ N, (go j).bit = 0
  · refine le_max_of_le_right ?_
    have ho := sum_le_sum fun j hj =>
      mul_le_mul_of_nonneg_left ((go j).off (allOff j hj)) (hd j hj)
    linarith only [ho, weight, affine_lower hc ha hp]
  push Not at allOff
  obtain ⟨j,hj,hb⟩ := allOff
  refine le_max_of_le_left ?_
  have hf := sum_le_sum fun k hk => mul_le_mul_of_nonneg_left
    ((gf k).off (pack j hj k hk ((go j).binary.resolve_left hb))) (hu k hk)
  linarith only [hf, stock, (abs_le.mp balance).2]

/-- With zero leakage the exclusive group is nonnegative, even if its
individual outflows enter with negative coefficients. -/
theorem exclusive_exact {P : Finset I} {N : Finset J} {F : Finset K}
    {a p : I → ℝ} {d o : J → ℝ} {u f : K → ℝ}
    (go : ∀ j, Gate (o j)) (gf : ∀ k, Gate (f k))
    {c : ℝ} (hc : 0 ≤ c) (ha : ∀ i ∈ P, 0 ≤ a i)
    (hp : ∀ i ∈ P, 0 ≤ p i) (hd : ∀ j ∈ N, 0 ≤ d j)
    (hu : ∀ k ∈ F, 0 ≤ u k)
    (pack : ∀ j ∈ N, ∀ k ∈ F, (go j).bit = 1 → (gf k).bit = 0)
    (off : ∀ j ∈ N, (go j).leak = 0) (feed : ∀ k ∈ F, (gf k).leak = 0)
    (weight : G = c + (∑ i ∈ P, a i * p i) - ∑ j ∈ N, d j * o j)
    (stock : 0 ≤ S) (balance : S = G + ∑ k ∈ F, u k * f k) : 0 ≤ G := by
  have cap := exclusive_lower (β := 0) (ε := 0) (b := fun _ => 0) go gf hc ha
    (by simpa using hp) hd hu pack weight (by simpa using stock)
    (by rw [← balance, sub_self, abs_zero])
  rw [sum_eq_zero (s := F) (fun k hk => by rw [feed k hk, mul_zero]),
    sum_eq_zero (s := N) (fun j hj => by rw [off j hj, mul_zero])] at cap
  simpa using cap

/-- The partner bound gives a vanishing witness at zero stock when slacks vanish. -/
theorem partner {P : Finset I} {a p b : I → ℝ} {j : I} (hj : j ∈ P)
    (ha : ∀ i ∈ P, 0 < a i) (hp : ∀ i ∈ P, -(b i) ≤ p i) (hb : 0 ≤ b j)
    (stock : S = ∑ i ∈ P, a i * p i) (pad : β = ∑ i ∈ P, a i * b i) :
    p j ≤ 1 / a j * (S + β) := by
  have hsum := single_le_sum (f := fun i => a i * p i + a i * b i)
    (fun i hi => by
      rw [← mul_add]
      exact mul_nonneg (ha i hi).le (neg_le_iff_add_nonneg.mp (hp i hi))) hj
  rw [sum_add_distrib, ← stock, ← pad] at hsum
  rw [div_mul_eq_mul_div, one_mul, le_div_iff₀ (ha j hj), mul_comm]
  exact (le_add_of_nonneg_right (mul_nonneg (ha j hj).le hb)).trans hsum

/-- Upper bound on a zero-constant group from its positive member witnesses. -/
theorem group_upper {P : Finset I} {N : Finset J} {a p κ η : I → ℝ} {d o b : J → ℝ}
    (ha : ∀ i ∈ P, 0 ≤ a i) (hp : ∀ i ∈ P, p i ≤ κ i * S + η i)
    (hd : ∀ j ∈ N, 0 ≤ d j) (ho : ∀ j ∈ N, -(b j) ≤ o j) :
    (∑ i ∈ P, a i * p i) - ∑ j ∈ N, d j * o j ≤
      (∑ i ∈ P, a i * κ i) * S + ((∑ i ∈ P, a i * η i) + ∑ j ∈ N, d j * b j) := by
  have h₁ := sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hp i hi) (ha i hi)
  simp only [mul_add, ← mul_assoc, sum_add_distrib, ← sum_mul] at h₁
  linarith only [h₁, affine_lower le_rfl hd ho]

/-- Isolating one negative member gives the next quantitative vanishing witness.
The other members' lower-bound slacks remain in the intercept. -/
theorem propagate [DecidableEq J] {P : Finset I} {N : Finset J} {j : J}
    {a p κ η : I → ℝ} {d o b : J → ℝ}
    (hj : j ∈ N) (ha : ∀ i ∈ P, 0 ≤ a i) (hp : ∀ i ∈ P, p i ≤ κ i * S + η i)
    (hd : ∀ k ∈ N, 0 < d k) (ho : ∀ k ∈ N, -(b k) ≤ o k)
    (weight : -γ ≤ (∑ i ∈ P, a i * p i) - ∑ k ∈ N, d k * o k) :
    o j ≤ ((∑ i ∈ P, a i * κ i) / d j) * S +
      (γ + (∑ i ∈ P, a i * η i) + ∑ k ∈ N.erase j, d k * b k) / d j := by
  have h := group_upper ha hp (N := N.erase j)
    (fun k hk => (hd k (mem_of_mem_erase hk)).le) (fun k hk => ho k (mem_of_mem_erase hk))
  rw [← add_sum_erase _ _ hj] at weight
  rw [div_mul_eq_mul_div, ← add_div, le_div_iff₀ (hd j hj)]
  linarith only [weight, h]

/-- When all positive members vanish, the lower bound on a group forces
every negative member to vanish as well. -/
theorem vanish {N : Finset J} {d o : J → ℝ} (hd : ∀ k ∈ N, 0 < d k)
    (ho : ∀ k ∈ N, 0 ≤ o k) (weight : 0 ≤ (0 : ℝ) - ∑ k ∈ N, d k * o k)
    {j : J} (hj : j ∈ N) : o j = 0 := by
  have h := single_le_sum (f := fun k => d k * o k)
    (fun k hk => mul_nonneg (hd k hk).le (ho k hk)) hj
  exact le_antisymm (le_of_mul_le_mul_left (by rw [mul_zero]; linarith) (hd j hj)) (ho j hj)

/-- A positive variable-source weight certifies the upstream event, even
if the weight includes negative members. -/
theorem source_event {P : Finset I} {a p : I → ℝ} (hs : 0 ≤ S)
    (vanishing : ∀ i ∈ P, S = 0 → p i = 0)
    (upper : G ≤ ∑ i ∈ P, a i * p i) (live : 0 < G) : 0 < S := by
  by_contra! h
  have z : (∑ i ∈ P, a i * p i) = 0 :=
    sum_eq_zero fun i hi => by rw [vanishing i hi (le_antisymm h hs), mul_zero]
  exact (live.trans_le upper).ne z.symm

/-- Normalize only the positive weights. Sources of quality zero stay in the sum. -/
theorem live_hull {T : Finset I} {u g : I → ℝ} {H : Set ℝ} (hs : 0 < S)
    (nonneg : ∀ i ∈ T, 0 ≤ g i) (stock : S = ∑ i ∈ T, g i)
    (quality : x * S = ∑ i ∈ T, u i * g i)
    (live : ∀ i ∈ T, 0 < g i → u i ∈ H) : x ∈ convexHull ℝ H := by
  let L := T.filter fun i => 0 < g i
  have sum : ∑ i ∈ L, g i = S :=
    (sum_filter_of_ne fun i hi hn => lt_of_le_of_ne (nonneg i hi) (Ne.symm hn)).trans stock.symm
  have mass : ∑ i ∈ L, g i • u i = x * S := by
    simp only [smul_eq_mul]
    rw [quality]
    calc
      _ = ∑ i ∈ L, u i * g i := sum_congr rfl fun _ _ => mul_comm _ _
      _ = _ := sum_filter_of_ne fun i hi hn => lt_of_le_of_ne (nonneg i hi)
        (fun h => hn (by rw [← h, mul_zero]))
  have hull := L.centerMass_mem_convexHull (w := g) (z := u)
    (fun i hi => nonneg i (mem_filter.mp hi).1) (sum.symm ▸ hs : 0 < ∑ i ∈ L, g i)
    (fun i hi => live i (mem_filter.mp hi).1 (mem_filter.mp hi).2)
  rw [centerMass, sum, mass, smul_eq_mul, mul_left_comm, inv_mul_cancel₀ hs.ne', mul_one] at hull
  exact hull

/-- A finite derivation from declared bounds. Transfer uses the stock event
of the source, while intersection requires a common event. -/
inductive Hull : ℝ → ℝ → Set ℝ → Prop where
  | dead {S x H} : S ≤ 0 → Hull S x H
  | declared {S x H} : x ∈ H → Hull S x H
  | inter {S x A B} : Hull S x A → Hull S x B → Hull S x (A ∩ B)
  | transfer {G S x A} (a : ℝ) : (0 < G → 0 < S) → Hull S x A →
      Hull G (a * x) ((fun z => a * z) '' A)
  | mix {ι : Type} {T : Finset ι} {u g : ι → ℝ} {S x H} :
      (∀ i ∈ T, 0 ≤ g i) → S = ∑ i ∈ T, g i → x * S = ∑ i ∈ T, u i * g i →
      (∀ i ∈ T, Hull (g i) (u i) H) → Hull S x (convexHull ℝ H)
  | enlarge {S x A B} : Hull S x A → A ⊆ B → Hull S x B

theorem Hull.sound {H : Set ℝ} (cert : Hull S x H) : 0 < S → x ∈ H := by
  induction cert with
  | dead h => exact fun hs => False.elim (hs.not_ge h)
  | declared h => exact fun _ => h
  | inter _ _ ha hb => exact fun hs => ⟨ha hs, hb hs⟩
  | transfer a live _ ih => exact fun hg => ⟨_, ih (live hg), rfl⟩
  | mix hn he hr _ ih => exact fun hs => live_hull hs hn he hr ih
  | enlarge _ sub ih => exact fun hs => sub (ih hs)

theorem exact_exclusion {H : Set ℝ} {a b ρ z U : ℝ} (cert : Hull S x H)
    (hs : 0 ≤ S) (hw : 0 ≤ w) (vanishing : S = 0 → w = 0)
    (binary : z = 0 ∨ z = 1) (gate : w ≤ U * z)
    (spec : a * x + b * z ≤ ρ) (miss : ∀ v ∈ H, ρ - b < a * v) : w = 0 := by
  rcases hs.eq_or_lt with hs | hs
  · exact vanishing hs.symm
  rcases binary with rfl | rfl
  · exact le_antisymm (gate.trans (by simp)) hw
  · linarith only [miss x (cert.sound hs), spec]

end Minlp.Mixing
