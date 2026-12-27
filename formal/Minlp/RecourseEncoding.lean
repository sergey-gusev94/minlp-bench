module

public import Minlp.RecourseConeWork
public import Mathlib.Data.Nat.Bitwise

@[expose] public section

/-!
# Binary encoding of rational cone records

Fields are written in a fixed order on the finite index types. The header
gives the five dimensions in unary. Rational fields store their width,
sign and the two binary magnitudes. Each cell stores its dense rows and
a terminated list of positive squares. The linking rows are specified
by the common format, so they require no variable rational coefficients.
-/

noncomputable section
namespace Minlp.RecourseWork.Binary

open RationalElimination BorderedZ Finset
open scoped Classical

variable {X A : Type} {b n : ℕ}

def Separate (f : A → List Bool) :=
  ∀ x y u v, f x ++ u = f y ++ v → x = y ∧ u = v

def unary (n : ℕ) := List.replicate n true ++ [false]

private theorem unary_sep : Separate unary := by
  intro x
  induction x with
  | zero =>
    rintro (_|y) <;> simp [unary,List.replicate_succ]
  | succ x ih =>
    rintro (_|y) u v
    · simp [unary,List.replicate_succ]
    simp only [unary,List.replicate_succ,List.cons_append,List.cons.injEq,true_and]
    intro h
    obtain ⟨e,r⟩ := ih y u v h
    exact ⟨congrArg _ e,r⟩

def bits (k a : ℕ) := List.ofFn fun i : Fin (k+1) => a.testBit i

private theorem bits_sep {x y k : ℕ} {u v : List Bool} (hx : x ≤ 2^k) (hy : y ≤ 2^k)
    (e : bits k x ++ u = bits k y ++ v) : x = y ∧ u = v := by
  have len : (bits k x).length = (bits k y).length := by simp [bits]
  obtain ⟨h,he⟩ := List.append_inj e len
  refine ⟨Nat.eq_of_testBit_eq fun i => ?_,he⟩
  by_cases hi : i < k+1
  · exact congrFun (List.ofFn_injective h) ⟨i,hi⟩
  have lt := Nat.pow_lt_pow_right (by decide : 1 < 2) (show k < i by omega)
  rw [Nat.testBit_eq_false_of_lt (hx.trans_lt lt),Nat.testBit_eq_false_of_lt (hy.trans_lt lt)]

def rational (x : ℚ) :=
  unary (width x) ++ (decide (x.num < 0) ::
    (bits (width x) x.num.natAbs ++ bits (width x) x.den))

theorem rational_sep : Separate rational := by
  intro x y u v h
  simp only [rational,List.append_assoc,List.cons_append] at h
  obtain ⟨e,r⟩ := unary_sep _ _ _ _ h
  obtain ⟨sign,r⟩ := List.cons.inj r
  have mag (z : ℚ) : z.num.natAbs ≤ 2^width z ∧ z.den ≤ 2^width z := by
    have le := Nat.le_pow_clog (by decide : 1 < 2) (max z.num.natAbs z.den)
    exact ⟨(le_max_left _ _).trans le,(le_max_right _ _).trans le⟩
  have hx := mag x
  rw [e] at hx r
  obtain ⟨num,r⟩ := bits_sep hx.1 (mag y).1 r
  obtain ⟨den,tail⟩ := bits_sep hx.2 (mag y).2 r
  have sn : x.num < 0 ↔ y.num < 0 := by simpa using congrArg (· = true) sign
  exact ⟨Rat.ext (by omega) den,tail⟩

def field (b : ℕ) := 3*b+4

theorem rational_size {x : ℚ} (h : Small b x) : (rational x).length ≤ field b := by
  simp [rational,unary,bits,field]
  have := width_le h
  omega

def table [Fintype X] (f : A → List Bool) (a : X → A) :=
  univ.toList.flatMap fun i => f (a i)

