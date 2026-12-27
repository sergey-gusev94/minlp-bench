module

public import Minlp.FrustratedCycles

@[expose] public section

/-! # Splitting and separating odd masks at lifted LP points -/

noncomputable section
namespace Minlp.Frustrated

open Finset Function

theorem complement (s : Bool) (t : ℝ) : atom s t + atom (!s) t = 1 := by
  cases s <;> simp [atom]

/-- m and n count marked edges on the chord paths. The two smaller odd
rows have additive violations, even at a fractional lift. -/
theorem chords {m n : ℕ} (h : Odd (m+n)) (A B t : ℝ) :
    ∃ b : Bool, Odd (m + b.toNat) ∧ Odd (n + (!b).toNat) ∧
      1-(A+B) = (1-(A+atom b t)) + (1-(B+atom (!b) t)) ∧
      ((1-(A+B))/2 ≤ 1-(A+atom b t) ∨ (1-(A+B))/2 ≤ 1-(B+atom (!b) t)) := by
  obtain ⟨b,hb,hc⟩ : ∃ b : Bool, Odd (m+b.toNat) ∧ Odd (n+(!b).toNat) := by
    rcases h with ⟨k,hk⟩
    by_cases hm : m % 2 = 0
    · exact ⟨true,⟨m/2,by simp; omega⟩,⟨n/2,by simp; omega⟩⟩
    · exact ⟨false,⟨m/2,by simp; omega⟩,⟨n/2,by simp; omega⟩⟩
  refine ⟨b,hb,hc,by linarith only [complement b t],?_⟩
  by_contra! hn
  linarith only [complement b t,hn.1,hn.2]

theorem anchor_triangle (x y p : ℝ) :
    Mc x y p ↔ ∀ a b c : Bool, a ^^ b ^^ c = true →
      1 ≤ atom a x + atom b (dist x y p) + atom c y := by
  constructor
  · rintro ⟨h1,h2,h3,h4⟩ a b c h
    cases a <;> cases b <;> cases c <;> simp [atom,dist] at h ⊢ <;> linarith
  · intro h
    have h1 := h false false true rfl
    have h2 := h false true false rfl
    have h3 := h true false false rfl
    have h4 := h true true true rfl
    simp [atom,dist] at h1 h2 h3 h4
    exact ⟨by linarith,by linarith,by linarith,by linarith⟩

/-- Path from an anchor edge, with parity and accumulated left side. -/
inductive Fan : ℝ → Bool → ℝ → Prop
  | first (x : ℝ) (b : Bool) : Fan x b (atom b x)
  | step {x y p r b} (c : Bool) (prev : Fan x b r) (h : Mc x y p) :
      Fan y (b ^^ c) (r + atom c (dist x y p))

theorem Fan.lower {x : ℝ} {b : Bool} {r : ℝ} (h : Fan x b r) : atom b x ≤ r := by
  induction h with
  | first => exact le_rfl
  | @step x y p r b c _ h ih =>
    have ht := (anchor_triangle x y p).mp h b c (!(b ^^ c))
      (by cases b <;> cases c <;> rfl)
    linarith only [ht,complement (b ^^ c) y,ih]

theorem anchor_cycle {x r : ℝ} {b c : Bool} (h : Fan x b r) (odd : b ^^ c = true) :
    1 ≤ r + atom c x := by
  have hc : c = !b := by cases b <;> cases c <;> simp_all
  rw [hc]
  linarith only [h.lower,complement b x]

theorem ordering {a b c p q r : ℝ} (ab : Mc a b p) (ac : Mc a c q) (bc : Mc b c r)
    {A B C : ℝ} (ha : 0 ≤ A) (hb : 0 ≤ B) (hc : 0 ≤ C) (row : 0 ≤ c+p-q-r) :
    min A (min B C) ≤ A*dist a c q + B*(1-dist a b p) + C*dist b c r := by
  have h1 : 0 ≤ dist a c q := mc_atom ac false
  have h2 : 0 ≤ 1-dist a b p := mc_atom ab true
  have h3 : 0 ≤ dist b c r := mc_atom bc false
  let m := min A (min B C)
  have cost : 1 ≤ dist a c q + (1-dist a b p) + dist b c r := by
    unfold dist
    linarith
  have hm : 0 ≤ m := le_min ha (le_min hb hc)
  have ma : m ≤ A := min_le_left _ _
  have mb : m ≤ B := min_le_of_right_le (min_le_left _ _)
  have mc : m ≤ C := min_le_of_right_le (min_le_right _ _)
  change m ≤ _
  linarith only [mul_le_mul_of_nonneg_left cost hm,mul_le_mul_of_nonneg_right ma h1,
     mul_le_mul_of_nonneg_right mb h2,mul_le_mul_of_nonneg_right mc h3]

