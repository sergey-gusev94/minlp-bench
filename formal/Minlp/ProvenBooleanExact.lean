module

public import Minlp.SpinReduction
public import Minlp.PottsModel
public import Minlp.FrustratedTolerance
public import Mathlib.Order.Interval.Finset.Nat
public import Mathlib.Algebra.BigOperators.Group.Finset.Powerset

@[expose] public section

/-!
# The Boolean carrier and the parity window algorithm

See `report/topics/boolean-exact/method.tex`. The sliding window stores the
last `r` bits of each prefix. Omitting the negative positions is equivalent
to fixing their padding at zero. The transition minimizes over the one bit
that falls out of the window. Its choice is indexed only by the new key.
-/

noncomputable section
namespace Minlp.BooleanExact

open Finset BooleanDP
open ParityQuotient (Cube Fits imageTerm xorBit reducedCost)
open Reflection (coefficient reflections)

/-- The minimizing endpoint of a unit carrier row suffices even when the
opposite side is unbounded. Any separate bounds on the carrier must admit
the reconstructed value for the solution to be feasible. -/
theorem unit_carrier {X : Type*} (p : X → ℝ) (D : Set ℝ) (a γ σ : ℝ)
    (ha : a ^ 2 = 1) (hg : γ ^ 2 = 1) (hs : σ ∈ D)
    (lo : 0 < γ * a → ∀ t ∈ D, σ ≤ t) (hi : γ * a < 0 → ∀ t ∈ D, t ≤ σ)
    (x : X) (best : ∀ y, γ * a * (σ - p x) ≤ γ * a * (σ - p y)) :
    let m := γ * a * (σ - p x)
    let z := γ * m
    p x + a * z = σ ∧ p x + a * z ∈ D ∧ γ * z = m ∧
    ∀ y t, p y + a * t ∈ D → m ≤ γ * a * (σ - p y) ∧ γ * a * (σ - p y) ≤ γ * t := by
  intro m z
  have eq : p x + a * z = σ := by
    have one : (γ * a) ^ 2 = 1 := by rw [mul_pow, hg, ha, one_mul]
    calc
      _ = p x + (γ * a) ^ 2 * (σ - p x) := by unfold z m; ring
      _ = σ := by rw [one, one_mul, add_sub_cancel]
  refine ⟨eq, eq.symm ▸ hs, by unfold z; rw [← mul_assoc, ← sq, hg, one_mul], ?_⟩
  intro y t ht
  exact ⟨best y, (Potts.carrier_floor a γ (p y) σ t ha hg
    ⟨fun h => lo h _ ht, fun h => hi h _ ht⟩).1⟩

variable {q : ℕ}

abbrev Word (q : ℕ) := Bits (Fin q)
abbrev Stage (q : ℕ) := ℕ → Word q → ℤ

/-- At time `t`, the cost depends on the arriving bit and at most `r`
previous positions. -/
def Local (r : ℕ) (G : Stage q) : Prop :=
  ∀ t < q, ∀ x y, (∀ i : Fin q, t ≤ i.val + r → i.val ≤ t → x i = y i) → G t x = G t y

def state (q r t : ℕ) : Finset (Fin q) :=
  univ.filter fun i => t ≤ i.val + r ∧ i.val < t

/-- Restore the forgotten bit. During the first `r` steps, no bit is lost. -/
def restore (r t : ℕ) (x : Word q) (b : Bool) : Word q :=
  fun i => if i.val + r = t then b else x i

def offer (r t : ℕ) (prev g : Word q → ℤ) (x : Word q) (b : Bool) : ℤ :=
  prev (restore r t x b) + g (restore r t x b)

/-- Gather transitions with the same surviving state. -/
def table (r : ℕ) (G : Stage q) : Stage q
  | 0, _ => 0
  | t+1, x =>
    let cost := offer r t (table r G t) (G t) x
    min (cost false) (cost true)

/-- The bit recorded at a state, with ties going to zero. -/
def record (r : ℕ) (G : Stage q) (t : ℕ) (s : Key (state q r (t+1))) : Bool :=
  let cost := offer r t (table r G t) (G t) (decode _ s)
  decide (cost true < cost false)

def recover (r : ℕ) (G : Stage q) : ℕ → Word q → Word q
  | 0, x => x
  | t+1, x => recover r G t (restore r t x (record r G t (encode _ x)))

variable {r : ℕ} {G : Stage q}

private lemma offer_eq {t : ℕ} (ht : t < q) (loc : Local r G)
    (prev : ∀ x y, Agree (state q r t) x y → table r G t x = table r G t y)
    (x y : Word q) (h : Agree (state q r (t+1)) x y) :
    offer r t (table r G t) (G t) x = offer r t (table r G t) (G t) y := by
  funext b
  have eq (i : Fin q) (hi : t ≤ i.val + r) (hj : i.val ≤ t) :
      restore r t x b i = restore r t y b i := by
    unfold restore
    split
    · rfl
    · exact h i (mem_filter.mpr ⟨mem_univ _, by omega, by omega⟩)
  have he := prev (restore r t x b) (restore r t y b) fun i hi =>
    eq i (mem_filter.mp hi).2.1 (mem_filter.mp hi).2.2.le
  rw [offer, offer, he, loc t ht _ _ eq]

/-- Each table entry depends only on the encoded state. -/
theorem table_key (loc : Local r G) {t : ℕ} (ht : t ≤ q) :
    ∀ x y, Agree (state q r t) x y → table r G t x = table r G t y := by
  induction t with
  | zero => intros; rfl
  | succ t ih =>
    intro x y h
    simp only [table, offer_eq ht loc (ih (by omega)) x y h]

