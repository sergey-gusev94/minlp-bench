module

public import Minlp.BudgetBitWorkSearch
public import Mathlib.Data.Nat.Size
public import Mathlib.Data.Rat.Lemmas

@[expose] public section

/-!
# A polynomial arithmetic bound for the budget-star oracle

With n leaves, input exponent b and t distinct nonpositive-leaf
weights, the charged work is at most C (n+b+1)^k (n+1)^t for absolute
constants C and k. The proof uses the arithmetic tariff and finite loops
of the preceding modules. It does not analyze the runtime of a particular
library implementing rational arithmetic or finite sets.
-/

noncomputable section

namespace Minlp.BudgetStar.Model.BitWork

/-- A bivariate polynomial upper bound with nonnegative coefficients. -/
def Poly (f : ℕ → ℕ → ℕ) := ∃ C k : ℕ, ∀ n b, f n b ≤ C*(n+b+1)^k

namespace Poly
variable {f g : ℕ → ℕ → ℕ}

theorem n : Poly (fun n _ => n) := ⟨1,1,fun _ _ => by simp; omega⟩
theorem b : Poly (fun _ b => b) := ⟨1,1,fun _ _ => by simp; omega⟩
theorem const (c : ℕ) : Poly (fun _ _ => c) := ⟨c,0,fun _ _ => by simp⟩

theorem add (hf : Poly f) (hg : Poly g) : Poly (fun n b => f n b + g n b) := by
  obtain ⟨C,k,hf⟩ := hf
  obtain ⟨D,l,hg⟩ := hg
  refine ⟨C+D,max k l,fun n b => ?_⟩
  rw [Nat.add_mul]
  exact Nat.add_le_add
    ((hf n b).trans (Nat.mul_le_mul_left C (Nat.pow_le_pow_right (Nat.succ_pos _) (le_max_left _ _))))
    ((hg n b).trans (Nat.mul_le_mul_left D (Nat.pow_le_pow_right (Nat.succ_pos _) (le_max_right _ _))))

theorem mul (hf : Poly f) (hg : Poly g) : Poly (fun n b => f n b * g n b) := by
  obtain ⟨C,k,hf⟩ := hf
  obtain ⟨D,l,hg⟩ := hg
  refine ⟨C*D,k+l,fun n b => ?_⟩
  rw [pow_add,mul_mul_mul_comm]
  exact Nat.mul_le_mul (hf n b) (hg n b)

theorem pow (r : ℕ) (hf : Poly f) : Poly (fun n b => f n b ^ r) := by
  obtain ⟨C,k,hf⟩ := hf
  refine ⟨C^r,k*r,fun n b => ?_⟩
  rw [pow_mul,← mul_pow]
  exact Nat.pow_le_pow_left (hf n b) r

theorem fee_bound (hf : Poly f) : Poly (fun n b => fee (f n b)) :=
  pow 3 (hf.add (const 2))

theorem slot_bound (hf : Poly f) : Poly (fun n b => slot (f n b)) :=
  hf.mul hf.fee_bound

end Poly

open Cells

section Estimates

local infixl:65 " +ₚ " => Poly.add
local infixl:70 " *ₚ " => Poly.mul
local notation "K" => Poly.const
local notation "F" => Poly.fee_bound
local notation "S" => Poly.slot_bound

theorem endpoint_poly : Poly endpointLimit :=
  let n := Poly.n
  let b := Poly.b
  K 2 *ₚ S (K 3 *ₚ b +ₚ K 5 +ₚ (n *ₚ (b +ₚ K 2) +ₚ K 1) +ₚ K 1) +ₚ
    K 2 *ₚ S (K 1 +ₚ (K 3 *ₚ b +ₚ K 5) +ₚ K 1)

theorem classify_poly : Poly classifyLimit :=
  let n := Poly.n
  let b := Poly.b
  (K 4 *ₚ n +ₚ K 7) *ₚ F (b +ₚ K 1) +ₚ n *ₚ S (b +ₚ K 1 +ₚ K 1 +ₚ K 1) +ₚ
    n *ₚ (n *ₚ S (b +ₚ K 1 +ₚ (b +ₚ K 1) +ₚ K 1))

private theorem lines_poly : Poly (fun n _ => maxLines n) :=
  Poly.n *ₚ Poly.n +ₚ K 2 *ₚ Poly.n

