module

public import Minlp.AllocationWorkModel

@[expose] public section

/-!
# Exact work in a finite fiber

The inputs are sparse expressions and a sequence of substitutions and
row tests for each assignment. Each stored numerator and denominator
must fit in b+1 bits. The evaluator checks every arithmetic result,
including the squares used to evaluate a binary exponent. It can stop
on a pole or an overflow. A failed row test instead skips just one point.

The trace uses the schoolbook charges of RationalElimination. It counts
rational arithmetic, comparisons, reads, writes and tests of exponent
digits. The construction of the substitution order and storage
management are separate from the arithmetic measured here.
-/

noncomputable section
namespace Minlp.FiniteImages.Work
open RationalElimination BorderedZ
open AllocationWork (Budget)

variable {b n m H : ℕ} {α β I : Type*}

/-- The inner option used by the search will separately record whether
a point is feasible. This outer option is a refusal. -/
abbrev Attempt (α : Type*) := Run (Option α)

def give (a : α) (h : ℕ) : Attempt α := ⟨some a, [h]⟩

def chain (a : Attempt α) (k : α → Attempt β) : Attempt β :=
  match a.result with
  | none => ⟨none,a.trace⟩
  | some x => (k x).prepend a.trace

theorem chain_some {a : Attempt α} {k : α → Attempt β} {z : β}
    (h : (chain a k).result = some z) :
    ∃ x, a.result = some x ∧ (k x).result = some z := by
  unfold chain at h
  split at h
  · contradiction
  · exact ⟨_,by assumption,h⟩

theorem chain_budget {a : Attempt α} {k : α → Attempt β}
    (ha : Budget n H a.trace) (hk : ∀ x, Budget m H (k x).trace) :
    Budget (n+m) H (chain a k).trace := by
  unfold chain
  split
  · exact ha.mono (Nat.le_add_right ..) le_rfl
  · exact ha.append (hk _)

theorem give_budget (x : α) {h : ℕ} (hh : h ≤ H) :
    Budget 1 H (give x h).trace :=
  ⟨le_rfl, by simpa [give] using hh⟩

def fits (b : ℕ) (q : ℚ) := max q.num.natAbs q.den < 2^(b+1)

instance (b : ℕ) (q : ℚ) : Decidable (fits b q) := by unfold fits; infer_instance

