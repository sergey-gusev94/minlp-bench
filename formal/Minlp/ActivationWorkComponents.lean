module

public import Minlp.ActivationWorkGrowth

@[expose] public section

/-!
# Bounded-component search and its cost

For a fixed exponent e, charge each exact determinant, feasibility LP
(with a Farkas alternative) and convex box QP by a power of its dense
input size. These are external algorithms. Charge an elementary operation
by the same power of an operand-width bound. The search counts used in
the charges come from the actual certified prefix run and final job set.
The model also reserves space for recording the calculations. It does
not purport to bound the running time of a Lean evaluator.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset ActivationCharts

/-- Signed numerator and denominator, both at most two to the power k
in magnitude. A sign and k+1 magnitude bits suffice for each. -/
def word (k : ℕ) := 2*(k+2)

def price (e n : ℕ) := (n+2)^e

namespace Stats

def height (x : Stats) := 40*(x.N+1)^2

def reply (x : Stats) := lbits x.L x.height

def slots (x : Stats) := x.b * 4^x.d

/-- Each chart stores the status, affine candidate and tests, and cost.
The extra L rows include all pairwise differences. -/
def chartSpace (x : Stats) :=
  x.slots * (2*x.d + 6*(3*x.d+1)*word x.height) + x.L * 6 * word x.height

/-- Prefix membership and the three signs use three bits per label.
A tag and the longer of a primal and a dual vector suffice for a reply. -/
def trialSpace (x : Stats) := 3*x.L + 1 + (6+(2*x.L+1))*word x.reply

/-- The five representative coordinates are quotients of entries of a
primal vector. Each usable face also stores a chart tuple and mask. -/
def faceSpace (x : Stats) :=
  2*x.L + 5*word (x.reply+x.reply) + 1 + 2*x.b*x.d + x.N

/-- A job stores its full mask, coordinates, price and a winner bit. -/
def jobSpace (x : Stats) := x.N + (x.N+1)*word x.height + 1

def storage (x : Stats) :=
  x.chartSpace + x.t*x.trialSpace + x.f*x.faceSpace + x.q*x.jobSpace

def detInput (x : Stats) := x.N*x.N*word (2*(x.N+1))

/-- Six homogeneous columns and the two constant columns. -/
def lpInput (x : Stats) := (2*x.L+1)*8*word x.height

/-- The full rational matrix, field and upper bounds. -/
def qpInput (x : Stats) := (x.N*x.N+2*x.N)*word (2*x.N)

/-- At each of six points take a determinant and one replaced-column
determinant per coordinate. Singular slots can stop at the first test. -/
def determinants (x : Stats) := x.slots*6*(x.N+1)

/-- A padded loop schedule. Counts include writing the matrices, dot
products for responses and costs, tests, and the six-point interpolation
formulas. Row differences use six scalar subtractions. -/
def buildOps (x : Stats) :=
  2*x.N*(x.N+1) +
  x.slots * (2*x.d + 6*((x.N+1)*x.N*x.N + x.N*(2*x.N+16) + 2*x.d) +
    6*(3*x.d+1)*8) + x.L*6

/-- Write trial labels and matrix entries, and evaluate replies using
the six columns. Each face needs one scan of the validity and comparison
signs. All pairs of retained masks can be compared for deduplication. -/
def searchOps (x : Stats) :=
  x.t * (3*x.L + 8*(2*x.L+1) + 2*8*(2*x.L+1)) +
  x.f * (5 + x.L*2 + x.b*4^x.d + x.N) + x.f*x.f*(x.N+1)

/-- Expand all four hub masks, evaluate each fixed-mask certificate and
its price, and compare all returned values with a running best. -/
def finalOps (x : Stats) :=
  4*x.f*(x.N+2) + x.q*(x.N*x.N+2*x.N + x.N*(2*x.N+14)+1)

/-- This allows even the product of all denominators in a certificate
check. It also covers the indices used in the padded arrays. -/
def operand (x : Stats) :=
  (x.N+x.d+x.L+2)^2 * (word x.height + word x.reply + 8)

