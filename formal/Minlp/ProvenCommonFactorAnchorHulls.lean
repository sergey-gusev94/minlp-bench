module

public import Minlp.AnchorRationalLawDecomposition
public import Minlp.AnchorReciprocalCuts
public import Minlp.DoubleAnchorRational
public import Mathlib.Data.Nat.Log
public import Mathlib.Data.Rat.Floor
public import Mathlib.Data.List.Sort
public import Mathlib.Data.List.OfFn

@[expose] public section

/-!
# Computing the common-factor call envelope

For rational leaf data, sort one line per leaf and keep the active lines on a
stack. An insertion either stops or removes the top line. Each remaining
intersection contributes its slope jump to the scalar law. We verify the
result against the real hulls and count slope comparisons, stack visits and mixed probes.
-/

namespace Minlp.AnchorEnvelope.Sweep
open Finset

/-- The line with intercept w and slope −q. -/
structure Line where
  q : ℚ
  w : ℚ
  leaf : ℕ
  flip : Bool

noncomputable def Line.eval (x : Line) (t : ℝ) : ℝ := x.w - (x.q : ℝ)*t

def cross (y x : Line) : ℚ := (y.w-x.w)/(y.q-x.q)

private theorem difference {x y : Line} (h : x.q < y.q) (t : ℝ) :
    y.eval t - x.eval t = ((y.q-x.q : ℚ) : ℝ) * ((cross y x : ℝ)-t) := by
  have hp := sub_pos.mpr (Rat.cast_lt (K := ℝ) |>.mpr h)
  unfold Line.eval cross
  push_cast
  field_simp
  ring

private theorem left {x y : Line} {t : ℝ} (h : x.q < y.q) (ht : t ≤ cross y x) :
    x.eval t ≤ y.eval t := by
  rw [← sub_nonneg, difference h]
  exact mul_nonneg (Rat.cast_nonneg.mpr (sub_nonneg.mpr h.le)) (sub_nonneg.mpr ht)

private theorem right {x y : Line} {t : ℝ} (h : x.q < y.q) (ht : (cross y x : ℝ) ≤ t) :
    y.eval t ≤ x.eval t := by
  rw [← sub_nonpos, difference h]
  exact mul_nonpos_of_nonneg_of_nonpos (Rat.cast_nonneg.mpr (sub_nonneg.mpr h.le))
    (sub_nonpos.mpr ht)

/-- The line m−s stays at the bottom of the stack. -/
inductive Stack (m : ℚ)
  | base
  | step (prev : Stack m) (line : Line)

variable {m : ℚ}

def Stack.top : Stack m → Line
  | .base => ⟨1,m,0,false⟩
  | .step _ x => x

noncomputable def Stack.eval : Stack m → ℝ → ℝ
  | .base, t => m-t
  | .step p x, t => max (x.eval t) (p.eval t)

def Stack.atoms : Stack m → List (ℚ × ℚ)
  | .base => []
  | .step p x => (cross p.top x, p.top.q-x.q) :: p.atoms

/-- The previous line attains the old maximum from the new intersection onward. -/
def Stack.Valid : Stack m → Prop
  | .base => True
  | .step p x => p.Valid ∧ x.q < p.top.q ∧
      ∀ t : ℝ, (cross p.top x : ℝ) ≤ t → p.eval t = p.top.eval t

private theorem Stack.top_le (s : Stack m) (t : ℝ) : s.top.eval t ≤ s.eval t := by
  cases s with
  | base => simp [top,Line.eval,eval]
  | step p x => exact le_max_left _ _

/-- Equal slopes retain the larger intercept. The counter records each
inspection of a stack top, including the final one. -/
def Stack.push (x : Line) : Stack m → Stack m × ℕ
  | .base => (.step .base x, 1)
  | .step p y =>
    if x.q = y.q ∧ x.w < y.w then (.step p y, 1)
    else if x.q = y.q ∨ cross y x ≤ cross p.top y then
      let (s,k) := p.push x
      (s,k+1)
    else (.step (.step p y) x, 1)

