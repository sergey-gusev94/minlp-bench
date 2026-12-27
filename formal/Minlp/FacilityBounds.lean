module

public import Mathlib.Analysis.Convex.Slope
public import Mathlib.Analysis.Convex.Jensen
public import Mathlib.Analysis.Convex.SpecificFunctions.Pow
public import Mathlib.Analysis.LocallyConvex.Separation
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Pricing facilities with pooled safety stock

See `report/topics/facility-lagrangian/method.tex`. A smallest minimizer
separates the selected and unselected items strictly in the ratio order.
Comparing its one-item changes by adjacent secants avoids any derivative
assumption at zero. Service-time reduction and pricing use exact reals.
-/

noncomputable section
namespace Minlp.FacilityBounds
open Finset Set

section Pricing

variable {K : Type*} {s : Finset K} {a b : K → ℝ} {G : ℝ → ℝ}

def cost (a b : K → ℝ) (G : ℝ → ℝ) (T : Finset K) : ℝ :=
  (∑ i ∈ T, a i) + G (∑ i ∈ T, b i)

/-- A cut in the sorted negative costs, with zero weights first.
The strict comparison keeps every tied group on the same side. -/
def Prefix (s : Finset K) (a b : K → ℝ) (T : Finset K) : Prop :=
  T ⊆ s ∧ (∀ i ∈ T, a i < 0) ∧
    ∀ i ∈ T, ∀ j ∈ s, j ∉ T → a j < 0 → a i * b j < a j * b i

