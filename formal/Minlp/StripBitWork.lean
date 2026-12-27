module

public import Minlp.ProvenNarrowStripDiskOrders
public import Minlp.EnergyCycleSearch
public import Mathlib.Data.Rat.Lemmas
public import Mathlib.Data.Rat.Floor
public import Mathlib.Tactic.GCongr

@[expose] public section

/-!
# Bit work of rational strip certificates

We count exact operations on reduced binary rationals. An arithmetic operation
or comparison on two operands costs the cube of their combined magnitude
widths, including one bit per operand. We count structural list, record and
control steps separately from the arithmetic. No square root is a primitive.

A counted merge sort and the odd-even path determine the order. At each
height a sweep bisects the squared-gap tests, emits the centers and accumulates
both width bounds. The checker recomputes the bounds and checks the wall and
distance rows by rational arithmetic.
-/

namespace Minlp.DiskOrders.BitWork
open List

/-- One less than the magnitude width used for an operand. -/
def exponent (x : ℚ) := Nat.clog 2 (max x.num.natAbs x.den)

def charge (x y : ℚ) := (exponent x + exponent y + 2)^3

def rate (k : ℕ) := (k+k+2)^3

theorem rate_pos (k : ℕ) : 0 < rate k := by unfold rate; positivity

variable {b c k d n : ℕ} {x y : ℚ}

