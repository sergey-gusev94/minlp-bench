module

public import Minlp.ActivationWorkDiagram

@[expose] public section

/-!
# Bit-cost schedule for the signed reduction

Count the actual bisection queries, forced minimizations, terminal
intervals, lines, symbolic cells and original QPs. Each elementary operation
and each call to an external algorithm has a polynomial price in its own
argument size. A submodular minimization has separate charges for its
internal work and each call to its box-value oracle.
-/

noncomputable section
namespace Minlp.ActivationWork.Loading
open Finset ActivationCovers ActivationCovers.Signed
open scoped Classical

variable {B C T R : Type*} {J : B → Type*}
  [Fintype B] [Fintype C] [∀ b, Fintype (J b)] (D : Model C T R J)

def probes (N : ℕ) := ∑ b, (queries D b N).card

def minimizations (N : ℕ) :=
  ∑ b, (queries D b N).card * Fintype.card (Option (J b))

def terminals (N : ℕ) := ∑ b, (run D b N).leaves.card

theorem totals {d : ℤ} {N : ℕ} (h : Sized D d N) :
    probes D N ≤ depth N * Fintype.card (Sigma J) + 2 * Fintype.card B ∧
    minimizations D N ≤ probes D N * (N+1) ∧
    terminals D N ≤ Fintype.card (Sigma J) := by
  refine ⟨?_,?_,?_⟩
  · unfold probes
    apply (sum_le_sum (s := univ) (fun b _ => (run_count D b N).2)).trans_eq
    rw [sum_add_distrib,←mul_sum,Fintype.card_sigma,sum_const,card_univ,smul_eq_mul,
      Nat.mul_comm (Fintype.card B)]
  · rw [probes,sum_mul]
    exact sum_le_sum fun b _ => Nat.mul_le_mul_left _ (by
      rw [Fintype.card_option]; exact Nat.add_le_add_right (h.local_count b) _)
  · rw [Fintype.card_sigma]
    exact sum_le_sum fun b _ => (run_count D b N).1

structure Counts where
  n : ℕ
  dim : ℕ
  indicators : ℕ
  rows : ℕ
  tests : ℕ
  forced : ℕ
  leaves : ℕ
  lines : ℕ
  cells : ℕ
  jobs : ℕ
  vars : dim ≤ n
  bits : indicators ≤ n
  constraints : rows ≤ n+(n+n)
  queries : tests ≤ depth n*n+2*n
  restrictions : forced ≤ tests*(n+1)
  segments : leaves ≤ n
  thresholds : lines ≤ n
  samples : cells ≤ (lines+lines*lines+1)*(lines+1)
  solves : jobs ≤ n*(1+lines*(lines+1))

variable [Fintype R] [Fintype T] {D}

omit [Fintype R] in
theorem Diagram.job_count {N : ℕ} (g : Diagram D N) :
    (D.jobs g.lines).card ≤ Fintype.card T * (1 + g.lines.card * (g.lines.card+1) / 2) := by
  rw [Model.jobs,card_product,card_univ,← g.list_eq]
  exact Nat.mul_le_mul_left _ g.cover.1

def Diagram.stats (g : Diagram D (length D)) : Counts :=
  let h := (pack D).choose_spec
  let t := totals D h
  let nr : Fintype.card R ≤ length D := by unfold length; omega
  let nt : Fintype.card T ≤ length D := by unfold length; omega
  { n := length D
    dim := Fintype.card (Coord C J)
    indicators := Fintype.card (Sigma J)
    rows := Fintype.card (R ⊕ Sigma J ⊕ Sigma J)
    tests := probes D (length D)
    forced := minimizations D (length D)
    leaves := terminals D (length D)
    lines := g.lines.card
    cells := (Slabs.cells g.lines).card
    jobs := (D.jobs g.lines).card
    vars := h.size
    bits := h.private_count
    constraints := by
      rw [Fintype.card_sum,Fintype.card_sum]
      exact Nat.add_le_add nr (Nat.add_le_add h.private_count h.private_count)
    queries := t.1.trans (Nat.add_le_add (Nat.mul_le_mul_left _ h.private_count)
      (Nat.mul_le_mul_left _ h.blocks))
    restrictions := t.2.1
    segments := t.2.2.trans h.private_count
    thresholds := g.line_count.trans h.private_count
    samples := Slabs.count _
    solves := g.job_count.trans (Nat.mul_le_mul nt (Nat.add_le_add_left (Nat.div_le_self _ _) _)) }

namespace Counts

def fixedBits (x : Counts) := maskBits x.indicators (2*x.n)

def proofBits (x : Counts) := qpBits x.rows x.dim x.fixedBits

def outputBits (x : Counts) := evalBits x.dim (x.fixedBits+x.proofBits)

/-- The box oracle has a full local matrix and vectors for the field,
the two bounds and fees. The basic-point LP also uses the QP response. -/
def boxInput (x : Counts) :=
  (x.n*x.n+4*x.n) * word (oracleBound x.n)