/-- Only individual primitive prices have an externally supplied exponent.
No bound on the total search is an assumption. -/
def work (e : ℕ) (x : Stats) :=
  x.storage + (x.buildOps+x.searchOps+x.finalOps)*price e x.operand +
  x.determinants*price e x.detInput + x.t*price e x.lpInput + x.q*price e x.qpInput

private theorem c (n) : Poly base (fun _ => n) := Poly.const n

private theorem bytes {f : Stats → ℕ} (h : Poly base f) :
    Poly base (fun x => word (f x)) := (c 2).mul (h.add (c 2))

private theorem priced {f : Stats → ℕ} (e : ℕ) (h : Poly base f) :
    Poly base (fun x => price e (f x)) := (h.add (c 2)).pow e

theorem height_poly : Poly base height := (c 40).mul ((input.add (c 1)).pow 2)

private theorem basis {r n : Stats → ℕ} (hr : Poly base r) (hn : Poly base n) :
    Poly base (fun x => 3*(order (r x) (n x) x.height+1)^2) := by
  have h := (((c 2).mul (((hr.mul hn).add hr).mul height_poly)).add hr).add hn
  exact (c 3).mul ((h.add (c 1)).pow 2)

theorem reply_poly : Poly base reply := by
  have r := (labels.mul (c 2)).add (c 1)
  have p := basis r ((c 6).add ((c 6).add r))
  exact ((p.add p).add (c 1)).add (basis (c 7) r)

theorem store_poly : Poly base storage := by
  have h := bytes height_poly
  have s := components.mul charts
  have chart := (s.mul (((c 2).mul width).add
    (((c 6).mul (((c 3).mul width).add (c 1))).mul h))).add ((labels.mul (c 6)).mul h)
  have trial := (((c 3).mul labels).add (c 1)).add
    (((c 6).add (((c 2).mul labels).add (c 1))).mul (bytes reply_poly))
  have face := (((((c 2).mul labels).add ((c 5).mul (bytes (reply_poly.add reply_poly)))).add
    (c 1)).add (((c 2).mul components).mul width)).add input
  have job := (input.add ((input.add (c 1)).mul h)).add (c 1)
  exact ((chart.add (trials.mul trial)).add (retained.mul face)).add (programs.mul job)

private theorem build_poly : Poly base buildOps := by
  have init := ((c 2).mul input).mul (input.add (c 1))
  have sample := ((((input.add (c 1)).mul input).mul input).add
    (input.mul (((c 2).mul input).add (c 16)))).add ((c 2).mul width)
  have interp := ((c 6).mul (((c 3).mul width).add (c 1))).mul (c 8)
  have slot := (((c 2).mul width).add ((c 6).mul sample)).add interp
  exact (init.add ((components.mul charts).mul slot)).add (labels.mul (c 6))

private theorem search_poly : Poly base searchOps := by
  have r := ((c 2).mul labels).add (c 1)
  have trial := (((c 3).mul labels).add ((c 8).mul r)).add ((c 16).mul r)
  have face := (((c 5).add (labels.mul (c 2))).add (components.mul charts)).add input
  exact ((trials.mul trial).add (retained.mul face)).add
    ((retained.mul retained).mul (input.add (c 1)))

private theorem final_poly : Poly base finalOps := by
  have arr := (input.mul input).add ((c 2).mul input)
  have job := (arr.add (input.mul (((c 2).mul input).add (c 14)))).add (c 1)
  exact (((c 4).mul retained).mul (input.add (c 2))).add (programs.mul job)

