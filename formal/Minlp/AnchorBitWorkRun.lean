module

public import Minlp.AnchorBitWork

@[expose] public section

/-!
# Primitive arithmetic operations and charges

Expanding a schedule produces a sequence of primitive operations with an
exact count. Every input and result of a primitive has bounded numerator and
denominator. The model charges a cubic polynomial in the common word width
for each operation, including division, floor, ceiling and sign tests.
-/

namespace Minlp.AnchorEnvelope.Sweep
open BorderedZ

variable {S T U : Set ℚ} {H W k l : ℕ} {x y : ℚ}

/-- A sign test leaves the rational unchanged and makes its sign available. -/
inductive Primitive : Set ℚ → ℚ → Prop
  | sign (x : ℚ) : Primitive {x} x
  | neg (x : ℚ) : Primitive {x} (-x)
  | floor (x : ℚ) : Primitive {x} (⌊x⌋:ℚ)
  | ceil (x : ℚ) : Primitive {x} (⌈x⌉:ℚ)
  | add (x y : ℚ) : Primitive {x,y} (x+y)
  | sub (x y : ℚ) : Primitive {x,y} (x-y)
  | mul (x y : ℚ) : Primitive {x,y} (x*y)
  | div (x y : ℚ) : Primitive {x,y} (x/y)

/-- A run bills every primitive once. Moving values, using constants and
discarding registers incur no rational operations. -/
inductive Runs (H : ℕ) : Set ℚ → ℕ → Set ℚ → Prop
  | read {S T : Set ℚ} (h : T ⊆ S) : Runs H S 0 T
  | literal {S : Set ℚ} {x : ℚ} (e : x = 0 ∨ x = 1 ∨ x = 2)
      (h : Small H x) : Runs H S 0 {x}
  | step {S : Set ℚ} {x : ℚ} (h : Primitive S x) (hs : Bound S H) (hx : Small H x) :
      Runs H S 1 {x}
  | seq {S T U : Set ℚ} {k l : ℕ} (a : Runs H S k T) (b : Runs H T l U) :
      Runs H S (k+l) U
  | keep {S T U : Set ℚ} {k l : ℕ} (a : Runs H S k T) (b : Runs H S l U) :
      Runs H S (k+l) (T ∪ U)
  | restrict {S T S' T' : Set ℚ} {k : ℕ} (a : Runs H S k T)
      (m : S ⊆ S') (n : T' ⊆ T) : Runs H S' k T'

theorem Runs.bound (r : Runs H S k T) (hs : Bound S H) : Bound T H := by
  induction r with
  | read h => exact fun x hx => hs x (h hx)
  | literal _ h | step _ _ h => simpa [Bound] using h
  | seq _ _ i j => exact j (i hs)
  | keep _ _ i j => exact (i hs).union (j hs)
  | restrict _ e f i => exact fun x hx => i (fun y hy => hs y (e hy)) x (f hx)

private theorem single (h : Small H x) : Bound {x} H := by simpa [Bound] using h

private theorem one_op {z : ℚ} (op : Primitive {x} z) (a : Runs H S k {x})
    (h : Small H x) (hz : Small H z) : Runs H S (k+1) {z} :=
  a.seq (.step op (single h) hz)

private theorem two_ops {z : ℚ} (op : Primitive {x,y} z) (a : Runs H S k {x})
    (b : Runs H S l {y}) (hx : Small H x) (hy : Small H y) (hz : Small H z) :
    Runs H S (k+l+1) {z} := by
  have both := a.keep b
  have hb := (single hx).union (single hy)
  rw [Set.singleton_union] at both hb
  exact both.seq (.step op hb hz)

private theorem prior {i j : ℕ} (le : i ≤ j) (h : width W j ≤ H) : width W i ≤ H :=
  (Nat.mul_le_mul_right _ (by omega : 2*i+1 ≤ 2*j+1)).trans h

