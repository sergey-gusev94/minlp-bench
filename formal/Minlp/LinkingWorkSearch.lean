module

public import Minlp.LinkingWorkInteger

@[expose] public section

/-!
# Composing the charges along the actual search

The two flat maps for each ordered basis keep duplicates. The last pass
compares each candidate with the winner of the remaining list, using
the two individual denominator signs and one bivariate sign. In the
integer case each output ratio is evaluated as a pair of integers.
-/

noncomputable section
namespace Minlp.LinkingOracle.Work

open Expr
open LinkingRoots (Degree)
open scoped Classical

variable {I J : Type*} [Fintype I] [Fintype J] {m : Model I J} {A : Charges}
    {r : ℝ → ℝ → ℚ} {b c e N : ℕ} {L : Bounds} {integer : Bool} {w v : Ticket J}

structure Encoded (m : Model I J) (b : ℕ) (L : Bounds) (w : Ticket J) : Prop where
  ok : Ready m b L w.form
  tag : Tag L.d L.W w.x
  regular : w.form.Q.poly.eval w.x ≠ 0

variable (h : Enough A r b L) (hs : m.DataSize b)

omit [Fintype I] in
theorem output_degree (hd : Degree L.d w.x) (hn : w.form.Q.poly.eval w.x ≠ 0) :
    m.values (Degree L.d) w.point := by
  refine ⟨hd,fun j => (w.form.Z j).rational.quotient w.form.Q.rational hd,fun j => ?_,?_⟩
  · have hp := (indet.times (w.form.Z j)).rational.quotient w.form.Q.rational hd
    simpa only [Ticket.point,Sheet.point,poly,Polynomial.eval_mul,Polynomial.eval_X,mul_div_assoc]
      using hp
  · rw [Ticket.point,← w.form.value_eq m hn]
    exact (w.form.objective m).rational.quotient w.form.Q.rational hd

include h hs in
theorem output_integer (g : Encoded m b L w) (hf : w.point ∈ m.original true) :
    m.values (Fits (outWidth b L.d L.W)) w.point := by
  have bit : Fits b w.x := hs.int_factor hf.1 hf.2.1
  have le : b ≤ L.W := (Nat.le_add_right _ _).trans (h.bits.trans h.le)
  have out {p : Expr} (hp : Good b L.d L.s p) :
      Fits (outWidth b L.d L.W) (p.poly.eval w.x / w.form.Q.poly.eval w.x) := by
    obtain ⟨z,hz⟩ := hf.2.1 rfl
    change (z : ℝ) = w.x at hz
    have hz' : |z| ≤ 2^b := by
      have : |(z : ℝ)| ≤ 2^b := hz.symm ▸ bit.magnitude
      exact_mod_cast this
    rw [← hz]
    exact fraction_fits hp.2.1 g.ok.den.2.1 ((h.raw hp).mono h.le)
      ((h.raw g.ok.den).mono h.le) hz' (by rw [hz];exact g.regular)
  refine ⟨bit.mono (by unfold outWidth;omega),fun j => out (g.ok.vars j).1,fun j => ?_,?_⟩
  · simpa only [Ticket.point,Sheet.point,poly,Polynomial.eval_mul,Polynomial.eval_X,mul_div_assoc]
      using out (g.ok.vars j).2
  · rw [Ticket.point,← w.form.value_eq m g.regular]
    exact out g.ok.obj

include h in
/-- Exact reduction of the comparison in 'winner' to the three signs
charged in 'compareWork'. -/
theorem comparison_iff (u : Encoded m b L w) (t : Encoded m b L v) :
    w.value m ≤ v.value m ↔
    let F := cross (w.form.objective m) w.form.Q (v.form.objective m) v.form.Q
    if 0 < w.form.Q.poly.eval w.x * v.form.Q.poly.eval v.x then evalPair L.d F w.x v.x ≤ 0
    else 0 ≤ evalPair L.d F w.x v.x :=
  compare_values u.ok.obj.2.1 u.ok.den.2.1 t.ok.obj.2.1 t.ok.den.2.1
    (h.raw u.ok.obj) (h.raw u.ok.den) (h.raw t.ok.obj) (h.raw t.ok.den) u.regular t.regular