/-- Even a nonreduced representation bounds the charged width. -/
theorem exponent_le (hx : Encoded b x) : exponent x ≤ b := by
  obtain ⟨z,m,hm,hz,hmb,he⟩ := hx
  have eq : x = Rat.divInt z m := by
    rw [← Rat.intCast_div_eq_divInt, Int.cast_natCast, eq_div_iff (by positivity : (m:ℚ) ≠ 0)]
    exact_mod_cast he
  rw [eq]
  apply Nat.clog_le_of_le_pow
  refine max_le ?_ ?_
  · by_cases h : z = 0
    · simp [h]
    have h₁ := Rat.num_dvd z (Int.natCast_ne_zero.mpr hm.ne')
    exact (Nat.le_of_dvd (Int.natAbs_pos.mpr h) (Int.natAbs_dvd_natAbs.mpr h₁)).trans hz
  · exact (Nat.le_of_dvd hm (Int.natCast_dvd_natCast.mp (Rat.den_dvd _ _))).trans hmb

theorem charge_le (hx : Encoded b x) (hy : Encoded c y) (hb : b ≤ k) (hc : c ≤ k) :
    charge x y ≤ rate k :=
  Nat.pow_le_pow_left (Nat.add_le_add_right (Nat.add_le_add
    ((exponent_le hx).trans hb) ((exponent_le hy).trans hc)) 2) 3

/-- A value and the work used to produce it. Referencing a value already
computed does not perform its arithmetic a second time. -/
structure Run (α : Type) where
  val : α
  work : ℕ

def r (x : ℚ) : Run ℚ := ⟨x,0⟩

def bin (f : ℚ → ℚ → ℚ) (x y : Run ℚ) : Run ℚ :=
  ⟨f x.val y.val, x.work+y.work+charge x.val y.val⟩

instance : Add (Run ℚ) := ⟨bin (·+·)⟩
instance : Sub (Run ℚ) := ⟨bin (·-·)⟩
instance : Mul (Run ℚ) := ⟨bin (·*·)⟩

def cmp (x y : Run ℚ) : Run Bool :=
  ⟨decide (x.val ≤ y.val), x.work+y.work+charge x.val y.val⟩

def both (x y : Run Bool) : Run Bool := ⟨x.val && y.val,x.work+y.work+1⟩
def either (x y : Run Bool) : Run Bool := ⟨x.val || y.val,x.work+y.work+1⟩

/-- Bounds for a straight-line rational expression. -/
structure Size (b n : ℕ) (a : Run ℚ) : Prop where
  repr : Encoded b a.val
  time : ∀ k, b ≤ k → a.work ≤ n*rate k

variable {u v : Run ℚ} {m : ℕ}

theorem atom (hx : Encoded b x) : Size b 0 (r x) := ⟨hx,fun _ _ => Nat.zero_le _⟩

private theorem bin_time (f : ℚ → ℚ → ℚ) (hu : Size b n u) (hv : Size c m v)
    (hb : b ≤ k) (hc : c ≤ k) : (bin f u v).work ≤ (n+m+1)*rate k := by
  rw [Nat.add_mul, Nat.add_mul, Nat.one_mul]
  exact Nat.add_le_add (Nat.add_le_add (hu.time k hb) (hv.time k hc))
    (charge_le hu.repr hv.repr hb hc)

theorem Size.add (hu : Size b n u) (hv : Size c m v) : Size (b+c+1) (n+m+1) (u+v) := by
  refine ⟨?_, fun k h => bin_time (·+·) hu hv (by omega) (by omega)⟩
  change Encoded _ ((↑(u.val+v.val) : ℝ))
  rw [Rat.cast_add]
  exact hu.repr.add hv.repr

theorem Size.sub (hu : Size b n u) (hv : Size c m v) : Size (b+c+1) (n+m+1) (u-v) := by
  refine ⟨?_, fun k h => bin_time (·-·) hu hv (by omega) (by omega)⟩
  change Encoded _ ((↑(u.val-v.val) : ℝ))
  rw [Rat.cast_sub]
  exact hu.repr.sub hv.repr

theorem Size.mul (hu : Size b n u) (hv : Size c m v) : Size (b+c) (n+m+1) (u*v) := by
  refine ⟨?_, fun k h => bin_time (·*·) hu hv (by omega) (by omega)⟩
  change Encoded _ ((↑(u.val*v.val) : ℝ))
  rw [Rat.cast_mul]
  exact hu.repr.mul hv.repr

theorem Size.cmp (hu : Size b n u) (hv : Size c m v) (hb : b ≤ k) (hc : c ≤ k) :
    (BitWork.cmp u v).work ≤ (n+m+1)*rate k :=
  bin_time (·+·) hu hv hb hc

private theorem zero_size : Size 0 0 (r 0) := atom (encoded_cast _ (by decide) (by decide))
private theorem one_size : Size 0 0 (r 1) := atom (encoded_cast _ (by decide) (by decide))
private theorem two_size : Size 1 0 (r 2) := atom (encoded_cast _ (by decide) (by decide))
private theorem half_size : Size 1 0 (r (1/2)) :=
  atom ⟨1,2,by decide,by decide,by decide,by norm_num⟩
private theorem four_size : Size 2 0 (r 4) := atom (encoded_cast _ (by decide) (by decide))

section Sorting

def sorted (xs : List ℚ) := xs.mergeSort (fun a b => decide (a ≤ b))

theorem sorted_perm (xs : List ℚ) : (sorted xs).Perm xs := mergeSort_perm _ _

theorem sorted_order (xs : List ℚ) : (sorted xs).Pairwise (· ≤ ·) := by
  simpa [sorted] using pairwise_mergeSort (le := fun a b => decide (a ≤ b))
    (by simp; exact fun i j k => le_trans) (by simp; exact fun i j => le_total _ _) xs

/-- Follow the same two branches as List.merge. Three structural steps
pay for reading the heads, selecting a branch and emitting one entry. -/
def mergeWork : List ℚ → List ℚ → ℕ
  | [], _ | _, [] => 1
  | x :: xs, y :: ys => charge x y + 3 +
      if x ≤ y then mergeWork xs (y :: ys) else mergeWork (x :: xs) ys

theorem merge_time (xs ys : List ℚ) (hx : ∀ i ∈ xs, Encoded b i)
    (hy : ∀ i ∈ ys, Encoded b i) :
    mergeWork xs ys ≤ 4*(xs.length+ys.length)*rate b + 1 := by
  induction xs, ys using mergeWork.induct with
  | case1 | case2 => simp [mergeWork]
  | case3 x xs y ys il ir =>
    have hr := rate_pos b
    have he := charge_le (hx x (by simp)) (hy y (by simp)) le_rfl le_rfl
    rw [mergeWork, length_cons, length_cons]
    split
    · have hi := il (fun i h => hx i (mem_cons_of_mem _ h)) hy
      rw [length_cons] at hi
      nlinarith only [hr,he,hi]
    · have hi := ir hx (fun i h => hy i (mem_cons_of_mem _ h))
      rw [length_cons] at hi
      nlinarith only [hr,he,hi]

/-- Length, contiguous half split, recursive sorts and one merge. -/
def sortWork : List ℚ → ℕ
  | [] | [_] => 1
  | a :: x :: xs =>
    let l := a :: x :: xs
    let m := (l.length+1)/2
    let L := l.take m
    let R := l.drop m
    4*l.length + 4 + sortWork L + sortWork R + mergeWork (sorted L) (sorted R)
termination_by l => l.length
decreasing_by all_goals simp_all; omega

theorem sort_time (xs : List ℚ) (hx : ∀ i ∈ xs, Encoded b i) :
    sortWork xs ≤ 16*EnergyCycle.mergeBudget xs.length * rate b + 2*xs.length + 1 := by
  induction xs using sortWork.induct with
  | case1 | case2 => simp [sortWork,EnergyCycle.mergeBudget]
  | case3 a x xs _ _ _ _ il ir =>
    let l := a :: x :: xs
    let m := (l.length+1)/2
    let L := l.take m
    let R := l.drop m
    have hL : ∀ i ∈ L, Encoded b i := fun i hi => hx i (mem_of_mem_take hi)
    have hR : ∀ i ∈ R, Encoded b i := fun i hi => hx i (mem_of_mem_drop hi)
    have ll : L.length = (xs.length+3)/2 := by simp [L,m,l]; omega
    have lr : R.length = (xs.length+2)/2 := by simp [R,m,l]; omega
    have hlen : L.length + R.length = xs.length+2 := by omega
    have hm := merge_time (sorted L) (sorted R) (b := b)
      (fun i hi => hL i ((sorted_perm L).subset hi))
      (fun i hi => hR i ((sorted_perm R).subset hi))
    rw [(sorted_perm L).length_eq, (sorted_perm R).length_eq, hlen] at hm
    have ihl : sortWork L ≤ 16*EnergyCycle.mergeBudget L.length * rate b + 2*L.length + 1 := il hL
    have ihr : sortWork R ≤ 16*EnergyCycle.mergeBudget R.length * rate b + 2*R.length + 1 := ir hR
    rw [sortWork, length_cons, length_cons, EnergyCycle.mergeBudget]
    rw [ll] at ihl
    rw [lr] at ihr
    rw [ll,lr] at hlen
    change 4*(xs.length+2) + 4 + sortWork L + sortWork R + mergeWork (sorted L) (sorted R) ≤ _
    nlinarith only [hm,ihl,ihr,hlen,rate_pos b, Nat.le_mul_of_pos_right xs.length (rate_pos b)]

end Sorting

theorem sorted_split (xs : List ℚ) (i : ℕ) (hi : i = (xs.length+1)/2) :
    sorted xs = (sorted (xs.take i)).merge (sorted (xs.drop i)) (fun a b => decide (a ≤ b)) := by
  unfold sorted
  nth_rw 1 [← take_append_drop i xs]
  exact mergeSort_append _ _ (by simp; omega) (by simp; omega)

def arms : List ℚ → List ℚ × List ℚ
  | [] => ([], [])
  | a :: xs => let z := arms xs; (a :: z.2,z.1)

def path (xs : List ℚ) := (arms xs).1.reverse ++ (arms xs).2

theorem path_map (xs : List ℚ) :
    (path xs).map (↑· : ℚ → ℝ) = zigzag (xs.map (↑· : ℚ → ℝ)) := by
  have h : (arms xs).1.map (↑· : ℚ → ℝ) = (rays (xs.map (↑· : ℚ → ℝ))).1 ∧
      (arms xs).2.map (↑· : ℚ → ℝ) = (rays (xs.map (↑· : ℚ → ℝ))).2 := by
    induction xs with
    | nil => exact ⟨rfl,rfl⟩
    | cons a xs ih => simp [arms,rays,ih.1,ih.2]
  simp [path,zigzag,h.1,h.2]

theorem path_perm (xs : List ℚ) : (path xs).Perm xs := by
  unfold path
  refine ((reverse_perm _).append_right _).trans ?_
  induction xs with
  | nil => exact .refl _
  | cons x xs ih =>
    simp only [arms, cons_append]
    exact .cons _ (perm_append_comm.trans ih)

/-- One pass to alternate the radii, then reverse the first arm and append. -/
def pathWork (xs : List ℚ) := 3*xs.length + 2*(arms xs).1.length + 4

theorem path_time (xs : List ℚ) : pathWork xs ≤ 5*xs.length + 4 := by
  have h := (path_perm xs).length_eq
  simp only [path,length_append,length_reverse] at h
  unfold pathWork
  omega

def every {α : Type} (f : α → Run Bool) : List α → Run Bool
  | [] => ⟨true,1⟩
  | a :: xs => both (f a) (every f xs)

theorem every_val {α : Type} (f : α → Run Bool) (xs : List α) :
    (every f xs).val = true ↔ ∀ a ∈ xs, (f a).val = true := by
  induction xs with
  | nil => simp [every]
  | cons a xs ih => simp [every,both,ih]

theorem every_time {α : Type} (f : α → Run Bool) (xs : List α)
    (h : ∀ a ∈ xs, (f a).work ≤ n) : (every f xs).work ≤ xs.length*(n+1)+1 := by
  induction xs with
  | nil => simp [every]
  | cons a xs ih =>
    have h₀ := h a (by simp)
    have hi := ih (fun i hi => h i (mem_cons_of_mem _ hi))
    simp only [every,both,length_cons,Nat.succ_mul]
    omega

variable {A B H C a t : ℚ} {xs : List ℚ}

def goodAt (H a : ℚ) : Run Bool :=
  let high := cmp (r 4 * r a) (r H)
  both (cmp (r 2 * r a) (r H)) ⟨!high.val,high.work+1⟩

theorem goodAt_iff : (goodAt H a).val = true ↔ Good H a := by
  change (decide (2*a ≤ H) && !decide (4*a ≤ H)) = true ↔ _
  simp only [Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true',
    decide_eq_false_iff_not, not_le, Good]
  norm_cast

theorem goodAt_time (hH : Encoded b H) (ha : Encoded b a) (hk : 2+b ≤ k) :
    (goodAt H a).work ≤ 6*rate k := by
  have h₁ := (two_size.mul (atom ha)).cmp (atom hH) (k := k) (by omega) (by omega)
  have h₂ := (four_size.mul (atom ha)).cmp (atom hH) hk (by omega)
  simp only [goodAt,both]
  nlinarith only [h₁,h₂,rate_pos k]

def rad (H x y : ℚ) := r H * (r 2 * (r x + r y) - r H)

theorem rad_size (hH : Encoded b H) (hx : Encoded b x) (hy : Encoded b y) :
    Size (b+(1+(b+b+1)+b+1)) 4 (rad H x y) :=
  (atom hH).mul ((two_size.mul ((atom hx).add (atom hy))).sub (atom hH))

theorem rad_eq (H x y : ℚ) : (rad H x y).val = H * (2*(x+y)-H) := rfl

/-- Eliminate both roots by two sign tests, including the equality case. -/
def triple (H a x y : ℚ) : Run Bool :=
  let p := rad H a x
  let q := rad H a y
  let u := (r x + r y)*(r x + r y) - p - q
  either (cmp u (r 0)) (cmp (u*u) (r 4*p*q))

theorem triple_iff (ha : Good H a) (hx : Good H x) (hy : Good H y) :
    (triple H a x y).val = true ↔ (x : ℝ)+y ≤ gap H a x + gap H a y := by
  let P := H*(2*(a+x)-H)
  let Q := H*(2*(a+y)-H)
  have hp : (P : ℝ) = gap H a x ^ 2 := by rw [gap_sq ha hx]; simp [P]
  have hq : (Q : ℝ) = gap H a y ^ 2 := by rw [gap_sq ha hy]; simp [Q]
  have ht := two_roots_test (p := (P:ℝ)) (q := (Q:ℝ))
    (by rw [hp]; positivity) (by rw [hq]; positivity) (add_pos hx.pos hy.pos).le
  rw [hp,hq,Real.sqrt_sq (gap_pos ha hx).le,Real.sqrt_sq (gap_pos ha hy).le,
    ← hp,← hq] at ht
  rw [ht]
  let u := (x+y)*(x+y)-P-Q
  change (decide (u ≤ 0) || decide (u*u ≤ 4*P*Q)) = true ↔ _
  simp only [Bool.or_eq_true, decide_eq_true_eq,u,sq]
  norm_cast

theorem triple_time (hH : Encoded b H) (ha : Encoded b a)
    (hx : Encoded b x) (hy : Encoded b y) (hk : 32*(b+1) ≤ k) :
    (triple H a x y).work ≤ 53*rate k := by
  have p := rad_size hH ha hx
  have q := rad_size hH ha hy
  have t := (atom hx).add (atom hy)
  have u := ((t.mul t).sub p).sub q
  have h₁ := u.cmp zero_size (k := k) (by omega) (by omega)
  have h₂ := (u.mul u).cmp ((four_size.mul p).mul q) (k := k) (by omega) (by omega)
  simp only [triple,either]
  nlinarith only [h₁,h₂, rate_pos k]

def firstTest (H : ℚ) : List ℚ → Run Bool
  | [] => ⟨false,1⟩
  | a :: x :: y :: _ => triple H a x y
  | _ => ⟨true,1⟩

def tests (A B : ℚ) (xs : List ℚ) :=
  both (cmp (r A) (r B)) (both (every (fun i => both (goodAt A i) (goodAt B i)) xs)
    (firstTest B xs))

def Admissible (A B : ℚ) (xs : List ℚ) : Prop :=
  xs ≠ [] ∧ A ≤ B ∧ (∀ i ∈ xs, Good A i ∧ Good B i) ∧ Test B (xs.map (↑· : ℚ → ℝ))

theorem firstTest_iff (hs : xs.Pairwise (· ≤ ·)) (hg : ∀ i ∈ xs, Good B i) :
    (firstTest B xs).val = true ↔ xs ≠ [] ∧ Test B (xs.map (↑· : ℚ → ℝ)) := by
  have short (l : List ℝ) (hl : l.length < 3) : Test B l := by
    intro u v w t h
    have len := h.length_eq
    simp only [length_cons] at len
    omega
  match xs with
  | [] => simp [firstTest]
  | [a] => simp [firstTest, short _ (by simp : [(a:ℝ)].length < 3)]
  | [a,x] => simp [firstTest, short _ (by simp : [(a:ℝ),(x:ℝ)].length < 3)]
  | a :: x :: y :: l =>
    have ho : ((a :: x :: y :: l).map (↑· : ℚ → ℝ)).Pairwise (· ≤ ·) := by
      rw [pairwise_map]
      exact hs.imp (fun h => by exact_mod_cast h)
    have hG (i) (hi : i ∈ (a :: x :: y :: l).map (↑· : ℚ → ℝ)) : Good B i := by
      obtain ⟨q,hq,rfl⟩ := mem_map.mp hi
      exact hg q hq
    simp only [map_cons] at ho hG ⊢
    rw [firstTest, triple_iff (hg a (by simp)) (hg x (by simp)) (hg y (by simp)),
      test_iff ho hG]
    simp

theorem tests_iff (hs : xs.Pairwise (· ≤ ·)) :
    (tests A B xs).val = true ↔ Admissible A B xs := by
  have h : (cmp (r A) (r B)).val = true ↔ A ≤ B := by
    change decide (A ≤ B) = true ↔ _
    simp only [decide_eq_true_eq]
  simp only [tests,both,Bool.and_eq_true,h,every_val,goodAt_iff]
  constructor
  · rintro ⟨hab,hg,ht⟩
    obtain ⟨hn,hT⟩ := (firstTest_iff hs (fun i hi => (hg i hi).2)).mp ht
    exact ⟨hn,hab,hg,hT⟩
  · rintro ⟨hn,hab,hg,hT⟩
    exact ⟨hab,hg,(firstTest_iff hs (fun i hi => (hg i hi).2)).mpr ⟨hn,hT⟩⟩

theorem tests_time (hA : Encoded b A) (hB : Encoded b B)
    (hr : ∀ i ∈ xs, Encoded b i) (hk : 32*(b+1) ≤ k) :
    (tests A B xs).work ≤ xs.length*(13*rate k+1)+60*rate k := by
  have he := every_time (n := 13*rate k) (fun i => both (goodAt A i) (goodAt B i)) xs (by
    intro i hi
    simp only [both]
    nlinarith only [goodAt_time hA (hr i hi) (k := k) (by omega),
      goodAt_time hB (hr i hi) (k := k) (by omega),rate_pos k])
  have hf : (firstTest B xs).work ≤ 53*rate k := by
    match xs with
    | [] | [_] | [_,_] => simp only [firstTest]; have := rate_pos k; omega
    | a :: x :: y :: _ =>
      exact triple_time hB (hr a (by simp)) (hr x (by simp)) (hr y (by simp)) hk
  have hc := (atom hA).cmp (atom hB) (k := k) (by omega) (by omega)
  simp only [tests,both] at he ⊢
  nlinarith only [hc,he,hf,rate_pos k]


section Bisection

def advance (p : ℚ) (e : ℚ × ℚ) :=
  let m := (e.1+e.2)/2
  if m^2 ≤ p then (m,e.2) else (e.1,m)

private theorem advance_eq (p a t : ℚ) (n : ℕ) :
    advance p (bisect p n a t) = bisect p (n+1) a t := by
  induction n generalizing a t with
  | zero => simp only [bisect,advance]; rfl
  | succ n ih =>
    conv => lhs; rw [bisect]
    conv => rhs; rw [bisect]
    split <;> apply ih

/-- Each midpoint and partial bracket is computed once. -/
def refineGap (p t : ℚ) : ℕ → Run (ℚ × ℚ)
  | 0 => ⟨(0,t),1⟩
  | n+1 =>
    let e := refineGap p t n
    let a := (r e.val.1 + r e.val.2) * r (1/2)
    let c := cmp (r a.val * r a.val) (r p)
    ⟨if c.val then (a.val,e.val.2) else (e.val.1,a.val), e.work+a.work+c.work+4⟩

theorem refineGap_eq (p t : ℚ) (n : ℕ) : (refineGap p t n).val = bisect p n 0 t := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [← advance_eq,refineGap]
    let e := (refineGap p t n).val
    let m := (e.1+e.2)*(1/2)
    change (if decide (m*m ≤ p) then (m,e.2) else (e.1,m)) = _
    rw [← ih]
    have hm : m = (e.1 + e.2)/2 := (div_eq_mul_one_div _ _).symm
    simp only [advance,hm,e,sq,decide_eq_true_eq]

theorem refineGap_time {p : ℚ} (hp : Encoded c p) (ht : Encoded d t)
    (hc : c ≤ k) (hd : 4*(d+n+1) ≤ k) :
    (refineGap p t n).work ≤ n*(8*rate k)+1 := by
  induction n with
  | zero => simp [refineGap]
  | succ n ih =>
    have h := bisect_size ht p n
    rw [← refineGap_eq] at h
    have hs := ((atom h.1).add (atom h.2)).mul half_size
    have hm := hs.time k (by omega)
    have hq := ((atom hs.repr).mul (atom hs.repr)).cmp (atom hp) (k := k) (by omega) hc
    have hi := ih (by omega)
    rw [refineGap]
    dsimp only
    nlinarith only [hi,hm,hq,rate_pos k]

def edge (H a t : ℚ) (n : ℕ) : Run (ℚ × ℚ) :=
  let p := rad H a t
  let s := r a + r t
  let g := refineGap p.val s.val n
  ⟨g.val,p.work+s.work+g.work+3⟩

theorem edge_eq (H a t : ℚ) (n : ℕ) :
    (edge H a t n).val = bisect (H*(2*(a+t)-H)) n 0 (a+t) :=
  refineGap_eq _ _ n

def gapSize (b n : ℕ) := b+b+1+n

theorem edge_size (H : ℚ) (ha : Encoded b a) (ht : Encoded b t) (n : ℕ) :
    Encoded (gapSize b n) (edge H a t n).val.1 ∧
    Encoded (gapSize b n) (edge H a t n).val.2 := by
  rw [edge_eq]
  exact bisect_size ((atom ha).add (atom ht)).repr _ n

theorem edge_time (hH : Encoded b H) (ha : Encoded b a) (ht : Encoded b t)
    (hk : 8*(b+n+1) ≤ k) :
    (edge H a t n).work ≤ (8*n+9)*rate k := by
  have hp := rad_size hH ha ht
  have hs := (atom ha).add (atom ht)
  have hg := refineGap_time (n := n) hp.repr hs.repr (k := k) (by omega) (by omega)
  simp only [edge]
  nlinarith only [hp.time k (by omega),hs.time k (by omega),hg,rate_pos k]

end Bisection

section Sweep

structure Point where
  radius : ℚ
  x : ℚ
  y : ℚ

structure Span where
  lower : ℚ
  upper : ℚ
  centers : List Point

noncomputable def Point.disk (p : Point) : Disk := ⟨p.radius,p.x,p.y⟩

def Point.small (k : ℕ) (p : Point) :=
  Encoded k p.radius ∧ Encoded k p.x ∧ Encoded k p.y

def wallY (H a : ℚ) (bot : Bool) : Run ℚ := if bot then r a else r H - r a

def extendWidth (a t z u : ℚ) := r a + r z - r t + r u

/-- Move forward to emit a center and backward to accumulate both widths. -/
def sweep (H : ℚ) (n : ℕ) (x a : ℚ) (bot : Bool) : List ℚ → Run Span
  | [] =>
    let h := wallY H a bot
    let w := r 2*r a
    ⟨⟨w.val,w.val,[⟨a,x,h.val⟩]⟩,h.work+w.work+5⟩
  | t :: xs =>
    let h := wallY H a bot
    let e := edge H a t n
    let z := r x + r e.val.2
    let u := sweep H n z.val t (!bot) xs
    let L := extendWidth a t e.val.1 u.val.lower
    let U := extendWidth a t e.val.2 u.val.upper
    ⟨⟨L.val,U.val,⟨a,x,h.val⟩ :: u.val.centers⟩,
      h.work+e.work+z.work+u.work+L.work+U.work+9⟩

variable {bot : Bool}

theorem wallY_bound (hH : Encoded b H) (ha : Encoded b a) (bot : Bool) :
    Size (b+b+1) 1 (wallY H a bot) := by
  cases bot
  · exact (atom hH).sub (atom ha)
  · exact ⟨ha.mono (by omega),fun _ _ => Nat.zero_le _⟩

def spanSize (g m : ℕ) := (3*g+3)*m

private theorem extend_size {z : ℚ} (ha : Encoded d a) (ht : Encoded d t)
    (hz : Encoded d z) (hy : Encoded (spanSize d m) y) :
    Size (spanSize d (m+1)) 3 (extendWidth a t z y) := by
  have h := (((atom ha).add (atom hz)).sub (atom ht)).add (atom hy)
  have e : spanSize d (m+1) = d+d+1+d+1+spanSize d m+1 := by
    unfold spanSize
    ring
  rw [e]
  exact h

theorem sweep_size (hH : Encoded b H) (ha : Encoded b a) (hx : Encoded c x)
    (hr : ∀ i ∈ xs, Encoded b i) (hk : b+b+1 ≤ k)
    (hc : c + (gapSize b n+1)*xs.length ≤ k) :
    let z := (sweep H n x a bot xs).val
    let s := spanSize (gapSize b n) (xs.length+1)
    Encoded s z.lower ∧ Encoded s z.upper ∧ ∀ i ∈ z.centers, Point.small k i := by
  induction xs generalizing c x a bot with
  | nil =>
    have w := (two_size.mul (atom ha)).repr
    have hw : 1+b ≤ spanSize (gapSize b n) (length ([] : List ℚ)+1) := by
      simp only [length_nil,spanSize,gapSize]; omega
    refine ⟨w.mono hw,w.mono hw,?_⟩
    intro p hp
    simp only [sweep,mem_singleton] at hp
    subst p
    exact ⟨ha.mono (by omega),hx.mono (by omega),(wallY_bound hH ha bot).repr.mono hk⟩
  | cons t xs ih =>
    have ht := hr t (by simp)
    obtain ⟨hl,hu⟩ := edge_size H ha ht n
    have hn := (atom hx).add (atom hu)
    rw [length_cons,Nat.mul_succ] at hc
    obtain ⟨hL,hU,hp⟩ := ih (bot := !bot) ht hn.repr
      (fun i hi => hr i (mem_cons_of_mem _ hi)) (by omega)
    have hbg : b ≤ gapSize b n := by unfold gapSize; omega
    refine ⟨(extend_size (ha.mono hbg) (ht.mono hbg) hl hL).repr,
      (extend_size (ha.mono hbg) (ht.mono hbg) hu hU).repr,?_⟩
    intro i hi
    simp only [sweep,mem_cons] at hi
    rcases hi with rfl | hi
    · exact ⟨ha.mono (by omega),hx.mono (by omega),(wallY_bound hH ha bot).repr.mono hk⟩
    · exact hp i hi

theorem sweep_time (hH : Encoded b H) (ha : Encoded b a) (hx : Encoded c x)
    (hr : ∀ i ∈ xs, Encoded b i) (hk : 8*(b+n+1) ≤ k)
    (hc : c + (gapSize b n+1)*xs.length ≤ k)
    (hw : spanSize (gapSize b n) (xs.length+1) ≤ k) :
    (sweep H n x a bot xs).work ≤ (xs.length+1)*((8*n+32)*rate k) := by
  induction xs generalizing c x a bot with
  | nil =>
    have hy := (wallY_bound hH ha bot).time k (by omega)
    have h₀ := (two_size.mul (atom ha)).time k (by omega)
    simp only [sweep,length_nil]
    nlinarith only [hy,h₀,rate_pos k,Nat.zero_le (n*rate k)]
  | cons t xs ih =>
    have ht := hr t (by simp)
    obtain ⟨hl,hu⟩ := edge_size H ha ht n
    have hn := (atom hx).add (atom hu)
    have hy := (wallY_bound hH ha bot).time k (by omega)
    have he := edge_time hH ha ht hk
    rw [length_cons,Nat.mul_succ] at hc
    have hs : c+gapSize b n+1+(gapSize b n+1)*xs.length ≤ k := by omega
    have ht' : ∀ i ∈ xs, Encoded b i := fun i hi => hr i (mem_cons_of_mem _ hi)
    have hw' : spanSize (gapSize b n) (xs.length+1) ≤ k := by
      rw [length_cons,spanSize,Nat.mul_succ] at hw
      unfold spanSize
      omega
    obtain ⟨hL,hU,_⟩ := sweep_size (bot := !bot) hH ht hn.repr ht' (by omega) hs
    have hbg : b ≤ gapSize b n := by unfold gapSize; omega
    have h₁ := (extend_size (ha.mono hbg) (ht.mono hbg) hl hL).time k hw
    have h₂ := (extend_size (ha.mono hbg) (ht.mono hbg) hu hU).time k hw
    have hi := ih (bot := !bot) ht hn.repr ht' hs hw'
    rw [sweep,length_cons]
    dsimp only
    nlinarith only [hy,he,hn.time k (by omega),h₁,h₂,hi,rate_pos k]

/-- Conversion used only to state the relation with the real geometry. -/
noncomputable def asRat (x : ℝ) : ℚ := by
  classical
  exact if h : ∃ q : ℚ, (q:ℝ) = x then h.choose else 0

private theorem asRat_cast (x : ℚ) : asRat x = x := by
  have h : ∃ q : ℚ, (q:ℝ) = x := ⟨x,rfl⟩
  unfold asRat
  rw [dite_eq_left h]
  exact Rat.cast_injective (α := ℝ) h.choose_spec

noncomputable def loGap (H : ℚ) (n : ℕ) (x y : ℝ) : ℝ :=
  (edge H (asRat x) (asRat y) n).val.1

noncomputable def hiGap (H : ℚ) (n : ℕ) (x y : ℝ) : ℝ :=
  (edge H (asRat x) (asRat y) n).val.2

private theorem wall_cast (H x a : ℚ) (bot : Bool) :
    Point.disk ⟨a,x,(wallY H a bot).val⟩ = contact H x bot a := by
  cases bot
  · change Disk.mk _ _ ((↑(H-a) : ℝ)) = _
    rw [Rat.cast_sub]
    rfl
  · rfl

private theorem extend_cast (a t z y : ℚ) :
    ((extendWidth a t z y).val : ℝ) = (a:ℝ) + z - t + y := by
  change ((↑(a+z-t+y) : ℝ)) = _
  push_cast
  rfl

theorem sweep_model (H : ℚ) (n : ℕ) (x a : ℚ) (bot : Bool) (xs : List ℚ) :
    let z := (sweep H n x a bot xs).val
    let l := xs.map (↑· : ℚ → ℝ)
    (z.lower : ℝ) = rawWidth (loGap H n) (a :: l) ∧
      (z.upper : ℝ) = rawWidth (hiGap H n) (a :: l) ∧
      z.centers.map Point.disk = place (hiGap H n) H x bot a l := by
  induction xs generalizing x a bot with
  | nil =>
    have hw : ((r 2 * r a).val : ℝ) = 2*(a:ℝ) := by
      change ((↑(2*a) : ℝ)) = _
      push_cast
      rfl
    simp only [sweep,rawWidth,map_nil,map_cons,place,wall_cast,hw,true_and]
  | cons t xs ih =>
    have hn : ((r x + r (edge H a t n).val.2).val : ℝ) = (x:ℝ)+(edge H a t n).val.2 :=
      Rat.cast_add _ _
    obtain ⟨hl,hu,hp⟩ := ih (r x + r (edge H a t n).val.2).val t (!bot)
    simp only [sweep, map_cons, rawWidth, place, wall_cast, extend_cast,hl,hu,hp,hn,loGap,hiGap,
      asRat_cast, true_and]

end Sweep

section Endpoints

def endpoint (H : ℚ) (n : ℕ) : List ℚ → Run Span
  | [] => ⟨⟨0,0,[]⟩,1⟩
  | a :: xs => sweep H n a a true xs

def Placed (H W : ℚ) (l : List ℝ) (ps : List Point) : Prop :=
  let ds := ps.map Point.disk
  ds.map Disk.r = l ∧
    (∀ u ∈ ds, u.InStrip H ∧ u.r ≤ u.x ∧ u.x + u.r ≤ W) ∧ ds.Pairwise Before

theorem Placed.fits {l : List ℝ} {ps : List Point} (h : Placed H x l ps) : Fits H x l :=
  ⟨ps.map Point.disk,h⟩

structure Encloses (H : ℚ) (l : List ℝ) (M ε : ℝ) (s : Span) : Prop where
  placed : Placed H s.upper l s.centers
  cap : (s.upper : ℝ) ≤ 2*l.sum
  low : (s.lower : ℝ) ≤ width H l
  high : width H l ≤ s.upper
  err : M*((s.upper : ℝ)-s.lower) ≤ ε

variable {p : ℕ} {M ε : ℝ}

theorem endpoint_correct (hH : Encoded b H) (hne : xs ≠ [])
    (ht : Test H (xs.map (↑· : ℚ → ℝ))) (hg : ∀ i ∈ xs, Good H i)
    (hr : ∀ i ∈ xs, Encoded b i) (hc : xs.length ≤ 2^b)
    (hM : 0 ≤ M) (hMb : M ≤ 2^b) (he : 1 ≤ ε*2^p) :
    Encloses H (xs.map (↑· : ℚ → ℝ)) M ε (endpoint H (3*b+p) xs).val := by
  let n := 3*b+p
  let l := xs.map (↑· : ℚ → ℝ)
  have hG (i) (hi : i ∈ l) : Good H i := by
    obtain ⟨u,hu,rfl⟩ := mem_map.mp hi
    exact hg u hu
  have nr : ((l.length-1 : ℕ) : ℝ) ≤ 2^b := by
    rw [show l.length = xs.length by simp [l]]
    exact_mod_cast (Nat.sub_le xs.length 1).trans hc
  have test (i) (hi : i ∈ l) (j) (hj : j ∈ l) :
      loGap H n i j ≤ gap H i j ∧ gap H i j ≤ hiGap H n i j ∧
      hiGap H n i j ≤ i+j ∧ hiGap H n i j - loGap H n i j ≤ (2:ℝ)^b/2^n := by
    obtain ⟨u,hu,rfl⟩ := mem_map.mp hi
    obtain ⟨v,hv,rfl⟩ := mem_map.mp hj
    simp only [loGap,hiGap,asRat_cast,edge_eq]
    exact (gap_certificate (hg _ hu) (hg _ hv) (hr _ hu) (hr _ hv) hH n).2.2
  have hm : Majorizes (hiGap H n) H l := fun i hi j hj => (test i hi j hj).2.1
  have hcap := rawWidth_le (f := hiGap H n) (l := l)
    (fun i hi j hj => (test i hi j hj).2.2.1)
  obtain ⟨hl,hu,hw⟩ := width_enclosure l (L := loGap H n) (U := hiGap H n)
    (δ := (2:ℝ)^b/2^n) (H := H)
    (fun i hi j hj => ⟨(test i hi j hj).1, (test i hi j hj).2.1, (test i hi j hj).2.2.2⟩)
  have err := (mul_le_mul_of_nonneg_left hw hM).trans (depth_error hMb nr he)
  cases xs with
  | nil => contradiction
  | cons a xs =>
    obtain ⟨e₁,e₂,e₃⟩ := sweep_model H n a a true xs
    constructor
    · unfold Placed
      simp only [endpoint]
      rw [e₃,e₂]
      refine ⟨place_radii .., ?_, place_separated hG hm ht _ _⟩
      intro i hi
      obtain ⟨hy,hx,hz⟩ := place_walls hG hm a true i hi
      rw [sub_self,zero_add] at hz
      exact ⟨hy,by linarith,hz⟩
    · rw [endpoint,e₂]
      exact hcap
    · rw [endpoint,e₁]
      exact hl
    · rw [endpoint,e₂]
      exact hu
    · rw [endpoint,e₁,e₂]
      exact err

def wire (b n N : ℕ) := b+n+1 + spanSize (gapSize b n) (N+1)
def cap (b n N : ℕ) := 32*(wire b n N+1)

theorem cap_leaves (b n N : ℕ) : 32*(b+n+1) ≤ cap b n N := by
  unfold cap wire
  omega

structure SmallSpan (k : ℕ) (z : Span) : Prop where
  lower : Encoded k z.lower
  upper : Encoded k z.upper
  points : ∀ a ∈ z.centers, Point.small k a

theorem endpoint_time (hH : Encoded b H) (hr : ∀ i ∈ xs, Encoded b i) (n : ℕ) :
    let z := endpoint H n xs
    let k := cap b n xs.length
    SmallSpan (wire b n xs.length) z.val ∧ z.work ≤ xs.length*((8*n+32)*rate k) + 1 := by
  cases xs with
  | nil =>
    have h := zero_size.repr.mono (Nat.zero_le (wire b n 0))
    exact ⟨⟨h,h,by simp [endpoint]⟩, by simp [endpoint]⟩
  | cons a xs =>
    have ha := hr a (by simp)
    have ht (i) (hi : i ∈ xs) := hr i (mem_cons_of_mem _ hi)
    let N := xs.length+1
    have h₁ : spanSize (gapSize b n) N ≤ wire b n N := by
      unfold wire spanSize
      rw [Nat.mul_succ _ N]
      omega
    have h₂ : b+(gapSize b n+1)*xs.length ≤ wire b n N := by
      have ht' : (gapSize b n+1)*xs.length ≤ (3*gapSize b n+3)*N :=
        Nat.mul_le_mul (by omega) (Nat.le_succ _)
      unfold wire spanSize
      rw [Nat.mul_succ _ N]
      omega
    have h₃ : b+b+1 ≤ wire b n N := by
      unfold wire spanSize
      rw [Nat.mul_succ _ N]
      unfold gapSize
      omega
    have hk : wire b n N ≤ cap b n N := by unfold cap; omega
    obtain ⟨hl,hu,hp⟩ := sweep_size (bot := true) hH ha ha ht h₃ h₂
    refine ⟨⟨hl.mono h₁,hu.mono h₁,hp⟩, ?_⟩
    have ht' := sweep_time (bot := true) hH ha ha ht (k := cap b n N)
      (by have := cap_leaves b n N; omega) (h₂.trans hk) (h₁.trans hk)
    exact ht'.trans (Nat.le_succ _)

end Endpoints

section Solve

structure Answer where
  h : ℚ
  w : ℚ
  lower : ℚ
  centers : List Point

def value (area : Bool) (C H W : ℝ) : ℝ := if area then H*W-C else W

def evaluate (area : Bool) (C H W : ℚ) : Run ℚ :=
  if area then r H*r W-r C else r W

/-- Minimize the lower and upper endpoints independently. -/
def select (area : Bool) (A B C : ℚ) (u v : Span) : Run Answer :=
  let l := evaluate area C A u.lower
  let m := evaluate area C B v.lower
  let x := evaluate area C A u.upper
  let y := evaluate area C B v.upper
  let z := min l.val m.val
  ⟨if x.val ≤ y.val then ⟨A,u.upper,z,u.centers⟩ else ⟨B,v.upper,z,v.centers⟩,
    l.work + m.work + x.work + y.work + charge l.val m.val + charge x.val y.val + 8⟩

variable {area : Bool} {p : ℕ} {ε : ℝ}

theorem evaluate_cast (area : Bool) (C H W : ℚ) :
    ((evaluate area C H W).val : ℝ) = value area C H W := by
  cases area
  · rfl
  · change ((↑(H*W-C) : ℝ)) = (H:ℝ)*W-C
    push_cast
    rfl

theorem select_spec (area : Bool) (A B C : ℚ) (u v : Span) :
    let z := (select area A B C u v).val
    (z.lower : ℝ) = min (value area C A u.lower) (value area C B v.lower) ∧
    value area C z.h z.w = min (value area C A u.upper) (value area C B v.upper) ∧
    ((z.h = A ∧ z.w = u.upper ∧ z.centers = u.centers) ∨
      (z.h = B ∧ z.w = v.upper ∧ z.centers = v.centers)) := by
  have h : (evaluate area C A u.upper).val ≤ (evaluate area C B v.upper).val ↔
      value area C A u.upper ≤ value area C B v.upper := by
    rw [← evaluate_cast, ← evaluate_cast, Rat.cast_le]
  simp only [select]
  split
  · rename_i hu
    exact ⟨by rw [Rat.cast_min,evaluate_cast,evaluate_cast],
      (min_eq_left (h.mp hu)).symm,Or.inl ⟨rfl,rfl,rfl⟩⟩
  · rename_i hv
    exact ⟨by rw [Rat.cast_min,evaluate_cast,evaluate_cast],
      (min_eq_right (le_of_not_ge (mt h.mpr hv))).symm,Or.inr ⟨rfl,rfl,rfl⟩⟩

theorem evaluate_size (area : Bool) (hC : Encoded d C) (hH : Encoded d H)
    (hx : Encoded d x) : Size (d+d+d+1) 2 (evaluate area C H x) := by
  cases area
  · exact ⟨hx.mono (by omega),fun _ _ => Nat.zero_le _⟩
  · exact ((atom hH).mul (atom hx)).sub (atom hC)

structure SmallAnswer (d : ℕ) (z : Answer) : Prop where
  height : Encoded d z.h
  width : Encoded d z.w
  lower : Encoded (d+d+d+1) z.lower
  points : ∀ q ∈ z.centers, Point.small d q

theorem select_time {u v : Span} (area : Bool)
    (hA : Encoded d A) (hB : Encoded d B) (hC : Encoded d C)
    (hu : SmallSpan d u) (hv : SmallSpan d v) (hk : d+d+d+1 ≤ k) :
    SmallAnswer d (select area A B C u v).val ∧ (select area A B C u v).work ≤ 18*rate k := by
  have hl := evaluate_size area hC hA hu.lower
  have hm := evaluate_size area hC hB hv.lower
  have hx := evaluate_size area hC hA hu.upper
  have hy := evaluate_size area hC hB hv.upper
  constructor
  · have hsize : Encoded (d+d+d+1)
        (↑(min (evaluate area C A u.lower).val (evaluate area C B v.lower).val) : ℝ) := by
      rcases le_total (evaluate area C A u.lower).val (evaluate area C B v.lower).val with h|h
      · rw [min_eq_left h]; exact hl.repr
      · rw [min_eq_right h]; exact hm.repr
    simp only [select]
    split
    · exact ⟨hA,hu.upper,hsize,hu.points⟩
    · exact ⟨hB,hv.upper,hsize,hv.points⟩
  · simp only [select]
    nlinarith only [hl.time k hk,hm.time k hk,hx.time k hk,hy.time k hk,rate_pos k,
      charge_le hl.repr hm.repr hk hk,charge_le hx.repr hy.repr hk hk]

noncomputable def radii (xs : List ℚ) := xs.map (↑· : ℚ → ℝ)

def solve (area : Bool) (A B C : ℚ) (b p : ℕ) (xs : List ℚ) : Run (Bool × Answer) :=
  let n := 3*b+p
  let ys := sorted xs
  let ok := tests A B ys
  let l := path ys
  let u := endpoint A n l
  let v := endpoint B n l
  let ans := select area A B C u.val v.val
  ⟨(ok.val && (area || decide (B ≤ A)),ans.val),
   sortWork xs + ok.work + charge B A + pathWork ys + u.work + v.work + ans.work + 12⟩

/-- The input width b includes the disk count and the binary data fields. -/
structure Input (b : ℕ) (A B C : ℚ) (xs : List ℚ) : Prop where
  hA : Encoded b A
  hB : Encoded b B
  hC : Encoded b C
  hr : ∀ i ∈ xs, Encoded b i
  count : xs.length ≤ 2^b

def Allowed (area : Bool) (A B : ℚ) (xs : List ℚ) :=
  Admissible A B xs ∧ (area = false → B = A)

theorem solve_gate (area : Bool) (A B C : ℚ) (b p : ℕ) (xs : List ℚ) :
    (solve area A B C b p xs).val.1 = true ↔ Allowed area A B xs := by
  have hperm := sorted_perm xs
  have h : Admissible A B (sorted xs) ↔ Admissible A B xs := by
    unfold Admissible
    have hne : sorted xs ≠ [] ↔ xs ≠ [] := by
      rw [← length_pos_iff, ← length_pos_iff, hperm.length_eq]
    have hg : (∀ i ∈ sorted xs, Good A i ∧ Good B i) ↔ ∀ i ∈ xs, Good A i ∧ Good B i :=
      ⟨fun g i hi => g i (hperm.symm.subset hi),fun g i hi => g i (hperm.subset hi)⟩
    have ht : Test B (radii (sorted xs)) ↔ Test B (radii xs) :=
      ⟨fun g => g.perm (hperm.symm.map _),fun g => g.perm (hperm.map _)⟩
    unfold radii at ht
    rw [hne,hg,ht]
  simp only [solve,Bool.and_eq_true,Bool.or_eq_true,decide_eq_true_eq,tests_iff (sorted_order xs),
    h,Allowed]
  constructor
  · rintro ⟨hs,he⟩
    refine ⟨hs,fun hf => ?_⟩
    exact le_antisymm (he.resolve_left (by simp [hf])) hs.2.1
  · rintro ⟨hs,he⟩
    refine ⟨hs,?_⟩
    cases area
    · exact .inr (he rfl).le
    · exact .inl rfl

def budgetSolve (b p N : ℕ) :=
  let n := 3*b+p
  let k := cap b n N
  let perHeight := N*((8*n+32)*rate k)+1
  (16*(N*b)*rate b+2*N+1) + (N*(13*rate k+1)+60*rate k) + rate b +
    (5*N+4) + perHeight + perHeight + 18*rate k + 12

theorem solve_time (area : Bool) (p : ℕ) (h : Input b A B C xs) :
    let z := solve area A B C b p xs
    SmallAnswer (wire b (3*b+p) xs.length) z.val.2 ∧ z.work ≤ budgetSolve b p xs.length := by
  let n := 3*b+p
  let k := cap b n xs.length
  let d := wire b n xs.length
  have hk : 32*(b+1) ≤ k := by
    have : 32*(b+n+1) ≤ k := cap_leaves b n xs.length
    omega
  have hd : b ≤ d := by unfold d wire; omega
  have hp := sorted_perm xs
  have hy := (path_perm (sorted xs)).trans hp
  have hr (i) (hi : i ∈ path (sorted xs)) := h.hr i (hy.subset hi)
  have hs := sort_time xs h.hr
  have hb := EnergyCycle.mergeBudget_le h.count
  have hs' := hs.trans (Nat.add_le_add_right (Nat.add_le_add_right
    (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 16 hb)) _) _)
  have ht := tests_time h.hA h.hB (xs := sorted xs) (fun i hi => h.hr i (hp.subset hi)) hk
  have hl := path_time (sorted xs)
  rw [hp.length_eq] at ht hl
  obtain ⟨hu,hu'⟩ := endpoint_time h.hA hr n
  obtain ⟨hv,hv'⟩ := endpoint_time h.hB hr n
  rw [hy.length_eq] at hu hu' hv hv'
  have hdk : d+d+d+1 ≤ k := by change d+d+d+1 ≤ 32*(d+1); omega
  obtain ⟨hz,hz'⟩ := select_time area (h.hA.mono hd) (h.hB.mono hd) (h.hC.mono hd) hu hv hdk
  exact ⟨hz,Nat.add_le_add_right (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add hs' ht)
      (charge_le h.hB h.hA le_rfl le_rfl)) hl) hu') hv') hz') _⟩