abbrev Word (b : ℕ) := { q : ℚ // fits b q }

def one (b : ℕ) : Word b := ⟨1, by simp [fits]⟩

def limit (b : ℕ) := 2*(b+1)+1

theorem word_width (x : Word b) : width x.val ≤ b+1 :=
  Nat.clog_le_of_le_pow (le_of_lt x.property)

theorem word_limit (x : Word b) : width x.val ≤ limit b :=
  (word_width x).trans (by unfold limit; omega)

def operandOK (op : Arithmetic) (y : ℚ) : Bool :=
  match op with
  | .div => decide (y ≠ 0)
  | _ => true

/-- Check the divisor and the two reduced parts. The same upper bound
also charges the attempted operation if a divisor test stops it. -/
def compute (op : Arithmetic) (x y : Word b) : Attempt (Word b) :=
  let z := op.eval x.val y.val
  let test := max (b+1) (width z)
  ⟨if operandOK op y.val then if h : fits b z then some ⟨z,h⟩ else none else none,
    [width y.val,max (width x.val) (width y.val),test,test]⟩

theorem compute_spec (op : Arithmetic) (x y z : Word b) :
    (compute op x y).result = some z ↔
    operandOK op y.val = true ∧ z.val = op.eval x.val y.val := by
  unfold compute
  dsimp only
  split
  · split
    · rename_i ho _
      simp only [ho,true_and,Option.some.injEq,Subtype.ext_iff]
      exact eq_comm
    · rename_i hn
      have : z.val ≠ op.eval x.val y.val :=
        fun h => hn (h ▸ z.property)
      simp [this]
  · simp_all

theorem compute_budget (op : Arithmetic) (x y : Word b) :
    Budget 4 (limit b) (compute op x y).trace := by
  have hx := width_iff.mp (word_width x)
  have hy := width_iff.mp (word_width y)
  have hz : Small (limit b) (op.eval x.val y.val) := by
    cases op
    · exact (hx.add hy).mono (by unfold limit; omega)
    · exact (hx.sub hy).mono (by unfold limit; omega)
    · exact (hx.mul hy).mono (by unfold limit; omega)
    · exact (hx.div hy).mono (by unfold limit; omega)
  have h : b+1 ≤ limit b := by unfold limit; omega
  refine ⟨le_rfl, ?_⟩
  simp [compute,word_limit x,word_limit y,width_le hz,h]

/-- Least significant digit first. -/
def exponent : List Bool → ℕ
  | [] => 0
  | d :: ds => 2*exponent ds + d.toNat

def power (x : Word b) : List Bool → Attempt (Word b)
  | [] => give (one b) 0
  | d :: ds =>
    (chain (power x ds) fun a =>
      chain (compute .mul a a) fun sq =>
        if d then compute .mul sq x else give sq (width sq.val)).prepend [0]

theorem power_spec (x y : Word b) (ds : List Bool)
    (h : (power x ds).result = some y) :
    y.val = x.val ^ exponent ds := by
  induction ds generalizing y with
  | nil =>
    simp [power,give] at h
    subst y
    simp [one,exponent]
  | cons d ds ih =>
    rw [power] at h
    obtain ⟨a,ha,ht⟩ := chain_some h
    obtain ⟨sq,hs,hz⟩ := chain_some ht
    have he := ((compute_spec _ _ _ _).mp hs).2
    rw [ih a ha] at he
    cases d
    · change some sq = some y at hz
      obtain rfl := Option.some.inj hz
      simpa [Arithmetic.eval,exponent,pow_mul,mul_comm (2 : ℕ),pow_two] using he
    · have hv := ((compute_spec .mul sq x y).mp hz).2
      rw [he] at hv
      simpa [Arithmetic.eval,exponent,pow_succ,pow_mul,mul_comm (2 : ℕ),pow_two] using hv

theorem power_budget (x : Word b) (ds : List Bool) :
    Budget (9*ds.length+1) (limit b) (power x ds).trace := by
  induction ds with
  | nil => exact give_budget _ (Nat.zero_le _)
  | cons d ds ih =>
    rw [power,List.length_cons]
    have hd (a : Word b) : Budget 4 (limit b)
        (if d then compute .mul a x else give a (width a.val)).trace := by
      split
      · exact compute_budget _ _ _
      · exact (give_budget _ (word_limit _)).mono (by decide : 1 ≤ 4) le_rfl
    have hh (a : Word b) := chain_budget (compute_budget .mul a a) hd
    exact ((chain_budget ih hh).cons (Nat.zero_le _)).mono (by omega) le_rfl

def signed (x : Word b) (neg : Bool) (ds : List Bool) : Attempt (Word b) :=
  (chain (power x ds) fun z =>
    if neg then compute .div (one b) z else give z (width z.val)).prepend [0]

theorem signed_spec (x y : Word b) (neg : Bool) (ds : List Bool)
    (h : (signed x neg ds).result = some y) :
    (neg = true → x.val ^ exponent ds ≠ 0) ∧
    y.val = if neg then 1 / x.val ^ exponent ds else x.val ^ exponent ds := by
  unfold signed at h
  obtain ⟨a,ha,hz⟩ := chain_some h
  have hv := power_spec x a ds ha
  cases neg
  · change some a = some y at hz
    obtain rfl := Option.some.inj hz
    simp [hv]
  · simpa only [operandOK,Arithmetic.eval,one,hv,decide_eq_true_iff,ite_true,true_implies] using ((compute_spec .div (one b) a y).mp hz)

theorem signed_budget (x : Word b) (neg : Bool) (ds : List Bool) :
    Budget (9*ds.length+6) (limit b) (signed x neg ds).trace := by
  have hk (z : Word b) : Budget 4 (limit b)
      (if neg then compute .div (one b) z else give z (width z.val)).trace := by
    split
    · exact compute_budget _ _ _
    · exact (give_budget _ (word_limit _)).mono (by decide : 1 ≤ 4) le_rfl
  exact (chain_budget (power_budget x ds) hk).cons (Nat.zero_le _)

/-- A Laurent sum can be written directly as sums of products of powers.
Division also allows substitutions obtained from affine rows. -/
inductive Expr (I : Type*) (b : ℕ) where
  | reg (i : I)
  | lit (q : Word b)
  | pair (op : Arithmetic) (e f : Expr I b)
  | pow (e : Expr I b) (neg : Bool) (digits : List Bool)

namespace Expr

def size : Expr I b → ℕ
  | .reg _ | .lit _ => 1
  | .pair _ e f => e.size + f.size + 1
  | .pow e _ ds => e.size + ds.length + 1

def eval (x : I → ℚ) : Expr I b → ℚ
  | .reg i => x i
  | .lit q => q.val
  | .pair op e f => op.eval (e.eval x) (f.eval x)
  | .pow e neg ds =>
    let v := e.eval x ^ exponent ds
    if neg then 1 / v else v

def defined (x : I → ℚ) : Expr I b → Prop
  | .reg _ | .lit _ => True
  | .pair op e f => e.defined x ∧ f.defined x ∧ operandOK op (f.eval x) = true
  | .pow e neg ds => e.defined x ∧ (neg = true → e.eval x ^ exponent ds ≠ 0)

def run (x : I → Word b) : Expr I b → Attempt (Word b)
  | .reg i => give (x i) (width (x i).val)
  | .lit q => give q (width q.val)
  | .pair op e f =>
    chain (e.run x) fun a => chain (f.run x) fun c => compute op a c
  | .pow e neg ds => chain (e.run x) fun a => signed a neg ds

theorem sound {x : I → Word b} {e : Expr I b} {z : Word b}
    (h : (e.run x).result = some z) :
    e.defined (fun i => (x i).val) ∧ z.val = e.eval (fun i => (x i).val) := by
  induction e generalizing z with
  | reg i =>
    change some (x i) = some z at h
    rw [← Option.some.inj h]
    exact ⟨trivial,rfl⟩
  | lit q =>
    change some q = some z at h
    rw [← Option.some.inj h]
    exact ⟨trivial,rfl⟩
  | pair op e f he hf =>
    rw [run] at h
    obtain ⟨a,ha,h'⟩ := chain_some h
    obtain ⟨c,hc,hz⟩ := chain_some h'
    obtain ⟨de,va⟩ := he ha
    obtain ⟨df,vc⟩ := hf hc
    obtain ⟨ok,vz⟩ := (compute_spec _ _ _ _).mp hz
    rw [va,vc] at vz
    rw [vc] at ok
    exact ⟨⟨de,df,ok⟩,vz⟩
  | pow e neg ds he =>
    rw [run] at h
    obtain ⟨a,ha,hz⟩ := chain_some h
    obtain ⟨de,va⟩ := he ha
    obtain ⟨ok,vz⟩ := signed_spec a z neg ds hz
    rw [va] at ok vz
    exact ⟨⟨de,ok⟩,vz⟩

theorem budget (x : I → Word b) (e : Expr I b) :
    Budget (9*e.size) (limit b) (e.run x).trace := by
  induction e with
  | reg i =>
    exact (give_budget (x i) (word_limit _)).mono (by simp [size]) le_rfl
  | lit q =>
    exact (give_budget q (word_limit _)).mono (by simp [size]) le_rfl
  | pair op e f he hf =>
    exact (chain_budget he fun a => chain_budget hf (compute_budget op a)).mono
      (by rw [size]; omega) le_rfl
  | pow e neg ds he =>
    exact (chain_budget he fun a => signed_budget a neg ds).mono
      (by rw [size]; omega) le_rfl

end Expr

/-- A store may use the results of previous stores, so repeated lifts
do not require expanding the earlier expressions. A test requires its
residual to be nonpositive. The last instruction evaluates the objective. -/
inductive Plan (I : Type*) (b : ℕ) where
  | finish (cost : Expr I b)
  | store (i : I) (e : Expr I b) (rest : Plan I b)
  | test (e : Expr I b) (rest : Plan I b)

namespace Plan
variable [DecidableEq I]

def size : Plan I b → ℕ
  | .finish e => e.size + 1
  | .store _ e p | .test e p => e.size + p.size + 1

def eval (x : I → ℚ) : Plan I b → Option ℚ
  | .finish e => some (e.eval x)
  | .store i e p => p.eval (Function.update x i (e.eval x))
  | .test e p => if e.eval x ≤ 0 then p.eval x else none

def defined (x : I → ℚ) : Plan I b → Prop
  | .finish e => e.defined x
  | .store i e p => e.defined x ∧ p.defined (Function.update x i (e.eval x))
  | .test e p => e.defined x ∧ (e.eval x ≤ 0 → p.defined x)

def run (x : I → Word b) : Plan I b → Attempt (Option (Word b))
  | .finish e => chain (e.run x) fun a => give (some a) (width a.val)
  | .store i e p => chain (e.run x) fun a =>
    (p.run (Function.update x i a)).prepend [width a.val]
  | .test e p => chain (e.run x) fun a =>
    if a.val ≤ 0 then (p.run x).prepend [width a.val] else give none (width a.val)

theorem sound {x : I → Word b} {p : Plan I b} {z : Option (Word b)}
    (h : (p.run x).result = some z) :
    p.defined (fun i => (x i).val) ∧ z.map Subtype.val = p.eval (fun i => (x i).val) := by
  induction p generalizing x with
  | finish e =>
    rw [run] at h
    obtain ⟨a,ha,hz⟩ := chain_some h
    obtain ⟨de,va⟩ := Expr.sound ha
    change some (some a) = some z at hz
    rw [← Option.some.inj hz]
    exact ⟨de,congrArg some va⟩
  | store i e p ih =>
    rw [run] at h
    obtain ⟨a,ha,hz⟩ := chain_some h
    obtain ⟨de,va⟩ := Expr.sound ha
    have hx : (fun j => (Function.update x i a j).val) =
        Function.update (fun j => (x j).val) i (e.eval (fun j => (x j).val)) := by
      funext j
      by_cases hij : j = i <;> simp [hij,va]
    have hh := ih (x := Function.update x i a) hz
    rw [hx] at hh
    exact ⟨⟨de,hh.1⟩,hh.2⟩
  | test e p ih =>
    rw [run] at h
    obtain ⟨a,ha,hz⟩ := chain_some h
    obtain ⟨de,va⟩ := Expr.sound ha
    rw [defined,eval,← va]
    split at hz
    · rename_i hv
      rw [ite_eq_left hv]
      have hh := ih (x := x) hz
      exact ⟨⟨de,fun _ => hh.1⟩,hh.2⟩
    · rename_i hv
      rw [ite_eq_right hv]
      change some none = some z at hz
      rw [← Option.some.inj hz]
      exact ⟨⟨de,fun h' => False.elim (hv h')⟩,rfl⟩