private lemma recorded_min (loc : Local r G) {t : ℕ} (ht : t < q) (x : Word q) :
    offer r t (table r G t) (G t) x (record r G t (encode _ x)) = table r G (t+1) x := by
  have he := offer_eq ht loc (table_key loc ht.le) _ x (decode_encode _ x)
  simp only [record, he, table]
  have pick (f : Bool → ℤ) : f (decide (f true < f false)) = min (f false) (f true) := by
    rcases lt_or_ge (f true) (f false) with h|h
    · simp [h, min_eq_right h.le]
    · simp [h.not_gt, h]
  exact pick _

/-- Backtracking preserves all positions needed later and attains the table
value with the sum of costs charged so far. -/
theorem traceback (loc : Local r G) {t : ℕ} (ht : t ≤ q) (x : Word q) :
    (∀ i : Fin q, t ≤ i.val + r → recover r G t x i = x i) ∧
    (∑ j ∈ range t, G j (recover r G t x)) = table r G t x := by
  induction t generalizing x with
  | zero => simp [recover, table]
  | succ t ih =>
    let b := record r G t (encode _ x)
    let y := restore r t x b
    obtain ⟨keep, cost⟩ := ih (by omega) y
    rw [recover]
    constructor
    · intro i hi
      exact (keep i (by omega)).trans (show y i = x i from ite_eq_right (by omega))
    · change (∑ j ∈ range (t+1), G j (recover r G t y)) = _
      rw [sum_range_succ, cost, loc t ht _ y (fun i hi _ => keep i hi)]
      exact recorded_min loc ht x

/-- Each prefix itself gives a candidate for the key it reaches. -/
theorem prefix_bound (r : ℕ) (G : Stage q) (t : ℕ) (x : Word q) :
    table r G t x ≤ ∑ j ∈ range t, G j x := by
  induction t with
  | zero => simp [table]
  | succ t ih =>
    let b := if h : t - r < q then x ⟨t - r, h⟩ else false
    have eq : restore r t x b = x := by
      funext i
      unfold restore
      split
      · unfold b
        rw [dite_eq_left (by omega)]
        exact congrArg x (Fin.ext (by dsimp; omega))
      · rfl
    let cost := offer r t (table r G t) (G t) x
    have le : min (cost false) (cost true) ≤ cost b := by
      cases b
      · exact min_le_left ..
      · exact min_le_right ..
    rw [sum_range_succ]
    refine le.trans ?_
    unfold cost offer
    rw [eq]
    exact add_le_add_left ih _

theorem key_bound (q r t : ℕ) :
    Fintype.card (Key (state q r t)) ≤ 2^r := by
  rw [key_count]
  apply Nat.pow_le_pow_right (by decide)
  have h : (state q r t).card ≤ (Ico (t-r) t).card := by
    apply card_le_card_of_injOn Fin.val _ (Fin.val_injective.injOn)
    intro i hi
    have := (mem_filter.mp hi).2
    exact mem_Ico.mpr ⟨by omega, by omega⟩
  rw [Nat.card_Ico] at h
  omega

/-- The number of predecessor bits is at most one per stage and key. -/
theorem trace_count (q r : ℕ) :
    (∑ t ∈ range q, Fintype.card (Key (state q r (t+1)))) ≤ q * 2^r := by
  calc
    _ ≤ ∑ _ ∈ range q, 2 ^ r := sum_le_sum fun t _ => key_bound q r (t+1)
    _ = _ := by simp

/-! ## Binary factors and quotient terms -/

def bits (x : Word q) : Cube q := fun i => if x i then 1 else 0

private lemma bits_onto (y : Cube q) : ∃ x, bits x = y := by
  refine ⟨fun i => decide (y i ≠ 0), ?_⟩
  funext i
  have bit : ∀ b : ZMod 2, b = 0 ∨ b = 1 := by decide
  rcases bit (y i) with h|h <;> simp [bits, h]

/-- The labelled elimination algorithm uses binary labels with one factor
for every nonzero monomial, including the constant. -/
def monomial (c : Finset (Fin q) →₀ ℤ) (M : Finset (Fin q)) : Potts.Factor false (Fin q) Bool where
  scope := M
  cost x := if ∀ i ∈ M, bits x i ≠ 0 then (c M : ℝ) else 0
  stable := by
    intro x y h
    have eq (i : Fin q) (hi : i ∈ M) : bits x i = bits y i := by
      simp only [bits, h.labels rfl i hi]
    have iff : (∀ i ∈ M, bits x i ≠ 0) ↔ (∀ i ∈ M, bits y i ≠ 0) :=
      ⟨fun a i hi => eq i hi ▸ a i hi, fun a i hi => (eq i hi).symm ▸ a i hi⟩
    simp only [iff]

/-- Elimination in any complete order returns an optimum of the original
integer polynomial, reconstructed by the stored choices. -/
theorem elimination_optimum (c : Finset (Fin q) →₀ ℤ)
    (order : List (Fin q)) (all : ∀ i, i ∈ order) (seed : Word q) :
    let F := c.support.toList.map (monomial c)
    let x := bits (Potts.traceback order F seed)
    (Reflection.value c x : ℝ) = Potts.score (Potts.eliminate order F) seed ∧
    ∀ y, Reflection.value c x ≤ Reflection.value c y := by
  intro F x
  have same (y : Word q) : Potts.score F y = (Reflection.value c (bits y) : ℝ) := by
    simp only [Potts.score, F, List.map_map, Reflection.value, Int.cast_sum]
    rw [← List.sum_toFinset _ (nodup_toList c.support), toList_toFinset]
    simp [monomial, Function.comp_def]
  obtain ⟨he, low⟩ := Potts.optimal order F (fun i _ => List.mem_toFinset.mpr (all i)) seed
  have eq : (Reflection.value c x : ℝ) = Potts.score (Potts.eliminate order F) seed :=
    (same _).symm.trans he
  refine ⟨eq, fun y => ?_⟩
  obtain ⟨z, rfl⟩ := bits_onto y
  exact Int.cast_le.mp (eq.le.trans ((low z).trans_eq (same z)))

