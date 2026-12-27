module

public import Minlp.AnchorBitWorkRun
public import Minlp.AnchorBitWorkReciprocal

@[expose] public section

/-!
# Costed separation and decomposition for anchor hulls

These results combine decision correctness with arithmetic schedules for
all tests, strict rejection certificates and the accepted single-anchor
decompositions. Coefficients are stored as a sum of signed terms. The
primitive model counts rational operations and comparisons and charges a
cubic polynomial in the working width. It does not analyze a machine
implementation of rational arithmetic.
-/

namespace Minlp.AnchorEnvelope.Sweep
open BorderedZ

variable {n W : ℕ} {a b m v t : ℚ} {q w : Fin n → ℚ}

/-- The input bound follows directly from a binary bound on the numerator
magnitude and the denominator of each stored rational. -/
theorem input_width {S : Set ℚ}
    (h : ∀ x ∈ S, |x.num| ≤ 2^W ∧ x.den ≤ 2^W) : Bound S W := by
  intro x hx
  refine ⟨x.num,x.den,by exact_mod_cast x.den_ne_zero,(h x hx).1,?_,?_⟩
  · rw [abs_of_nonneg (Int.natCast_nonneg _)]
    exact_mod_cast (h x hx).2
  simp [Rat.num_div_den]

/-- Factored polynomials in the number of leaves and the input width. -/
def jointBits (n W : ℕ) :=
  64*(n*(n+2)+41*n+57)*(grow (grow (scanWidth n W))+2)^3

def singleBits (n W : ℕ) :=
  64*(n*(n+2)+14*n+9+2*(n+1)+2+fillSlots n)*(grow (singleWidth n W)+2)^3

/-- All arithmetic for joint membership and a strict rational affine cut
on rejection. The test omits the redundant square interval. -/
theorem joint_bit_work (ha : 0 < a) (hab : a < b)
    (hs : Bound (data a b m v t q w) W) :
    let G := DoubleAnchor.graph n a b
    let z := jointCandidate m v t q w
    let S := data a b m v t q w
    let yes := jointAccept a b m v t q w
    (yes ↔ z ∈ convexHull ℝ G) ∧
      ∃ R, Budget S R (grow (grow (scanWidth n W)))
        (64*(n*Nat.clog 2 (n+2)+41*n+57)) (jointBits n W) ∧
        jointStore S a b m v t q w ⊆ R ∧
        (¬yes → JointReject R G z ∧ DoubleAnchor.Separated (convexHull ℝ G) z) := by
  intro G z S yes
  obtain ⟨R,em,all,h⟩ := joint_schedule hs (Loaded.data _ _ _ _ _ _ _) ha hab
  have le : W ≤ grow (grow (scanWidth n W)) :=
    (grow_le _).trans ((scanWidth_le _ _).trans ((grow_le _).trans (grow_le _)))
  have count : jointSlots n ≤ n*(n+2)+41*n+57 :=
    Nat.add_le_add_right (Nat.add_le_add_right (Nat.mul_le_mul_left _ (log_bound n)) _) _
  exact ⟨joint_correct ha hab m v t q w,R,em.budget (hs.mono le) count,all,
    fun fail => ⟨h fail,(h fail).certificate⟩⟩

private theorem single_count (n : ℕ) :
    singleSlots n ≤ n*(n+2)+14*n+9+2*(n+1)+2+fillSlots n := by
  have e := Nat.mul_le_mul_left n (log_bound n)
  unfold singleSlots stackSlots
  omega

private theorem single_le (n W : ℕ) : W ≤ grow (singleWidth n W) :=
  (grow_le _).trans ((scanWidth_le _ _).trans
    ((grow_le _).trans ((fillWidth_le _ _).trans (grow_le _))))