end Solve

section Correctness

variable {area : Bool} {p : ℕ} {ε : ℝ}

/-- A lower bound valid over every ordering, with a packing at a band
endpoint, the natural upper width bound and the requested error. -/
structure Certificate (area : Bool) (A B C : ℚ) (xs : List ℚ) (ε : ℝ) (z : Answer) : Prop where
  height : z.h = A ∨ z.h = B
  placed : Placed z.h z.w (radii (path (sorted xs))) z.centers
  cap : (z.w : ℝ) ≤ 2*(radii xs).sum
  floor : ∀ H ∈ Set.Icc (A:ℝ) B, ∀ W (l : List ℝ), l.Perm (radii xs) → Fits H W l →
    (z.lower : ℝ) ≤ value area C H W
  gap : value area C z.h z.w - z.lower ≤ ε

theorem Certificate.length {z : Answer} (h : Certificate area A B C xs ε z) :
    z.centers.length = xs.length := by
  have e := congrArg List.length h.placed.1
  simpa only [radii,length_map,(path_perm _).length_eq,(sorted_perm _).length_eq] using e

private theorem objective_interval {l : List ℝ} {z : Span} (area : Bool) (C : ℚ)
    (h : Encloses H l (if area then B else (1:ℝ)) ε z)
    (hH : 0 ≤ (H:ℝ)) (hb : H ≤ B) :
    value area C H z.lower ≤ value area C H (width H l) ∧
    value area C H (width H l) ≤ value area C H z.upper ∧
    value area C H z.upper - value area C H z.lower ≤ ε := by
  cases area
  · exact ⟨h.low,h.high,by simpa [value] using h.err⟩
  · refine ⟨sub_le_sub_right (mul_le_mul_of_nonneg_left h.low hH) _,
      sub_le_sub_right (mul_le_mul_of_nonneg_left h.high hH) _,?_⟩
    change (H:ℝ)*z.upper - C - (H*z.lower - C) ≤ ε
    rw [sub_sub_sub_cancel_right,← mul_sub]
    exact (mul_le_mul_of_nonneg_right (Rat.cast_le.mpr hb)
      (sub_nonneg.mpr (h.low.trans h.high))).trans h.err