/-- One visit to each live factor before every elimination. -/
def scans : List (Fin q) → Potts.Factors false (Fin q) Bool → ℕ
  | [], _ => 0
  | v :: vs, F => F.length + scans vs (Potts.step v F)

private lemma step_length (v : Fin q) (F : Potts.Factors false (Fin q) Bool)
    (hv : v ∈ Potts.support F) : (Potts.step v F).length ≤ F.length := by
  change (Potts.rest v F).length + 1 ≤ F.length
  induction F with
  | nil => simp [Potts.support] at hv
  | cons f F ih =>
    change v ∈ f.scope ∪ Potts.support F at hv
    by_cases h : v ∈ f.scope
    · simpa [Potts.rest, h] using
        (List.length_filter_le (fun g : Potts.Factor false (Fin q) Bool => decide (v ∉ g.scope)) F)
    simpa [Potts.rest, h] using ih ((mem_union.mp hv).resolve_left h)

/-- An order without repetitions among variables in the initial scopes
visits at most `d * m^2` factors in its scans for `m` initial factors of
degree at most `d`. This counts neither pairs within scopes nor table keys. -/
theorem factor_scans (order : List (Fin q)) (F : Potts.Factors false (Fin q) Bool)
    (nd : order.Nodup) (sub : order.toFinset ⊆ Potts.support F)
    {d : ℕ} (deg : ∀ f ∈ F, f.scope.card ≤ d) :
    scans order F ≤ order.length * F.length ∧ order.length * F.length ≤ d * F.length^2 := by
  constructor
  · clear deg
    induction order generalizing F with
    | nil => simp [scans]
    | cons v vs ih =>
      obtain ⟨fresh, nd⟩ := List.nodup_cons.mp nd
      rw [List.toFinset_cons] at sub
      have hs : vs.toFinset ⊆ Potts.support (Potts.step v F) := by
        rw [Potts.step_support]
        intro i hi
        exact mem_erase.mpr ⟨fun h => fresh (List.mem_toFinset.mp (h ▸ hi)),
          sub (mem_insert_of_mem hi)⟩
      rw [scans, List.length_cons, Nat.succ_mul, add_comm _ F.length]
      exact Nat.add_le_add_left ((ih _ nd hs).trans
        (Nat.mul_le_mul_left _ (step_length _ _ (sub (mem_insert_self ..))))) _
  · have size : (Potts.support F).card ≤ d * F.length := by
      clear sub
      induction F with
      | nil => simp [Potts.support]
      | cons f F ih =>
        change (f.scope ∪ Potts.support F).card ≤ _
        rw [List.length_cons, Nat.mul_succ, add_comm]
        exact (card_union_le ..).trans (Nat.add_le_add (deg f (by simp))
          (ih (fun g h => deg g (List.mem_cons_of_mem _ h))))
    rw [sq, ← mul_assoc, ← List.toFinset_card_of_nodup nd]
    exact Nat.mul_le_mul_right _ ((card_le_card sub).trans size)

variable {g d : ℕ} {c : Finset (Fin (q + g)) →₀ ℤ}

/-- Each nonzero term fits in a window of the arriving bit and `r` older bits. -/
def Covered (r g d : ℕ) (c : Finset (Fin (q + g)) →₀ ℤ) : Prop :=
  ∀ S, coefficient d c S ≠ 0 → Fits (imageTerm g S) (r+1)

theorem covered_of_span (hg : 0 < g) (deg : ∀ M ∈ c.support, M.card ≤ d)
    (inv : ∀ i : Fin g, ParityQuotient.residue i ∈ reflections c)
    (wide : ∀ S, coefficient d c S ≠ 0 → Fits S (r+1+g)) : Covered r g d c := by
  intro S hs
  have h := ParityQuotient.span hg ((ParityQuotient.gauges d c deg).mp inv S hs) (wide S hs)
  simpa using h

/-- The stage indexed by the largest quotient position of each term.
An empty support has XOR zero and therefore costs zero. -/
def stage (g d : ℕ) (c : Finset (Fin (q + g)) →₀ ℤ) : Stage q :=
  fun t x => ∑ S ∈ univ.erase ∅ with (imageTerm g S).sup Fin.val = t,
    (-2 * coefficient d c S) * xorBit (∑ j ∈ imageTerm g S, bits x j)

private lemma in_window {M : Finset (Fin q)} (h : Fits M (r+1)) {t : ℕ}
    (e : M.sup Fin.val = t) {i : Fin q} (hi : i ∈ M) :
    t ≤ i.val + r ∧ i.val ≤ t := by
  obtain ⟨u, hu, he⟩ := exists_mem_eq_sup M ⟨i, hi⟩ Fin.val
  have upper : i.val ≤ M.sup Fin.val := Finset.le_sup hi
  have := h i hi u hu
  omega

