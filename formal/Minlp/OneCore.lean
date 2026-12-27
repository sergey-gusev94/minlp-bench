module

public import Minlp.Quadratic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Rat.BigOperators
public import Mathlib.Data.Rat.Cast.Order
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# One-core cut oracle

See `report/theory/one-core-cut-oracle`. The parameter is `p + q*x`. Set unused
pair entries to zero, for example below the diagonal. The precedence relation
may have cycles. Ordered fields permit exact arithmetic over the rationals.
-/

namespace Minlp.OneCore

open Finset

structure Model (I K : Type*) [Zero K] [LE K] where
  r : K
  v : K
  c : K
  p : K
  q : K
  a : I → K
  d : I → K
  w : I → K
  pair : I → I → K
  prec : I → I → Prop
  hd : ∀ i, d i ≤ 0
  hw : ∀ i, 0 ≤ w i
  hp : ∀ i j, pair i j ≤ 0

variable {I K : Type*} [Fintype I] [DecidableEq I]
  [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def bit (S : Finset I) (i : I) : K := if i ∈ S then 1 else 0

namespace Model

variable (m : Model I K)

def valid (S : Finset I) := ∀ i j, m.prec i j → i ∈ S → j ∈ S

def feasible (z : I → K) :=
  (∀ i, z i ∈ Set.Icc (0 : K) 1) ∧ ∀ i j, m.prec i j → z i ≤ z j

def leaf (t : K) (z : I → K) :=
  (∑ i, ((m.a i - t * m.w i) * z i + m.d i * (z i * z i))) +
    ∑ i, ∑ j, m.pair i j * (z i * z j)

def objective (x : K) (z : I → K) :=
  (m.r * x + m.v) * x + m.c + m.leaf (m.p + m.q * x) z

/-- The expected leaf cost under a common threshold. -/
def extension (t : K) (z : I → K) :=
  (∑ i, (m.a i + m.d i - t * m.w i) * z i) +
    ∑ i, ∑ j, m.pair i j * min (z i) (z j)

def cost (t : K) (S : Finset I) := m.extension t (bit S)

def weight (S : Finset I) := ∑ i, m.w i * bit S i

def Best (t : K) (A : Finset I) :=
  m.valid A ∧ ∀ B, m.valid B → m.cost t A ≤ m.cost t B

def Largest (t : K) (A : Finset I) :=
  m.Best t A ∧ ∀ B, m.Best t B → B ⊆ A

omit [Fintype I] in
theorem feasible_bit {S : Finset I} (hS : m.valid S) : m.feasible (bit S) := by
  constructor
  · intro i
    by_cases hi : i ∈ S <;> simp [bit, hi]
  · intro i j hij
    by_cases hi : i ∈ S
    · simp [bit, hi, hS i j hij hi]
    · by_cases hj : j ∈ S <;> simp [bit, hi, hj]

theorem leaf_bit (t : K) (S : Finset I) : m.leaf t (bit S) = m.cost t S := by
  unfold leaf cost extension
  congr 1
  · apply sum_congr rfl
    intro i _
    by_cases hi : i ∈ S <;> simp [bit, hi]
    ring
  · refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    by_cases hi : i ∈ S <;> by_cases hj : j ∈ S <;> simp [bit, hi, hj]

omit [DecidableEq I] in
theorem extension_le_leaf (t : K) {z : I → K} (hz : m.feasible z) :
    m.extension t z ≤ m.leaf t z := by
  apply add_le_add
  · refine sum_le_sum fun i _ => ?_
    have hi := mul_le_of_le_one_right (hz.1 i).1 (hz.1 i).2
    linarith only [mul_le_mul_of_nonpos_left hi (m.hd i)]
  · refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    apply mul_le_mul_of_nonpos_left _ (m.hp i j)
    exact le_min (mul_le_of_le_one_right (hz.1 i).1 (hz.1 j).2)
      (mul_le_of_le_one_left (hz.1 j).1 (hz.1 i).2)

private theorem layer {z : I → K} {u h : K} (hu : u ≤ h)
    (gap : ∀ i, z i < h → z i ≤ u) (t : K) :
    m.extension t (fun i => min (z i) h) =
    m.extension t (fun i => min (z i) u) +
      (h-u) * m.cost t (univ.filter fun i => h ≤ z i) := by
  let T := univ.filter fun i => h ≤ z i
  have split (i : I) : min (z i) h = min (z i) u + (h-u) * bit T i := by
    rcases le_or_gt h (z i) with hi|hi
    · simp [bit, T, hi, min_eq_right (hu.trans hi)]
    · simp [bit, T, hi.not_ge, min_eq_left (gap i hi), min_eq_left hi.le]
  have pairSplit (i j : I) (hij : z i ≤ z j) :
      min (min (z i) h) (min (z j) h) =
        min (min (z i) u) (min (z j) u) + (h-u) * min (bit T i) (bit T j) := by
    have hbit : (bit T i : K) ≤ bit T j := by
      by_cases hi : h ≤ z i
      · simp [bit, T, hi, hi.trans hij]
      · by_cases hj : h ≤ z j <;> simp [bit, T, hi, hj]
    rw [min_eq_left (min_le_min_right h hij), min_eq_left (min_le_min_right u hij),
      min_eq_left hbit, split]
  unfold cost extension
  rw [mul_add, add_add_add_comm, mul_sum, mul_sum]
  congr 1 <;> rw [← sum_add_distrib]
  · refine sum_congr rfl fun i _ => ?_
    dsimp only
    rw [split i]
    change _ = _ + (h-u) * (_ * bit T i)
    ring
  · refine sum_congr rfl fun i _ => ?_
    rw [mul_sum, ← sum_add_distrib]
    refine sum_congr rfl fun j _ => ?_
    have hp := le_total (z i) (z j)
    change _ = _ + (h-u) * (_ * min (bit T i) (bit T j))
    rcases hp with hij|hij
    · rw [pairSplit i j hij]
      ring
    · rw [min_comm (min (z i) h), pairSplit j i hij,
        min_comm (min (z j) u), min_comm (bit T j)]
      ring

/-- Finite threshold decomposition, including precedence constraints and tied coordinates. -/
theorem round {z : I → K} (hz : m.feasible z) {t : K} {A : Finset I} (ha : m.Best t A) :
    m.cost t A ≤ m.leaf t z := by
  let below (h : K) := univ.filter fun i => z i < h
  have zero : (0 : K) * m.cost t A ≤ m.extension t (fun i => min (z i) 0) := by
    simp [extension, min_eq_right (hz.1 _).1]
  have step (n : ℕ) : ∀ h : K, 0 ≤ h → (below h).card ≤ n →
      h * m.cost t A ≤ m.extension t (fun i => min (z i) h) := by
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro h hh hn
      rcases hh.eq_or_lt with he|hh
      · subst h
        exact zero
      let D := insert 0 ((below h).image z)
      have hd : D.Nonempty := ⟨0, mem_insert_self ..⟩
      let u := D.max' hd
      have hu : u ∈ D := max'_mem D hd
      have h0 : 0 ≤ u := le_max' D _ (mem_insert_self ..)
      have hul : u < h := by
        rcases mem_insert.mp hu with hzero|him
        · exact hzero ▸ hh
        obtain ⟨i, hi, he⟩ := mem_image.mp him
        exact he ▸ (mem_filter.mp hi).2
      have gap (i : I) (hi : z i < h) : z i ≤ u :=
        le_max' D _ (mem_insert_of_mem (mem_image_of_mem z (mem_filter.mpr ⟨mem_univ i, hi⟩)))
      have prev : u * m.cost t A ≤ m.extension t (fun i => min (z i) u) := by
        rcases mem_insert.mp hu with hzero|him
        · rw [hzero]
          exact zero
        obtain ⟨i, hi, he⟩ := mem_image.mp him
        have sub : below u ⊂ below h := by
          refine ⟨fun j hj => mem_filter.mpr ⟨mem_univ j, (mem_filter.mp hj).2.trans hul⟩,
            fun rev => ?_⟩
          exact (mem_filter.mp (rev hi)).2.ne he
        exact ih _ (lt_of_lt_of_le (card_lt_card sub) hn) u h0 le_rfl
      have validT : m.valid (univ.filter fun i => h ≤ z i) := by
        intro i j hij hi
        exact mem_filter.mpr ⟨mem_univ j, (mem_filter.mp hi).2.trans (hz.2 i j hij)⟩
      rw [m.layer hul.le gap]
      linarith only [prev, mul_le_mul_of_nonneg_left (ha.2 _ validT) (sub_nonneg.mpr hul.le)]
  have he := step _ 1 zero_le_one le_rfl
  simp only [one_mul, min_eq_left (hz.1 _).2] at he
  exact he.trans (m.extension_le_leaf t hz)

omit [IsStrictOrderedRing K] in
theorem affine (t : K) (A : Finset I) :
    m.cost t A = m.cost 0 A - t * m.weight A := by
  unfold cost extension weight
  rw [add_sub_right_comm, mul_sum, ← sum_sub_distrib]
  congr 1
  exact sum_congr rfl fun i _ => by ring

/-- Ordered parameters give the submodular inequality across two different costs. -/
theorem uncross {s t : K} (hst : s ≤ t) (A B : Finset I) :
    m.cost s (A ∩ B) + m.cost t (A ∪ B) ≤ m.cost s A + m.cost t B := by
  unfold cost extension
  rw [add_add_add_comm, add_add_add_comm (∑ i, _ * bit A i)]
  apply add_le_add <;> simp only [← sum_add_distrib]
  · refine sum_le_sum fun i _ => ?_
    by_cases ha : i ∈ A <;> by_cases hb : i ∈ B <;> simp [bit, ha, hb]
    linarith only [mul_le_mul_of_nonneg_right hst (m.hw i)]
  · refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    by_cases ia : i ∈ A <;> by_cases ib : i ∈ B <;>
      by_cases ja : j ∈ A <;> by_cases jb : j ∈ B <;>
      simp [bit, ia, ib, ja, jb] <;> linarith only [m.hp i j]

theorem best_union {s t : K} (hst : s ≤ t) {A B : Finset I}
    (ha : m.Best s A) (hb : m.Best t B) : m.Best t (A ∪ B) := by
  have hi : m.valid (A ∩ B) := fun i j hij h =>
    mem_inter.mpr ⟨ha.1 i j hij (mem_inter.mp h).1, hb.1 i j hij (mem_inter.mp h).2⟩
  refine ⟨fun i j hij h => mem_union.mpr ((mem_union.mp h).imp (ha.1 i j hij) (hb.1 i j hij)),
    fun C hc => ?_⟩
  linarith only [m.uncross hst A B, ha.2 _ hi, hb.2 _ hc]

theorem exists_largest (t : K) : ∃ A, m.Largest t A := by
  classical
  let D := univ.filter m.valid
  have hd : D.Nonempty := ⟨∅, mem_filter.mpr ⟨mem_univ _, by simp [valid]⟩⟩
  obtain ⟨X, hx, hmin⟩ := exists_min_image D (m.cost t) hd
  have hx' : m.Best t X :=
    ⟨(mem_filter.mp hx).2, fun B hb => hmin B (mem_filter.mpr ⟨mem_univ _, hb⟩)⟩
  obtain ⟨A, ha, hmax⟩ := exists_max_image (univ.filter (m.Best t)) card
    ⟨X, mem_filter.mpr ⟨mem_univ _, hx'⟩⟩
  have ha' := (mem_filter.mp ha).2
  refine ⟨A, ha', fun B hb => ?_⟩
  have he := eq_of_subset_of_card_le (subset_union_left (s₁ := A) (s₂ := B))
    (hmax (A ∪ B) (mem_filter.mpr ⟨mem_univ _, m.best_union le_rfl ha' hb⟩))
  exact he.symm ▸ (show B ⊆ A ∪ B from subset_union_right)

noncomputable def side (t : K) := (m.exists_largest t).choose

theorem largest (t : K) : m.Largest t (m.side t) := (m.exists_largest t).choose_spec

theorem nested {s t : K} (hst : s ≤ t) : m.side s ⊆ m.side t :=
  subset_union_left.trans ((m.largest t).2 _
    (m.best_union hst (m.largest s).1 (m.largest t).1))

private theorem strict_cost {a b : K} (hab : a ≤ b) (hd : m.side a ≠ m.side b) :
    m.cost a (m.side a) < m.cost a (m.side b) := by
  refine lt_of_not_ge fun h => hd (Subset.antisymm (m.nested hab) ?_)
  exact (m.largest a).2 _ ⟨(m.largest b).1.1, fun C hc => h.trans ((m.largest a).1.2 C hc)⟩

theorem strict_weight {a b : K} (hab : a ≤ b) (hd : m.side a ≠ m.side b) :
    m.weight (m.side a) < m.weight (m.side b) := by
  have h1 := m.strict_cost hab hd
  have h2 := (m.largest b).1.2 _ (m.largest a).1.1
  rw [m.affine a, m.affine a (m.side b)] at h1
  rw [m.affine b, m.affine b (m.side a)] at h2
  by_contra! h
  linarith only [h1, h2, mul_nonneg (sub_nonneg.mpr hab) (sub_nonneg.mpr h)]

def crossing (A B : Finset I) :=
  (m.cost 0 B - m.cost 0 A) / (m.weight B - m.weight A)

theorem crossing_spec {a b : K} (hab : a ≤ b) (hd : m.side a ≠ m.side b) :
    let g := m.crossing (m.side a) (m.side b)
    a < g ∧ g ≤ b ∧ m.cost g (m.side a) = m.cost g (m.side b) ∧ m.side a ≠ m.side g := by
  let A := m.side a
  let B := m.side b
  let g := m.crossing A B
  have hw : 0 < m.weight B - m.weight A := sub_pos.mpr (m.strict_weight hab hd)
  have ha := (m.largest a).1
  have hb := (m.largest b).1
  have tie : m.cost g A = m.cost g B := by
    have eq : g * (m.weight B - m.weight A) = m.cost 0 B - m.cost 0 A :=
      div_mul_cancel₀ _ hw.ne'
    rw [m.affine g, m.affine g B]
    linarith only [eq]
  have left : a < g := by
    have h1 : m.cost a A < m.cost a B := m.strict_cost hab hd
    rw [m.affine a, m.affine a B] at h1
    apply (lt_div_iff₀ hw).mpr
    linarith only [h1]
  have right : g ≤ b := by
    have h2 : m.cost b B ≤ m.cost b A := hb.2 _ ha.1
    rw [m.affine b, m.affine b A] at h2
    apply (div_le_iff₀ hw).mpr
    linarith only [h2]
  refine ⟨left, right, tie, fun he => hd (Subset.antisymm (m.nested hab) ?_)⟩
  have be : m.Best g B := by
    refine ⟨hb.1, fun C hc => ?_⟩
    rw [← tie, show A = m.side g from he]
    exact (m.largest g).1.2 _ hc
  exact he.symm ▸ (m.largest g).2 B be

private theorem between {a b t : K} {A : Finset I} (ha : m.Best a A) (hb : m.Best b A)
    (hat : a ≤ t) (htb : t ≤ b) : m.Best t A := by
  refine ⟨ha.1, fun B hv => ?_⟩
  have h1 := ha.2 B hv
  have h2 := hb.2 B hv
  rw [m.affine a, m.affine a B] at h1
  rw [m.affine b, m.affine b B] at h2
  rw [m.affine t, m.affine t B]
  rcases le_total (m.weight A) (m.weight B) with he|he
  · linarith only [h2, mul_nonneg (sub_nonneg.mpr htb) (sub_nonneg.mpr he)]
  · linarith only [h1, mul_nonneg (sub_nonneg.mpr hat) (sub_nonneg.mpr he)]

/-- A trace records the returned sets and the number of *additional* largest-side
queries made once both endpoint answers are available. -/
inductive Trace : K → K → Finset (Finset I) → ℕ → Prop where
  | same {a b} (he : m.side a = m.side b) : Trace a b {m.side a} 0
  | stop {a b g} (hd : m.side a ≠ m.side b) (hg : g = m.crossing (m.side a) (m.side b))
      (he : m.side g = m.side b) : Trace a b {m.side a, m.side b} 1
  | split {a b g D E n k} (hd : m.side a ≠ m.side b)
      (hg : g = m.crossing (m.side a) (m.side b)) (he : m.side g ≠ m.side b)
      (l : Trace a g D n) (r : Trace g b E k) : Trace a b (D ∪ E) (n+k+1)

private theorem strict_card {a b : K} (hab : a ≤ b) (hd : m.side a ≠ m.side b) :
    (m.side a).card < (m.side b).card :=
  card_lt_card ⟨m.nested hab, fun h => hd (Subset.antisymm (m.nested hab) h)⟩

theorem terminates (a b : K) (hab : a ≤ b) : ∃ D n, m.Trace a b D n := by
  by_cases hd : m.side a = m.side b
  · exact ⟨_, _, .same hd⟩
  let g := m.crossing (m.side a) (m.side b)
  obtain ⟨hag, hgb, _, hne⟩ := m.crossing_spec hab hd
  by_cases he : m.side g = m.side b
  · exact ⟨_, _, .stop hd rfl he⟩
  have h1 := m.strict_card hag.le hne
  have h2 := m.strict_card hgb he
  obtain ⟨D, n, hl⟩ := terminates a g hag.le
  obtain ⟨E, k, hr⟩ := terminates g b hgb
  exact ⟨_, _, .split hd rfl he hl hr⟩
termination_by (m.side b).card - (m.side a).card
decreasing_by all_goals unfold g at *; omega

def Covers (a b : K) (D : Finset (Finset I)) :=
  (∀ A ∈ D, m.valid A) ∧ ∀ t ∈ Set.Icc a b, ∃ A ∈ D, m.Best t A

theorem correct {a b : K} {D : Finset (Finset I)} {n : ℕ}
    (tr : m.Trace a b D n) (hab : a ≤ b) :
    m.Covers a b D ∧ m.side a ∈ D ∧ m.side b ∈ D ∧
    D.card ≤ (m.side b).card - (m.side a).card + 1 ∧
    (m.side a ≠ m.side b → n+1 ≤ 2*((m.side b).card - (m.side a).card)) := by
  induction tr with
  | @same a b he =>
    refine ⟨⟨?_, ?_⟩, by simp, by simp [he], by simp [he], fun h => False.elim (h he)⟩
    · intro A hA
      rw [mem_singleton.mp hA]
      exact (m.largest a).1.1
    · intro t ht
      exact ⟨_, mem_singleton_self _, m.between (m.largest a).1
        (by rw [he]; exact (m.largest b).1) ht.1 ht.2⟩
  | @stop a b g hd hg he =>
    subst g
    obtain ⟨_, _, tie, _⟩ := m.crossing_spec hab hd
    let g := m.crossing (m.side a) (m.side b)
    have bg : m.Best g (m.side b) := he ▸ (m.largest g).1
    have ag : m.Best g (m.side a) :=
      ⟨(m.largest a).1.1, fun C hc => tie.le.trans (bg.2 C hc)⟩
    have hc := m.strict_card hab hd
    refine ⟨⟨?_, ?_⟩, by simp, by simp, ?_, by omega⟩
    · intro A hA
      simp only [mem_insert, mem_singleton] at hA
      rcases hA with rfl|rfl
      · exact ag.1
      · exact bg.1
    · intro t ht
      rcases le_total t g with h|h
      · exact ⟨_, mem_insert_self .., m.between (m.largest a).1 ag ht.1 h⟩
      · exact ⟨m.side b, by simp, m.between bg (m.largest b).1 h ht.2⟩
    · rw [card_pair_eq_two_iff.mpr hd]
      omega
  | @split a b g D E n k hd hg he _ _ ihl ihr =>
    subst g
    obtain ⟨hag, hgb, _, hne⟩ := m.crossing_spec hab hd
    obtain ⟨⟨vl, cl⟩, ha, hgl, dl, nl⟩ := ihl hag.le
    obtain ⟨⟨vr, cr⟩, hgr, hb, dr, nr⟩ := ihr hgb
    have h1 := m.strict_card hag.le hne
    have h2 := m.strict_card hgb he
    refine ⟨⟨?_, ?_⟩, mem_union_left _ ha, mem_union_right _ hb, ?_, ?_⟩
    · exact fun A hA => (mem_union.mp hA).elim (vl A) (vr A)
    · intro t ht
      rcases le_total t (m.crossing (m.side a) (m.side b)) with h|h
      · obtain ⟨S, hs, hm⟩ := cl t ⟨ht.1, h⟩
        exact ⟨S, mem_union_left _ hs, hm⟩
      · obtain ⟨S, hs, hm⟩ := cr t ⟨h, ht.2⟩
        exact ⟨S, mem_union_right _ hs, hm⟩
    · have hn := card_pos.mpr (show (D ∩ E).Nonempty from ⟨_, mem_inter.mpr ⟨hgl, hgr⟩⟩)
      have hcard := card_union_add_card_inter D E
      omega
    · specialize nl hne
      specialize nr he
      omega

def left := min m.p (m.p + m.q)

def right := max m.p (m.p + m.q)

omit [Fintype I] [DecidableEq I] in
private theorem endpoints {x : K} (hx : x ∈ Set.Icc (0 : K) 1) :
    m.p + m.q*x ∈ Set.Icc m.left m.right := by
  rcases le_total 0 m.q with h|h
  · exact ⟨(min_le_left ..).trans (le_add_of_nonneg_right (mul_nonneg h hx.1)),
      (add_le_add_right (mul_le_of_le_one_right h hx.2) _).trans (le_max_right ..)⟩
  · refine ⟨(min_le_right ..).trans ?_, (add_le_of_nonpos_right ?_).trans (le_max_left ..)⟩
    · linarith only [mul_le_mul_of_nonpos_left hx.2 h]
    · exact mul_nonpos_of_nonpos_of_nonneg h hx.1

/-- Total queries include the endpoints. With no leaves the answer is known
without a query. A constant parameter or zero weights require only one. -/
inductive Run : Finset (Finset I) → ℕ → Prop where
  | empty (he : Fintype.card I = 0) : Run {∅} 0
  | one (hn : Fintype.card I ≠ 0) (he : m.left = m.right ∨ (∀ i, m.w i = 0)) : Run {m.side m.left} 1
  | both {D n} (hn : Fintype.card I ≠ 0) (hc : ¬(m.left = m.right ∨ (∀ i, m.w i = 0)))
      (tr : m.Trace m.left m.right D n) : Run D (n+2)

theorem oracle : ∃ D n, m.Run D n ∧ m.Covers m.left m.right D ∧
    D.card ≤ Fintype.card I + 1 ∧ n ≤ 2 * Fintype.card I + 1 := by
  have hab : m.left ≤ m.right := min_le_max
  have valid := (m.largest m.left).1.1
  by_cases he : Fintype.card I = 0
  · have hempty (A : Finset I) : A = ∅ :=
      card_eq_zero.mp (Nat.eq_zero_of_le_zero (A.card_le_univ.trans he.le))
    refine ⟨_, _, .empty he, ⟨?_, ?_⟩, by simp, by simp⟩
    · exact fun A _ => (hempty (m.side m.left) |>.trans (hempty A).symm) ▸ valid
    · exact fun t _ => ⟨m.side t, mem_singleton.mpr (hempty _), (m.largest t).1⟩
  by_cases hc : m.left = m.right ∨ (∀ i, m.w i = 0)
  · refine ⟨_, _, .one he hc, ⟨?_, ?_⟩, by simp, by simp⟩
    · exact fun A ha => (mem_singleton.mp ha).symm ▸ valid
    · intro t ht
      refine ⟨_, mem_singleton_self _, ?_⟩
      rcases hc with heq|hw
      · rw [le_antisymm (ht.2.trans heq.ge) ht.1]
        exact (m.largest m.left).1
      · refine ⟨valid, fun B hb => ?_⟩
        have h := (m.largest m.left).1.2 B hb
        simp [cost, extension, hw] at h ⊢
        exact h
  obtain ⟨D, n, tr⟩ := m.terminates m.left m.right hab
  obtain ⟨cov, _, _, hcard, hn⟩ := m.correct tr hab
  have hr := (m.side m.right).card_le_univ
  refine ⟨D, _, .both he hc tr, cov, by omega, ?_⟩
  by_cases hd : m.side m.left = m.side m.right
  · have hzero : n = 0 := by
      cases tr with
      | same => rfl
      | stop h | split h => exact False.elim (h hd)
    omega
  · specialize hn hd
    omega

def scalar (A : Finset I) : Quadratic K :=
  ⟨m.r, m.v - m.q * m.weight A, m.c + m.cost m.p A⟩

theorem scalar_eq (A : Finset I) (x : K) :
    (m.scalar A).eval x = m.objective x (bit A) := by
  unfold scalar Quadratic.eval objective
  rw [m.leaf_bit, m.affine m.p, m.affine (m.p + m.q * x)]
  dsimp only
  ring

private theorem minimize (p : Quadratic K) :
    ∃ x ∈ Set.Icc (0 : K) 1, (x = 0 ∨ x = 1 ∨ (0 < p.a ∧ x = p.vertex)) ∧
      ∀ y ∈ Set.Icc (0 : K) 1, p.eval x ≤ p.eval y := by
  let D : Finset K := insert 0 (insert 1 (({p.vertex} : Finset K).filter
    (fun y => 0 < p.a ∧ y ∈ Set.Icc (0 : K) 1)))
  obtain ⟨x, hx, hm⟩ := exists_min_image D p.eval ⟨0, mem_insert_self ..⟩
  have hx' : x ∈ Set.Icc (0 : K) 1 ∧ (x = 0 ∨ x = 1 ∨ (0 < p.a ∧ x = p.vertex)) := by
    simp only [D, mem_insert, mem_filter, mem_singleton] at hx
    rcases hx with rfl|rfl|⟨rfl, ha, hv⟩
    · simp
    · simp
    · exact ⟨hv, Or.inr (Or.inr ⟨ha, rfl⟩)⟩
  refine ⟨x, hx'.1, hx'.2, (p.lower_Icc_iff zero_le_one _).mpr ?_⟩
  exact ⟨hm _ (mem_insert_self ..), hm 1 (by simp [D]), fun ha hv => hm _ (by simp [D, ha, hv.1, hv.2])⟩

/-- Each returned side contributes one scalar minimum over the whole interval.
The best of these is globally optimal even against continuous ordered leaves. -/
theorem solve {D : Finset (Finset I)} (hc : m.Covers m.left m.right D) :
    ∃ A ∈ D, ∃ x ∈ Set.Icc (0 : K) 1,
      (x = 0 ∨ x = 1 ∨ (0 < m.r ∧ x = (m.scalar A).vertex)) ∧ m.feasible (bit A) ∧
      ∀ y ∈ Set.Icc (0 : K) 1, ∀ z, m.feasible z → m.objective x (bit A) ≤ m.objective y z := by
  have mins (A : Finset I) := minimize (m.scalar A)
  let point (A : Finset I) := (mins A).choose
  have hp (A : Finset I) := (mins A).choose_spec
  obtain ⟨S, hs, _⟩ := hc.2 m.left (Set.left_mem_Icc.mpr min_le_max)
  obtain ⟨A, ha, hm⟩ := exists_min_image D (fun A => (m.scalar A).eval (point A)) ⟨S, hs⟩
  refine ⟨A, ha, point A, (hp A).1, (hp A).2.1, m.feasible_bit (hc.1 A ha), ?_⟩
  intro y hy z hz
  obtain ⟨B, hb, hbest⟩ := hc.2 _ (m.endpoints hy)
  rw [← m.scalar_eq]
  refine (hm B hb).trans (((hp B).2.2 y hy).trans ?_)
  rw [m.scalar_eq, objective, objective, m.leaf_bit]
  exact add_le_add le_rfl (m.round hz hbest)

/-! ## Reduction of each query to an ordinary directed cut -/

def unary (t : K) (i : I) := m.a i + m.d i - t * m.w i + ∑ j, m.pair i j

/-- The first sum charges the sink and source arcs. The second charges arcs
between leaves crossing from the source side to the sink side. -/
def cut (t : K) (A : Finset I) :=
  (∑ i, (max (m.unary t i) 0 * bit A i + max (-m.unary t i) 0 * (1 - bit A i))) +
    ∑ i, ∑ j, (-m.pair i j) * (bit A i * (1 - bit A j))

theorem cut_eq (t : K) (A : Finset I) :
    m.cut t A = m.cost t A + ∑ i, max (-m.unary t i) 0 := by
  simp only [cut, cost, extension, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  have pairEq : (∑ j, m.pair i j) * bit A i +
      (∑ j, -m.pair i j * (bit A i * (1 - bit A j))) =
      ∑ j, m.pair i j * min (bit A i) (bit A j) := by
    rw [sum_mul, ← sum_add_distrib]
    refine sum_congr rfl fun j _ => ?_
    by_cases hi : i ∈ A <;> by_cases hj : j ∈ A <;> simp [bit, hi, hj]
  rw [← pairEq]
  rcases le_total 0 (m.unary t i) with h|h
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h)]
    unfold unary
    ring
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h)]
    unfold unary
    ring