private theorem Stack.push_spec {s : Stack m} {x : Line}
    (hs : s.Valid) (h : x.q ≤ s.top.q) (hx : x.q < 1) :
    (s.push x).1.Valid ∧ (s.push x).1.top.q = x.q ∧
      (x.q < s.top.q → (s.push x).1.top = x) ∧
      (s.push x).1.atoms.length ≤ s.atoms.length + 1 ∧
      (s.push x).2 + (s.push x).1.atoms.length ≤ s.atoms.length + 2 ∧
      ∀ t, (s.push x).1.eval t = max (x.eval t) (s.eval t) := by
  induction s with
  | base =>
    refine ⟨⟨trivial,hx,?_⟩,rfl,fun _ => rfl,le_rfl,le_rfl,fun _ => rfl⟩
    intro t _
    simp [eval,top,Line.eval]
  | step p y ih =>
    obtain ⟨hp,hy,last⟩ := hs
    change x.q ≤ y.q at h
    rw [push]
    split
    · rename_i hi
      refine ⟨⟨hp,hy,last⟩,hi.1.symm,fun hlt => (hi.1.not_lt hlt).elim,
        Nat.le_succ _,by simp [atoms]; omega,fun t => ?_⟩
      have he : x.eval t ≤ y.eval t := by
        simp only [Line.eval,hi.1]
        exact sub_le_sub (Rat.cast_le.mpr hi.2.le) le_rfl
      exact (max_eq_right (he.trans (le_max_left _ (p.eval t)))).symm
    · rename_i hi
      split
      · rename_i drop
        obtain ⟨hv,hq,ht,hn,hk,he⟩ := ih hp (h.trans hy.le)
        refine ⟨hv,hq,fun _ => ht (h.trans_lt hy),hn.trans (Nat.le_succ _),?_,fun t => ?_⟩
        · simp only [atoms,List.length_cons]
          omega
        have hdom : y.eval t ≤ max (x.eval t) (p.eval t) := by
          rcases h.eq_or_lt with eq|lt
          · have hw : y.w ≤ x.w := le_of_not_gt (fun w => hi ⟨eq,w⟩)
            apply le_max_of_le_left
            simp only [Line.eval,eq]
            exact sub_le_sub (Rat.cast_le.mpr hw) le_rfl
          · have hc := Rat.cast_le (K := ℝ) |>.mpr (drop.resolve_left lt.ne)
            rcases le_total t (cross p.top y : ℝ) with l|r
            · exact le_max_of_le_right ((left hy l).trans (p.top_le t))
            exact le_max_of_le_left (right lt (hc.trans r))
        change (p.push x).1.eval t = max _ (max _ _)
        rw [he, max_left_comm, max_eq_right hdom]
      · rename_i keep
        have lt := h.lt_of_ne (fun e => keep (Or.inl e))
        have hc := Rat.cast_lt (K := ℝ) |>.mpr (lt_of_not_ge (fun e => keep (Or.inr e)))
        refine ⟨⟨⟨hp,hy,last⟩,lt,?_⟩,rfl,fun _ => rfl,le_rfl,
          by simp only [atoms,List.length_cons]; omega,fun _ => rfl⟩
        intro t ht
        have hle := hc.le.trans ht
        rw [eval,last t hle,max_eq_left (right hy hle)]
        rfl

def Stack.sweep (s : Stack m) : List Line → Stack m × ℕ
  | [] => (s,0)
  | x :: xs =>
    let (p,k) := s.push x
    let (r,j) := p.sweep xs
    (r,k+j)

