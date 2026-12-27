module

public import Minlp.StageScalarWork

@[expose] public section

/-!
# Work for the rational cutoff box on a mesh

The intervals may have different numbers of stages. The inputs include the
two observation radii, the selected observation and anchor, and a proposed
determinant floor per interval. The coefficient test suffices when taking
the floors to be one. This file counts the computations of the bounds,
independently of whether their hypotheses hold. Applying the bounds to
roots still requires the hypotheses of the cutoff theorem.
-/

noncomputable section
namespace Minlp.StageBounds.Work
open Matrix Finset RationalElimination BorderedZ
open AllocationWork (Budget read add sub mul div)

variable {N d b : ℕ} [NeZero N]

/-- Write each positive stage count as order + 1. -/
structure Data (N : ℕ) [NeZero N] where
  order : Fin N → ℕ
  P : ∀ i, QMat (order i+1)
  V : ∀ i, QMat (order i+1)
  E : ∀ i, Fin (order i+1) → ℚ
  anchor : Fin (order 0+1)
  q : Fin N
  observed : Fin (order q+1) → ℚ
  initial : ℚ
  terminal : ℚ
  terminalError : ℚ
  target : ℚ
  error : ℚ
  floor : Fin N → ℚ

namespace Data

variable (D : Data N)

structure Bounded (d b : ℕ) : Prop where
  mesh : N ≤ d
  dimension : ∀ i, D.order i+1 ≤ d
  p : ∀ i j k, Small b (D.P i j k)
  v : ∀ i j k, Small b (D.V i j k)
  e : ∀ i j, Small b (D.E i j)
  observed : ∀ j, Small b (D.observed j)
  initial : Small b D.initial
  terminal : Small b D.terminal
  terminalError : Small b D.terminalError
  target : Small b D.target
  error : Small b D.error
  floor : ∀ i, Small b (D.floor i)

def invV (i : Fin N) := inverse (loadGrid (D.V i))
def matrix (i : Fin N) := times (loadGrid (D.P i)) (D.invV i)
def weight (i : Fin N) := rowTimes (fun j => read (D.E i j)) (D.invV i)
def readout := rowTimes (fun j => read (D.observed j)) (D.invV D.q)

theorem matrix_result (i : Fin N) (h : (D.V i).det ≠ 0) :
    values (D.matrix i) = D.P i * (D.V i)⁻¹ := by
  rw [matrix,times_result,invV,inverse_result (loadGrid (D.V i)) h,load_values,load_values]

theorem weight_result (i : Fin N) (h : (D.V i).det ≠ 0) (j : Fin (D.order i+1)) :
    (D.weight i j).result = (D.E i ᵥ* (D.V i)⁻¹) j := by
  rw [weight,rowTimes_result,invV,inverse_result (loadGrid (D.V i)) h,load_values]
  rfl

theorem readout_result (h : (D.V D.q).det ≠ 0) (j : Fin (D.order D.q+1)) :
    (D.readout j).result = (D.observed ᵥ* (D.V D.q)⁻¹) j := by
  rw [readout,rowTimes_result,invV,inverse_result (loadGrid (D.V D.q)) h,load_values]
  rfl

def lower := sub (read D.terminal) (read D.terminalError)
def consumption := sub (read D.initial) D.lower
def gap := sub (absolute (read D.target)) (read D.error)
def minWeight := minimum fun i => minimum (D.weight i)
def loadBound := div D.consumption D.minWeight
def anchorRatio :=
  bigger (read 0) (maximum fun j => div (D.matrix 0 D.anchor j) (D.weight 0 j))
def margin := sub (read D.initial) (mul D.anchorRatio D.consumption)
def firstRate := div D.consumption (mul (D.weight 0 D.anchor) (power D.margin 2))
def entryRatio :=
  maximum fun i => maximum fun j => maximum fun k =>
    div (absolute (D.matrix i j k)) (D.weight i k)
def firstStage :=
  add (bigger (absolute D.lower) (absolute (read D.initial))) (mul D.consumption D.entryRatio)