private theorem regions_poly : Poly (fun n _ => maxCells n) :=
  let n := Poly.n
  K 1 +ₚ n *ₚ n +ₚ K 2 *ₚ n +ₚ Poly.pow 2 (K 2 *ₚ n) +ₚ K 2 *ₚ n *ₚ (n *ₚ n)

variable {f g v : ℕ → ℕ → ℕ}

private theorem dedup_poly (m : Poly f) (k : Poly g) : Poly (fun n b => dedup (f n b) (g n b)) :=
  m *ₚ m *ₚ (K 3 *ₚ F (k +ₚ k +ₚ K 1) +ₚ K 1)

private theorem pick_poly (m : Poly f) (k : Poly g) (t : Poly v) :
    Poly (fun n b => pickLimit (f n b) (g n b) (v n b)) :=
  let d := K 4 *ₚ k +ₚ t +ₚ K 10
  m *ₚ S d +ₚ m *ₚ (K 2 *ₚ F (k +ₚ K 1) +ₚ K 2 *ₚ F (d +ₚ d +ₚ K 1)) +ₚ
    S (K 2 *ₚ d +ₚ K 6)

private theorem witness_poly (m : Poly f) (k : Poly g) :
    Poly (fun n b => witnessLimit (f n b) (g n b)) :=
  let p := K 4 *ₚ (k +ₚ K 1) +ₚ K 3
  let x := K 2 *ₚ (K 4 *ₚ p +ₚ K 0 +ₚ K 10) +ₚ K 6
  let y := K 2 *ₚ (K 4 *ₚ k +ₚ x +ₚ K 10) +ₚ K 6
  let project := m *ₚ (K 2 *ₚ F (k +ₚ K 1) +ₚ K 3 *ₚ F (k +ₚ K 1) +ₚ K 1) +ₚ
    m *ₚ (m *ₚ (K 3 *ₚ S p +ₚ K 1)) +ₚ dedup_poly (m +ₚ m *ₚ m) p
  project +ₚ pick_poly (m +ₚ m *ₚ m) p (K 0) +ₚ pick_poly m k x +ₚ
    m *ₚ S (K 1 +ₚ (K 3 *ₚ (k +ₚ K 1) +ₚ (x +ₚ K 1) +ₚ (y +ₚ K 1) +ₚ K 4) +ₚ K 1)

theorem cells_poly : Poly (fun n b => cellLimit (maxLines n) b (maxCells n)) :=
  let m := lines_poly
  let k := K 4 *ₚ Poly.b +ₚ K 5
  let pass := K 2 *ₚ m +ₚ K 1 +ₚ m *ₚ (K 3 *ₚ S k) +ₚ dedup_poly m k +ₚ witness_poly m k
  m *ₚ (K 3 *ₚ S (K 4 *ₚ Poly.b +ₚ K 8)) +ₚ m *ₚ (K 2 *ₚ regions_poly) *ₚ pass

private theorem polygon_poly : Poly (fun n b => polygonLimit n b (maxLines n + 6)) :=
  let n := Poly.n
  let b := Poly.b
  let h := lines_poly +ₚ K 6
  let R := n *ₚ (K 6 *ₚ b +ₚ K 5) +ₚ K 4 *ₚ b +ₚ K 4
  let Q := n *ₚ (K 3 *ₚ b +ₚ K 4 *ₚ R +ₚ K 4) +ₚ b +ₚ K 1
  let l := n *ₚ (K 6 *ₚ b +ₚ K 20) +ₚ K 4 *ₚ b +ₚ K 15
  let q := n *ₚ (K 3 *ₚ b +ₚ K 4 *ₚ R +ₚ K 17) +ₚ b +ₚ K 3
  let p := K 8 *ₚ (K 2 *ₚ (R +ₚ K 1) +ₚ K 2 *ₚ (Q +ₚ K 1) +ₚ K 6) +ₚ K 7
  let a := K 3 *ₚ (R +ₚ K 1) +ₚ K 2 *ₚ (p +ₚ K 1) +ₚ K 4
  let v := K 6 *ₚ (Q +ₚ K 1) +ₚ K 8 *ₚ (p +ₚ K 1) +ₚ K 13
  let prep := h *ₚ (K 3 *ₚ S l) +ₚ dedup_poly h l +ₚ n *ₚ (K 3 *ₚ S l) +ₚ K 6 *ₚ S q
  let probe := K 2 *ₚ S p +ₚ h *ₚ S (K 1 +ₚ a +ₚ K 1) +ₚ n *ₚ S a +ₚ S v +ₚ F (v +ₚ v +ₚ K 1)
  prep +ₚ (h +ₚ h *ₚ h +ₚ K 1) *ₚ probe

