module

public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Analysis.Convex.Slope
public import Mathlib.Analysis.LocallyConvex.Separation
public import Mathlib.Topology.Algebra.Module.FiniteDimension
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.Fintype.Option
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Finset.Max
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Common-factor anchor hulls

The single-anchor construction in Supplement B uses one line per leaf.
We prove the support bound directly. Each step places an atom at the largest
selected average and removes at least one line, including ties. This also
constructs simultaneous selections, avoiding the need to compute all pairwise
line intersections. The resulting call function has the characterization
used by `ReciprocalAnchor.ManyLeaf.envelope_le_iff` in minlp-notes.

`Law.Envelope.fits_iff` characterizes all feasible finite laws by call
dominance. `hull_interval` and `hull_witness` describe the continuous graph.
`integer_hull_interval` and `integer_hull_witness` do the same for consecutive
integer inputs, using mean-preserving rounding. These results concern
finite combinations over ℝ and make no bit complexity claim.
-/

namespace Minlp.AnchorEnvelope
noncomputable section

/-- Masses need not sum to one in the recursive subproblems. -/
structure Law where
  size : ℕ
  p : Fin size → ℝ
  x : Fin size → ℝ

def Law.total (μ : Law) : ℝ := ∑ i, μ.p i
def Law.mean (μ : Law) : ℝ := ∑ i, μ.p i * μ.x i
def Law.call (μ : Law) (s : ℝ) : ℝ := ∑ i, μ.p i * max (μ.x i - s) 0

def Law.Valid (μ : Law) (a b : ℝ) : Prop :=
  ∀ i, 0 ≤ μ.p i ∧ a ≤ μ.x i ∧ μ.x i ≤ b

/-- The chosen submass at each atom gives two moments for one leaf. -/
def Law.Select (μ : Law) (q w : ℝ) : Prop :=
  ∃ r : Fin μ.size → ℝ, (∀ i, 0 ≤ r i ∧ r i ≤ μ.p i) ∧
    (∑ i, r i) = q ∧ (∑ i, r i * μ.x i) = w

private def Law.above (μ : Law) (q w : ℝ) : Prop :=
  ∃ u, w ≤ u ∧ μ.Select q u

private abbrev empty : Law := ⟨0, Fin.elim0, Fin.elim0⟩

private abbrev Law.add (μ : Law) (p x : ℝ) : Law :=
  ⟨μ.size+1, Fin.cons p μ.p, Fin.cons x μ.x⟩

private theorem add_sel {μ : Law} {p x q w t : ℝ} (ht : 0 ≤ t) (htp : t ≤ p)
    (h : μ.Select q w) : (μ.add p x).Select (t+q) (t*x+w) := by
  obtain ⟨r, hr, rfl, rfl⟩ := h
  refine ⟨Fin.cons t r, ?_, ?_, ?_⟩
  · intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa [Law.add] using And.intro ht htp
    · simpa [Law.add] using hr j
  · simp [Law.add, Fin.sum_univ_succ]
  · simp [Law.add, Fin.sum_univ_succ]

/-- A residual problem with a required last point (Q,M).
No lower bound on individual requested moments is needed here. -/
private theorem build {ι : Type} (S : Finset ι) (q w : ι → ℝ) (Q M a b : ℝ)
    (hQ : 0 ≤ Q) (hM : a*Q ≤ M)
    (hEnd : 0 < Q → ∃ j ∈ S, q j = Q ∧ w j = M)
    (hZero : Q = 0 → M = 0)
    (hb : ∀ j ∈ S, 0 ≤ q j ∧ q j ≤ Q ∧ w j ≤ b*q j ∧ w j ≤ M-a*(Q-q j)) :
    ∃ μ : Law, μ.size ≤ S.card ∧ μ.Valid a b ∧ μ.total = Q ∧ μ.mean = M ∧
      (∀ j ∈ S, μ.above (q j) (w j)) ∧
      ∀ s c, μ.call s ≤ c ↔ 0 ≤ c ∧ ∀ j ∈ S, w j - q j*s ≤ c := by
  classical
  induction S using Finset.strongInductionOn generalizing q w Q M b with
  | _ S ih =>
    rcases hQ.eq_or_lt with hz | hpos
    · have hm := hZero hz.symm
      refine ⟨empty, Nat.zero_le _, by intro i; exact Fin.elim0 i,
        by simp [Law.total, empty, hz.symm], by simp [Law.mean, empty, hm], ?_, ?_⟩
      · intro j hj
        obtain ⟨hj0,hjQ,hjw,_⟩ := hb j hj
        have z : q j = 0 := by linarith
        rw [z, mul_zero] at hjw
        refine ⟨0, hjw, Fin.elim0, ?_, ?_, ?_⟩
        · intro i; exact Fin.elim0 i
        · simp [empty, z]
        · simp [empty]
      · intro s c
        simp only [Law.call, empty, Finset.univ_eq_empty, Finset.sum_empty]
        refine ⟨fun hc => ⟨hc, fun j hj => ?_⟩, And.left⟩
        obtain ⟨hj0,hjQ,hjw,_⟩ := hb j hj
        have z : q j = 0 := by linarith
        rw [z, mul_zero] at hjw
        simpa [z] using hjw.trans hc
    obtain ⟨e,he,hqe,hwe⟩ := hEnd hpos
    have hex : (S.filter fun i => 0 < q i).Nonempty :=
      ⟨e, Finset.mem_filter.mpr ⟨he, hqe ▸ hpos⟩⟩
    obtain ⟨i,hi,hmax⟩ := Finset.exists_max_image _ (fun i => w i / q i) hex
    obtain ⟨hiS,hip⟩ := Finset.mem_filter.mp hi
    let x := w i / q i
    have hx : x * q i = w i := div_mul_cancel₀ _ hip.ne'
    have hw : ∀ j ∈ S, w j ≤ x * q j := by
      intro j hj
      obtain ⟨hj₀,_,hjw,_⟩ := hb j hj
      rcases hj₀.eq_or_lt with hjz | hjp
      · simpa [← hjz] using hjw
      exact (div_le_iff₀ hjp).mp (hmax j (Finset.mem_filter.mpr ⟨hj,hjp⟩))
    obtain ⟨_,hiQ,hbi,hai⟩ := hb i hiS
    have hxb : x ≤ b := (div_le_iff₀ hip).mpr hbi
    have hax : a ≤ x := by
      have heM := hw e he
      rw [hwe,hqe] at heM
      by_contra! hxa
      have hstrict := mul_lt_mul_of_pos_right hxa hpos
      linarith
    let T := S.filter (fun j => q i < q j)
    have hT : T ⊂ S := by
      refine ⟨Finset.filter_subset _ _, fun h => ?_⟩
      exact lt_irrefl _ (Finset.mem_filter.mp (h hiS)).2
    obtain ⟨μ,hn,hval,ht,hm,hsel,hcall⟩ :=
      ih T hT (fun j => q j - q i) (fun j => w j - w i) (Q-q i) (M-w i) x
        (sub_nonneg.mpr hiQ) (by linarith) (by
          intro h
          exact ⟨e,Finset.mem_filter.mpr ⟨he, by linarith⟩,by simp [hqe],by simp [hwe]⟩)
        (by
          intro h
          have heM := hw e he
          rw [hwe,hqe, show Q = q i by linarith, hx] at heM
          rw [h,mul_zero] at hai
          linarith)
        (by
          intro j hj
          obtain ⟨hjS,hjgt⟩ := Finset.mem_filter.mp hj
          obtain ⟨_,hjQ,_,haj⟩ := hb j hjS
          exact ⟨by linarith,by linarith,by nlinarith [hw j hjS],by linarith⟩)
    refine ⟨μ.add (q i) x, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · have hcard := Finset.card_lt_card hT
      change μ.size + 1 ≤ S.card
      omega
    · intro j
      refine Fin.cases ?_ (fun k => ?_) j
      · simpa [Law.add] using And.intro hip.le (And.intro hax hxb)
      · exact ⟨by simpa [Law.add] using (hval k).1,
          by simpa [Law.add] using (hval k).2.1,
          by simpa [Law.add] using (hval k).2.2.trans hxb⟩
    · unfold Law.total at ht
      simp [Law.total, Law.add, Fin.sum_univ_succ, ht]
    · unfold Law.mean at hm
      simp [Law.mean, Law.add, Fin.sum_univ_succ, hm, mul_comm (q i) x, hx]
    · intro j hj
      rcases le_or_gt (q j) (q i) with hle | hgt
      · have hs : μ.Select 0 0 := ⟨fun _ => 0,fun k => ⟨le_rfl,(hval k).1⟩,by simp,by simp⟩
        refine ⟨q j*x, by simpa [mul_comm] using hw j hj, ?_⟩
        simpa using add_sel (x := x) (hb j hj).1 hle hs
      obtain ⟨u, hu, hs⟩ := hsel j (Finset.mem_filter.mpr ⟨hj,hgt⟩)
      refine ⟨q i*x+u, by nlinarith, ?_⟩
      simpa using add_sel (x := x) hip.le le_rfl hs
    · intro s c
      have eq : (μ.add (q i) x).call s = q i * max (x-s) 0 + μ.call s := by
        simp [Law.add, Law.call, Fin.sum_univ_succ]
      rw [eq, add_comm, ← le_sub_iff_add_le, hcall]
      by_cases h : x ≤ s
      · rw [max_eq_right (sub_nonpos.mpr h),mul_zero,sub_zero]
        refine ⟨fun hc => ⟨hc.1,fun j hj => ?_⟩,fun hc => ⟨hc.1,fun j hj => ?_⟩⟩
        · nlinarith [(hw j hj).trans (mul_le_mul_of_nonneg_right h (hb j hj).1)]
        obtain ⟨hjS,hjgt⟩ := Finset.mem_filter.mp hj
        nlinarith [hw j hjS, mul_le_mul_of_nonneg_right h (sub_nonneg.mpr hjgt.le)]
      rw [max_eq_left (sub_nonneg.mpr (le_of_not_ge h))]
      refine ⟨fun hc => ⟨by nlinarith,fun j hj => ?_⟩,fun hc => ⟨by nlinarith [hc.2 i hiS],
        fun j hj => ?_⟩⟩
      · rcases le_or_gt (q j) (q i) with hle | hgt
        · nlinarith [hw j hj,mul_le_mul_of_nonneg_left hle (by linarith : 0 ≤ x-s)]
        have htj := hc.2 j (Finset.mem_filter.mpr ⟨hj,hgt⟩)
        nlinarith
      · nlinarith [hc.2 j (Finset.mem_filter.mp hj).1]