def weightNorm := maximum fun i => normRow (D.weight i)
def gamma := maximum fun i => normGrid (inverse (D.matrix i))
def matrixNorm := maximum fun i => normGrid (D.matrix i)
def inverseNorm := maximum fun i => normGrid (D.invV i)
def observedNorm := normRow D.readout
def beta := rate D.weightNorm D.gamma D.loadBound D.observedNorm D.gap D.q.val
def resolvent := maximum fun i => interval (D.matrix i) D.beta (read (D.floor i))
def secondMesh := envelope D.weightNorm D.resolvent D.beta D.loadBound N
def secondStage := uniform D.weightNorm D.resolvent D.beta D.loadBound D.matrixNorm N
def derivative := add D.loadBound (mul D.beta D.secondStage)
def firstCoeff := mul D.inverseNorm D.loadBound
def secondCoeff := mul D.inverseNorm D.derivative

theorem firstRate_result :
    D.firstRate.result =
      D.consumption.result / ((D.weight 0 D.anchor).result *
        (D.initial - D.anchorRatio.result * D.consumption.result)^2) := by
  simp [firstRate,margin]

theorem firstStage_result :
    D.firstStage.result = max |D.lower.result| |D.initial| +
      D.consumption.result * D.entryRatio.result := by
  simp only [firstStage,AllocationWork.add_val,bigger_result,absolute_result,
    AllocationWork.read_val,AllocationWork.mul_val]

theorem beta_result :
    (D.beta.result : ℝ) = Mesh.rateCap D.weightNorm.result D.gamma.result D.loadBound.result
      D.observedNorm.result D.gap.result D.q.val := rate_result ..

theorem resolvent_result :
    D.resolvent.result = univ.sup' univ_nonempty (fun i =>
      intervalBound (values (D.matrix i)) D.beta.result (D.floor i)) := by
  simp only [resolvent,maximum_result,interval_result,AllocationWork.read_val]

theorem secondMesh_result :
    (D.secondMesh.result : ℝ) = Mesh.envelope D.weightNorm.result D.resolvent.result
      D.beta.result D.loadBound.result N := envelope_result ..

theorem secondStage_result :
    (D.secondStage.result : ℝ) = Mesh.uniformStage D.weightNorm.result D.resolvent.result
      D.beta.result D.loadBound.result D.matrixNorm.result N := uniform_result ..

/-- The scales below are polynomials in the common dimension bound d
and the input width b. Each scale also pays for the preceding calculations. -/
def vScale (d b : ℕ) := inverseScale d (b+1)
def aScale (d b : ℕ) := timesScale d (b+1) (vScale d b)

def baseScale (d b : ℕ) :=
  let a := aScale d b
  let v := vScale d b
  b+1 + a + maxScale d (rowScale d a) + maxScale d (normScale d (inverseScale d a)) +
    maxScale d (normScale d a) + maxScale d (normScale d v) + rowScale d a +
    minScale d (minScale d a) + maxScale d (a+a+1) +
    maxScale d (maxScale d (maxScale d (2*a+3+a+1)))

def localScale (d b : ℕ) := 50*baseScale d b + 50

def betaScale (d b : ℕ) := rateScale d (localScale d b)
def resolventScale (d b : ℕ) :=
  maxScale d (intervalScale d (aScale d b) (betaScale d b) (b+1))
def commonScale (d b : ℕ) := localScale d b + betaScale d b + resolventScale d b
def boxScale (d b : ℕ) := 5*commonScale d b + uniformScale d (commonScale d b) + 5

namespace Bounded

variable {D} (h : D.Bounded d b)
include h

theorem invV_cost (i : Fin N) (j k : Fin (D.order i+1)) :
    Cost (vScale d b) (D.invV i j k) :=
  inverse_cost (h.dimension i) (fun u v => input (h.v i u v)) j k

theorem matrix_cost (i : Fin N) (j k : Fin (D.order i+1)) :
    Cost (aScale d b) (D.matrix i j k) :=
  times_cost (h.dimension i) (fun u v => input (h.p i u v)) (h.invV_cost i) j k