theorem cut_nonneg (t : K) (A : Finset I) : 0 ≤ m.cut t A := by
  have h (i : I) : (0 : K) ≤ bit A i ∧ 0 ≤ (1 : K) - bit A i := by
    by_cases hi : i ∈ A <;> simp [bit, hi]
  refine add_nonneg (sum_nonneg fun i _ => ?_) (sum_nonneg fun i _ => sum_nonneg fun j _ => ?_)
  · exact add_nonneg (mul_nonneg (le_max_right ..) (h i).1)
      (mul_nonneg (le_max_right ..) (h i).2)
  · exact mul_nonneg (neg_nonneg.mpr (m.hp i j)) (mul_nonneg (h i).1 (h j).2)

/-- An order arc costs more than the empty cut. This permits a separate
finite capacity for each parameter, without a uniform coefficient bound. -/
noncomputable def orderArc (t : K) (A : Finset I) (i j : I) : K := by
  classical
  exact if m.prec i j ∧ i ∈ A ∧ j ∉ A then m.cut t ∅ + 1 else 0

noncomputable def orderedCut (t : K) (A : Finset I) :=
  m.cut t A + ∑ i, ∑ j, m.orderArc t A i j

omit [IsStrictOrderedRing K] in
private theorem ordered_eq (t : K) {A : Finset I} (h : m.valid A) :
    m.orderedCut t A = m.cut t A := by
  have hz (i j : I) : m.orderArc t A i j = 0 :=
    ite_eq_right (fun hx => hx.2.2 (h _ _ hx.1 hx.2.1))
  simp [orderedCut, hz]