def compareWork (m : Model I J) (A : Charges) (L : Bounds) (b : ℕ) (w v : Ticket J) :=
  let F := cross (w.form.objective m) w.form.Q (v.form.objective m) v.form.Q
  A.sign L.W w.form.Q.num w.x + A.sign L.W v.form.Q.num v.x +
    charge L.d (word b L.d L.W) + A.joint (word b L.d L.W) L.d F w.x v.x

include h in
theorem compare_le (u : Encoded m b L w) (t : Encoded m b L v) :
    compareWork m A L b w v ≤ L.U+L.U+L.U+L.U := by
  have uq := h.raw u.ok.den
  have tq := h.raw t.ok.den
  refine Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (h.sign u.ok.den.2.1 uq u.tag) (h.sign t.ok.den.2.1 tq t.tag)) h.step)
    (h.joint ?_ u.tag t.tag)
  intro i _ j _
  exact (cross_width (h.raw u.ok.obj) uq (h.raw t.ok.obj) tq i j).trans
    (pow_le_pow_right₀ (by decide) (by have := h.le;unfold word;omega))

def winnerWork (m : Model I J) (A : Charges) (L : Bounds) (b : ℕ) : List (Ticket J) → ℕ
  | [] => 0
  | w::ws => winnerWork m A L b ws + 1 +
    match winner m ws with
    | none => 0
    | some t => compareWork m A L b w t

include h in
theorem winner_le {ws : List (Ticket J)} (good : ∀ t ∈ ws, Encoded m b L t) :
    winnerWork m A L b ws ≤ ws.length*(1+(L.U+L.U+L.U+L.U)) := by
  induction ws with
  | nil => simp [winnerWork]
  | cons w ws ih =>
    have tail (t) (ht : t ∈ ws) := good t (List.mem_cons_of_mem _ ht)
    have prev := ih tail
    rw [winnerWork,List.length_cons,Nat.succ_mul]
    cases hw : winner m ws with
    | none => simp only;omega
    | some t =>
      have le := compare_le h (good w List.mem_cons_self) (tail t (winner_best m hw).1)
      simp only
      omega

/-- Each fraction uses a sum of at most d+1 terms. Recomputing every
power uses at most (d+1)^2 schoolbook steps per integer array. The same
charge covers copying a continuous output array without evaluation. -/
def writeWork (J : Type*) [Fintype J] (b : ℕ) (L : Bounds) :=
  (2*Fintype.card J+2)*charge L.d (word b L.d L.W)

variable [DecidableEq I]

/-- Inspect the determinant and every coefficient sign once, with a
direct scan of earlier signs for the first-nonzero test. -/
def selectWork (m : Model I J) (A : Charges) (L : Bounds) (σ : I ↪ J ⊕ I) (y : ℝ) :=
  signWork A L (first m σ) y + ((first m σ).length+1)^2

def basisWork (m : Model I J) (A : Charges) (L : Bounds) (r : ℝ → ℝ → ℚ) (b : ℕ)
    (integer : Bool) (σ : I ↪ J ⊕ I) :=
  rootsWork A L b (first m σ) + meshWork A L (cuts m (first m σ)) +
    loop (seeds m r σ) fun y =>
      selectWork m A L σ y + sheetWork m A L r b integer (sheet m σ y)

def basisBudget (N : ℕ) (L : Bounds) :=
  rootBudget L + meshBudget L +
    probeCount L * (1+(signBudget L+(L.t+1)^2+sheetBudget N L))

def enumeration (m : Model I J) (A : Charges) (L : Bounds) (r : ℝ → ℝ → ℚ) (b : ℕ)
    (integer : Bool) :=
  loop Finset.univ.toList (basisWork m A L r b integer)

variable (hn : Fintype.card J + Fintype.card I ≤ N) (hb : b ≤ N)

include hs hn in
theorem batch_first (c e : ℕ) (σ : I ↪ J ⊕ I) :
    Batch b (limits (Fintype.card I) N c e) (first m σ) :=
  ⟨first_length σ hn,fun _ hp => first_good hs σ hp⟩