private theorem Stack.sweep_spec {s : Stack m} {L : List Line}
    (hs : s.Valid) (hp : 0 < s.top.q)
    (hL : L.Pairwise fun x y => y.q ≤ x.q)
    (hi : ∀ x ∈ L, 0 < x.q ∧ x.q < 1 ∧ x.q ≤ s.top.q) :
    (s.sweep L).1.Valid ∧ 0 < (s.sweep L).1.top.q ∧
      (s.sweep L).1.atoms.length ≤ s.atoms.length + L.length ∧
      (s.sweep L).2 + (s.sweep L).1.atoms.length ≤ s.atoms.length + 2*L.length ∧
      ∀ t c, (s.sweep L).1.eval t ≤ c ↔ s.eval t ≤ c ∧ ∀ x ∈ L, x.eval t ≤ c := by
  induction L generalizing s with
  | nil => simp [sweep,hs,hp]
  | cons x xs ih =>
    obtain ⟨hle,hor⟩ := List.pairwise_cons.mp hL
    obtain ⟨hpos,hlt,hq⟩ := hi x List.mem_cons_self
    obtain ⟨hv,he,_,hn,hk,hf⟩ := push_spec hs hq hlt
    obtain ⟨hv',hp',hn',hk',hf'⟩ := ih hv (he.symm ▸ hpos) hor (by
      intro y hy
      obtain ⟨h₁,h₂,_⟩ := hi y (List.mem_cons_of_mem x hy)
      exact ⟨h₁,h₂,(hle y hy).trans_eq he.symm⟩)
    simp only [sweep,List.length_cons]
    refine ⟨hv',hp',by omega,by omega,fun t c => ?_⟩
    rw [hf',hf,max_le_iff,List.forall_mem_cons]
    exact ⟨fun h => ⟨h.1.2,h.1.1,h.2⟩,fun h => ⟨⟨h.2.1,h.1⟩,h.2.2⟩⟩

variable {n : ℕ} {a b : ℚ} {q w : Fin n → ℚ}

/-- A surviving leaf keeps its original index and orientation for cut generation. -/
def source (m q w : ℚ) (i : ℕ) : Line :=
  if m*q ≤ w then ⟨q,w,i,false⟩ else ⟨1-q,m-w,i,true⟩

/-- Lines parallel to either exterior line add no constraint under the box bounds. -/
def candidates (m : ℚ) (q w : Fin n → ℚ) : List Line :=
  (List.ofFn fun i => source m (q i) (w i) i).filter
    (fun x => decide (0 < x.q ∧ x.q < 1))

def inputs (m : ℚ) (q w : Fin n → ℚ) : List Line :=
  (candidates m q w).mergeSort (fun x y => decide (y.q ≤ x.q))

def build (m : ℚ) (q w : Fin n → ℚ) : Stack m × ℕ :=
  let (p,k) := (Stack.base (m := m)).sweep (inputs m q w)
  let (s,j) := p.push ⟨0,0,0,false⟩
  (s,k+j)

theorem inputs_mem (x : Line) :
    x ∈ inputs m q w ↔ (∃ j, source m (q j) (w j) j = x) ∧ 0 < x.q ∧ x.q < 1 := by
  simp [inputs,candidates,List.mem_mergeSort]

theorem candidates_length : (candidates m q w).length ≤ n :=
  (List.length_filter_le _ _).trans_eq List.length_ofFn

theorem build_spec (m : ℚ) (q w : Fin n → ℚ) :
    (build m q w).1.Valid ∧ (build m q w).1.top = ⟨0,0,0,false⟩ ∧
      (build m q w).1.atoms.length ≤ n+1 ∧
      (build m q w).2 + (build m q w).1.atoms.length ≤ 2*(n+1) ∧
      ∀ t c, (build m q w).1.eval t ≤ c ↔
        0 ≤ c ∧ m-t ≤ c ∧ ∀ x ∈ inputs m q w, x.eval t ≤ c := by
  have ord : (inputs m q w).Pairwise fun x y => y.q ≤ x.q := by
    unfold inputs
    simpa using List.pairwise_mergeSort (le := fun x y : Line => decide (y.q ≤ x.q))
      (by simp; exact fun _ _ _ h k => le_trans k h)
      (by simp; exact fun _ _ => le_total _ _) _
  have len : (inputs m q w).length ≤ n := by
    unfold inputs
    rw [(List.mergeSort_perm _ _).length_eq]
    exact candidates_length
  obtain ⟨hv,hp,hn,hk,hf⟩ := Stack.sweep_spec (s := Stack.base (m := m))
    trivial one_pos ord (by
      intro x hx
      obtain ⟨_,h₁,h₂⟩ := (inputs_mem x).mp hx
      exact ⟨h₁,h₂,h₂.le⟩)
  obtain ⟨hv',_,ht,hn',hk',hf'⟩ := Stack.push_spec (x := ⟨0,0,0,false⟩) hv hp.le one_pos
  simp only [Stack.atoms,List.length_nil] at hn hk
  simp only [build]
  refine ⟨hv',ht hp,by omega,by omega,fun t c => ?_⟩
  rw [hf',max_le_iff,hf]
  simp [Line.eval,Stack.eval]

private theorem source_iff
    (h : Bounds (a : ℝ) b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    {t c : ℝ} (hz : 0 ≤ c) (hm : m-t ≤ c) :
    (∀ x ∈ inputs m q w, x.eval t ≤ c) ↔ ∀ j,
      (w j : ℝ)-q j*t ≤ c ∧ m-w j-(1-(q j : ℝ))*t ≤ c := by
  have pr (j : Fin n) :
      (source m (q j) (w j) j).eval t ≤ c ↔
        (w j : ℝ)-q j*t ≤ c ∧ m-w j-(1-(q j : ℝ))*t ≤ c := by
    obtain ⟨hl,hu,_⟩ := h.2.2 j
    rw [prune ⟨hl,hu⟩ hz hm]
    by_cases he : m*q j ≤ w j
    · have he' : (m : ℝ)*q j ≤ w j := by exact_mod_cast he
      simp [source,Line.eval,he,he']
    · have he' : ¬ (m : ℝ)*q j ≤ w j := by exact_mod_cast he
      simp [source,Line.eval,he,he']
  constructor
  · intro hx j
    by_cases hi : 0 < (source m (q j) (w j) j).q ∧ (source m (q j) (w j) j).q < 1
    · exact (pr j).mp (hx _ ((inputs_mem _).mpr ⟨⟨j,rfl⟩,hi⟩))
    obtain ⟨hl,hu,lo,up,lo',up'⟩ := h.2.2 j
    dsimp only at hl hu lo up lo' up'
    have e : (q j : ℝ) = 0 ∨ (q j : ℝ) = 1 := by
      have nd : q j = 0 ∨ q j = 1 := by
        have hlo := Rat.cast_nonneg.mp hl
        have hhi : q j ≤ 1 := by exact_mod_cast hu
        unfold source at hi
        split at hi <;> dsimp at hi <;> push Not at hi <;> grind
      exact_mod_cast nd
    rcases e with e|e <;> simp only [e] at lo up lo' up' ⊢ <;> constructor <;> linarith
  · intro hj x hx
    obtain ⟨⟨j,rfl⟩,_⟩ := (inputs_mem x).mp hx
    exact (pr j).mpr (hj j)

abbrev Atoms := List (ℚ × ℚ)

noncomputable def asLaw (L : Atoms) : Law :=
  ⟨L.length,fun i => (L.get i).2,fun i => (L.get i).1⟩

theorem law_sum (L : Atoms) (f : ℚ × ℚ → ℝ) :
    ∑ i, f (L.get i) = (L.map f).sum := by
  rw [← List.sum_ofFn]
  simpa only [List.ofFn_get,Function.comp_def] using congrArg List.sum
    (List.map_ofFn (f := L.get) (g := f)).symm

theorem accounting {s : Stack m} (hs : s.Valid) :
    (asLaw s.atoms).total = 1-(s.top.q : ℝ) ∧
    (asLaw s.atoms).mean = (m : ℝ)-s.top.w ∧
    (∀ i, 0 < (asLaw s.atoms).p i) ∧
    ∀ t, (asLaw s.atoms).call t = s.eval t - s.top.eval t := by
  have pos : ∀ a ∈ s.atoms, 0 < a.2 := by
    induction s with
    | base => simp [Stack.atoms]
    | step p x ih =>
      obtain ⟨hp,h,_⟩ := hs
      rw [Stack.atoms,List.forall_mem_cons]
      exact ⟨sub_pos.mpr h,ih hp⟩
  refine ⟨?_,?_,fun i => Rat.cast_pos.mpr (pos _ (List.get_mem _ _)),?_⟩
  · refine (law_sum s.atoms (fun z => z.2)).trans ?_
    clear pos
    induction s with
    | base => simp [Stack.top,Stack.atoms]
    | step p x ih =>
      rw [Stack.atoms,List.map_cons,List.sum_cons,ih hs.1,Stack.top]
      push_cast
      ring
  · refine (law_sum s.atoms (fun z => (z.2 : ℝ)*z.1)).trans ?_
    clear pos
    induction s with
    | base => simp [Stack.top,Stack.atoms]
    | step p x ih =>
      rw [Stack.atoms,List.map_cons,List.sum_cons,ih hs.1,Stack.top]
      have hp := sub_pos.mpr (Rat.cast_lt (K := ℝ) |>.mpr hs.2.1)
      unfold cross
      push_cast
      field_simp
      ring
  intro t
  refine (law_sum s.atoms (fun z => (z.2 : ℝ)*max ((z.1 : ℝ)-t) 0)).trans ?_
  clear pos
  induction s with
  | base => simp [Stack.top,Stack.atoms,Stack.eval,Line.eval]
  | step p x ih =>
    obtain ⟨hp,h,last⟩ := hs
    rw [Stack.atoms,List.map_cons,List.sum_cons,ih hp,Stack.top,Stack.eval]
    rcases le_total t (cross p.top x : ℝ) with l|r
    · rw [max_eq_left (sub_nonneg.mpr l),← difference h,
        max_eq_right ((left h l).trans (p.top_le t))]
      ring
    · rw [max_eq_right (sub_nonpos.mpr r),last t r,max_eq_left (right h r)]
      ring

private theorem locations {μ : Law}
    (he : μ.Envelope (m : ℝ) (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    (h : Bounds (a : ℝ) b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    (ht : μ.total = 1) (hm : μ.mean = m) (hp : ∀ i, 0 < μ.p i) :
    μ.Valid a b := by
  have hi : μ.call b ≤ 0 := by
    apply (he _ _).mpr
    refine ⟨le_rfl,sub_nonpos.mpr h.2.1,fun j => ?_⟩
    obtain ⟨_,_,_,h₁,_,h₂⟩ := h.2.2 j
    dsimp only at h₁ h₂
    constructor <;> linarith
  have lo : μ.call a ≤ m-(a : ℝ) := by
    apply (he _ _).mpr
    refine ⟨sub_nonneg.mpr h.1,le_rfl,fun j => ?_⟩
    obtain ⟨_,_,h₁,_,h₂,_⟩ := h.2.2 j
    dsimp only at h₁ h₂
    constructor <;> linarith
  intro i
  refine ⟨(hp i).le,?_,?_⟩
  · by_contra! lt
    have hlt : ∑ j, μ.p j * (μ.x j - a) < μ.call a :=
      sum_lt_sum (fun j _ => mul_le_mul_of_nonneg_left (le_max_left _ _) (hp j).le)
        ⟨i,mem_univ _,mul_lt_mul_of_pos_left
          ((sub_neg.mpr lt).trans_le (le_max_right _ _)) (hp i)⟩
    simp only [mul_sub,sum_sub_distrib,← sum_mul] at hlt
    change μ.mean - μ.total*a < μ.call a at hlt
    rw [hm,ht,one_mul] at hlt
    exact hlt.not_ge lo
  · by_contra! lt
    apply hi.not_gt
    exact sum_pos' (fun j _ => mul_nonneg (hp j).le (le_max_right _ _))
      ⟨i,mem_univ _,mul_pos (hp i) ((sub_pos.mpr lt).trans_le (le_max_left _ _))⟩

/-- The stack visits at most 2(n+1) tops after sorting. Its intersections
and slope jumps realize the call envelope, including ties and empty leaf sets. -/
theorem build_envelope
    (h : Bounds (a : ℝ) b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ))) :
    let L := (build m q w).1.atoms
    L.length ≤ n+1 ∧ (build m q w).2 + L.length ≤ 2*(n+1) ∧
      (asLaw L).Fits a b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)) ∧
      (asLaw L).Envelope m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)) := by
  intro L
  obtain ⟨hv,top,hn,hk,hf⟩ := build_spec m q w
  obtain ⟨ht,hm,hp,he⟩ := accounting hv
  simp only [top,Line.eval,Rat.cast_zero,zero_mul,sub_zero] at ht hm he
  have env : (asLaw L).Envelope m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)) := by
    intro t c
    unfold L
    rw [he,hf]
    exact and_congr_right fun hz => and_congr_right fun hmt => source_iff h hz hmt
  have ok := locations env h ht hm hp
  have fit := (env.fits_iff ok ht hm fun j => ⟨(h.2.2 j).1,(h.2.2 j).2.1⟩).mpr
    (fun _ => le_rfl)
  exact ⟨hn,hk,fit,env⟩