theorem weight_cost (i : Fin N) (j : Fin (D.order i+1)) :
    Cost (aScale d b) (D.weight i j) :=
  rowTimes_cost (h.dimension i) (fun u => input (h.e i u)) (h.invV_cost i) j

theorem readout_cost (j : Fin (D.order D.q+1)) :
    Cost (aScale d b) (D.readout j) :=
  rowTimes_cost (h.dimension D.q) (fun u => input (h.observed u)) (h.invV_cost D.q) j

theorem weightNorm_cost : Cost (baseScale d b) D.weightNorm :=
  (maximum_cost h.mesh fun i => normRow_cost (h.dimension i) (h.weight_cost i)).mono
    (by unfold baseScale; dsimp only; omega)

theorem gamma_cost : Cost (baseScale d b) D.gamma :=
  (maximum_cost h.mesh fun i => normGrid_cost (h.dimension i)
    (inverse_cost (h.dimension i) (h.matrix_cost i))).mono
      (by unfold baseScale; dsimp only; omega)

theorem matrixNorm_cost : Cost (baseScale d b) D.matrixNorm :=
  (maximum_cost h.mesh fun i => normGrid_cost (h.dimension i) (h.matrix_cost i)).mono
    (by unfold baseScale; dsimp only; omega)

theorem inverseNorm_cost : Cost (baseScale d b) D.inverseNorm :=
  (maximum_cost h.mesh fun i => normGrid_cost (h.dimension i) (h.invV_cost i)).mono
    (by unfold baseScale; dsimp only; omega)

theorem observedNorm_cost : Cost (baseScale d b) D.observedNorm :=
  (normRow_cost (h.dimension D.q) h.readout_cost).mono (by unfold baseScale; dsimp only; omega)

theorem minWeight_cost : Cost (baseScale d b) D.minWeight :=
  (minimum_cost h.mesh fun i => minimum_cost (h.dimension i) (h.weight_cost i)).mono
    (by unfold baseScale; dsimp only; omega)

theorem entryRatio_cost : Cost (baseScale d b) D.entryRatio :=
  (maximum_cost h.mesh fun i => maximum_cost (h.dimension i) fun j =>
    maximum_cost (h.dimension i) fun k =>
      (absolute_cost (h.matrix_cost i j k)).divide (h.weight_cost i k)).mono
        (by unfold baseScale; dsimp only; omega)

theorem anchorRatio_cost : Cost (baseScale d b+2) D.anchorRatio :=
  (bigger_cost (constant (Small.zero _)) (maximum_cost (h.dimension 0) fun j =>
    (h.matrix_cost 0 D.anchor j).divide (h.weight_cost 0 j))).mono
      (by unfold baseScale; dsimp only; omega)

omit h in
theorem input_base {q : ℚ} (hq : Small b q) : Cost (baseScale d b) (read q) :=
  (input hq).mono (by unfold baseScale; dsimp only; omega)

theorem lower_cost : Cost (2*baseScale d b+1) D.lower :=
  ((input_base (d := d) h.terminal).minus (input_base (d := d) h.terminalError)).mono
    (by rw [two_mul])

theorem consumption_cost : Cost (3*baseScale d b+2) D.consumption :=
  ((input_base (d := d) h.initial).minus h.lower_cost).mono (by omega)

theorem gap_cost : Cost (localScale d b) D.gap :=
  ((absolute_cost (input_base (d := d) h.target)).minus (input_base (d := d) h.error)).mono
    (by unfold localScale; omega)

theorem margin_cost : Cost (5*baseScale d b+6) D.margin :=
  ((input_base (d := d) h.initial).minus (h.anchorRatio_cost.times h.consumption_cost)).mono (by omega)

theorem firstRate_cost : Cost (localScale d b) D.firstRate :=
  (h.consumption_cost.divide ((h.weight_cost 0 D.anchor).times
    (power_cost h.margin_cost (le_refl 2)))).mono
      (by
        have hh : aScale d b ≤ baseScale d b := by unfold baseScale; dsimp only; omega
        unfold localScale
        omega)