theorem budget (x : I → Word b) (p : Plan I b) :
    Budget (9*p.size) (limit b) (p.run x).trace := by
  induction p generalizing x with
  | finish e =>
    exact (chain_budget (e.budget x) fun a => give_budget (some a) (word_limit a)).mono
      (by rw [size]; omega) le_rfl
  | store i e p ih =>
    exact (chain_budget (e.budget x) fun a =>
      (ih (Function.update x i a)).cons (word_limit a)).mono (by rw [size]; omega) le_rfl
  | test e p ih =>
    have hk (a : Word b) : Budget (9*p.size+1) (limit b)
        (if a.val ≤ 0 then (p.run x).prepend [width a.val] else give none (width a.val)).trace := by
      split
      · exact (ih x).cons (word_limit a)
      · exact (give_budget _ (word_limit a)).mono (by omega) le_rfl
    exact (chain_budget (e.budget x) hk).mono (by rw [size]; omega) le_rfl

end Plan

/-- For the affine equality a y + c = r, the store writes (r-c)/a.
A zero a or an out-of-range intermediate causes a refusal. -/
structure Lift (I : Type*) (b : ℕ) where
  i : I
  r : Expr I b
  c : Expr I b
  a : Expr I b

def Lift.formula (s : Lift I b) : Expr I b := .pair .div (.pair .sub s.r s.c) s.a