def integral (L : Atoms) (f : ℚ → ℚ) : ℚ :=
  (L.map fun z => z.2*f z.1).sum

theorem integral_eq (L : Atoms) (f : ℚ → ℚ) (g : ℝ → ℝ)
    (he : ∀ x : ℚ, (f x : ℝ) = g x) :
    (asLaw L).expect g = (integral L f : ℝ) := by
  refine (law_sum L (fun z => (z.2 : ℝ)*g z.1)).trans ?_
  simp [integral,List.map_map,Function.comp_def,he]

/-- Reciprocal expectation conditional on the original scalar location. -/
def rounded (x : ℚ) : ℚ :=
  (1-(x-⌊x⌋))*(1/⌊x⌋) + (x-⌊x⌋)*(1/⌈x⌉)

theorem rounded_eq (L : Atoms) :
    (asLaw L).rounded.expect (fun x => 1/x) = (integral L rounded : ℝ) := by
  let μ := asLaw L
  let g (x : ℝ) := (1-frac x)*(1/⌊x⌋) + frac x*(1/⌈x⌉)
  refine Eq.trans ?_ (integral_eq L rounded g (by
    intro x
    simp only [rounded,g,frac,Rat.floor_cast,Rat.ceil_cast]
    push_cast
    rfl))
  refine (Fin.sum_univ_add (a := μ.size) (b := μ.size)
    (fun i => μ.rounded.p i * (1/μ.rounded.x i))).trans ?_
  simp only [μ,Law.expect,g,Law.rounded,Fin.append_left,Fin.append_right,mul_add,
    sum_add_distrib,mul_assoc]