/-- Every nonconstant term with nonzero coefficient occurs in exactly
one layer. Building all local masks visits at most `r+1` positions per term. -/
theorem schedule_size (hg : 0 < g) (deg : ∀ M ∈ c.support, M.card ≤ d)
    (inv : ∀ i : Fin g, ParityQuotient.residue i ∈ reflections c)
    (cover : Covered r g d c) :
    let terms := (univ.erase ∅).filter fun S => coefficient d c S ≠ 0
    (∑ t ∈ range q, (terms.filter fun S => (imageTerm g S).sup Fin.val = t).card)
      = terms.card ∧ (∑ S ∈ terms, (imageTerm g S).card) ≤ terms.card * (r+1) := by
  intro terms
  constructor
  · rw [sum_card_fiberwise_eq_card_filter]
    refine congrArg Finset.card (filter_true_of_mem fun S h => ?_)
    obtain ⟨hs, hz⟩ := mem_filter.mp h
    obtain ⟨i, hi⟩ := nonempty_iff_ne_empty.mpr (mem_erase.mp hs).1
    have hn : (imageTerm g S).Nonempty := by
      by_contra! e
      have ha := ParityQuotient.parity hg ((ParityQuotient.gauges d c deg).mp inv S hz)
        (fun j => if i = j then 1 else 0)
      simp [hi, e] at ha
    obtain ⟨u, _, hu⟩ := exists_mem_eq_sup _ hn Fin.val
    exact mem_range.mpr (hu.trans_lt u.isLt)
  · calc
      _ ≤ ∑ _ ∈ terms, (r+1) := by
        refine sum_le_sum fun S h => ?_
        let t := (imageTerm g S).sup Fin.val
        have size : (imageTerm g S).card ≤ (Ico (t-r) (t+1)).card := by
          apply card_le_card_of_injOn Fin.val _ Fin.val_injective.injOn
          intro i hi
          have := in_window (cover S (mem_filter.mp h).2) (t := t) rfl hi
          exact mem_Ico.mpr ⟨by omega, by omega⟩
        rw [Nat.card_Ico] at size
        omega
      _ = _ := by rw [sum_const, smul_eq_mul]

theorem stage_local (cover : Covered r g d c) : Local r (stage g d c) := by
  intro t _ x y h
  refine sum_congr rfl fun S hs => ?_
  by_cases hz : coefficient d c S = 0
  · simp [hz]
  refine congrArg (_ * ·) (congrArg xorBit (sum_congr rfl fun i hi => ?_))
  obtain ⟨hl, hr⟩ := in_window (cover S hz) (mem_filter.mp hs).2 hi
  simp only [bits, h _ hl hr]

theorem stage_total (g d : ℕ) (c : Finset (Fin (q + g)) →₀ ℤ) (x : Word q) :
    (∑ S, coefficient d c S) + ∑ t ∈ range q, stage g d c t x =
      reducedCost g d c (bits x) := by
  simp only [stage, reducedCost, sum_filter]
  rw [sum_comm]
  let f (S : Finset (Fin (q+g))) :=
    (-2 * coefficient d c S) * xorBit (∑ j ∈ imageTerm g S, bits x j)
  have h := sum_erase_add univ f (mem_univ ∅)
  have hz : f ∅ = 0 := by simp [f, imageTerm, xorBit]
  rw [hz, add_zero] at h
  rw [← h]
  unfold f
  refine congrArg (_ + ·) (sum_congr rfl fun S _ => ?_)
  rcases (imageTerm g S).eq_empty_or_nonempty with he|hn
  · simp [he, xorBit]
  obtain ⟨i, _, eq⟩ := exists_mem_eq_sup _ hn Fin.val
  simp [eq, i.isLt]

/-- A final key determines the full assignment via the predecessor bits and
the zero-anchor lift. -/
def point (r g d : ℕ) (c : Finset (Fin (q + g)) →₀ ℤ) (s : Key (state q r q)) :
    Cube (q + g) :=
  ParityQuotient.lift g (bits (recover r (stage g d c) q (decode _ s)))

def final (r g d : ℕ) (c : Finset (Fin (q + g)) →₀ ℤ) (s : Key (state q r q)) : ℤ :=
  table r (stage g d c) q (decode _ s)

/-- Minimizing the last table and adding the constant gives exactly the
scaled cube minimum. The traced assignment attains it. -/
theorem window_optimum (hg : 0 < g) (deg : ∀ M ∈ c.support, M.card ≤ d)
    (inv : ∀ i : Fin g, ParityQuotient.residue i ∈ reflections c)
    (cover : Covered r g d c) :
    ∃ s : Key (state q r q), (∀ u, final r g d c s ≤ final r g d c u) ∧
      2^d * Reflection.value c (point r g d c s) =
        (∑ S, coefficient d c S) + final r g d c s ∧
      ∀ x, Reflection.value c (point r g d c s) ≤ Reflection.value c x := by
  obtain ⟨s, _, hs⟩ := exists_min_image univ (final r g d c) univ_nonempty
  have best := fun u => hs u (mem_univ _)
  have loc := stage_local cover
  have att := (traceback loc le_rfl (decode (state q r q) s)).2
  have eq : 2 ^ d * Reflection.value c (point r g d c s) =
      (∑ S, coefficient d c S) + final r g d c s := by
    rw [ParityQuotient.reduce d c hg deg inv, point, ParityQuotient.project_lift hg,
      ← stage_total, att]
    rfl
  refine ⟨s, best, eq, fun x => ?_⟩
  apply le_of_mul_le_mul_left _ (pow_pos (by decide : (0 : ℤ) < 2) d)
  obtain ⟨y, he⟩ := bits_onto (ParityQuotient.diff (q := q) g x)
  rw [eq, ParityQuotient.reduce d c hg deg inv, ← he, ← stage_total]
  have h := best (encode _ y)
  unfold final at h
  rw [table_key loc le_rfl _ y (decode_encode _ y)] at h
  exact add_le_add_right (h.trans (prefix_bound _ _ _ _)) _

/-! ## The Walsh--Hadamard transform on the local masks -/

abbrev Mask (n : ℕ) := Finset (Fin n)

variable {n : ℕ}

def maskBits (z : Mask n) : Cube n := fun i => if i ∈ z then 1 else 0

/-- One addition or subtraction per output mask. -/
def butterfly (i : Fin n) (f : Mask n → ℤ) (z : Mask n) : ℤ :=
  if i ∈ z then f (z.erase i) - f (insert i z) else f (z.erase i) + f (insert i z)

/-- Process coordinates in reverse list order, counting output entries. -/
def transform (a : Mask n → ℤ) : List (Fin n) → (Mask n → ℤ) × ℕ
  | [] => (a, 0)
  | i :: is =>
    let (f, k) := transform a is
    (butterfly i f, k + Fintype.card (Mask n))

