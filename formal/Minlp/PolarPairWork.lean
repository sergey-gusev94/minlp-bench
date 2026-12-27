module

public import Minlp.MergeWork
public import Minlp.PolarPairsSafety
public import Mathlib.Data.List.Lex
public import Mathlib.Order.Prod.Lex.Basic

@[expose] public section

/-!
# Recognition and separation work for polar pairs

The graph is an indexed table of simplified nodes, with one reference
per child. A scan visits every node. Products also inspect their immediate
children and at most nine coefficients of a referenced affine angle.
The ninth slot detects oversized keys, even on a shared angle of high
degree. Sorting by key and then by function makes the cosine-to-sine
transition unique within each group.

The costs are for indexed reads, list steps, bounded records and scalar
operations. They exclude solver preprocessing and LP solves.
-/

noncomputable section
namespace Minlp.PolarPairs.Work

open List
open scoped Classical

/-- Local prices are measured in units of one list operation. The two
bounded record prices cover a local normalization on at most three
scale indices and nine inspected coefficients, and a key comparison on
at most three scale indices and eight retained coefficients. -/
structure Prices where
  node : ℕ
  child : ℕ
  normalize : ℕ
  compare : ℕ
  lookup : ℕ
  scalar : ℕ
  write : ℕ

structure Run (A : Type) where
  val : A
  work : ℕ

variable {I : Type}

inductive Node (I : Type) where
  | variableRef (index : ℕ)
  | affine (offset : ℚ) (coeff : List (ℕ × ℚ))
  | trig (sine : Bool) (arg : I)
  | product (coeff : ℚ) (children : List I)
  | other (children : List I)

def Node.entries : Node I → ℕ
  | .variableRef _ => 0
  | .affine _ cs => cs.length
  | .trig _ _ => 1
  | .product _ xs | .other xs => xs.length

abbrev Key := List ℕ ×ₗ ℚ ×ₗ List (ℕ ×ₗ ℚ)

structure Hit (I : Type) where
  id : I
  key : Key
  sine : Bool
  orientation : ℚ
  weight : ℚ

structure Factors (I : Type) where
  vars : List ℕ
  trigs : List (Bool × I)
  bad : Bool

variable (c : Prices) (G : I → Node I)

/-- Classify each child, keeping a failure flag for every other form. -/
def classify : List I → Run (Factors I)
  | [] => ⟨⟨[],[],false⟩,1⟩
  | i :: l =>
    let r := classify l
    let out := match G i with
      | .variableRef j => {r.val with vars := j :: r.val.vars}
      | .trig b j => {r.val with trigs := (b,j) :: r.val.trigs}
      | _ => {r.val with bad := true}
    ⟨out,r.work + c.child + 2⟩

theorem classify_work (l : List I) :
    (classify c G l).work = 1 + (c.child + 2)*l.length := by
  induction l with
  | nil => simp [classify]
  | cons i l ih => simp only [classify,ih,length_cons,Nat.mul_succ]; omega

theorem classify_length (l : List I) :
    (classify c G l).val.vars.length ≤ l.length := by
  induction l with
  | nil => simp [classify]
  | cons i l ih =>
    rw [classify]
    cases G i <;> simp only [length_cons] <;> omega

/-- The affine list uses solver indices. Duplicate indices are refused.
The first surviving coefficient orients all coefficients and the offset. -/
def angle (v : List ℕ) (a : ℚ) (cs : List (ℕ × ℚ)) : Option (Key × ℚ) :=
  let short := cs.take 9
  let terms := (short.filter (fun p => decide (p.2 ≠ 0))).mergeSort
    (fun p q => decide (p.1 ≤ q.1))
  if short.length ≤ 8 ∧ (terms.map Prod.fst).Nodup then
    match terms with
    | [] => none
    | h :: t =>
      let σ : ℚ := if h.2 < 0 then -1 else 1
      some (toLex (v,toLex (σ*a,(h::t).map fun i => toLex (i.1,σ*i.2))),σ)
  else none

