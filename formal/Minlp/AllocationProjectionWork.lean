module

public import Minlp.AllocationProjectionQuadratic
public import Minlp.MergeWork
public import Minlp.EqualityDefect

@[expose] public section

/-!
# Breakpoint pricing for capped quadratic allocations

The cost model charges one unit per exact arithmetic operation, comparison
or elementary list or record operation. Prices here multiply the whole
demand balance. Arc i contributes slope zᵢaᵢ²/(2qᵢ) until price 2qᵢuᵢ/aᵢ.
The scan finds the least nonnegative balancing price or reports a capacity
deficit. The proof also covers fractional opening weights.
-/

noncomputable section
namespace Minlp.AllocationProjection
open Finset

namespace Pricing

structure Event where
  price : ℝ
  weight : ℝ

def ordered : ℝ → List Event → Prop
  | _, [] => True
  | p, e::es => p ≤ e.price ∧ 0 ≤ e.weight ∧ ordered e.price es

def slope (es : List Event) := (es.map Event.weight).sum

def volume (es : List Event) (p : ℝ) :=
  (es.map fun e => e.weight * min p e.price).sum

theorem slope_cons (e : Event) (es : List Event) :
    slope (e::es) = e.weight + slope es := by simp [slope]

theorem volume_cons (e : Event) (es : List Event) (p : ℝ) :
    volume (e::es) p = e.weight * min p e.price + volume es p := by simp [volume]

/-- Equal prices have a single combined loss of slope. This traversal
has one recursive call and inspects only the head of its result. -/
def pool : List Event → List Event
  | [] => []
  | e::es =>
    match pool es with
    | [] => [e]
    | f::fs =>
      if e.price = f.price then ⟨e.price, e.weight + f.weight⟩::fs else e::f::fs

theorem pool_length (es : List Event) : (pool es).length ≤ es.length := by
  induction es with
  | nil => simp [pool]
  | cons e es ih =>
    rw [pool]
    split
    · simp
    · next he =>
      rw [he] at ih
      split <;> simp only [List.length_cons] at * <;> omega

theorem pool_volume (es : List Event) (p : ℝ) : volume (pool es) p = volume es p := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    rw [pool, volume_cons e, ← ih]
    cases pool es
    · exact volume_cons e [] p
    · dsimp only
      split
      · next he => simp only [volume_cons, he]; ring
      · exact volume_cons e _ p

theorem pool_ordered {es : List Event} {l : ℝ} (h : ordered l es) : ordered l (pool es) := by
  induction es generalizing l with
  | nil => exact h
  | cons e es ih =>
    rw [ordered] at h
    have tail := ih h.2.2
    rw [pool]
    split
    · exact ⟨h.1,h.2.1,trivial⟩
    · next f fs he =>
      rw [he] at tail
      rw [ordered] at tail
      split
      · next eq => exact ⟨h.1,add_nonneg h.2.1 tail.2.1,eq.symm ▸ tail.2.2⟩
      · exact ⟨h.1,h.2.1,tail⟩

variable {es : List Event} {l d : ℝ}

theorem slope_nonneg (h : ordered l es) : 0 ≤ slope es := by
  induction es generalizing l with
  | nil => simp [slope]
  | cons e es ih =>
    rw [ordered] at h
    rw [slope_cons]
    exact add_nonneg h.2.1 (ih h.2.2)

theorem linear_bound (h : ordered l es) (p : ℝ) : volume es p ≤ slope es * p := by
  induction es generalizing l with
  | nil => simp [volume, slope]
  | cons e es ih =>
    rw [ordered] at h
    rw [volume_cons, slope_cons, add_mul]
    exact add_le_add (mul_le_mul_of_nonneg_left (min_le_left _ _) h.2.1) (ih h.2.2)

theorem linear_until (h : ordered l es) {p : ℝ} (hp : p ≤ l) :
    volume es p = slope es * p := by
  induction es generalizing l with
  | nil => simp [volume,slope]
  | cons e es ih =>
    rw [ordered] at h
    rw [volume_cons,slope_cons,add_mul,min_eq_left (hp.trans h.1),ih h.2.2 (hp.trans h.1)]