private def phase (z M : Mask n) : ℤ :=
  ∏ i ∈ M, if i ∈ z then (-1 : ℤ) else 1

private def partialTransform (a : Mask n → ℤ) (A z : Mask n) : ℤ :=
  ∑ M ∈ A.powerset, a ((z \ A) ∪ M) * phase z M

private lemma butterfly_eq (a : Mask n → ℤ) {A : Mask n} {i : Fin n} (hi : i ∉ A) :
    butterfly i (partialTransform a A) = partialTransform a (insert i A) := by
  funext z
  have unchanged (M : Mask n) (hm : M ∈ A.powerset) (u : Mask n)
      (hu : ∀ j, j ≠ i → (j ∈ u ↔ j ∈ z)) : phase u M = phase z M := by
    refine prod_congr rfl fun j hj => ?_
    have ne : j ≠ i := fun h => hi (h ▸ mem_powerset.mp hm hj)
    simp only [hu j ne]
  have base : z.erase i \ A = z \ insert i A := by
    ext j
    simp [and_assoc, and_left_comm]
  have high (M : Mask n) : (insert i z \ A) ∪ M = (z \ insert i A) ∪ insert i M := by
    ext j
    by_cases hj : j = i <;> simp [hj, hi]
  have lo : partialTransform a A (z.erase i) =
      ∑ M ∈ A.powerset, a ((z \ insert i A) ∪ M) * phase z M := by
    refine sum_congr rfl fun M hm => ?_
    rw [base, unchanged M hm _ (fun j hj => by simp [hj])]
  have plus : (if i ∈ z then (-1 : ℤ) else 1) * partialTransform a A (insert i z) =
      ∑ M ∈ A.powerset, a ((z \ insert i A) ∪ insert i M) * phase z (insert i M) := by
    rw [partialTransform, mul_sum]
    refine sum_congr rfl fun M hm => ?_
    have hnot : i ∉ M := notMem_mono (mem_powerset.mp hm) hi
    rw [high, unchanged M hm _ (fun j hj => by simp [hj])]
    unfold phase
    rw [prod_insert hnot, mul_left_comm]
  have h : partialTransform a (insert i A) z =
      partialTransform a A (z.erase i) +
        (if i ∈ z then (-1 : ℤ) else 1) * partialTransform a A (insert i z) := by
    rw [lo, plus, partialTransform, sum_powerset_insert hi]
  rw [h]
  by_cases hz : i ∈ z <;> simp [butterfly, hz, sub_eq_add_neg]

private lemma transform_prefix (a : Mask n → ℤ) (l : List (Fin n)) (hl : l.Nodup) :
    transform a l = (partialTransform a l.toFinset, l.length * 2^n) := by
  induction l with
  | nil =>
    have h : partialTransform a ∅ = a := by
      funext z
      simp [partialTransform, phase]
    simp [transform, h]
  | cons i l ih =>
    obtain ⟨fresh, hnd⟩ := List.nodup_cons.mp hl
    have hi : i ∉ l.toFinset := by simpa using fresh
    rw [transform, ih hnd, List.toFinset_cons, List.length_cons, Nat.succ_mul]
    simp only [butterfly_eq a hi, Mask, Fintype.card_finset, Fintype.card_fin]

/-- The full transform takes exactly `n * 2^n` additions and subtractions
over the integer table. -/
theorem transform_spec (a : Mask n → ℤ) (order : List (Fin n)) (nd : order.Nodup)
    (all : order.toFinset = univ) :
    (transform a order).2 = n * 2^n ∧
    ∀ z, (transform a order).1 z =
      ∑ M, a M * Reflection.walsh M (Multiplicative.ofAdd (maskBits z)) := by
  have len := List.toFinset_card_of_nodup nd
  rw [all, card_univ, Fintype.card_fin] at len
  rw [transform_prefix a order nd, all, ← len]
  refine ⟨rfl, fun z => ?_⟩
  simp only [partialTransform, powerset_univ, sdiff_eq_empty_iff_subset.mpr (subset_univ z), empty_union]
  refine sum_congr rfl fun M _ => congrArg (a M * ·) ?_
  change phase z M = ∏ i ∈ M, Reflection.sign (maskBits z i)
  refine prod_congr rfl fun i _ => ?_
  by_cases hi : i ∈ z <;> simp [Reflection.sign, maskBits, hi]

/-- The most recent position has offset zero in a local mask. -/
def offset (r t : ℕ) (i : Fin q) : Fin (r+1) :=
  ⟨(t - i.val) % (r+1), Nat.mod_lt _ (by omega)⟩

def windowMask (r t : ℕ) (x : Word q) : Mask (r+1) :=
  univ.filter fun j => ∃ i : Fin q, i.val + j.val = t ∧ x i = true

/-- Collect all coefficients with the same local support at step `t`. -/
def layer (r g d : ℕ) (c : Finset (Fin (q + g)) →₀ ℤ) (t : ℕ) (M : Mask (r+1)) : ℤ :=
  ∑ S ∈ univ.erase ∅ with (imageTerm g S).sup Fin.val = t,
    if (imageTerm g S).image (offset r t) = M then -2 * coefficient d c S else 0

private theorem local_parity {t : ℕ} {M : Mask q} (h : Fits M (r+1))
    (ht : M.sup Fin.val = t) (x : Word q) :
    ∑ j ∈ M.image (offset r t), maskBits (windowMask r t x) j = ∑ i ∈ M, bits x i := by
  have eq (i : Fin q) (hi : i ∈ M) : i.val + (offset r t i).val = t := by
    have := in_window h ht hi
    dsimp [offset]
    rw [Nat.mod_eq_of_lt (by omega)]
    omega
  rw [sum_image]
  · refine sum_congr rfl fun i hi => ?_
    have iff : offset r t i ∈ windowMask r t x ↔ x i = true := by
      rw [windowMask, mem_filter]
      refine ⟨?_, fun hx => ⟨mem_univ _, i, eq i hi, hx⟩⟩
      rintro ⟨_, j, hj, hx⟩
      have he : j = i := Fin.ext (Nat.add_right_cancel (hj.trans (eq i hi).symm))
      exact he ▸ hx
    simp only [maskBits, iff, bits]
  · intro i hi j hj he
    have hs := eq i hi
    rw [he] at hs
    exact Fin.ext (Nat.add_right_cancel (hs.trans (eq j hj).symm))