theorem ordering_equality {a b c : ℝ} (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1)
    (hc : c = 0 ∨ c = 1) (hl : 0 ≤ a+b-c) (hu : a+b-c ≤ 1) :
    c+a*b-a*c-b*c = 0 := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;> rcases hc with rfl|rfl <;>
    norm_num at *

section Mask
variable {E : Type*} [Fintype E]
variable (t : E → ℝ)

def score (b : E → Bool) := ∑ e, atom (b e) (t e)
def parity (b : E → Bool) := ∏ e, mark (b e)
def nearest (e : E) := decide (1/2 < t e)

theorem parity_pm (b : E → Bool) : parity b = 1 ∨ parity b = -1 := by
  have h : parity b * parity b = 1 := by
    rw [parity, ← prod_mul_distrib]
    exact prod_eq_one fun e _ => by cases b e <;> simp [mark]
  have hz : (parity b - 1)*(parity b + 1) = 0 := by linarith
  rcases mul_eq_zero.mp hz with g|g
  · exact Or.inl (by linarith)
  · exact Or.inr (by linarith)

private theorem nearest_le (x : ℝ) (b : Bool) :
    atom (decide (1/2 < x)) x ≤ atom b x := by
  by_cases h : 1/2 < x <;> cases b <;> simp only [h, decide_true, decide_false] <;> simp [atom] <;> linarith

theorem nearest_score (b : E → Bool) : score t (nearest t) ≤ score t b :=
  sum_le_sum fun e _ => nearest_le (t e) (b e)

variable [DecidableEq E]
def flip (b : E → Bool) (i : E) := update b i (!b i)

theorem parity_flip (b : E → Bool) (i : E) : parity (flip b i) = -parity b := by
  unfold parity
  rw [← mul_prod_erase _ _ (mem_univ i),← mul_prod_erase _ (fun e => mark (b e)) (mem_univ i)]
  have he : ∏ e ∈ univ.erase i, mark (flip b i e) = ∏ e ∈ univ.erase i, mark (b e) :=
    prod_congr rfl fun e h => by rw [flip,update_of_ne (mem_erase.mp h).1]
  rw [he,flip,update_self]
  cases b i <;> simp [mark]

theorem flip_cost (i : E) :
    score t (flip (nearest t) i) = score t (nearest t) + |1-2*t i| := by
  unfold score
  rw [← add_sum_erase _ _ (mem_univ i),
    ← add_sum_erase _ (fun e => atom (nearest t e) (t e)) (mem_univ i)]
  have he : ∑ e ∈ univ.erase i, atom (flip (nearest t) i e) (t e) =
      ∑ e ∈ univ.erase i, atom (nearest t e) (t e) :=
    sum_congr rfl fun e h => by rw [flip,update_of_ne (mem_erase.mp h).1]
  rw [he,flip,update_self]
  by_cases h : 1/2 < t i
  · rw [abs_of_neg (by linarith : 1-2*t i < 0)]
    simp only [nearest,h,decide_true]
    simp [atom]
    ring
  · rw [abs_of_nonneg (by linarith : 0 ≤ 1-2*t i)]
    simp only [nearest,h,decide_false]
    simp [atom]
    ring

/-- Flip one minimum-gap entry exactly when the unconstrained minimum is even. -/
theorem best_mask (i : E) (least : ∀ j, |1-2*t i| ≤ |1-2*t j|) :
    let a := nearest t
    let w := if parity a = -1 then a else flip a i
    parity w = -1 ∧ ∀ b, parity b = -1 → score t w ≤ score t b := by
  intro a w
  by_cases h : parity a = -1
  · simp only [w,ite_eq_left h]
    exact ⟨h,fun b _ => nearest_score t b⟩
  have he := (parity_pm a).resolve_right h
  simp only [w,ite_eq_right h]
  refine ⟨by rw [parity_flip,he],?_⟩
  intro b hb
  obtain ⟨j,hj⟩ : ∃ j, b j ≠ a j := by
    by_contra! hn
    exact h (by rwa [← funext hn])
  calc
    score t (flip a i) ≤ score t (flip a j) := by
      unfold a
      rw [flip_cost,flip_cost]
      exact add_le_add le_rfl (least j)
    _ ≤ score t b := by
      apply sum_le_sum
      intro e _
      by_cases g : e = j
      · subst e
        have heq : b j = !a j := by
          cases h1 : b j <;> cases h2 : a j <;> simp [h1,h2] at hj ⊢
        rw [flip,update_self,← heq]
      · rw [flip,update_of_ne g]
        exact nearest_le _ _