def basisInput (x : Counts) :=
  (4*x.n)*(x.n+1) * word (oracleBound x.n)

def determinantInput (x : Counts) :=
  x.n*x.n*word (2*(x.n+1))

/-- An unrestricted or forced submodular minimization sees a subset of
a block and rational values of bounded binary length. -/
def submodInput (x : Counts) := x.n+word (oracleBound x.n)

/-- The exact comparison takes two locations, each with two radicals
and three rational coefficients per radical. The same bound includes
the five rational inputs for recovery of an isolated root. -/
def rootInput (x : Counts) :=
  12*word (locationBits (lineBits x.n) + argument x.n)

def originalInput (x : Counts) :=
  (x.dim*x.dim+x.dim+1+x.rows*(x.dim+1))*word x.fixedBits

def record (x : Counts) :=
  x.lines*(2*word (argument x.n)+3*word (rowBound x.n)+5*word (lineBits x.n)) +
  x.cells*x.indicators +
  x.jobs*(1+x.indicators+(x.dim+x.rows)*word x.proofBits+word x.outputBits)

/-- Pairs of lines give all abscissa events. Each symbolic cell requires
at most two location comparisons per coordinate. -/
def comparisons (x : Counts) :=
  2*x.leaves + (x.lines+x.lines*x.lines) + 2*x.cells*x.indicators

/-- The polynomial bound for the submodular algorithm is used once for
internal bit operations and once for the number of exact value queries. -/
def oracleCost (e : ℕ) (x : Counts) :=
  x.forced * price e x.submodInput * (1+price e x.boxInput)

/-- Two descriptions per terminal interval, with a box solve followed
by a basic-point LP and the six evaluations for interpolation. -/
def endpointCost (e : ℕ) (x : Counts) :=
  2*x.leaves*(price e x.boxInput + price e x.basisInput +
    6*(x.n+1)*price e x.determinantInput)

/-- Direct scans for endpoint masks and status tests, dense products and
sample matrices, event generation, duplicate-mask comparisons, original
matrix assembly and certificate arithmetic. -/
def scalarOps (x : Counts) :=
  8*(x.n+1)^3 + x.tests*(4*x.n+4) +
  2*x.leaves*(6*((x.n+1)*x.n*x.n+x.n*(2*x.n+20))+24*(x.n+1)) +
  24*(x.lines+x.lines*x.lines+x.cells*(x.indicators+1)) +
  x.cells*x.cells*(x.indicators+1) + x.jobs*(16*(x.rows+x.dim+1)^2)

def operand (x : Counts) :=
  (x.n+x.rows+x.cells+2)^2 *
    (x.rootInput + word (oracleBound x.n) + word x.proofBits + word x.outputBits)

/-- Polynomial charges for the individual primitives, including one
external fixed-mask QP per retained mode-mask pair. -/
def work (e : ℕ) (x : Counts) :=
  x.record + x.oracleCost e + x.endpointCost e +
  x.comparisons*price e x.rootInput + x.scalarOps*price e x.operand +
  x.jobs*price e x.originalInput

private theorem c (k : ℕ) : Poly n (fun _ => k) := Poly.const k

private theorem input : Poly n n := Poly.self

private theorem bytes {f : Counts → ℕ} (h : Poly n f) :
    Poly n (fun x => word (f x)) := (c 2).mul (h.add (c 2))

private theorem priced {f : Counts → ℕ} (e : ℕ) (h : Poly n f) :
    Poly n (fun x => price e (f x)) := (h.add (c 2)).pow e

private theorem vars_poly : Poly n dim := input.mono fun x => x.vars

private theorem bits_poly : Poly n indicators := input.mono fun x => x.bits

private theorem rows_poly : Poly n rows :=
  (input.add (input.add input)).mono fun x => x.constraints

private theorem span_poly : Poly n (fun x => span x.n) := ((c 7).mul input).add (c 2)

private theorem depth_poly : Poly n (fun x => depth x.n) :=
  (span_poly.add (c 1)).add ((c 1000).mul ((span_poly.add (c 1)).pow 2))

private theorem arg_poly : Poly n (fun x => argument x.n) := span_poly.add depth_poly

private theorem oracle_poly : Poly n (fun x => oracleBound x.n) :=
  (c 13).mul (((((c 2).mul input).add arg_poly).add (c 1) |>.add (c 1)).pow 2)

private theorem row_poly : Poly n (fun x => rowBound x.n) :=
  (c 40).mul ((input.add (c 1)).pow 2)

private theorem line_poly : Poly n (fun x => lineBits x.n) :=
  (((c 8).mul (row_poly.add (c 2))).add (c 1)).add ((c 2).mul input)

private theorem root_poly : Poly n rootInput :=
  (c 12).mul (bytes ((((c 16).mul line_poly).add (c 4)).add arg_poly))