theorem table_sep [Fintype X] {f : A → List Bool} (h : Separate f) :
    Separate (table (X := X) f) := by
  intro a c u v
  have aux (l : List X) :
      l.flatMap (fun i => f (a i)) ++ u = l.flatMap (fun i => f (c i)) ++ v →
      (∀ i ∈ l, a i = c i) ∧ u = v := by
    induction l with
    | nil => simp
    | cons i l ih =>
      simp only [List.flatMap_cons,List.append_assoc]
      intro e
      obtain ⟨hi,r⟩ := h _ _ _ _ e
      obtain ⟨hs,he⟩ := ih r
      exact ⟨List.forall_mem_cons.mpr ⟨hi,hs⟩,he⟩
  intro e
  obtain ⟨eq,r⟩ := aux univ.toList e
  exact ⟨funext fun i => eq i (by simp),r⟩

theorem table_size [Fintype X] {f : A → List Bool} {a : X → A}
    (hn : Fintype.card X ≤ n) (h : ∀ i, (f (a i)).length ≤ b) :
    (table f a).length ≤ n*b := by
  have aux (l : List X) : (l.flatMap fun i => f (a i)).length ≤ l.length*b := by
    induction l with
    | nil => simp
    | cons i l ih =>
      rw [List.flatMap_cons,List.length_append,List.length_cons,Nat.succ_mul,Nat.add_comm]
      exact Nat.add_le_add ih (h i)
  exact (aux univ.toList).trans (Nat.mul_le_mul_right _ (by simpa))

variable {K V D J M : Type} [Fintype K] [Fintype V] [Fintype D] [Fintype J] [Fintype M]

def poly (P : Poly K V) :=
  table (table rational) (fun k => P.A k) ++ table rational P.rhs

private theorem poly_sep : Separate (poly (K := K) (V := V)) := by
  rintro ⟨A,a⟩ ⟨B,c⟩ u v e
  simp only [poly,List.append_assoc] at e
  obtain ⟨h,r⟩ := table_sep (table_sep rational_sep) _ _ _ _ e
  obtain ⟨g,r⟩ := table_sep rational_sep _ _ _ _ r
  exact ⟨by cases (show A = B from h); cases g; rfl,r⟩

def polySize (k d L : ℕ) := k*(d*field L)+k*field L

theorem poly_size {P : Poly K V} {d : ℕ} (hk : Fintype.card K ≤ n)
    (hv : Fintype.card V ≤ d) (h : P.Fits b) : (poly P).length ≤ polySize n d b := by
  rw [poly,List.length_append]
  exact Nat.add_le_add (table_size hk (fun i => table_size hv fun j => rational_size (h.1 i j)))
    (table_size hk fun i => rational_size (h.2 i))

def squares : List (Square D) → List Bool
  | [] => [false]
  | a :: l => true :: (rational a.1 ++ table rational a.2 ++ squares l)

private theorem squares_sep : Separate (squares (D := D)) := by
  intro s
  induction s with
  | nil => rintro (_|_) <;> simp [squares]
  | cons a l ih =>
    intro s u v
    cases s
    · simp [squares]
    rename_i a' m
    obtain ⟨c,d⟩ := a'
    simp only [squares,List.cons_append,List.cons.injEq,true_and,List.append_assoc]
    intro e
    obtain ⟨r,h⟩ := rational_sep _ _ _ _ e
    obtain ⟨t,h⟩ := table_sep rational_sep _ _ _ _ h
    obtain ⟨eq,h⟩ := ih _ _ _ h
    exact ⟨by rw [← r,← t,← eq]; exact ⟨rfl,rfl⟩,h⟩

theorem squares_size {s : List (Square D)} (hd : Fintype.card D ≤ n)
    (h : ∀ a ∈ s, Small b a.1 ∧ ∀ j, Small b (a.2 j)) :
    (squares s).length ≤ s.length*(1+field b+n*field b)+1 := by
  induction s with
  | nil => simp [squares]
  | cons a l ih =>
    obtain ⟨⟨hc,ha⟩,ht⟩ := List.forall_mem_cons.mp h
    have hc' := rational_size hc
    have ha' := table_size (a := a.2) (f := rational) hd fun j => rational_size (ha j)
    have := ih ht
    rw [squares,List.length_cons,List.length_append,List.length_append,List.length_cons,Nat.succ_mul]
    omega

def block (B : Block K J D) := poly B.region ++ poly B.cuts ++
  table rational B.line ++ rational B.height ++ squares B.squares