private theorem order_violation (t : K) {A : Finset I} (h : ¬m.valid A) :
    m.orderedCut t ∅ < m.orderedCut t A := by
  unfold valid at h
  push Not at h
  obtain ⟨i, j, hij, hi, hj⟩ := h
  have hn (k l : I) : 0 ≤ m.orderArc t A k l := by
    unfold orderArc
    split
    · exact add_nonneg (m.cut_nonneg _ _) zero_le_one
    · exact le_rfl
  have h1 := single_le_sum (fun l _ => hn i l) (mem_univ j)
  have h2 := single_le_sum (f := fun k => ∑ l, m.orderArc t A k l)
    (fun k _ => sum_nonneg fun l _ => hn k l) (mem_univ i)
  have he : m.orderArc t A i j = m.cut t ∅ + 1 := ite_eq_left ⟨hij, hi, hj⟩
  rw [m.ordered_eq t (by simp [valid] : m.valid ∅), orderedCut]
  linarith only [h1, h2, he, m.cut_nonneg t A]

theorem min_cut_iff (t : K) (A : Finset I) :
    (∀ B, m.orderedCut t A ≤ m.orderedCut t B) ↔ m.Best t A := by
  have empty : m.valid ∅ := by simp [valid]
  have cmp {S T : Finset I} (hs : m.valid S) (ht : m.valid T) :
      m.orderedCut t S ≤ m.orderedCut t T ↔ m.cost t S ≤ m.cost t T := by
    rw [m.ordered_eq t hs, m.ordered_eq t ht, m.cut_eq, m.cut_eq, add_le_add_iff_right]
  constructor
  · intro h
    have hv : m.valid A := by
      by_contra hn
      exact (m.order_violation t hn).not_ge (h ∅)
    exact ⟨hv, fun B hb => (cmp hv hb).mp (h B)⟩
  · intro h B
    by_cases hb : m.valid B
    · exact (cmp h.1 hb).mpr (h.2 B hb)
    · exact ((cmp h.1 empty).mpr (h.2 ∅ empty)).trans (m.order_violation t hb).le