theorem angle_short (v : List ℕ) (a : ℚ) (cs : List (ℕ × ℚ)) {k : Key} {σ : ℚ}
    (h : angle v a cs = some (k,σ)) :
    cs.length ≤ 8 ∧ (ofLex k).1 = v ∧ (ofLex (ofLex k).2).2.length ≤ 8 ∧ (σ = 1 ∨ σ = -1) := by
  unfold angle at h
  dsimp only at h
  split at h
  next cond =>
    rw [List.length_take] at cond
    have le : cs.length ≤ 8 := by omega
    refine ⟨le,?_⟩
    split at h
    · contradiction
    next x t e =>
      have bound : (x :: t).length ≤ 8 := by
        rw [← e,(List.mergeSort_perm _ _).length_eq]
        exact List.length_filter_le _ _ |>.trans (by rw [length_take]; omega)
      cases h
      simp only [ofLex_toLex,List.length_map]
      exact ⟨trivial,bound,by split <;> simp⟩
  contradiction

def angleValue (k : Key) (x : ℕ → ℝ) :=
  let a := ofLex (ofLex k).2
  (a.1 : ℝ) + (a.2.map (fun z => ((ofLex z).2 : ℝ) * x (ofLex z).1)).sum

/-- Sorting by variable and removing exact zeros preserves the affine
angle. The orientation multiplies the constant as well as the linear part. -/
theorem angle_value (v : List ℕ) (a : ℚ) (cs : List (ℕ × ℚ)) {k : Key} {σ : ℚ}
    (h : angle v a cs = some (k,σ)) (x : ℕ → ℝ) :
    angleValue k x = (σ : ℝ) * ((a : ℝ) + (cs.map fun z => (z.2 : ℝ) * x z.1).sum) := by
  have le := (angle_short v a cs h).1
  let value (z : ℕ × ℚ) := (z.2 : ℝ) * x z.1
  have zeros (l : List (ℕ × ℚ)) :
      ((l.filter (fun p => decide (p.2 ≠ 0))).map value).sum = (l.map value).sum := by
    induction l with
    | nil => simp
    | cons p l ih =>
      by_cases e : p.2 = 0
      · simp only [filter_cons,e,ne_eq,not_true_eq_false,decide_false,Bool.false_eq_true,
          ↓reduceIte,map_cons,sum_cons,ih]
        simp [value,e]
      simp only [filter_cons,decide_eq_true e,↓reduceIte,map_cons,sum_cons,ih]
  unfold angle at h
  dsimp only at h
  rw [List.take_of_length_le (by omega : cs.length ≤ 9)] at h
  split at h
  next =>
    split at h
    · contradiction
    next p l eq =>
      have same : ((p::l).map value).sum = (cs.map value).sum := by
        rw [← eq,((List.mergeSort_perm _ _).map value).sum_eq,zeros]
      cases h
      change angleValue _ x = _ * ((a : ℝ) + (cs.map value).sum)
      rw [← same]
      simp only [angleValue,ofLex_toLex,Rat.cast_mul,List.map_map,Function.comp_def,
        value,mul_assoc,List.sum_map_mul_left,mul_add]
  contradiction

def candidate (i : I) (α : ℚ) (f : Factors I) : Option (Hit I) :=
  let n := f.vars.length
  if α ≠ 0 ∧ !f.bad ∧ 1 ≤ n ∧ n ≤ 3 then
    if f.vars.Nodup then
      match f.trigs with
      | [(b,j)] =>
        let v := f.vars.mergeSort
        let arg := match G j with
          | .variableRef k => angle v 0 [(k,1)]
          | .affine a xs => angle v a xs
          | _ => none
        arg.map fun u => ⟨i,u.1,b,u.2,α⟩
      | _ => none
    else none
  else none

/-- Only bounded inputs reach the local key routine. Lengths may be
computed by traversals, so even rejected long products pay for a scan. -/
def inspect (i : I) : Run (Option (Hit I)) :=
  match G i with
  | .product α xs =>
    let f := classify c G xs
    ⟨candidate G i α f.val,c.node + f.work + f.val.vars.length + c.normalize + 1⟩
  | _ => ⟨none,c.node⟩

def scan : List I → Run (List (Hit I))
  | [] => ⟨[],1⟩
  | i :: is =>
    let h := inspect c G i
    let r := scan is
    ⟨match h.val with | none => r.val | some t => t :: r.val, h.work + 2 + r.work⟩