theorem job_poly : Poly (fun n b => jobLimit n b 0) :=
  let n := Poly.n
  let jobs := regions_poly *ₚ (n +ₚ K 1) *ₚ Poly.pow 0 (n +ₚ K 1)
  let control := F (n +ₚ lines_poly +ₚ K 1)
  let sel := n *ₚ (n +ₚ n *ₚ (n *ₚ (lines_poly +ₚ K 3) +ₚ K 2))
  (n +ₚ K 1) *ₚ jobs *ₚ control +ₚ jobs *ₚ (sel *ₚ control +ₚ polygon_poly)

end Estimates

theorem base_poly : Poly (fun n b => limit n b 0) :=
  ((endpoint_poly.add classify_poly).add cells_poly).add job_poly

theorem limit_scale (n b t : ℕ) : limit n b t ≤ limit n b 0 * (n+1)^t := by
  have h : jobLimit n b t = jobLimit n b 0 * (n+1)^t := by
    unfold jobLimit maxJobs
    ring
  rw [limit,limit,h,Nat.add_mul]
  exact Nat.add_le_add_right (Nat.le_mul_of_pos_right _ (by positivity)) _

/-- Only enumeration of the class counts contributes the variable
exponent. All remaining factors have a common degree. -/
theorem limit_poly : ∃ C k : ℕ, ∀ n b t, limit n b t ≤ C*(n+b+1)^k*(n+1)^t := by
  obtain ⟨C,k,h⟩ := base_poly
  exact ⟨C,k,fun n b t => (limit_scale n b t).trans (Nat.mul_le_mul_right _ (h n b))⟩

/-- A certified width also bounds the binary lengths of the reduced
numerator and denominator. Normalizing cannot increase either magnitude. -/
theorem reduced_size {x : ℝ} {b : ℕ} (h : Encoded b x) :
    ∃ q : ℚ, (q : ℝ) = x ∧ q.num.natAbs.size ≤ b+1 ∧ q.den.size ≤ b+1 := by
  obtain ⟨a,d,hn,ha,hd,rfl⟩ := h
  let q := Rat.divInt a d
  obtain ⟨c,h₁,h₂⟩ := Rat.num_den_mk (q := q) hn rfl
  have hc : c ≠ 0 := by
    intro he
    exact hn (by rw [h₂,he,zero_mul])
  have size (z : ℤ) (hz : |c*z| ≤ 2^b) : z.natAbs.size ≤ b+1 := by
    rw [abs_mul] at hz
    have le := (le_mul_of_one_le_left (abs_nonneg z) (Int.one_le_abs hc)).trans hz
    rw [← Int.natCast_natAbs] at le
    have lt : z.natAbs ≤ (2 : ℕ)^b := by exact_mod_cast le
    exact Nat.size_le.mpr (lt.trans_lt (pow_lt_pow_right₀ (by decide) (Nat.lt_succ_self b)))
  refine ⟨q,Rat.cast_divInt a d,size _ (h₁ ▸ ha),?_⟩
  simpa only [Int.natAbs_natCast] using size (q.den : ℤ) (h₂ ▸ hd)

/-- Conversely the standard binary lengths of the reduced fraction
supply the exponent used at all input reads. -/
theorem of_reduced_size (q : ℚ) {b : ℕ} (ha : q.num.natAbs.size ≤ b) (hd : q.den.size ≤ b) :
    Encoded b (q : ℝ) := by
  refine ⟨q.num,q.den,by exact_mod_cast q.den_ne_zero,?_,?_,?_⟩
  · rw [← Int.natCast_natAbs]
    exact_mod_cast (Nat.size_le.mp ha).le
  · rw [abs_of_nonneg (by positivity)]
    exact_mod_cast (Nat.size_le.mp hd).le
  · rw [Rat.cast_def]
    simp

private theorem bound_of_rat {x : ℝ} (h : x ∈ rats) : ∃ k, Encoded k x := by
  obtain ⟨q,rfl⟩ := h
  exact ⟨max q.num.natAbs.size q.den.size,of_reduced_size q (le_max_left _ _) (le_max_right _ _)⟩

