module

public import Minlp.StarRepair
public import Minlp.AnchorEnvelope
public import Mathlib.Data.Fintype.Prod
public import Mathlib.LinearAlgebra.Dimension.Constructions

@[expose] public section

/-!
# Exact shared Shor/RLT projection with one upward-slack square

This proves the one-positive-square theorem of
`report/theory/signed-star-hulls/method.tex` by a different route.
Use the common center law from `AnchorEnvelope.small_law`. Its call function
is affine between consecutive support points. Exact midpoint integration
and the shared leaf RLT inequalities bound the second moment of this law
by the supplied PSD diagonal. This avoids a classification of extreme rays.
-/

noncomputable section
namespace Minlp.SignedHulls

open Set AnchorEnvelope StarRepair

/-- Coefficients of an affine form on the center and n leaves. -/
abbrev Coeff (n : ℕ) := ℝ × ℝ × (Fin n → ℝ)
abbrev Moment (n : ℕ) := Coeff n →ₗ[ℝ] Coeff n →ₗ[ℝ] ℝ
abbrev Literal (n : ℕ) := Option (Fin n) × Bool

variable {n : ℕ}
def c : Coeff n := (1,0,0)
def t : Coeff n := (0,1,0)
def y (i : Fin n) : Coeff n := (0,0,Pi.single i 1)

/-- Includes the two constant literals 0 and 1. -/
def lit : Literal n → Coeff n
  | (none,true) => c
  | (none,false) => 0
  | (some i,true) => y i
  | (some i,false) => c - y i

/-- The shared moment matrix in bilinear notation. The center cap is
the only diagonal RLT row left after substituting the leaf diagonals. -/
structure Form (m s : ℝ) (q w : Fin n → ℝ) (B : Moment n) : Prop where
  symm : ∀ u v, B u v = B v u
  psd : ∀ u, 0 ≤ B u u
  norm : B c c = 1
  center : B t c = m
  cap : B t t ≤ m
  slack : B t t ≤ s
  means : ∀ i, B c (y i) = q i
  products : ∀ i, B t (y i) = w i
  diagonal : ∀ i, B (y i) (y i) = q i

/-- Convenient equivalent system with redundant box bounds and explicit
RLT products for all pairs of literals, including complements. -/
structure Shor (m s : ℝ) (q w : Fin n → ℝ) (B : Moment n) : Prop
    extends Form m s q w B where
  bounds : Bounds 0 1 m q w
  pairs : ∀ i j, B (lit i) (lit j) ≤ B c (lit j)

variable {m s : ℝ} {q w : Fin n → ℝ} {B : Moment n}

private def Envelope (μ : Law) (m : ℝ) (q w : Fin n → ℝ) : Prop :=
  ∀ u d, μ.call u ≤ d ↔ 0 ≤ d ∧ m-u ≤ d ∧ ∀ i,
    w i - q i*u ≤ d ∧ m-w i-(1-q i)*u ≤ d

private theorem active {μ : Law} (hB : Shor m s q w B) (he : Envelope μ m q w)
    (u : ℝ) : ∃ i, μ.call u ≤ B t (lit i) - u * B c (lit i) := by
  let f (i : Literal n) := B t (lit i) - u * B c (lit i)
  obtain ⟨i,_,hi⟩ := Finset.exists_max_image Finset.univ f Finset.univ_nonempty
  have aux (j) : f j ≤ f i := hi j (Finset.mem_univ j)
  refine ⟨i,(he u (f i)).mpr ⟨?_,?_,fun j ↦ ⟨?_,?_⟩⟩⟩
  · simpa [f,lit] using aux (none,false)
  · simpa [f,lit,hB.center,hB.norm] using aux (none,true)
  · simpa [f,lit,hB.products,hB.means,mul_comm] using aux (some j,true)
  · simpa [f,lit,map_sub,hB.products,hB.means,hB.center,hB.norm,mul_comm] using aux (some j,false)

/-- A nonnegative sum of literals of total coefficient d. -/
private inductive Mix : Coeff n → ℝ → Prop
  | single (i : Literal n) {d : ℝ} (hd : 0 ≤ d) : Mix (d • lit i) d
  | add {x z : Coeff n} {d e : ℝ} (hx : Mix x d) (hz : Mix z e) : Mix (x+z) (d+e)