def size : List I → ℕ
  | [] => 0
  | i :: is => 1 + (G i).entries + size is

theorem scan_spec (l : List I) (x : Hit I) :
    x ∈ (scan c G l).val ↔ ∃ i ∈ l, (inspect c G i).val = some x := by
  induction l with
  | nil => simp [scan]
  | cons i l ih =>
    simp only [scan,List.mem_cons,exists_eq_or_imp]
    cases e : (inspect c G i).val <;> simp [ih,eq_comm]

def recordCost := c.node + c.child + c.normalize + 7

theorem scan_bound (l : List I) :
    (scan c G l).val.length ≤ size G l ∧ (scan c G l).work ≤ 1 + recordCost c * size G l := by
  induction l with
  | nil => simp [scan,size]
  | cons i is ih =>
    have h : (inspect c G i).work + 2 ≤ recordCost c * (1+(G i).entries) := by
      unfold inspect
      cases G i <;> simp only [recordCost,Node.entries,classify_work,Nat.mul_add,
        Nat.add_mul,Nat.mul_one] <;> try nlinarith
      rename_i α xs
      nlinarith [classify_length c G xs]
    simp only [scan,size,Nat.mul_add]
    cases (inspect c G i).val <;> simp only [List.length_cons] <;>
      constructor <;> nlinarith

def BoundedKey (x : Hit I) :=
  1 ≤ (ofLex x.key).1.length ∧ (ofLex x.key).1.length ≤ 3 ∧
    (ofLex (ofLex x.key).2).2.length ≤ 8 ∧ (x.orientation = 1 ∨ x.orientation = -1)

private theorem candidate_bound (i : I) (α : ℚ) (f : Factors I)
    (x : Hit I) (h : candidate G i α f = some x) : BoundedKey x := by
  unfold candidate at h
  dsimp only at h
  split at h
  next hc =>
    split at h <;> [skip; contradiction]
    split at h
    next b j _ =>
      let v := f.vars.mergeSort
      have aux (a : ℚ) (cs : List (ℕ × ℚ)) (e : (angle v a cs).map
          (fun u => (⟨i,u.1,b,u.2,α⟩ : Hit I)) = some x) : BoundedKey x := by
        obtain ⟨⟨k,σ⟩,hk,rfl⟩ := Option.map_eq_some_iff.mp e
        obtain ⟨_,hv,len,hs⟩ := angle_short _ _ _ hk
        have le : (ofLex k).1.length = f.vars.length :=
          (congrArg List.length hv).trans (List.mergeSort_perm _ _).length_eq
        exact ⟨hc.2.2.1.trans le.ge,le.le.trans hc.2.2.2,len,hs⟩
      cases e : G j <;> simp only [e] at h
      all_goals first | contradiction | exact aux _ _ h
    contradiction
  contradiction

theorem scan_keys (l : List I) (x : Hit I) (hx : x ∈ (scan c G l).val) : BoundedKey x := by
  obtain ⟨i,_,e⟩ := (scan_spec c G l x).mp hx
  unfold inspect at e
  split at e
  · exact candidate_bound G i _ _ _ e
  contradiction

def Before (x y : Hit I) : Prop :=
  x.key < y.key ∨ x.key = y.key ∧ x.sine ≤ y.sine

def earlier (x y : Hit I) := decide (Before x y)

def ordered (xs : List (Hit I)) := xs.mergeSort earlier

theorem sorted (xs : List (Hit I)) : (ordered xs).Pairwise Before := by
  have trans (x y z : Hit I) : Before x y → Before y z → Before x z := by
    unfold Before
    grind
  have total (x y : Hit I) : Before x y ∨ Before y x := by
    unfold Before
    grind
  simpa [ordered,earlier] using List.pairwise_mergeSort (le := earlier)
    (by simpa [earlier] using trans) (by simpa [earlier] using total) xs

structure Plan (I : Type) where
  pairs : List Key
  links : List (Hit I × Hit I)