theorem Lift.exact (s : Lift I b) (x : I → Word b) (y : Word b)
    (h : (s.formula.run x).result = some y) :
    let v := fun i => (x i).val
    s.a.eval v ≠ 0 ∧ s.a.eval v * y.val + s.c.eval v = s.r.eval v := by
  obtain ⟨hd,he⟩ := Expr.sound h
  simp only [formula,Expr.defined,Expr.eval,operandOK,decide_eq_true_iff,Arithmetic.eval] at hd he
  refine ⟨hd.2.2,?_⟩
  rw [he, mul_div_cancel₀ _ hd.2.2, sub_add_cancel]

/-- All required bounds and both sides of equalities can occur among
the residuals. Each entry can use its own order of triangular lifts. -/
def prepare (lifts : List (Lift I b)) (rows : List (Expr I b)) (cost : Expr I b) :=
  lifts.foldr (fun s p => Plan.store s.i s.formula p)
    (rows.foldr Plan.test (.finish cost))

theorem prepare_size {lifts : List (Lift I b)} {rows : List (Expr I b)} {cost : Expr I b}
    (hl : ∀ s ∈ lifts, s.r.size ≤ n ∧ s.c.size ≤ n ∧ s.a.size ≤ n)
    (hr : ∀ e ∈ rows, e.size ≤ n) (hc : cost.size ≤ n) :
    (prepare lifts rows cost).size ≤ (lifts.length + rows.length + 1) * (3*n+3) := by
  induction lifts with
  | nil =>
    induction rows with
    | nil => simp only [prepare,List.foldr_nil,List.length_nil,Plan.size]; omega
    | cons e rows ih =>
      have he := hr e (by simp)
      have h := ih (fun f hf => hr f (List.mem_cons_of_mem _ hf))
      simp only [prepare,List.foldr_cons,List.foldr_nil,List.length_cons,List.length_nil,
        Nat.zero_add,Plan.size] at h ⊢
      rw [Nat.succ_mul]
      omega
  | cons s lifts ih =>
    obtain ⟨ha,hb,hd⟩ := hl s (by simp)
    have h := ih (fun t ht => hl t (List.mem_cons_of_mem _ ht))
    simp only [prepare,List.foldr_cons,List.length_cons,Plan.size,Lift.formula,Expr.size] at h ⊢
    rw [show lifts.length + 1 + rows.length = lifts.length + rows.length + 1 by omega,
      Nat.succ_mul]
    omega