theorem work_poly (e : ℕ) : Poly base (work e) := by
  have w := ((((input.add width).add labels).add (c 2)).pow 2).mul
    (((bytes height_poly).add (bytes reply_poly)).add (c 8))
  have arith := ((build_poly.add search_poly).add final_poly).mul (priced e w)
  have det := (((components.mul charts).mul (c 6)).mul (input.add (c 1))).mul
    (priced e ((input.mul input).mul (bytes ((c 2).mul (input.add (c 1))))))
  have lp := trials.mul (priced e (((((c 2).mul labels).add (c 1)).mul (c 8)).mul
    (bytes height_poly)))
  have qp := programs.mul (priced e (((input.mul input).add ((c 2).mul input)).mul
    (bytes ((c 2).mul input))))
  exact (((store_poly.add arith).add det).add lp).add qp

end Stats

variable {C : Type*} {J : C → Type*} [Fintype C] [∀ i, Fintype (J i)]
  [∀ i, DecidableEq (J i)] {D : Model J} {m N : ℕ}

open scoped Classical in
theorem Prepared.trial_bits {d : ℤ} (w : Prepared D m N) (hp : Packed D d N)
    (a : Entry (Labels C m)) (ha : a ∈ w.log) :
    let p := ActivationFaces.margin
      (ActivationFaces.prefixRows w.cover.record.rows a.domain) a.pattern
    (∀ j, (∀ l, Small (w.stats hp).height (p.A j l)) ∧
      Small (w.stats hp).height (p.b j) ∧ Small (w.stats hp).height (p.c j)) ∧
      a.checked w.cover.record.rows (w.stats hp).reply :=
  ⟨lp_size _ w.short a.domain a.pattern,w.run.valid.2 a ha⟩

theorem Prepared.job_bits {d : ℤ} (w : Prepared D m N) (hp : Packed D d N)
    (i : D.jobs w.cover) :
    (∀ j l, Small (2*N) (D.Q j l)) ∧
    (∀ j, Small (2*N) (D.b j) ∧ Small (2*N) (D.limit i.val j)) := by
  have h := hp.den.mono (m := 2*N) (by omega)
  exact ⟨fun j l => ⟨_,h,hp.q j l⟩,fun j => ⟨⟨_,h,hp.b j⟩,⟨_,h,hp.limit _ _⟩⟩⟩

/-- Uniform in the block sizes, number of components and original matrix.
For any fixed primitive exponent, one exponent suffices for the search,
including writing the verification record. -/
theorem component_bound (e : ℕ) : ∃ a, ∀ {C : Type*} {J : C → Type*}
    [Fintype C] [∀ i, Fintype (J i)] [∀ i, DecidableEq (J i)]
    (D : Model J) (m : ℕ), (∀ i, Fintype.card (J i) ≤ m) →
    ∃ (d : ℤ) (hp : Packed D d (length D)) (w : Prepared D m (length D))
        (y : D.jobs w.cover → Coord J → ℚ) (j : D.jobs w.cover),
      (w.stats hp).storage ≤ Stats.work e (w.stats hp) ∧
      Stats.work e (w.stats hp) ≤ (length D+2)^a * 2^(a*m) ∧
      (∀ i l, Small (3*(length D+1)^2) (y i l)) ∧
      (∀ i, Small (20*(length D+1)^2) (D.price i.val (y i))) ∧
      D.Checked w.cover y ∧ D.Winner w.cover y j ∧
      (fun i => (y j i : ℝ)) ∈ D.feasible j.val ∧
      D.total j.val (fun i => (y j i : ℝ)) = (D.price j.val (y j) : ℝ) ∧
      ∀ A x, x ∈ D.feasible A → (D.price j.val (y j) : ℝ) ≤ D.total A x := by
  obtain ⟨a,ha⟩ := Poly.parameter (N := Stats.N) (d := Stats.d) (Stats.work_poly e)
  refine ⟨a,?_⟩
  intro C J _ _ _ D m hm
  obtain ⟨d,hp⟩ := pack D
  obtain ⟨w⟩ := prepare hp hm
  obtain ⟨y,j,hy,hj,hc,hv⟩ := hp.records w.cover
  exact ⟨d,hp,w,y,j,by unfold Stats.work; omega,ha (w.stats hp),hc,hv,hy,hj,
    D.sound w.cover hy hj⟩

end Minlp.ActivationWork
