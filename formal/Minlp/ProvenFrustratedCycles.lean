module

public import Minlp.FrustratedMW
public import Minlp.FrustratedWalks
public import Minlp.TreatmentMaster

@[expose] public section

/-!
# Frustrated cycles, capacities and exact passes

Connect the walk representation to packing by edge sets. In a pass, a
negative search at an earlier start remains valid through every later
route. A complete pass therefore supplies the covering premise of the
multiplicative weights analysis. The capacity cap also covers repeated
edges, with a monotone last step on the coefficient lattice.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.Frustrated

variable {V E C : Type*} {u v : E → V} {b : E → Bool}

/-- The upper bound on the packing and on its coefficient-lattice rounding.
It suffices that parallel edges have the same sign. -/
theorem rounded_cap [Fintype V] [DecidableEq V] [Fintype C] [Fintype E] [DecidableEq E]
    (loopless : ∀ e, u e ≠ v e)
    (rev : ∀ i e j f, Edge u v i e j → Edge u v j f i → b e = b f)
    (m : C → E → ℕ) (θ : C → ℝ) (c : E → ℝ)
    (hj : ∀ j, Eulerian u v (m j) ∧ OddMask (m j) b)
    (nn : ∀ j, 0 ≤ θ j) (cap : ∀ e, load m θ e ≤ c e)
    (K k : ℝ) {g : ℝ} (hg : 0 < g) :
    let B := K + ∑ j, θ j
    let U := K + (∑ e, c e) / 3
    B ≤ U ∧ k + g * (⌈(B-k)/g⌉ : ℤ) ≤ k + g * (⌈(U-k)/g⌉ : ℤ) := by
  have hc := cap_third m θ nn cap (fun j =>
    (extract b u v (m j) loopless rev (hj j).1 (hj j).2).1)
  have h := add_le_add_right hc K
  exact ⟨h, add_le_add_right (mul_le_mul_of_nonneg_left (Int.cast_le.mpr
    (Int.ceil_mono (div_le_div_of_nonneg_right (sub_le_sub_right h k) hg.le))) hg.le) k⟩

private theorem start_seen {i j : V} {l : List (V × E)} (h : Walk (Edge u v) i l j)
    {e : E} (he : e ∈ l.map Prod.snd) :
    ∃ a, (a,e) ∈ l ∧ (u e = a ∨ v e = a) := by
  induction l generalizing i with
  | nil => simp at he
  | cons p l ih =>
    rcases p with ⟨a,f⟩
    obtain ⟨rfl,k,hk,w⟩ := h
    rcases List.mem_cons.mp he with rfl|ht
    · refine ⟨_,List.mem_cons_self,?_⟩
      rcases hk with h'|h'
      · exact Or.inl h'.1
      · exact Or.inr h'.2
    · obtain ⟨r,hr,ha⟩ := ih w ht
      exact ⟨r,List.mem_cons_of_mem _ hr,ha⟩

/-- A simple open path, or a vertex-simple closed walk of at least three
steps, uses each undirected edge at most once. -/
private theorem simple_edges {i j : V} {l : List (V × E)} (w : Walk (Edge u v) i l j)
    (nd : (l.map Prod.fst).Nodup)
    (last : j ∉ l.map Prod.fst ∨ i = j ∧ 3 ≤ l.length) :
    (l.map Prod.snd).Nodup := by
  induction l generalizing i with
  | nil => simp
  | cons p l ih =>
    rcases p with ⟨a,e⟩
    obtain ⟨rfl,k,hk,wt⟩ := w
    obtain ⟨hni,nt⟩ := List.nodup_cons.mp nd
    have hnj : j ∉ l.map Prod.fst := by
      rcases last with hj|⟨rfl,_⟩
      · exact fun h => hj (List.mem_cons_of_mem _ h)
      · exact hni
    refine List.nodup_cons.mpr ⟨fun he => ?_,ih wt nt (.inl hnj)⟩
    obtain ⟨r,hr,ha⟩ := start_seen wt he
    have hne : i ≠ r := by
      intro hi
      exact hni (List.mem_map.mpr ⟨(r,e),hr,hi.symm⟩)
    have eq : k = r := by
      unfold Edge at hk
      grind
    subst r
    match l with
    | [] => simp at hr
    | (y,f)::t =>
      obtain ⟨rfl,z,hy,wz⟩ := wt
      have hf : e = f := by
        rcases List.mem_cons.mp hr with hf|ht
        · exact congrArg Prod.snd hf
        · exact ((List.nodup_cons.mp nt).1 (List.mem_map.mpr ⟨(k,e),ht,rfl⟩)).elim
      subst f
      have hz : z = i := by
        unfold Edge at hk hy
        grind
      subst z
      match t with
      | [] =>
        change i = j at wz
        rcases last with hx|⟨_,hx⟩
        · exact hx (List.mem_cons.mpr (Or.inl wz.symm))
        · simp at hx
      | (x,g)::s =>
        have hx : i = x := wz.1
        exact hni (List.mem_cons_of_mem _ (List.mem_cons.mpr (Or.inl hx)))