/-- A least-cardinality minimizer is a prefix, even at zero total variance. -/
theorem pricing (hb : ∀ i ∈ s, 0 ≤ b i) (hc : ConcaveOn ℝ (Ici 0) G)
    (hm : MonotoneOn G (Ici 0)) :
    ∃ T, Prefix s a b T ∧ ∀ U ⊆ s, cost a b G T ≤ cost a b G U := by
  classical
  obtain ⟨R, hR, hr⟩ := s.powerset.exists_min_image (cost a b G)
    ⟨∅, mem_powerset.mpr (empty_subset _)⟩
  let M := s.powerset.filter fun U => cost a b G U = cost a b G R
  obtain ⟨T, hT, ht⟩ := M.exists_min_image Finset.card ⟨R, mem_filter.mpr ⟨hR, rfl⟩⟩
  obtain ⟨hts, he⟩ := mem_filter.mp hT
  have sub := mem_powerset.mp hts
  have opt (U : Finset K) (hu : U ⊆ s) : cost a b G T ≤ cost a b G U :=
    he.le.trans (hr U (mem_powerset.mpr hu))
  have drop (i : K) (hi : i ∈ T) : cost a b G T < cost a b G (T.erase i) := by
    have hsub := (erase_subset i T).trans sub
    apply lt_of_le_of_ne (opt _ hsub)
    intro e
    exact (card_erase_lt_of_mem hi).not_ge
      (ht _ (mem_filter.mpr ⟨mem_powerset.mpr hsub, e.symm.trans he⟩))
  let w := ∑ i ∈ T, b i
  have hw : 0 ≤ w := sum_nonneg fun i hi => hb i (sub hi)
  have remove (i : K) (hi : i ∈ T) :
      0 ≤ w - b i ∧ a i < G (w - b i) - G w := by
    have ha : a i + ∑ j ∈ T.erase i, a j = ∑ j ∈ T, a j := add_sum_erase T a hi
    have hb' : w - b i = ∑ j ∈ T.erase i, b j := by
      dsimp [w]
      rw [← add_sum_erase T b hi, add_sub_cancel_left]
    rw [hb']
    refine ⟨sum_nonneg fun j hj => hb j (sub (mem_erase.mp hj).2), ?_⟩
    have h := drop i hi
    unfold cost at h
    dsimp [w]
    linarith
  refine ⟨T, ⟨sub, ?_, ?_⟩, opt⟩
  · intro i hi
    obtain ⟨hw', hh⟩ := remove i hi
    exact hh.trans_le (sub_nonpos.mpr (hm hw' hw (sub_le_self _ (hb i (sub hi)))))
  intro i hi j hj hj' hjn
  have ins : G w - G (w + b j) ≤ a j := by
    have h := opt (insert j T) (insert_subset hj sub)
    simp only [cost, sum_insert hj'] at h
    rw [add_comm w]
    dsimp [w]
    linarith
  have bj : 0 < b j := (hb j hj).lt_of_ne fun h => by
    rw [← h, add_zero, sub_self] at ins
    exact hjn.not_ge ins
  obtain ⟨hw', hh⟩ := remove i hi
  rcases (hb i (sub hi)).eq_or_lt with h | bi
  · rw [← h, sub_zero, sub_self] at hh
    rw [← h, mul_zero]
    exact mul_neg_of_neg_of_pos hh bj
  have sl := hc.slope_anti_adjacent hw' (add_nonneg hw bj.le)
    (sub_lt_self _ bi) (lt_add_of_pos_right w bj)
  rw [add_sub_cancel_left, sub_sub_cancel] at sl
  have h := (div_le_div_iff₀ bj bi).mp sl
  linarith only [h, mul_lt_mul_of_pos_right hh bj, mul_le_mul_of_nonneg_right ins bi.le]

/-- Any list sorted by cross products, with any fixed tie order, works. -/
theorem Prefix.take [DecidableEq K] {T : Finset K} (h : Prefix s a b T)
    (l : List K) (items : ∀ i, i ∈ l ↔ i ∈ s ∧ a i < 0)
    (sorted : l.Pairwise fun i j => a i * b j ≤ a j * b i) :
    ∃ n ≤ l.length, (l.take n).toFinset = T := by
  have aux (m : List K) (sub : ∀ i ∈ m, i ∈ l)
      (hs : m.Pairwise fun i j => a i * b j ≤ a j * b i) :
      ∃ n ≤ m.length, ∀ i, i ∈ m.take n ↔ i ∈ m ∧ i ∈ T := by
    induction m with
    | nil => exact ⟨0, by simp⟩
    | cons j m ih =>
      obtain ⟨hp, hs'⟩ := List.pairwise_cons.mp hs
      by_cases hj : j ∈ T
      · obtain ⟨n, hn, hn'⟩ := ih (fun i hi => sub i (List.mem_cons_of_mem _ hi)) hs'
        refine ⟨n + 1, Nat.succ_le_succ hn, fun i => ?_⟩
        simp only [List.take_succ_cons, List.mem_cons, hn']
        grind
      · obtain ⟨js, ja⟩ := (items j).mp (sub j (by simp))
        refine ⟨0, Nat.zero_le _, fun i => ?_⟩
        simp only [List.take_zero, List.not_mem_nil, false_iff, List.mem_cons]
        rintro ⟨rfl | hi, hi'⟩
        · exact hj hi'
        · exact (h.2.2 i hi' j js hj ja).not_ge (hp i hi)
  obtain ⟨n, hn, hn'⟩ := aux l (fun _ hi => hi) sorted
  refine ⟨n, hn, ?_⟩
  ext i
  rw [List.mem_toFinset, hn']
  exact ⟨And.right, fun hi => ⟨(items i).mpr ⟨h.1 hi, h.2.1 i hi⟩, hi⟩⟩

/-- A lower evaluation at each prefix for one fixed downward-rounded data set
bounds every subset of the true option. The fixed term includes required items. -/
theorem rounded_pricing {a' b' : K → ℝ} {D c' c : ℝ}
    (ha : ∀ i ∈ s, a' i ≤ a i) (hb : ∀ i ∈ s, 0 ≤ b' i ∧ b' i ≤ b i)
    (hc : ConcaveOn ℝ (Ici 0) G) (hm : MonotoneOn G (Ici 0)) (hcc : c' ≤ c)
    (hD : ∀ T, Prefix s a' b' T → D ≤ c' + cost a' b' G T)
    {U : Finset K} (hu : U ⊆ s) : D ≤ c + cost a b G U := by
  obtain ⟨T, hp, h⟩ := pricing (a := a') (fun i hi => (hb i hi).1) hc hm
  refine (hD _ hp).trans (add_le_add hcc ((h U hu).trans ?_))
  have hw : 0 ≤ ∑ i ∈ U, b' i := sum_nonneg fun i hi => (hb i (hu hi)).1
  have hw' := sum_le_sum (s := U) fun i hi => (hb i (hu hi)).2
  exact add_le_add (sum_le_sum fun i hi => ha i (hu hi)) (hm hw (hw.trans hw') hw')

end Pricing

section Service

variable {K : Type*} {s : Finset K} {a b T σ ℓ : ℝ} {F G : ℝ → ℝ}

/-- A binary triplet forces the product as well as the effective bounds. -/
theorem triplet {z M w w' P : ℝ} (hz : z = 0 ∨ z = 1) (he : w+w' = P)
    (hw : w ∈ Icc 0 (M*z)) (hw' : w' ∈ Icc 0 (M*(1-z))) :
    w = P*z ∧ P ∈ Icc 0 M := by
  rcases hz with rfl | rfl <;> simp only [mul_zero, mul_one, sub_zero, sub_self,
    Set.mem_Icc] at * <;> refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- In an open block, unselected supplier flows vanish. Their upper
bounds can be dropped from pricing after this identity has been used. -/
theorem flow_aggregate {I : Type*} [Fintype I] {i : I} {x M u lead : I → ℝ}
    {w z v : K → ℝ} (off : ∀ j, j ≠ i → x j = 0)
    (cap : ∀ j, u j ∈ Icc 0 (M j * x j)) (hw : ∀ k ∈ s, w k = ℓ*z k)
    (balance : ∑ j, u j = ∑ k ∈ s, v k * z k) :
    u i = ∑ k ∈ s, v k * z k ∧
      (∑ j, lead j * u j) - (∑ k ∈ s, v k * w k) =
        (lead i-ℓ) * ∑ k ∈ s, v k * z k := by
  have zero (j : I) (h : j ≠ i) : u j = 0 :=
    le_antisymm (by simpa [off j h] using (cap j).2) (cap j).1
  have eq (p : I → ℝ) : (∑ j, p j * u j) = p i * u i := by
    classical
    exact sum_eq_single_of_mem i (Finset.mem_univ i) fun j _ h => by simp [zero j h]
  have h : u i = ∑ k ∈ s, v k * z k := (by simpa using (eq fun _ => 1).symm :
    u i = ∑ j, u j).trans balance
  refine ⟨h, ?_⟩
  rw [eq, h, sub_mul]
  congr 1
  rw [Finset.mul_sum]
  apply sum_congr rfl
  intro k hk
  rw [hw k hk]
  ring

/-- The admitted pooled and attribute cost, with a nonnegative offset. -/
theorem sqrt_cost {q ε : ℝ} (hq : 0 ≤ q) (hε : 0 ≤ ε) :
    ConcaveOn ℝ (Ici 0) (fun u => q * √(ε + u)) ∧
      MonotoneOn (fun u => q * √(ε + u)) (Ici 0) := by
  refine ⟨?_, fun _ _ _ _ h => mul_le_mul_of_nonneg_left
    (Real.sqrt_le_sqrt (add_le_add_right h _)) hq⟩
  exact ((Real.strictConcaveOn_sqrt.concaveOn.translate_right ε).subset
    (fun _ hx => add_nonneg hε hx) (convex_Ici _)).smul hq

/-- Both caps hold throughout the interval, and the lower completion
minimizes each nondecreasing attribute term. -/
theorem attribute_min {lo hi t x : ℝ} (hl : lo ≤ a + t) (hu : b + t ≤ hi)
    (hℓ : ℓ ∈ Icc a b) (hx : ℓ + t ≤ x) (hhi : x ≤ hi) (hm : MonotoneOn F (Icc lo hi)) :
    max lo (ℓ + t) = ℓ + t ∧ ℓ + t ∈ Icc lo hi ∧ F (ℓ + t) ≤ F x := by
  have h : ℓ + t ∈ Icc lo hi := ⟨hl.trans (add_le_add_left hℓ.1 _),
    (add_le_add_left hℓ.2 _).trans hu⟩
  exact ⟨max_eq_right h.1, h, hm h ⟨h.1.trans hx, hhi⟩ hx⟩

/-- The total of all assigned item costs is concave and nondecreasing
on the common service interval, including signed linear costs. -/
theorem item_costs {c t d : K → ℝ} {h : K → ℝ → ℝ}
    (hc : ∀ i ∈ s, 0 ≤ c i)
    (hh : ∀ i ∈ s, ConcaveOn ℝ (Icc (a + t i) (b + t i)) (h i))
    (hm : ∀ i ∈ s, MonotoneOn (h i) (Icc (a + t i) (b + t i))) :
    let f := fun l => ∑ i ∈ s, (d i + c i * h i (l + t i))
    ConcaveOn ℝ (Icc a b) f ∧ MonotoneOn f (Icc a b) := by
  have mem (i : K) {l : ℝ} (hl : l ∈ Icc a b) : l + t i ∈ Icc (a + t i) (b + t i) :=
    ⟨add_le_add_left hl.1 _, add_le_add_left hl.2 _⟩
  refine ⟨⟨convex_Icc _ _, ?_⟩, ?_⟩
  · intro x hx y hy u v hu hv huv
    simp only [smul_sum, ← sum_add_distrib]
    refine sum_le_sum fun i hi => ?_
    have h₁ : ConcaveOn ℝ (Icc a b) (fun l => d i + c i * h i (l + t i)) :=
      (concaveOn_const _ (convex_Icc _ _)).add
        ((((hh i hi).translate_left (t i)).subset (fun x hl => by
          change t i + x ∈ Set.Icc (a + t i) (b + t i)
          rw [add_comm (t i) x]
          exact mem i hl)
          (convex_Icc _ _)).smul (hc i hi))
    exact h₁.2 hx hy hu hv huv
  · intro x hx y hy hxy
    exact sum_le_sum fun i hi => add_le_add_right (mul_le_mul_of_nonneg_left
      (hm i hi (mem i hx) (mem i hy) (add_le_add_left hxy _)) (hc i hi)) _

private theorem affine_endpoint (hℓ : ℓ ∈ Icc a b) (hb : b ≤ T)
    (hσ : 0 ≤ σ) (hf : ConcaveOn ℝ (Icc a b) F) (hg : ConcaveOn ℝ (Ici 0) G) :
    min (F a + G ((T-a)*σ)) (F b + G ((T-b)*σ)) ≤ F ℓ + G ((T-ℓ)*σ) := by
  have h : ConcaveOn ℝ (Icc a b) (fun x => G ((T-x)*σ)) := by
    have pos {x : ℝ} (hx : x ∈ Icc a b) : 0 ≤ (T-x)*σ :=
      mul_nonneg (sub_nonneg.mpr (hx.2.trans hb)) hσ
    refine ⟨convex_Icc _ _, ?_⟩
    intro x hx y hy u v hu hv huv
    have e : (T - (u • x + v • y))*σ = u • ((T-x)*σ) + v • ((T-y)*σ) := by
      simp only [smul_eq_mul]
      linear_combination -T * σ * huv
    dsimp only
    rw [e]
    exact hg.2 (pos hx) (pos hy) hu hv huv
  have hab := hℓ.1.trans hℓ.2
  exact (hf.add h).min_le_of_mem_Icc (left_mem_Icc.mpr hab) (right_mem_Icc.mpr hab) hℓ

def productCost (F G : ℝ → ℝ) (T lo σ ℓ : ℝ) : ℝ :=
  F ℓ + G (max lo (T-ℓ) * σ)

/-- Product encoding. The actual lead time need only satisfy its bounds
and the lead-time row. Both endpoints, including a collapsed interval
beyond the kink, give feasible service and net lead times. -/
theorem product_endpoints {L U lo hi n : ℝ}
    (ha : a = max L (T-hi)) (hb : b = min U (max a (T-lo)))
    (hℓ : ℓ ∈ Icc L U) (hn : n ∈ Icc lo hi) (hl : 0 ≤ lo) (hr : T ≤ ℓ+n)
    (hσ : 0 ≤ σ) (hf : ConcaveOn ℝ (Icc a b) F) (hm : MonotoneOn F (Icc a U))
    (hg : ConcaveOn ℝ (Ici 0) G) (hg' : MonotoneOn G (Ici 0)) :
    a ≤ b ∧ (∀ x ∈ Icc a b, x ∈ Icc L U ∧ max lo (T-x) ∈ Icc lo hi ∧
      T ≤ x + max lo (T-x)) ∧
    min (productCost F G T lo σ a) (productCost F G T lo σ b) ≤ F ℓ + G (n*σ) := by
  have haℓ : a ≤ ℓ := by rw [ha]; exact max_le hℓ.1 (by linarith [hn.2])
  have hab : a ≤ b := by rw [hb]; exact le_min (haℓ.trans hℓ.2) (le_max_left _ _)
  have hbu : b ≤ U := hb.le.trans (min_le_left _ _)
  have lead (x : ℝ) (hx : a ≤ x) : max lo (T-x) ∈ Icc lo hi := by
    have ht : T-hi ≤ x := (le_max_right _ _).trans (ha.ge.trans hx)
    exact ⟨le_max_left _ _, max_le (hn.1.trans hn.2) (by linarith)⟩
  refine ⟨hab, fun x hx => ⟨⟨(le_max_left _ _).trans (ha.ge.trans hx.1), hx.2.trans hbu⟩,
    lead x hx.1, by linarith [le_max_right lo (T-x)]⟩, ?_⟩
  have mono (x : ℝ) (h : max lo (T-x) ≤ n) : G (max lo (T-x)*σ) ≤ G (n*σ) :=
    hg' (mul_nonneg (hl.trans (le_max_left _ _)) hσ)
      (mul_nonneg (hl.trans hn.1) hσ) (mul_le_mul_of_nonneg_right h hσ)
  rcases le_or_gt b ℓ with h | h
  · refine (min_le_right _ _).trans (add_le_add (hm ⟨hab,hbu⟩ ⟨haℓ,hℓ.2⟩ h) (mono b ?_))
    rcases h.eq_or_lt with he | he
    · rw [he]
      exact max_le hn.1 (by linarith)
    · have hk : T-lo ≤ b := by
        rw [hb] at he ⊢
        rw [min_eq_right (le_of_not_ge (fun hu => he.not_ge
          (le_min hℓ.2 (hℓ.2.trans hu))))]
        exact le_max_right _ _
      exact max_le hn.1 (by linarith [hn.1])
  have hk : b ≤ T-lo :=
    (le_max_iff.mp (hb.le.trans (min_le_right _ _))).resolve_left (haℓ.trans_lt h).not_ge
  unfold productCost
  rw [max_eq_right (show lo ≤ T-a by linarith), max_eq_right (show lo ≤ T-b by linarith)]
  refine (affine_endpoint ⟨haℓ,h.le⟩ (show b ≤ T by linarith) hσ hf hg).trans
    (add_le_add le_rfl ?_)
  simpa only [max_eq_right (show lo ≤ T-ℓ by linarith)] using
    mono ℓ (max_le hn.1 (by linarith))

/-- Flow encoding. A positive variance enforces the supplier cap.
Zero variance uses the least service time even when it exceeds the cap. -/
theorem flow_endpoints {U : ℝ} (hb : b = min U T) (hℓ : ℓ ∈ Icc a U)
    (hσ : 0 ≤ σ) (hs : 0 ≤ (T-ℓ)*σ) (hf : ConcaveOn ℝ (Icc a b) F)
    (hm : MonotoneOn F (Icc a U)) (hg : ConcaveOn ℝ (Ici 0) G) :
    (σ = 0 ∧ F a + G 0 ≤ F ℓ + G ((T-ℓ)*σ)) ∨
    (0 < σ ∧ ℓ ∈ Icc a b ∧
      min (F a + G ((T-a)*σ)) (F b + G ((T-b)*σ)) ≤ F ℓ + G ((T-ℓ)*σ)) := by
  rcases hσ.eq_or_lt with h | h
  · left
    rw [← h, mul_zero]
    exact ⟨rfl, add_le_add_left (hm ⟨le_rfl,hℓ.1.trans hℓ.2⟩ hℓ hℓ.1) _⟩
  have hl : ℓ ∈ Icc a b := ⟨hℓ.1, by
    rw [hb]
    exact le_min hℓ.2 (sub_nonneg.mp (nonneg_of_mul_nonneg_left hs h))⟩
  exact .inr ⟨h, hl, affine_endpoint hl (hb.le.trans (min_le_right _ _)) hσ hf hg⟩

end Service

section Options

variable {K : Type*} {s : Finset K} {a b L U T lo hi : ℝ} {α : ℝ → K → ℝ}
  {σ : K → ℝ} {G ν : ℝ → ℝ}

/-- Open cost for one supplier, excluding its fixed charge. The item
costs already include delivery time and subtract the assignment prices. -/
def block (α : ℝ → K → ℝ) (σ : K → ℝ) (G : ℝ → ℝ) (x n : ℝ) (S : Finset K) : ℝ :=
  (∑ i ∈ S, α x i) + G (n * ∑ i ∈ S, σ i)

/-- One sort per endpoint suffices for both encodings. -/
theorem two_sorts (ha : 0 ≤ ν a) (hb : 0 ≤ ν b) (hσ : ∀ i ∈ s, 0 ≤ σ i)
    (hc : ConcaveOn ℝ (Ici 0) G) (hm : MonotoneOn G (Ici 0)) :
    ∃ x S, (x = a ∨ x = b) ∧ Prefix s (α x) (fun i => ν x * σ i) S ∧
      ∀ R ⊆ s, block α σ G x (ν x) S ≤
        min (block α σ G a (ν a) R) (block α σ G b (ν b) R) := by
  have one (x : ℝ) (hx : 0 ≤ ν x) :
      ∃ S, Prefix s (α x) (fun i => ν x * σ i) S ∧
        ∀ R ⊆ s, block α σ G x (ν x) S ≤ block α σ G x (ν x) R := by
    simpa only [block, Finset.mul_sum, cost] using
      pricing (a := α x) (b := fun i => ν x * σ i) (fun i hi => mul_nonneg hx (hσ i hi)) hc hm
  obtain ⟨S, hs, h⟩ := one a ha
  obtain ⟨R, hr, h'⟩ := one b hb
  rcases le_total (block α σ G a (ν a) S) (block α σ G b (ν b) R) with e | e
  · exact ⟨a, S, .inl rfl, hs, fun W hw => le_min (h W hw) (e.trans (h' W hw))⟩
  · exact ⟨b, R, .inr rfl, hr, fun W hw => le_min (e.trans (h W hw)) (h' W hw)⟩

/-- A single feasible prefix and service-time pair minimizes the entire
product block over all subsets and all feasible continuous variables. -/
theorem product_pricing
    (ha : a = max L (T-hi)) (hb : b = min U (max a (T-lo)))
    (hlo : 0 ≤ lo) (hh : lo ≤ hi) (hu : a ≤ U)
    (hc : ConcaveOn ℝ (Ici 0) G) (hm : MonotoneOn G (Ici 0))
    (hσ : ∀ i ∈ s, 0 ≤ σ i)
    (hf : ∀ R ⊆ s, ConcaveOn ℝ (Icc a b) (fun x => ∑ i ∈ R, α x i))
    (hf' : ∀ R ⊆ s, MonotoneOn (fun x => ∑ i ∈ R, α x i) (Icc a U)) :
    let n := fun x => max lo (T-x)
    ∃ x S, (x = a ∨ x = b) ∧ Prefix s (α x) (fun i => n x * σ i) S ∧
      x ∈ Icc L U ∧ n x ∈ Icc lo hi ∧ T ≤ x + n x ∧
      ∀ R ⊆ s, ∀ y ∈ Icc L U, ∀ m ∈ Icc lo hi, T ≤ y+m →
        block α σ G x (n x) S ≤ block α σ G y m R := by
  let n := fun x => max lo (T-x)
  have hn (x : ℝ) : 0 ≤ n x := hlo.trans (le_max_left _ _)
  obtain ⟨x,S,hx,hp,he⟩ := two_sorts (α := α) (hn a) (hn b) hσ hc hm
  have hab : a ≤ b := by rw [hb]; exact le_min hu (le_max_left _ _)
  have xab : x ∈ Icc a b := by rcases hx with rfl | rfl <;> simp [hab]
  have aL : L ≤ a := (le_max_left _ _).trans ha.ge
  have atime : T-hi ≤ a := (le_max_right _ _).trans ha.ge
  refine ⟨x, S, hx, hp, ⟨aL.trans xab.1, xab.2.trans (hb.le.trans (min_le_left _ _))⟩,
    ⟨le_max_left _ _, max_le hh (by linarith [xab.1])⟩, ?_, ?_⟩
  · dsimp only [n]
    linarith [le_max_right lo (T-x)]
  intro R hR y hy m hm' hT
  exact (he R hR).trans (product_endpoints ha hb hy hm' hlo hT
    (sum_nonneg fun i hi => hσ i (hR hi)) (hf R hR) (hf' R hR) hc hm).2.2

/-- Flow pricing on a nonempty capped interval. Competitors with zero
variance may use service times beyond the supplier cap. -/
theorem flow_pricing (hb : b = min U T) (hab : a ≤ b)
    (hc : ConcaveOn ℝ (Ici 0) G) (hm : MonotoneOn G (Ici 0))
    (hσ : ∀ i ∈ s, 0 ≤ σ i)
    (hf : ∀ R ⊆ s, ConcaveOn ℝ (Icc a b) (fun x => ∑ i ∈ R, α x i))
    (hf' : ∀ R ⊆ s, MonotoneOn (fun x => ∑ i ∈ R, α x i) (Icc a U)) :
    ∃ x S, (x = a ∨ x = b) ∧ Prefix s (α x) (fun i => (T-x) * σ i) S ∧
      ∀ R ⊆ s, ∀ y ∈ Icc a U, 0 ≤ (T-y) * (∑ i ∈ R, σ i) →
        block α σ G x (T-x) S ≤ block α σ G y (T-y) R := by
  have hbt : b ≤ T := hb.le.trans (min_le_right _ _)
  obtain ⟨x,S,hx,hp,he⟩ := two_sorts (α := α) (ν := fun y => T-y)
    (sub_nonneg.mpr (hab.trans hbt)) (sub_nonneg.mpr hbt) hσ hc hm
  refine ⟨x, S, hx, hp, fun R hR y hy h => ?_⟩
  rcases flow_endpoints hb hy (sum_nonneg fun i hi => hσ i (hR hi)) h
      (hf R hR) (hf' R hR) hc with ⟨h₀,e⟩ | ⟨_,_,e⟩
  · refine (he R hR).trans ((min_le_left _ _).trans ?_)
    unfold block
    simpa only [h₀, mul_zero] using e
  exact (he R hR).trans e

end Options

section Master

variable {J K : Type*} {P : J → Type*}
  [Fintype J] [Fintype K] [∀ j, Fintype (P j)]

/-- A column records the assignment vector and the facility cost.
Each facility can have its own finite pattern type. -/
abbrev Column (K : Type*) := (K → ℝ) × ℝ

variable (A : ∀ j, P j → Column K)

/-- The joint assignment and cost from independently mixing the patterns. -/
def mix (θ : ∀ j, P j → ℝ) : Column K :=
  ∑ j, ∑ p, θ j p • A j p

/-- A point `(1,z)` in this set is a feasible master solution with
objective `z` before the common constant. -/
def master : Set (Column K) :=
  mix A '' {θ | ∀ j, (∀ p, 0 ≤ θ j p) ∧ ∑ p, θ j p = 1}

omit [Fintype K] in
theorem master_compact : IsCompact (master A) := by
  apply IsCompact.image _ (show Continuous (mix A) by unfold mix; fun_prop)
  apply IsCompact.of_isClosed_subset (isCompact_Icc (a := 0) (b := 1))
  · simp only [Set.ofPred_forall, Set.ofPred_and]
    refine isClosed_iInter fun j => IsClosed.inter ?_ ?_
    · exact isClosed_iInter fun p => isClosed_le continuous_const (by fun_prop)
    · exact isClosed_eq (by fun_prop) continuous_const
  · intro θ hθ
    refine ⟨fun j => (hθ j).1, fun j p => ?_⟩
    exact (single_le_sum (fun q _ => (hθ j).1 q) (Finset.mem_univ p)).trans (hθ j).2.le

omit [Fintype K] in
theorem master_convex : Convex ℝ (master A) := by
  rintro _ ⟨θ, hθ, rfl⟩ _ ⟨η, hη, rfl⟩ u v hu hv huv
  refine ⟨u • θ + v • η, fun j => ⟨fun p => add_nonneg (mul_nonneg hu ((hθ j).1 p))
    (mul_nonneg hv ((hη j).1 p)), ?_⟩, ?_⟩
  · simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, sum_add_distrib,
      ← Finset.mul_sum, (hθ j).2, (hη j).2, mul_one, huv]
  simp only [mix, Pi.add_apply, Pi.smul_apply, add_smul, smul_eq_mul,
    mul_smul, sum_add_distrib, smul_sum]

omit [Fintype K] in
theorem pure_mem (p : ∀ j, P j) : (∑ j, A j (p j)) ∈ master A := by
  classical
  refine ⟨fun j q => if p j = q then 1 else 0, fun j => ⟨fun q => ?_, ?_⟩, ?_⟩
  · dsimp only
    split <;> norm_num
  · simp
  simp [mix, ite_smul]

/-- Price an assignment vector at the item multipliers. -/
def reduced (lam : K → ℝ) : Column K →ₗ[ℝ] ℝ where
  toFun x := x.2 - ∑ k, lam k * x.1 k
  map_add' x y := by simp [mul_add, sum_add_distrib]; ring
  map_smul' r x := by
    simp only [Prod.smul_snd, Prod.smul_fst, Pi.smul_apply, smul_eq_mul,
      RingHom.id_apply, mul_sub, Finset.mul_sum]
    simp only [mul_left_comm _ r]

variable [∀ j, Nonempty (P j)]

/-- Exact pattern pricing, including the closed pattern whenever allowed. -/
def best (lam : K → ℝ) (j : J) : ℝ :=
  Finset.univ.inf' univ_nonempty fun p => reduced lam (A j p)

def dual (lam : K → ℝ) : ℝ := (∑ k, lam k) + ∑ j, best A lam j

theorem master_lower {z : ℝ} (hz : ((1 : K → ℝ), z) ∈ master A) (lam : K → ℝ) :
    dual A lam ≤ z := by
  have h : ∑ j, best A lam j ≤ reduced lam (1, z) := by
    obtain ⟨θ, hθ, he⟩ := hz
    rw [← he, mix, map_sum]
    refine sum_le_sum fun j _ => ?_
    rw [map_sum]
    calc
      best A lam j = (∑ p, θ j p) * best A lam j := by rw [(hθ j).2, one_mul]
      _ ≤ _ := by
        rw [sum_mul]
        refine sum_le_sum fun p _ => ?_
        rw [map_smul, smul_eq_mul]
        exact mul_le_mul_of_nonneg_left (inf'_le _ (mem_univ p)) ((hθ j).1 p)
  simp [reduced] at h
  unfold dual
  linarith

omit [Fintype K] [∀ j, Fintype (P j)] [∀ j, Nonempty (P j)] in
private theorem assignment_sum {p : ∀ j, P j} (assign : ∀ k, ∑ j, (A j (p j)).1 k = 1) :
    (∑ j, A j (p j)) = (1, ∑ j, (A j (p j)).2) := by
  ext k
  · simp [Prod.fst_sum, Finset.sum_apply, assign]
  · simp [Prod.snd_sum]

/-- For an original feasible point, a lower model suffices. Capacities
dropped during pricing need not be redundant. -/
theorem original_lower {f c : ℝ} {p : ∀ j, P j}
    (assign : ∀ k, ∑ j, (A j (p j)).1 k = 1)
    (lower : c + ∑ j, (A j (p j)).2 ≤ f) (lam : K → ℝ) :
    c + dual A lam ≤ f := by
  have h := pure_mem A p
  rw [assignment_sum A assign] at h
  exact (add_le_add_right (master_lower A h lam) _).trans lower

private theorem attain_price (lam : K → ℝ) :
    ∃ x ∈ master A, reduced lam x = ∑ j, best A lam j := by
  have h (j : J) : ∃ p, reduced lam (A j p) = best A lam j := by
    obtain ⟨p, _, hp⟩ := Finset.exists_mem_eq_inf' Finset.univ_nonempty (fun p => reduced lam (A j p))
    exact ⟨p, hp.symm⟩
  choose p hp using h
  exact ⟨_, pure_mem A p, by rw [map_sum]; exact sum_congr rfl fun j _ => hp j⟩

private theorem price_of_functional (L : Column K →L[ℝ] ℝ) (hp : 0 < L (0,1)) :
    ∃ lam, ∀ x, L x = L (0,1) * reduced lam x := by
  classical
  let e := fun k : K => ((Pi.single k 1, 0) : Column K)
  refine ⟨fun k => -L (e k) / L (0,1), fun x => ?_⟩
  have eq : x.2 • ((0,1) : Column K) + ∑ k, x.1 k • e k = x := by
    apply Prod.ext
    · simp only [e, Prod.fst_add, Prod.smul_fst, smul_zero, zero_add, Prod.fst_sum,
        ← Pi.single_smul', smul_eq_mul, mul_one, Finset.univ_sum_single]
    · simp [e, Prod.snd_sum]
  calc
    L x = L (x.2 • ((0,1) : Column K) + ∑ k, x.1 k • e k) := congrArg L eq.symm
    _ = _ := by
      simp only [map_add, map_sum, map_smul, smul_eq_mul, reduced,
        LinearMap.coe_mk, AddHom.coe_mk]
      rw [mul_sub, Finset.mul_sum, sub_eq_add_neg, ← sum_neg_distrib, mul_comm x.2]
      apply congrArg (L (0,1) * x.2 + ·)
      apply sum_congr rfl
      intro k _
      field_simp

/-- The master optimum is exactly the supremum of the assignment-price bounds.
Mathlib's strict separation theorem supplies prices against every smaller value. -/
theorem lp_dual (feas : ∃ z, ((1 : K → ℝ), z) ∈ master A) :
    ∃ z, IsLeast {v | ((1 : K → ℝ), v) ∈ master A} z ∧ IsLUB (Set.range (dual A)) z := by
  have compact : IsCompact {v | ((1 : K → ℝ), v) ∈ master A} := by
    have e : {v | ((1 : K → ℝ), v) ∈ master A} =
        Prod.snd '' (master A ∩ {x | x.1 = 1}) := by
      ext z
      refine ⟨fun h => ⟨(1,z), ⟨h,rfl⟩, rfl⟩, ?_⟩
      rintro ⟨⟨y,z⟩, ⟨h,(hy : y = 1)⟩,rfl⟩
      subst y
      exact h
    rw [e]
    exact ((master_compact A).inter_right (isClosed_eq continuous_fst continuous_const)).image
      continuous_snd
  obtain ⟨z, hz⟩ := compact.exists_isLeast feas
  refine ⟨z, hz, ⟨?_, ?_⟩⟩
  · rintro _ ⟨lam, rfl⟩
    exact master_lower A hz.1 lam
  intro t upper
  by_contra! ht
  have out : ((1 : K → ℝ), t) ∉ master A := fun h => ht.not_ge (hz.2 h)
  obtain ⟨L, u, hlt, hsep⟩ := geometric_hahn_banach_point_closed (master_convex A)
    (master_compact A).isClosed out
  have hp : 0 < L (0,1) := by
    have h : 0 < L (((1 : K → ℝ), z) - (1, t)) := by
      rw [map_sub]
      exact sub_pos.mpr (hlt.trans (hsep _ hz.1))
    rw [show ((1 : K → ℝ), z) - (1, t) = (z-t) • ((0,1) : Column K) by
      ext <;> simp, map_smul, smul_eq_mul] at h
    exact pos_of_mul_pos_right h (sub_nonneg.mpr ht.le)
  obtain ⟨lam, hL⟩ := price_of_functional L hp
  obtain ⟨x,hx,he⟩ := attain_price A lam
  have h := hlt.trans (hsep _ hx)
  rw [hL (1,t), hL x, he] at h
  have h' := lt_of_mul_lt_mul_left h hp.le
  have ht' : dual A lam ≤ t := upper (Set.mem_range_self lam)
  simp [reduced] at h'
  unfold dual at ht'
  linarith

/-- Exact minimizers that cover each item once cancel all prices. -/
theorem priced_completion (p : ∀ j, P j) (lam : K → ℝ)
    (assign : ∀ k, ∑ j, (A j (p j)).1 k = 1)
    (opt : ∀ j, reduced lam (A j (p j)) = best A lam j) :
    dual A lam = ∑ j, (A j (p j)).2 := by
  have h : reduced lam (∑ j, A j (p j)) = ∑ j, best A lam j := by
    rw [map_sum]
    exact sum_congr rfl fun j _ => opt j
  rw [assignment_sum A assign] at h
  simp [reduced] at h
  unfold dual
  linarith

end Master

/-- Any certified lower bound and any feasible completion give a gap bound. -/
theorem certificate {D z f U : ℝ} (lb : D ≤ z) (feas : z ≤ f) (ub : f ≤ U) :
    0 ≤ f-z ∧ f-z ≤ U-D ∧ (U = D → f = z) := by
  exact ⟨sub_nonneg.mpr feas, sub_le_sub ub lb, fun h => by linarith⟩

section Allowance

open Real

/-- A one-sided loss of at most `δ` in the argument. -/
def loss (δ w : ℝ) := √w - √(max 0 (w-δ))

private theorem rationalize {δ w : ℝ} (hd : 0 ≤ δ) (h : δ ≤ w) :
    loss δ w * (√w + √(max 0 (w-δ))) = δ := by
  unfold loss
  rw [max_eq_right (sub_nonneg.mpr h), mul_comm, ← sq_sub_sq, sq_sqrt (hd.trans h),
    sq_sqrt (sub_nonneg.mpr h)]
  ring

/-- Exact worst-case square-root loss, including the kink and zero offset. -/
theorem worst_loss {m δ : ℝ} (hm : 0 ≤ m) (hd : 0 ≤ δ) :
    IsGreatest (loss δ '' Set.Ici m) (loss δ (max m δ)) := by
  refine ⟨⟨max m δ, Set.mem_Ici.mpr (le_max_left _ _), rfl⟩, ?_⟩
  rintro _ ⟨w, (hw : m ≤ w), rfl⟩
  rcases le_or_gt w δ with h | h
  · simp only [max_eq_right (hw.trans h), loss, sub_self,
      max_eq_left (sub_nonpos.mpr h), max_self, sqrt_zero, sub_zero]
    exact sqrt_le_sqrt h
  have hmw := max_le hw h.le
  have hδ := le_max_right m δ
  have hn : 0 ≤ loss δ (max m δ) := sub_nonneg.mpr (sqrt_le_sqrt
    (max_le (hm.trans (le_max_left _ _)) (sub_le_self _ hd)))
  refine le_of_mul_le_mul_right ?_ (add_pos_of_pos_of_nonneg
    (sqrt_pos.mpr (hd.trans_lt h)) (sqrt_nonneg (max 0 (w-δ))))
  rw [rationalize hd h.le]
  exact (rationalize hd hδ).ge.trans (mul_le_mul_of_nonneg_left
    (add_le_add (sqrt_le_sqrt hmw) (sqrt_le_sqrt (max_le_max_left _ (sub_le_sub_right hmw _)))) hn)

/-- The two simpler bounds for the paid relaxation. The quotient is used
only when the lower bound on the argument is strictly positive. -/
theorem paid_loss {m δ w : ℝ} (hm : 0 ≤ m) (hd : 0 ≤ δ) (hw : m ≤ w) :
    loss δ w ≤ √δ ∧ (0 < m → loss δ w ≤ δ / √m) := by
  constructor
  · have h := (worst_loss le_rfl hd).2 ⟨w, hm.trans hw, rfl⟩
    simpa [max_eq_right hd, loss] using h
  intro hp
  have e : loss δ w * (√w + √(max 0 (w-δ))) ≤ δ := by
    unfold loss
    rw [mul_comm, ← sq_sub_sq, sq_sqrt (hm.trans hw), sq_sqrt (le_max_left _ _)]
    exact sub_le_comm.mp (le_max_right _ _)
  rw [le_div_iff₀ (sqrt_pos.mpr hp)]
  have hn : 0 ≤ loss δ w :=
    sub_nonneg.mpr (sqrt_le_sqrt (max_le (hm.trans hw) (sub_le_self _ hd)))
  exact (mul_le_mul_of_nonneg_left ((sqrt_le_sqrt hw).trans
    (le_add_of_nonneg_right (sqrt_nonneg _))) hn).trans e

/-- Discopt can use a common second option for the shifted square root.
Here `T` already includes the service allowance. The true shift `δ` is
nonnegative and bounded by `d`. A positive variance is at least `m`.
At the second option the aggregate is priced at zero, so its location
does not depend on which subset wins the sort. -/
theorem shifted_endpoint {a b T σ m δ d x q : ℝ} {F G : ℝ → ℝ}
    (hx : x ∈ Icc a b) (hm : 0 < m) (hσ : σ = 0 ∨ m ≤ σ)
    (hδ : 0 ≤ δ) (hd : δ ≤ d) (hq : q = max a (min b (T-d/m)))
    (hf : ConcaveOn ℝ (Icc a b) F) (hfm : MonotoneOn F (Icc a b))
    (hg : ConcaveOn ℝ (Ici 0) G) (hgm : MonotoneOn G (Ici 0)) :
    min (F a + G (max 0 ((T-a)*σ-δ))) (F q + G 0) ≤ F x + G (max 0 ((T-x)*σ-δ)) := by
  have ha := Set.left_mem_Icc.mpr (hx.1.trans hx.2)
  rcases hσ with h | h
  · rw [h, mul_zero, mul_zero]
    exact (min_le_left _ _).trans (add_le_add_left (hfm ha hx hx.1) _)
  have hq' : q ∈ Icc a b := by
    rw [hq]
    exact ⟨le_max_left _ _, max_le (hx.1.trans hx.2) (min_le_left _ _)⟩
  rcases le_or_gt q x with h' | h'
  · exact (min_le_right _ _).trans (add_le_add (hfm hq' hx h')
      (hgm (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr (le_max_left _ _)) (le_max_left _ _)))
  have hs := hm.trans_le h
  have hcap : q ≤ T - d/m := by
    have hqa : a < q := hx.1.trans_lt h'
    rw [hq] at hqa ⊢
    rw [max_eq_right ((lt_max_iff.mp hqa).resolve_left (lt_irrefl _)).le]
    exact min_le_right _ _
  have hqδ : q ≤ T - δ/σ :=
    hcap.trans (sub_le_sub_left (div_le_div₀ (hδ.trans hd) hd hm h) _)
  have e (y : ℝ) (hy : y ≤ q) :
      max 0 ((T-y)*σ-δ) = (T-δ/σ-y)*σ := by
    have h₁ : (T-δ/σ-y)*σ = (T-y)*σ-δ := by field_simp; ring
    rw [← h₁, max_eq_right (mul_nonneg (sub_nonneg.mpr (hy.trans hqδ)) hs.le)]
  rw [e a hq'.1, e x h'.le]
  have hfc := hf.subset (Set.Icc_subset_Icc_right hq'.2) (convex_Icc _ _)
  apply le_trans _ (affine_endpoint ⟨hx.1,h'.le⟩ hqδ hs.le hfc hg)
  have hn := mul_nonneg (sub_nonneg.mpr hqδ) hs.le
  exact min_le_min le_rfl (add_le_add_right (hgm (Set.mem_Ici.mpr le_rfl) hn hn) _)

/-- The integer square-root oracle only needs the defining two square
comparisons. With `r = 2^p` the bounds are the stored dyadic endpoints. -/
theorem sqrt_enclosure {r w : ℝ} (hr : 0 < r) (hw : 0 ≤ w) (k : ℕ)
    (hl : (k : ℝ)^2 ≤ r^2*w) (hu : r^2*w < ((k : ℝ)+1)^2) :
    k/r ≤ √w ∧ √w < ((k : ℝ)+1)/r := by
  rw [div_le_iff₀ hr, lt_div_iff₀ hr, mul_comm (√w) r]
  have hs : (r*√w)^2 = r^2*w := by rw [mul_pow, sq_sqrt hw]
  have hn := mul_nonneg hr.le (sqrt_nonneg w)
  exact ⟨(sq_le_sq₀ (Nat.cast_nonneg k) hn).mp (hl.trans hs.ge),
    (sq_lt_sq₀ hn (by positivity)).mp (hs.le.trans_lt hu)⟩

end Allowance
end Minlp.FacilityBounds
