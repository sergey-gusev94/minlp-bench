module

public import Minlp.FacilityBounds
public import Minlp.TreatmentMaster
public import Minlp.EnergyCycleSearch

@[expose] public section

/-!
# Exact enumeration and prices for facility patterns

The pricing scan keeps only two running sums. For the pattern master,
finite linear duality gives attaining prices even on a proper face.
This yields an exact stopping test for column generation. When an item
must be assigned, requiring an open facility can improve the bound
at fixed prices without increasing its maximum.
-/

noncomputable section
namespace Minlp.FacilityBounds

open Finset Set
open scoped Classical

section Master

variable {J K : Type*} {P : J → Type*}
  [Fintype J] [Fintype K] [∀ j, Fintype (P j)] (A : ∀ j, P j → Column K)

private abbrev Weights (P : J → Type*) := ∀ j, P j → ℝ

private def mixed : Weights P →ₗ[ℝ] Column K where
  toFun := mix A
  map_add' _ _ := by simp [mix, add_smul, sum_add_distrib]
  map_smul' _ _ := by simp [mix, smul_sum, mul_smul]

private def retained (P : J → Type*) [∀ j, Fintype (P j)] :
    (Sigma P ⊕ J ⊕ J) → Weights P →ₗ[ℝ] ℝ :=
  let coord := fun i : Sigma P =>
    (LinearMap.proj i.2 : (P i.1 → ℝ) →ₗ[ℝ] ℝ).comp (LinearMap.proj i.1)
  let total := fun j => ∑ p : P j, coord ⟨j,p⟩
  Sum.elim coord (Sum.elim total (-total))

private def rhs (P : J → Type*) : Sigma P ⊕ J ⊕ J → ℝ :=
  Sum.elim 0 (Sum.elim 1 (-1))

omit [Fintype J] in
private theorem retained_iff (θ : Weights P) :
    (∀ i, rhs P i ≤ retained P i θ) ↔
      ∀ j, (∀ p, 0 ≤ θ j p) ∧ ∑ p, θ j p = 1 := by
  simp only [retained, rhs, Sum.forall, Sigma.forall, Sum.elim_inl, Sum.elim_inr,
    Pi.zero_apply, Pi.one_apply, LinearMap.comp_apply, LinearMap.proj_apply,
    Pi.neg_apply, LinearMap.neg_apply, LinearMap.sum_apply, neg_le_neg_iff]
  exact ⟨fun ⟨p, l, u⟩ j => ⟨p j, le_antisymm (u j) (l j)⟩,
    fun h => ⟨fun j => (h j).1, fun j => (h j).2.ge, fun j => (h j).2.le⟩⟩

variable [∀ j, Nonempty (P j)]