private theorem cross (hB : Shor m s q w B) {x z : Coeff n} {d e : ℝ}
    (hx : Mix x d) (hz : Mix z e) : B x z ≤ d * B c z := by
  induction hz with
  | @single i e he =>
    rw [map_smul,map_smul,smul_eq_mul,smul_eq_mul,mul_left_comm d e]
    apply mul_le_mul_of_nonneg_left _ he
    clear he
    induction hx with
    | single j hj =>
      simpa only [map_smul, LinearMap.smul_apply, smul_eq_mul] using
        mul_le_mul_of_nonneg_left (hB.pairs j i) hj
    | add _ _ ha hb =>
      simp only [map_add, LinearMap.add_apply, add_mul]
      exact add_le_add ha hb
  | add _ _ ha hb =>
    rw [map_add,map_add,mul_add]
    exact add_le_add ha hb

private def tail (μ : Law) (a : ℝ) := ∑ i, μ.p i * (max (μ.x i - a) 0)^2

private lemma midpoint {μ : Law} {a b : ℝ} (hab : a ≤ b)
    (hempty : ∀ i, μ.x i ≤ a ∨ b ≤ μ.x i) :
    tail μ a - tail μ b = 2*(b-a)*μ.call ((a+b)/2) := by
  unfold tail Law.call
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ ↦ ?_
  rcases hempty i with hi | hi
  · rw [max_eq_right (show μ.x i-a ≤ 0 by linarith),
        max_eq_right (show μ.x i-b ≤ 0 by linarith),
        max_eq_right (show μ.x i-(a+b)/2 ≤ 0 by linarith)]
    ring
  · rw [max_eq_left (show 0 ≤ μ.x i-a by linarith),
        max_eq_left (show 0 ≤ μ.x i-b by linarith),
        max_eq_left (show 0 ≤ μ.x i-(a+b)/2 by linarith)]
    ring