structure Entry (I : Type*) (b : ℕ) where
  point : I → Word b
  plan : Plan I b

variable [DecidableEq I]

def Entry.score (e : Entry I b) := e.plan.eval (fun i => (e.point i).val)

def better : Option (Word b) → Option (Word b) → Option (Word b)
  | none,y => y
  | x,none => x
  | some x,some y => if x.val ≤ y.val then some x else some y

theorem better_spec (x y : Option (Word b)) :
    (better x y = x ∨ better x y = y) ∧
    ∀ v, x = some v ∨ y = some v → ∃ z, better x y = some z ∧ z.val ≤ v.val := by
  cases x <;> cases y <;> simp [better]
  split <;> simp_all <;> intro a ha h <;> rcases h with rfl | rfl <;>
    first | exact le_rfl | assumption | exact le_of_lt (by assumption)

/-- Compare the objective values of all points that pass their tests.
One comparison per point suffices even when both operands are present. -/
def search : List (Entry I b) → Attempt (Option (Word b))
  | [] => give none 0
  | e :: es => chain (e.plan.run e.point) fun x =>
    chain (search es) fun y => give (better x y) (b+1)

theorem search_spec {es : List (Entry I b)} {z : Option (Word b)}
    (h : (search es).result = some z) :
    (∀ v, z = some v → ∃ e ∈ es, e.score = some v.val) ∧
    (∀ e ∈ es, ∀ q, e.score = some q → ∃ v, z = some v ∧ v.val ≤ q) ∧
    (∀ e ∈ es, e.plan.defined (fun i => (e.point i).val)) := by
  induction es generalizing z with
  | nil =>
    change some none = some z at h
    rw [← Option.some.inj h]
    simp
  | cons e es ih =>
    rw [search] at h
    obtain ⟨x,hx,h'⟩ := chain_some h
    obtain ⟨y,hy,hz⟩ := chain_some h'
    change some (better x y) = some z at hz
    obtain rfl := Option.some.inj hz
    obtain ⟨hdef,hscore⟩ := Plan.sound hx
    obtain ⟨mem,dom,safe⟩ := ih hy
    obtain ⟨pick,lower⟩ := better_spec x y
    refine ⟨?_,?_,?_⟩
    · intro v hv
      rcases pick with h | h
      · exact ⟨e,by simp,hscore.symm.trans (by rw [← h,hv]; rfl)⟩
      · obtain ⟨f,hf,hs⟩ := mem v (h.symm.trans hv)
        exact ⟨f,List.mem_cons_of_mem _ hf,hs⟩
    · intro f hf q hq
      rcases List.mem_cons.mp hf with rfl | hf
      · obtain ⟨a,ha,rfl⟩ := Option.map_eq_some_iff.mp (hscore.trans hq)
        exact lower a (Or.inl ha)
      · obtain ⟨a,ha,hq'⟩ := dom f hf q hq
        obtain ⟨v,hv,hle⟩ := lower a (Or.inr ha)
        exact ⟨v,hv,hle.trans hq'⟩
    · intro f hf
      rcases List.mem_cons.mp hf with rfl | hf
      · exact hdef
      · exact safe f hf