theorem Code.run (e : Code S x k) (hs : Bound S W) (h : width W k ≤ H) :
    Runs H S k {x} := by
  induction e with
  | read e => exact .read (Set.singleton_subset_iff.mpr e)
  | zero => exact .literal (Or.inl rfl) (Small.zero _)
  | one => exact .literal (Or.inr (Or.inl rfl)) (Small.one _)
  | two => exact .literal (Or.inr (Or.inr rfl)) ((Code.two.size hs).mono h)
  | neg e ih =>
    have g := prior (Nat.le_succ _) h
    exact one_op (.neg _) (ih g) ((e.size hs).mono g) ((e.neg.size hs).mono h)
  | floor e ih =>
    have g := prior (Nat.le_succ _) h
    exact one_op (.floor _) (ih g) ((e.size hs).mono g) ((e.floor.size hs).mono h)
  | ceil e ih =>
    have g := prior (Nat.le_succ _) h
    exact one_op (.ceil _) (ih g) ((e.size hs).mono g) ((e.ceil.size hs).mono h)
  | add a b i j =>
    exact two_ops (.add _ _) (i (prior (by omega) h)) (j (prior (by omega) h))
      ((a.size hs).mono (prior (by omega) h)) ((b.size hs).mono (prior (by omega) h))
      (((a.add b).size hs).mono h)
  | sub a b i j =>
    exact two_ops (.sub _ _) (i (prior (by omega) h)) (j (prior (by omega) h))
      ((a.size hs).mono (prior (by omega) h)) ((b.size hs).mono (prior (by omega) h))
      (((a.sub b).size hs).mono h)
  | mul a b i j =>
    exact two_ops (.mul _ _) (i (prior (by omega) h)) (j (prior (by omega) h))
      ((a.size hs).mono (prior (by omega) h)) ((b.size hs).mono (prior (by omega) h))
      (((a.mul b).size hs).mono h)
  | div a b i j =>
    exact two_ops (.div _ _) (i (prior (by omega) h)) (j (prior (by omega) h))
      ((a.size hs).mono (prior (by omega) h)) ((b.size hs).mono (prior (by omega) h))
      (((a.div b).size hs).mono h)

/-- Count both the arithmetic inside each expression and the final test. -/
theorem Emits.run (e : Emits S W k T) (h : grow W ≤ H) :
    ∃ j ≤ 64*k, Runs H S j T := by
  induction e with
  | read e => exact ⟨0,le_rfl,.read e⟩
  | eval hs e =>
    obtain ⟨k,c,le⟩ := e
    have hw := prior le h
    have h' := (c.size hs).mono hw
    exact ⟨k+1,by omega,one_op (.sign _) (c.run hs hw) h' h'⟩
  | seq _ _ i j =>
    obtain ⟨r,hr,a⟩ := i h
    obtain ⟨s,hs,b⟩ := j h
    exact ⟨_,by omega,a.seq b⟩
  | keep _ _ i j =>
    obtain ⟨r,hr,a⟩ := i h
    obtain ⟨s,hs,b⟩ := j h
    exact ⟨_,by omega,a.keep b⟩
  | weaken _ m n l k i =>
    obtain ⟨r,hr,a⟩ := i ((grow_mono l).trans h)
    exact ⟨r,by omega,a.restrict m n⟩

/-- H bounds the exponent of the magnitudes. Two more bits allow for the
sign and the value of magnitude exactly 2^H. -/
def bitCost (H j : ℕ) := j*(H+2)^3

def Budget (S T : Set ℚ) (H ops bits : ℕ) : Prop :=
  Bound T H ∧ ∃ j ≤ ops, Runs H S j T ∧ bitCost H j ≤ bits

theorem Emits.budget {r : ℕ} (e : Emits S W k T)
    (hs : Bound S (grow W)) (upper : k ≤ r) :
    Budget S T (grow W) (64*k) (64*r*(grow W+2)^3) := by
  obtain ⟨j,hj,run⟩ := e.run le_rfl
  exact ⟨run.bound hs,j,hj,run,Nat.mul_le_mul_right _ (hj.trans (Nat.mul_le_mul_left _ upper))⟩

theorem log_bound (n : ℕ) : Nat.clog 2 (n+2) ≤ n+2 :=
  Nat.clog_le_of_le_pow (Nat.lt_pow_self (by decide : 1 < 2)).le

end Minlp.AnchorEnvelope.Sweep