/-- A feasible finite pattern master admits optimal item prices. The
argument dualizes both signs of each assignment equality. -/
theorem price_attained (feas : ∃ z, ((1 : K → ℝ), z) ∈ master A) :
    ∃ lam, IsLeast {v | ((1 : K → ℝ), v) ∈ master A} (dual A lam) := by
  obtain ⟨z, least, _⟩ := lp_dual A feas
  let incidence := fun k : K => (LinearMap.proj k : (K → ℝ) →ₗ[ℝ] ℝ).comp
    ((LinearMap.fst ℝ (K → ℝ) ℝ).comp (mixed A))
  let a := Sum.elim incidence (-incidence)
  let d : K ⊕ K → ℝ := Sum.elim 1 (-1)
  let f := (LinearMap.snd ℝ (K → ℝ) ℝ).comp (mixed A)
  have assignment (θ : Weights P) :
      (∀ i, d i ≤ a i θ) ↔ (mix A θ).1 = 1 := by
    change (∀ i, d i ≤ a i θ) ↔ (mixed A θ).1 = 1
    simp only [d, a, incidence, Sum.forall, Sum.elim_inl, Sum.elim_inr, Pi.one_apply,
      Pi.neg_apply, LinearMap.neg_apply, LinearMap.comp_apply, LinearMap.proj_apply,
      LinearMap.fst_apply, neg_le_neg_iff]
    exact ⟨fun ⟨l,u⟩ => funext fun k => le_antisymm (u k) (l k),
      fun h => by rw [h]; simp⟩
  have form : {w | ∃ θ, (∀ i, rhs P i ≤ retained P i θ) ∧ (∀ i, d i ≤ a i θ) ∧ f θ = w} =
      {w | ((1 : K → ℝ), w) ∈ master A} := by
    ext w
    simp only [Set.mem_ofPred_eq, retained_iff, assignment, master, Set.mem_image, Prod.ext_iff]
    exact ⟨fun ⟨θ,h,y,v⟩ => ⟨θ,h,y,v⟩, fun ⟨θ,h,y,v⟩ => ⟨θ,h,y,v⟩⟩
  obtain ⟨μ, _, lower⟩ := TreatmentPaths.partial_duality (retained P) (rhs P) a d f
    (v := z) (by rw [form]; exact least.isGLB)
  let lam := fun k => μ (.inl k) - μ (.inr k)
  have argmin (j) : ∃ p, reduced lam (A j p) = best A lam j := by
    obtain ⟨p, _, h⟩ := Finset.exists_mem_eq_inf' Finset.univ_nonempty
      (fun p => reduced lam (A j p))
    exact ⟨p,h.symm⟩
  choose p hp using argmin
  obtain ⟨θ, hθ, eq⟩ := pure_mem A p
  have re : reduced lam (mixed A θ) = ∑ j, best A lam j := by
    change reduced lam (mix A θ) = _
    rw [eq, map_sum]
    exact sum_congr rfl fun j _ => hp j
  have h := lower θ 1 zero_le_one (by simpa using (retained_iff θ).mpr hθ)
  simp only [f, a, incidence, d, Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr,
    Pi.one_apply, Pi.neg_apply, LinearMap.neg_apply, LinearMap.comp_apply, LinearMap.proj_apply,
    LinearMap.fst_apply, LinearMap.snd_apply, mul_one] at h
  have zd : z ≤ dual A lam := by
    rw [dual, ← re]
    simp only [reduced, LinearMap.coe_mk, AddHom.coe_mk, lam, mul_sub, sub_mul,
      mul_one, sum_sub_distrib, mul_neg, sum_neg_distrib] at h ⊢
    linarith
  exact ⟨lam, (le_antisymm (master_lower A least.1 lam) zd).symm ▸ least⟩

omit [Fintype K] [∀ j, Nonempty (P j)] in
/-- Each facility may keep an arbitrary subcollection of its patterns. -/
theorem reindex_master {Q : J → Type*} [∀ j, Fintype (Q j)] (e : ∀ j, Q j → P j) :
    master (fun j q => A j (e j q)) ⊆ master A := by
  rintro _ ⟨θ,hθ,rfl⟩
  refine ⟨fun j p => ∑ q, if e j q = p then θ j q else 0, fun j => ⟨fun p =>
    sum_nonneg fun q _ => by split <;> simp [(hθ j).1 q], ?_⟩, ?_⟩
  · rw [sum_comm]
    simpa using (hθ j).2
  unfold mix
  apply sum_congr rfl
  intro j _
  simp only [sum_smul]
  rw [sum_comm]
  simp [ite_smul]