private theorem bound_of_family {α : Type*} [Fintype α] {f : α → ℝ}
    (h : ∀ i, f i ∈ rats) : ∃ k, ∀ i, Encoded k (f i) := by
  choose v hv using fun i => bound_of_rat (h i)
  exact ⟨Finset.univ.sup v,fun i => (hv i).mono (Finset.le_sup (f := v) (Finset.mem_univ i))⟩

/-- Every rational model admits a common encoding exponent. -/
theorem input_bound {ι : Type*} [Fintype ι] {M : Model ι} (h : M.RationalData) :
    ∃ b, M.InputBound b := by
  obtain ⟨l,L⟩ := bound_of_rat h.L
  obtain ⟨u,U⟩ := bound_of_rat h.U
  obtain ⟨c,B⟩ := bound_of_rat h.β
  obtain ⟨g,G⟩ := bound_of_rat h.γ
  obtain ⟨a₀,A₀⟩ := bound_of_rat h.a₀
  obtain ⟨a₁,A₁⟩ := bound_of_rat h.a₁
  obtain ⟨a₂,A₂⟩ := bound_of_rat h.a₂
  obtain ⟨w,W⟩ := bound_of_family h.w
  obtain ⟨d,D⟩ := bound_of_family h.d
  obtain ⟨e,E⟩ := bound_of_family h.e
  obtain ⟨f,F⟩ := bound_of_family h.f
  refine ⟨l+u+c+g+a₀+a₁+a₂+w+d+e+f,L.mono ?_,U.mono ?_,B.mono ?_,G.mono ?_,
    A₀.mono ?_,A₁.mono ?_,A₂.mono ?_,fun i => (W i).mono ?_,fun i => (D i).mono ?_,
    fun i => (E i).mono ?_,fun i => (F i).mono ?_⟩
  all_goals omega

universe u

/-- No bound on the number of weight types is needed for the
feasibility decision. -/
theorem polynomial_feasibility :
    ∃ C k : ℕ, ∀ {ι : Type u} [Fintype ι] {M : Model ι} {b : ℕ}
      (d : M.InputBound b), M.L ≤ M.U →
      endpointWork d ≤ C*(Fintype.card ι + b + 1)^k ∧
      (M.domain.Nonempty ↔ min (M.budget M.L) (M.budget M.U) ≤ ∑ i, M.w i ∧
        0 ≤ max (M.budget M.L) (M.budget M.U)) := by
  obtain ⟨C,k,h⟩ := endpoint_poly
  refine ⟨C,k,?_⟩
  intro ι _ M b d ord
  exact ⟨(endpoint_le d).trans (h _ _),M.endpoint_feasibility ord⟩

/-- One rational enumeration, followed by all discrete jobs and a
scan of the accepted records. The same constants work for all models,
input lengths, and numbers of distinct nonpositive-leaf weights. -/
theorem polynomial_search :
    ∃ C k : ℕ, ∀ {ι : Type u} [Fintype ι] [DecidableEq ι] {M : Model ι} {b : ℕ}
      (d : M.InputBound b), ∃ g : Cells.Columns M,
      LineCells.enumerate g.A g.B g.C (Cells.order M) = M.regions ∧
      work d g ≤ C*(Fintype.card ι + b + 1)^k*(Fintype.card ι + 1)^M.groups.card ∧
      (best (records M) = none ↔ ¬ M.domain.Nonempty) ∧
      ∀ z, best (records M) = some z →
        let s := 3216*(Fintype.card ι + 1)^2*(b+1)
        M.optimal z.1.1 z.1.2 ∧ z.2 = M.obj z.1.1 z.1.2 ∧
          Encoded s z.1.1 ∧ (∀ i, Encoded s (z.1.2 i)) ∧ Encoded s z.2 := by
  obtain ⟨C,k,h⟩ := limit_poly
  refine ⟨C,k,?_⟩
  intro ι _ _ M b d
  obtain ⟨g,eq,hc⟩ := Cells.columns_exist d
  refine ⟨g,eq,(work_le d g le_rfl hc).trans (h _ _ _),empty_iff M,?_⟩
  intro z hz
  obtain ⟨ho,he⟩ := result_optimal hz
  refine ⟨ho,he,?_⟩
  rw [he]
  exact M.trial_size d (records_iff.mp (best_spec hz).1).1

end Minlp.BudgetStar.Model.BitWork
