module

public import Minlp.LinkingWorkSearch
public import Mathlib.Data.Nat.Size

@[expose] public section

/-!
# Polynomial work reduction for the common-factor oracle

Fix the number of linking rows. The only external cost hypotheses are the
individual real-algebraic routines in 'Local'. A single polynomial works
for all inputs of either scalar type. Its argument counts the binary
digits of all rational data, sign bits, and one separator per leaf and
row. The arithmetic charge and the recursion of the search are explicit.
-/

noncomputable section
namespace Minlp.LinkingOracle.Work

open Polynomial Finset

/-- Binary length of a reduced rational including its sign. -/
def digits (q : ℚ) := q.num.natAbs.size + q.den.size + 1

theorem fits_digits {b : ℕ} {q : ℚ} (h : digits q ≤ b) : Fits b q := by
  unfold digits at h
  apply Fits.rat
  · rw [← Int.natCast_natAbs]
    have hu : q.num.natAbs.size ≤ b := by omega
    exact_mod_cast (Nat.size_le.mp hu).le
  exact (Nat.size_le.mp (show q.den.size ≤ b by omega)).le

variable {I J : Type*} [Fintype I] [Fintype J] (m : Model I J)

def leafDigits (j : J) :=
  digits (m.l j) + digits (m.u j) + digits (m.p j) + digits (m.q j) +
    digits (m.β j) + digits (m.γ j)

def rowDigits (i : I) :=
  digits (m.c i) + digits (m.d i) + ∑ j, (digits (m.A i j) + digits (m.B i j))

def payload :=
  digits m.a + digits m.b + digits m.α + (∑ j, leafDigits m j) + ∑ i, rowDigits m i

def binaryLength := inputSize I J (payload m)

theorem input_size : m.DataSize (payload m) := by
  have leaf (j : J) : leafDigits m j ≤ payload m := by
    have h := single_le_sum (s := univ) (f := leafDigits m)
      (fun _ _ => Nat.zero_le _) (mem_univ j)
    unfold payload
    omega
  have row (i : I) : rowDigits m i ≤ payload m :=
    (single_le_sum (s := univ) (f := rowDigits m) (fun _ _ => Nat.zero_le _)
      (mem_univ i)).trans (Nat.le_add_left _ _)
  have matrix (i : I) (j : J) : digits (m.A i j) + digits (m.B i j) ≤ payload m :=
    (single_le_sum (s := univ) (f := fun j => digits (m.A i j) + digits (m.B i j))
      (fun _ _ => Nat.zero_le _) (mem_univ j)).trans
      ((Nat.le_add_left _ _).trans (row i))
  constructor
  · exact fits_digits (by unfold payload;omega)
  · exact fits_digits (by unfold payload;omega)
  · exact fun j => fits_digits (by have h := leaf j;unfold leafDigits at h;omega)
  · exact fun j => fits_digits (by have h := leaf j;unfold leafDigits at h;omega)
  · exact fun j => fits_digits (by have h := leaf j;unfold leafDigits at h;omega)
  · exact fun j => fits_digits (by have h := leaf j;unfold leafDigits at h;omega)
  · exact fun i j => fits_digits (by have := matrix i j;omega)
  · exact fun i j => fits_digits (by have := matrix i j;omega)
  · exact fun i => fits_digits (by have h := row i;unfold rowDigits at h;omega)
  · exact fun i => fits_digits (by have h := row i;unfold rowDigits at h;omega)
  · exact fits_digits (by unfold payload;omega)
  · exact fun j => fits_digits (by have h := leaf j;unfold leafDigits at h;omega)
  · exact fun j => fits_digits (by have h := leaf j;unfold leafDigits at h;omega)

private def Poly (f : ℕ → ℕ) := ∃ p : ℕ[X], ∀ n, p.eval n = f n

namespace Poly

private theorem K (a : ℕ) : Poly (fun _ => a) := ⟨C a,fun _ => eval_C⟩
private theorem arg : Poly (fun n => n) := ⟨X,fun _ => eval_X⟩

variable {f g : ℕ → ℕ}

private theorem add (h : Poly f) (t : Poly g) : Poly (fun n => f n + g n) := by
  obtain ⟨a,ha⟩ := h
  obtain ⟨b,hb⟩ := t
  exact ⟨a+b,fun n => by rw [eval_add,ha,hb]⟩

private theorem mul (h : Poly f) (t : Poly g) : Poly (fun n => f n * g n) := by
  obtain ⟨a,ha⟩ := h
  obtain ⟨b,hb⟩ := t
  exact ⟨a*b,fun n => by rw [eval_mul,ha,hb]⟩

private theorem pow (h : Poly f) (k : ℕ) : Poly (fun n => f n ^ k) := by
  obtain ⟨a,ha⟩ := h
  exact ⟨a^k,fun n => by rw [eval_pow,ha]⟩

private theorem det (h : Poly f) (k : ℕ) : Poly (fun n => Expr.detSize k (f n)) :=
  ((K k.factorial).mul (((((K k).mul (h.add (K 1))).add (K 1)).add (K 1)).add (K 1))).add (K 1)

private theorem school (h : Poly f) : Poly (fun n => Expr.school (f n)) :=
  (h.add (K 2)).pow 2