theorem firstStage_cost : Cost (localScale d b) D.firstStage :=
  ((bigger_cost (absolute_cost h.lower_cost) (absolute_cost (input_base (d := d) h.initial))).plus
    (h.consumption_cost.times h.entryRatio_cost)).mono (by unfold localScale; omega)

theorem loadBound_cost : Cost (localScale d b) D.loadBound :=
  (h.consumption_cost.divide h.minWeight_cost).mono (by unfold localScale; omega)

theorem beta_cost : Cost (betaScale d b) D.beta := by
  have e : baseScale d b ≤ localScale d b := by unfold localScale; omega
  exact rate_cost (D.q.isLt.le.trans h.mesh) (h.weightNorm_cost.mono e) (h.gamma_cost.mono e)
    h.loadBound_cost (h.observedNorm_cost.mono e) h.gap_cost

theorem resolvent_cost : Cost (resolventScale d b) D.resolvent :=
  maximum_cost h.mesh fun i => interval_cost (h.dimension i) (h.matrix_cost i) h.beta_cost
    (input (h.floor i))

omit h in
theorem base_le : baseScale d b ≤ commonScale d b := by unfold commonScale localScale; omega

theorem secondMesh_cost : Cost (envelopeScale d (commonScale d b)) D.secondMesh :=
  envelope_cost h.mesh (h.weightNorm_cost.mono base_le)
    (h.resolvent_cost.mono (by unfold commonScale; omega))
    (h.beta_cost.mono (by unfold commonScale; omega))
    (h.loadBound_cost.mono (by unfold commonScale; omega))

theorem secondStage_cost : Cost (uniformScale d (commonScale d b)) D.secondStage :=
  uniform_cost h.mesh (h.weightNorm_cost.mono base_le)
    (h.resolvent_cost.mono (by unfold commonScale; omega))
    (h.beta_cost.mono (by unfold commonScale; omega))
    (h.loadBound_cost.mono (by unfold commonScale; omega)) (h.matrixNorm_cost.mono base_le)

theorem derivative_cost : Cost (2*commonScale d b+uniformScale d (commonScale d b)+2)
    D.derivative :=
  (h.loadBound_cost.plus (h.beta_cost.times h.secondStage_cost)).mono (by
    have hl : localScale d b + betaScale d b ≤ commonScale d b := Nat.le_add_right ..
    omega)

theorem firstCoeff_cost : Cost (boxScale d b) D.firstCoeff :=
  (h.inverseNorm_cost.times h.loadBound_cost).mono (by
    have h1 : localScale d b ≤ commonScale d b := by unfold commonScale; omega
    have h2 := base_le (d := d) (b := b)
    unfold boxScale
    omega)

theorem secondCoeff_cost : Cost (boxScale d b) D.secondCoeff :=
  (h.inverseNorm_cost.times h.derivative_cost).mono (by
    have h2 := base_le (d := d) (b := b)
    unfold boxScale
    omega)

end Bounded

/-- The mesh and stage bounds, rate bounds, derivative and coefficient
bounds, and the quantities used in the positivity checks. -/
def outputs := [D.lower,read D.initial,D.consumption,D.minWeight,D.margin,D.gap,
  D.firstRate,D.beta,D.firstStage,D.secondMesh,D.secondStage,D.loadBound,D.derivative,
  D.firstCoeff,D.secondCoeff]

def signs := AllocationWork.every fun i => signCheck (D.matrix i)

/-- The per-interval sign tests certify the common operator bound at
the computed rate cap. -/
theorem common_resolvent (hK : 0 ≤ D.beta.result) (hf : ∀ i, D.floor i = 1)
    (hs : D.signs.result = true) (i : Fin N) :
    Resolvent ((values (D.matrix i)).map (algebraMap ℚ ℝ)) D.beta.result
      D.resolvent.result := by
  have h := checked_resolvent (D.matrix i) hK ((AllocationWork.every_result _).mp hs i)
  have he : (interval (D.matrix i) D.beta (read 1)).result ≤ D.resolvent.result := by
    have hm := (maximum_iff (fun j => interval (D.matrix j) D.beta (read (D.floor j)))
      D.resolvent.result).mp le_rfl i
    rw [hf] at hm
    exact hm
  intro t ht hu x
  exact (h t ht hu x).trans
    (mul_le_mul_of_nonneg_right (Rat.cast_le.mpr he) (norm_nonneg _))