theorem cycle_cost [DecidableEq E] {i : V} {l : List (V × E)}
    (h : Cycle (Edge u v) b i l) (d : E → ℝ) :
    (∑ e ∈ (l.map Prod.snd).toFinset, d e) = cost d l :=
  List.sum_toFinset d (simple_edges h.1 h.2.2.1 (.inr ⟨rfl,h.2.2.2⟩))

theorem cost_mono {d d' : E → ℝ} (h : ∀ e, d e ≤ d' e) (l : List (V × E)) :
    cost d l ≤ cost d' l := by
  induction l with
  | nil => exact le_rfl
  | cons p _ ih =>
    simp only [cost,List.map_cons,List.sum_cons] at *
    exact add_le_add (h p.2) ih

end Minlp.Frustrated

namespace Minlp.FrustratedMW.Network

open Minlp.Frustrated

variable {V E C : Type*} [DecidableEq E] (u v : E → V) (b : E → Bool)
    (G : Network E C)

/-- Every column is a simple frustrated cycle and every such cycle has
a column. The choice of starting vertex need not be unique. -/
structure Columns : Prop where
  valid : ∀ k, ∃ i l, Cycle (Edge u v) b i l ∧ G.edges k = (l.map Prod.snd).toFinset
  full : ∀ i l, Cycle (Edge u v) b i l → ∃ k, G.edges k = (l.map Prod.snd).toFinset

/-- A successful opposite-copy search supplies an eligible column even
when extracting the cycle removes the start vertex. -/
theorem route_exists (cols : Columns u v b G) (loopless : ∀ e, u e ≠ v e)
    (rev : ∀ i e j f, Edge u v i e j → Edge u v j f i → b e = b f)
    {i : V} {l : List (V × E)} (h : Cover (Edge u v) b i false l i true)
    {d : E → ℝ} (hd : ∀ e, 0 ≤ d e) :
    ∃ k, G.length d k ≤ Frustrated.cost d l ∧ ∃ γ : ℝ, 0 < γ ∧
      (∀ e ∈ G.edges k, γ ≤ G.cap e) ∧ ∃ e ∈ G.edges k, γ = G.cap e := by
  have hl (x e) : ¬Edge u v x e x := by
    rintro (⟨h₁,h₂⟩|⟨h₁,h₂⟩) <;> exact loopless e (h₁.trans h₂.symm)
  obtain ⟨j,t,ht,_,hc⟩ := packing_oracle _ b hl rev hd h
  obtain ⟨k,hk⟩ := cols.full j t ht
  refine ⟨k,?_,G.increment k⟩
  rwa [length,hk,cycle_cost ht]

variable [Fintype E]

/-- Exact scans with the set of starts already exhausted in this phase.
A successful search may extract any simple frustrated subcycle. -/
inductive Scan : ℝ → (E → ℝ) → (C → ℝ) → Set V → Prop
  | start : Scan G.δ G.initial (fun _ => 0) ∅
  | check {a d θ S i} (prev : Scan a d θ S)
      (clear : ∀ l, Cover (Edge u v) b i false l i true →
        min 1 ((1+G.ε)*a) ≤ Frustrated.cost d l) : Scan a d θ (insert i S)
  | route {a d θ S i l j t k γ} (prev : Scan a d θ S)
      (active : a < 1) (path : Cover (Edge u v) b i false l i true)
      (short : Frustrated.cost d l < min 1 ((1+G.ε)*a))
      (simple : Cycle (Edge u v) b j t) (sub : t.Sublist l)
      (edges : G.edges k = (t.map Prod.snd).toFinset)
      (small : ∀ e ∈ G.edges k, γ ≤ G.cap e)
      (sat : ∃ e ∈ G.edges k, γ = G.cap e) :
      Scan a (G.update d k γ) (bump θ k γ) S
  | pass {a d θ} (prev : Scan a d θ Set.univ) : Scan ((1+G.ε)*a) d θ ∅