/-- Split at all atoms of the common center law. The cross term at a
split is paid once by the RLT bound on the mass of the left interval. -/
private theorem interval_certificate {μ : Law} (hB : Shor m s q w B)
    (he : Envelope μ m q w) (I : Finset (Fin μ.size)) (a b : ℝ) (hab : a ≤ b)
    (cover : ∀ i, a < μ.x i → μ.x i < b → i ∈ I) :
    ∃ z : Coeff n, Mix z (b-a) ∧ tail μ a - tail μ b ≤
      2 * B t z - B z z - 2*a*B c z := by
  induction I using Finset.induction_on generalizing a b with
  | empty =>
    have hempty : ∀ i, μ.x i ≤ a ∨ b ≤ μ.x i := by
      intro i
      by_contra! h
      exact Finset.notMem_empty i (cover i h.1 h.2)
    obtain ⟨i,hi⟩ := active hB he ((a+b)/2)
    have hm : Mix ((b-a) • lit i) (b-a) := .single _ (sub_nonneg.mpr hab)
    refine ⟨_,hm,?_⟩
    rw [midpoint hab hempty]
    have hcross := cross hB hm hm
    simp only [map_smul, LinearMap.smul_apply, smul_eq_mul] at hcross ⊢
    linarith [mul_le_mul_of_nonneg_left hi (sub_nonneg.mpr hab)]
  | @insert i I _ ih =>
    by_cases h : a < μ.x i ∧ μ.x i < b
    · obtain ⟨x,hx,h₁⟩ := ih a (μ.x i) h.1.le (fun j hj hj' ↦
        (Finset.mem_insert.mp (cover j hj (hj'.trans h.2))).resolve_left
          (fun e ↦ (ne_of_lt hj') (congrArg μ.x e)))
      obtain ⟨z,hz,h₂⟩ := ih (μ.x i) b h.2.le (fun j hj hj' ↦
        (Finset.mem_insert.mp (cover j (h.1.trans hj) hj')).resolve_left
          (fun e ↦ (ne_of_lt hj) (congrArg μ.x e.symm)))
      refine ⟨x+z,by convert hx.add hz using 1; ring,?_⟩
      simp only [map_add, LinearMap.add_apply]
      linarith [hB.symm x z, cross hB hx hz]
    · apply ih a b hab
      intro j hj hj'
      exact (Finset.mem_insert.mp (cover j hj hj')).resolve_left
        (by rintro rfl; exact h ⟨hj,hj'⟩)

private theorem diagonal_bound {μ : Law} (hB : Shor m s q w B)
    (he : Envelope μ m q w) (hvalid : μ.Valid 0 1) :
    μ.expect (fun x ↦ x^2) ≤ B t t := by
  obtain ⟨z,_,hz⟩ := interval_certificate hB he Finset.univ 0 1 zero_le_one
    (fun _ _ _ ↦ Finset.mem_univ _)
  have h₀ : tail μ 0 = μ.expect (fun x ↦ x^2) := by
    unfold tail Law.expect
    refine Finset.sum_congr rfl fun i _ ↦ ?_
    rw [sub_zero, max_eq_left (hvalid i).2.1]
  have h₁ : tail μ 1 = 0 := by
    refine Finset.sum_eq_zero fun i _ ↦ ?_
    rw [max_eq_right (sub_nonpos.mpr (hvalid i).2.2)]
    ring
  have psd := hB.psd (t-z)
  simp only [map_sub, LinearMap.sub_apply] at psd
  linarith [hB.symm t z]

/-- Conditional Bernoulli replacement attains the requested mean as
the leaf square without disturbing the center-leaf product. -/
private theorem bernoulli (x u : ℝ) (hu : u ∈ Icc (0 : ℝ) 1) :
    (u,u,x*u) ∈ convexHull ℝ (leaf x '' Icc 0 1) := by
  have h₀ : leaf x 0 ∈ convexHull ℝ (leaf x '' Icc 0 1) :=
    subset_convexHull ℝ _ ⟨0,by simp,rfl⟩
  have h₁ : leaf x 1 ∈ convexHull ℝ (leaf x '' Icc 0 1) :=
    subset_convexHull ℝ _ ⟨1,by simp,rfl⟩
  have h := convex_convexHull ℝ _ h₀ h₁ (sub_nonneg.mpr hu.2) hu.1 (by ring)
  simpa [leaf, Prod.smul_mk, Prod.mk_add_mk, mul_comm] using h

private lemma realize {μ : Law} (h : μ.Fits 0 1 m q w) :
    (m, μ.expect (fun x ↦ x^2), fun i ↦ (q i,q i,w i)) ∈ hull (Fin n) := by
  obtain ⟨hv,ht,hm,hs⟩ := h
  choose r hr hrq hrw using hs
  let u (i : Fin n) (j : Fin μ.size) := r i j / μ.p j
  have hu (i j) : u i j ∈ Icc (0 : ℝ) 1 ∧ μ.p j * u i j = r i j := by
    obtain ⟨hl,hh⟩ := hr i j
    rcases (hv j).1.eq_or_lt with hz | hp
    · have rz : r i j = 0 := by linarith
      simp [u,rz]
    exact ⟨⟨div_nonneg hl hp.le,(div_le_one hp).mpr hh⟩,mul_div_cancel₀ _ hp.ne'⟩
  let p (j : Fin μ.size) : StarRepair.Point (Fin n) :=
    (μ.x j, (μ.x j)^2, fun i ↦ (u i j,u i j,μ.x j*u i j))
  have hp (j) : p j ∈ hull (Fin n) :=
    fixed_center (hv j).2 (fun i ↦ bernoulli _ _ (hu i j).1)
  have ha : ∑ j, μ.p j • p j ∈ hull (Fin n) :=
    (convex_convexHull ℝ _).sum_mem (fun j _ ↦ (hv j).1) ht (fun j _ ↦ hp j)
  have e : (∑ j, μ.p j • p j) =
      (m,μ.expect (fun x ↦ x^2),fun i ↦ (q i,q i,w i)) := by
    refine Prod.ext ?_ (Prod.ext ?_ ?_)
    · simpa only [Law.mean,p,Prod.fst_sum,Prod.smul_fst,smul_eq_mul] using hm
    · simp only [p,Prod.snd_sum,Prod.fst_sum,Prod.smul_snd,Prod.smul_fst,
        smul_eq_mul,Law.expect]
    · funext i
      have he (j) := (hu i j).2
      have he' (j) : μ.p j * (μ.x j * u i j) = r i j * μ.x j := by
        rw [mul_comm (μ.x j), ← mul_assoc, he]
      ext <;> simp only [p,Prod.snd_sum,Prod.fst_sum,Prod.smul_snd,Prod.smul_fst,
        Finset.sum_apply, Pi.smul_apply, smul_eq_mul, he, he', hrq, hrw]
  exact e ▸ ha

/-- The center square has upward slack. Leaves in D have downward slack.
For all other leaves the reported square d is unobserved. -/
def Signed (D : Set (Fin n)) (m s : ℝ) (q w d : Fin n → ℝ) : Prop :=
  ∃ a : ℝ, ∃ z : Fin n → Triple, (m,a,z) ∈ hull (Fin n) ∧ a ≤ s ∧
    ∀ i, (z i).1 = q i ∧ (z i).2.2 = w i ∧ (i ∈ D → d i ≤ (z i).2.1)

/-- A single center law with at most n+1 atoms works for all shared
matrices with these prescribed means and products. Its square moment
is no larger than any feasible center diagonal. -/
theorem minimum_center (h : Bounds 0 1 m q w) :
    ∃ μ : Law, μ.size ≤ n+1 ∧ μ.Fits 0 1 m q w ∧
      (m, μ.expect (fun x ↦ x^2), fun i ↦ (q i,q i,w i)) ∈ hull (Fin n) ∧
      ∀ s B, Shor m s q w B → μ.expect (fun x ↦ x^2) ≤ B t t := by
  obtain ⟨μ,hn,hμ,he⟩ := small_law h
  exact ⟨μ,hn,hμ,realize hμ,fun _ _ hB ↦ diagonal_bound hB he hμ.1⟩

/-- A feasible relaxation yields a joint law. Only the auxiliary
leaf-leaf products need to change. -/
theorem Shor.toSigned {D : Set (Fin n)} {d : Fin n → ℝ} (hB : Shor m s q w B)
    (hd : ∀ i ∈ D, d i ≤ q i) : Signed D m s q w d := by
  obtain ⟨μ,_,_,hμ,hle⟩ := minimum_center hB.bounds
  exact ⟨_,_,hμ,(hle _ _ hB).trans hB.slack,fun i ↦ ⟨rfl,rfl,hd i⟩⟩

private theorem bounds_mix {m' a b : ℝ} {q' w' : Fin n → ℝ}
    (h : Bounds 0 1 m q w) (h' : Bounds 0 1 m' q' w')
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b = 1) :
    Bounds 0 1 (a*m+b*m') (a • q + b • q') (a • w + b • w') := by
  obtain ⟨hm,ht,hq⟩ := h
  obtain ⟨hm',ht',hq'⟩ := h'
  refine ⟨add_nonneg (mul_nonneg ha hm) (mul_nonneg hb hm'),
    by nlinarith [mul_le_of_le_one_right ha ht, mul_le_of_le_one_right hb ht'],?_⟩
  intro i
  obtain ⟨h₁,h₂,h₃,h₄,h₅,h₆⟩ := hq i
  obtain ⟨g₁,g₂,g₃,g₄,g₅,g₆⟩ := hq' i
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  refine ⟨?_,?_,?_,?_,?_,?_⟩
  · exact add_nonneg (mul_nonneg ha h₁) (mul_nonneg hb g₁)
  · linarith [mul_le_mul_of_nonneg_left h₂ ha, mul_le_mul_of_nonneg_left g₂ hb]
  · linarith [mul_le_mul_of_nonneg_left h₃ ha, mul_le_mul_of_nonneg_left g₃ hb]
  · linarith [mul_le_mul_of_nonneg_left h₄ ha, mul_le_mul_of_nonneg_left g₄ hb]
  · linarith [mul_le_mul_of_nonneg_left h₅ ha, mul_le_mul_of_nonneg_left g₅ hb]
  · linarith [mul_le_mul_of_nonneg_left h₆ ha, mul_le_mul_of_nonneg_left g₆ hb]

private theorem Shor.mix {m' s' a b : ℝ} {q' w' : Fin n → ℝ} {B' : Moment n}
    (h : Shor m s q w B) (h' : Shor m' s' q' w' B')
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b = 1) :
    Shor (a*m+b*m') (a*s+b*s') (a • q + b • q') (a • w + b • w') (a • B + b • B') := by
  have pair {x y x' y' : ℝ} (h₁ : x ≤ y) (h₂ : x' ≤ y') :
      a*x+b*x' ≤ a*y+b*y' :=
    add_le_add (mul_le_mul_of_nonneg_left h₁ ha) (mul_le_mul_of_nonneg_left h₂ hb)
  refine ⟨?_,bounds_mix h.bounds h'.bounds ha hb hab,
    fun i j ↦ pair (h.pairs i j) (h'.pairs i j)⟩
  constructor
  · intro u v
    change a * B u v + b * B' u v = a * B v u + b * B' v u
    rw [h.symm u v, h'.symm u v]
  · intro u
    exact add_nonneg (mul_nonneg ha (h.psd u)) (mul_nonneg hb (h'.psd u))
  · change a * B c c + b * B' c c = 1
    rw [h.norm,h'.norm,mul_one,mul_one,hab]
  · change a * B t c + b * B' t c = _
    rw [h.center,h'.center]
  · exact pair h.cap h'.cap
  · exact pair h.slack h'.slack
  · intro i
    change a * B c (y i) + b * B' c (y i) = a*q i+b*q' i
    rw [h.means,h'.means]
  · intro i
    change a * B t (y i) + b * B' t (y i) = a*w i+b*w' i
    rw [h.products,h'.products]
  · intro i
    change a * B (y i) (y i) + b * B' (y i) (y i) = a*q i+b*q' i
    rw [h.diagonal,h'.diagonal]

/-- Evaluation of an affine form at a box point. -/
private def ev (x : ℝ) (a : Fin n → ℝ) : Coeff n →ₗ[ℝ] ℝ where
  toFun u := u.1 + u.2.1*x + ∑ i, u.2.2 i * a i
  map_add' := by
    intro u v
    simp [add_mul, Finset.sum_add_distrib]
    ring
  map_smul' := by
    intro r u
    simp [mul_add, mul_assoc, ← Finset.mul_sum]

@[simp] private lemma ev_c (x : ℝ) (a : Fin n → ℝ) : ev x a c = 1 := by
  simp [ev,c]

@[simp] private lemma ev_t (x : ℝ) (a : Fin n → ℝ) : ev x a t = x := by
  simp [ev,t]

@[simp] private lemma ev_y (x : ℝ) (a : Fin n → ℝ) (i : Fin n) : ev x a (y i) = a i := by
  simp [ev,y,Pi.single_apply,ite_mul]

private lemma of_binary {x : ℝ} (hx : x ∈ Icc (0 : ℝ) 1)
    {a : Fin n → ℝ} (ha : ∀ i, a i = 0 ∨ a i = 1) :
    ∃ B, Shor x (x^2) a (fun i ↦ x*a i) B := by
  have hlu (i : Literal n) : ev x a (lit i) ∈ Icc (0 : ℝ) 1 := by
    rcases i with ⟨_ | i, _ | _⟩ <;> simp [lit] <;> rcases ha i with h|h <;> simp [h]
  let B : Moment n := (ev x a).smulRight (ev x a)
  have e (u v) : B u v = ev x a u * ev x a v := rfl
  refine ⟨B, ?_⟩
  have hb : Bounds 0 1 x a (fun i ↦ x*a i) := by
    refine ⟨hx.1,hx.2,fun i ↦ ?_⟩
    rcases ha i with h|h <;> simp [h,hx.1,hx.2]
  have hp (i j : Literal n) : B (lit i) (lit j) ≤ B c (lit j) := by
    rw [e,e,ev_c,one_mul]
    exact mul_le_of_le_one_left (hlu j).1 (hlu i).2
  refine ⟨?_,hb,hp⟩
  constructor
  · intro u v
    rw [e,e,mul_comm]
  · intro u
    rw [e]
    exact mul_self_nonneg _
  · simp [e]
  · simp [e]
  · rw [e,ev_t]
    exact mul_le_of_le_one_right hx.1 hx.2
  · simp [e,sq]
  · simp [e]
  · simp [e]
  · intro i
    rcases ha i with h|h <;> simp [e,h]

private theorem of_atom {x : ℝ} (hx : x ∈ Icc (0 : ℝ) 1)
    {a : Fin n → ℝ} (ha : ∀ i, a i ∈ Icc (0 : ℝ) 1) :
    ∃ B, Shor x (x^2) a (fun i ↦ x*a i) B := by
  have hp : a ∈ convexHull ℝ (Set.univ.pi (fun _ : Fin n ↦ ({0,1} : Set ℝ))) := by
    apply mem_convexHull_pi
    intro i _
    rw [convexHull_pair, segment_eq_Icc zero_le_one]
    exact ha i
  apply mem_convexHull_iff.mp hp {u | ∃ B, Shor x (x^2) u (fun i ↦ x*u i) B}
  · intro z hz
    exact of_binary hx (fun i ↦ by simpa using hz i (mem_univ i))
  · rintro u ⟨B,h⟩ v ⟨B',h'⟩ α β hα hβ hab
    have hm := h.mix h' hα hβ hab
    have he (r : ℝ) : α*r+β*r = r := by rw [← add_mul,hab,one_mul]
    have hw : α • (fun i ↦ x*u i) + β • (fun i ↦ x*v i) =
        (fun i ↦ x*(α • u + β • v) i) := by
      ext i
      simp
      ring
    rw [he x, he (x^2),hw] at hm
    exact ⟨_,hm⟩

private theorem liftable : hull (Fin n) ⊆ {p |
    (∃ B, Shor p.1 p.2.1 (fun i ↦ (p.2.2 i).1) (fun i ↦ (p.2.2 i).2.2) B) ∧
      ∀ i, (p.2.2 i).2.1 ≤ (p.2.2 i).1} := by
  apply convexHull_min
  · rintro _ ⟨x,hx,a,ha,rfl⟩
    refine ⟨of_atom hx ha,fun i ↦ ?_⟩
    change a i^2 ≤ a i
    rw [sq]
    exact mul_le_of_le_one_right (ha i).1 (ha i).2
  · rintro p ⟨⟨B,h⟩,hp⟩ q ⟨⟨B',h'⟩,hq⟩ a b ha hb hab
    exact ⟨⟨_,h.mix h' ha hb hab⟩,fun i ↦ add_le_add
      (mul_le_mul_of_nonneg_left (hp i) ha) (mul_le_mul_of_nonneg_left (hq i) hb)⟩

private theorem signed_iff_shor (D : Set (Fin n)) (m s : ℝ) (q w d : Fin n → ℝ) :
    Signed D m s q w d ↔ (∃ B, Shor m s q w B) ∧ ∀ i ∈ D, d i ≤ q i := by
  constructor
  · rintro ⟨a,z,hz,hs,hd⟩
    obtain ⟨⟨B,h⟩,hle⟩ := liftable hz
    have heq : (fun i ↦ (z i).1) = q := funext fun i ↦ (hd i).1
    have hew : (fun i ↦ (z i).2.2) = w := funext fun i ↦ (hd i).2.1
    change Shor m a (fun i ↦ (z i).1) (fun i ↦ (z i).2.2) B at h
    rw [heq,hew] at h
    exact ⟨⟨B,{h with slack := h.slack.trans hs}⟩,fun i hi ↦
      ((hd i).2.2 hi).trans ((hle i).trans_eq (hd i).1)⟩
  · rintro ⟨⟨B,h⟩,hd⟩
    exact h.toSigned hd

/-- Four off-diagonal RLT rows for means x,y and product z. -/
def Rlt (x y z : ℝ) : Prop := 0 ≤ z ∧ x+y-1 ≤ z ∧ z ≤ x ∧ z ≤ y

private lemma Form.box (h : Form m s q w B) (u : Coeff n) (hu : B u u ≤ B c u) :
    B c u ∈ Icc (0 : ℝ) 1 := by
  have hpsd := h.psd (c-u)
  simp only [map_sub, LinearMap.sub_apply,h.norm,h.symm u c] at hpsd
  exact ⟨(h.psd u).trans hu,by linarith⟩

/-- The box bounds follow from the PSD and diagonal conditions. Each unordered
pair of distinct leaves contributes its four RLT rows just once. -/
theorem shor_iff :
    Shor m s q w B ↔ Form m s q w B ∧ (∀ i, Rlt m (q i) (w i)) ∧
      ∀ i j, i < j → Rlt (q i) (q j) (B (y i) (y j)) := by
  constructor
  · intro h
    refine ⟨h.toForm,?_,?_⟩
    · intro i
      obtain ⟨_,_,hu,hv,ha,hb⟩ := h.bounds.2.2 i
      unfold Rlt
      constructor
      · simpa using hu
      refine ⟨by linarith,by linarith,by linarith⟩
    · intro i j _
      have h₀ := h.pairs (some i,false) (some j,true)
      have h₁ := h.pairs (some i,true) (some j,false)
      have h₂ := h.pairs (some j,true) (some i,true)
      have h₃ := h.pairs (some i,true) (some j,true)
      simp only [lit,map_sub,LinearMap.sub_apply,h.means,h.norm,
        h.symm (y i) c,h.symm (y j) (y i)] at h₀ h₁ h₂ h₃
      exact ⟨by linarith,by linarith,by linarith,by linarith⟩
  · rintro ⟨h,hx,hl⟩
    have hm : m ∈ Icc (0 : ℝ) 1 := by
      rw [← h.center,h.symm t c]
      exact h.box t (by rw [h.symm c t,h.center]; exact h.cap)
    have hq (i) : q i ∈ Icc (0 : ℝ) 1 := by
      rw [← h.means]
      exact h.box (y i) (by rw [h.diagonal,h.means])
    have hp (i j) : Rlt (q i) (q j) (B (y i) (y j)) := by
      rcases lt_trichotomy i j with hij | rfl | hji
      · exact hl i j hij
      · rw [h.diagonal]
        exact ⟨(hq i).1,by linarith [(hq i).2],le_rfl,le_rfl⟩
      · obtain ⟨h₀,h₁,h₂,h₃⟩ := hl j i hji
        rw [h.symm]
        exact ⟨h₀,by linarith,h₃,h₂⟩
    refine ⟨h,⟨hm.1,hm.2,fun i ↦ ?_⟩,?_⟩
    · obtain ⟨h₀,h₁,h₂,h₃⟩ := hx i
      exact ⟨(hq i).1,(hq i).2,by linarith,by linarith,by linarith,by linarith⟩
    · have hcn (j : Literal n) : 0 ≤ B c (lit j) := by
        rcases j with ⟨_ | j,_ | _⟩ <;> simp [lit,h.means,h.norm]
        · exact (hq j).2
        · exact (hq j).1
      rintro ⟨_ | i,_ | _⟩ j
      · simpa [lit] using hcn j
      · exact le_rfl
      · rcases j with ⟨_ | j,_ | _⟩ <;>
          simp [lit,map_sub,h.means,h.norm,h.symm (y i) c]
        · exact (hq i).1
        · obtain ⟨h₀,h₁,h₂,h₃⟩ := hp i j
          linarith
        · exact (hp i j).1
      · rcases j with ⟨_ | j,_ | _⟩ <;>
          simp [lit,map_sub,h.means,h.norm,h.symm (y i) c]
        · exact (hq i).2
        · obtain ⟨h₀,h₁,h₂,h₃⟩ := hp i j
          linarith
        · exact (hp i j).2.2.2

/-- Exactness of the shared Shor/RLT projection for every finite star
with one upward center square and an arbitrary set of downward leaf squares. -/
theorem signed_iff (D : Set (Fin n)) (m s : ℝ) (q w d : Fin n → ℝ) :
    Signed D m s q w d ↔ (∃ B, Form m s q w B ∧ (∀ i, Rlt m (q i) (w i)) ∧
      ∀ i j, i < j → Rlt (q i) (q j) (B (y i) (y j))) ∧ ∀ i ∈ D, d i ≤ q i := by
  simp only [signed_iff_shor,shor_iff]

/-- Matrix order and number of RLT rows in `signed_iff`, excluding slack inequalities. -/
theorem system_size (n : ℕ) : Module.finrank ℝ (Coeff n) = n+2 ∧
    1 + 4*n + 4*(Finset.univ.filter (fun p : Fin n × Fin n ↦ p.1 < p.2)).card =
      2*n^2 + 2*n + 1 := by
  constructor
  · simp only [Coeff,Module.finrank_prod,Module.finrank_self,Module.finrank_fin_fun]
    omega
  · rw [Fintype.card_product_filter_lt,Fintype.card_fin,Nat.choose_two_right,Nat.mul_sub_one]
    rw [sq]
    have he := Nat.even_mul_pred_self n
    obtain ⟨k,hk⟩ := he
    rw [Nat.mul_sub_one] at hk
    have hn : n ≤ n*n := by nlinarith
    omega

end Minlp.SignedHulls