private theorem tests_poly : Poly n tests :=
  ((depth_poly.mul input).add ((c 2).mul input)).mono fun x => x.queries

private theorem forced_poly : Poly n forced :=
  (tests_poly.mul (input.add (c 1))).mono fun x => x.restrictions

private theorem leaves_poly : Poly n leaves := input.mono fun x => x.segments

private theorem lines_poly : Poly n lines := input.mono fun x => x.thresholds

private theorem events_poly : Poly n (fun x => x.lines+x.lines*x.lines) :=
  lines_poly.add (lines_poly.mul lines_poly)

private theorem cells_poly : Poly n cells :=
  ((events_poly.add (c 1)).mul (lines_poly.add (c 1))).mono fun x => x.samples

private theorem jobs_poly : Poly n jobs :=
  (input.mul ((c 1).add (lines_poly.mul (lines_poly.add (c 1))))).mono fun x => x.solves

private theorem fee_poly : Poly n fixedBits := by
  have k := (c 2).mul input
  have t := (k.add (bits_poly.mul k)).add bits_poly
  exact (t.add t).add (c 1)

private theorem reply_poly {r m : Counts → ℕ} (hr : Poly n r) (hm : Poly n m) :
    Poly n (fun x => replySize (r x) (m x) x.fixedBits) := by
  have sys {a b : Counts → ℕ} (ha : Poly n a) (hb : Poly n b) :
      Poly n (fun x => 3*(order (a x) (b x) x.fixedBits+1)^2) := by
    have h := (((c 2).mul (((ha.mul hb).add ha).mul fee_poly)).add ha).add hb
    exact (c 3).mul ((h.add (c 1)).pow 2)
  have p := sys hr (hm.add (hm.add hr))
  exact ((p.add p).add (c 1)).add (sys (hm.add (c 1)) hr)

theorem proof_poly : Poly n proofBits := by
  have r := rows_poly
  have v := vars_poly
  exact (reply_poly (r.add (r.add (r.add (v.add v)))) (v.add r)).add (reply_poly r v)

theorem output_poly : Poly n outputBits := by
  have v := vars_poly
  have a := ((v.mul v).add (v.add (v.add (c 1)))).mul (fee_poly.add proof_poly)
  exact (((c 3).mul a).add ((c 2).mul v)).add (c 4)

theorem record_poly : Poly n record := by
  have l := (((c 2).mul (bytes arg_poly)).add ((c 3).mul (bytes row_poly))).add
    ((c 5).mul (bytes line_poly))
  have j := (((c 1).add bits_poly).add ((vars_poly.add rows_poly).mul (bytes proof_poly))).add
    (bytes output_poly)
  exact ((lines_poly.mul l).add (cells_poly.mul bits_poly)).add (jobs_poly.mul j)

private theorem scalar_poly : Poly n scalarOps := by
  have m := input.add (c 1)
  have prep := ((c 8).mul (m.pow 3)).add (tests_poly.mul (((c 4).mul input).add (c 4)))
  have sample := ((m.mul input).mul input).add (input.mul (((c 2).mul input).add (c 20)))
  have leaf := ((c 2).mul leaves_poly).mul (((c 6).mul sample).add ((c 24).mul m))
  have events := (c 24).mul (events_poly.add (cells_poly.mul (bits_poly.add (c 1))))
  have dedup := (cells_poly.mul cells_poly).mul (bits_poly.add (c 1))
  have final := jobs_poly.mul ((c 16).mul (((rows_poly.add vars_poly).add (c 1)).pow 2))
  exact (((prep.add leaf).add events).add dedup).add final

theorem work_poly (e : ℕ) : Poly n (work e) := by
  have v := vars_poly
  have t := input.mul input
  have w := bytes oracle_poly
  have box := priced e ((t.add ((c 4).mul input)).mul w)
  have lp := priced e ((((c 4).mul input).mul (input.add (c 1))).mul w)
  have det := priced e (t.mul (bytes ((c 2).mul (input.add (c 1)))))
  have oracle := (forced_poly.mul (priced e (input.add w))).mul ((c 1).add box)
  have leaf := ((c 2).mul leaves_poly).mul
    ((box.add lp).add (((c 6).mul (input.add (c 1))).mul det))
  have cmp := ((((c 2).mul leaves_poly).add events_poly).add
    (((c 2).mul cells_poly).mul bits_poly)).mul (priced e root_poly)
  have width := ((((input.add rows_poly).add cells_poly).add (c 2)).pow 2).mul
    (((root_poly.add w).add (bytes proof_poly)).add (bytes output_poly))
  have final := jobs_poly.mul (priced e (((((v.mul v).add v).add (c 1)).add
    (rows_poly.mul (v.add (c 1)))).mul (bytes fee_poly)))
  exact ((((record_poly.add oracle).add leaf).add cmp).add (scalar_poly.mul (priced e width))).add final

end Counts
end Minlp.ActivationWork.Loading