private theorem scan_invariant (cols : Columns u v b G) {a d θ S}
    (h : Scan u v b G a d θ S) :
    G.Run a d θ ∧ (∀ e, 0 < d e) ∧
      ∀ i ∈ S, ∀ l, Cover (Edge u v) b i false l i true →
        min 1 ((1+G.ε)*a) ≤ Frustrated.cost d l := by
  induction h with
  | start =>
    exact ⟨.start,fun e => div_pos (mul_pos G.δ_pos (G.pos.trans_le G.bounds))
      (G.positive e),fun _ h => h.elim⟩
  | check _ clear ih =>
    refine ⟨ih.1,ih.2.1,fun r hr => ?_⟩
    rcases hr with rfl|hs
    · exact clear
    · exact ih.2.2 r hs
  | @route a d θ S i l j t k γ _ active _ short simple sub edges small sat ih =>
    obtain ⟨e,_,he⟩ := sat
    have hγ : 0 < γ := he.symm ▸ G.positive e
    have step (f : E) : d f ≤ G.update d k γ f := by
      apply le_mul_of_one_le_right (ih.2.1 f).le
      apply le_add_of_nonneg_right
      refine mul_nonneg G.eps.le (div_nonneg ?_ (G.positive f).le)
      unfold charge
      split
      · exact hγ.le
      · exact le_rfl
    refine ⟨ih.1.route active hγ small ?_,fun f => (ih.2.1 f).trans_le (step f),
      fun r hr s hs => (ih.2.2 r hr s hs).trans (cost_mono step s)⟩
    rw [length,edges,cycle_cost simple]
    exact (cheaper (fun f => (ih.2.1 f).le) sub).trans_lt short
  | pass _ ih =>
    refine ⟨ih.1.pass (fun k => ?_),ih.2.1,fun _ h => h.elim⟩
    obtain ⟨i,l,hl,hk⟩ := cols.valid k
    rw [length,hk,cycle_cost hl]
    exact ih.2.2 i (Set.mem_univ i) l ((opposite _ _ _ _).mpr ⟨hl.1,hl.2.1⟩)

/-- The approximation for a complete exact all-start scan on the retained graph. -/
theorem scan_approximation [Fintype C] (cols : Columns u v b G) {a d θ S}
    (h : Scan u v b G a d θ S) (done : 1 ≤ a) :
    0 < G.congestion θ ∧ G.Packing (fun k => θ k / G.congestion θ) ∧
      ∀ w, G.Packing w → G.factor * value w < value (fun k => θ k / G.congestion θ) :=
  G.approximation (scan_invariant u v b G cols h).1 done

end Minlp.FrustratedMW.Network

namespace Minlp.Frustrated

variable {C E V J : Type*} [Fintype C] [Fintype E]

/-- Lifted packing with the actual linear and product coefficients.
Only atoms of nonzero price need be nonnegative. The support rows
may hold to a common lower threshold instead of one. -/
theorem lifted_floor [Fintype V] [DecidableEq V] [Fintype J]
    (u v : E → V) (L : V → ℝ) (Q : E → ℝ) (x : V → ℝ) (p : E → ℝ)
    (m : C → V ⊕ E → ℕ) (θ : C → ℝ) {r κ φ : ℝ} (ν z : J → ℝ)
    (minima : ∀ j, ν j ≤ z j) (nn : ∀ j, 0 ≤ θ j)
    (cap : ∀ e, load m θ e ≤ |coeff u v L Q e|) :
    let s := coeff u v L Q
    let a := fun e => atom (sign (s e)) (lifted u v x p e)
    let K := κ + (∑ j, ν j) + base s
    let f := κ + (∑ j, z j) + ((∑ i, L i*x i) + ∑ e, Q e*p e)
    (∀ e, s e ≠ 0 → 0 ≤ a e) →
    (∀ j, 0 < θ j → r ≤ ∑ e, (m j e : ℝ)*a e) →
    f ≤ φ → K + r * ∑ j, θ j ≤ f ∧ f ≤ φ := by
  intro s a K f hv support obj
  refine ⟨packing m θ (v := fun e => max (a e) 0) nn cap
    (fun e => le_max_right _ _) (fun j hj => (support j hj).trans
      (sum_le_sum fun e _ => mul_le_mul_of_nonneg_left (le_max_left _ _) (Nat.cast_nonneg _)))
    ?_ le_rfl, obj⟩
  have term (e : V ⊕ E) : |s e| * max (a e) 0 = |s e| * a e := by
    by_cases he : s e = 0
    · simp [he]
    · rw [max_eq_left (hv e he)]
  change κ + (∑ j, ν j) + base s + (∑ e, |s e| * max (a e) 0) ≤ _
  unfold f
  rw [atoms,add_assoc,show (∑ e, |s e| * max (a e) 0) = ∑ e, |s e| * a e from
    sum_congr rfl fun e _ => term e]
  exact add_le_add_left (add_le_add_right (sum_le_sum fun j _ => minima j) _) _

variable (m : C → E → ℕ) (c : E → ℝ)