include hs hn in
theorem basis_le (hb : b ≤ N) (integer : Bool)
    (hl : Enough A r b (limits (Fintype.card I) N c e)) (σ : I ↪ J ⊕ I) :
    basisWork m A (limits (Fintype.card I) N c e) r b integer σ ≤
      basisBudget N (limits (Fintype.card I) N c e) := by
  have batch := batch_first hs hn c e σ
  refine Nat.add_le_add (Nat.add_le_add (roots_le hl batch) (mesh_le hl hs batch)) ?_
  refine loop_le (fun y hy => ?_) (mesh_length batch r m)
  have ht := mesh_tag hl hs batch hy
  exact Nat.add_le_add
    (Nat.add_le_add (signs_le hl batch ht) (Nat.pow_le_pow_left (Nat.succ_le_succ batch.length) _))
    (sheet_le hl hs (generated hs hn c e σ y) ((Nat.le_add_right _ _).trans hn) hb integer)

include hn in
omit [DecidableEq I] in
theorem embeddings : Fintype.card (I ↪ J ⊕ I) ≤ N ^ Fintype.card I := by
  have le := Fintype.card_le_of_injective (fun σ : I ↪ J ⊕ I => (σ : I → J ⊕ I))
    (fun _ _ h => Function.Embedding.ext (congrFun h))
  rw [Fintype.card_fun,Fintype.card_sum] at le
  exact le.trans (Nat.pow_le_pow_left hn _)

include hs hn hb in
theorem enumeration_le (integer : Bool) (hl : Enough A r b (limits (Fintype.card I) N c e)) :
    enumeration m A (limits (Fintype.card I) N c e) r b integer ≤
      N ^ Fintype.card I * (1+basisBudget N (limits (Fintype.card I) N c e)) := by
  refine loop_le (fun σ _ => basis_le hs hn hb integer hl σ) ?_
  rw [Finset.length_toList,Finset.card_univ]
  exact embeddings hn

include hs hn in
theorem pool_length (c e : ℕ) (integer : Bool) (r : ℝ → ℝ → ℚ) :
    let L := limits (Fintype.card I) N c e
    (pool m r b integer).length ≤ N ^ Fintype.card I * (probeCount L * probeCount L) := by
  let L := limits (Fintype.card I) N c e
  apply le_trans _ (Nat.mul_le_mul_right _ (embeddings hn))
  apply scan_length
  intro σ
  have len := mesh_length (batch_first hs hn c e σ) r m
  apply le_trans _ (Nat.mul_le_mul_right (probeCount L) len)
  exact flat_length fun y _ => collect_length (generated hs hn c e σ y) r integer

include hs hn in
theorem pool_encoded (hl : Enough A r b (limits (Fintype.card I) N c e))
    (hw : w ∈ pool m r b integer) : Encoded m b (limits (Fintype.card I) N c e) w := by
  have reg := (pool_valid m hw).1
  obtain ⟨σ,hσ⟩ := mem_scan.mp hw
  obtain ⟨y,_,hy⟩ := List.mem_flatMap.mp hσ
  obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hy
  have ok := generated hs hn c e σ y
  exact ⟨ok,probe_tag hl hs ok.batch (List.mem_filter.mp hx).1,reg⟩

/-- Lexicographic selection only inspects signs that occur in the first
list. It never multiplies two arbitrary real numbers numerically. -/
theorem prefers_signs (m : Model I J) (σ : I ↪ J ⊕ I) (x : ℝ) (j : J ⊕ I) :
    let a := (den m σ).poly.eval x
    let f := fun t => (reduced m σ j t).poly.eval x
    prefers m σ x j ↔ ∃ t ∈ List.range (Fintype.card (J ⊕ I)+1),
      ((0 < a ∧ 0 < f t) ∨ (a < 0 ∧ f t < 0)) ∧
      ∀ s < t, a = 0 ∨ f s = 0 := by
  simp only [prefers,FirstPositive,List.mem_range,Nat.lt_succ_iff,mul_pos_iff,mul_eq_zero]

theorem sign_queries (m : Model I J) (σ : I ↪ J ⊕ I) (j : J ⊕ I)
    {t : ℕ} (ht : t ≤ Fintype.card (J ⊕ I)) :
    den m σ ∈ first m σ ∧ reduced m σ j t ∈ first m σ := by
  refine ⟨List.mem_cons_of_mem _ List.mem_cons_self,?_⟩
  exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (List.mem_append_right _
    (mem_scan.mpr ⟨j,List.mem_map.mpr ⟨t,List.mem_range.mpr (Nat.lt_succ_of_le ht),rfl⟩⟩)))