/-- Each adjacency compares the two bounded keys once. Equal functions
produce sharing links. A change from cosine to sine produces a pair. -/
def group : List (Hit I) → Run (Plan I)
  | [] | [_] => ⟨⟨[],[]⟩,1⟩
  | x :: y :: xs =>
    let t := group (y :: xs)
    if x.key = y.key then
      if x.sine = y.sine then
        ⟨{t.val with links := (x,y) :: t.val.links},t.work + c.compare + 5⟩
      else
        ⟨{t.val with pairs := x.key :: t.val.pairs},t.work + c.compare + 5⟩
    else ⟨t.val,t.work + c.compare + 3⟩

def has (xs : List (Hit I)) (k : Key) (b : Bool) :=
  ∃ x ∈ xs, x.key = k ∧ x.sine = b

private theorem has_cons (x : Hit I) (xs : List (Hit I)) (k : Key) (b : Bool) :
    has (x::xs) k b ↔ x.key = k ∧ x.sine = b ∨ has xs k b := by
  simp [has]

private theorem pair_cons (x y : Hit I) (xs : List (Hit I)) (k : Key) :
    k ∈ (group c (x::y::xs)).val.pairs ↔
    x.key = k ∧ x.key = y.key ∧ x.sine ≠ y.sine ∨ k ∈ (group c (y::xs)).val.pairs := by
  rw [group]
  split
  · split <;> simp_all [eq_comm]
  simp_all

private theorem lower {x : Hit I} {xs : List (Hit I)} {k : Key} {b : Bool}
    (h : (x::xs).Pairwise Before) (hp : has (x::xs) k b) :
    x.key < k ∨ x.key = k ∧ x.sine ≤ b := by
  obtain ⟨y,hy,rfl,rfl⟩ := hp
  rcases List.mem_cons.mp hy with rfl | hy
  · exact .inr ⟨rfl,le_rfl⟩
  exact (List.pairwise_cons.mp h).1 y hy

theorem group_exact (xs : List (Hit I)) (ord : xs.Pairwise Before) (k : Key) :
    k ∈ (group c xs).val.pairs ↔ has xs k false ∧ has xs k true := by
  induction xs with
  | nil => simp [group,has]
  | cons x xs ih =>
    cases xs with
    | nil => simp [group,has]; grind
    | cons y ys =>
      have ho := List.pairwise_cons.mp ord
      have xy := ho.1 y (by simp)
      have start (b : Bool) (h : has (y :: ys) k b) :
          x.key < k ∨ x.key = k ∧ x.sine ≤ b := by
        obtain ⟨z,hz,rfl,rfl⟩ := h
        exact ho.1 _ hz
      have head := @lower I y ys k true ho.2
      have mid (h : y.key = k) (b : Bool) (e : y.sine = b) : has (y::ys) k b :=
        ⟨_,by simp,h,e⟩
      rw [pair_cons,ih ho.2,has_cons x,has_cons x]
      unfold Before at xy
      specialize start false
      have bad : ¬ (true ≤ false) := by decide
      have mc := fun h => mid h false
      have ms := fun h => mid h true
      cases hx : x.sine <;> cases hy : y.sine <;> grind

theorem group_nodup (xs : List (Hit I)) (ord : xs.Pairwise Before) :
    (group c xs).val.pairs.Nodup := by
  induction xs with
  | nil => simp [group]
  | cons x xs ih =>
    cases xs with
    | nil => simp [group]
    | cons y ys =>
      have ho := List.pairwise_cons.mp ord
      have xy := ho.1 y (by simp)
      have nd := ih ho.2
      rw [group]
      split
      · split
        · exact nd
        refine List.nodup_cons.mpr ⟨fun h => ?_,nd⟩
        have left := (group_exact c _ ho.2 _).mp h
        have e := lower ho.2 left.1
        unfold Before at xy
        have bad : ¬ (true ≤ false) := by decide
        cases hx : x.sine <;> cases hy : y.sine <;> grind
      exact nd

theorem group_bound (xs : List (Hit I)) :
    let r := group c xs
    r.val.pairs.length + r.val.links.length ≤ xs.length ∧
      r.work ≤ 1 + (c.compare + 5) * xs.length := by
  induction xs with
  | nil => simp [group]
  | cons x xs ih =>
    cases xs with
    | nil => simp [group]
    | cons y ys =>
      simp only [group] at *
      split <;> [split; skip] <;>
        simp only [List.length_cons,Nat.mul_succ] at * <;> constructor <;> omega