private def negLoad (e : E) : (C → ℝ) →ₗ[ℝ] ℝ :=
  -∑ j, (m j e : ℝ) • LinearMap.proj j

private def negSum : (C → ℝ) →ₗ[ℝ] ℝ := -∑ j, LinearMap.proj j

omit [Fintype E] in
private theorem negLoad_eval (e : E) (x : C → ℝ) :
    negLoad m e x = -load m x e := by
  simp only [negLoad,load,LinearMap.neg_apply,LinearMap.sum_apply,
    LinearMap.smul_apply,LinearMap.proj_apply,smul_eq_mul,mul_comm]

private theorem negSum_eval (x : C → ℝ) : negSum x = -∑ j, x j := by
  simp only [negSum,LinearMap.neg_apply,LinearMap.sum_apply,LinearMap.proj_apply]

/-- Packing and covering attain the same optimum, also for an empty
column family. Each column needs at least one incidence. -/
theorem packing_duality (hc : ∀ e, 0 ≤ c e) (inc : ∀ j, 1 ≤ ∑ e, m j e) :
    ∃ θ : C → ℝ, ∃ w : E → ℝ,
      (∀ j, 0 ≤ θ j) ∧ (∀ e, load m θ e ≤ c e) ∧
      (∀ e, 0 ≤ w e) ∧ (∀ j, 1 ≤ ∑ e, (m j e : ℝ)*w e) ∧
      (∑ j, θ j) = ∑ e, c e * w e := by
  let F : Set (C → ℝ) := {x | (∀ j, 0 ≤ x j) ∧ ∀ e, load m x e ≤ c e}
  have h0 : (0 : C → ℝ) ∈ F := by
    exact ⟨fun _ => le_rfl, fun e => by simpa [load] using hc e⟩
  have compact : IsCompact F := by
    have closed : IsClosed F := by
      simp only [F,Set.ofPred_and,Set.ofPred_forall]
      refine (isClosed_iInter fun j => isClosed_le continuous_const (continuous_apply j)).inter
        (isClosed_iInter fun _ => isClosed_le ?_ continuous_const)
      unfold load
      fun_prop
    refine (isCompact_Icc (a := fun _ : C => (0 : ℝ)) (b := fun _ => ∑ e, c e)).of_isClosed_subset
      closed ?_
    intro x hx
    refine ⟨hx.1,fun j => (single_le_sum (fun a _ => hx.1 a) (mem_univ j)).trans ?_⟩
    have h := packing m x (r := 1) (v := fun _ => 1) (K := 0) (φ := ∑ e,c e)
      hx.1 hx.2 (fun _ => zero_le_one) (fun i _ => by
        simp only [mul_one]
        exact_mod_cast inc i) (by simp) le_rfl
    simpa using h
  obtain ⟨θ,hθ,best⟩ := compact.exists_isMaxOn ⟨_,h0⟩
    (show Continuous fun x : C → ℝ => ∑ j,x j from by fun_prop).continuousOn
  have bound : IsGLB {w | ∃ x : C → ℝ, (∀ j, 0 ≤ LinearMap.proj (R := ℝ) j x) ∧
      (∀ e, -c e ≤ negLoad m e x) ∧ negSum x = w} (-(∑ j,θ j)) := by
    simp only [LinearMap.proj_apply,negLoad_eval,neg_le_neg_iff,negSum_eval]
    refine IsLeast.isGLB ⟨⟨θ,hθ.1,hθ.2,rfl⟩,?_⟩
    rintro _ ⟨x,hx,hc',rfl⟩
    exact neg_le_neg (best (show x ∈ F from ⟨hx,hc'⟩))
  obtain ⟨w,hw,h⟩ := TreatmentPaths.partial_duality (fun j => LinearMap.proj j)
    (fun _ => 0) (negLoad m) (fun e => -c e) negSum bound
  simp only [zero_mul,LinearMap.proj_apply,negSum_eval,negLoad_eval] at h
  have dual (j : C) : 1 ≤ ∑ e, (m j e : ℝ)*w e := by
    have hj := h (fun i => if j = i then 1 else 0) 0 le_rfl
      (fun _ => ite_nonneg zero_le_one le_rfl)
    simp [load,mul_comm] at hj
    simpa only [mul_comm] using hj
  refine ⟨θ,w,hθ.1,hθ.2,hw,dual,le_antisymm ?_ ?_⟩
  · have hp := packing m θ (r := 1) (K := 0) (φ := ∑ e,c e * w e)
      hθ.1 hθ.2 hw (fun j _ => dual j) (by simp) le_rfl
    simpa using hp
  · have hs := h 0 1 zero_le_one (fun _ => le_rfl)
    simpa [load,mul_comm] using hs

end Minlp.Frustrated