/-- Two violated odd masks would have to differ at exactly one entry. -/
theorem unique_violation (ht : Box t) (a b : E → Bool)
    (pa : parity a = -1) (pb : parity b = -1)
    (ha : score t a < 1) (hb : score t b < 1) : a = b := by
  by_contra h
  obtain ⟨i,hi⟩ := Function.ne_iff.mp h
  have diff (e : E) (he : a e ≠ b e) : atom (a e) (t e) + atom (b e) (t e) = 1 := by
    cases h1 : a e <;> cases h2 : b e <;> simp [h1,h2] at he <;> simp [atom]
  have eq : flip a i = b := by
    funext j
    by_cases hij : j = i
    · subst j
      rw [flip,update_self]
      cases h1 : a i <;> cases h2 : b i <;> simp [h1,h2] at hi ⊢
    rw [flip,update_of_ne hij]
    by_contra hj
    have nn (e : E) (b : Bool) : 0 ≤ atom b (t e) := by
      cases b
      · exact (ht e).1
      · exact sub_nonneg.mpr (ht e).2
    have hh := sum_le_sum_of_subset_of_nonneg (f := fun e => atom (a e) (t e)+atom (b e) (t e))
      (subset_univ ({j,i} : Finset E)) (fun e _ _ => add_nonneg (nn e _) (nn e _))
    rw [sum_insert (by simpa using hij),sum_singleton,diff i hi,diff j hj,
      sum_add_distrib] at hh
    unfold score at ha hb
    linarith
  have hh := parity_flip a i
  rw [eq,pa,pb] at hh
  norm_num at hh

end Mask

/-- Least two-edge costs of either parity. -/
def two (d e : ℝ) (b : Bool) :=
  if b then min (1-d+e) (1+d-e) else min (d+e) (2-d-e)

theorem two_exact (d e : ℝ) (b : Bool) :
    two d e b = min (atom false d + atom b e) (atom true d + atom (!b) e) := by
  cases b <;> simp [atom,two]
  · rw [show 2-d-e = 1-d+(1-e) by ring]
  · rw [min_comm,show 1+d-e = d+(1-e) by ring]

/-- Keeping the two cheapest distinct middle vertices for each parity suffices. -/
theorem four_search {I : Type*} (p q : I → ℝ) {a b c d : I}
    (ha : ∀ i, p a ≤ p i) (hb : ∀ i, i ≠ a → p b ≤ p i)
    (hc : ∀ i, q c ≤ q i) (hd : ∀ i, i ≠ c → q d ≤ q i)
    (ab : a ≠ b) (cd : c ≠ d) {i j : I} (hij : i ≠ j) :
    ∃ u ∈ ({a,b} : Set I), ∃ v ∈ ({c,d} : Set I), u ≠ v ∧ p u + q v ≤ p i + q j := by
  by_cases h : a = c
  · subst c
    by_cases e : i = a
    · subst i
      exact ⟨a,by simp,d,by simp,cd,add_le_add le_rfl (hd j hij.symm)⟩
    · exact ⟨b,by simp,a,by simp,ab.symm,add_le_add (hb i e) (hc j)⟩
  · exact ⟨a,by simp,c,by simp,h,add_le_add (ha i) (hc j)⟩



/-- Resolve complemented product operands before aggregating the row.
The two linear signs each have magnitude one, the product sign has
magnitude two, and the change of constant is even. -/
theorem resolve (a b : Bool) (x y p : ℝ) :
    dist x y (x*y + mark a * mark b * (p-atom a x * atom b y)) =
      2 * (if a && b then 1 else 0) + mark b*x + mark a*y - 2 * mark a * mark b * p := by
  cases a <;> cases b <;> simp [atom,dist,mark] <;> ring

/-- For any two signed appearances of a vertex, and any product column
whose operands may both be complemented, the halved coefficients are
unit integers or zero. -/
theorem halved (a b c d e : Bool) :
    let u := (mark a+mark b)/2
    let v := -(mark c * mark d * mark e)
    (u = -1 ∨ u = 0 ∨ u = 1) ∧ (v = -1 ∨ v = 1) := by
  constructor
  · cases a <;> cases b <;> norm_num [mark]
  · cases c <;> cases d <;> cases e <;> norm_num [mark]

theorem halved_side {n : ℕ} (h : Odd n) (k : ℤ) :
    ∃ z : ℤ, (1-(n : ℤ)-2*k) = 2*z := by
  obtain ⟨j,hj⟩ := h
  exact ⟨-(j : ℤ)-k,by omega⟩

end Minlp.Frustrated