/-- After the linear tests, the reciprocal test is one rational sum and a secant. -/
theorem reciprocal_test (ha : 0 < a) (hab : a < b)
    (h : Bounds (a : ℝ) b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ))) (t : ℚ) :
    ((m : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ)) ∈
      convexHull ℝ (graph n a b (fun x => 1/x)) ↔
    integral (build m q w).1.atoms (fun x => 1/x) ≤ t ∧ t ≤ (a+b-m)/(a*b) := by
  have lt : (a : ℝ) < b := Rat.cast_lt.mpr hab
  obtain ⟨hc,sec⟩ := reciprocal (m := (m : ℝ)) (Rat.cast_pos.mpr ha) lt
  obtain ⟨_,_,fit,env⟩ := build_envelope h
  obtain ⟨ρ,_,hρ,e,hull⟩ := hull_interval lt h
  have low := le_antisymm (e.least lt hc hρ fit) (env.least lt hc fit hρ)
  rw [hull _ hc,low,sec,integral_eq _ (fun x => 1/x) _ (by simp)]
  norm_cast

/-- The integer test uses two adjacent integer values per atom, independent
of the width of the interval. -/
theorem integer_test {l u : ℤ} (hl : 0 < l) (hlu : l < u)
    (h : Bounds (l : ℝ) u m (fun j => (q j : ℝ)) (fun j => (w j : ℝ))) (t : ℚ) :
    ((m : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ)) ∈
      convexHull ℝ (integerGraph n l u (fun x => 1/x)) ↔
    integral (build m q w).1.atoms rounded ≤ t ∧ t ≤ ((l : ℚ)+u-m)/(l*u) := by
  let L := (build m q w).1.atoms
  have ha : (0 : ℝ) < l := Int.cast_pos.mpr hl
  have hab : (l : ℝ) < u := Int.cast_lt.mpr hlu
  obtain ⟨hc,sec⟩ := reciprocal (m := (m : ℝ)) ha hab
  have hb : Bounds ((l : ℚ) : ℝ) (u : ℚ) m
      (fun j => (q j : ℝ)) (fun j => (w j : ℝ)) := by simpa using h
  obtain ⟨_,_,fit,env⟩ := build_envelope hb
  have hf : (asLaw L).Fits l u m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)) := by
    simpa only [Rat.cast_intCast] using fit
  obtain ⟨ν,_,hν,he,_,_,test⟩ := integer_hull_interval hlu h
  have cmp {μ ρ : Law} (hμ : μ.Fits l u m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
      (hρ : ρ.Fits l u m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
      (e : μ.Envelope m (fun j => (q j : ℝ)) (fun j => (w j : ℝ))) :
      μ.rounded.expect (fun x => 1/x) ≤ ρ.rounded.expect (fun x => 1/x) := by
    have f := hμ.rounded
    have g := hρ.rounded
    refine expect_le_of_call_le hab hc f.1 g.1 (f.2.1.trans g.2.1.symm)
      (f.2.2.1.trans g.2.2.1.symm) (μ.rounded_integral.call_le ρ.rounded_integral ?_)
    intro k
    rw [(Law.rounded_call hμ.1).2 k,(Law.rounded_call hρ.1).2 k]
    exact (e _ _).mpr (hρ.lower _)
  have eq := le_antisymm (cmp hν hf he) (cmp hf hν env)
  rw [test _ hc,eq,sec,rounded_eq]
  norm_cast

def support (L : Atoms) : Finset ℚ :=
  univ.image fun i => (L.get i).1

def mass (L : Atoms) (x : ℚ) : ℚ :=
  ∑ i, if (L.get i).1 = x then (L.get i).2 else 0

theorem representation (L : Atoms) (f : ℝ → ℝ) :
    (asLaw L).expect f = ∑ x ∈ support L, (mass L x : ℝ)*f x := by
  simp only [mass,Rat.cast_sum,sum_mul]
  rw [sum_comm (s := support L)]
  change (∑ i, ((L.get i).2 : ℝ)*f (L.get i).1) = _
  refine sum_congr rfl fun i _ => ?_
  have hx : (L.get i).1 ∈ support L := mem_image_of_mem _ (mem_univ i)
  rw [sum_eq_single_of_mem _ hx]
  · rw [ite_eq_left rfl]
  intro x _ hne
  rw [ite_eq_right (Ne.symm hne),Rat.cast_zero,zero_mul]

/-- The mixed scan can use the same computed atoms for every pair of
candidate moments. The count includes the stack visits and all mixed probes. -/
theorem joint_test (ha : 0 < a) (hab : a < b)
    (h : Bounds (a : ℝ) b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ))) (v t : ℚ) :
    let L := (build m q w).1.atoms
    (build m q w).2 + L.length +
      DoubleAnchor.Sweep.probeCount (support L) (mass L) a b v t ≤ 2*(n+1)+6*(n+2) ∧
    (((m : ℝ),(v : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ)) ∈
      convexHull ℝ (DoubleAnchor.graph n a b) ↔
      DoubleAnchor.Sweep.checks (support L) (mass L) a b m v t) := by
  intro L
  obtain ⟨hn,hk,fit,env⟩ := build_envelope h
  have card : (support L).card ≤ n+1 :=
    card_image_le.trans (by rw [card_univ,Fintype.card_fin]; exact hn)
  have hint : ∀ x ∈ support L, x ∈ Set.Icc a b := by
    intro x hx
    obtain ⟨i,_,rfl⟩ := mem_image.mp hx
    exact ⟨Rat.cast_le.mp (fit.1 i).2.1,Rat.cast_le.mp (fit.1 i).2.2⟩
  refine ⟨Nat.add_le_add hk (DoubleAnchor.Sweep.probeCount_le _ _ _ _ _ _ card),?_⟩
  rw [DoubleAnchor.hull_iff (Rat.cast_pos.mpr ha) (Rat.cast_lt.mpr hab) fit env,
    DoubleAnchor.Sweep.checks_iff _ _ _ _ _ _ _ ha hab hint (representation L)]