theorem block_sep : Separate (block (K := K) (J := J) (D := D)) := by
  rintro ⟨A,C,l,h,s⟩ ⟨A',C',l',h',s'⟩ u v e
  simp only [block,List.append_assoc] at e
  obtain ⟨ea,r⟩ := poly_sep _ _ _ _ e
  obtain ⟨ec,r⟩ := poly_sep _ _ _ _ r
  obtain ⟨el,r⟩ := table_sep rational_sep _ _ _ _ r
  obtain ⟨eh,r⟩ := rational_sep _ _ _ _ r
  obtain ⟨es,r⟩ := squares_sep _ _ _ _ r
  exact ⟨by rw [ea,ec,el,eh,es],r⟩

def blockSize (n b : ℕ) :=
  polySize n n b + polySize (2*n) n b + n*field b + field b + (n*(1+field b+n*field b)+1)

theorem block_size {B : Block K J D} (hk : Fintype.card K ≤ n) (hj : Fintype.card J ≤ 2*n)
    (hd : Fintype.card D ≤ n) (hr : B.region.Fits b) (hc : B.cuts.Fits b)
    (hl : ∀ i, Small b (B.line i)) (hh : Small b B.height) (hs : B.squares.length ≤ n)
    (hw : ∀ a ∈ B.squares, Small b a.1 ∧ ∀ j, Small b (a.2 j)) :
    (block B).length ≤ blockSize n b := by
  simp only [block,List.length_append]
  exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add (poly_size hk hd hr) (poly_size hj hd hc))
    (table_size hd fun i => rational_size (hl i))) (rational_size hh))
    ((squares_size hd hw).trans (Nat.add_le_add (Nat.mul_le_mul_right _ hs) le_rfl))

def header (k v d j m : ℕ) := unary k ++ unary v ++ unary d ++ unary j ++ unary m

def encode (B : Output K V D J M) :=
  header (Fintype.card K) (Fintype.card V) (Fintype.card D) (Fintype.card J) (Fintype.card M) ++
  poly B.shared ++ table (fun f => [f]) B.integer ++ table rational B.origin ++
  table (table rational) B.columns ++ table block B.blocks

/-- No two rational formulations in the fixed index order have the same
binary record. Each field also determines where the next field begins. -/
theorem encode_injective : Function.Injective (encode (K := K) (V := V)
    (D := D) (J := J) (M := M)) := by
  have bool : Separate (fun f => [f]) := by simp [Separate]
  rintro ⟨A,g,p,T,B⟩ ⟨A',g',p',T',B'⟩ e
  simp only [encode,List.append_assoc,List.append_cancel_left_eq] at e
  obtain ⟨ea,r⟩ := poly_sep _ _ _ _ e
  obtain ⟨eg,r⟩ := table_sep bool _ _ _ _ r
  obtain ⟨ep,r⟩ := table_sep rational_sep _ _ _ _ r
  obtain ⟨et,r⟩ := table_sep (table_sep rational_sep) _ _ _ _ r
  have eb := (table_sep block_sep B B' [] [] (by simpa)).1
  rw [ea,eg,ep,et,eb]

def outputSize (n b m : ℕ) :=
  (n+1+(n+1)+(n+1)+(2*n+1)+(m+1)) +
    polySize n n b + n*1 + n*field b + n*(n*field b) + m*blockSize n b

theorem encoding_bound {B : Output K V D J M} {m : ℕ}
    (hk : Fintype.card K ≤ n) (hv : Fintype.card V ≤ n) (hd : Fintype.card D ≤ n)
    (hj : Fintype.card J ≤ 2*n) (hm : Fintype.card M ≤ m) (ha : B.shared.Fits b)
    (hp : ∀ i, Small b (B.origin i)) (ht : ∀ i j, Small b (B.columns i j))
    (hc : ∀ i, (block (B.blocks i)).length ≤ blockSize n b) :
    (encode B).length ≤ outputSize n b m := by
  simp only [encode,List.length_append]
  refine Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add ?_ (poly_size hk hv ha)) (table_size hv fun _ => le_rfl))
    (table_size hv fun i => rational_size (hp i)))
    (table_size hd fun i => table_size hv fun j => rational_size (ht i j))) (table_size hm hc)
  simp only [header,unary,List.length_append,List.length_replicate,List.length_cons,List.length_nil]
  omega