/-- The Walsh numerator of the local layer is twice its contribution to
the recurrence, so integer division by two is exact. -/
theorem stage_transform (cover : Covered r g d c) (t : ℕ) (x : Word q)
    (order : List (Fin (r+1))) (nd : order.Nodup) (all : order.toFinset = univ) :
    let a := layer r g d c t
    (∑ M, a M) - (transform a order).1 (windowMask r t x) = 2 * stage g d c t x := by
  intro a
  rw [(transform_spec a order nd all).2, ParityQuotient.window]
  refine congrArg (2 * ·) ?_
  unfold a layer
  simp only [sum_mul, ite_mul, zero_mul]
  rw [sum_comm]
  refine sum_congr rfl fun S hs => ?_
  by_cases hz : coefficient d c S = 0
  · simp [hz]
  simp [local_parity (cover S hz) (mem_filter.mp hs).2]

/-- Count the local mask positions, one insertion per term, the Walsh
operations, a running total and a subtraction and halving per mask, and
two additions and a comparison per output key. Space counts the schedule,
trace, two transform arrays and two successive state tables in entries. -/
theorem window_counts (hg : 0 < g) (deg : ∀ M ∈ c.support, M.card ≤ d)
    (inv : ∀ i : Fin g, ParityQuotient.residue i ∈ reflections c)
    (cover : Covered r g d c)
    (order : List (Fin (r+1))) (nd : order.Nodup) (all : order.toFinset = univ) :
    let terms := (univ.erase ∅).filter fun S => coefficient d c S ≠ 0
    let setup := (∑ S ∈ terms, (imageTerm g S).card) +
      ∑ t ∈ range q, (terms.filter fun S => (imageTerm g S).sup Fin.val = t).card
    let ops := ∑ t ∈ range q, (transform (layer r g d c t) order).2
    let cells := Fintype.card (Mask (r+1))
    let keys := fun t => Fintype.card (Key (state q r t))
    let trace := ∑ t ∈ range q, keys (t+1)
    setup + ops + 3*q*cells + 3*trace ≤ terms.card * (r+2) + q*(r+6)*2^(r+1) ∧
      ∀ t, terms.card + trace + 2*cells + keys t + keys (t+1) ≤
        terms.card + q*2^r + 3*2^(r+1) := by
  intro terms setup ops cells keys trace
  obtain ⟨insertions, positions⟩ := schedule_size hg deg inv cover
  have prepare : setup ≤ terms.card * (r+2) := by
    unfold setup
    rw [insertions]
    exact Nat.add_le_add_right positions _
      |>.trans_eq (Nat.mul_succ terms.card (r+1)).symm
  have transforms : ops = q * ((r+1) * 2^(r+1)) := by
    unfold ops
    rw [sum_congr rfl (fun t _ => (transform_spec (layer r g d c t) order nd all).1)]
    simp
  have size : cells = 2^(r+1) := by simp [cells]
  have tr : trace ≤ q*2^r := trace_count q r
  constructor
  · rw [transforms, size, pow_succ]
    linarith only [prepare, tr, Nat.zero_le (q*2^r)]
  · intro t
    rw [size, pow_succ]
    have bound (i : ℕ) : keys i ≤ 2^r := key_bound q r i
    linarith only [tr, bound t, bound (t+1)]

/-! ## Integer sizes in the window algorithm -/

/-- Contribution of one source monomial to a Walsh coefficient. -/
def contribution (d : ℕ) (M : Mask n) (b : ℤ) (S : Mask n) :=
  if S ⊆ M then (-1)^S.card * (b * 2^(d-M.card)) else 0

/-- Removing the empty support leaves exactly the nonconstant XOR mass
of this monomial. -/
theorem monomial_mass (M : Mask n) (b : ℤ) (hd : M.card ≤ d) :
    (∑ S ∈ univ.erase ∅, |-2 * contribution d M b S|) +
      2 * 2^(d-M.card) * |b| = 2 * 2^d * |b| := by
  let f := fun S => |-2 * contribution d M b S|
  have he : f ∅ = 2 * 2^(d-M.card) * |b| := by
    simp [f, contribution, abs_mul, abs_pow]
    ring
  rw [← he, sum_erase_add _ _ (mem_univ ∅)]
  have eq : (∑ S, f S) = ∑ _ ∈ M.powerset, 2 * 2^(d-M.card) * |b| := by
    rw [← sum_subset (subset_univ M.powerset) (f := f) (by
      intro S _ hs
      simp [f, contribution, show ¬ S ⊆ M from mt mem_powerset.mpr hs])]
    refine sum_congr rfl fun S hs => ?_
    simp [f, contribution, mem_powerset.mp hs, abs_mul, abs_pow]
    ring
  rw [eq, sum_const, nsmul_eq_mul, card_powerset, Nat.cast_pow, Nat.cast_ofNat]
  calc
    _ = 2 * (2^M.card * 2^(d-M.card)) * |b| := by ring
    _ = _ := by rw [← pow_add, Nat.add_sub_of_le hd]

/-- Total absolute value of the nonconstant XOR coefficients. -/
def mass (d : ℕ) (c : Mask n →₀ ℤ) :=
  ∑ S ∈ univ.erase ∅, |-2 * coefficient d c S|