theorem largest_min_cut (t : K) :
    (∀ B, m.orderedCut t (m.side t) ≤ m.orderedCut t B) ∧
    (∀ A, (∀ B, m.orderedCut t A ≤ m.orderedCut t B) → A ⊆ m.side t) :=
  ⟨(m.min_cut_iff t _).mpr (m.largest t).1,
    fun A h => (m.largest t).2 A ((m.min_cut_iff t A).mp h)⟩

/-! ## Transfer of a rational answer to a continuous domain -/

variable (M : Model I ℚ)

def cast (L : Type*) [Field L] [LinearOrder L] [IsStrictOrderedRing L] : Model I L where
  r := M.r
  v := M.v
  c := M.c
  p := M.p
  q := M.q
  a i := M.a i
  d i := M.d i
  w i := M.w i
  pair i j := M.pair i j
  prec := M.prec
  hd i := Rat.cast_nonpos.mpr (M.hd i)
  hw i := Rat.cast_nonneg.mpr (M.hw i)
  hp i j := Rat.cast_nonpos.mpr (M.hp i j)

private theorem cast_objective (x : ℚ) (A : Finset I) :
    (M.cast K).objective x (bit A) = (M.objective x (bit A) : K) := by
  simp [cast, objective, leaf, bit, Rat.cast_sum]
  refine sum_congr rfl fun i _ => ?_
  by_cases hi : i ∈ A <;> simp [hi]