section Recognition

variable [Fintype I]

def graphSize := Fintype.card I + ∑ i, (G i).entries

theorem table_size : size G Finset.univ.toList = graphSize G := by
  have h (l : List I) : size G l = l.length + (l.map fun i => (G i).entries).sum := by
    induction l with
    | nil => rfl
    | cons i l ih =>
      simp only [size,ih,length_cons,map_cons,sum_cons]
      omega
  simp [graphSize,h,Finset.sum_map_toList]

def recognize : Run (Plan I) :=
  let s := scan c G Finset.univ.toList
  let p := group c (ordered s.val)
  ⟨p.val,s.work + MergeWork.time earlier s.val c.compare + p.work⟩

/-- A key is returned exactly once if its graph records include both
functions, regardless of multiplicities and orientations. -/
theorem recognize_exact (k : Key) :
    (recognize c G).val.pairs.Nodup ∧
    (k ∈ (recognize c G).val.pairs ↔ ∀ b : Bool, ∃ i x,
      (inspect c G i).val = some x ∧ x.key = k ∧ x.sine = b) := by
  let xs := (scan c G Finset.univ.toList).val
  refine ⟨group_nodup c (ordered xs) (sorted xs),?_⟩
  have h (b) : has (ordered xs) k b ↔ ∃ i x,
      (inspect c G i).val = some x ∧ x.key = k ∧ x.sine = b := by
    simp only [has,ordered,(List.mergeSort_perm xs earlier).mem_iff,xs,scan_spec,
      Finset.mem_toList,Finset.mem_univ,true_and]
    constructor
    · rintro ⟨x,⟨i,hi⟩,hx⟩
      exact ⟨i,x,hi,hx⟩
    rintro ⟨i,x,hi,hx⟩
    exact ⟨x,⟨i,hi⟩,hx⟩
  rw [Bool.forall_bool,← h,← h]
  exact group_exact c (ordered xs) (sorted xs) k

def recogBound (N : ℕ) :=
  (c.compare+12)*(N*Nat.clog 2 N) + (recordCost c+c.compare+7)*N + 3

/-- The two linear scans and the cost of the actual merge choices. -/
theorem recognition_work :
    (recognize c G).work ≤ recogBound c (graphSize G) ∧
    (recognize c G).val.pairs.length + (recognize c G).val.links.length ≤ graphSize G := by
  let xs := (scan c G Finset.univ.toList).val
  have h := scan_bound c G Finset.univ.toList
  rw [table_size] at h
  have le : xs.length ≤ graphSize G := h.1
  have g := group_bound c (ordered xs)
  have e : (ordered xs).length = xs.length := (List.mergeSort_perm _ _).length_eq
  have sort := MergeWork.time_le earlier xs c.compare
  have a := Nat.mul_le_mul_left (c.compare+12)
    (Nat.mul_le_mul le (Nat.clog_mono_right 2 le))
  have b := Nat.mul_le_mul_left (c.compare+5) (e.le.trans le)
  refine ⟨?_,g.1.trans (e.le.trans le)⟩
  change (scan c G Finset.univ.toList).work + MergeWork.time earlier xs c.compare +
    (group c (ordered xs)).work ≤ _
  unfold recogBound
  linarith only [h.2,g.2,sort,a,b,le]

end Recognition

/-! ## One support pass -/

instance : Monad Run where
  pure a := ⟨a,0⟩
  bind a f := let t := f a.val
              ⟨t.val,a.work + t.work⟩

def op {A : Type} (x : A) : Run A := ⟨x,c.scalar⟩

structure Point where
  p : ℝ
  q : ℝ
  u : ℝ
  v : ℝ
  allowance : ℝ
  threshold : ℝ

structure Grid where
  i : ℤ
  j : ℤ
  k : ℤ

def dyadic (a : ℤ) : ℝ := (a : ℝ)/2^16

def coordinate (x n : ℝ) : Run ℤ := do
  let t ← op c (x/n)
  let scaled ← op c (2^16*t)
  op c (if scaled < 0 then ⌈scaled⌉ else ⌊scaled⌋)