/-- Number of slope comparisons in the merge of two sorted lists. -/
def mergeCount : List Line → List Line → ℕ
  | [], _ | _, [] => 0
  | x::xs, y::ys =>
    if y.q ≤ x.q then mergeCount xs (y::ys) + 1 else mergeCount (x::xs) ys + 1

private theorem mergeCount_le (A B : List Line) : mergeCount A B ≤ A.length + B.length := by
  induction A generalizing B with
  | nil => simp [mergeCount]
  | cons x xs ih =>
    induction B with
    | nil => simp [mergeCount]
    | cons y ys hj =>
      rw [mergeCount]
      have hl := ih (y::ys)
      simp only [List.length_cons] at *
      split <;> omega

/-- Count comparisons using the two sublists and the merge in List.mergeSort. -/
def sortCount : List Line → ℕ
  | [] | [_] => 0
  | x::y::xs =>
    let r := List.MergeSort.Internal.splitInTwo ⟨x::y::xs,rfl⟩
    have _hl := r.1.2
    have _hr := r.2.2
    sortCount r.1 + sortCount r.2 +
      mergeCount (r.1.val.mergeSort fun u v => decide (v.q ≤ u.q))
        (r.2.val.mergeSort fun u v => decide (v.q ≤ u.q))
termination_by L => L.length