private theorem ideal_min (h : Allowed area A B xs)
    (H : ℝ) (hH : H ∈ Set.Icc (A:ℝ) B) (W : ℝ) (l : List ℝ)
    (hp : l.Perm (radii xs)) (hf : Fits H W l) :
    let z := radii (path (sorted xs))
    min (value area C A (width A z)) (value area C B (width B z)) ≤ value area C H W := by
  let s := radii (sorted xs)
  have hs : s.Pairwise (· ≤ ·) := by
    unfold s radii
    rw [pairwise_map]
    exact (sorted_order xs).imp (fun h => by exact_mod_cast h)
  have hn : s ≠ [] := by
    rw [← length_pos_iff]
    simpa only [s,radii,length_map,(sorted_perm _).length_eq] using length_pos_iff.mpr h.1.1
  have ha (i) (hi : i ∈ s) : Good A i ∧ Good B i := by
    obtain ⟨q,hq,rfl⟩ := mem_map.mp hi
    exact h.1.2.2.1 _ ((sorted_perm xs).subset hq)
  have hr : s.Perm (radii xs) := (sorted_perm xs).map _
  have ht : Test B s := h.1.2.2.2.perm hr
  have h₁ := fun i hi => (ha i hi).1
  have h₂ := fun i hi => (ha i hi).2
  have hl := hp.trans hr.symm
  have he : radii (path (sorted xs)) = zigzag s := path_map _
  dsimp only
  rw [he]
  cases area
  · have e := h.2 rfl
    have h' : H = A := le_antisymm (by simpa only [e] using hH.2) hH.1
    subst H
    exact (min_le_left _ _).trans ((optimal_strip hn hs h₁ h₂ ht le_rfl hH.2).2 ⟨l,hl,hf⟩)
  · simp only [value,↓reduceIte,min_sub_sub_right]
    exact (least_area hn hs h₁ h₂ ht (hH.1.trans hH.2) C).2 ⟨H,hH,W,l,hl,hf,rfl⟩