/-- A zero direction uses the zero grid vector. -/
def normalize (x y z n : ℝ) : Run Grid := do
  let zero ← op c (decide (n = 0))
  if zero then return ⟨0,0,0⟩
  else
    let i ← coordinate c x n
    let j ← coordinate c y n
    let k ← coordinate c z n
    return ⟨i,j,k⟩

private theorem norm_work (x y z n : ℝ) : (normalize c x y z n).work ≤ 10*c.scalar := by
  by_cases h : n = 0 <;>
    simp only [normalize,coordinate,Bind.bind,op,Pure.pure,decide_eq_true_eq,h,↓reduceIte] <;> omega

def propose (P : Point) : Run Grid := do
  let x ← op c (2*P.p)
  let y ← op c (2*P.q)
  let z ← op c (P.u-P.v)
  let xx ← op c (x^2)
  let yy ← op c (y^2)
  let zz ← op c (z^2)
  let d ← op c (xx+yy)
  let e ← op c (d+zz)
  let n ← op c (Real.sqrt e)
  normalize c x y z n

def check (P : Point) (g : Grid) : Run Bool := do
  let ii ← op c (g.i^2)
  let jj ← op c (g.j^2)
  let kk ← op c (g.k^2)
  let ij ← op c (ii+jj)
  let norm ← op c (ij+kk)
  let ok ← op c (decide (norm ≤ 2^32))
  let a ← op c (dyadic g.i)
  let b ← op c (dyadic g.j)
  let d ← op c (dyadic g.k)
  let aa ← op c (2*a)
  let bb ← op c (2*b)
  let u ← op c (d-1)
  let v ← op c (d+1)
  let t₁ ← op c (aa*P.p)
  let t₂ ← op c (bb*P.q)
  let t₃ ← op c (u*P.u)
  let t₄ ← op c (v*P.v)
  let t ← op c (t₁+t₂)
  let w ← op c (t+t₃)
  let residual ← op c (w-t₄)
  let rhs ← op c (P.allowance+P.threshold)
  let violated ← op c (decide (rhs < residual))
  op c (ok && violated)

/-- The support is checked independently of how its direction was proposed. -/
theorem check_sound (P : Point) (g : Grid) (h : (check c P g).val = true) :
    UnitBall (dyadic g.i) (dyadic g.j) (dyadic g.k) ∧
    P.allowance + P.threshold < row (dyadic g.i) (dyadic g.j) (dyadic g.k) P.p P.q P.u P.v := by
  change (decide (g.i^2+g.j^2+g.k^2 ≤ 2^32) && decide (P.allowance + P.threshold <
    row (dyadic g.i) (dyadic g.j) (dyadic g.k) P.p P.q P.u P.v)) = true at h
  obtain ⟨hd,hv⟩ := Bool.and_eq_true_iff.mp h
  exact ⟨grid _ _ _ (of_decide_eq_true hd),of_decide_eq_true hv⟩

/-- A scalar primitive includes a square, a square root, a comparison, a
dyadic conversion or a truncation toward zero. -/
theorem support_work (P : Point) (g : Grid) :
    (propose c P).work ≤ 19*c.scalar ∧ (check c P g).work = 23*c.scalar := by
  constructor
  · simp only [propose,Bind.bind,op]
    have h := norm_work c (2*P.p) (2*P.q) (P.u-P.v)
      (Real.sqrt ((2*P.p)^2 + (2*P.q)^2 + (P.u-P.v)^2))
    omega
  simp only [check,Bind.bind,op]
  omega

/-- A signed one-factor support uses the same test with equal diagonal
entries and the allowance and tolerance doubled. -/
theorem single_scale (a b d p q t ρ ε : ℝ) :
    2*ρ + 2*ε < row a b d p q t t ↔ ρ + ε < a*p+b*q-t := by
  unfold row
  constructor <;> intro h <;> linarith

variable (point : Key → Option Point)

/-- A missing or ineligible carrier gives no candidate. -/
def attempt (k : Key) : Run (Option Grid) :=
  match point k with
  | none => ⟨none,c.lookup + 1⟩
  | some P =>
    let t := propose c P
    let b := check c P t.val
    ⟨if b.val then some t.val else none,c.lookup + t.work + b.work + 2⟩