/-- A positive decision outputs every rational coordinate and weight.
A negative decision outputs a strict rational affine separator. -/
theorem continuous_bit_work (ha : 0 < a) (hab : a < b)
    (hs : Bound (data a b m 0 t q w) W) :
    let G := graph n a b (fun x => 1/x)
    let z := candidate m t q w
    let S := data a b m 0 t q w
    let yes := accepts a b m t q w (fun x => 1/x)
    (yes ↔ z ∈ convexHull ℝ G) ∧
      ∃ R, Budget S R (grow (singleWidth n W)) (64*singleSlots n) (singleBits n W) ∧
        singleStore S a b m t q w (fun x => 1/x) ⊆ R ∧
        (yes → ∃ k ≤ n+3, Outputs R G k m t q w) ∧
        (¬yes → Reject R G z ∧ Reciprocal.Separated (convexHull ℝ G) z) := by
  intro G z S yes
  obtain ⟨R,em,all,out,h⟩ := continuous_schedule hs (Loaded.data _ _ _ _ _ _ _) ha hab
  exact ⟨(continuous_answer ha hab m t q w).1,R,
    em.budget (hs.mono (single_le _ _)) (single_count n),all,out,
    fun fail => ⟨h fail,(h fail).certificate⟩⟩

/-- The same polynomial applies to consecutive integers specified by their
two binary endpoints. No loop depends on their numerical distance. -/
theorem integer_bit_work {l r : ℤ} (ha : 0 < l) (hab : l < r)
    (hs : Bound (data l r m 0 t q w) W) :
    let G := integerGraph n l r (fun x => 1/x)
    let z := candidate m t q w
    let S := data l r m 0 t q w
    let yes := accepts l r m t q w rounded
    (yes ↔ z ∈ convexHull ℝ G) ∧
      ∃ R, Budget S R (grow (singleWidth n W)) (64*singleSlots n) (singleBits n W) ∧
        singleStore S l r m t q w rounded ⊆ R ∧
        (yes → ∃ k ≤ 2*n+4, Outputs R G k m t q w) ∧
        (¬yes → Reject R G z ∧ Reciprocal.Separated (convexHull ℝ G) z) := by
  intro G z S yes
  obtain ⟨R,em,all,out,h⟩ := integer_schedule hs (Loaded.data _ _ _ _ _ _ _) ha hab
  exact ⟨(integer_answer ha hab m t q w).1,R,
    em.budget (hs.mono (single_le _ _)) (single_count n),all,out,
    fun fail => ⟨h fail,(h fail).certificate⟩⟩

/-- A convenient size parameter is the number of leaves plus the maximum
input width. Both are bounded by the total binary length of the input. -/
private def Growth (f : ℕ → ℕ → ℕ) (d : ℕ) :=
  ∃ C : ℕ, ∀ n W, f n W ≤ C*(n+W+2)^d

namespace Growth
variable {f g : ℕ → ℕ → ℕ} {d e : ℕ}

private theorem constant (r d : ℕ) : Growth (fun _ _ => r) d :=
  ⟨r,fun n W => Nat.le_mul_of_pos_right _ (pow_pos (by omega : 0 < n+W+2) d)⟩

private theorem add (hf : Growth f d) (hg : Growth g d) :
    Growth (fun n W => f n W+g n W) d := by
  obtain ⟨a,ha⟩ := hf
  obtain ⟨b,hb⟩ := hg
  refine ⟨a+b,fun n W => ?_⟩
  rw [Nat.add_mul]
  exact Nat.add_le_add (ha n W) (hb n W)

private theorem times (r : ℕ) (hf : Growth f d) :
    Growth (fun n W => r*f n W) d := by
  obtain ⟨a,ha⟩ := hf
  exact ⟨r*a,fun n W => by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left _ (ha n W)⟩

private theorem mul (hf : Growth f d) (hg : Growth g e) :
    Growth (fun n W => f n W*g n W) (d+e) := by
  obtain ⟨a,ha⟩ := hf
  obtain ⟨b,hb⟩ := hg
  refine ⟨a*b,fun n W => ?_⟩
  rw [pow_add,Nat.mul_mul_mul_comm]
  exact Nat.mul_le_mul (ha n W) (hb n W)