theorem coefficient_budget (d : ℕ) (c : Mask n →₀ ℤ) (deg : ∀ M ∈ c.support, M.card ≤ d) :
    |2^d * c ∅| + mass d c ≤ 2 * 2^d * (∑ M ∈ c.support, |c M|) := by
  let rest := fun M : Mask n => 2 * 2^(d-M.card) * |c M|
  have nonneg (M : Mask n) : 0 ≤ rest M := by unfold rest; positivity
  have h₀ : |2^d * c ∅| ≤ ∑ M ∈ c.support, rest M := by
    by_cases h : ∅ ∈ c.support
    · refine le_trans ?_ (single_le_sum (fun M _ => nonneg M) h)
      simp [rest, abs_mul, abs_pow, mul_assoc]
      have : 0 ≤ (2:ℤ)^d * |c ∅| := by positivity
      omega
    · rw [Finsupp.notMem_support_iff.mp h, mul_zero, abs_zero]
      exact sum_nonneg fun M _ => nonneg M
  have h₁ : mass d c ≤ ∑ M ∈ c.support,
      ∑ S ∈ univ.erase ∅, |-2 * contribution d M (c M) S| := by
    rw [sum_comm]
    refine sum_le_sum fun S _ => ?_
    rw [coefficient, mul_sum]
    exact abs_sum_le_sum_abs _ _
  apply (add_le_add h₀ h₁).trans_eq
  rw [← sum_add_distrib, mul_sum]
  refine sum_congr rfl fun M hM => ?_
  rw [add_comm]
  exact monomial_mass M (c M) (deg M hM)

/-- The exact size test used for integer coefficients of degree at most four. -/
theorem coefficient_limit (d : ℕ) (c : Mask n →₀ ℤ) (deg : ∀ M ∈ c.support, M.card ≤ d)
    (hd : d ≤ 4) (bound : (∑ M ∈ c.support, |c M|) < 2^46) :
    |2^d * c ∅| + mass d c < 2^51 := by
  apply lt_of_le_of_lt (coefficient_budget d c deg)
  have pow : (2 : ℤ)^d ≤ 2^4 := pow_le_pow_right₀ (by decide) hd
  apply lt_of_le_of_lt (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left pow
    (by decide : (0:ℤ) ≤ 2)) (sum_nonneg (fun _ _ => abs_nonneg _)))
  omega

theorem prefix_mass (g d : ℕ) (c : Mask (q+g) →₀ ℤ) (x : Word q) (t : ℕ) :
    |∑ j ∈ range t, stage g d c j x| ≤ mass d c := by
  simp only [stage, sum_filter]
  rw [sum_comm]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun S _ => ?_)
  rw [sum_ite_eq]
  unfold xorBit
  split_ifs <;> simp

/-- Both candidate values for a key are actual partial path costs, even
when only the cheaper one is retained. -/
theorem offer_mass (cover : Covered r g d c) {t : ℕ} (ht : t < q) (x : Word q) (b : Bool) :
    |offer r t (table r (stage g d c) t) (stage g d c t) x b| ≤ mass d c := by
  let y := restore r t x b
  let z := recover r (stage g d c) t y
  have loc := stage_local cover
  obtain ⟨keep, cost⟩ := traceback loc ht.le y
  have h := prefix_mass g d c z (t+1)
  rw [sum_range_succ, cost, loc t ht _ y (fun i hi _ => keep i hi)] at h
  exact h

private lemma layer_mass (r g d : ℕ) (c : Mask (q+g) →₀ ℤ) (t : ℕ) :
    (∑ M, |layer r g d c t M|) ≤ mass d c := by
  unfold layer
  apply (sum_le_sum fun _ _ => abs_sum_le_sum_abs _ _).trans
  rw [sum_comm]
  simp only [abs_ite, abs_zero, sum_ite_eq, mem_univ, ite_true]
  exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => abs_nonneg _)

/-- Every intermediate transform entry is a signed sum over distinct
coefficients. -/
private lemma partial_bound (a : Mask n → ℤ) (A z : Mask n) :
    |partialTransform a A z| ≤ ∑ M, |a M| := by
  let f := fun M => (z \ A) ∪ M
  have undo (M : Mask n) (hM : M ∈ A.powerset) : f M ∩ A = M := by
    ext i
    by_cases hi : i ∈ A
    · simp [f, hi]
    · simp [hi, notMem_mono (mem_powerset.mp hM) hi]
  have inj : Set.InjOn f A.powerset := by
    intro M hm N hn he
    exact (undo M hm).symm.trans ((congrArg (· ∩ A) he).trans (undo N hn))
  apply (abs_sum_le_sum_abs _ _).trans
  refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg (subset_univ (A.powerset.image f))
    (fun _ _ _ => abs_nonneg _))
  rw [sum_image inj]
  refine sum_le_sum fun M _ => ?_
  have norm : |phase z M| = 1 := by
    rw [phase, Finset.abs_prod]
    exact prod_eq_one (fun i _ => by split <;> simp)
  rw [abs_mul, norm, mul_one]

/-- All intermediate Walsh tables, including the total at the zero key,
fit the nonconstant coefficient budget. -/
theorem transform_mass (r g d : ℕ) (c : Mask (q+g) →₀ ℤ) (t : ℕ)
    (order : List (Fin (r+1))) (nd : order.Nodup) (z : Mask (r+1)) :
    |(transform (layer r g d c t) order).1 z| ≤ mass d c := by
  rw [transform_prefix _ _ nd]
  exact (partial_bound (layer r g d c t) order.toFinset z).trans (layer_mass r g d c t)