variable {μ : Law} {a b m q w : ℝ}

private theorem Law.Select.complement (h : μ.Select q w) :
    μ.Select (μ.total-q) (μ.mean-w) := by
  obtain ⟨r, hr, rfl, rfl⟩ := h
  refine ⟨fun i => μ.p i - r i, fun i => ?_, ?_, ?_⟩
  · have := hr i
    constructor <;> linarith
  · simp [Law.total, Finset.sum_sub_distrib]
  · simp [Law.mean, sub_mul, Finset.sum_sub_distrib]

private theorem Law.above.exact (h : μ.above q w) (ht : μ.total = 1)
    (hq : 0 ≤ q ∧ q ≤ 1) (hw : μ.mean*q ≤ w) : μ.Select q w := by
  obtain ⟨u,hu,r,hr,hrq,hru⟩ := h
  rcases hw.eq_or_lt with he | hl
  · refine ⟨fun i => μ.p i*q,fun i => ?_,?_,?_⟩
    · obtain ⟨hr₀,hrp⟩ := hr i
      exact ⟨mul_nonneg (hr₀.trans hrp) hq.1,mul_le_of_le_one_right (hr₀.trans hrp) hq.2⟩
    · rw [← Finset.sum_mul]
      exact (congrArg (· * q) ht).trans (one_mul q)
    · simp_rw [mul_right_comm _ q]
      rw [← Finset.sum_mul]
      exact he
  have hd : 0 < u-μ.mean*q := sub_pos.mpr (hl.trans_le hu)
  let t := (w-μ.mean*q)/(u-μ.mean*q)
  have pt : 0 ≤ t := div_nonneg (sub_nonneg.mpr hw) hd.le
  have nt : 0 ≤ 1-t := sub_nonneg.mpr ((div_le_one hd).mpr (by linarith))
  refine ⟨fun i => t*r i+(1-t)*(q*μ.p i),fun i => ?_,?_,?_⟩
  · obtain ⟨hr₀,hrp⟩ := hr i
    refine ⟨add_nonneg (mul_nonneg pt hr₀) (mul_nonneg nt
      (mul_nonneg hq.1 (hr₀.trans hrp))), ?_⟩
    have hh := mul_le_of_le_one_left (hr₀.trans hrp) hq.2
    nlinarith [mul_le_mul_of_nonneg_left hrp pt, mul_le_mul_of_nonneg_left hh nt]
  · change ∑ i, μ.p i = 1 at ht
    simp only [Finset.sum_add_distrib, ← Finset.mul_sum, hrq,ht]
    ring
  · simp only [add_mul, mul_assoc, Finset.sum_add_distrib, ← Finset.mul_sum, hru]
    have hmul : t*(u-μ.mean*q)= w-μ.mean*q := div_mul_cancel₀ _ hd.ne'
    unfold Law.mean at hmul
    linarith

/-- Only one of a leaf's two lines is needed, even when they tie at m. -/
theorem prune (hq : 0 ≤ q ∧ q ≤ 1) {s c : ℝ} (hz : 0 ≤ c) (hm : m-s ≤ c) :
    (w-q*s ≤ c ∧ m-w-(1-q)*s ≤ c) ↔
      (if m*q ≤ w then w-q*s else m-w-(1-q)*s) ≤ c := by
  split_ifs with h
  · refine ⟨And.left, fun hl => ⟨hl, ?_⟩⟩
    rcases le_total s m with hs | hs
    · nlinarith [mul_nonneg hq.1 (sub_nonneg.mpr hs)]
    · nlinarith [mul_nonneg (sub_nonneg.mpr hq.2) (sub_nonneg.mpr hs)]
  · refine ⟨And.right, fun hl => ⟨?_,hl⟩⟩
    rcases le_total s m with hs | hs
    · nlinarith [mul_nonneg (sub_nonneg.mpr hq.2) (sub_nonneg.mpr hs)]
    · nlinarith [mul_nonneg hq.1 (sub_nonneg.mpr hs)]

variable {n : ℕ}

/-- McCormick bounds for each pair, including the complementary leaf. -/
def Bounds (a b m : ℝ) (q w : Fin n → ℝ) : Prop :=
  a ≤ m ∧ m ≤ b ∧ ∀ j, 0 ≤ q j ∧ q j ≤ 1 ∧ a*q j ≤ w j ∧ w j ≤ b*q j ∧
    a*(1-q j) ≤ m-w j ∧ m-w j ≤ b*(1-q j)

def Law.Fits (μ : Law) (a b m : ℝ) (q w : Fin n → ℝ) : Prop :=
  μ.Valid a b ∧ μ.total = 1 ∧ μ.mean = m ∧ ∀ j, μ.Select (q j) (w j)

/-- Pointwise epigraph of the maximum of all call lines. -/
abbrev Law.Envelope (μ : Law) (m : ℝ) (q w : Fin n → ℝ) : Prop :=
  ∀ s c, μ.call s ≤ c ↔ 0 ≤ c ∧ m-s ≤ c ∧ ∀ j,
    w j-q j*s ≤ c ∧ m-w j-(1-q j)*s ≤ c