private theorem cube (hf : Growth f d) :
    Growth (fun n W => (f n W)^3) (d*3) := by
  obtain ⟨a,ha⟩ := hf
  refine ⟨a^3,fun n W => ?_⟩
  rw [pow_mul,← mul_pow]
  exact Nat.pow_le_pow_left (ha n W) _

private theorem raise (hf : Growth f d) (h : d ≤ e) : Growth f e := by
  obtain ⟨a,ha⟩ := hf
  exact ⟨a,fun n W => (ha n W).trans (Nat.mul_le_mul_left _
    (Nat.pow_le_pow_right (by omega) h))⟩

private theorem leaves : Growth (fun n _ => n) 1 := ⟨1,fun n W => by simp; omega⟩
private theorem bits : Growth (fun _ W => W) 1 := ⟨1,fun n W => by simp; omega⟩

private theorem expand (hf : Growth f d) :
    Growth (fun n W => grow (f n W)) d :=
  (hf.add (constant 2 d)).times (2*63+1)

private theorem running (hf : Growth f d) (hg : Growth g 1) :
    Growth (fun n W => accum (f n W) (g n W)) (1+d) :=
  (hg.add (constant 1 1)).mul (hf.expand.add (constant 1 d))

private theorem scan : Growth scanWidth 2 :=
  (bits.expand.expand.running (leaves.add (constant 1 1))).expand

private theorem size : Growth (fun n _ => 2*n+4) 1 :=
  (leaves.times 2).add (constant 4 1)

private theorem single : Growth singleWidth 4 :=
  (((scan.expand.expand.expand.running size).expand.running size).expand)

private theorem fill : Growth (fun n _ => fillSlots n) 2 := by
  have k := size
  have r := (k.times 4).add (constant 2 1)
  have cost := ((((k.mul k).add (k.mul r)).add
    (leaves.mul (k.mul (constant 4 0)))).add (leaves.mul r)).add
      (k.mul ((constant 3 1).add (leaves.mul (constant 2 0))))
  exact ((k.times 4).raise (by decide : 1 ≤ 2)).add cost

private theorem joint_bits : Growth jointBits 8 := by
  have work := ((leaves.mul (leaves.add (constant 2 1))).add
    ((leaves.times 41).raise (by decide : 1 ≤ 2))).add (constant 57 2)
  exact (work.times 64).mul ((scan.expand.expand.add (constant 2 2)).cube)

private theorem single_bits : Growth singleBits 14 := by
  have baseWork := ((leaves.mul (leaves.add (constant 2 1))).add
    ((leaves.times 14).raise (by decide : 1 ≤ 2))).add (constant 9 2)
  have work := ((baseWork.add (((leaves.add (constant 1 1)).times 2).raise
    (by decide : 1 ≤ 2))).add (constant 2 2)).add fill
  have price := (work.times 64).mul ((single.expand.add (constant 2 4)).cube)
  unfold singleBits
  exact price

end Growth

/-- Uniform polynomial bounds in the charged model. The exponents are
conservative and need no bound on the numerical length of the interval. -/
theorem polynomial_charges :
    (∃ C : ℕ, ∀ n W, jointBits n W ≤ C*(n+W+2)^8) ∧
    (∃ D : ℕ, ∀ n W, singleBits n W ≤ D*(n+W+2)^14) :=
  ⟨Growth.joint_bits,Growth.single_bits⟩

/-- A uniform multiple of the requested comparison bound, including n = 0. -/
theorem joint_operations (n : ℕ) :
    64*jointSlots n ≤ 3712*((n+1)*Nat.clog 2 (n+2)) := by
  have e : 1 ≤ Nat.clog 2 (n+2) := by
    by_contra! bad
    have h := Nat.le_pow_clog (by decide : 1 < 2) (n+2)
    rw [show Nat.clog 2 (n+2) = 0 by omega,pow_zero] at h
    omega
  have h : n ≤ n*Nat.clog 2 (n+2) := Nat.le_mul_of_pos_right _ e
  unfold jointSlots
  rw [Nat.succ_mul n (Nat.clog 2 (n+2))]
  omega

end Minlp.AnchorEnvelope.Sweep
