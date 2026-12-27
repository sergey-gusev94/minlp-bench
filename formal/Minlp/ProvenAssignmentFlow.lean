module

public import Minlp.AssignmentFlowRecognition
public import Minlp.ShortestAugmentBellman
public import Minlp.ShortestAugmentDijkstra
public import Minlp.RationalFeasibility

@[expose] public section

/-!
# Real costs and work counts for uniform-clique assignment flow

For `report/topics/assignment-flow/method.tex`. Every assignment value, flow
cost, trail cost and certificate comparison is rational-linear in the input
costs and prices. A rational linear map can preserve all comparisons needed
in a finite instance at once. This transfers the rational network theorems
to arbitrary real data without perturbing ties or changing the graph.
-/

noncomputable section
namespace Minlp.AssignmentFlow
open Finset ShortestAugment
open scoped Classical

variable {I G : Type*}

/-- A strictly order-preserving projection on any specified finite list. -/
private theorem comparisons {K : Type*} [Finite K] (z : K → ℝ) :
    ∃ L : ℝ →ₗ[ℚ] ℚ, ∀ i j, L (z i) ≤ L (z j) ↔ z i ≤ z j := by
  let P := {p : K × K // z p.1 < z p.2}
  obtain ⟨L,_,pos⟩ := strict_retraction (fun p : P => z p.val.2 - z p.val.1)
    (fun p => sub_pos.mpr p.property)
  have lt (i j) (h : z i < z j) : L (z i) < L (z j) := by
    have h' : 0 < L (z j - z i) := pos ⟨(i,j),h⟩
    rwa [map_sub,sub_pos] at h'
  refine ⟨L,fun i j => ⟨fun h => le_of_not_gt fun gt => (lt j i gt).not_ge h,?_⟩⟩
  intro h
  rcases h.eq_or_lt with eq | smaller
  · exact (congrArg L eq).le
  exact (lt i j smaller).le

structure RealModel (I G : Type*) where
  allowed : I → Finset G
  unary : I → G → ℝ
  pair : G → ℝ
  constant : ℝ
  options : ∀ i, (allowed i).Nonempty
  nonneg : ∀ g, 0 ≤ pair g

namespace RealModel

variable (D : RealModel I G)

/-- Costs play no role in the graph, the encoding or feasibility. -/
abbrev shape : Model I G := ⟨D.allowed,fun _ _ => 0,fun _ => 0,0,D.options,fun _ => le_rfl⟩

abbrev project (L : ℝ →ₗ[ℚ] ℚ) (nn : ∀ g, 0 ≤ L (D.pair g)) : Model I G :=
  ⟨D.allowed,fun i g => L (D.unary i g),fun g => L (D.pair g),L D.constant,D.options,nn⟩

variable [Fintype I] [Fintype G]

abbrev Arc (D : RealModel I G) := D.shape.Arc

def cost : D.Arc → ℝ :=
  Sum.elim (fun _ => 0)
    (Sum.elim (fun e => D.unary e.1 e.2.val) (fun e => D.pair e.1 * e.2.val))

def H (g : G) (k : ℕ) : ℝ := D.pair g * k * ((k : ℝ) - 1) / 2

def value (x : I → G) :=
  D.constant + (∑ i, D.unary i (x i)) + ∑ g, D.H g (Model.count x g)

def full (f : Finset D.Arc) := D.shape.network.feasible (Fintype.card I) f

def optimal (n : ℕ) (f : Finset D.Arc) :=
  D.shape.network.feasible n f ∧
  ∀ g, D.shape.network.feasible n g → (∑ e ∈ f, D.cost e) ≤ ∑ e ∈ g, D.cost e

private theorem map_nat (L : ℝ →ₗ[ℚ] ℚ) (x : ℝ) (k : ℕ) :
    L (x * k) = L x * k := by
  simpa [mul_comm] using retract_mul L (k : ℚ) x

variable {D} {L : ℝ →ₗ[ℚ] ℚ} (nn : ∀ g, 0 ≤ L (D.pair g))

omit [Fintype I] [Fintype G] in
private theorem map_H (g : G) (k : ℕ) : L (D.H g k) = (D.project L nn).H g k := by
  let t := (k : ℚ) * (k - 1 : ℚ) / 2
  have eq : D.H g k = (t : ℝ) * D.pair g := by unfold H t; push_cast; ring
  rw [eq,retract_mul]
  simp only [Model.H,t]
  ring

private theorem map_value (x : I → G) : L (D.value x) = (D.project L nn).value x := by
  simp only [value,Model.value,map_add,map_sum,map_H nn]

omit [Fintype G] in
private theorem map_cost (e : D.Arc) : L (D.cost e) = (D.project L nn).network.cost e := by
  rcases e with i | (u | s)
  · exact map_zero L
  · rfl
  exact map_nat _ _ _

omit [Fintype G] in
private theorem map_flow (f : Finset D.Arc) :
    L (∑ e ∈ f, D.cost e) = (D.project L nn).network.value f := by
  rw [map_sum]
  exact sum_congr rfl fun e _ => map_cost nn e

omit [Fintype G] in
private theorem decode_transfer {f : Finset D.Arc} {x : I → G}
    (d : Model.Decodes (M := D.project L nn) f x) : Model.Decodes (M := D.shape) f x :=
  ⟨d.allowed,d.all_active,d.unique,d.conserved⟩

/-- The full integral flows form a nonempty finite set. -/
theorem network_exists (D : RealModel I G) :
    ∃ f, D.optimal (Fintype.card I) f := by
  obtain ⟨f,hf,_⟩ := D.shape.network_min
  have ne : (univ.filter D.full).Nonempty := ⟨f,mem_filter.mpr ⟨mem_univ _,hf⟩⟩
  obtain ⟨g,hg,low⟩ := exists_min_image _ (fun g => ∑ e ∈ g, D.cost e) ne
  exact ⟨g,(mem_filter.mp hg).2,fun k hk => low k (mem_filter.mpr ⟨mem_univ _,hk⟩)⟩

/-- Every integral minimum-cost full flow decodes to a real-cost optimum.
Only comparisons among finitely many assignments and flows are needed. -/
theorem optimal_decode {f : Finset D.Arc} (opt : D.optimal (Fintype.card I) f) :
    ∃ x, Model.Decodes (M := D.shape) f x ∧
      D.constant + (∑ e ∈ f, D.cost e) = D.value x ∧
      ∀ y, D.shape.valid y → D.value x ≤ D.value y := by
  let v (g : Finset D.Arc) := D.constant + ∑ e ∈ g, D.cost e
  let z : Option G ⊕ (I → G) ⊕ Finset D.Arc → ℝ :=
    Sum.elim (fun o => o.elim 0 D.pair) (Sum.elim D.value v)
  obtain ⟨L,h⟩ := comparisons z
  have nn (g) : 0 ≤ L (D.pair g) :=
    (map_zero L) ▸ (h (.inl none) (.inl (some g))).mpr (D.nonneg g)
  have projected : (D.project L nn).network.Optimal (Fintype.card I) f := by
    refine ⟨opt.1,fun g hg => ?_⟩
    have cmp : L (v f) ≤ L (v g) := (h (.inr (.inr f)) (.inr (.inr g))).mpr
      (add_le_add le_rfl (opt.2 g hg))
    dsimp only [v] at cmp
    rw [map_add,map_add,add_le_add_iff_left,map_flow nn f,map_flow nn g] at cmp
    exact cmp
  obtain ⟨x,d,e,least⟩ := Model.optimal_decode projected
  have eq : L (v f) = L (D.value x) := by
    dsimp only [v]
    rw [map_value nn,map_add,map_flow nn]
    exact e
  refine ⟨x,decode_transfer nn d,le_antisymm
    ((h (.inr (.inr f)) (.inr (.inl x))).mp eq.le)
    ((h (.inr (.inl x)) (.inr (.inr f))).mp eq.ge),fun y hy => ?_⟩
  apply (h (.inr (.inl x)) (.inr (.inl y))).mp
  change L (D.value x) ≤ L (D.value y)
  rw [map_value nn,map_value nn]
  exact least y hy

section Prices

open Model (count Vertex group sink)

variable (D)

def adjusted (p : G → ℝ) (i : I) (g : G) := D.unary i g + p g

def penalty (p : G → ℝ) (g : G) (k : ℕ) := D.H g k - p g * k

def alpha (p : G → ℝ) (i : I) := (D.allowed i).inf' (D.options i) (D.adjusted p i)

def beta (p : G → ℝ) (g : G) :=
  (range (D.shape.cap g + 1)).inf' ⟨0,mem_range.mpr (Nat.succ_pos _)⟩ (D.penalty p g)

def bound (p : G → ℝ) := D.constant + (∑ i, D.alpha p i) + ∑ g, D.beta p g

structure Certificate (x : I → G) (p : G → ℝ) : Prop where
  unary : ∀ i g, g ∈ D.allowed i → D.adjusted p i (x i) ≤ D.adjusted p i g
  down : ∀ g, 0 < count x g → D.pair g * (count x g - 1 : ℝ) ≤ p g
  up : ∀ g, count x g < D.shape.cap g → p g ≤ D.pair g * count x g

private theorem split (x : I → G) (p : G → ℝ) :
    D.value x = D.constant + (∑ i, D.adjusted p i (x i)) + ∑ g, D.penalty p g (count x g) := by
  have fee : (∑ i, p (x i)) = ∑ g, p g * (count x g : ℝ) := by
    rw [← sum_fiberwise univ x (fun i => p (x i))]
    refine sum_congr rfl fun g _ => ?_
    rw [sum_congr (g := fun _ => p g) rfl
      (fun i hi => congrArg p (mem_filter.mp hi).2),sum_const,nsmul_eq_mul,mul_comm]
    rfl
  simp only [value,adjusted,penalty,sum_add_distrib,sum_sub_distrib,fee]
  ring

variable {D} {x : I → G} {p : G → ℝ}

theorem lower_bound (hx : D.shape.valid x) (p : G → ℝ) : D.bound p ≤ D.value x := by
  rw [D.split x p]
  refine add_le_add (add_le_add le_rfl (sum_le_sum fun i _ => ?_)) (sum_le_sum fun g _ => ?_)
  · exact inf'_le _ (hx i)
  exact inf'_le _ (mem_range.mpr (Nat.lt_succ_of_le (D.shape.capacity hx g)))

omit [Fintype G] in
private theorem penalty_min (cert : D.Certificate x p) (g : G)
    (j : ℕ) (cap : j ≤ D.shape.cap g) :
    D.penalty p g (count x g) ≤ D.penalty p g j := by
  unfold penalty H
  rcases lt_trichotomy j (count x g) with lt | eq | gt
  · have step : (j : ℝ) + 1 ≤ count x g := by exact_mod_cast lt
    have gap := sub_nonneg.mpr (show (j : ℝ) ≤ count x g by linarith)
    have down := mul_nonneg (sub_nonneg.mpr (cert.down g (Nat.zero_lt_of_lt lt))) gap
    linarith only [down,mul_nonneg (D.nonneg g) (mul_nonneg gap (sub_nonneg.mpr step))]
  · rw [eq]
  have step : (count x g : ℝ) + 1 ≤ j := by exact_mod_cast gt
  have gap := sub_nonneg.mpr (show (count x g : ℝ) ≤ j by linarith)
  have up := mul_nonneg (sub_nonneg.mpr (cert.up g (gt.trans_le cap))) gap
  linarith only [up,mul_nonneg (D.nonneg g) (mul_nonneg gap (sub_nonneg.mpr step))]

/-- Real group prices certify optimality independently of the flow. -/
theorem certificate (hx : D.shape.valid x) (cert : D.Certificate x p) :
    D.value x = D.bound p ∧ ∀ y, D.shape.valid y → D.value x ≤ D.value y := by
  have eq : D.value x = D.bound p := by
    refine le_antisymm ?_ (lower_bound hx p)
    rw [D.split x p]
    refine add_le_add (add_le_add le_rfl (sum_le_sum fun i _ => ?_)) (sum_le_sum fun g _ => ?_)
    · exact le_inf' _ _ (cert.unary i)
    exact le_inf' _ _ fun j hj => penalty_min cert g j (Nat.le_of_lt_succ (mem_range.mp hj))
  exact ⟨eq,fun y hy => eq.le.trans (lower_bound hy p)⟩

def prices (π : Vertex I G → ℝ) (g : G) := π sink - π (group g)

def residual (D : RealModel I G) (f : Finset D.Arc) (e : D.Arc) :=
  if e ∈ f then -D.cost e else D.cost e

def valid (D : RealModel I G) (f : Finset D.Arc) (π : Vertex I G → ℝ) :=
  ∀ e, 0 ≤ D.residual f e + π (D.shape.network.tail f e) - π (D.shape.network.head f e)

variable {f : Finset D.Arc} {π : Vertex I G → ℝ}

omit [Fintype G] in
private theorem mapped_residual (e : D.Arc) :
    L (D.residual f e) = (D.project L nn).network.price f e := by
  unfold Network.price residual
  rw [← map_cost nn e]
  split_ifs <;> first | rfl | exact map_neg L (D.cost e) | contradiction

private theorem residual_transfer (hp : D.valid f π) {z : ℝ}
    (prove : ∀ (L : ℝ →ₗ[ℚ] ℚ) (nn : ∀ g, 0 ≤ L (D.pair g)),
      (D.project L nn).network.Valid f (L ∘ π) → 0 ≤ L z) : 0 ≤ z := by
  let r (e) := D.residual f e + π (D.shape.network.tail f e) - π (D.shape.network.head f e)
  let values : Option G ⊕ Option D.Arc → ℝ :=
    Sum.elim (fun o => o.elim 0 D.pair) (fun o => o.elim z r)
  obtain ⟨L,h⟩ := comparisons values
  have pos (a) : 0 ≤ L (values a) ↔ 0 ≤ values a := by
    have q : L 0 ≤ L (values a) ↔ 0 ≤ values a := h (.inl none) a
    rwa [map_zero] at q
  have nn (g) : 0 ≤ L (D.pair g) := (pos (.inl (some g))).mpr (D.nonneg g)
  refine (pos (.inr none)).mp (prove L nn ?_)
  intro e
  have v : 0 ≤ L (r e) := (pos (.inr (some e))).mpr (hp e)
  unfold r at v
  rw [map_sub,map_add,mapped_residual nn (f := f) e] at v
  let P := (D.project L nn).network
  change 0 ≤ P.price f e + L (π (P.tail f e)) - L (π (P.head f e)) at v
  change 0 ≤ P.reduced f (L ∘ π) e
  unfold Network.price Network.tail Network.head at v
  unfold Network.reduced
  split_ifs at v ⊢ <;> simp only [Function.comp_apply] <;> linarith only [v]

/-- No ordering assumption is needed on the parallel arcs used by a full flow. -/
theorem prices_from_potentials (d : Model.Decodes (M := D.shape) f x)
    (hp : D.valid f π) : D.Certificate x (prices π) := by
  have cert (L : ℝ →ₗ[ℚ] ℚ) (nn : ∀ g, 0 ≤ L (D.pair g))
      (v : (D.project L nn).network.Valid f (L ∘ π)) :=
    Model.Decodes.certificate (x := x) (M := D.project L nn)
      ⟨d.allowed,d.all_active,d.unique,d.conserved⟩ v
  constructor
  · intro i g hg
    apply sub_nonneg.mp
    refine residual_transfer hp fun L nn v => ?_
    rw [adjusted,adjusted,prices,prices,map_sub,map_add,map_add,map_sub,map_sub]
    exact sub_nonneg.mpr ((cert L nn v).unary i g hg)
  · intro g hk
    apply sub_nonneg.mp
    refine residual_transfer hp fun L nn v => ?_
    rw [prices,mul_sub,mul_one,map_sub,map_sub,map_sub,map_nat]
    simpa only [project,Model.prices,Function.comp_apply,mul_sub,mul_one] using
      sub_nonneg.mpr ((cert L nn v).down g hk)
  intro g hk
  apply sub_nonneg.mp
  refine residual_transfer hp fun L nn v => ?_
  rw [prices,map_sub,map_sub,map_nat]
  exact sub_nonneg.mpr ((cert L nn v).up g hk)

end Prices

section Paths

open Model (Vertex)

def price (D : RealModel I G) (f P : Finset D.Arc) := ∑ e ∈ P, D.residual f e

/-- All trail comparisons include ties. -/
def shortest (D : RealModel I G) (f P : Finset D.Arc) :=
  let N := D.shape.network
  N.Trail f N.s N.t P ∧ ∀ Q, N.Trail f N.s N.t Q → D.price f P ≤ D.price f Q

inductive Run (D : RealModel I G) : ℕ → Finset D.Arc → Prop
  | start : Run D 0 ∅
  | step {n f P} : Run D n f → D.shortest f P → Run D (n+1) (Network.push f P)

variable {f P : Finset D.Arc} {n : ℕ}

omit [Fintype G] in
private theorem trail {a b : Vertex I G} :
    D.shape.network.Trail f a b P ↔ (D.project L nn).network.Trail f a b P := by
  constructor <;> intro h <;> induction h with
  | nil => exact .nil
  | snoc _ fresh ih => exact ih.snoc fresh

/-- Include each trail followed by one extra edge. This suffices to lift
a shortest-path inequality, even when the edge repeats. -/
private def extension (D : RealModel I G) (f P : Finset D.Arc) (e : Option D.Arc) :=
  D.price f P + e.elim 0 (D.residual f)

private structure Preserves (D : RealModel I G) (L : ℝ →ₗ[ℚ] ℚ) (nn : ∀ g, 0 ≤ L (D.pair g)) :
    Prop where
  flows : ∀ (f g : Finset D.Arc), (D.project L nn).network.value f ≤ (D.project L nn).network.value g ↔
    (∑ e ∈ f, D.cost e) ≤ ∑ e ∈ g, D.cost e
  paths : ∀ (f P Q : Finset D.Arc) (e : Option D.Arc),
    (∑ j ∈ P, (D.project L nn).network.price f j) ≤
      (∑ j ∈ Q, (D.project L nn).network.price f j) +
        e.elim 0 ((D.project L nn).network.price f) ↔ D.price f P ≤ D.extension f Q e

private theorem project_paths (D : RealModel I G) :
    ∃ L nn, Preserves D L nn := by
  let z : Option G ⊕ Finset D.Arc ⊕ (Finset D.Arc × Finset D.Arc × Option D.Arc) → ℝ :=
    Sum.elim (fun o => o.elim 0 D.pair)
      (Sum.elim (fun f => ∑ e ∈ f, D.cost e) (fun p => D.extension p.1 p.2.1 p.2.2))
  obtain ⟨L,h⟩ := comparisons z
  have nn (g) : 0 ≤ L (D.pair g) :=
    (map_zero L) ▸ (h (.inl none) (.inl (some g))).mpr (D.nonneg g)
  refine ⟨L,nn,fun f g => ?_,fun f P Q e => ?_⟩
  · rw [← map_flow nn f,← map_flow nn g]
    exact h (.inr (.inl f)) (.inr (.inl g))
  have cmp : L (D.extension f P none) ≤ L (D.extension f Q e) ↔
      D.extension f P none ≤ D.extension f Q e :=
    h (.inr (.inr (f,P,none))) (.inr (.inr (f,Q,e)))
  have mapped (A : Finset D.Arc) : L (D.price f A) =
      ∑ i ∈ A, (D.project L nn).network.price f i := by
    rw [price,map_sum]
    exact sum_congr rfl fun i _ => mapped_residual nn i
  cases e <;> simp only [extension,Option.elim,add_zero,map_add] at cmp ⊢
  · rw [mapped,mapped] at cmp
    exact cmp
  rw [mapped,mapped,mapped_residual nn] at cmp
  exact cmp

omit [Fintype G] in
private theorem Preserves.shortest_iff (proj : Preserves D L nn) :
    D.shortest f P ↔ (D.project L nn).network.Shortest f P := by
  have cmp (Q : Finset D.Arc) :
      (∑ j ∈ P, (D.project L nn).network.price f j) ≤
        (∑ j ∈ Q, (D.project L nn).network.price f j) ↔ D.price f P ≤ D.price f Q := by
    simpa only [extension,Option.elim,add_zero] using proj.paths f P Q none
  exact ⟨fun h => ⟨(trail nn).mp h.1,fun Q t =>
    (cmp Q).mpr (h.2 Q ((trail nn).mpr t))⟩,
    fun h => ⟨(trail nn).mpr h.1,fun Q t => (cmp Q).mp (h.2 Q ((trail nn).mp t))⟩⟩

omit [Fintype G] in
private theorem Preserves.run_iff (proj : Preserves D L nn) :
    D.Run n f ↔ (D.project L nn).network.Run n f := by
  constructor <;> intro r
  · induction r with
    | start => exact .start
    | step _ s ih => exact ih.step ((proj.shortest_iff nn).mp s)
  induction r with
  | start => exact .start
  | step _ s ih => exact ih.step ((proj.shortest_iff nn).mpr s)

/-- In a real-cost model every shortest-path tie choice is optimal at
every intermediate value. A run attaining the number of items exists. -/
theorem ssp (D : RealModel I G) :
    (∃ f, D.Run (Fintype.card I) f) ∧ ∀ n f, D.Run n f → D.optimal n f := by
  obtain ⟨L,nn,proj⟩ := project_paths D
  obtain ⟨g,hg⟩ := (D.project L nn).run_exists
  refine ⟨⟨g,(proj.run_iff nn).mpr hg⟩,fun n f run => ?_⟩
  have opt := (Network.ssp (D.project L nn).initial_valid ((proj.run_iff nn).mp run)).1
  exact ⟨opt.1,fun h hh => (proj.flows f h).mp (opt.2 h hh)⟩

/-- Real residual potentials exist at every optimum. A shortest trail to
each vertex can start anywhere, corresponding to the zero-cost super-source. -/
theorem potentials (opt : D.optimal n f) : ∃ π, D.valid f π := by
  obtain ⟨L,nn,proj⟩ := project_paths D
  let N := (D.project L nn).network
  have rat : N.Optimal n f := ⟨opt.1,fun g hg => (proj.flows f g).mpr (opt.2 g hg)⟩
  obtain ⟨w,hw⟩ := Network.optimum_potentials (D.project L nn).initial_valid rat
  have ends (v : Vertex I G) : ∃ P, (∃ a, N.Trail f a v P) ∧
      ∀ Q, (∃ a, N.Trail f a v Q) → D.price f P ≤ D.price f Q := by
    let pool := univ.filter fun P => ∃ a, N.Trail f a v P
    have ne : pool.Nonempty := ⟨∅,mem_filter.mpr ⟨mem_univ _,v,.nil⟩⟩
    obtain ⟨P,hP,h⟩ := exists_min_image _ (D.price f) ne
    exact ⟨P,(mem_filter.mp hP).2,fun Q hQ => h Q (mem_filter.mpr ⟨mem_univ _,hQ⟩)⟩
  choose P trailTo least using ends
  refine ⟨fun v => D.price f (P v),fun e => ?_⟩
  obtain ⟨a,ha⟩ := trailTo (N.tail f e)
  obtain ⟨Q,hQ,le⟩ := ha.append_bound (e := e) hw
  have bound := (proj.paths f Q _ (some e)).mp le
  have via : D.price f (P (N.head f e)) ≤ D.price f (P (N.tail f e)) + D.residual f e :=
    (least _ Q ⟨a,hQ⟩).trans bound
  exact sub_nonneg.mpr (via.trans_eq (add_comm _ _))

end Paths

section Checking

open Model (count)

variable (D)

/-- One adjusted-cost comparison for each allowed choice and two
conditional marginal comparisons for each group. -/
abbrev Check (D : RealModel I G) := (Σ i, ↥(D.allowed i)) ⊕ G × Bool

def check (x : I → G) (p : G → ℝ) : D.Check → Prop
  | .inl ⟨i,g⟩ => D.adjusted p i (x i) ≤ D.adjusted p i g.val
  | .inr (g,false) => 0 < count x g → D.pair g * (count x g - 1 : ℝ) ≤ p g
  | .inr (g,true) => count x g < D.shape.cap g → p g ≤ D.pair g * count x g

omit [Fintype G] in
theorem check_iff (x : I → G) (p : G → ℝ) :
    (∀ k, D.check x p k) ↔ D.Certificate x p := by
  constructor
  · exact fun h => ⟨fun i g hg => h (.inl ⟨i,g,hg⟩),
      fun g => h (.inr (g,false)),fun g => h (.inr (g,true))⟩
  rintro cert (⟨i,g,hg⟩ | ⟨g,_ | _⟩)
  · exact cert.unary i g hg
  · exact cert.down g
  exact cert.up g

/-- The capacities and counts are accumulated on the very same item arcs.
The comparison count is linear in the number of arcs when unused groups
are omitted. -/
theorem check_size (used : ∀ g, ∃ i, g ∈ D.allowed i) :
    Fintype.card D.Check = (∑ i, (D.allowed i).card) + 2 * Fintype.card G ∧
    Fintype.card D.Check ≤ 2 * Fintype.card D.Arc := by
  have cap (g) : 1 ≤ D.shape.cap g := by
    obtain ⟨i,hi⟩ := used g
    exact card_pos.mpr ⟨i,mem_filter.mpr ⟨mem_univ _,hi⟩⟩
  have slots : (∑ g, D.shape.cap g) = ∑ i, (D.allowed i).card := by
    simp only [Model.cap,card_filter]
    rw [sum_comm]
    simp
  have lower := sum_le_sum (s := univ) (fun g _ => cap g)
  rw [slots,sum_const,card_univ,smul_eq_mul,mul_one] at lower
  simp only [Check,Fintype.card_sum,Fintype.card_sigma,Fintype.card_prod,Fintype.card_bool,
    Fintype.card_coe,Arc,D.shape.sizes.2]
  change _ = _ ∧ _ ≤ 2 * (Fintype.card I + 2 * ∑ i, (D.allowed i).card)
  omega

omit [Fintype G] in
theorem accumulate {x : I → G} (ok : D.shape.valid x) (g : G) :
    (∑ a : (Σ i, ↥(D.allowed i)), if a.2.val = g then (1 : ℕ) else 0) = D.shape.cap g ∧
    (∑ a : (Σ i, ↥(D.allowed i)), if a.2.val = g ∧ x a.1 = g then (1 : ℕ) else 0)
      = count x g := by
  have row (i : I) :
      (∑ a : ↥(D.allowed i), if a.val = g then (1 : ℕ) else 0) =
        if g ∈ D.allowed i then 1 else 0 := by
    rw [← Finset.sum_subtype (D.allowed i) (fun _ => Iff.rfl) (fun a => if a = g then (1 : ℕ) else 0)]
    simp
  constructor
  · rw [Fintype.sum_sigma,Model.cap,card_filter]
    exact sum_congr rfl fun i _ => row i
  rw [Fintype.sum_sigma,count,card_filter]
  refine sum_congr rfl fun i _ => ?_
  by_cases hi : x i = g
  · simpa [hi,show g ∈ D.allowed i from hi ▸ ok i] using row i
  simp [hi]

end Checking
end RealModel

end Minlp.AssignmentFlow

namespace Minlp.ShortestAugment.Network
open Finset
open scoped Classical

variable {V E : Type*} [Fintype E] (N : Network V E)

def outgoing (f : Finset E) (v : V) := univ.filter (fun e => N.tail f e = v)

/-- The new frontier is obtained by adding just the new vertex's outgoing
arcs and dropping stale entries. No previous key needs to be recomputed. -/
theorem queue_step {f : Finset E} {A : Finset V} {π D : V → ℚ} {e : E}
    (active : e ∈ N.frontier f A) :
    let x := N.head f e
    let B := insert x A
    N.frontier f B = ((N.frontier f A) ∪ N.outgoing f x).filter (fun j => N.head f j ∉ B) ∧
      (∀ j ∈ N.frontier f A, N.key f π (N.settle f π D e) j = N.key f π D j) ∧
      Disjoint (N.outgoing f x) (univ.filter (fun j => N.tail f j ∈ A)) := by
  intro x B
  have new := (mem_filter.mp active).2.2
  refine ⟨?_,fun j hj => ?_,disjoint_left.mpr ?_⟩
  · ext j
    simp [frontier,outgoing,B]
    tauto
  · have ne : N.tail f j ≠ N.head f e := fun eq => new (eq ▸ (mem_filter.mp hj).2.1)
    simp [key,settle,ne]
  intro j hj old
  have eq : N.tail f j = N.head f e := (mem_filter.mp hj).2
  exact new (eq ▸ (mem_filter.mp old).2)

variable [Fintype V]

/-- Every settled vertex is distinct. Scanning its outgoing arcs once
uses at most E tentative keys in the entire search. -/
theorem queue_counts {f : Finset E} {A : Finset V} {π D : V → ℚ} {n : ℕ}
    (scan : N.Scan f π n A D) :
    n < Fintype.card V ∧ (∑ v ∈ A, (N.outgoing f v).card) ≤ Fintype.card E := by
  have h := card_le_univ A
  rw [scan.size] at h
  refine ⟨h,(sum_le_sum_of_subset (subset_univ A)).trans ?_⟩
  have eq := sum_fiberwise univ (N.tail f) (fun _ => (1 : ℕ))
  simpa [outgoing] using eq.le

/-- The Bellman recurrence relaxes each incoming arc once per round.
There are V − 1 rounds for each augmentation and one final potential search. -/
theorem bellman_scans (n : ℕ) (f : Fin (n+1) → Finset E) :
    (∑ k, ∑ _ ∈ range (Fintype.card V - 1),
      ∑ v, (univ.filter (fun e => N.head (f k) e = v)).card) =
      (n+1) * (Fintype.card V - 1) * Fintype.card E := by
  have passes (k) : (∑ v, (univ.filter (fun e => N.head (f k) e = v)).card) = Fintype.card E := by
    simpa using sum_fiberwise univ (N.head (f k)) (fun _ => (1 : ℕ))
  simp [passes,mul_assoc]

end Minlp.ShortestAugment.Network