theorem search_budget (es : List (Entry I b)) (h : ∀ e ∈ es, e.plan.size ≤ n) :
    Budget (es.length * (9*n+1) + 1) (limit b) (search es).trace := by
  induction es with
  | nil =>
    rw [List.length_nil,Nat.zero_mul]
    exact give_budget _ (Nat.zero_le _)
  | cons e es ih =>
    have he := h e (by simp)
    have hr := ih (fun f hf => h f (List.mem_cons_of_mem _ hf))
    have ht : b+1 ≤ limit b := by unfold limit; omega
    rw [search,List.length_cons,Nat.succ_mul]
    exact (chain_budget (e.plan.budget e.point) fun x =>
      chain_budget hr fun y => give_budget (better x y) ht).mono (by omega) le_rfl

/-- The list can cover A assignments with at most C points per assignment.
C can also include a full scan of the bounded quadratic coordinate.
The bound covers rejected searches as well as completed ones. -/
theorem search_bits {A C : ℕ} (es : List (Entry I b)) (hcount : es.length ≤ A*C)
    (h : ∀ e ∈ es, e.plan.size ≤ n) :
    bitWork (search es).trace ≤ (A*C*(9*n+1)+1) * unitCost (2*(b+1)+1) :=
  ((search_budget es h).mono (Nat.add_le_add_right (Nat.mul_le_mul_right _ hcount) _)
    le_rfl).bits

structure Case (I : Type*) (b : ℕ) where
  point : I → Word b
  lifts : List (Lift I b)
  rows : List (Expr I b)
  cost : Expr I b