/-- The layer numerator is bounded even when the two terms have opposite
signs. -/
theorem numerator_limit (r g d : ℕ) (c : Mask (q+g) →₀ ℤ) (t : ℕ)
    (order : List (Fin (r+1))) (nd : order.Nodup) (z : Mask (r+1))
    (deg : ∀ M ∈ c.support, M.card ≤ d) (hd : d ≤ 4)
    (bound : (∑ M ∈ c.support, |c M|) < 2^46) :
    let a := layer r g d c t
    |(∑ M, a M) - (transform a order).1 z| < 2^52 := by
  intro a
  have h := (abs_sub (∑ M, a M) ((transform a order).1 z)).trans
    (add_le_add ((abs_sum_le_sum_abs _ _).trans (layer_mass r g d c t))
       (transform_mass r g d c t order nd z))
  have h₁ := coefficient_limit d c deg hd bound
  have h₂ := abs_nonneg (2^d * c ∅)
  unfold a at *
  omega

/-! ## Level tables -/

/-- With a surviving pivot, one assignment per complementary pair is
stored. With no surviving bit, one discarded bit is a free gauge. Both
joint traces fit within the sequential trace budget. -/
theorem compressed_trace (b r : ℕ) :
    (if b = 0 then r-1 else r * 2^(b-1)) ≤ traceBits b r / 2 := by
  cases b with
  | zero =>
    cases r with
    | zero => simp
    | succ r =>
      obtain ⟨eq, lo⟩ := trace_cost 1 r
      rw [Nat.one_add] at eq
      have last := (trace_cost 0 (r+1)).1
      rw [Nat.zero_add] at last
      simp only [ite_true, Nat.add_sub_cancel, pow_one, pow_zero] at *
      omega
  | succ b =>
    have h := (trace_cost (b+1) r).2
    rw [pow_succ, ← Nat.mul_assoc] at h
    simp only [Nat.succ_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
    omega

/-- Every partial path cost and every table value lies in the signed
range given by the sum of the magnitudes of the spin coefficients. -/
theorem level_entries {V I : Type*} [DecidableEq V] [Fintype V] (m : Model V I) (a : I → ℤ)
    (cost : ∀ i ∈ m.terms, ∀ x, m.cost i x = a i * ∏ v ∈ m.scope i, spin (x v))
    (s : Finset V) (x : Bits V) :
    |m.charged s x| ≤ ∑ i ∈ m.terms, |a i| ∧ |m.table s x| ≤ ∑ i ∈ m.terms, |a i| := by
  have unit (b : Bool) : |spin b| = 1 := by cases b <;> simp [spin]
  have path (z : Bits V) : |m.charged s z| ≤ ∑ i ∈ m.terms, |a i| := by
    unfold Model.charged
    refine (abs_sum_le_sum_abs _ _).trans ?_
    refine le_trans (sum_le_sum fun i hi => ?_) (sum_le_sum_of_subset_of_nonneg
      (filter_subset _ _) (fun i _ _ => abs_nonneg (a i)))
    simp [cost i (mem_filter.mp hi).1 z, abs_mul, abs_prod, unit]
  exact ⟨path x, path _⟩

/-! ## Losses from rounding and Boolean folding -/

open Frustrated.Acceptance (projection inversion published)

variable {V E : Type*} [Fintype V] [Fintype E]

/-- The quadratic after replacing each square by its linear term. -/
def folded (k : ℝ) (a : V → ℝ) (u v : E → V) (Q : E → ℝ) (x : V → ℝ) :=
  k + ((∑ i, a i * x i) + ∑ e, Q e * (x (u e) * x (v e)))

private lemma square_error {x b ρ : ℝ} (hb : b = 0 ∨ b = 1) (hx : |x - b| ≤ ρ) :
    |x ^ 2 - x| ≤ ρ * (1+ρ) := by
  have h := Frustrated.Acceptance.expanded hb hx
  rw [show x ^ 2 - x = x * (x-1) by ring, abs_mul]
  rcases hb with rfl | rfl
  · rw [sub_zero] at hx
    rw [abs_sub_comm]
    exact mul_le_mul hx h.2 (abs_nonneg _) ((abs_nonneg _).trans hx)
  · rw [mul_comm]
    exact mul_le_mul hx h.1 (abs_nonneg _) ((abs_nonneg _).trans hx)

/-- A lower bound on the Boolean fold implies a bound on the original
carrier after the rounding, folding and row allowances have been paid.
The square coefficients are already included in the folded linear terms. -/
theorem paid_bound (k : ℝ) (a s : V → ℝ) (u v : E → V) (Q : E → ℝ)
    {x b ρ : V → ℝ} (hb : ∀ i, b i = 0 ∨ b i = 1) (hx : ∀ i, |x i - b i| ≤ ρ i)
    {L A R N φ : ℝ} (hR : 0 ≤ R) (h₁ : R < 1) (low : L ≤ folded k a u v Q b)
    (row : folded k a u v Q x + (∑ i, s i * (x i ^ 2 - x i)) - φ ≤ A + R * |φ| + N) :
    let Ex := (∑ i, |a i| * ρ i) +
      ∑ e, |Q e| * (ρ (u e) + ρ (v e) + ρ (u e) * ρ (v e))
    let Ef := ∑ i, |s i| * (ρ i * (1 + ρ i))
    published L (Ex + Ef + N + A) R ≤ φ := by
  intro Ex Ef
  have fold : |∑ i, s i * (x i ^ 2 - x i)| ≤ Ef := by
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (square_error (hb i) (hx i)) (abs_nonneg _)
  have hm (i : V) : |b i| ≤ 1 := by rcases hb i with h|h <;> simp [h]
  have move : |folded k a u v Q x - folded k a u v Q b| ≤ Ex := by
    simpa only [folded, add_sub_add_left_eq_sub, one_mul, add_comm (ρ (v _)) (ρ (u _)), Ex]
      using projection u v a Q hx hm
  rw [inversion hR h₁]
  linarith only [low, row, (abs_le.mp fold).1, (abs_le.mp move).1]

end Minlp.BooleanExact