/-- Allow a direct scan of the indices to locate a basic column, the
nonbasic positions, and the entries of each permutation. The tuple scan
below pays even for repeated columns discarded before solving a basis. -/
def indexPad (k N : ℕ) := 1 + (k.factorial+1)*(N+2)^3*school (N+4)

/-- Selecting absolute values and maxima for the slack caps uses just
one scan of the input coefficients. -/
def setup (k n b : ℕ) := 16*(k+1)*(n+1)*school (b+4)

def inputSize (I J : Type*) [Fintype I] [Fintype J] (b : ℕ) := Fintype.card J + Fintype.card I + b

/-- Work along the lists used by 'search'. H and W in the local calls
are padded operand bounds, not cardinalities of the sets of roots. -/
def work (m : Model I J) (A : Charges) (r : ℝ → ℝ → ℚ) (b c e : ℕ) (integer : Bool) :=
  let k := Fintype.card I
  let n := Fintype.card J
  let N := inputSize I J b
  let L := limits k N c e
  indexPad k N * (setup k n b + (n+k)^k +
    enumeration m A L r b integer + winnerWork m A L b (pool m r b integer) +
    writeWork J b L)

def runBound (k N c e : ℕ) :=
  let L := limits k N c e
  indexPad k N * (setup k N N + N^k +
    N^k * (1+basisBudget N L) +
    N^k * (probeCount L * probeCount L) * (1+(L.U+L.U+L.U+L.U)) +
    (2*N+2)*L.U)

include hs in
theorem work_le (lib : Local A r (degrees (Fintype.card I)) c e) (integer : Bool) :
    work m A r b c e integer ≤ runBound (Fintype.card I) (inputSize I J b) c e := by
  let k := Fintype.card I
  let N := inputSize I J b
  let L := limits k N c e
  have cols : Fintype.card J + Fintype.card I ≤ N := Nat.le_add_right _ _
  have bits : b ≤ N := Nat.le_add_left _ _
  have n : Fintype.card J ≤ N := (Nat.le_add_right _ _).trans cols
  have ok : Enough A r b L := local_bounds lib bits
  have en := enumeration_le hs cols bits integer ok
  have win := winner_le ok (ws := pool m r b integer) (fun _ g => pool_encoded hs cols ok g)
  have len := pool_length hs cols c e integer r
  have out : writeWork J b L ≤ (2*N+2)*L.U := Nat.mul_le_mul (by omega) ok.step
  have start : setup k (Fintype.card J) b ≤ setup k N N := by
    unfold setup school
    gcongr
  exact Nat.mul_le_mul_left _ (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add start (Nat.pow_le_pow_left cols k)) en)
    (win.trans (Nat.mul_le_mul_right _ len))) out)

def Outcome (m : Model I J) (b : ℕ) (L : Bounds) (integer : Bool) : Option (Ticket J) → Prop
  | none => m.original integer = ∅
  | some t => Encoded m b L t ∧ t.point ∈ m.original integer ∧ t.value m = m.pay t.point ∧
      IsMinOn m.pay (m.original integer) t.point ∧
      IsMinOn m.pay (convexHull ℝ (m.original integer)) t.point ∧
      m.values (Degree L.d) t.point ∧
      (integer = true → m.values (Fits (outWidth b L.d L.W)) t.point)

include hs in
theorem result (lib : Local A r (degrees (Fintype.card I)) c e) (integer : Bool) :
    Outcome m b (limits (Fintype.card I) (inputSize I J b) c e) integer (search m r b integer) := by
  let N := inputSize I J b
  have cols : Fintype.card J + Fintype.card I ≤ N := Nat.le_add_right _ _
  have bits : b ≤ N := Nat.le_add_left _ _
  have ok := local_bounds lib bits
  have th := exact_search m lib.samples hs integer
  cases hw : search m r b integer with
  | none => rw [hw] at th; exact th
  | some t =>
    rw [hw] at th
    have tag := pool_encoded hs cols ok (winner_best m hw).1
    obtain ⟨hf,he,orig,hull⟩ := th
    exact ⟨tag,hf,he,orig,hull,
      output_degree (tag.tag.degree (by simp [limits,degrees])) tag.regular,
      fun g => output_integer ok hs tag (g ▸ hf)⟩

end Minlp.LinkingOracle.Work
