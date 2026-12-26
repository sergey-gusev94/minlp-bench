module

public import Minlp.Walsh
public import Minlp.BooleanDP
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Nat.ModEq
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Boolean parity quotients and strict spin reductions

The quotient and spin propositions in `report/topics/boolean-exact/method.tex`.
The quotient works for any positive stride `g`, including one and two.
A quotient bit is the difference along an edge of a residue chain. Its
coefficient in a parity term is the parity of the part of that chain
weakly to its left. This gives the span bound without ordering pairs.
-/

namespace Minlp.ParityQuotient

open Finset Reflection Multiplicative

abbrev Cube (n : ℕ) := Fin n → ZMod 2

variable {q g : ℕ}

/-- The original dimension is `q + g`. -/
def diff (g : ℕ) (x : Cube (q + g)) (j : Fin q) : ZMod 2 :=
  x ⟨j.val, by omega⟩ - x ⟨j.val + g, by omega⟩

def residue (r : Fin g) (i : Fin (q + g)) : ZMod 2 :=
  if i.val % g = r.val then 1 else 0

def chainPrefix (g : ℕ) (j : Fin q) (i : Fin (q + g)) : ZMod 2 :=
  if i.val ≤ j.val ∧ i.val % g = j.val % g then 1 else 0

private theorem spacing {i j : ℕ} (e : i % g = j % g) (h : i < j) :
    i + g ≤ j := by
  have dvd := (Nat.modEq_iff_dvd' h.le).mp (show i ≡ j [MOD g] from e)
  have := Nat.le_of_dvd (by omega : 0 < j - i) dvd
  omega

private theorem jump (hg : 0 < g) (i j : Fin q) :
    diff g (chainPrefix g j) i = if i = j then 1 else 0 := by
  simp only [diff, chainPrefix, Nat.add_mod_right]
  by_cases h : i = j
  · subst j
    simp [show ¬i.val + g ≤ i.val by omega]
  rw [ite_eq_right h]
  have iff : (i.val ≤ j.val ∧ i.val % g = j.val % g) ↔
      (i.val + g ≤ j.val ∧ i.val % g = j.val % g) :=
    ⟨fun ⟨le, e⟩ => ⟨spacing e (lt_of_le_of_ne le (fun eq => h (Fin.ext eq))), e⟩,
      fun ⟨le, e⟩ => ⟨by omega, e⟩⟩
  simp only [iff, sub_self]

/-- The last `g` bits of this extension are all zero. -/
def lift (g : ℕ) (y : Cube q) (i : Fin (q + g)) : ZMod 2 :=
  ∑ j, y j * chainPrefix g j i

theorem zero_anchors (g : ℕ) (y : Cube q) (i : Fin (q + g)) (hi : q ≤ i.val) :
    lift g y i = 0 := by
  refine sum_eq_zero fun j _ => ?_
  simp [chainPrefix, show ¬i.val ≤ j.val by omega]

theorem project_lift (hg : 0 < g) (y : Cube q) : diff g (lift g y) = y := by
  funext i
  rw [diff, lift, lift, ← sum_sub_distrib]
  simp_rw [← mul_sub]
  change (∑ j, y j * diff g (chainPrefix g j) i) = _
  simp [jump hg]

/-- Anchor parameters are indexed by residue, which permutes the final
`g` coordinates. Each parameter adds the same bit along its entire chain. -/
def extend (hg : 0 < g) (p : Cube q × Cube g) (i : Fin (q + g)) : ZMod 2 :=
  lift g p.1 i + p.2 ⟨i.val % g, Nat.mod_lt _ hg⟩

theorem project_extend (hg : 0 < g) (p : Cube q × Cube g) :
    diff g (extend hg p) = p.1 := by
  rw [← project_lift hg p.1]
  funext i
  simp [diff, extend, Nat.add_mod_right]

theorem extensions (hg : 0 < g) : Function.Bijective (extend (q := q) hg) := by
  rw [Fintype.bijective_iff_injective_and_card]
  refine ⟨?_, by simp [Cube, pow_add]⟩
  rintro ⟨y, z⟩ ⟨v, w⟩ e
  have h := congrArg (diff (q := q) g) e
  rw [project_extend, project_extend] at h
  change y = v at h
  subst v
  congr 1
  funext i
  have := congrFun e ⟨i.val, by omega⟩
  simpa [extend, Nat.mod_eq_of_lt i.isLt] using this

/-- Every quotient assignment has exactly `2^g` original assignments. -/
theorem fiber_size (hg : 0 < g) (y : Cube q) :
    Fintype.card {x : Cube (q + g) // diff g x = y} = 2 ^ g := by
  let f : Cube g → {x : Cube (q + g) // diff g x = y} :=
    fun z => ⟨extend hg (y,z), project_extend _ _⟩
  have bij : Function.Bijective f := by
    constructor
    · intro z w e
      exact congrArg Prod.snd ((extensions hg).1 (congrArg Subtype.val e))
    · rintro ⟨x, hx⟩
      obtain ⟨⟨v,z⟩,e⟩ := (extensions hg).2 x
      have h := (project_extend hg (v,z)).symm.trans ((congrArg (diff g) e).trans hx)
      change v = y at h
      subst v
      exact ⟨z, Subtype.ext e⟩
  rw [← Fintype.card_of_bijective bij]
  simp [Cube, ZMod.card]

def Balanced (g : ℕ) (S : Finset (Fin (q + g))) : Prop :=
  ∀ r : Fin g, Even (S.filter fun i => i.val % g = r.val).card

theorem balanced_iff (g : ℕ) (S : Finset (Fin (q + g))) :
    Balanced g S ↔ ∀ r : Fin g, ∑ i ∈ S, residue r i = 0 := by
  unfold Balanced
  refine forall_congr' fun r => ?_
  rw [← ZMod.natCast_eq_zero_iff_even]
  simp only [residue, ← sum_filter, sum_const, nsmul_eq_mul, mul_one]

/-- The surviving Walsh supports pass exactly the residue complement tests. -/
theorem gauges (d : ℕ) (c : Finset (Fin (q + g)) →₀ ℤ) (deg : ∀ M ∈ c.support, M.card ≤ d) :
    (∀ r : Fin g, residue r ∈ reflections c) ↔
    ∀ S, coefficient d c S ≠ 0 → Balanced g S := by
  simp_rw [full_group d c deg, balanced_iff]
  exact ⟨fun h S nz r => h r S nz, fun h r S nz => h S nz r⟩

/-- Full complementation is a symmetry precisely when every surviving
support has even size. -/
theorem complement {n : ℕ} (d : ℕ) (c : Finset (Fin n) →₀ ℤ)
    (deg : ∀ M ∈ c.support, M.card ≤ d) :
    (fun _ => 1) ∈ reflections c ↔
      ∀ S, coefficient d c S ≠ 0 → Even S.card := by
  rw [full_group d c deg]
  simp only [sum_const, nsmul_eq_mul, mul_one, ZMod.natCast_eq_zero_iff_even]

/-- With a single chain the residue test is full complementation. -/
theorem one_gauge (c : Finset (Fin (q + 1)) →₀ ℤ) :
    (∀ r : Fin 1, residue r ∈ reflections c) ↔ (fun _ => 1) ∈ reflections c := by
  have eq (r : Fin 1) : residue (q := q) r = fun _ => 1 := by
    funext i
    simp [residue]
    omega
  simp [eq]

/-- Under full complementation it suffices to test the even positions.
Complementing the odd positions is the difference of the two symmetries. -/
theorem two_gauges (d : ℕ) (c : Finset (Fin (q + 2)) →₀ ℤ)
    (deg : ∀ M ∈ c.support, M.card ≤ d) (all : (fun _ => 1) ∈ reflections c) :
    (∀ r : Fin 2, residue r ∈ reflections c) ↔
    ∀ S, coefficient d c S ≠ 0 → Even (S.filter fun i => i.val % 2 = 0).card := by
  have even : residue (0 : Fin 2) ∈ reflections c ↔
      ∀ S, coefficient d c S ≠ 0 → Even (S.filter fun i => i.val % 2 = 0).card := by
    rw [full_group d c deg]
    simp only [residue, Fin.val_zero, ← sum_filter, sum_const, nsmul_eq_mul, mul_one,
      ZMod.natCast_eq_zero_iff_even]
  rw [← even]
  refine ⟨fun h => h 0, fun h r => ?_⟩
  rcases (show ∀ r : Fin 2, r = 0 ∨ r = 1 by decide) r with rfl | rfl
  · exact h
  have eq : residue (q := q) (1 : Fin 2) = (fun _ => 1) - residue (0 : Fin 2) := by
    funext i
    rcases (show i.val % 2 = 0 ∨ i.val % 2 = 1 by omega) with e | e <;> simp [residue, e]
  rw [eq]
  exact (reflections c).sub_mem all h

/-- Keep a difference position when its chain prefix has odd parity. -/
def imageTerm (g : ℕ) (S : Finset (Fin (q + g))) : Finset (Fin q) :=
  univ.filter fun j => ∑ i ∈ S, chainPrefix g j i ≠ 0

private theorem residue_sum (hg : 0 < g) (z : Cube g) {S : Finset (Fin (q + g))}
    (hs : Balanced g S) : ∑ i ∈ S, z ⟨i.val % g, Nat.mod_lt _ hg⟩ = 0 := by
  have eq (i : Fin (q + g)) : z ⟨i.val % g, Nat.mod_lt _ hg⟩ =
      ∑ r : Fin g, z r * residue r i := by
    rw [sum_eq_single (⟨i.val % g, Nat.mod_lt _ hg⟩ : Fin g)]
    · simp [residue]
    · intro r _ h
      simp [residue, show i.val % g ≠ r.val from fun e => h (Fin.ext e.symm)]
    · simp
  simp_rw [eq]
  rw [sum_comm]
  exact sum_eq_zero fun r _ => by rw [← mul_sum, (balanced_iff g S).mp hs r, mul_zero]

theorem parity (hg : 0 < g) {S : Finset (Fin (q + g))} (hs : Balanced g S)
    (x : Cube (q + g)) : ∑ i ∈ S, x i = ∑ j ∈ imageTerm g S, diff g x j := by
  obtain ⟨⟨y,z⟩,rfl⟩ := (extensions hg).2 x
  rw [project_extend]
  simp only [extend, sum_add_distrib, residue_sum hg z hs, add_zero, lift]
  rw [sum_comm, imageTerm, sum_filter]
  refine sum_congr rfl fun j _ => ?_
  rw [← mul_sum]
  have binary : ∀ u : ZMod 2, u = 0 ∨ u = 1 := by decide
  rcases binary (∑ i ∈ S, chainPrefix g j i) with h | h <;> simp [h]

/-- Inclusive span at most `W`. The empty key fits even a zero window. -/
def Fits {n : ℕ} (S : Finset (Fin n)) (W : ℕ) : Prop :=
  ∀ i ∈ S, ∀ j ∈ S, j.val + 1 ≤ i.val + W

/-- A retained difference position has an original endpoint to its left
and another at least one stride to its right. -/
theorem endpoints (hg : 0 < g) {S : Finset (Fin (q + g))} (hs : Balanced g S)
    {j : Fin q} (hj : j ∈ imageTerm g S) :
    (∃ i ∈ S, i.val ≤ j.val) ∧ (∃ k ∈ S, j.val + g ≤ k.val) := by
  have ne := (mem_filter.mp hj).2
  constructor
  · by_contra! h
    exact ne (sum_eq_zero fun i hi => by simp [chainPrefix, not_le.mpr (h i hi)])
  · by_contra! h
    apply ne
    rw [← (balanced_iff g S).mp hs ⟨j.val % g, Nat.mod_lt _ hg⟩]
    refine sum_congr rfl fun i hi => ?_
    by_cases e : i.val % g = j.val % g
    · have le : i.val ≤ j.val := le_of_not_gt fun lt => (not_le.mpr (h i hi)) (spacing e.symm lt)
      simp [chainPrefix, residue, e, le]
    · simp [chainPrefix, residue, e]

theorem span (hg : 0 < g) {S : Finset (Fin (q + g))} (hs : Balanced g S)
    {W : ℕ} (hw : Fits S W) : Fits (imageTerm g S) (W - g) := by
  intro j hj k hk
  obtain ⟨u, hu, le⟩ := (endpoints hg hs hj).1
  obtain ⟨v, hv, ge⟩ := (endpoints hg hs hk).2
  have := hw u hu v hv
  omega

/-- Integer value of an XOR bit. -/
def xorBit (b : ZMod 2) : ℤ := if b = 0 then 0 else 1

private theorem character {n : ℕ} (S : Finset (Fin n)) (x : Cube n) :
    walsh S (ofAdd x) = 1 - 2 * xorBit (∑ i ∈ S, x i) := by
  have eq : ∏ i ∈ S, sign (x i) = sign (∑ i ∈ S, x i) := by
    induction S using Finset.induction_on with
    | empty => simp [sign]
    | @insert i s hi ih => rw [prod_insert hi, sum_insert hi, ih, sign_add]
  change (∏ i ∈ S, sign (x i)) = _
  rw [eq]
  exact (show ∀ b : ZMod 2, sign b = 1 - 2 * xorBit b by decide) _

/-- Exact Walsh-to-XOR conversion on a window. -/
theorem window {n : ℕ} (a : Finset (Fin n) → ℤ) (x : Cube n) :
    (∑ S, a S) - (∑ S, a S * walsh S (ofAdd x)) =
      2 * ∑ S, a S * xorBit (∑ i ∈ S, x i) := by
  rw [← sum_sub_distrib, mul_sum]
  refine sum_congr rfl fun S _ => ?_
  rw [character]
  ring

variable (d : ℕ) (c : Finset (Fin (q + g)) →₀ ℤ)

/-- A signed parity polynomial on just the quotient positions. -/
def reducedCost (g : ℕ) (d : ℕ) (c : Finset (Fin (q + g)) →₀ ℤ) (y : Cube q) : ℤ :=
  (∑ S, coefficient d c S) +
    ∑ S, (-2 * coefficient d c S) * xorBit (∑ j ∈ imageTerm g S, y j)

theorem constant_term (deg : ∀ M ∈ c.support, M.card ≤ d) :
    (∑ S, coefficient d c S) = 2 ^ d * c ∅ := by
  have h := expansion d c deg 0
  have h0 : value c 0 = c ∅ := by
    unfold value
    rw [sum_eq_single ∅]
    · simp
    · intro M _ ne
      obtain ⟨i,hi⟩ := nonempty_iff_ne_empty.mpr ne
      rw [ite_eq_right (fun ha => ha i hi rfl)]
    · intro h
      simp [Finsupp.notMem_support_iff.mp h]
  simpa [h0, walsh, sign] using h

theorem reduce (hg : 0 < g) (deg : ∀ M ∈ c.support, M.card ≤ d)
    (inv : ∀ r : Fin g, residue r ∈ reflections c) (x : Cube (q + g)) :
    2 ^ d * value c x = reducedCost g d c (diff g x) := by
  rw [← expansion d c deg, reducedCost, ← sum_add_distrib]
  refine sum_congr rfl fun S _ => ?_
  by_cases h : coefficient d c S = 0
  · simp [h]
  rw [character, parity hg ((gauges d c deg).mp inv S h)]
  ring

/-- All extensions of each quotient point have the same value. Every
quotient optimizer lifts to a cube optimizer with zero anchors. -/
theorem minimum (hg : 0 < g) (deg : ∀ M ∈ c.support, M.card ≤ d)
    (inv : ∀ r : Fin g, residue r ∈ reflections c) (y : Cube q) :
    (∀ z, reducedCost g d c y ≤ reducedCost g d c z) ↔
      ∀ x, value c (lift g y) ≤ value c x := by
  have eq (z : Cube q) : 2 ^ d * value c (lift g z) = reducedCost g d c z := by
    rw [reduce d c hg deg inv, project_lift hg]
  have pos : (0 : ℤ) < 2 ^ d := pow_pos (by decide) _
  constructor
  · intro best x
    apply le_of_mul_le_mul_left _ pos
    rw [eq, reduce d c hg deg inv]
    exact best _
  · intro best z
    rw [← eq, ← eq]
    exact mul_le_mul_of_nonneg_left (best _) pos.le

end Minlp.ParityQuotient

namespace Minlp.SpinReduction

open Finset BooleanDP

variable {V : Type*}

/-- An unordered pair may be recorded in either orientation or split
between the two. Repeated variables have already been folded into the
linear costs. -/
structure Model (V : Type*) where
  c : ℤ
  a : V → ℤ
  q : V → V → ℤ
  diagonal : ∀ i, q i i = 0

namespace Model

variable (m : Model V)

def coupling (i j : V) : ℤ := m.q i j + m.q j i

variable [Fintype V]

def field (i : V) : ℤ := 2 * m.a i + ∑ j, m.coupling i j

def objective (x : Bits V) : ℤ :=
  m.c + (∑ i, m.a i * (x i).toInt) + ∑ i, ∑ j, m.q i j * (x i).toInt * (x j).toInt

def constant : ℤ := 4 * m.c + 2 * (∑ i, m.a i) + ∑ i, ∑ j, m.q i j

def energy (s : Finset V) (x : Bits V) : ℤ :=
  (∑ i ∈ s, m.field i * spin (x i)) +
    ∑ i ∈ s, ∑ j ∈ s, m.q i j * spin (x i) * spin (x j)

theorem expansion (x : Bits V) :
    4 * m.objective x = m.constant + m.energy univ x := by
  have lin (i : V) : 4 * (m.a i * (x i).toInt) =
      2 * m.a i + 2 * m.a i * spin (x i) := by
    cases h : x i <;> simp [spin]
    ring
  have pair (i j : V) : 4 * (m.q i j * (x i).toInt * (x j).toInt) =
      m.q i j + m.q i j * spin (x i) + m.q i j * spin (x j) +
        m.q i j * spin (x i) * spin (x j) := by
    cases h : x i <;> cases e : x j <;> simp [spin]
    ring
  have rev : (∑ i, ∑ j, m.q j i * spin (x i)) = ∑ i, ∑ j, m.q i j * spin (x j) :=
    sum_comm
  simp only [objective, constant, energy, field, coupling, mul_add, mul_sum, lin, pair,
    add_mul, sum_mul, sum_add_distrib, rev]
  ring

variable [DecidableEq V]

def localField (i : V) (x : Bits V) : ℤ :=
  m.field i + ∑ j ∈ univ.erase i, m.coupling i j * spin (x j)

/-- Isolate all the terms affected by a single flip. -/
theorem isolate (x : Bits V) (i : V) :
    m.energy univ x = m.energy (univ.erase i) x + spin (x i) * m.localField i x := by
  let term (u v : V) := m.q u v * spin (x u) * spin (x v)
  let s := univ.erase i
  have row (u : V) : (∑ v, term u v) = (∑ v ∈ s, term u v) + term u i :=
    (sum_erase_add _ _ (mem_univ i)).symm
  have col : (∑ u, ∑ v, term u v) =
      (∑ u ∈ s, ∑ v ∈ s, term u v) + ∑ u ∈ s, (term u i + term i u) := by
    rw [← sum_erase_add _ _ (mem_univ i)]
    change (∑ u ∈ s, ∑ v, term u v) + (∑ v, term i v) = _
    have z : term i i = 0 := by simp [term, m.diagonal]
    simp only [row, sum_add_distrib, z]
    ring
  have both : (∑ u ∈ s, (term u i + term i u)) =
      spin (x i) * (∑ u ∈ s, m.coupling i u * spin (x u)) := by
    rw [mul_sum]
    refine sum_congr rfl fun u _ => ?_
    unfold term coupling
    ring
  rw [both] at col
  unfold term s at col
  rw [energy, energy, col, ← sum_erase_add _ (fun u => m.field u * spin (x u)) (mem_univ i),
    localField]
  ring

/-- A cube minimizer cannot improve by flipping bit `i`. -/
theorem stable {x : Bits V} (opt : ∀ y, m.objective x ≤ m.objective y) (i : V) :
    spin (x i) * m.localField i x ≤ 0 := by
  let y := Function.update x i (!(x i))
  have agree (j : V) (h : j ∈ univ.erase i) : y j = x j :=
    Function.update_of_ne (mem_erase.mp h).1 _ _
  have ef : m.energy (univ.erase i) y = m.energy (univ.erase i) x := by
    unfold energy
    congr 1
    · exact sum_congr rfl fun u hu => by rw [agree u hu]
    · exact sum_congr rfl fun u hu => sum_congr rfl fun v hv => by rw [agree u hu, agree v hv]
  have lf : m.localField i y = m.localField i x := by
    unfold localField
    congr 1
    exact sum_congr rfl fun u hu => by rw [agree u hu]
  have op : spin (y i) = -spin (x i) := by
    unfold y
    rw [Function.update_self]
    cases x i <;> decide
  have h := mul_le_mul_of_nonneg_left (opt y) (by decide : (0 : ℤ) ≤ 4)
  rw [expansion, expansion, m.isolate x i, m.isolate y i, ef, lf, op, neg_mul] at h
  omega

private theorem dominate (u v : Bool) (c t : ℤ) (strong : |t| < |c|)
    (h : spin u * (c * spin v + t) ≤ 0) :
    spin u = -c.sign * spin v := by
  have bounds := abs_lt.mp strong
  rcases lt_trichotomy c 0 with hc | hc | hc
  · rw [Int.sign_eq_neg_one_of_neg hc]
    rw [abs_of_neg hc] at bounds
    cases u <;> cases v <;> simp [spin] at h ⊢ <;> omega
  · subst c
    simp at bounds
    omega
  · rw [Int.sign_eq_one_of_pos hc]
    rw [abs_of_pos hc] at bounds
    cases u <;> cases v <;> simp [spin] at h ⊢ <;> omega

omit [DecidableEq V] [Fintype V] in
private theorem bound (s : Finset V) (i : V) (x : Bits V) :
    |∑ j ∈ s, m.coupling i j * spin (x j)| ≤ ∑ j ∈ s, |m.coupling i j| := by
  apply (abs_sum_le_sum_abs _ _).trans_eq
  refine sum_congr rfl fun j _ => ?_
  cases x j <;> simp [spin]

/-- A strictly dominant field fixes the bit in every minimizer. -/
theorem fix_field {x : Bits V} (opt : ∀ y, m.objective x ≤ m.objective y) (i : V)
    (strong : (∑ j ∈ univ.erase i, |m.coupling i j|) < |m.field i|) :
    spin (x i) = -(m.field i).sign := by
  have h := m.stable opt i
  unfold localField at h
  simpa [spin] using dominate (x i) true (m.field i) _
    (lt_of_le_of_lt (m.bound _ i x) strong) (by simpa [spin] using h)

/-- A strictly dominant edge fixes equality or complementation of its endpoints. -/
theorem fix_edge {x : Bits V} (opt : ∀ y, m.objective x ≤ m.objective y) (i j : V) (ne : j ≠ i)
    (strong : |m.field i| + (∑ k ∈ (univ.erase i).erase j, |m.coupling i k|) <
      |m.coupling i j|) :
    spin (x i) = -(m.coupling i j).sign * spin (x j) := by
  have h := m.stable opt i
  have hj : j ∈ univ.erase i := mem_erase.mpr ⟨ne, mem_univ _⟩
  rw [localField, ← sum_erase_add _ _ hj, ← add_assoc, add_comm _ (m.coupling i j * _)] at h
  refine dominate _ _ _ _ ?_ h
  apply lt_of_le_of_lt _ strong
  exact (abs_add_le _ _).trans (add_le_add_right (m.bound _ i x) _)

end Model
end Minlp.SpinReduction