/-- A dense encoding of the unreduced input. The private intervals and the
integrality flags are included even if they disappear from the chart. -/
def input (P : Poly K V) (S : Data J V) (flags : V → Bool) :=
  unary (Fintype.card K) ++ unary (Fintype.card V) ++ unary (Fintype.card J) ++
  poly P ++ table (fun f => [f]) flags ++ table (table rational) (fun i => S.R i) ++
  table rational S.c ++ rational S.k ++ table (table rational) S.B ++
  table rational S.a ++ table rational S.d ++ table rational S.lo ++ table rational S.hi

/-- The original arrays, including flags, are recoverable in their fixed order. -/
theorem input_injective {P Q : Poly K V} {S T : Data J V} {flags other : V → Bool}
    (h : input P S flags = input Q T other) : P = Q ∧ S = T ∧ flags = other := by
  have bool : Separate (fun f => [f]) := by simp [Separate]
  simp only [input,List.append_assoc,List.append_cancel_left_eq] at h
  obtain ⟨shared,h⟩ := poly_sep _ _ _ _ h
  obtain ⟨ints,h⟩ := table_sep bool _ _ _ _ h
  obtain ⟨r,h⟩ := table_sep (table_sep rational_sep) _ _ _ _ h
  obtain ⟨c,h⟩ := table_sep rational_sep _ _ _ _ h
  obtain ⟨k,h⟩ := rational_sep _ _ _ _ h
  obtain ⟨load,h⟩ := table_sep (table_sep rational_sep) _ _ _ _ h
  obtain ⟨a,h⟩ := table_sep rational_sep _ _ _ _ h
  obtain ⟨d,h⟩ := table_sep rational_sep _ _ _ _ h
  obtain ⟨lo,h⟩ := table_sep rational_sep _ _ _ _ h
  have hi := (table_sep rational_sep S.hi T.hi [] [] (by simpa)).1
  change S.R = T.R at r
  refine ⟨shared,?_,ints⟩
  cases S
  cases T
  simp only at r c k load a d lo hi
  subst_vars
  rfl

private theorem table_le [Fintype X] (f : A → List Bool) (a : X → A) (i : X) :
    (f (a i)).length ≤ (table f a).length := by
  have h (l : List X) (hi : i ∈ l) :
      (f (a i)).length ≤ (l.flatMap fun j => f (a j)).length := by
    induction l with
    | nil => contradiction
    | cons j l ih =>
      rw [List.flatMap_cons,List.length_append]
      rcases List.mem_cons.mp hi with rfl | h
      · exact Nat.le_add_right _ _
      exact (ih h).trans (Nat.le_add_left _ _)
  exact h _ (by simp)

private theorem scalar {x : ℚ} (h : (rational x).length ≤ b) : Small b x := by
  apply (small_width x).mono
  simp [rational,unary,bits] at h
  omega

theorem input_bound (P : Poly K V) (S : Data J V) (flags : V → Bool) :
    let N := (input P S flags).length
    Fintype.card K ≤ N ∧ Fintype.card V ≤ N ∧ Fintype.card J ≤ N ∧ P.Fits N ∧ S.Fits N := by
  let N := (input P S flags).length
  have len : N = _ := (show N = (input P S flags).length from rfl)
  simp only [input,poly,List.length_append,unary,List.length_replicate] at len
  have row {X : Type} [Fintype X] (a : X → ℚ) (h : (table rational a).length ≤ N) :
      ∀ i, Small N (a i) := fun i => scalar ((table_le rational a i).trans h)
  have mat {X : Type} [Fintype X] (a : X → V → ℚ)
      (h : (table (table rational) a).length ≤ N) : ∀ i j, Small N (a i j) :=
    fun i => row _ ((table_le _ a i).trans h)
  change Fintype.card K ≤ N ∧ Fintype.card V ≤ N ∧ Fintype.card J ≤ N ∧ P.Fits N ∧ S.Fits N
  refine ⟨by omega,by omega,by omega,
    ⟨mat (fun i => P.A i) (by omega),row P.rhs (by omega)⟩,
    ⟨mat (fun i => S.R i) (by omega),row S.c (by omega),scalar (by omega),mat S.B (by omega),
      row S.a (by omega),row S.d (by omega),row S.lo (by omega),row S.hi (by omega)⟩⟩

end Minlp.RecourseWork.Binary