def pairCost := c.lookup + 42*c.scalar + 4

theorem attempt_bound (k : Key) : (attempt c point k).work + 2 ≤ pairCost c := by
  unfold attempt pairCost
  cases point k with
  | none => simp; omega
  | some p =>
    have h := support_work c p (propose c p).val
    dsimp only
    omega

/-- Only the selected rows are written. The scan stops as soon as it has
filled the quota, even if more candidates would pass. -/
def pass : ℕ → List Key → Run (List (Key × Grid))
  | 0, _ | _, [] => ⟨[],1⟩
  | q+1, k :: ks =>
    let t := attempt c point k
    match t.val with
    | none =>
      let tail := pass (q+1) ks
      ⟨tail.val,t.work + 2 + tail.work⟩
    | some g =>
      let tail := pass q ks
      ⟨(k,g) :: tail.val,t.work + 2 + c.write + tail.work⟩

theorem pass_take (q : ℕ) (ks : List Key) :
    (pass c point q ks).val =
      (ks.filterMap fun k => (attempt c point k).val.map (k,·)).take q := by
  induction ks generalizing q with
  | nil => cases q <;> simp [pass]
  | cons k ks ih =>
    cases q with
    | zero => simp [pass]
    | succ q =>
      rw [pass]
      cases h : (attempt c point k).val <;> simp [h,ih]

theorem pass_sound {q : ℕ} {ks : List Key} {k : Key} {g : Grid}
    (h : (k,g) ∈ (pass c point q ks).val) :
    k ∈ ks ∧ UnitBall (dyadic g.i) (dyadic g.j) (dyadic g.k) ∧
    ∃ P, point k = some P ∧ P.allowance + P.threshold <
      row (dyadic g.i) (dyadic g.j) (dyadic g.k) P.p P.q P.u P.v := by
  rw [pass_take] at h
  obtain ⟨j,hj,he⟩ := List.mem_filterMap.mp (List.mem_of_mem_take h)
  obtain ⟨a,ha,e⟩ := Option.map_eq_some_iff.mp he
  obtain ⟨rfl,rfl⟩ := Prod.mk.inj e
  unfold attempt at ha
  cases hp : point j with
  | none => rw [hp] at ha; contradiction
  | some P =>
    rw [hp] at ha
    dsimp only at ha
    split at ha
    next ok =>
      cases ha
      have t := check_sound c P _ ok
      exact ⟨hj,t.1,P,rfl,t.2⟩
    contradiction

theorem pass_bound (q : ℕ) (ks : List Key) :
    let r := pass c point q ks
    r.val.length ≤ min q ks.length ∧
    r.work ≤ 1 + pairCost c * ks.length + c.write * r.val.length := by
  constructor
  · rw [pass_take,length_take]
    exact min_le_min le_rfl (List.length_filterMap_le _ _)
  induction ks generalizing q with
  | nil => cases q <;> simp [pass]
  | cons k ks ih =>
    cases q with
    | zero => simp [pass]
    | succ q =>
      have h := attempt_bound c point k
      rw [pass,length_cons,Nat.mul_succ]
      cases (attempt c point k).val with
      | none =>
        have t := ih (q+1)
        dsimp only
        omega
      | some g =>
        have t := ih q
        simp only [length_cons,Nat.mul_succ]
        omega

/-- The number of accepted rows is charged separately from the scan,
which may have to visit every pair even with a small row cap. -/
theorem separation_work [Fintype I] (q : ℕ) :
    let pairs := (recognize c G).val.pairs
    let r := pass c point q pairs
    r.val.length ≤ min q pairs.length ∧
    r.work ≤ 1 + pairCost c * graphSize G + c.write * q := by
  have h := pass_bound c point q (recognize c G).val.pairs
  have bound := (recognition_work c G).2
  exact ⟨h.1,h.2.trans (Nat.add_le_add
    (Nat.add_le_add le_rfl (Nat.mul_le_mul_left _ (le_trans (Nat.le_add_right _ _) bound)))
    (Nat.mul_le_mul_left _ (h.1.trans (min_le_left _ _))))⟩

end Minlp.PolarPairs.Work