/-- Rational cut queries and scalar comparisons suffice even when the original
domain is a larger ordered field, in particular the real unit box. -/
theorem rational_optimum (L : Type*) [Field L] [LinearOrder L] [IsStrictOrderedRing L] :
    ∃ D n, M.Run D n ∧ D.card ≤ Fintype.card I + 1 ∧ n ≤ 2 * Fintype.card I + 1 ∧
    ∃ A ∈ D, ∃ x ∈ Set.Icc (0 : ℚ) 1,
      (x = 0 ∨ x = 1 ∨ (0 < M.r ∧ x = (M.scalar A).vertex)) ∧
      (M.cast L).feasible (bit A) ∧
      ∀ y ∈ Set.Icc (0 : L) 1, ∀ z, (M.cast L).feasible z →
        (M.cast L).objective x (bit A) ≤ (M.cast L).objective y z := by
  obtain ⟨D, n, tr, cov, hd, hn⟩ := M.oracle
  obtain ⟨A, ha, x, hx, hloc, _, best⟩ := M.solve cov
  let N := M.cast L
  refine ⟨D, n, tr, hd, hn, A, ha, x, hx, hloc, N.feasible_bit (cov.1 A ha), ?_⟩
  intro y hy z hz
  let t := N.p + N.q * y
  let B := N.side t
  have hb : M.valid B := (N.largest t).1.1
  obtain ⟨u, hu, hloc', hmin⟩ := minimize (N.scalar B)
  have hr : ∃ q : ℚ, (q : L) = u := by
    rcases hloc' with h|h|⟨_, h⟩
    · exact ⟨0, by simp [h]⟩
    · exact ⟨1, by simp [h]⟩
    · refine ⟨(M.scalar B).vertex, ?_⟩
      rw [h]
      simp [N, cast, Quadratic.vertex, scalar, weight, bit, Rat.cast_sum]
  obtain ⟨q, hq⟩ := hr
  have hq' : q ∈ Set.Icc (0 : ℚ) 1 := by
    rw [← hq] at hu
    exact ⟨Rat.cast_nonneg.mp hu.1, by exact_mod_cast hu.2⟩
  have lo : N.objective x (bit A) ≤ N.objective q (bit B) := by
    rw [M.cast_objective, M.cast_objective]
    exact Rat.cast_le.mpr (best q hq' _ (M.feasible_bit hb))
  refine lo.trans ?_
  rw [← N.scalar_eq, hq]
  refine (hmin y hy).trans ?_
  rw [N.scalar_eq, objective, objective, N.leaf_bit]
  exact add_le_add le_rfl (N.round hz (N.largest t).1)

end Model
end Minlp.OneCore