/-- The call function equals the maximum of both exterior lines and both lines
of every leaf, with all leaf moments realized on a common law of size ≤ n+1. -/
theorem small_law {q w : Fin n → ℝ} (h : Bounds a b m q w) :
    ∃ μ : Law, μ.size ≤ n+1 ∧ μ.Fits a b m q w ∧ μ.Envelope m q w := by
  let mass : Option (Fin n) → ℝ
    | none => 1
    | some j => if m*q j ≤ w j then q j else 1-q j
  let value : Option (Fin n) → ℝ
    | none => m
    | some j => if m*q j ≤ w j then w j else m-w j
  have hB (i) (_ : i ∈ Finset.univ) : 0 ≤ mass i ∧ mass i ≤ 1 ∧
      value i ≤ b*mass i ∧ value i ≤ m-a*(1-mass i) := by
    cases i with
    | none => simp [mass,value,h.2.1]
    | some j =>
      obtain ⟨h₀,h₁,h₂,h₃,h₄,h₅⟩ := h.2.2 j
      simp only [mass,value]
      split_ifs <;> refine ⟨?_,?_,?_,?_⟩ <;> linarith
  obtain ⟨μ,hn,hv,ht,hm,hs,he⟩ := build Finset.univ mass value 1 m a b (by norm_num)
    (by simpa using h.1) (fun _ => ⟨none,Finset.mem_univ _,rfl,rfl⟩) (by simp) hB
  refine ⟨μ,by simpa using hn,⟨hv,ht,hm,fun j => ?_⟩,fun s c => ?_⟩
  · obtain ⟨h₀,h₁,_⟩ := h.2.2 j
    have hh := hs (some j) (Finset.mem_univ _)
    by_cases hp : m*q j ≤ w j
    · simp only [mass,value,ite_eq_left hp] at hh
      exact hh.exact ht ⟨h₀,h₁⟩ (by rwa [hm])
    · simp only [mass,value,ite_eq_right hp] at hh
      have hc := hh.exact ht ⟨by linarith,by linarith⟩ (by rw [hm]; linarith)
      simpa [ht,hm] using hc.complement
  · rw [he]
    simp only [Finset.mem_univ, forall_true_left, Option.forall, mass, value, one_mul]
    refine ⟨fun ⟨hz,hm',hh⟩ => ⟨hz,hm',fun j => ?_⟩,
      fun ⟨hz,hm',hh⟩ => ⟨hz,hm',fun j => ?_⟩⟩
    · apply (prune ⟨(h.2.2 j).1,(h.2.2 j).2.1⟩ hz hm').mpr
      specialize hh j
      split_ifs at * <;> assumption
    · have := (prune ⟨(h.2.2 j).1,(h.2.2 j).2.1⟩ hz hm').mp (hh j)
      split_ifs at * <;> assumption

def Law.expect (μ : Law) (φ : ℝ → ℝ) : ℝ := ∑ i, μ.p i * φ (μ.x i)

private theorem Law.Select.line_le {s : ℝ} (h : μ.Select q w) : w-q*s ≤ μ.call s := by
  obtain ⟨r,hr,rfl,rfl⟩ := h
  unfold Law.call
  rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [← mul_sub]
  exact (mul_le_mul_of_nonneg_left (le_max_left _ _) (hr i).1).trans
    (mul_le_mul_of_nonneg_right (hr i).2 (le_max_right _ _))

variable {ν : Law} {φ : ℝ → ℝ}

theorem Law.Fits.lower {q w : Fin n → ℝ} (h : ν.Fits a b m q w)
    (s : ℝ) : 0 ≤ ν.call s ∧ m-s ≤ ν.call s ∧ ∀ j,
      w j-q j*s ≤ ν.call s ∧ m-w j-(1-q j)*s ≤ ν.call s := by
  have ht : ν.Select ν.total ν.mean :=
    ⟨ν.p,fun i => ⟨(h.1 i).1,le_rfl⟩,rfl,rfl⟩
  refine ⟨Finset.sum_nonneg (fun i _ => mul_nonneg (h.1 i).1 (le_max_right _ _)),
    ?_,fun j => ⟨(h.2.2.2 j).line_le,?_⟩⟩
  · simpa [h.2.1,h.2.2.1] using ht.line_le (s := s)
  · simpa [h.2.1,h.2.2.1] using (h.2.2.2 j).complement.line_le (s := s)

/-- Select all mass strictly above the strike. Its line touches the call there. -/
private theorem touch (h : μ.Valid a b) (s : ℝ) :
    ∃ q w, μ.Select q w ∧ μ.call s = w-q*s := by
  let r (i) := if μ.x i ≤ s then 0 else μ.p i
  refine ⟨∑ i, r i,∑ i, r i * μ.x i,⟨r, fun i => ?_,rfl,rfl⟩,?_⟩
  · simp only [r]
    split_ifs <;> simp [(h i).1]
  · unfold Law.call
    rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [← mul_sub]
    by_cases hi : μ.x i ≤ s
    · simp [r, hi]
    · simp [r, hi, max_eq_left (sub_nonneg.mpr (le_of_not_ge hi))]

/-- The box of submasses projects to a compact convex set in the moment
plane. Each separating direction with a nonzero moment coefficient reduces
to one call inequality by taking the appropriate tail. -/
private theorem select_of_calls (h : μ.Valid a b) (ht : μ.total = 1)
    (hq : 0 ≤ q ∧ q ≤ 1)
    (hc : ∀ s, w-q*s ≤ μ.call s ∧ μ.mean-w-(1-q)*s ≤ μ.call s) :
    μ.Select q w := by
  let L : (Fin μ.size → ℝ) →ₗ[ℝ] (ℝ × ℝ) :=
    { toFun := fun r => (∑ i, r i, ∑ i, r i*μ.x i)
      map_add' := by intros; simp [add_mul, Finset.sum_add_distrib]
      map_smul' := by intros; simp [mul_assoc, Finset.mul_sum] }
  let S := L '' Set.Icc 0 μ.p
  have mem (u v : ℝ) : (u,v) ∈ S ↔ μ.Select u v := by
    constructor
    · rintro ⟨r,⟨hr,hp⟩,he⟩
      exact ⟨r,fun i => ⟨hr i,hp i⟩,congrArg Prod.fst he,congrArg Prod.snd he⟩
    · rintro ⟨r,hr,hu,hv⟩
      exact ⟨r,⟨fun i => (hr i).1,fun i => (hr i).2⟩,Prod.ext hu hv⟩
  rw [← mem]
  by_contra hn
  obtain ⟨f,_,hfs,hf⟩ := geometric_hahn_banach_closed_point
    ((convex_Icc _ _).linear_image L)
    (isCompact_Icc.image L.continuous_of_finiteDimensional).isClosed hn
  let A := f (1,0)
  let B := f (0,1)
  have lin (u v : ℝ) : f (u,v) = u*A + v*B := by
    calc
      _ = f (u • ((1,0) : ℝ × ℝ) + v • ((0,1) : ℝ × ℝ)) := by simp
      _ = _ := by rw [map_add, map_smul, map_smul]; rfl
  have sep {u v} (hs : μ.Select u v) : u*A + v*B < q*A + w*B := by
    rw [← lin, ← lin]
    exact (hfs _ ((mem _ _).mpr hs)).trans hf
  by_cases hz : B = 0
  · have hfull : μ.Select μ.total μ.mean :=
      ⟨μ.p,fun i => ⟨(h i).1,le_rfl⟩,rfl,rfl⟩
    have h0 : μ.Select 0 0 := ⟨fun _ => 0,fun i => ⟨le_rfl,(h i).1⟩,by simp,by simp⟩
    have ha := sep hfull
    have hb := sep h0
    rw [ht,hz] at ha
    rw [hz] at hb
    rcases le_total 0 A with hA | hA
    · linarith [mul_le_of_le_one_left hA hq.2]
    · linarith [mul_nonpos_of_nonneg_of_nonpos hq.1 hA]
  let s := -A/B
  have hs : A = -(s*B) := by rw [show s*B = -A from div_mul_cancel₀ _ hz, neg_neg]
  obtain ⟨u,v,hu,he⟩ := touch h s
  have hh := hc s
  rw [he] at hh
  rcases lt_or_gt_of_ne hz with hb | hb
  · have hlt := sep hu.complement
    rw [ht,hs] at hlt
    linarith [mul_le_mul_of_nonpos_right hh.2 hb.le]
  · have hlt := sep hu
    rw [hs] at hlt
    linarith [mul_le_mul_of_nonneg_right hh.1 hb.le]

/-- On a given finite probability law, the two lines per leaf suffice
for simultaneous realization, including fractional selections at ties. -/
theorem Law.fits_iff {q w : Fin n → ℝ} (h : μ.Valid a b)
    (ht : μ.total = 1) (hm : μ.mean = m) (hq : ∀ j, 0 ≤ q j ∧ q j ≤ 1) :
    μ.Fits a b m q w ↔ ∀ s j, w j-q j*s ≤ μ.call s ∧ m-w j-(1-q j)*s ≤ μ.call s := by
  refine ⟨fun hf s => (hf.lower s).2.2,fun hc => ⟨h,ht,hm,fun j => ?_⟩⟩
  exact select_of_calls h ht (hq j) (by rw [hm]; exact fun s => hc s j)

/-- A prescribed probability law can realize all leaves exactly when
its calls dominate the common envelope. -/
theorem Law.Envelope.fits_iff {q w : Fin n → ℝ} (he : μ.Envelope m q w)
    (h : ν.Valid a b) (ht : ν.total = 1) (hm : ν.mean = m) (hq : ∀ j, 0 ≤ q j ∧ q j ≤ 1) :
    ν.Fits a b m q w ↔ ∀ s, μ.call s ≤ ν.call s := by
  refine ⟨fun hf s => (he _ _).mpr (hf.lower s),fun hs => ?_⟩
  exact (Law.fits_iff h ht hm hq).mpr fun s => ((he _ _).mp (hs s)).2.2

/-- Interpolate to the right of the first chord. Each new slope increment
is nonnegative and adds a positive multiple of a call to the expectation. -/
private theorem interpolate (hf : ConvexOn ℝ (Set.Icc a b) φ)
    (hc : ∀ s, μ.call s ≤ ν.call s)
    (S : Finset ℝ) (x y : ℝ) (hx : x ∈ Set.Icc a b)
    (hxy : x < y) (hy : y ≤ b) (hS : ∀ z ∈ S, y < z ∧ z ≤ b) :
    ∃ g : ℝ → ℝ, (∀ t ≤ y, g t = 0) ∧ μ.expect g ≤ ν.expect g ∧
      ∀ t ∈ S, φ t = φ x + ((φ y - φ x)/(y-x))*(t-x) + g t := by
  induction S using Finset.strongInductionOn generalizing x y with
  | _ S ih =>
    rcases S.eq_empty_or_nonempty with rfl | hne
    · exact ⟨fun _ => 0,by simp,by simp [Law.expect],by simp⟩
    let z := S.min' hne
    have hz : z ∈ S := S.min'_mem _
    obtain ⟨hyz,hzb⟩ := hS z hz
    have hmin (t) (ht : t ∈ S) : z ≤ t := S.min'_le _ ht
    obtain ⟨g,hg,heg,hgt⟩ := ih (S.erase z) (Finset.erase_ssubset hz) y z
      ⟨hx.1.trans hxy.le,hy⟩ hyz hzb (by
        intro t ht
        obtain ⟨hne',hs⟩ := Finset.mem_erase.mp ht
        exact ⟨lt_of_le_of_ne (hmin _ hs) hne'.symm,(hS _ hs).2⟩)
    let d := (φ z - φ y)/(z-y) - (φ y - φ x)/(y-x)
    have hd : 0 ≤ d := sub_nonneg.mpr
      (hf.slope_mono_adjacent hx ⟨hx.1.trans (hxy.trans hyz).le,hzb⟩ hxy hyz)
    refine ⟨fun t => d*max (t-y) 0 + g t,fun t ht => ?_,?_,fun t ht => ?_⟩
    · simp [max_eq_right (sub_nonpos.mpr ht),hg _ (ht.trans hyz.le)]
    · have he (ρ : Law) : ρ.expect (fun t => d*max (t-y) 0 + g t) =
          d*ρ.call y + ρ.expect g := by
        simp [Law.expect,Law.call,mul_add,Finset.sum_add_distrib,Finset.mul_sum,mul_left_comm d]
      rw [he,he]
      exact add_le_add (mul_le_mul_of_nonneg_left (hc y) hd) heg
    · have hf' : φ t = φ y + ((φ z - φ y)/(z-y))*(t-y) + g t := by
        by_cases he : t = z
        · subst t
          rw [hg _ le_rfl,div_mul_cancel₀ _ (sub_ne_zero.mpr hyz.ne')]
          ring
        exact hgt t (Finset.mem_erase.mpr ⟨he,ht⟩)
      simp only [max_eq_left (sub_nonneg.mpr (hyz.le.trans (hmin _ ht)))]
      dsimp [d]
      have he := div_mul_cancel₀ (φ y - φ x) (sub_ne_zero.mpr hxy.ne')
      linarith

private theorem affine_expect (μ : Law) (f : ℝ → ℝ) (u d x : ℝ) :
    μ.expect (fun t => u+d*(t-x)+f t) =
      u*μ.total + d*(μ.mean-x*μ.total) + μ.expect f := by
  simp only [Law.expect, Law.total, Law.mean, mul_add, Finset.sum_add_distrib,
    Finset.mul_sum,mul_sub,Finset.sum_sub_distrib]
  congr 2
  · exact Finset.sum_congr rfl fun _ _ => mul_comm _ _
  · ring_nf
    simp [mul_left_comm, mul_comm, mul_assoc]

/-- Call order implies convex order on arbitrary finite supports. -/
theorem expect_le_of_call_le (hab : a < b) (hf : ConvexOn ℝ (Set.Icc a b) φ)
    (hμ : μ.Valid a b) (hν : ν.Valid a b) (ht : μ.total = ν.total)
    (hm : μ.mean = ν.mean) (hc : ∀ s, μ.call s ≤ ν.call s) :
    μ.expect φ ≤ ν.expect φ := by
  classical
  let T := Finset.univ.image μ.x ∪ Finset.univ.image ν.x
  let S := insert b (T.filter (fun z => a < z))
  have hb : b ∈ S := Finset.mem_insert_self _ _
  let y := S.min' ⟨b,hb⟩
  have hS (z) (hz : z ∈ S) : a < z ∧ z ≤ b := by
    rcases Finset.mem_insert.mp hz with rfl | hz'
    · exact ⟨hab,le_rfl⟩
    obtain ⟨hT,ha⟩ := Finset.mem_filter.mp hz'
    refine ⟨ha,?_⟩
    rcases Finset.mem_union.mp hT with h | h <;>
      obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp h
    · exact (hμ i).2.2
    · exact (hν i).2.2
  have ymin (z) (hz : z ∈ S) : y ≤ z := S.min'_le _ hz
  obtain ⟨hay,hyb⟩ := hS y (S.min'_mem _)
  obtain ⟨g,hg,heg,hgt⟩ := interpolate hf hc (S.erase y) a y ⟨le_rfl,hab.le⟩ hay hyb (by
    intro z hz
    obtain ⟨hne,hz'⟩ := Finset.mem_erase.mp hz
    exact ⟨lt_of_le_of_ne (ymin _ hz') hne.symm,(hS _ hz').2⟩)
  let d := (φ y - φ a)/(y-a)
  have eq (z : ℝ) (hz : z ∈ T) (hza : a ≤ z) : φ z = φ a+d*(z-a)+g z := by
    rcases hza.eq_or_lt with rfl | hlt
    · simp [hg _ hay.le]
    by_cases he : z = y
    · rw [he,hg y le_rfl]
      dsimp [d]
      rw [div_mul_cancel₀ _ (sub_ne_zero.mpr hay.ne')]
      ring
    exact hgt _ (Finset.mem_erase.mpr ⟨he,Finset.mem_insert_of_mem
      (Finset.mem_filter.mpr ⟨hz,hlt⟩)⟩)
  have aux (ρ : Law) (hρ : ρ.Valid a b) (h : ∀ i, ρ.x i ∈ T) :
      ρ.expect φ = φ a*ρ.total+d*(ρ.mean-a*ρ.total)+ρ.expect g := by
    rw [← affine_expect]
    exact Finset.sum_congr rfl fun i _ => congrArg (ρ.p i * ·) (eq _ (h i) (hρ i).2.1)
  rw [aux μ hμ (fun i => Finset.mem_union_left _ (Finset.mem_image_of_mem _ (Finset.mem_univ i))),
      aux ν hν (fun i => Finset.mem_union_right _ (Finset.mem_image_of_mem _ (Finset.mem_univ i))),
      ht,hm]
  exact add_le_add le_rfl heg

theorem Law.Fits.bounds {q w : Fin n → ℝ} (h : μ.Fits a b m q w) :
    Bounds a b m q w := by
  have bound (r : Fin μ.size → ℝ) (hr : ∀ i, 0 ≤ r i) :
      a*(∑ i, r i) ≤ ∑ i, r i*μ.x i ∧ ∑ i, r i*μ.x i ≤ b*(∑ i, r i) := by
    rw [Finset.mul_sum, Finset.mul_sum]
    constructor <;> apply Finset.sum_le_sum <;> intro i _
    · rw [mul_comm a]
      exact mul_le_mul_of_nonneg_left (h.1 i).2.1 (hr i)
    · rw [mul_comm b]
      exact mul_le_mul_of_nonneg_left (h.1 i).2.2 (hr i)
  have hB {q' w' : ℝ} (hs : μ.Select q' w') :
      0 ≤ q' ∧ q' ≤ 1 ∧ a*q' ≤ w' ∧ w' ≤ b*q' := by
    obtain ⟨r,hr,rfl,rfl⟩ := hs
    exact ⟨Finset.sum_nonneg (fun i _ => (hr i).1),
      (Finset.sum_le_sum fun i _ => (hr i).2).trans_eq h.2.1,
      bound r fun i => (hr i).1⟩
  have bm := bound μ.p fun i => (h.1 i).1
  change a*μ.total ≤ μ.mean ∧ μ.mean ≤ b*μ.total at bm
  rw [h.2.1,h.2.2.1,mul_one,mul_one] at bm
  refine ⟨bm.1,bm.2,fun j => ?_⟩
  obtain ⟨h₀,h₁,h₂,h₃⟩ := hB (h.2.2.2 j)
  have hC := (hB (h.2.2.2 j).complement).2.2
  rw [h.2.1,h.2.2.1] at hC
  exact ⟨h₀,h₁,h₂,h₃,hC⟩

/-- Support on the integers, including slots whose probability is zero. -/
def Law.Integral (μ : Law) : Prop := ∀ i, ∃ k : ℤ, μ.x i = k

def frac (x : ℝ) : ℝ := x - ⌊x⌋

private theorem frac_bounds (x : ℝ) : 0 ≤ frac x ∧ frac x ≤ 1 :=
  ⟨sub_nonneg.mpr (Int.floor_le x),by unfold frac; linarith [Int.lt_floor_add_one x]⟩

private theorem round_mean (x : ℝ) :
    (1-frac x)*⌊x⌋ + frac x*⌈x⌉ = x := by
  by_cases h : x ∈ Set.range (Int.cast : ℤ → ℝ)
  · obtain ⟨k,rfl⟩ := h
    simp [frac]
  rw [(Int.ceil_eq_floor_add_one_iff_notMem x).mpr h,Int.cast_add,Int.cast_one]
  unfold frac
  ring

/-- The two slots contributed by each atom coincide at integral atoms. -/
def Law.rounded (μ : Law) : Law :=
  ⟨μ.size+μ.size,
   Fin.append (fun i => μ.p i*(1-frac (μ.x i))) (fun i => μ.p i*frac (μ.x i)),
   Fin.append (fun i => ↑⌊μ.x i⌋) (fun i => ↑⌈μ.x i⌉)⟩

theorem Law.rounded_integral (μ : Law) : μ.rounded.Integral := by
  intro i
  refine Fin.addCases (fun j => ?_) (fun j => ?_) i
  · exact ⟨⌊μ.x j⌋,by simp [Law.rounded]⟩
  · exact ⟨⌈μ.x j⌉,by simp only [Law.rounded, Fin.append_right]⟩

private theorem rounded_valid {l u : ℤ} (h : μ.Valid l u) : μ.rounded.Valid l u := by
  intro i
  refine Fin.addCases (fun j => ?_) (fun j => ?_) i
  · simp only [Law.rounded,Fin.append_left]
    exact ⟨mul_nonneg (h j).1 (sub_nonneg.mpr (frac_bounds _).2),
      Int.cast_le.mpr (Int.le_floor.mpr (h j).2.1),(Int.floor_le _).trans (h j).2.2⟩
  · simp only [Law.rounded,Fin.append_right]
    exact ⟨mul_nonneg (h j).1 (frac_bounds _).1,(h j).2.1.trans (Int.le_ceil _),
      Int.cast_le.mpr (Int.ceil_le.mpr (h j).2.2)⟩

private theorem rounded_expect (μ : Law) (ψ : ℝ → ℝ) : μ.rounded.expect ψ =
    ∑ i, μ.p i * ((1-frac (μ.x i))*ψ ⌊μ.x i⌋ + frac (μ.x i)*ψ ⌈μ.x i⌉) := by
  refine (Fin.sum_univ_add (a := μ.size) (b := μ.size)
    (fun i => μ.rounded.p i * ψ (μ.rounded.x i))).trans ?_
  simp only [Law.rounded,Fin.append_left,Fin.append_right,mul_add,Finset.sum_add_distrib,mul_assoc]

theorem Law.rounded_total (μ : Law) : μ.rounded.total = μ.total := by
  simpa [Law.expect,Law.total] using rounded_expect μ (fun _ => 1)

theorem Law.rounded_mean (μ : Law) : μ.rounded.mean = μ.mean := by
  simpa [Law.expect,Law.mean,round_mean] using rounded_expect μ id

/-- Rounding dominates every call and preserves all calls at integer strikes. -/
theorem Law.rounded_call (h : μ.Valid a b) :
    (∀ s, μ.call s ≤ μ.rounded.call s) ∧ ∀ k : ℤ, μ.rounded.call k = μ.call k := by
  have shift (x s : ℝ) :
      (1-frac x)*(⌊x⌋-s) + frac x*(⌈x⌉-s) = x-s := by linarith [round_mean x]
  constructor
  · intro s
    change _ ≤ μ.rounded.expect (fun x => max (x-s) 0)
    rw [rounded_expect]
    apply Finset.sum_le_sum
    intro i _
    apply mul_le_mul_of_nonneg_left _ (h i).1
    obtain ⟨ht,ht'⟩ := frac_bounds (μ.x i)
    have hc := sub_nonneg.mpr ht'
    refine max_le ?_ (add_nonneg (mul_nonneg hc (le_max_right _ _))
      (mul_nonneg ht (le_max_right _ _)))
    rw [← shift (μ.x i) s]
    exact add_le_add (mul_le_mul_of_nonneg_left (le_max_left _ _) hc)
      (mul_le_mul_of_nonneg_left (le_max_left _ _) ht)
  · intro k
    change μ.rounded.expect (fun x => max (x-k) 0) = _
    rw [rounded_expect]
    apply Finset.sum_congr rfl
    intro i _
    rcases le_total (k : ℝ) (μ.x i) with hk | hk
    · have hl : (k : ℝ) ≤ ⌊μ.x i⌋ := Int.cast_le.mpr (Int.le_floor.mpr hk)
      have hu := hk.trans (Int.le_ceil _)
      rw [max_eq_left (sub_nonneg.mpr hl),max_eq_left (sub_nonneg.mpr hu),
        max_eq_left (sub_nonneg.mpr hk),shift]
    · have hl := (Int.floor_le _).trans hk
      have hu : (⌈μ.x i⌉ : ℝ) ≤ k := Int.cast_le.mpr (Int.ceil_le.mpr hk)
      rw [max_eq_right (sub_nonpos.mpr hl),max_eq_right (sub_nonpos.mpr hu),
        max_eq_right (sub_nonpos.mpr hk)]
      ring

theorem Law.Fits.rounded {l u : ℤ} {q w : Fin n → ℝ} (h : μ.Fits l u m q w) :
    μ.rounded.Fits l u m q w := by
  rw [Law.fits_iff (rounded_valid h.1) (μ.rounded_total.trans h.2.1)
    (μ.rounded_mean.trans h.2.2.1) (fun j => ⟨(h.bounds.2.2 j).1,(h.bounds.2.2 j).2.1⟩)]
  intro s j
  obtain ⟨hl,hu⟩ := (h.lower s).2.2 j
  have hc := (Law.rounded_call h.1).1 s
  exact ⟨hl.trans hc,hu.trans hc⟩

private theorem integral_call (h : μ.Integral) (s : ℝ) :
    μ.call s = (1-frac s)*μ.call ⌊s⌋ + frac s*μ.call (⌊s⌋+1) := by
  unfold Law.call
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  obtain ⟨k,hk⟩ := h i
  rw [hk]
  rcases le_or_gt k ⌊s⌋ with hl | hl
  · have hc : (k : ℝ) ≤ ⌊s⌋ := Int.cast_le.mpr hl
    rw [max_eq_right (sub_nonpos.mpr (hc.trans (Int.floor_le s))),
      max_eq_right (sub_nonpos.mpr hc),
      max_eq_right (sub_nonpos.mpr (by linarith : (k : ℝ) ≤ ⌊s⌋ + 1))]
    ring
  · have hc : (⌊s⌋ : ℝ) + 1 ≤ k := by exact_mod_cast Int.add_one_le_of_lt hl
    rw [max_eq_left (sub_nonneg.mpr ((Int.lt_floor_add_one s).le.trans hc)),
      max_eq_left (sub_nonneg.mpr (by linarith : (⌊s⌋ : ℝ) ≤ k)),
      max_eq_left (sub_nonneg.mpr hc)]
    unfold frac
    ring

/-- Between consecutive integers, integral laws have affine call functions.
It suffices to compare their values at integer strikes. -/
theorem Law.Integral.call_le (h : μ.Integral) (hν : ν.Integral)
    (hc : ∀ k : ℤ, μ.call k ≤ ν.call k) (s : ℝ) : μ.call s ≤ ν.call s := by
  rw [integral_call h s, integral_call hν s]
  exact add_le_add (mul_le_mul_of_nonneg_left (hc _) (sub_nonneg.mpr (frac_bounds s).2))
    (mul_le_mul_of_nonneg_left (by simpa using hc (⌊s⌋+1)) (frac_bounds s).1)

private theorem chord (hab : a < b) (hf : ConvexOn ℝ (Set.Icc a b) φ)
    {x : ℝ} (hx : a ≤ x ∧ x ≤ b) :
    φ x ≤ φ a + (φ b - φ a)/(b-a)*(x-a) := by
  have hd := sub_pos.mpr hab
  let u := (b-x)/(b-a)
  let v := (x-a)/(b-a)
  have hu : 0 ≤ u := div_nonneg (sub_nonneg.mpr hx.2) hd.le
  have hv : 0 ≤ v := div_nonneg (sub_nonneg.mpr hx.1) hd.le
  have hc := hf.2 (show a ∈ Set.Icc a b from ⟨le_rfl,hab.le⟩)
    (show b ∈ Set.Icc a b from ⟨hab.le,le_rfl⟩) hu hv
    (by dsimp [u,v]; field_simp; ring)
  simp only [smul_eq_mul] at hc
  rw [show u*a+v*b=x by dsimp [u,v]; field_simp; ring] at hc
  refine hc.trans_eq ?_
  dsimp [u,v]
  field_simp
  ring

def secantValue (a b m : ℝ) (φ : ℝ → ℝ) : ℝ :=
  ((b-m)*φ a+(m-a)*φ b)/(b-a)

private theorem upper {q w : Fin n → ℝ} (hab : a < b) (hf : ConvexOn ℝ (Set.Icc a b) φ)
    (h : μ.Fits a b m q w) : μ.expect φ ≤ secantValue a b m φ := by
  let d := (φ b - φ a)/(b-a)
  have hd := sub_pos.mpr hab
  calc
    _ ≤ μ.expect (fun x => φ a+d*(x-a)+0) := by
      apply Finset.sum_le_sum
      intro i _
      simp only [add_zero]
      exact mul_le_mul_of_nonneg_left (chord hab hf (h.1 i).2) (h.1 i).1
    _ = _ := by
      rw [affine_expect,h.2.1,h.2.2.1]
      simp [Law.expect,d,secantValue]
      field_simp
      ring

private abbrev Law.scale (μ : Law) (t : ℝ) : Law := ⟨μ.size,fun i => t*μ.p i, μ.x⟩

private theorem Law.Select.scale {t : ℝ} (ht : 0 ≤ t) (h : μ.Select q w) :
    (μ.scale t).Select (t*q) (t*w) := by
  obtain ⟨r,hr,rfl,rfl⟩ := h
  refine ⟨fun i => t*r i, fun i => ⟨mul_nonneg ht (hr i).1,
    mul_le_mul_of_nonneg_left (hr i).2 ht⟩,?_,?_⟩
  · simp [Finset.mul_sum]
  · simp [Law.scale,mul_assoc,Finset.mul_sum]

/-- Add exactly the two endpoint slots, allowing either weight to be zero. -/
private theorem mix {q w : Fin n → ℝ} (hab : a < b)
    (h : μ.Fits a b m q w) {t : ℝ} (ht : 0 ≤ t ∧ t ≤ 1) (φ : ℝ → ℝ) :
    ∃ ν : Law, ν.size = μ.size+2 ∧ ν.Fits a b m q w ∧
      ν.expect φ = (1-t)*μ.expect φ + t*secantValue a b m φ ∧
      (μ.Integral → (∃ k : ℤ, a = k) → (∃ k : ℤ, b = k) → ν.Integral) := by
  let A := (b-m)/(b-a)
  let B := (m-a)/(b-a)
  let ν := ((μ.scale (1-t)).add (t*A) a).add (t*B) b
  have hp := sub_pos.mpr hab
  have ht' := sub_nonneg.mpr ht.2
  obtain ⟨ha,hb,hj⟩ := h.bounds
  have hA := mul_nonneg ht.1 (div_nonneg (sub_nonneg.mpr hb) hp.le)
  have hB := mul_nonneg ht.1 (div_nonneg (sub_nonneg.mpr ha) hp.le)
  have htμ := h.2.1
  have hmμ := h.2.2.1
  unfold Law.total at htμ
  unfold Law.mean at hmμ
  have aux {ρ : Law} {p x : ℝ} (hρ : ρ.Valid a b) (hpp : 0 ≤ p) (hx : a ≤ x ∧ x ≤ b) :
      (ρ.add p x).Valid a b := by
    intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa [Law.add] using And.intro hpp hx
    · simpa [Law.add] using hρ j
  refine ⟨ν,rfl,⟨aux (aux (fun i => ⟨mul_nonneg ht' (h.1 i).1,(h.1 i).2⟩)
    hA ⟨le_rfl,hab.le⟩) hB ⟨hab.le,le_rfl⟩,?_,?_,fun j => ?_⟩,?_,?_⟩
  · simp [ν, Law.total, Law.add, Law.scale,Fin.sum_univ_succ,← Finset.mul_sum,htμ,A,B]
    field_simp
    ring
  · simp [ν, Law.mean, Law.add, Law.scale, Fin.sum_univ_succ,mul_assoc,← Finset.mul_sum,hmμ,A,B]
    field_simp
    ring
  · obtain ⟨_,_,hl,hu,hl',hu'⟩ := hj j
    let r := (b*q j-w j)/(b-a)
    let s := (w j-a*q j)/(b-a)
    have hr : 0 ≤ r := div_nonneg (sub_nonneg.mpr hu) hp.le
    have hs : 0 ≤ s := div_nonneg (sub_nonneg.mpr hl) hp.le
    have hr' : r ≤ A := div_le_div_of_nonneg_right (by linarith) hp.le
    have hs' : s ≤ B := div_le_div_of_nonneg_right (by linarith) hp.le
    have sel := add_sel (x := b) (mul_nonneg ht.1 hs) (mul_le_mul_of_nonneg_left hs' ht.1)
      (add_sel (x := a) (mul_nonneg ht.1 hr) (mul_le_mul_of_nonneg_left hr' ht.1)
        (Law.Select.scale ht' (h.2.2.2 j)))
    rw [show t*s+(t*r+(1-t)*q j)=q j by dsimp [s,r]; field_simp; ring,
        show t*s*b+(t*r*a+(1-t)*w j)=w j by dsimp [s,r]; field_simp; ring] at sel
    exact sel
  · simp [ν,Law.expect,Law.add,Law.scale,Fin.sum_univ_succ,mul_assoc,← Finset.mul_sum,A,B,
      secantValue]
    field_simp
    ring
  · intro hμ ha hb
    have add_int {ρ : Law} {p x : ℝ} (hρ : ρ.Integral) (hx : ∃ k : ℤ, x = k) :
        (ρ.add p x).Integral := by
      intro i
      refine Fin.cases ?_ (fun j => ?_) i
      · simpa [Law.add] using hx
      · simpa [Law.add] using hρ j
    exact add_int (add_int hμ ha) hb

/-- Fill the interval above any feasible law by adding the two endpoint slots. -/
private theorem realize {q w : Fin n → ℝ} {t : ℝ} (hab : a < b)
    (h : μ.Fits a b m q w) (ht : μ.expect φ ≤ t ∧ t ≤ secantValue a b m φ) :
    ∃ ν : Law, ν.size ≤ μ.size+2 ∧ ν.Fits a b m q w ∧ ν.expect φ = t ∧
      (μ.Integral → (∃ k : ℤ, a = k) → (∃ k : ℤ, b = k) → ν.Integral) := by
  rcases ht.1.eq_or_lt with he | hl
  · exact ⟨μ,by omega,h,he,fun hμ _ _ => hμ⟩
  have hd := sub_pos.mpr (hl.trans_le ht.2)
  let r := (t-μ.expect φ)/(secantValue a b m φ-μ.expect φ)
  have hr : 0 ≤ r ∧ r ≤ 1 := ⟨div_nonneg (sub_nonneg.mpr ht.1) hd.le,
    (div_le_one hd).mpr (by linarith [ht.2])⟩
  obtain ⟨ξ,hsize,hξ,hexp,hint⟩ := mix hab h hr φ
  have hm : r*(secantValue a b m φ-μ.expect φ) = t-μ.expect φ :=
    div_mul_cancel₀ _ hd.ne'
  exact ⟨ξ,hsize.le,hξ,by linarith,hint⟩

/-- The envelope minimizes every convex expectation among feasible laws. -/
theorem Law.Envelope.least {q w : Fin n → ℝ} (he : μ.Envelope m q w)
    (hab : a < b) (hf : ConvexOn ℝ (Set.Icc a b) φ)
    (hμ : μ.Fits a b m q w) (hν : ν.Fits a b m q w) :
    μ.expect φ ≤ ν.expect φ :=
  expect_le_of_call_le hab hf hμ.1 hν.1 (hμ.2.1.trans hν.2.1.symm)
    (hμ.2.2.1.trans hν.2.2.1.symm) (fun s => (he s _).mpr (hν.lower s))

/-- One common law minimizes every convex expectation. The set of attainable
anchor values at fixed leaf moments is a closed interval. Each value in it
admits a realization on at most n+3 atoms. -/
theorem single_anchor {q w : Fin n → ℝ} (hab : a < b) (h : Bounds a b m q w) :
    ∃ μ : Law, μ.size ≤ n+1 ∧ μ.Fits a b m q w ∧
      ∀ φ : ℝ → ℝ, ConvexOn ℝ (Set.Icc a b) φ → ∀ t : ℝ,
        ((∃ ν : Law, ν.Fits a b m q w ∧ ν.expect φ = t) →
          μ.expect φ ≤ t ∧ t ≤ secantValue a b m φ) ∧
        ((μ.expect φ ≤ t ∧ t ≤ secantValue a b m φ) →
          ∃ ν : Law, ν.size ≤ n+3 ∧ ν.Fits a b m q w ∧ ν.expect φ = t) := by
  obtain ⟨ρ,hn,hρ,he⟩ := small_law h
  refine ⟨ρ,hn,hρ,fun ψ hf t => ⟨?_,?_⟩⟩
  · rintro ⟨ξ,hξ,rfl⟩
    exact ⟨he.least hab hf hρ hξ, upper hab hf hξ⟩
  · intro ht
    obtain ⟨ξ,hsize,hξ,hexp,_⟩ := realize hab hρ ht
    exact ⟨ξ,by omega,hξ,hexp⟩

abbrev Point (n : ℕ) := ℝ × ℝ × (Fin n → ℝ) × (Fin n → ℝ)

/-- Coordinates are the scalar, its anchor, the leaves and the products. -/
def graph (n : ℕ) (a b : ℝ) (φ : ℝ → ℝ) : Set (Point n) :=
  {z | (a ≤ z.1 ∧ z.1 ≤ b) ∧ z.2.1 = φ z.1 ∧
    ∀ j, (0 ≤ z.2.2.1 j ∧ z.2.2.1 j ≤ 1) ∧ z.2.2.2 j = z.1*z.2.2.1 j}

private theorem hull_law_on {q w : Fin n → ℝ} {t : ℝ} {G : Set (Point n)}
    (hG : G ⊆ graph n a b φ) (h : (m,t,q,w) ∈ convexHull ℝ G) :
    ∃ ρ : Law, ρ.Fits a b m q w ∧ ρ.expect φ = t ∧
      ∀ i, ∃ z ∈ G, z.1 = ρ.x i := by
  classical
  obtain ⟨ι,_,p,z,hp,hp1,hGz,he⟩ := mem_convexHull_iff_exists_fintype.mp h
  have hz (i : ι) := hG (hGz i)
  let e := (Fintype.equivFin ι).symm
  let ρ : Law := ⟨Fintype.card ι,fun i => p (e i),fun i => (z (e i)).1⟩
  refine ⟨ρ, ⟨fun i => ⟨hp _,(hz _).1⟩, (e.sum_comp p).trans hp1,?_,fun j => ?_⟩,
    ?_,fun i => ⟨z (e i),hGz _,rfl⟩⟩
  · refine (e.sum_comp fun i => p i*(z i).1).trans ?_
    simpa [Prod.fst_sum] using congrArg Prod.fst he
  · refine ⟨fun i => ρ.p i*(z (e i)).2.2.1 j,fun i => ⟨mul_nonneg (hp _)
      ((hz _).2.2 j).1.1,mul_le_of_le_one_right (hp _) ((hz _).2.2 j).1.2⟩,?_,?_⟩
    · refine (e.sum_comp fun i => p i*(z i).2.2.1 j).trans ?_
      simpa [Prod.fst_sum,Prod.snd_sum,Finset.sum_apply] using
        congrArg (fun y : Point n => y.2.2.1 j) he
    · refine (e.sum_comp fun i => p i*(z i).2.2.1 j*(z i).1).trans ?_
      have hmul (i : ι) : p i*(z i).2.2.1 j*(z i).1 = p i*(z i).2.2.2 j := by
        rw [((hz i).2.2 j).2]; ring
      simp_rw [hmul]
      simpa [Prod.snd_sum,Finset.sum_apply] using congrArg (fun y : Point n => y.2.2.2 j) he
  · refine (e.sum_comp fun i => p i*φ (z i).1).trans ?_
    have eq (i : ι) := (hz i).2.1
    simpa [Prod.snd_sum,Prod.fst_sum,eq] using congrArg (fun y : Point n => y.2.1) he

private theorem hull_law {q w : Fin n → ℝ} {t : ℝ}
    (h : (m,t,q,w) ∈ convexHull ℝ (graph n a b φ)) :
    ∃ ρ : Law, ρ.Fits a b m q w ∧ ρ.expect φ = t := by
  obtain ⟨ρ,hρ,he,_⟩ := hull_law_on (Set.Subset.refl _) h
  exact ⟨ρ,hρ,he⟩

/-- Turn selected submasses into simultaneous leaf fractions, taking zero
on atoms of mass zero. -/
private theorem points {q w : Fin n → ℝ} (h : μ.Fits a b m q w) (φ : ℝ → ℝ) :
    ∃ z : Fin μ.size → Point n, (∀ i, z i ∈ graph n a b φ) ∧
      (∑ i, μ.p i • z i) = (m,μ.expect φ,q,w) ∧ ∀ i, (z i).1 = μ.x i := by
  choose r hr hq hw using h.2.2.2
  let y (i : Fin μ.size) (j : Fin n) := r j i/μ.p i
  have hy (i : Fin μ.size) (j : Fin n) : 0 ≤ y i j ∧ y i j ≤ 1 := by
    obtain ⟨hl,hu⟩ := hr j i
    refine ⟨div_nonneg hl (h.1 i).1, ?_⟩
    rcases (h.1 i).1.eq_or_lt with he | hp
    · simp [y,← he]
    · exact (div_le_one hp).mpr hu
  have hry (i : Fin μ.size) (j : Fin n) : μ.p i*y i j = r j i := by
    rcases (h.1 i).1.eq_or_lt with he | hp
    · obtain ⟨hl,hu⟩ := hr j i
      rw [← he,zero_mul]
      linarith
    exact mul_div_cancel₀ _ hp.ne'
  refine ⟨fun i => (μ.x i,φ (μ.x i),y i,fun j => μ.x i*y i j),
    fun i => ⟨(h.1 i).2,rfl,fun j => ⟨hy _ _,rfl⟩⟩,?_,fun _ => rfl⟩
  refine Prod.ext ?_ (Prod.ext ?_ (Prod.ext (funext fun j => ?_) (funext fun j => ?_)))
  · simpa [Prod.fst_sum,Law.mean] using h.2.2.1
  · simp [Prod.snd_sum,Prod.fst_sum,Law.expect]
  · simpa [Prod.snd_sum,Prod.fst_sum,Finset.sum_apply,hry] using hq j
  · have aux (i : Fin μ.size) : μ.p i*(μ.x i*y i j) = r j i*μ.x i := by
      rw [← hry i j]; ring
    simpa [Prod.snd_sum,Finset.sum_apply,aux] using hw j

/-- Exact hull membership for a convex anchor. For every choice of the
leaf data satisfying the linear bounds, the same minimizing law works
for all convex anchors and all candidate expectations. -/
theorem hull_interval {q w : Fin n → ℝ} (hab : a < b) (h : Bounds a b m q w) :
    ∃ μ : Law, μ.size ≤ n+1 ∧ μ.Fits a b m q w ∧ μ.Envelope m q w ∧
      ∀ φ : ℝ → ℝ, ConvexOn ℝ (Set.Icc a b) φ → ∀ t : ℝ,
      (m,t,q,w) ∈ convexHull ℝ (graph n a b φ) ↔
        μ.expect φ ≤ t ∧ t ≤ secantValue a b m φ := by
  obtain ⟨ρ,hn,hρ,he⟩ := small_law h
  refine ⟨ρ,hn,hρ,he,fun ψ hc t => ⟨?_,?_⟩⟩
  · intro hh
    obtain ⟨ξ,hξ,rfl⟩ := hull_law hh
    exact ⟨he.least hab hc hρ hξ,upper hab hc hξ⟩
  · intro ht
    obtain ⟨ξ,_,hξ,rfl,_⟩ := realize hab hρ ht
    obtain ⟨z,hz,heq,_⟩ := points hξ ψ
    exact mem_convexHull_of_exists_fintype ξ.p z (fun i => (hξ.1 i).1) hξ.2.1 hz heq

/-- Every hull point satisfies the linear bounds and has an explicit
convex combination of at most n+3 graph points. -/
theorem hull_witness {q w : Fin n → ℝ} {t : ℝ} (hab : a < b)
    (hf : ConvexOn ℝ (Set.Icc a b) φ)
    (h : (m,t,q,w) ∈ convexHull ℝ (graph n a b φ)) :
    Bounds a b m q w ∧ ∃ k ≤ n+3, ∃ (p : Fin k → ℝ) (z : Fin k → Point n),
      (∀ i, 0 ≤ p i) ∧ (∑ i, p i) = 1 ∧ (∀ i, z i ∈ graph n a b φ) ∧
        ∑ i, p i • z i = (m,t,q,w) := by
  have hl := hull_law h
  obtain ⟨ξ,hξ,hφ⟩ := hl
  obtain ⟨ρ,_,_,hint⟩ := single_anchor hab hξ.bounds
  obtain ⟨ν,hn,hν,ht⟩ := (hint φ hf t).2 ((hint φ hf t).1 ⟨ξ,hξ,hφ⟩)
  obtain ⟨z,hz,he,_⟩ := points hν φ
  rw [ht] at he
  exact ⟨hξ.bounds,ν.size,hn,ν.p,z,fun i => (hν.1 i).1,hν.2.1,hz,he⟩

def integerGraph (n : ℕ) (l u : ℤ) (φ : ℝ → ℝ) : Set (Point n) :=
  {z ∈ graph n l u φ | ∃ k : ℤ, z.1 = k}

private theorem integer_law {q w : Fin n → ℝ} {t : ℝ} {l u : ℤ}
    (h : (m,t,q,w) ∈ convexHull ℝ (integerGraph n l u φ)) :
    ∃ ρ : Law, ρ.Fits l u m q w ∧ ρ.expect φ = t ∧ ρ.Integral := by
  have sub : integerGraph n l u φ ⊆ graph n l u φ := fun _ hz => hz.1
  obtain ⟨ρ,hρ,he,hx⟩ := hull_law_on sub h
  refine ⟨ρ,hρ,he,fun i => ?_⟩
  obtain ⟨z,hz,hzi⟩ := hx i
  rw [← hzi]
  exact hz.2

/-- Round the atoms of the continuous call envelope to adjacent integers.
The resulting law minimizes every convex anchor on the integer graph. -/
theorem integer_hull_interval {q w : Fin n → ℝ} {l u : ℤ}
    (hlu : l < u) (h : Bounds l u m q w) :
    ∃ μ : Law, μ.size ≤ n+1 ∧ μ.Fits l u m q w ∧ μ.Envelope m q w ∧
      μ.rounded.size ≤ 2*n+2 ∧ μ.rounded.Fits l u m q w ∧
      ∀ φ : ℝ → ℝ, ConvexOn ℝ (Set.Icc (l : ℝ) u) φ → ∀ t : ℝ,
      (m,t,q,w) ∈ convexHull ℝ (integerGraph n l u φ) ↔
        μ.rounded.expect φ ≤ t ∧ t ≤ secantValue l u m φ := by
  have hab : (l : ℝ) < u := Int.cast_lt.mpr hlu
  obtain ⟨ρ,hn,hρ,he⟩ := small_law h
  have hr := hρ.rounded
  refine ⟨ρ,hn,hρ,he,by change ρ.size+ρ.size ≤ _; omega,hr,fun ψ hf t => ⟨?_,?_⟩⟩
  · intro hh
    obtain ⟨ν,hν,rfl,hint⟩ := integer_law hh
    refine ⟨expect_le_of_call_le hab hf hr.1 hν.1
      (hr.2.1.trans hν.2.1.symm) (hr.2.2.1.trans hν.2.2.1.symm)
      (ρ.rounded_integral.call_le hint ?_),upper hab hf hν⟩
    intro k
    rw [(Law.rounded_call hρ.1).2 k]
    exact (he _ _).mpr (hν.lower _)
  · intro ht
    obtain ⟨ξ,_,hξ,rfl,hint⟩ := realize hab hr ht
    obtain ⟨z,hz,heq,hx⟩ := points hξ ψ
    refine mem_convexHull_of_exists_fintype ξ.p z (fun i => (hξ.1 i).1) hξ.2.1
      (fun i => ⟨hz i,?_⟩) heq
    rw [hx i]
    exact hint ρ.rounded_integral ⟨l,rfl⟩ ⟨u,rfl⟩ i

/-- The support bound depends on the leaf count, even on a long integer interval. -/
theorem integer_hull_witness {q w : Fin n → ℝ} {t : ℝ} {l u : ℤ}
    (hlu : l < u) (hf : ConvexOn ℝ (Set.Icc (l : ℝ) u) φ)
    (h : (m,t,q,w) ∈ convexHull ℝ (integerGraph n l u φ)) :
    Bounds l u m q w ∧ ∃ k ≤ 2*n+4, ∃ (p : Fin k → ℝ) (z : Fin k → Point n),
      (∀ i, 0 ≤ p i) ∧ (∑ i, p i) = 1 ∧ (∀ i, z i ∈ integerGraph n l u φ) ∧
        ∑ i, p i • z i = (m,t,q,w) := by
  obtain ⟨ξ,hξ,_⟩ := integer_law h
  obtain ⟨ρ,_,_,_,hn,hr,hφ⟩ := integer_hull_interval hlu hξ.bounds
  obtain ⟨ν,hsize,hν,ht,hint⟩ := realize (Int.cast_lt.mpr hlu) hr ((hφ φ hf t).mp h)
  obtain ⟨z,hz,he,hx⟩ := points hν φ
  rw [ht] at he
  refine ⟨hξ.bounds,ν.size,by omega,ν.p,z,fun i => (hν.1 i).1,hν.2.1,
    fun i => ⟨hz i,?_⟩,he⟩
  rw [hx i]
  exact hint ρ.rounded_integral ⟨l,rfl⟩ ⟨u,rfl⟩ i

/-- The reciprocal fits both hull theorems on any positive interval.
Its endpoint interpolation simplifies to the rational upper bound. -/
theorem reciprocal (ha : 0 < a) (hab : a < b) :
    ConvexOn ℝ (Set.Icc a b) (fun x => 1/x) ∧
      secantValue a b m (fun x => 1/x) = (a+b-m)/(a*b) := by
  have hb := ha.trans hab
  constructor
  · apply convexOn_of_slope_mono_adjacent (convex_Icc _ _)
    intro x y z hx _ hxy hyz
    have px := ha.trans_le hx.1
    have py := px.trans hxy
    have pz := py.trans hyz
    have slope {r s : ℝ} (hr : 0 < r) (hrs : r < s) :
        (1/s-1/r)/(s-r) = -1/(r*s) := by
      have hs := hr.trans hrs
      have hd := sub_pos.mpr hrs
      field_simp
      ring
    rw [slope px hxy,slope py hyz]
    apply (div_le_div_iff₀ (mul_pos px py) (mul_pos py pz)).mpr
    linarith [mul_le_mul_of_nonneg_left (hxy.trans hyz).le py.le]
  · have hd := sub_pos.mpr hab
    unfold secantValue
    field_simp
    ring

end
end Minlp.AnchorEnvelope