private theorem rate (h : Poly f) (c e : ℕ) : Poly (fun n => Work.rate c e (f n)) :=
  (K c).mul ((h.add (K 1)).pow e)

private theorem formulas (k : ℕ) : Poly (exprSize k) := by
  have bound : Poly boundSize := (arg.mul (K 8)).add (K 12)
  have rhs : Poly rhsSize := (arg.mul (bound.add (K 7))).add (K 10)
  have leaf : Poly (leafSize k) := (((rhs.det k).add bound).add (K (Expr.detSize k 5))).add (K 3)
  exact (K (signSize k)).add ((K 8).mul ((leaf.add (arg.mul (leaf.add (K 7)))).add (K 10)))

private theorem unit (k c e : ℕ) : Poly (fun n => (limits k n c e).U) := by
  let d := degrees k
  have h : Poly (fun n => (limits k n c e).H) :=
    (arg.add (K 4)).add ((formulas k).mul (((arg.add arg).add (K d)).add (K 2)))
  have w : Poly (fun n => (limits k n c e).W) := h.add (h.rate c e)
  have out : Poly (fun n => outWidth n d (limits k n c e).W) :=
    ((w.add (arg.mul (K d))).add (K (d+1))).add w
  have z : Poly (fun n => word n d (limits k n c e).W) :=
    (((w.add w).add (w.add w)).add (K 1)).add out
  exact ((K 1).add ((K (16*(d+2)^2)).mul z.school)).add (z.rate c e)

end Poly

open Poly in
/-- A single polynomial with natural coefficients bounds the work,
independently of the scalar span and of the pattern of ties. -/
theorem bound_polynomial (k c e : ℕ) :
    ∃ p : ℕ[X], ∀ N, p.eval N = runBound k N c e := by
  let f (n : ℕ) := limits k n c e
  have t : Poly (fun n => (f n).t) :=
    ((K 2).add ((K 5).mul arg)).add (arg.mul (arg.add (K 1)))
  have u := Poly.unit k c e
  have su := (formulas k).mul u
  have count : Poly (fun n => cutCount (f n)) := (t.mul (K (degrees k))).add (K 2)
  have probes : Poly (fun n => probeCount (f n)) :=
    (count.mul count).add ((K 4).mul count)
  have roots : Poly (fun n => rootBudget (f n)) := t.mul ((K 1).add (su.add u))
  have signs : Poly (fun n => signBudget (f n)) := t.mul ((K 1).add u)
  have mesh : Poly (fun n => meshBudget (f n)) :=
    count.mul ((K 1).add (count.mul ((K 1).add (u.add u))))
  have probe : Poly (fun n => probeBudget n (f n)) :=
    mesh.add (count.mul ((K 1).add ((u.add u).add ((arg.add (K 3)).mul ((K 5).mul u)))))
  have build : Poly (fun n => buildBudget n (f n)) :=
    (su.add su).add (arg.mul ((K 1).add (su.add su)))
  have sheet : Poly (fun n => sheetBudget n (f n)) :=
    ((build.add roots).add probe).add (probes.mul ((K 1).add ((u.add u).add signs)))
  have basis : Poly (fun n => basisBudget n (f n)) :=
    (roots.add mesh).add (probes.mul ((K 1).add ((signs.add ((t.add (K 1)).pow 2)).add sheet)))
  have setup : Poly (fun n => setup k n n) :=
    ((K (16*(k+1))).mul (arg.add (K 1))).mul (arg.add (K 4)).school
  have idx : Poly (fun n => indexPad k n) :=
    (K 1).add (((K (k.factorial+1)).mul ((arg.add (K 2)).pow 3)).mul (arg.add (K 4)).school)
  have enumeration := (arg.pow k).mul ((K 1).add basis)
  have winner := ((arg.pow k).mul (probes.mul probes)).mul
    ((K 1).add (((u.add u).add u).add u))
  have output := (((K 2).mul arg).add (K 2)).mul u
  exact idx.mul ((((setup.add (arg.pow k)).add enumeration).add winner).add output)

universe u v

/-- Polynomial-time reduction under the local charges for isolation,
order, gap sampling, and signs at one or two roots. These charges are
the only external bounds. The conclusion includes empty instances,
the original graph, its convex hull, and rational integer-case output. -/
theorem polynomial_bit_oracle (k c e : ℕ) :
    ∃ p : ℕ[X], ∀ (A : Charges) (r : ℝ → ℝ → ℚ), Local A r (degrees k) c e →
      ∀ (I : Type u) (J : Type v) [Fintype I] [Fintype J] [DecidableEq I],
      Fintype.card I = k → ∀ (m : Model I J) (integer : Bool),
      let b := payload m
      work m A r b c e integer ≤ p.eval (binaryLength m) ∧
      Outcome m b (limits k (binaryLength m) c e) integer (search m r b integer) := by
  obtain ⟨p,eq⟩ := bound_polynomial k c e
  refine ⟨p,?_⟩
  intro A r lib I J _ _ _ rows m integer
  subst k
  rw [eq]
  exact ⟨work_le (input_size m) lib integer,result (input_size m) lib integer⟩

end Minlp.LinkingOracle.Work