theorem sortCount_le (L : List Line) {k : ℕ} (hk : L.length ≤ 2^k) :
    sortCount L ≤ L.length*k := by
  induction k generalizing L with
  | zero =>
    rw [pow_zero] at hk
    match L with
    | [] | [_] => simp [sortCount]
    | _::_::_ => simp at hk
  | succ k ih =>
    rw [pow_succ] at hk
    match L with
    | [] | [_] => simp [sortCount]
    | x::y::xs =>
      let r := List.MergeSort.Internal.splitInTwo ⟨x::y::xs,rfl⟩
      have hl := r.1.2
      have hr := r.2.2
      have eq : r.1.val.length + r.2.val.length = (x::y::xs).length := by omega
      rw [sortCount,Nat.mul_succ]
      refine Nat.add_le_add ?_ ?_
      · conv_rhs => rw [← eq,Nat.add_mul]
        exact Nat.add_le_add (ih r.1.val (by omega)) (ih r.2.val (by omega))
      · apply (mergeCount_le _ _).trans
        rw [(List.mergeSort_perm _ _).length_eq,(List.mergeSort_perm _ _).length_eq]
        exact eq.le

/-- A combined count for the two-anchor test. The terms count slope comparisons,
stack inspections, output atoms and quadratic probes, respectively. -/
theorem work (ha : 0 < a) (hab : a < b)
    (h : Bounds (a : ℝ) b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ))) (v t : ℚ) :
    let L := (build m q w).1.atoms
    sortCount (candidates m q w) + (build m q w).2 + L.length +
      DoubleAnchor.Sweep.probeCount (support L) (mass L) a b v t ≤
      n*Nat.clog 2 (n+2) + 2*(n+1)+6*(n+2) := by
  intro L
  have hc : (candidates m q w).length ≤ n := candidates_length
  have hl : (candidates m q w).length ≤ 2^Nat.clog 2 (n+2) :=
    (hc.trans (by omega : n ≤ n+2)).trans (Nat.le_pow_clog (by decide) _)
  have hs := (sortCount_le _ hl).trans (Nat.mul_le_mul_right _ hc)
  have hp := (joint_test ha hab h v t).1
  simp only [L]
  omega