theorem outputs_cost (h : D.Bounded d b) :
    ∀ r ∈ D.outputs, Cost (boxScale d b) r := by
  have hb := Bounded.base_le (d := d) (b := b)
  have hl : localScale d b ≤ commonScale d b := by unfold commonScale; omega
  have hk : betaScale d b ≤ commonScale d b := by unfold commonScale; omega
  have hb' : baseScale d b ≤ boxScale d b := by unfold boxScale; omega
  have hl' : localScale d b ≤ boxScale d b := by unfold boxScale; omega
  have hu : envelopeScale d (commonScale d b) ≤ uniformScale d (commonScale d b) := by
    unfold uniformScale
    omega
  simp only [outputs,List.forall_mem_cons,List.not_mem_nil,false_implies,implies_true,
    and_true]
  exact ⟨h.lower_cost.mono (by unfold boxScale; omega),
    (Bounded.input_base (d := d) h.initial).mono hb',
    h.consumption_cost.mono (by unfold boxScale; omega),
    h.minWeight_cost.mono hb',h.margin_cost.mono (by unfold boxScale; unfold localScale at hl; omega),
    h.gap_cost.mono hl',h.firstRate_cost.mono hl',h.beta_cost.mono (by unfold boxScale; omega),
    h.firstStage_cost.mono hl',h.secondMesh_cost.mono (by unfold boxScale; omega),
    h.secondStage_cost.mono (by unfold boxScale; omega),h.loadBound_cost.mono hl',
    h.derivative_cost.mono (by unfold boxScale; omega),h.firstCoeff_cost,h.secondCoeff_cost⟩

def signsScale (d b : ℕ) := (d+1)*(checkScale d (aScale d b)+1)

theorem signs_cost (h : D.Bounded d b) :
    Budget (signsScale d b) (signsScale d b) D.signs.trace := by
  have hr := AllocationWork.Checked.all (show Fintype.card (Fin N) ≤ d by simpa using h.mesh)
    (fun i => signCheck_cost (h.dimension i) (h.matrix_cost i))
  simpa only [AllocationWork.Checked,zero_add,one_mul,signs,signsScale] using hr

def trace := D.signs.trace ++ D.outputs.flatMap Run.trace

theorem box_budget (h : D.Bounded d b) :
    Budget (signsScale d b + 15*boxScale d b) (signsScale d b + boxScale d b) D.trace := by
  have aux (rs : List (Run ℚ)) (hr : ∀ r ∈ rs, Cost (boxScale d b) r) :
      Budget (rs.length * boxScale d b) (boxScale d b) (rs.flatMap Run.trace) := by
    induction rs with
    | nil => exact ⟨by simp,by simp⟩
    | cons r rs ih =>
      rw [List.length_cons,Nat.succ_mul,Nat.add_comm,List.flatMap_cons]
      exact (atCost (hr r (by simp))).2.append
        (ih fun s hs => hr s (List.mem_cons_of_mem _ hs))
  exact ((D.signs_cost h).mono le_rfl (Nat.le_add_right ..)).append
    ((aux D.outputs (D.outputs_cost h)).mono le_rfl (Nat.le_add_left ..))

/-- Polynomial in a common upper bound d on the mesh and stage counts
and an exponent b bounding numerator and denominator magnitudes by 2^b. -/
theorem box_bits (h : D.Bounded d b) :
    bitWork D.trace ≤ (signsScale d b + 15*boxScale d b) *
      unitCost (signsScale d b + boxScale d b) := (D.box_budget h).bits

end Data
end Minlp.StageBounds.Work
