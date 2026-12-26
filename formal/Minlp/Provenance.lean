module

public import Mathlib.LinearAlgebra.Pi
public import Mathlib.Algebra.Module.LinearMap.Basic
public import Mathlib.Algebra.Module.Equiv.Basic
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Algebra.Module.BigOperators
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Finset.Lattice.Fold
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Source-flow projection by a bounded circulation

The projection and separation results of
`report/theory/provenance-circulation-cuts/method.tex`. We work after
selection of independent rows and a column basis. Native affine functions
are linear maps on homogeneous coordinates (adjoin a constant 1).
Balances are expressed on cuts, including singleton cuts. Arc indices
allow parallel arcs. Both rational and real data are covered.
-/

noncomputable section
namespace Minlp.Provenance
open scoped Classical

variable {V E J H X K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
  [AddCommGroup X] [Module K X]

structure Network (E V : Type*) where
  src : E → V
  dst : E → V

namespace Network
variable (N : Network E V) [Fintype E]

def outgoing (W : Set V) := Finset.univ.filter fun e => N.src e ∈ W ∧ N.dst e ∉ W
def incoming (W : Set V) := Finset.univ.filter fun e => N.src e ∉ W ∧ N.dst e ∈ W

def balanced {M : Type*} [AddCommMonoid M] (f : E → M) : Prop :=
  ∀ W : Set V, ∑ e ∈ N.outgoing W, f e = ∑ e ∈ N.incoming W, f e

def circulation (lo hi : E → K) : Prop :=
  ∃ z, N.balanced z ∧ ∀ e, lo e ≤ z e ∧ z e ≤ hi e

end Network

/-- B restricted to the independent columns is an isomorphism.
The coordinate of the extra column is `none`. The omitted signature
coordinates are recovered linearly from the independent ones. -/
structure Data (E J H X K : Type*) [Field K] [AddCommGroup X] [Module K X] where
  basis : (J → K) ≃ₗ[K] (J → K)
  free : J → K
  recover : (J → K) →ₗ[K] (H → K)
  g : E → X →ₗ[K] (J → K)
  h : E → X →ₗ[K] (H → K)
  lower : E → Option J → X →ₗ[K] K
  upper : E → Option J → X →ₗ[K] K

namespace Data
variable (m : Data E J H X K) (N : Network E V)

def alpha := m.basis.symm m.free
def v (e : E) (j : J) : X →ₗ[K] K :=
  (LinearMap.proj j).comp (m.basis.symm.toLinearMap.comp (m.g e))

def decoded (x : X) (z : E → K) (e : E) : J → K :=
  m.basis.symm (m.g e x) - z e • m.alpha

def localBound (x : X) (e : E) (j : Option J) (w : K) : Prop :=
  0 ≤ w ∧ m.lower e j x ≤ w ∧ w ≤ m.upper e j x

def spanRows (x : X) : Prop := ∀ e, m.recover (m.g e x) = m.h e x

omit [LinearOrder K] [IsStrictOrderedRing K] in
private theorem decode_iff (x : X) (z : E → K) (e : E) (w : J → K) :
    m.basis w + z e • m.free = m.g e x ↔ w = m.decoded x z e := by
  rw [← eq_sub_iff_add_eq, ← m.basis.eq_symm_apply]
  simp only [map_sub, map_smul, decoded, alpha]

variable [Fintype E]

/-- The source system, before elimination, with one free label. -/
def Lift (x : X) : Prop :=
  ∃ (w : E → J → K) (z : E → K), N.balanced w ∧ N.balanced z ∧
    ∀ e, m.basis (w e) + z e • m.free = m.g e x ∧
      m.recover (m.basis (w e) + z e • m.free) = m.h e x ∧
      m.localBound x e none (z e) ∧ ∀ j, m.localBound x e (some j) (w e j)

omit [LinearOrder K] [IsStrictOrderedRing K] in
private theorem balanced_decoded {z : E → K} (hz : N.balanced z) (x : X) :
    N.balanced (m.decoded x z) ↔ N.balanced (fun e => m.g e x) := by
  unfold Network.balanced
  apply forall_congr'
  intro W
  simp only [decoded, Finset.sum_sub_distrib, ← map_sum, ← Finset.sum_smul, hz W,
    sub_left_inj, EmbeddingLike.apply_eq_iff_eq]

omit [IsStrictOrderedRing K] in
/-- With no extra label, solve for the basis flows without a circulation test. -/
theorem independent (x : X) :
    (∃ w : E → J → K, N.balanced w ∧ ∀ e, m.basis (w e) = m.g e x ∧
      m.recover (m.basis (w e)) = m.h e x ∧ ∀ j, m.localBound x e (some j) (w e j)) ↔
    (m.spanRows x ∧ N.balanced (fun e => m.g e x) ∧
      ∀ e j, m.localBound x e (some j) (m.v e j x)) := by
  constructor
  · rintro ⟨w, hw, h⟩
    refine ⟨fun e => ?_, fun W => ?_, fun e j => ?_⟩
    · rw [← (h e).1]
      exact (h e).2.1
    · simp_rw [← fun e => (h e).1, ← map_sum, hw W]
    · change m.localBound x e (some j) (m.basis.symm (m.g e x) j)
      rw [← (h e).1, LinearEquiv.symm_apply_apply]
      exact (h e).2.2 j
  · rintro ⟨span, bal, bounds⟩
    refine ⟨fun e => m.basis.symm (m.g e x), fun W => ?_, fun e => ?_⟩
    · simp only [← map_sum, bal W]
    · rw [LinearEquiv.apply_symm_apply]
      exact ⟨rfl, span e, bounds e⟩

/-- Candidate contributions from a single basis label. -/
def lowRows (e : E) (j : J) : Finset (X →ₗ[K] K) :=
  let a := m.alpha j
  let u := m.v e j
  if 0 < a then {a⁻¹ • (u - m.upper e (some j))}
  else if a < 0 then {a⁻¹ • u, a⁻¹ • (u - m.lower e (some j))}
  else ∅

def highRows (e : E) (j : J) : Finset (X →ₗ[K] K) :=
  let a := m.alpha j
  let u := m.v e j
  if 0 < a then {a⁻¹ • u, a⁻¹ • (u - m.lower e (some j))}
  else if a < 0 then {a⁻¹ • (u - m.upper e (some j))}
  else ∅

omit [Fintype E] in
theorem local_iff (x : X) (z : E → K) (e : E) (j : J) :
    m.localBound x e (some j) (m.decoded x z e j) ↔
    (m.alpha j = 0 → m.localBound x e (some j) (m.v e j x)) ∧
    (∀ f ∈ m.lowRows e j, f x ≤ z e) ∧ (∀ f ∈ m.highRows e j, z e ≤ f x) := by
  have id : m.decoded x z e j = m.v e j x - z e * m.alpha j := rfl
  rw [id]
  unfold lowRows highRows
  rcases lt_trichotomy 0 (m.alpha j) with hp | hz | hn
  · simp [hp, hp.ne', localBound, inv_mul_eq_div, div_le_iff₀ hp, le_div_iff₀ hp]
    constructor <;> intro h <;> repeat' first | apply And.intro | linarith
  · simp [← hz]
  · simp [hn, hn.ne, hn.not_gt, localBound, inv_mul_eq_div,
      div_le_iff_of_neg hn, le_div_iff_of_neg hn]
    constructor <;> intro h <;> repeat' first | apply And.intro | linarith

variable [Fintype J]

def lowers (e : E) : Finset (X →ₗ[K] K) :=
  insert 0 (insert (m.lower e none) (Finset.univ.biUnion (m.lowRows e)))
def uppers (e : E) : Finset (X →ₗ[K] K) :=
  insert (m.upper e none) (Finset.univ.biUnion (m.highRows e))

def lo (x : X) (e : E) := (m.lowers e).sup' (by simp [lowers]) (· x)
def hi (x : X) (e : E) := (m.uppers e).inf' (by simp [uppers]) (· x)

def fixed (x : X) (e : E) := ∀ j, m.alpha j = 0 → m.localBound x e (some j) (m.v e j x)

omit [Fintype E] in
theorem bounds_iff (x : X) (z : E → K) (e : E) :
    (m.localBound x e none (z e) ∧
      ∀ j, m.localBound x e (some j) (m.decoded x z e j)) ↔
    (m.fixed x e ∧ m.lo x e ≤ z e ∧ z e ≤ m.hi x e) := by
  simp only [local_iff]
  simp only [fixed, lo, hi, Finset.sup'_le_iff, Finset.le_inf'_iff, lowers, uppers,
    Finset.forall_mem_insert, LinearMap.zero_apply, Finset.mem_biUnion, Finset.mem_univ,
    true_and, forall_exists_index, localBound, forall_and]
  grind

/-- Exact elimination with one free label. The circulation itself also
certifies that every local interval is nonempty. -/
theorem projection (x : X) :
    m.Lift N x ↔ m.spanRows x ∧ N.balanced (fun e => m.g e x) ∧
      (∀ e, m.fixed x e) ∧ N.circulation (m.lo x) (m.hi x) := by
  constructor
  · rintro ⟨w,z,hw,hz,h⟩
    have wd : w = m.decoded x z := funext fun e => (m.decode_iff x z e _).mp (h e).1
    subst w
    have he (e) := (m.bounds_iff x z e).mp (h e).2.2
    refine ⟨fun e => ?_, (m.balanced_decoded N hz x).mp hw, fun e => (he e).1,
      z, hz, fun e => (he e).2⟩
    rw [← (h e).1]
    exact (h e).2.1
  · rintro ⟨span, bal, fixed, z, hz, he⟩
    refine ⟨m.decoded x z, z, (m.balanced_decoded N hz x).mpr bal, hz, fun e => ?_⟩
    have sig := (m.decode_iff x z e _).mpr rfl
    exact ⟨sig, sig ▸ span e, (m.bounds_iff x z e).mpr ⟨fixed e, he e⟩⟩

/-- Choose the affine pieces at a query. Their summed difference is
valid on every lift, with the full cut excess at that query. -/
theorem cut_row (x : X) (W : Set V) :
    ∃ row : X →ₗ[K] K,
      row x = (∑ e ∈ N.outgoing W, m.lo x e) - ∑ e ∈ N.incoming W, m.hi x e ∧
      ∀ y, m.Lift N y → row y ≤ 0 := by
  choose l hl el using fun e => Finset.exists_mem_eq_sup' (s := m.lowers e)
    (by simp [lowers]) (fun f => f x)
  choose u hu eu using fun e => Finset.exists_mem_eq_inf' (s := m.uppers e)
    (by simp [uppers]) (fun f => f x)
  refine ⟨(∑ e ∈ N.outgoing W, l e) - ∑ e ∈ N.incoming W, u e, ?_, ?_⟩
  · simp only [LinearMap.sub_apply, LinearMap.sum_apply, lo, hi, el, eu]
  · intro y h
    obtain ⟨z, hz, he⟩ := ((m.projection N y).mp h).2.2.2
    simp only [LinearMap.sub_apply, LinearMap.sum_apply, sub_nonpos]
    calc
      ∑ e ∈ N.outgoing W, l e y ≤ ∑ e ∈ N.outgoing W, z e :=
        Finset.sum_le_sum fun e _ => (Finset.le_sup' (fun f : X →ₗ[K] K => f y) (hl e)).trans (he e).1
      _ = ∑ e ∈ N.incoming W, z e := hz W
      _ ≤ ∑ e ∈ N.incoming W, u e y :=
        Finset.sum_le_sum fun e _ => (he e).2.trans (Finset.inf'_le (fun f : X →ₗ[K] K => f y) (hu e))

end Data

namespace Network
variable (N : Network E V) [Fintype E]

/-- Ordinary incidence balance at a single vertex, outgoing positive. -/
def net {M : Type*} [AddCommGroup M] (f : E → M) (v : V) :=
  ∑ e, ((if N.src e = v then f e else 0) - (if N.dst e = v then f e else 0))

theorem net_sum {M : Type*} [AddCommGroup M] (f : E → M) (W : Finset V) :
    ∑ v ∈ W, N.net f v =
      (∑ e ∈ N.outgoing W, f e) - ∑ e ∈ N.incoming W, f e := by
  unfold net outgoing incoming
  rw [Finset.sum_comm, Finset.sum_filter, Finset.sum_filter, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [Finset.sum_sub_distrib]
  by_cases h : N.src e ∈ W <;> by_cases g : N.dst e ∈ W <;> simp [h,g]

variable [Fintype V]

theorem balanced_iff {M : Type*} [AddCommGroup M] (f : E → M) :
    N.balanced f ↔ ∀ v, N.net f v = 0 := by
  constructor
  · intro h v
    have eq := N.net_sum f {v}
    rw [h, sub_self, Finset.sum_singleton] at eq
    exact eq
  · intro h W
    have eq := N.net_sum f W.toFinset
    simp only [h, Finset.sum_const_zero, Set.coe_toFinset] at eq
    exact sub_eq_zero.mp eq.symm

omit [LinearOrder K] [IsStrictOrderedRing K] in
private theorem net_total (f : E → K) : ∑ v, N.net f v = 0 := by
  rw [N.net_sum]
  simp [outgoing, incoming]

omit [LinearOrder K] [IsStrictOrderedRing K] [Fintype V] in
private theorem net_add (f g : E → K) (v : V) :
    N.net (f + g) v = N.net f v + N.net g v := by
  unfold net
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  by_cases h : N.src e = v <;> by_cases d : N.dst e = v <;> simp [h,d,add_comm]

/-- Capacities of the arcs entering the original graph from the supersource
and leaving it for the supersink after shifting every flow by its lower bound. -/
def supply (lo : E → K) (v : V) := max 0 (-N.net lo v)
def demand (lo : E → K) (v : V) := max 0 (N.net lo v)

omit [Fintype V] in
private theorem diff (lo : E → K) (v : V) :
    N.demand lo v - N.supply lo v = N.net lo v := by
  unfold demand supply
  rcases le_total 0 (N.net lo v) with h | h
  · rw [max_eq_right h, max_eq_left (neg_nonpos.mpr h), sub_zero]
  · rw [max_eq_left h, max_eq_right (neg_nonneg.mpr h), zero_sub, neg_neg]

def target (lo : E → K) := ∑ v, N.supply lo v

/-- A value-M flow between the two added terminals. -/
def fullFlow (lo hi : E → K) : Prop :=
  ∃ (y : E → K) (p q : V → K), (∀ e, 0 ≤ y e ∧ y e ≤ hi e - lo e) ∧
    (∀ v, 0 ≤ p v ∧ p v ≤ N.supply lo v) ∧ (∀ v, 0 ≤ q v ∧ q v ≤ N.demand lo v) ∧
    (∀ v, N.net y v = p v - q v) ∧ ∑ v, p v = N.target lo

/-- One maximum-flow query suffices. Its target is an upper bound
by the capacities of the added supersource arcs. -/
theorem circulation_iff_fullFlow (lo hi : E → K) :
    N.circulation lo hi ↔ N.fullFlow lo hi := by
  constructor
  · rintro ⟨z, hz, box⟩
    refine ⟨z - lo, N.supply lo, N.demand lo, fun e => ?_,
      fun _ => ⟨le_max_left _ _, le_rfl⟩, fun _ => ⟨le_max_left _ _, le_rfl⟩, ?_, rfl⟩
    · exact ⟨sub_nonneg.mpr (box e).1, sub_le_sub_right (box e).2 _⟩
    · intro v
      have eq := N.net_add (z - lo) lo v
      rw [sub_add_cancel, (N.balanced_iff _).mp hz v] at eq
      linarith only [eq, N.diff lo v]
  · rintro ⟨y,p,q,box,ps,qd,bal,goal⟩
    have psat := (Finset.sum_eq_sum_iff_of_le (s := Finset.univ)
      (fun v _ => (ps v).2)).mp goal
    have qt : ∑ v, q v = ∑ v, N.demand lo v := by
      have h := N.net_total y
      simp_rw [bal, Finset.sum_sub_distrib] at h
      have h' := N.net_total lo
      simp_rw [← N.diff lo, Finset.sum_sub_distrib] at h'
      unfold target at goal
      linarith only [h,h',goal]
    have qsat := (Finset.sum_eq_sum_iff_of_le (s := Finset.univ)
      (fun v _ => (qd v).2)).mp qt
    refine ⟨y + lo, (N.balanced_iff _).mpr ?_, fun e => ?_⟩
    · intro v
      rw [N.net_add, bal, psat v (Finset.mem_univ v), qsat v (Finset.mem_univ v)]
      linarith only [N.diff lo v]
    · exact ⟨le_add_of_nonneg_left (box e).1, le_sub_iff_add_le.mp (box e).2⟩

/-- Capacity of a terminal cut with source-side original vertices S. -/
def capacity (lo hi : E → K) (S : Finset V) :=
  (∑ e ∈ N.outgoing S, (hi e - lo e)) +
    (∑ v ∈ Sᶜ, N.supply lo v) + ∑ v ∈ S, N.demand lo v

theorem capacity_sub_target (lo hi : E → K) (S : Finset V) :
    N.capacity lo hi S - N.target lo =
      (∑ e ∈ N.outgoing S, hi e) - ∑ e ∈ N.incoming S, lo e := by
  have h := N.net_sum lo S
  simp_rw [← N.diff lo, Finset.sum_sub_distrib] at h
  unfold capacity target
  rw [Finset.sum_sub_distrib]
  linarith only [h, Finset.sum_add_sum_compl S (N.supply lo)]

end Network

namespace Data
variable (m : Data E J H X K) (N : Network E V) [Fintype E] [Fintype J]

/-- An empty local interval also gives a globally valid violated row. -/
theorem interval_row (x : X) (e : E) :
    ∃ row : X →ₗ[K] K, row x = m.lo x e - m.hi x e ∧
      ∀ y, m.Lift N y → row y ≤ 0 := by
  obtain ⟨l, hl, el⟩ := Finset.exists_mem_eq_sup' (s := m.lowers e)
    (by simp [lowers]) (fun f => f x)
  obtain ⟨u, hu, eu⟩ := Finset.exists_mem_eq_inf' (s := m.uppers e)
    (by simp [uppers]) (fun f => f x)
  refine ⟨l - u, by simp only [LinearMap.sub_apply, lo, hi, el, eu], ?_⟩
  intro y h
  obtain ⟨z, _, he⟩ := ((m.projection N y).mp h).2.2.2
  rw [LinearMap.sub_apply, sub_nonpos]
  exact (Finset.le_sup' (fun f : X →ₗ[K] K => f y) hl).trans
    (((he e).1.trans (he e).2).trans (Finset.inf'_le (fun f : X →ₗ[K] K => f y) hu))

/-- The separation proposition uses the sufficiency direction of Hoffman's
circulation criterion. That external theorem is an explicit hypothesis here.
The deficit-cut version below needs no such hypothesis. -/
theorem separation
    (hoffman : ∀ lo hi : E → K, (∀ e, lo e ≤ hi e) →
      (∀ W : Set V, ∑ e ∈ N.outgoing W, lo e ≤ ∑ e ∈ N.incoming W, hi e) →
      N.circulation lo hi)
    (x : X) (intervals : ∀ e, m.lo x e ≤ m.hi x e)
    (infeasible : ¬N.circulation (m.lo x) (m.hi x)) :
    ∃ (W : Set V) (row : X →ₗ[K] K), (∀ y, m.Lift N y → row y ≤ 0) ∧
      row x = (∑ e ∈ N.outgoing W, m.lo x e) - ∑ e ∈ N.incoming W, m.hi x e ∧
      0 < row x := by
  obtain ⟨W, gap⟩ := not_forall.mp (mt (hoffman _ _ intervals) infeasible)
  obtain ⟨row, eq, valid⟩ := m.cut_row N x W
  exact ⟨W, row, valid, eq, eq.symm ▸ sub_pos.mpr (lt_of_not_ge gap)⟩

variable [Fintype V]

/-- Turn any deficient cut of the auxiliary flow problem into a separating
affine inequality. The violation equals the capacity deficit exactly. -/
theorem separation_of_cut (x : X) (S : Finset V)
    (gap : N.capacity (m.lo x) (m.hi x) S < N.target (m.lo x)) :
    ∃ row : X →ₗ[K] K, (∀ y, m.Lift N y → row y ≤ 0) ∧
      row x = N.target (m.lo x) - N.capacity (m.lo x) (m.hi x) S ∧ 0 < row x := by
  obtain ⟨row, h, valid⟩ := m.cut_row N x ((S : Set V)ᶜ)
  have out : N.outgoing ((S : Set V)ᶜ) = N.incoming S := by
    ext e
    simp [Network.outgoing, Network.incoming]
  have inc : N.incoming ((S : Set V)ᶜ) = N.outgoing S := by
    ext e
    simp [Network.outgoing, Network.incoming]
  rw [out, inc] at h
  have eq := N.capacity_sub_target (m.lo x) (m.hi x) S
  refine ⟨row, valid, ?_, ?_⟩ <;> linarith only [eq, h, gap]

end Data
end Minlp.Provenance