/-- Correctness concerns the actual rational output of the counted sweeps. -/
theorem solve_correct (h : Input b A B C xs) (ok : Allowed area A B xs)
    (he : 1 ≤ ε*2^p) :
    Certificate area A B C xs ε (solve area A B C b p xs).val.2 := by
  let ys := path (sorted xs)
  let n := 3*b+p
  let u := (endpoint A n ys).val
  let v := (endpoint B n ys).val
  let M : ℝ := if area then B else 1
  have hp : ys.Perm xs := (path_perm _).trans (sorted_perm _)
  have hn : ys ≠ [] := by intro hh; rw [hh] at hp; exact ok.1.1 hp.nil_eq.symm
  have hg (i) (hi : i ∈ ys) := ok.1.2.2.1 _ (hp.subset hi)
  have hr (i) (hi : i ∈ ys) := h.hr _ (hp.subset hi)
  have hc := hp.length_eq.le.trans h.count
  have hab := ok.1.2.1
  obtain ⟨i,hi⟩ := List.exists_mem_of_ne_nil ys hn
  have hA := (hg i hi).1.height_pos.le
  have hB := (hg i hi).2.height_pos.le
  have hM : 0 ≤ M := by unfold M; split; exact hB; exact zero_le_one
  have hMb : M ≤ 2^b := by unfold M; split; exact h.hB.le; exact one_le_pow₀ (by norm_num)
  have ht : Test B (radii ys) := ok.1.2.2.2.perm (hp.map _)
  have hag (r) (hi : r ∈ radii ys) : Good A r ∧ Good B r := by
    obtain ⟨q,hq,rfl⟩ := mem_map.mp hi
    exact hg q hq
  have ht' := ht.lower (fun i hi => (hag i hi).1) (fun i hi => (hag i hi).2)
    (Rat.cast_le.mpr hab)
  have hu : Encloses A (radii ys) M ε u := endpoint_correct h.hA hn ht'
    (fun i hi => (hg i hi).1) hr hc hM hMb he
  have hv : Encloses B (radii ys) M ε v := endpoint_correct h.hB hn ht
    (fun i hi => (hg i hi).2) hr hc hM hMb he
  obtain ⟨low,_,err⟩ := min_enclosure (objective_interval area C hu hA hab)
    (objective_interval area C hv hB le_rfl) 0
  simp only [sub_zero] at low err
  obtain ⟨hl,hv',choice⟩ := select_spec area A B C u v
  have sum : (radii ys).sum = (radii xs).sum := (hp.map _).sum_eq
  change Certificate _ _ _ _ _ _ (select area A B C u v).val
  constructor
  · exact choice.imp And.left And.left
  · rcases choice with ⟨e,f,g⟩|⟨e,f,g⟩
    · rw [e,f,g]; exact hu.placed
    · rw [e,f,g]; exact hv.placed
  · rw [← sum]
    rcases choice with ⟨_,f,_⟩|⟨_,f,_⟩
    · rw [f]; exact hu.cap
    · rw [f]; exact hv.cap
  · intro H hH W l hl' hf
    rw [hl]
    exact low.trans (ideal_min ok H hH W l hl' hf)
  · rw [hv',hl]
    exact err

end Correctness

section Checker

variable {area : Bool} {p : ℕ} {ε : ℝ} {i j : Point} {ps : List Point} {z : Answer}

def walls (H W : ℚ) (u : Point) :=
  both (both (cmp (r u.radius) (r u.y)) (cmp (r u.y) (r H-r u.radius)))
    (both (cmp (r u.radius) (r u.x)) (cmp (r u.x+r u.radius) (r W)))

def separate (i j : Point) :=
  let l := r i.radius + r j.radius
  let x := r i.x - r j.x
  let y := r i.y - r j.y
  cmp (l*l) (x*x+y*y)

def pairs : List Point → Run Bool
  | [] => ⟨true,1⟩
  | u :: ps => both (every (separate u) ps) (pairs ps)

def geometry (z : Answer) := both (every (walls z.h z.w) z.centers) (pairs z.centers)

theorem walls_iff :
    (walls H x i).val = true ↔
    i.disk.InStrip H ∧ i.disk.r ≤ i.disk.x ∧ i.disk.x + i.disk.r ≤ x := by
  change ((decide (i.radius ≤ i.y) && decide (i.y ≤ H-i.radius)) &&
    (decide (i.radius ≤ i.x) && decide (i.x+i.radius ≤ x))) = true ↔ _
  simp only [Bool.and_eq_true,decide_eq_true_eq,Disk.InStrip,Point.disk]
  norm_cast

theorem separate_ok (h : Before i.disk j.disk) : (separate i j).val = true := by
  change decide ((i.radius+j.radius)*(i.radius+j.radius) ≤
    (i.x-j.x)*(i.x-j.x)+(i.y-j.y)*(i.y-j.y)) = true
  rw [decide_eq_true_eq]
  have hz := h.2
  simp only [Point.disk,sq] at hz
  exact_mod_cast hz

theorem pairs_ok (h : (ps.map Point.disk).Pairwise Before) : (pairs ps).val = true := by
  induction ps with
  | nil => rfl
  | cons i ps ih =>
    rw [map_cons,pairwise_cons] at h
    simp only [pairs,both,Bool.and_eq_true,every_val]
    exact ⟨fun j hj => separate_ok (h.1 _ (mem_map_of_mem hj)),ih h.2⟩

theorem geometry_ok (h : Certificate area A B C xs ε z) : (geometry z).val = true := by
  simp only [geometry,both,Bool.and_eq_true,every_val,walls_iff]
  exact ⟨fun i hi => h.placed.2.1 _ (mem_map_of_mem hi), pairs_ok h.placed.2.2⟩

theorem walls_time (hi : Point.small d i) (hH : Encoded d H) (hw : Encoded d x)
    (hk : 2*d+1 ≤ k) : (walls H x i).work ≤ 9*rate k := by
  obtain ⟨hr,hx,hy⟩ := hi
  have h₁ := (atom hr).cmp (atom hy) (k := k) (by omega) (by omega)
  have h₂ := (atom hy).cmp ((atom hH).sub (atom hr)) (k := k) (by omega) (by omega)
  have h₃ := (atom hr).cmp (atom hx) (k := k) (by omega) (by omega)
  have h₄ := ((atom hx).add (atom hr)).cmp (atom hw) (k := k) (by omega) (by omega)
  simp only [walls,both]
  nlinarith only [h₁,h₂,h₃,h₄,rate_pos k]

theorem separate_time (hi : Point.small d i) (hj : Point.small d j)
    (hk : 8*d+5 ≤ k) : (separate i j).work ≤ 11*rate k := by
  have l := (atom hi.1).add (atom hj.1)
  have x := (atom hi.2.1).sub (atom hj.2.1)
  have y := (atom hi.2.2).sub (atom hj.2.2)
  exact (l.mul l).cmp ((x.mul x).add (y.mul y)) (by omega) (by omega)

theorem pairs_time (h : ∀ i ∈ ps, Point.small d i) (hk : 8*d+5 ≤ k) :
    (pairs ps).work ≤ ps.length*(ps.length*(11*rate k+1)+2)+1 := by
  induction ps with
  | nil => simp [pairs]
  | cons i ps ih =>
    have ht := fun j hj => h j (mem_cons_of_mem _ hj)
    have he := every_time (separate i) ps
      (fun j hj => separate_time (h i (by simp)) (ht j hj) hk)
    simp only [pairs,both,length_cons]
    nlinarith only [he,ih ht,rate_pos k,Nat.zero_le (ps.length*rate k)]

def rowBudget (k N : ℕ) := (N*(9*rate k+1)+1) + (N*(N*(11*rate k+1)+2)+1) + 1

theorem geometry_time (hz : SmallAnswer d z) (hk : 8*d+5 ≤ k) :
    (geometry z).work ≤ rowBudget k z.centers.length := by
  have he := every_time (walls z.h z.w) z.centers (fun i hi =>
    walls_time (hz.points i hi) hz.height hz.width (k := k) (by omega))
  exact Nat.add_le_add_right (Nat.add_le_add he (pairs_time hz.points hk)) _

/-- Recompute the proposed bounds and compare all emitted fields. -/
def equal (x y : ℚ) : Run Bool := ⟨decide (x=y),charge x y⟩

def sameCenters : List Point → List Point → Run Bool
  | [], [] => ⟨true,1⟩
  | a :: xs, b :: ys => both (both (equal a.radius b.radius) (equal a.x b.x))
      (both (equal a.y b.y) (sameCenters xs ys))
  | _, _ => ⟨false,1⟩

def same (a b : Answer) := both (both (equal a.h b.h) (equal a.w b.w))
  (both (equal a.lower b.lower) (sameCenters a.centers b.centers))

theorem sameCenters_iff (ps qs : List Point) : (sameCenters ps qs).val = true ↔ ps = qs := by
  induction ps generalizing qs with
  | nil => cases qs <;> simp [sameCenters]
  | cons a ps ih =>
    cases qs with
    | nil => simp [sameCenters]
    | cons b qs =>
      cases a
      cases b
      simp only [sameCenters,both,equal,Bool.and_eq_true,decide_eq_true_eq,cons.injEq,
        Point.mk.injEq,ih,and_assoc]

theorem same_iff (a b : Answer) : (same a b).val = true ↔ a = b := by
  cases a
  cases b
  simp only [same,both,equal,Bool.and_eq_true,decide_eq_true_eq,sameCenters_iff,
    Answer.mk.injEq,and_assoc]

theorem sameCenters_time (h : ∀ i ∈ ps, Point.small d i) (hk : d ≤ k) :
    (sameCenters ps ps).work ≤ ps.length*(6*rate k)+1 := by
  induction ps with
  | nil => simp [sameCenters]
  | cons a ps ih =>
    obtain ⟨hr,hx,hy⟩ := h a (by simp)
    have ht := ih (fun j hj => h j (mem_cons_of_mem _ hj))
    simp only [sameCenters,both,equal,length_cons]
    nlinarith only [ht,rate_pos k,charge_le hr hr hk hk,charge_le hx hx hk hk,charge_le hy hy hk hk]

theorem same_time (h : SmallAnswer d z) (hk : d+d+d+1 ≤ k) :
    (same z z).work ≤ (z.centers.length+1)*(6*rate k)+1 := by
  have hd : d ≤ k := by omega
  simp only [same,both,equal]
  nlinarith only [sameCenters_time h.points hd,rate_pos k,charge_le h.lower h.lower hk hk,
    charge_le h.height h.height hd hd,charge_le h.width h.width hd hd]

/-- Optional width sides. Their admissibility is precisely the redundancy
condition in the model. Checking the returned width uses two comparisons. -/
abbrev Sides := Option (ℚ × ℚ)

def sideTest (x : ℚ) : Sides → Run Bool
  | none => ⟨true,1⟩
  | some (l,u) => both (cmp (r l) (r x)) (cmp (r x) (r u))

def Redundant (xs : List ℚ) : Sides → Prop
  | none => True
  | some (l,u) => (∃ a ∈ xs, (l:ℝ) ≤ 2*a) ∧ 2*(radii xs).sum ≤ u

def SmallSides (b : ℕ) : Sides → Prop
  | none => True
  | some (l,u) => Encoded b l ∧ Encoded b u

variable {sides : Sides}

theorem sideTest_ok (h : Certificate area A B C xs ε z) (hs : Redundant xs sides) :
    (sideTest z.w sides).val = true := by
  cases sides with
  | none => rfl
  | some q =>
    obtain ⟨l,u⟩ := q
    obtain ⟨⟨a,ha,hl⟩,hu⟩ := hs
    have hv := (path_perm (sorted xs)).trans (sorted_perm xs)
    have h₁ := hl.trans (h.placed.fits.diameter_le (mem_map_of_mem (hv.symm.subset ha)))
    have h₂ := h.cap.trans hu
    change (decide (l ≤ z.w) && decide (z.w ≤ u)) = true
    simp only [Bool.and_eq_true,decide_eq_true_eq]
    exact ⟨by exact_mod_cast h₁,by exact_mod_cast h₂⟩

theorem sideTest_time (hx : Encoded d x) (hs : SmallSides b sides)
    (hd : d ≤ k) (hb : b ≤ k) : (sideTest x sides).work ≤ 3*rate k := by
  cases sides with
  | none => simp only [sideTest]; have := rate_pos k; omega
  | some q =>
    obtain ⟨l,u⟩ := q
    obtain ⟨hl,hu⟩ := hs
    have h₁ := (atom hl).cmp (atom hx) hb hd
    have h₂ := (atom hx).cmp (atom hu) hd hb
    simp only [sideTest,both]
    nlinarith only [h₁,h₂,rate_pos k]

def check (area : Bool) (A B C : ℚ) (b p : ℕ) (xs : List ℚ) (sides : Sides) (z : Answer) :=
  let run := solve area A B C b p xs
  both ⟨run.val.1,run.work⟩ (both (same z run.val.2) (both (geometry z) (sideTest z.w sides)))

/-- An accepted certificate has the asserted lower bound and an actual
packing, even when the supplied candidate came from another source. -/
theorem check_sound (h : Input b A B C xs) (he : 1 ≤ ε*2^p)
    (hc : (check area A B C b p xs sides z).val = true) :
    Certificate area A B C xs ε z ∧ (sideTest z.w sides).val = true := by
  simp only [check,both,Bool.and_eq_true,solve_gate,same_iff] at hc
  rw [hc.2.1] at *
  exact ⟨solve_correct h hc.1 he,hc.2.2.2⟩

end Checker

section Work

variable {area : Bool} {p : ℕ} {ε : ℝ} {sides : Sides}

/-- One construction and a separate verification, including a second
construction, comparison of the fields, every original row and both sides. -/
def budget (b p N : ℕ) :=
  let k := cap b (3*b+p) N
  let w := budgetSolve b p N
  w + (w + (((N+1)*(6*rate k)+1) + (rowBudget k N + 3*rate k + 1) + 1) + 1)

theorem checked_output (h : Input b A B C xs) (ok : Allowed area A B xs)
    (hs : Redundant xs sides) (hb : SmallSides b sides) (he : 1 ≤ ε*2^p) :
    let out := solve area A B C b p xs
    let test := check area A B C b p xs sides out.val.2
    out.val.1 = true ∧ test.val = true ∧ Certificate area A B C xs ε out.val.2 ∧
      out.work + test.work ≤ budget b p xs.length := by
  have hz := solve_correct h ok he
  have ho := (solve_gate area A B C b p xs).mpr ok
  refine ⟨ho,?_,hz,?_⟩
  · simp only [check,both,Bool.and_eq_true,same_iff]
    exact ⟨ho,trivial,geometry_ok hz,sideTest_ok hz hs⟩
  · let d := wire b (3*b+p) xs.length
    let k := cap b (3*b+p) xs.length
    have hk : k = 32*(d+1) := rfl
    have hbd : b ≤ d := by unfold d wire; omega
    obtain ⟨ha,ht⟩ := solve_time area p h
    have ha' : SmallAnswer d (solve area A B C b p xs).val.2 := ha
    have hi := same_time ha' (k := k) (by omega)
    have hg := geometry_time ha' (k := k) (by omega)
    have hw := sideTest_time ha'.width hb (k := k) (by omega) (by omega)
    rw [hz.length] at hi hg
    exact Nat.add_le_add ht (Nat.add_le_add_right (Nat.add_le_add ht
      (Nat.add_le_add_right (Nat.add_le_add hi
        (Nat.add_le_add_right (Nat.add_le_add hg hw) _)) _)) _)

/-- Use the sum of the individual binary widths as b. This is a linear
measure of rational input length and includes one unit per field. -/
def streamSize : List ℚ → ℕ
  | [] => 0
  | q :: qs => exponent q + 1 + streamSize qs

theorem length_le_streamSize (qs : List ℚ) : qs.length ≤ streamSize qs := by
  induction qs with
  | nil => exact le_rfl
  | cons q qs ih => rw [length_cons,streamSize]; omega

theorem stream_exponent {q : ℚ} {qs : List ℚ} (hq : q ∈ qs) :
    exponent q < streamSize qs := by
  induction qs with
  | nil => contradiction
  | cons a qs ih =>
    rw [streamSize]
    rcases mem_cons.mp hq with rfl | h
    · omega
    · have := ih h
      omega

theorem stream_size {q : ℚ} {qs : List ℚ} (hq : q ∈ qs) :
    Encoded (streamSize qs) q := by
  have h : max q.num.natAbs q.den ≤ 2^streamSize qs :=
    (Nat.clog_le_iff_le_pow (by decide : 1 < 2)).mp (stream_exponent hq).le
  exact encoded_cast q (max_le_iff.mp h).1 (max_le_iff.mp h).2

def fields (A B C tol : ℚ) (sides : Sides) (xs : List ℚ) :=
  tol :: A :: B :: C :: (match sides with | none => xs | some (l,u) => l :: u :: xs)

theorem fields_size (A B C tol : ℚ) (sides : Sides) (xs : List ℚ) :
    let b := streamSize (fields A B C tol sides xs)
    Input b A B C xs ∧ SmallSides b sides ∧ xs.length ≤ b ∧ exponent tol < b := by
  let qs := fields A B C tol sides xs
  have hn : xs.length ≤ qs.length := by cases sides <;> simp [qs,fields] <;> omega
  have hb := hn.trans (length_le_streamSize qs)
  refine ⟨⟨stream_size (by simp [fields]),stream_size (by simp [fields]),
    stream_size (by simp [fields]),?_,hb.trans Nat.lt_two_pow_self.le⟩,?_,hb,
    stream_exponent (by simp [fields])⟩
  · intro i hi
    apply stream_size
    cases sides <;> simp [fields,hi]
  · cases sides with
    | none => trivial
    | some q =>
      obtain ⟨l,u⟩ := q
      exact ⟨stream_size (by simp [fields]),stream_size (by simp [fields])⟩

/-- The smallest nonnegative precision meeting the requested tolerance. -/
def precision (tol : ℚ) := Nat.clog 2 ⌈1/tol⌉₊

theorem precision_iff {tol : ℚ} (ht : 0 < tol) (p : ℕ) :
    precision tol ≤ p ↔ 1 ≤ (tol : ℝ)*2^p := by
  rw [precision,Nat.clog_le_iff_le_pow (by decide),Nat.ceil_le,div_le_iff₀ ht,mul_comm]
  norm_cast

/-- The input pass reads each field and adds its width. Integer division of
the denominator by the positive numerator with upward rounding, followed
by a bit length, gives the precision. Charge a cubic division and two scans. -/
def readWork (b : ℕ) (tol : ℚ) := 6*b + 2*charge tol tol + 12

def totalBudget (b p N : ℕ) := 6*b + 2*rate b + 12 + budget b p N

private theorem diagonal_bound (t : ℕ) (ht : 1 ≤ t) :
    totalBudget t t t ≤ totalBudget 1 1 1 * t^8 := by
  have h₀ : 1 ≤ t^8 := one_le_pow₀ ht
  have h₁ : t ≤ t^8 := by simpa using Nat.pow_le_pow_right ht (by decide : 1 ≤ 8)
  have h₂ := Nat.pow_le_pow_right ht (by decide : 2 ≤ 8)
  have h₃ := Nat.pow_le_pow_right ht (by decide : 3 ≤ 8)
  have h₄ := Nat.pow_le_pow_right ht (by decide : 4 ≤ 8)
  have h₅ := Nat.pow_le_pow_right ht (by decide : 5 ≤ 8)
  have h₆ := Nat.pow_le_pow_right ht (by decide : 6 ≤ 8)
  have h₇ := Nat.pow_le_pow_right ht (by decide : 7 ≤ 8)
  unfold totalBudget budget budgetSolve rowBudget cap wire spanSize gapSize rate
  ring_nf
  omega

/-- A single degree-eight bound for the full cost formula. -/
theorem polynomial_budget {N : ℕ} (hn : N ≤ b) :
    totalBudget b p N ≤ totalBudget 1 1 1 * (b+p+1)^8 := by
  refine le_trans ?_ (diagonal_bound _ (by omega))
  have hb : b ≤ b+p+1 := by omega
  have hp : p ≤ b+p+1 := by omega
  have hN : N ≤ b+p+1 := hn.trans hb
  unfold totalBudget budget budgetSolve rowBudget cap wire spanSize gapSize rate
  dsimp only
  gcongr

/-- Polynomial bit work in binary input length b and precision p. Every
power in totalBudget has fixed exponent. The disk count is at most b. -/
theorem bit_work {tol : ℚ} (ht : 0 < tol) (ok : Allowed area A B xs)
    (hs : Redundant xs sides) :
    let b := streamSize (fields A B C tol sides xs)
    let p := precision tol
    let out := solve area A B C b p xs
    let test := check area A B C b p xs sides out.val.2
    xs.length ≤ b ∧ out.val.1 = true ∧ test.val = true ∧
      Certificate area A B C xs tol out.val.2 ∧
      readWork b tol + (out.work + test.work) ≤ totalBudget b p xs.length := by
  obtain ⟨h,hb,hn,hq⟩ := fields_size A B C tol sides xs
  obtain ⟨ho,hc,hz,hw⟩ := checked_output h ok hs hb ((precision_iff ht _).mp le_rfl)
  have hto : charge tol tol ≤ rate (streamSize (fields A B C tol sides xs)) :=
    Nat.pow_le_pow_left (Nat.add_le_add_right (Nat.add_le_add hq.le hq.le) 2) 3
  exact ⟨hn,ho,hc,hz,Nat.add_le_add (Nat.add_le_add_right
    (Nat.add_le_add_left (Nat.mul_le_mul_left 2 hto) _) _) hw⟩

end Work
end Minlp.DiskOrders.BitWork