def restricted (S : Finset (Sigma P)) (j : J) (p : {p : P j // Sigma.mk j p ∈ S}) :
    Column K := A j p

/-- The restricted master has a feasible mixture and matching dual prices.
Only genuine pattern columns belong to the restricted set. -/
def Priced (S : Finset (Sigma P)) (lam : K → ℝ) (γ : J → ℝ) : Prop :=
  ((1 : K → ℝ), (∑ k, lam k) + ∑ j, γ j) ∈ master (restricted A S) ∧
    ∀ i ∈ S, γ i.1 ≤ reduced lam (A i.1 i.2)

omit [∀ j, Nonempty (P j)] in
theorem priced_exists (S : Finset (Sigma P))
    (feas : ∃ z, ((1 : K → ℝ), z) ∈ master (restricted A S)) :
    ∃ lam γ, Priced A S lam γ := by
  have available (j : J) : Nonempty {p : P j // Sigma.mk j p ∈ S} := by
    obtain ⟨_, θ, hθ, _⟩ := feas
    by_contra! h
    have sum := (hθ j).2
    simp at sum
  obtain ⟨lam, least⟩ := price_attained (restricted A S) feas
  refine ⟨lam, best (restricted A S) lam, least.1, fun i hi => ?_⟩
  let p : {p : P i.1 // Sigma.mk i.1 p ∈ S} := ⟨i.2,hi⟩
  exact inf'_le (fun q => reduced lam (restricted A S i.1 q)) (Finset.mem_univ p)

/-- Starting from a feasible restricted master, each nonterminal round
retains its columns and adds at least one with negative reduced cost.
The number of such rounds is bounded by the number of absent columns. -/
theorem column_generation (S : ℕ → Finset (Sigma P)) (lam : ℕ → K → ℝ) (γ : ℕ → J → ℝ)
    (solved : ∀ n, Priced A (S n) (lam n) (γ n))
    (step : ∀ n, (∃ i : Sigma P, reduced (lam n) (A i.1 i.2) < γ n i.1) →
      S n ⊆ S (n+1) ∧ ∃ i ∈ S (n+1), reduced (lam n) (A i.1 i.2) < γ n i.1) :
    ∃ n ≤ Fintype.card (Sigma P) - (S 0).card,
      (∑ k, lam n k) + (∑ j, γ n j) = dual A (lam n) ∧
      IsLeast {v | ((1 : K → ℝ), v) ∈ master A} (dual A (lam n)) := by
  let N := Fintype.card (Sigma P) - (S 0).card
  have stop : ∃ n ≤ N, ∀ i : Sigma P, γ n i.1 ≤ reduced (lam n) (A i.1 i.2) := by
    by_contra! h
    have count (n : ℕ) (hn : n ≤ N + 1) : (S 0).card + n ≤ (S n).card := by
      induction n with
      | zero => simp
      | succ n ih =>
        obtain ⟨sub,i,hi,neg⟩ := step n (h n (by omega))
        have strict : S n ⊂ S (n+1) := ⟨sub, fun rev => neg.not_ge ((solved n).2 i (rev hi))⟩
        exact (Nat.succ_le_succ (ih (by omega))).trans (card_lt_card strict)
    have large := (count (N+1) le_rfl).trans (card_le_univ _)
    unfold N at large
    omega
  obtain ⟨n,hn,valid⟩ := stop
  have feas := reindex_master A
    (fun j (p : {p : P j // Sigma.mk j p ∈ S n}) => p.1) (solved n).1
  have exact_price : (∑ k, lam n k) + (∑ j, γ n j) = dual A (lam n) := by
    apply le_antisymm _ (master_lower A feas _)
    exact add_le_add_right (sum_le_sum fun j _ =>
      le_inf' Finset.univ_nonempty _ fun p _ => valid ⟨j,p⟩) _
  rw [exact_price] at feas
  exact ⟨n,hn,exact_price,feas,fun _ h => master_lower A h _⟩

/-- The least extra cost of choosing one open pattern. Only allowed
open patterns enter `O`, so facilities fixed closed can be omitted. -/
def openPremium (O : Finset (Sigma P)) (ho : O.Nonempty) (lam : K → ℝ) : ℝ :=
  O.inf' ho fun i => reduced lam (A i.1 i.2) - best A lam i.1

/-- The strengthened value is the minimum over choices of an open
pattern, pricing every other facility independently. -/
theorem open_value (O : Finset (Sigma P)) (ho : O.Nonempty) (lam : K → ℝ) :
    IsLeast ((fun i : Sigma P => (∑ k, lam k) + reduced lam (A i.1 i.2) +
      ∑ j ∈ Finset.univ.erase i.1, best A lam j) '' ↑O)
      (dual A lam + openPremium A O ho lam) := by
  have eq (i : Sigma P) : (∑ k, lam k) + reduced lam (A i.1 i.2) +
      (∑ j ∈ Finset.univ.erase i.1, best A lam j) =
      dual A lam + (reduced lam (A i.1 i.2) - best A lam i.1) := by
    rw [sum_erase_eq_sub (Finset.mem_univ i.1), dual]
    ring
  obtain ⟨i,hi,he⟩ := exists_mem_eq_inf' ho fun i => reduced lam (A i.1 i.2) - best A lam i.1
  refine ⟨⟨i,hi,(eq i).trans (congrArg (dual A lam + ·) he.symm)⟩, ?_⟩
  rintro _ ⟨p,hp,rfl⟩
  dsimp only
  rw [eq p]
  exact add_le_add_right (inf'_le _ hp) _

/-- Raise one item price by the least extra opening cost. A closed
pattern cannot serve that item. Any other pattern serves at most one
unit. The ordinary bound at the new prices covers the strengthened one. -/
theorem open_price (O : Finset (Sigma P)) (ho : O.Nonempty) (k : K)
    (cap : ∀ j p, (A j p).1 k ≤ 1)
    (closed : ∀ j p, Sigma.mk j p ∉ O → (A j p).1 k = 0) (lam : K → ℝ) :
    0 ≤ openPremium A O ho lam ∧
    dual A lam + openPremium A O ho lam ≤ dual A (lam + Pi.single k (openPremium A O ho lam)) := by
  let h := openPremium A O ho lam
  have nonneg : 0 ≤ h :=
    le_inf' ho _ fun i _ => sub_nonneg.mpr (inf'_le _ (Finset.mem_univ i.2))
  refine ⟨nonneg, ?_⟩
  have mono (j : J) : best A lam j ≤ best A (lam + Pi.single k h) j := by
    refine le_inf' _ _ fun p _ => ?_
    have extra : h * (A j p).1 k ≤ reduced lam (A j p) - best A lam j := by
      by_cases hp : Sigma.mk j p ∈ O
      · exact (mul_le_of_le_one_right nonneg (cap j p)).trans (inf'_le _ hp)
      rw [closed j p hp, mul_zero]
      exact sub_nonneg.mpr (inf'_le _ (Finset.mem_univ p))
    simp [reduced, Pi.single_apply, add_mul, sum_add_distrib, ite_mul] at extra ⊢
    linarith
  have total : (∑ i, (lam + Pi.single k h : K → ℝ) i) = (∑ i, lam i) + h := by
    simp [sum_add_distrib, Pi.single_apply]
  change dual A lam + h ≤ dual A (lam + Pi.single k h)
  rw [dual, dual, total, add_right_comm]
  exact add_le_add_right (sum_le_sum fun j _ => mono j) _

/-- The two price bounds have the same maximum on a feasible master. -/
theorem open_maximum (O : Finset (Sigma P)) (ho : O.Nonempty) (k : K)
    (cap : ∀ j p, (A j p).1 k ≤ 1)
    (closed : ∀ j p, Sigma.mk j p ∉ O → (A j p).1 k = 0)
    (feas : ∃ z, ((1 : K → ℝ), z) ∈ master A) :
    ∃ lam, IsLeast {v | ((1 : K → ℝ), v) ∈ master A} (dual A lam) ∧
      IsGreatest (Set.range fun u => dual A u + openPremium A O ho u) (dual A lam) := by
  obtain ⟨lam, opt⟩ := price_attained A feas
  have upper (u : K → ℝ) : dual A u + openPremium A O ho u ≤ dual A lam :=
    (open_price A O ho k cap closed u).2.trans (master_lower A opt.1 _)
  refine ⟨lam, opt, ⟨lam, (upper lam).antisymm (le_add_of_nonneg_right
    (open_price A O ho k cap closed lam).1)⟩, ?_⟩
  rintro _ ⟨u,rfl⟩
  exact upper u

end Master

section Scan

variable {K : Type*} (s : Finset K) (a b : K → ℝ)

/-- On the negative costs, sorting by weight divided by the negated
cost puts zero weights first and needs no division by zero. -/
def priceOrder :=
  EnergyCycle.Prefix.sorted (fun i => b i / -a i) (s.filter fun i => a i < 0)

private theorem order_mem (i : K) : i ∈ priceOrder s a b ↔ i ∈ s ∧ a i < 0 := by
  rw [priceOrder, EnergyCycle.Prefix.sorted_mem, mem_filter]

private theorem price_order :
    (priceOrder s a b).Pairwise fun i j => a i * b j ≤ a j * b i := by
  apply (EnergyCycle.Prefix.ordered (fun i => b i / -a i)
    (s.filter fun i => a i < 0)).imp_of_mem
  intro i j hi hj h
  have comp := (div_le_div_iff₀ (neg_pos.mpr ((order_mem s a b i).mp hi).2)
    (neg_pos.mpr ((order_mem s a b j).mp hj).2)).mp h
  linarith

def updateTotals (a b : K → ℝ) (t : ℝ × ℝ) (i : K) := (t.1 + a i, t.2 + b i)

/-- Prefix costs before the nonlinear evaluation, including the empty prefix. -/
def totals := (priceOrder s a b).scanl (updateTotals a b) (0,0)

private theorem prefix_totals (n : ℕ) (hn : n < (totals s a b).length) :
    (totals s a b)[n] = (∑ i ∈ ((priceOrder s a b).take n).toFinset, a i,
      ∑ i ∈ ((priceOrder s a b).take n).toFinset, b i) := by
  have fold (l : List K) (hl : l.Nodup) (t : ℝ × ℝ) :
      l.foldl (updateTotals a b) t =
      (t.1 + ∑ i ∈ l.toFinset, a i, t.2 + ∑ i ∈ l.toFinset, b i) := by
    induction l generalizing t with
    | nil => simp
    | cons i xs ih =>
      obtain ⟨hi,hxs⟩ := List.nodup_cons.mp hl
      rw [List.foldl_cons, ih hxs]
      simp [updateTotals, hi, add_assoc]
  have nodup : (priceOrder s a b).Nodup :=
    (List.mergeSort_perm _ _).symm.nodup (Finset.nodup_toList _)
  simp only [totals, List.getElem_scanl, fold _ (nodup.sublist (List.take_sublist ..)), zero_add]

/-- The cheapest running total after one sort gives the minimum over all
subsets. Every table entry comes from an admissible subset. -/
theorem pricing_scan {G : ℝ → ℝ} (hb : ∀ i ∈ s, 0 ≤ b i)
    (hc : ConcaveOn ℝ (Ici 0) G) (hm : MonotoneOn G (Ici 0)) :
    ∃ v, IsLeast {w | ∃ t ∈ totals s a b, w = t.1 + G t.2} v ∧
      IsLeast (cost a b G '' ↑s.powerset) v := by
  obtain ⟨T,hT,opt⟩ := pricing (a := a) hb hc hm
  obtain ⟨n,hn,eq⟩ := hT.take _ (order_mem s a b) (price_order s a b)
  have ok : n < (totals s a b).length := by simpa [totals] using hn
  refine ⟨cost a b G T, ⟨⟨_, List.getElem_mem ok, ?_⟩, ?_⟩,
    ⟨T, mem_powerset.mpr hT.1, rfl⟩, ?_⟩
  · rw [prefix_totals, eq]
    rfl
  · rintro _ ⟨t,ht,rfl⟩
    obtain ⟨i,hi,rfl⟩ := List.mem_iff_getElem.mp ht
    rw [prefix_totals]
    exact opt _ fun j hj => ((order_mem s a b j).mp
      (List.mem_of_mem_take (List.mem_toFinset.mp hj))).1
  · rintro _ ⟨U,hU,rfl⟩
    exact opt _ (mem_powerset.mp hU)

/-- A single rounded cost function can include a downward shift in
the offset of the root. Its prefix estimates bound every true subset,
even when the lowered costs change which items have negative cost. -/
theorem scan_lower_bound {a' b' : K → ℝ} {G H : ℝ → ℝ} {D c' c : ℝ}
    (ha : ∀ i ∈ s, a' i ≤ a i) (hb : ∀ i ∈ s, 0 ≤ b' i ∧ b' i ≤ b i)
    (hc : ConcaveOn ℝ (Ici 0) H) (hm : MonotoneOn H (Ici 0))
    (hg : ∀ u, 0 ≤ u → H u ≤ G u) (fixed : c' ≤ c)
    (eval : ∀ t ∈ totals s a' b', D ≤ c' + (t.1 + H t.2))
    {U : Finset K} (hu : U ⊆ s) : D ≤ c + cost a b G U := by
  obtain ⟨_, ⟨⟨t,ht,rfl⟩, _⟩, opt⟩ := pricing_scan s a' b' (fun i hi => (hb i hi).1) hc hm
  have small : t.1 + H t.2 ≤ cost a' b' H U :=
    opt.2 ⟨U, mem_powerset.mpr hu, rfl⟩
  have pos : 0 ≤ ∑ i ∈ U, b' i := sum_nonneg fun i h => (hb i (hu h)).1
  have le := sum_le_sum (s := U) fun i h => (hb i (hu h)).2
  exact (eval t ht).trans (add_le_add fixed (small.trans (add_le_add
    (sum_le_sum fun i h => ha i (hu h))
    ((hm pos (pos.trans le) le).trans (hg _ (pos.trans le))))))

/-- Charge one test per input item, the combined list length for each
merge, and one evaluation per prefix. The constant covers an empty option. -/
theorem pricing_work :
    s.card + EnergyCycle.mergeBudget (priceOrder s a b).length + (totals s a b).length ≤
      1 + s.card * (2 + Nat.clog 2 (s.card + 1)) := by
  have len : (priceOrder s a b).length ≤ s.card := by
    rw [priceOrder, EnergyCycle.Prefix.sorted, (List.mergeSort_perm _ _).length_eq, length_toList]
    exact card_filter_le _ _
  have pow : (priceOrder s a b).length ≤ 2 ^ Nat.clog 2 (s.card + 1) :=
    len.trans ((Nat.le_succ _).trans (Nat.le_pow_clog (by decide) _))
  have budget := (EnergyCycle.mergeBudget_le pow).trans (Nat.mul_le_mul_right _ len)
  rw [totals, List.length_scanl, Nat.mul_add]
  omega

/-- All options together, counting one additional comparison per facility
for its closed pattern. The bound also covers empty item lists. -/
theorem all_pricing_work {J : Type*} {R : J → Type*} [Fintype J] [∀ j, Fintype (R j)]
    (items : ∀ j, R j → Finset K) (costs weights : ∀ j, R j → K → ℝ) :
    (∑ j, (1 + ∑ r,
      let U := items j r
      let α := costs j r
      let β := weights j r
      U.card + EnergyCycle.mergeBudget (priceOrder U α β).length + (totals U α β).length)) ≤
      ∑ j, (1 + ∑ r,
        let n := (items j r).card
        1 + 3 * n * Nat.clog 2 (n + 1)) := by
  refine sum_le_sum fun j _ => Nat.add_le_add_left (sum_le_sum fun r _ => ?_) _
  apply (pricing_work (items j r) (costs j r) (weights j r)).trans
  generalize (items j r).card = n
  change 1 + n * (2 + Nat.clog 2 (n+1)) ≤ 1 + 3 * n * Nat.clog 2 (n+1)
  by_cases h : Nat.clog 2 (n+1) = 0
  · have bound := Nat.le_pow_clog (b := 2) (by decide) (n+1)
    rw [h, pow_zero] at bound
    simp [show n = 0 by omega]
  rw [mul_comm 3 n, mul_assoc]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left _ (by omega)) _

end Scan

section Delivery

/-- Clamping to the attribute domain extends the item costs monotonically
past the supplier interval. On the interval it changes no item argument.
At any feasible service, even in the exceptional zero-variance flow case,
the clamped attributes are feasible and minimize their total cost. -/
theorem bounded_attributes {K : Type*} {s : Finset K} {a b : ℝ}
    {lo hi t c : K → ℝ} (d : K → ℝ) {h : K → ℝ → ℝ}
    (box : ∀ i ∈ s, lo i ≤ hi i)
    (caps : a ≤ b → ∀ i ∈ s, lo i ≤ a + t i ∧ b + t i ≤ hi i)
    (hc : ∀ i ∈ s, 0 ≤ c i)
    (conc : ∀ i ∈ s, ConcaveOn ℝ (Icc (lo i) (hi i)) (h i))
    (mono : ∀ i ∈ s, MonotoneOn (h i) (Icc (lo i) (hi i))) :
    let y := fun x i => min (hi i) (max (lo i) (x + t i))
    let F := fun x => ∑ i ∈ s, (d i + c i * h i (y x i))
    ConcaveOn ℝ (Icc a b) F ∧ Monotone F ∧
      (∀ x ∈ Icc a b, ∀ i ∈ s, y x i = x + t i) ∧
      ∀ x (z : K → ℝ), (∀ i ∈ s, z i ∈ Icc (lo i) (hi i) ∧ x + t i ≤ z i) →
        (∀ i ∈ s, y x i ∈ Icc (lo i) (hi i) ∧ x + t i ≤ y x i) ∧
        F x ≤ ∑ i ∈ s, (d i + c i * h i (z i)) := by
  intro y F
  have dom (x : ℝ) (i) (hi' : i ∈ s) : y x i ∈ Icc (lo i) (hi i) :=
    ⟨le_min (box i hi') (le_max_left _ _), min_le_left _ _⟩
  have within (i) (hi' : i ∈ s) :
      Icc (a + t i) (b + t i) ⊆ Icc (lo i) (hi i) := by
    intro u hu
    have h := caps (le_of_add_le_add_right (hu.1.trans hu.2)) i hi'
    exact ⟨h.1.trans hu.1, hu.2.trans h.2⟩
  have eq (x : ℝ) (hx : x ∈ Icc a b) (i) (hi' : i ∈ s) : y x i = x + t i := by
    have hu := within i hi' (show x + t i ∈ Icc (a + t i) (b + t i) from
      ⟨add_le_add_left hx.1 _, add_le_add_left hx.2 _⟩)
    exact (congrArg (min (hi i)) (max_eq_right hu.1)).trans (min_eq_right hu.2)
  refine ⟨?_, ?_, eq, ?_⟩
  · apply (item_costs (a := a) (b := b) (d := d) (t := t) (h := h) hc
      (fun i hi' => (conc i hi').subset (within i hi') (convex_Icc _ _))
      (fun i hi' => (mono i hi').mono (within i hi'))).1.congr
    intro x hx
    exact sum_congr rfl fun i hi' => by rw [eq x hx i hi']
  · intro x z hx
    exact sum_le_sum fun i hi' => add_le_add_right (mul_le_mul_of_nonneg_left
      (mono i hi' (dom x i hi') (dom z i hi')
        (min_le_min le_rfl (max_le_max le_rfl (add_le_add_left hx _)))) (hc i hi')) _
  · intro x z hz
    refine ⟨fun i hi' => ⟨dom x i hi', le_min
      ((hz i hi').2.trans (hz i hi').1.2) (le_max_right _ _)⟩, ?_⟩
    exact sum_le_sum fun i hi' => add_le_add_right (mul_le_mul_of_nonneg_left
      (mono i hi' (dom x i hi') (hz i hi').1
        ((min_le_right _ _).trans (max_le (hz i hi').1.1 (hz i hi').2))) (hc i hi')) _

end Delivery

end Minlp.FacilityBounds