def Case.entry (d : Case I b) : Entry I b := ⟨d.point, prepare d.lifts d.rows d.cost⟩

def Case.within (d : Case I b) (n : ℕ) : Prop :=
  d.lifts.length + d.rows.length ≤ n ∧
  (∀ s ∈ d.lifts, s.r.size ≤ n ∧ s.c.size ≤ n ∧ s.a.size ≤ n) ∧
  (∀ e ∈ d.rows, e.size ≤ n) ∧ d.cost.size ≤ n

/-- An alternative exact search for the arithmetic bound. Use one
inner index for an ordinary core assignment, all pairs of partial
assignments for a monomial, or the entire bounded integer domain for
the last quadratic coordinate. The candidate set may omit known poles. -/
theorem scan_bits {as : Finset α} {cs : Finset β} {s : Finset (α × β)}
    (sub : s ⊆ as ×ˢ cs) (data : α × β → Case I b)
    (h : ∀ p ∈ s, (data p).within n) :
    bitWork (search (s.toList.map fun p => (data p).entry)).trace ≤
      (as.card * cs.card * (9*((n+1)*(3*n+3))+1)+1) * unitCost (2*(b+1)+1) := by
  apply search_bits
  · simpa using Finset.card_le_card sub
  · intro e he
    obtain ⟨p,hp,rfl⟩ := List.mem_map.mp he
    obtain ⟨hlen,hl,hr,hc⟩ := h p (Finset.mem_toList.mp hp)
    exact (prepare_size hl hr hc).trans (Nat.mul_le_mul_right _ (Nat.add_le_add_right hlen _))

/-- Even a scan that checks every last coordinate has only a linear
dependence on its numerical bound U. A fixed limit on U is essential
for this alternative to the analytic quadratic search. -/
theorem bounded_fiber_bits {U : ℕ} {as : Finset α} {s : Finset (α × ℤ)}
    (sub : ∀ p ∈ s, p.1 ∈ as ∧ |p.2| ≤ (U : ℤ)) (data : α × ℤ → Case I b)
    (h : ∀ p ∈ s, (data p).within n) :
    bitWork (search (s.toList.map fun p => (data p).entry)).trace ≤
      (as.card * (2*U+1) * (9*((n+1)*(3*n+3))+1)+1) * unitCost (2*(b+1)+1) := by
  have hs : s ⊆ as ×ˢ Finset.Icc (-(U : ℤ)) (U : ℤ) := by
    intro p hp
    exact Finset.mem_product.mpr ⟨(sub p hp).1,Finset.mem_Icc.mpr (abs_le.mp (sub p hp).2)⟩
  have hc : (Finset.Icc (-(U : ℤ)) (U : ℤ)).card = 2*U+1 := by
    rw [Int.card_Icc]
    omega
  simpa only [hc] using scan_bits hs data h

/-- A completed scan with a winner attains the minimum over the
candidate programs, including when different points use different
orders of the lift equations. -/
theorem scan_winner {s : Finset α} {data : α → Case I b} {z : Word b}
    (h : (search (s.toList.map fun p => (data p).entry)).result = some (some z)) :
    (∃ p ∈ s, (data p).entry.score = some z.val) ∧
    (∀ p ∈ s, ∀ q, (data p).entry.score = some q → z.val ≤ q) := by
  obtain ⟨found,best,_⟩ := search_spec h
  obtain ⟨e,he,hz⟩ := found z rfl
  obtain ⟨p,hp,rfl⟩ := List.mem_map.mp he
  refine ⟨⟨p,Finset.mem_toList.mp hp,hz⟩,?_⟩
  intro i hi q hq
  obtain ⟨v,hv,hle⟩ := best (data i).entry
    (List.mem_map.mpr ⟨i,Finset.mem_toList.mpr hi,rfl⟩) q hq
  rw [Option.some.inj hv]
  exact hle

end Minlp.FiniteImages.Work