/-- All scalar and leaf bounds, with comparisons over the rationals. -/
def linear (a b m : ℚ) (q w : Fin n → ℚ) : Prop :=
  a ≤ m ∧ m ≤ b ∧ ∀ j, 0 ≤ q j ∧ q j ≤ 1 ∧ a*q j ≤ w j ∧ w j ≤ b*q j ∧
    a*(1-q j) ≤ m-w j ∧ m-w j ≤ b*(1-q j)

theorem linear_iff : linear a b m q w ↔
    Bounds (a : ℝ) b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)) := by
  simp only [linear,Bounds]
  norm_cast

def accepts (a b m t : ℚ) (q w : Fin n → ℚ) (f : ℚ → ℚ) : Prop :=
  linear a b m q w ∧ integral (build m q w).1.atoms f ≤ t ∧ t ≤ (a+b-m)/(a*b)

/-- The computed reciprocal test gives the exact answer for all rational data.
A positive answer has a short rational witness and a negative one a strict cut. -/
theorem continuous_answer (ha : 0 < a) (hab : a < b) (m t : ℚ) (q w : Fin n → ℚ) :
    let G := graph n a b (fun x => 1/x)
    let z := ((m : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ))
    let yes := accepts a b m t q w (fun x => 1/x)
    (yes ↔ z ∈ convexHull ℝ G) ∧
    (yes → ∃ k ≤ n+3, RationalDecomposition G k m t q w) ∧
    (¬yes → Reciprocal.Separated (convexHull ℝ G) z) := by
  intro G z yes
  have iff : yes ↔ z ∈ convexHull ℝ G := by
    constructor
    · rintro ⟨h,r⟩
      exact (reciprocal_test ha hab (linear_iff.mp h) t).mpr r
    · intro hz
      have lt := Rat.cast_lt (K := ℝ) |>.mpr hab
      have h := (hull_witness lt (reciprocal (m := (m : ℝ)) (Rat.cast_pos.mpr ha) lt).1 hz).1
      exact ⟨linear_iff.mpr h,(reciprocal_test ha hab h t).mp hz⟩
  exact ⟨iff,fun h => rational_hull_witness ha hab (iff.mp h),
    fun h => Reciprocal.continuous_separation ha hab (mt iff.mpr h)⟩

/-- The rational test for consecutive integer ranges specified by their endpoints. -/
theorem integer_answer {l u : ℤ} (hl : 0 < l) (hlu : l < u) (m t : ℚ) (q w : Fin n → ℚ) :
    let G := integerGraph n l u (fun x => 1/x)
    let z := ((m : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ))
    let yes := accepts l u m t q w rounded
    (yes ↔ z ∈ convexHull ℝ G) ∧
    (yes → ∃ k ≤ 2*n+4, RationalDecomposition G k m t q w) ∧
    (¬yes → Reciprocal.Separated (convexHull ℝ G) z) := by
  intro G z yes
  have hb : linear l u m q w ↔
      Bounds (l : ℝ) u m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)) := by
    simpa only [Rat.cast_intCast] using (linear_iff (a := l) (b := u) (m := m) (q := q) (w := w))
  have iff : yes ↔ z ∈ convexHull ℝ G := by
    constructor
    · rintro ⟨h,r⟩
      exact (integer_test hl hlu (hb.mp h) t).mpr r
    · intro hz
      have hc := (reciprocal (m := (m : ℝ)) (Int.cast_pos.mpr hl) (Int.cast_lt.mpr hlu)).1
      have h := (integer_hull_witness hlu hc hz).1
      exact ⟨hb.mpr h,(integer_test hl hlu h t).mp hz⟩
  exact ⟨iff,fun h => rational_integer_witness hl hlu (iff.mp h),
    fun h => Reciprocal.integer_separation hl hlu (mt iff.mpr h)⟩

end Minlp.AnchorEnvelope.Sweep