/-- The scan maintains the remaining demand and total unsaturated slope.
Each step tests the slope, then compares demand with supply at the next
breakpoint. A failed comparison removes one block of equal prices. -/
def scan (d b : ℝ) : List Event → Option ℝ × ℕ
  | [] => (none,1)
  | e::es =>
    if b = 0 then (none,3) else
    if d ≤ b * e.price then (some (d/b),7) else
    let r := scan (d-e.weight*e.price) (b-e.weight) es
    (r.1,r.2+12)

theorem scan_time (d b : ℝ) (es : List Event) :
    (scan d b es).2 ≤ 12*es.length+1 := by
  induction es generalizing d b with
  | nil => simp [scan]
  | cons e es ih =>
    have := ih (d-e.weight*e.price) (b-e.weight)
    rw [scan, List.length_cons]
    split_ifs <;> simp only <;> omega

/-- If the previous breakpoint is still below demand, the answer is
strictly above that breakpoint. No smaller price balances the block. -/
theorem scan_spec (h : ordered l es) (low : slope es * l < d) :
    match (scan d (slope es) es).1 with
    | none => ∀ p, volume es p < d
    | some p => l < p ∧ volume es p = d ∧ ∀ r < p, volume es r < d := by
  induction es generalizing d l with
  | nil => simpa [scan,volume,slope] using low
  | cons e es ih =>
    have hb := slope_nonneg h
    rw [ordered] at h
    rw [scan]
    by_cases zero : slope (e::es) = 0
    · rw [ite_eq_left zero]
      intro p
      have le := linear_bound (es := e::es) (l := l) h p
      rw [zero, zero_mul] at le low
      exact le.trans_lt low
    · rw [ite_eq_right zero]
      have pos := lt_of_le_of_ne hb (Ne.symm zero)
      by_cases enough : d ≤ slope (e::es) * e.price
      · rw [ite_eq_left enough]
        let p := d / slope (e::es)
        have bound : p ≤ e.price := (div_le_iff₀ pos).mpr (by rwa [mul_comm])
        refine ⟨(lt_div_iff₀ pos).mpr (by rwa [mul_comm]), ?_, fun r hr => ?_⟩
        · have ord : ordered e.price (e::es) := ⟨le_rfl,h.2⟩
          rw [linear_until ord bound, mul_div_cancel₀ _ pos.ne']
        · apply (linear_bound (l := l) (es := e::es) h r).trans_lt
          rw [mul_comm]
          exact (lt_div_iff₀ pos).mp hr
      · rw [ite_eq_right enough]
        dsimp only
        have later : slope es * e.price < d-e.weight*e.price := by
          rw [slope_cons] at enough
          linarith
        rw [slope_cons, add_sub_cancel_left]
        have rest := ih h.2.2 later
        have smaller (r) (hr : volume es r < d-e.weight*e.price) :
            volume (e::es) r < d := by
          rw [volume_cons]
          linarith only [hr,mul_le_mul_of_nonneg_left (min_le_right r e.price) h.2.1]
        split at rest
        · exact fun r => smaller r (rest r)
        · next p _ =>
          refine ⟨h.1.trans_lt rest.1,?_,fun r hr => smaller r (rest.2.2 r hr)⟩
          rw [volume_cons,min_eq_right rest.1.le,rest.2.1]
          ring

def earlier (e f : Event) := decide (e.price ≤ f.price)

def events (es : List Event) := pool (es.mergeSort earlier)

theorem events_volume (es : List Event) (p : ℝ) : volume (events es) p = volume es p := by
  rw [events,pool_volume]
  exact ((List.mergeSort_perm es earlier).map _).sum_eq

private theorem sorted_ordered (es : List Event) (h : ∀ e ∈ es, 0 ≤ e.price ∧ 0 ≤ e.weight) :
    ordered 0 (es.mergeSort earlier) := by
  have ord (xs : List Event) (l : ℝ) (low : ∀ x ∈ xs, l ≤ x.price ∧ 0 ≤ x.weight)
      (sort : xs.Pairwise fun x y => x.price ≤ y.price) : ordered l xs := by
    induction xs generalizing l with
    | nil => trivial
    | cons x xs ih =>
      obtain ⟨hle,hw⟩ := low x List.mem_cons_self
      obtain ⟨step,tail⟩ := List.pairwise_cons.mp sort
      exact ⟨hle,hw,ih _ (fun y hy => ⟨step y hy,(low y (List.mem_cons_of_mem _ hy)).2⟩) tail⟩
  refine ord _ _ (fun e he => h e (List.mem_mergeSort.mp he)) ?_
  simpa [earlier] using List.pairwise_mergeSort (le := earlier)
    (by simp [earlier]; exact fun _ _ _ => le_trans)
    (by simp [earlier]; exact fun _ _ => le_total _ _) es

theorem events_ordered (es : List Event) (h : ∀ e ∈ es, 0 ≤ e.price ∧ 0 ≤ e.weight) :
    ordered 0 (events es) :=
  pool_ordered (sorted_ordered es h)

private theorem below {l : ℝ} {xs : List Event} (h : ordered l xs)
    (e : Event) (he : e ∈ xs) : l ≤ e.price := by
  induction xs generalizing l with
  | nil => contradiction
  | cons f fs ih =>
    rw [ordered] at h
    rcases List.mem_cons.mp he with rfl|he
    · exact h.1
    · exact h.1.trans (ih h.2.2 he)

/-- All events at a given price are processed together, even if their
combined weight vanishes. -/
theorem events_distinct (es : List Event) (h : ∀ e ∈ es, 0 ≤ e.price ∧ 0 ≤ e.weight) :
    (events es).Pairwise fun x y => x.price < y.price := by
  have strict {l : ℝ} {xs : List Event} (h : ordered l xs) :
      (pool xs).Pairwise fun x y => x.price < y.price := by
    induction xs generalizing l with
    | nil => simp [pool]
    | cons e es ih =>
      rw [ordered] at h
      have ord := pool_ordered h.2.2
      have lt := ih h.2.2
      rw [pool]
      split
      · simp
      · next f fs eq =>
        rw [eq] at ord lt
        obtain ⟨head,tail⟩ := List.pairwise_cons.mp lt
        split
        · next same =>
          apply List.pairwise_cons.mpr
          exact ⟨fun x hx => same.symm ▸ head x hx,tail⟩
        · next ne =>
          have first := lt_of_le_of_ne (below ord f List.mem_cons_self) ne
          refine List.pairwise_cons.mpr ⟨fun x hx => ?_,lt⟩
          rcases List.mem_cons.mp hx with rfl|hx
          · exact first
          · exact first.trans (head x hx)
  exact strict (sorted_ordered es h)

def exactEvents (xs : List Event) :=
  ∀ e ∈ xs, ∃ p w : ℚ, e.price = p ∧ e.weight = w

private theorem pool_exact (es : List Event) (h : exactEvents es) : exactEvents (pool es) := by
  induction es with
  | nil => exact h
  | cons e es ih =>
    have he := h e List.mem_cons_self
    have hs := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    rw [pool]
    split
    · simpa [exactEvents] using he
    · next f fs eq =>
      rw [eq] at hs
      split
      · obtain ⟨p,w,hp,hw⟩ := he
        obtain ⟨_,v,_,hv⟩ := hs f List.mem_cons_self
        intro x hx
        rcases List.mem_cons.mp hx with rfl|hx
        · exact ⟨p,w+v,hp,by simp [hw,hv]⟩
        · exact hs x (List.mem_cons_of_mem _ hx)
      · intro x hx
        rcases List.mem_cons.mp hx with rfl|hx
        · exact he
        · exact hs x hx

theorem events_exact (es : List Event) (h : exactEvents es) : exactEvents (events es) :=
  pool_exact _ fun e he => h e (List.mem_mergeSort.mp he)

theorem slope_exact {es : List Event} (h : exactEvents es) :
    ∃ b : ℚ, slope es = (b : ℝ) := by
  induction es with
  | nil => exact ⟨0,by simp [slope]⟩
  | cons e es ih =>
    obtain ⟨_,w,_,hw⟩ := h e List.mem_cons_self
    obtain ⟨b,hb⟩ := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    exact ⟨w+b,by rw [slope_cons,hw,hb,Rat.cast_add]⟩

theorem scan_exact {es : List Event} (h : exactEvents es) (d b : ℚ) {p : ℝ}
    (got : (scan d b es).1 = some p) : ∃ x : ℚ, p = x := by
  induction es generalizing d b with
  | nil => simp [scan] at got
  | cons e es ih =>
    rw [scan] at got
    split at got
    · contradiction
    split at got
    · exact ⟨d/b,by rw [← Option.some.inj got,Rat.cast_div]⟩
    obtain ⟨r,w,hr,hw⟩ := h e List.mem_cons_self
    apply ih (fun x hx => h x (List.mem_cons_of_mem _ hx)) (d-w*r) (b-w)
    simpa [hw,hr] using got

end Pricing

namespace Quads

open Pricing

variable {I : Type*} [Fintype I] (Q : Quads I)

def event (i : I) : Event :=
  ⟨2*Q.q i*Q.u i/Q.a i, Q.z i * Q.a i ^ 2 / (2*Q.q i)⟩

def records := univ.toList.map Q.event

theorem valid_order : ordered 0 (events Q.records) := by
  apply events_ordered
  intro e he
  obtain ⟨i,_,rfl⟩ := List.mem_map.mp he
  exact ⟨div_nonneg (mul_nonneg (mul_pos two_pos (Q.hq i)).le (Q.hu i)) (Q.ha i).le,
    div_nonneg (mul_nonneg (Q.hz i) (sq_nonneg _)) (mul_pos two_pos (Q.hq i)).le⟩

theorem volume_supply {p : ℝ} (hp : 0 ≤ p) :
    volume (events Q.records) p = Q.supply (Q.alloc p) := by
  rw [events_volume,records,volume,List.map_map,sum_map_toList,supply]
  refine sum_congr rfl fun i _ => ?_
  have ha := Q.ha i
  have hq := Q.hq i
  have den := mul_pos two_pos hq
  simp only [Function.comp_apply,event,alloc,response]
  rw [max_eq_right (div_nonneg (mul_nonneg hp ha.le) den.le)]
  rcases le_total p (2*Q.q i*Q.u i/Q.a i) with he|he
  · have lo : p*Q.a i/(2*Q.q i) ≤ Q.u i :=
      (div_le_iff₀ den).mpr (by linarith only [(le_div_iff₀ ha).mp he])
    rw [min_eq_left he,min_eq_right lo]
    ring
  · have hi : Q.u i ≤ p*Q.a i/(2*Q.q i) :=
      (le_div_iff₀ den).mpr (by linarith only [(div_le_iff₀ ha).mp he])
    rw [min_eq_right he,min_eq_left hi]
    field_simp

/-- Allow 16 steps per input arc for indexing, forming the two scalars
and emitting a record. Each comparison reads two prices. Combining ties
costs at most eight steps per sorted record, and summing the initial slope
costs four per combined record. -/
def price (d : ℝ) : Option ℝ × ℕ :=
  if d = 0 then (some 0,2) else
  let xs := Q.records
  let ys := xs.mergeSort earlier
  let zs := pool ys
  let r := scan d (slope zs) zs
  (r.1,16*xs.length + MergeWork.time earlier xs 3 + 8*ys.length + 4*zs.length + r.2 + 6)

theorem price_time (d : ℝ) :
    (Q.price d).2 ≤ 15*(Fintype.card I * Nat.clog 2 (Fintype.card I)) +
      42 * Fintype.card I + 8 := by
  have len : Q.records.length = Fintype.card I := by simp [records]
  have sort := MergeWork.time_le earlier Q.records 3
  have same := (List.mergeSort_perm Q.records earlier).length_eq
  have small := pool_length (Q.records.mergeSort earlier)
  have scanBound := scan_time d (slope (events Q.records)) (events Q.records)
  unfold events at scanBound
  unfold price
  split
  · simp only; omega
  · dsimp only
    rw [len] at sort
    omega

omit [Fintype I] in
private theorem at_zero : Q.alloc 0 = 0 := by
  ext i
  simp [alloc,response,min_eq_right (Q.hu i)]

/-- The first attainable price is selected even when the upper limit is
flat. A missing result is a strict capacity deficit, including no arcs. -/
theorem price_spec {d : ℝ} (hd : 0 ≤ d) :
    match (Q.price d).1 with
    | none => Q.supply Q.u < d
    | some p => 0 ≤ p ∧ Q.feasible d (Q.alloc p) ∧
        ∀ r, 0 ≤ r → r < p → Q.supply (Q.alloc r) < d := by
  unfold price
  by_cases zero : d = 0
  · rw [ite_eq_left zero]
    exact ⟨le_rfl,⟨Q.alloc_box 0,by simp [Q.at_zero,supply,zero]⟩,
      fun _ hr hlt => (hlt.not_ge hr).elim⟩
  rw [ite_eq_right zero]
  change match (scan d (slope (events Q.records)) (events Q.records)).1 with
    | none => _
    | some p => 0 ≤ p ∧ Q.feasible d (Q.alloc p) ∧
        ∀ r, 0 ≤ r → r < p → Q.supply (Q.alloc r) < d
  have spec := scan_spec Q.valid_order (d := d) (by simpa using lt_of_le_of_ne hd (Ne.symm zero))
  split at spec
  · by_contra! cap
    obtain ⟨p,hp,feas⟩ := Q.water_fill hd cap
    exact (spec p).ne ((Q.volume_supply hp).trans feas.2)
  · refine ⟨spec.1.le,⟨Q.alloc_box _,(Q.volume_supply spec.1.le).symm.trans spec.2.1⟩,?_⟩
    intro r hr lt
    exact (Q.volume_supply hr).symm.trans_lt (spec.2.2 _ lt)

/-- The computed price itself is rational on rational data, including
a root at the first point of a flat interval. -/
theorem price_rational (a u q z : I → ℚ)
    (ha : ∀ i, Q.a i = a i) (hu : ∀ i, Q.u i = u i)
    (hq : ∀ i, Q.q i = q i) (hz : ∀ i, Q.z i = z i)
    (d : ℚ) {p : ℝ} (got : (Q.price d).1 = some p) : ∃ x : ℚ, p = x := by
  have exacts : exactEvents (events Q.records) := by
    apply events_exact
    intro e he
    obtain ⟨i,_,rfl⟩ := List.mem_map.mp he
    exact ⟨2*q i*u i/a i,z i*(a i)^2/(2*q i),by simp [event,ha,hu,hq],
      by simp [event,ha,hq,hz]⟩
  obtain ⟨b,hb⟩ := slope_exact exacts
  unfold price at got
  split at got
  · exact ⟨0,by rw [← Option.some.inj got,Rat.cast_zero]⟩
  · apply scan_exact exacts d b
    rw [← hb]
    exact got

/-- All maximizing prices balance at a feasible anchor. At zero mass
an arc's response can change, but its physical flow cannot. -/
theorem maximizing_iff {d t : ℝ} (hd : 0 ≤ d) (hc : d ≤ Q.supply Q.u) :
    (∀ r, Q.dual d r ≤ Q.dual d t) ↔ Q.feasible d (Q.alloc t) := by
  refine ⟨fun hr => ⟨Q.alloc_box _,?_⟩,fun ht => (Q.water_fill_optimum ht).2.1⟩
  obtain ⟨p,_,hp⟩ := Q.water_fill hd hc
  have he := (Q.water_fill_optimum hp).1
  have eq : Q.supply (Q.alloc t) = d := by
    rw [← hp.2, supply, supply]
    refine sum_congr rfl fun i _ => ?_
    rcases (Q.hz i).eq_or_lt with zero|pos
    · simp [← zero]
    have gap := Q.gap_bound hp t
    rw [← he] at gap
    have bnd := single_le_sum (f := fun j => Q.z j *
        (Q.q j * (Q.alloc p j - Q.alloc t j)^2))
      (fun j _ => mul_nonneg (Q.hz j) (mul_nonneg (Q.hq j).le (sq_nonneg _))) (mem_univ i)
    have same : Q.alloc p i = Q.alloc t i := by
      by_contra diff
      exact (mul_pos pos (mul_pos (Q.hq i) (sq_pos_of_ne_zero (sub_ne_zero.mpr diff)))).not_ge
        (bnd.trans (gap.trans (sub_nonpos.mpr (hr p))))
    rw [same]
  exact eq

/-- For positive demand the algorithm finds the least maximizing price
even among unrestricted real prices. This includes full saturation and
arcs with zero mass. -/
theorem least_price {d p : ℝ} (hd : 0 < d) (got : (Q.price d).1 = some p) :
    Q.feasible d (Q.alloc p) ∧ (∀ r, Q.dual d r ≤ Q.dual d p) ∧
    ∀ r, Q.dual d p ≤ Q.dual d r → p ≤ r := by
  have spec := Q.price_spec hd.le
  rw [got] at spec
  obtain ⟨_,hp,least⟩ := spec
  obtain ⟨_,best,_⟩ := Q.water_fill_optimum hp
  refine ⟨hp,best,?_⟩
  intro r hr
  have eq := ((Q.maximizing_iff hd.le (Q.capacity hp)).mp
    (fun t => (best t).trans hr)).2
  have nonneg : 0 ≤ r := by
    by_contra! neg
    have h0 : Q.alloc r = 0 := by
      funext i
      have v := div_nonpos_of_nonpos_of_nonneg
        (mul_nonpos_of_nonpos_of_nonneg neg.le (Q.ha i).le) (mul_pos two_pos (Q.hq i)).le
      simp [alloc,response,max_eq_left v,min_eq_right (Q.hu i)]
    exact hd.ne (by simpa [h0,supply] using eq)
  exact le_of_not_gt fun lt => (least r nonneg lt).ne eq

/-- The exact price also solves a lower demand constraint. A surplus
pays at least the balancing price times its size. -/
theorem lower_optimum {d : ℝ} (hd : 0 ≤ d) (hc : d ≤ Q.supply Q.u) :
    ∃ p, (Q.price d).1 = some p ∧ 0 ≤ p ∧ Q.feasible d (Q.alloc p) ∧
      ∀ y ∈ Set.Icc 0 Q.u, d ≤ Q.supply y →
        Q.value (Q.alloc p) + p * (Q.supply y-d) ≤ Q.value y := by
  have spec := Q.price_spec hd
  split at spec
  · exact (spec.not_ge hc).elim
  · next p eq =>
    refine ⟨p,eq,spec.1,spec.2.1,fun y box _ => ?_⟩
    rw [← (Q.water_fill_optimum spec.2.1).1]
    have weak := Q.dual_bound (y := y) (d := Q.supply y) ⟨box,rfl⟩ p
    unfold dual at *
    linarith only [weak]

/-- At fractional openings the reciprocal formula is exact precisely
when its on-state shares fit the caps on all positive-mass arcs. -/
theorem reciprocal_exact_iff {d : ℝ} (hd : 0 ≤ d) (hs : 0 < Q.denom) :
    (∃ y, Q.feasible d y ∧ Q.value y = d^2/Q.denom) ↔
      ∀ i, 0 < Q.z i → Q.share d i ≤ Q.u i := by
  constructor
  · rintro ⟨y,hy,eq⟩ i hi
    have gap := Q.reciprocal_gap hs hy.2
    rw [eq,sub_self] at gap
    have zero := (sum_eq_zero_iff_of_nonneg (f := fun j => Q.z j *
      (Q.q j * (y j-Q.share d j)^2)) (fun j _ => mul_nonneg (Q.hz j)
        (mul_nonneg (Q.hq j).le (sq_nonneg _)))).mp gap.symm i (mem_univ _)
    have same : y i = Q.share d i := by
      by_contra ne
      exact (mul_pos hi (mul_pos (Q.hq i) (sq_pos_of_ne_zero (sub_ne_zero.mpr ne)))).ne' zero
    exact same ▸ hy.1.2 i
  · intro caps
    let y := fun i => min (Q.share d i) (Q.u i)
    have same (i) (pos : 0 < Q.z i) : y i = Q.share d i := min_eq_left (caps i pos)
    refine ⟨y,⟨⟨fun i => le_min ?_ (Q.hu i),fun i => min_le_right _ _⟩,?_⟩,?_⟩
    · exact div_nonneg (mul_nonneg hd (Q.ha i).le) (mul_pos (Q.hq i) hs).le
    · refine Eq.trans ?_ (Q.share_supply d hs)
      refine sum_congr rfl fun i _ => ?_
      rcases (Q.hz i).eq_or_lt with hz|hz
      · simp [← hz]
      · rw [same i hz]
    · refine Eq.trans ?_ (Q.share_value d hs)
      refine sum_congr rfl fun i _ => ?_
      rcases (Q.hz i).eq_or_lt with hz|hz
      · simp [← hz]
      · rw [same i hz]

/-- Reciprocal coefficient after dropping zero-cap arcs. -/
def usable (i : I) := if 0 < Q.u i then Q.a i ^ 2 / Q.q i else 0

def mass := ∑ i, Q.z i * Q.usable i

/-- Without upper clipping on positive-cap arcs a balancing price gives
the reciprocal response, including at zero demand. -/
theorem uncapped {d p : ℝ} (balance : Q.supply (Q.alloc p) = d) (pos : 0 < Q.mass)
    (free : ∀ i, 0 < Q.u i → p * Q.a i ≤ 2 * Q.q i * Q.u i) (i : I) :
    Q.a i * Q.alloc p i = (d/Q.mass) * Q.usable i := by
  have form (j : I) : Q.a j * Q.alloc p j = (max 0 p/2) * Q.usable j := by
    by_cases u : 0 < Q.u j
    · have den := mul_pos two_pos (Q.hq j)
      have small : p*Q.a j/(2*Q.q j) ≤ Q.u j :=
        (div_le_iff₀ den).mpr (by linarith only [free j u])
      rw [usable,ite_eq_left u,alloc,response,min_eq_right (max_le u.le small)]
      rcases le_total 0 p with hp|hp
      · rw [max_eq_right hp,max_eq_right (div_nonneg (mul_nonneg hp (Q.ha j).le) den.le)]
        ring
      · rw [max_eq_left hp,max_eq_left (div_nonpos_of_nonpos_of_nonneg
          (mul_nonpos_of_nonpos_of_nonneg hp (Q.ha j).le) den.le)]
        simp
    · have zero : Q.alloc p j = 0 :=
        le_antisymm (((Q.alloc_box _).2 j).trans (le_of_not_gt u)) ((Q.alloc_box _).1 j)
      simp [zero,usable,u]
  have mult : (max 0 p/2)*Q.mass = d := by
    rw [← balance,supply,mass,mul_sum]
    exact sum_congr rfl fun j _ => by rw [form,mul_left_comm]
  rw [form,← mult,mul_div_cancel_right₀ _ pos.ne']

end Quads

/-- The cap-active and reciprocal Gram matrices coincide at an
unclipped balancing anchor, after removing the same zero-cap arcs. -/
theorem uncapped_gram {I J : Type*} [Fintype I] [Fintype J] (Q : J → Quads I)
    (d p S : J → ℝ) (balance : ∀ j, (Q j).supply ((Q j).alloc (p j)) = d j)
    (pos : ∀ j, 0 < (Q j).mass)
    (free : ∀ j i, 0 < (Q j).u i → p j * (Q j).a i ≤ 2 * (Q j).q i * (Q j).u i) :
    EqualityDefect.gram (fun j => 1/S j) (fun j i => (Q j).a i * (Q j).alloc (p j) i) =
    EqualityDefect.gram (fun j => d j^2 / ((Q j).mass^2 * S j)) (fun j => (Q j).usable) := by
  unfold EqualityDefect.gram
  refine sum_congr rfl fun j _ => ?_
  ext i k
  simp only [Matrix.smul_apply,Matrix.vecMulVec,Matrix.of_apply,smul_eq_mul]
  rw [(Q j).uncapped (balance j) (pos j) (free j),
    (Q j).uncapped (balance j) (pos j) (free j)]
  simp only [div_eq_mul_inv,mul_inv_rev]
  ring

/-- The per-block bound adds over heterogeneous customer arc sets. -/
theorem price_work {J : Type*} [Fintype J] {I : J → Type*} [∀ j, Fintype (I j)]
    (Q : ∀ j, Quads (I j)) (d : J → ℝ) :
    (∑ j, ((Q j).price (d j)).2) ≤ ∑ j,
      (15 * (Fintype.card (I j) * Nat.clog 2 (Fintype.card (I j))) +
        42 * Fintype.card (I j) + 8) :=
  sum_le_sum fun j _ => (Q j).price_time _

end Minlp.AllocationProjection
