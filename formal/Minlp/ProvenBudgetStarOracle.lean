module

public import Minlp.BudgetSearch

@[expose] public section

/-!
# Feasibility and encoding lengths for the budget-star oracle

The two endpoint budgets suffice for the initial feasibility test. For the
subsequent polygon search we bound the numerator and denominator of each
candidate coordinate and objective value in terms of the input size. These
are size bounds, independent of how rational arithmetic is implemented.
-/

noncomputable section

namespace Minlp.BudgetStar.Model

open Finset Minlp.PolygonMin

variable {ι : Type*} [Fintype ι] (M : Model ι)

/-- Testing for an empty domain requires no enumeration of weight types. -/
theorem endpoint_feasibility (ord : M.L ≤ M.U) :
    M.domain.Nonempty ↔ min (M.budget M.L) (M.budget M.U) ≤ ∑ i, M.w i ∧
      0 ≤ max (M.budget M.L) (M.budget M.U) := by
  constructor
  · rintro ⟨⟨y,x⟩,hx⟩
    obtain ⟨⟨hl,hu⟩,lo,hi⟩ := (M.feasible_iff y).mp ⟨x,hx⟩
    unfold budget at *
    rcases le_total 0 M.γ with h|h
    · exact ⟨min_le_of_left_le ((add_le_add_right (mul_le_mul_of_nonneg_left hl h) _).trans hi),
        le_max_of_le_right (lo.trans (add_le_add_right (mul_le_mul_of_nonneg_left hu h) _))⟩
    · exact ⟨min_le_of_right_le ((add_le_add_right (mul_le_mul_of_nonpos_left hu h) _).trans hi),
        le_max_of_le_left (lo.trans (add_le_add_right (mul_le_mul_of_nonpos_left hl h) _))⟩
  rintro ⟨lo,hi⟩
  let v := max 0 (min (M.budget M.L) (M.budget M.U))
  have hv : v ∈ Set.uIcc (M.budget M.L) (M.budget M.U) :=
    ⟨le_max_right _ _,max_le hi ((min_le_left _ _).trans (le_max_left _ _))⟩
  have hc : Continuous M.budget := by unfold budget; fun_prop
  obtain ⟨y,hy,he⟩ := intermediate_value_uIcc hc.continuousOn hv
  rw [Set.uIcc_of_le ord] at hy
  obtain ⟨x,hx⟩ := (M.feasible_iff y).mpr ⟨hy,by
    rw [he]
    exact ⟨le_max_left _ _,max_le (sum_nonneg fun i _ => (M.pos i).le) lo⟩⟩
  exact ⟨(y,x),hx⟩

/-- A fraction whose numerator and nonzero denominator have magnitude at most
`2^b`. Allowing signed denominators also covers reciprocals directly. -/
def Encoded (b : ℕ) (x : ℝ) : Prop :=
  ∃ a d : ℤ, d ≠ 0 ∧ |a| ≤ 2^b ∧ |d| ≤ 2^b ∧ x = (a : ℝ) / d

namespace Encoded

variable {b c : ℕ} {x y : ℝ}

theorem mono (hx : Encoded b x) (h : b ≤ c) : Encoded c x := by
  obtain ⟨a,d,ne,ha,hd,rfl⟩ := hx
  have le := pow_le_pow_right₀ (by decide : (1 : ℤ) ≤ 2) h
  exact ⟨a,d,ne,ha.trans le,hd.trans le,rfl⟩

theorem zero : Encoded b 0 :=
  mono (b := 0) ⟨0,1,by norm_num,by norm_num,by norm_num,by norm_num⟩ (Nat.zero_le b)

theorem one : Encoded b 1 :=
  mono (b := 0) ⟨1,1,by norm_num,by norm_num,by norm_num,by norm_num⟩ (Nat.zero_le b)

theorem two : Encoded 1 2 :=
  ⟨2,1,by norm_num,by norm_num,by norm_num,by norm_num⟩

theorem neg (hx : Encoded b x) : Encoded b (-x) := by
  obtain ⟨a,d,ne,ha,hd,rfl⟩ := hx
  exact ⟨-a,d,ne,by rwa [abs_neg],hd,by rw [Int.cast_neg,neg_div]⟩

theorem abs (hx : Encoded b x) : Encoded b |x| := by
  rcases le_total 0 x with h|h
  · rwa [abs_of_nonneg h]
  · rw [abs_of_nonpos h]; exact hx.neg

private theorem prod {a d : ℤ} (ha : |a| ≤ 2^b) (hd : |d| ≤ 2^c) :
    |a*d| ≤ 2^(b+c) := by
  rw [abs_mul,pow_add]
  exact mul_le_mul ha hd (abs_nonneg _) (by positivity)

theorem mul (hx : Encoded b x) (hy : Encoded c y) : Encoded (b+c) (x*y) := by
  obtain ⟨a,d,ne,ha,hd,rfl⟩ := hx
  obtain ⟨u,v,nv,hu,hv,rfl⟩ := hy
  exact ⟨a*u,d*v,mul_ne_zero ne nv,prod ha hu,prod hd hv,by rw [div_mul_div_comm]; push_cast; rfl⟩

theorem div (hx : Encoded b x) (hy : Encoded c y) : Encoded (b+c) (x/y) := by
  obtain ⟨u,v,_,hu,hv,rfl⟩ := hy
  by_cases h : u = 0
  · rw [h,Int.cast_zero,zero_div,div_zero]; exact zero
  rw [div_eq_mul_inv,inv_div]
  exact hx.mul ⟨v,u,h,hv,hu,rfl⟩

theorem add (hx : Encoded b x) (hy : Encoded c y) : Encoded (b+c+1) (x+y) := by
  obtain ⟨a,d,ne,ha,hd,rfl⟩ := hx
  obtain ⟨u,v,nv,hu,hv,rfl⟩ := hy
  refine ⟨a*v+d*u,d*v,mul_ne_zero ne nv,?_,?_,?_⟩
  · rw [pow_succ,mul_two]
    exact (abs_add_le _ _).trans (add_le_add (prod ha hv) (prod hd hu))
  · exact (prod hd hv).trans (pow_le_pow_right₀ (by decide) (Nat.le_succ _))
  · push_cast
    exact div_add_div _ _ (by exact_mod_cast ne) (by exact_mod_cast nv)

theorem sub (hx : Encoded b x) (hy : Encoded c y) : Encoded (b+c+1) (x-y) := by
  rw [sub_eq_add_neg]
  exact hx.add hy.neg

private theorem total {f : ι → ℝ} (h : ∀ i, Encoded b (f i)) :
    Encoded (Fintype.card ι * (b+1)) (∑ i, f i) := by
  suffices ∀ s : Finset ι, Encoded (s.card * (b+1)) (∑ i ∈ s, f i) by
    simpa using this univ
  classical
  intro s
  induction s using Finset.induction_on with
  | empty => rw [sum_empty]; exact zero
  | @insert i s hi ih =>
    rw [sum_insert hi,card_insert_of_notMem hi,Nat.add_mul,one_mul]
    exact ((h i).add ih).mono (by omega)

end Encoded

/-- A common exponent for the input numerators and denominators. -/
structure InputBound (b : ℕ) : Prop where
  L : Encoded b M.L
  U : Encoded b M.U
  β : Encoded b M.β
  γ : Encoded b M.γ
  a₀ : Encoded b M.a₀
  a₁ : Encoded b M.a₁
  a₂ : Encoded b M.a₂
  w : ∀ i, Encoded b (M.w i)
  d : ∀ i, Encoded b (M.d i)
  e : ∀ i, Encoded b (M.e i)
  f : ∀ i, Encoded b (M.f i)

def RowBound (b : ℕ) (r : Row) :=
  Encoded b r.a ∧ Encoded b r.b ∧ Encoded b r.c

def QuadBound (b : ℕ) (q : Quad) :=
  Encoded b q.xx ∧ Encoded b q.xy ∧ Encoded b q.yy ∧
  Encoded b q.x ∧ Encoded b q.y ∧ Encoded b q.c

private theorem RowBound.mono {b c : ℕ} {r : Row} (h : RowBound b r) (le : b ≤ c) :
    RowBound c r := ⟨h.1.mono le,h.2.1.mono le,h.2.2.mono le⟩

private theorem RowBound.opposite {b : ℕ} {r : Row} (h : RowBound b r) :
    RowBound b (Model.opposite r) := ⟨h.1.neg,h.2.1.neg,h.2.2.neg⟩

def rowBits (n b : ℕ) := n*(6*b+5) + 4*b + 4
def quadBits (n b : ℕ) := n*(3*b + 4*rowBits n b + 4) + b + 1

namespace InputBound

variable {M : Model ι} {b : ℕ} (d : M.InputBound b)

local notation "N" => Fintype.card ι
local notation "R" => rowBits N b
local notation "Q" => quadBits N b

include d

private theorem price : Encoded R M.bound := by
  have term (i : ι) :=
    ((((d.e i).abs.mul (d.L.abs.add d.U.abs)).add
      (d.f i).abs).add (Encoded.two.mul (d.d i).abs)).div (d.w i)
  have h := Encoded.total term
  exact h.mono (by unfold rowBits; ring_nf; omega)

omit [Fintype ι] in
theorem boundary (t : Cut ι) : RowBound (4*b+3) (M.boundary t) := by
  rcases t with ⟨i,k⟩|⟨i,v⟩
  · exact ⟨((d.e k).sub (d.e i)).mono (by omega), Encoded.zero,
      (((d.d k).add (d.f k)).sub ((d.d i).add (d.f i))).mono (by omega)⟩
  · have h : Encoded (1+b) (if v then 2*M.d i else 0) := by
      split
      · exact Encoded.two.mul (d.d i)
      · exact Encoded.zero
    exact ⟨(d.e i).mono (by omega),(d.w i).mono (by omega),((d.f i).add h).mono (by omega)⟩

private theorem gap {X : ι → Row} (h : ∀ i, RowBound (2*b+1) (X i)) :
    RowBound (N*(3*b+2)+b+1) (M.gap X) := by
  have cost {f : ι → ℝ} (hf : ∀ i, Encoded (2*b+1) (f i)) :
      Encoded (N*(3*b+2)) (∑ i, M.w i*f i) :=
    (Encoded.total fun i => (d.w i).mul (hf i)).mono (Nat.mul_le_mul_left _ (by omega))
  exact ⟨(d.γ.sub (cost fun i => (h i).1)).mono (by omega),
    (cost fun i => (h i).2.1).neg.mono (by omega),
    (d.β.sub (cost fun i => (h i).2.2)).mono (by omega)⟩

variable [DecidableEq ι]

private theorem clip (u : ↥M.regions) (i : ι) : RowBound (2*b+1) (M.clipRow u i) := by
  unfold clipRow
  split
  · exact ⟨Encoded.zero,Encoded.zero,Encoded.zero⟩
  split
  · have h := Encoded.two.mul (d.d i)
    exact ⟨((d.e i).neg.div h).mono (by omega),((d.w i).neg.div h).mono (by omega),
      ((d.f i).neg.div h).mono (by omega)⟩
  · exact ⟨Encoded.zero,Encoded.zero,Encoded.one⟩

private theorem base (u : ↥M.regions) (S : Finset ι) (i : ι) :
    RowBound (2*b+1) (M.baseRows u S i) := by
  unfold baseRows
  split
  · exact d.clip u i
  refine ⟨Encoded.zero,Encoded.zero,?_⟩
  split
  · exact Encoded.one
  · exact Encoded.zero

private theorem forced (u : ↥M.regions) (S : Finset ι) (j : ι) :
    RowBound (N*(3*b+2)+b+1+b) (M.forced j (M.baseRows u S)) := by
  obtain ⟨a,e,f⟩ := d.gap (d.base u S)
  exact ⟨a.div (d.w j),e.div (d.w j),f.div (d.w j)⟩

theorem leaves (u : ↥M.regions) (c : M.Choice) (i : ι) :
    RowBound R (M.leafRows u c i) := by
  rcases c with _|⟨j,k⟩
  · exact (d.clip u i).mono (by unfold rowBits; omega)
  simp only [leafRows]
  by_cases he : i = j.val
  · rw [he,Function.update_self]
    have := Nat.mul_le_mul_left N (show 3*b+2 ≤ 6*b+5 by omega)
    exact (d.forced u _ _).mono (by unfold rowBits; omega)
  · rw [Function.update_of_ne he]
    exact (d.base u _ _).mono (by unfold rowBits; omega)

theorem constraints (u : ↥M.regions) (c : M.Choice) :
    ∀ r ∈ M.constraints u c, RowBound R r := by
  classical
  rw [Model.constraints,forall_mem_union,forall_mem_union,forall_mem_image]
  refine ⟨⟨?_,?_⟩,?_⟩
  · intro t _
    have h := (d.boundary t).mono (show 4*b+3 ≤ R by unfold rowBits; omega)
    unfold side
    split
    · exact h
    · exact h.opposite
  · have le : b ≤ R := by unfold rowBits; omega
    simp only [rectangle,forall_mem_insert,mem_singleton,forall_eq]
    exact ⟨⟨Encoded.one,Encoded.zero,d.L.neg.mono le⟩,
      ⟨Encoded.one.neg,Encoded.zero,d.U.mono le⟩,⟨Encoded.zero,Encoded.one,d.price⟩,
      ⟨Encoded.zero,Encoded.one.neg,d.price⟩⟩
  · have := Nat.mul_le_mul_left N (show 3*b+2 ≤ 6*b+5 by omega)
    rcases c with _|⟨j,k⟩ <;> simp only [budgetRows,forall_mem_insert,mem_singleton,forall_eq]
    · have h := (d.gap (d.clip u)).mono (show N*(3*b+2)+b+1 ≤ R by unfold rowBits; omega)
      exact ⟨h,h.opposite⟩
    · have h := d.forced u (M.selected u j k) j
      have h' := h.mono (show N*(3*b+2)+b+1+b ≤ R by unfold rowBits; omega)
      exact ⟨h',h'.1.neg,h'.2.1.neg,
        ((Encoded.one (b := 0)).sub h.2.2).mono (by unfold rowBits; omega)⟩

omit [DecidableEq ι] in
private theorem leafQuad (i : ι) {r : Row} (h : RowBound R r) :
    QuadBound (3*b+4*R+3) (M.leafQuad i r) := by
  obtain ⟨a,u,c⟩ := h
  have hd := d.d i
  have he := d.e i
  have hf := d.f i
  have h₂ := Encoded.two.mul hd
  exact ⟨(((hd.mul a).mul a).add (he.mul a)).mono (by omega),
    (((h₂.mul a).mul u).add (he.mul u)).mono (by omega),
    ((hd.mul u).mul u).mono (by omega),
    ((((h₂.mul a).mul c).add (he.mul c)).add (hf.mul a)).mono (by omega),
    (((h₂.mul u).mul c).add (hf.mul u)).mono (by omega),
    (((hd.mul c).mul c).add (hf.mul c)).mono (by omega)⟩

theorem objective (u : ↥M.regions) (c : M.Choice) :
    QuadBound Q (M.objective u c) := by
  have h (i : ι) := d.leafQuad i (d.leaves u c i)
  exact ⟨(d.a₂.add (Encoded.total fun i => (h i).1)).mono (by unfold quadBits; ring_nf; omega),
    (Encoded.total fun i => (h i).2.1).mono (by unfold quadBits; ring_nf; omega),
    (Encoded.total fun i => (h i).2.2.1).mono (by unfold quadBits; ring_nf; omega),
    (d.a₁.add (Encoded.total fun i => (h i).2.2.2.1)).mono (by unfold quadBits; ring_nf; omega),
    (Encoded.total fun i => (h i).2.2.2.2.1).mono (by unfold quadBits; ring_nf; omega),
    (d.a₀.add (Encoded.total fun i => (h i).2.2.2.2.2)).mono (by unfold quadBits; ring_nf; omega)⟩

end InputBound

private theorem intersect_size {t : ℕ} {r s : Row} (hr : RowBound t r) (hs : RowBound t s) :
    Encoded (8*t+2) (intersect r s).1 ∧ Encoded (8*t+2) (intersect r s).2 := by
  obtain ⟨ra,rb,rc⟩ := hr
  obtain ⟨sa,sb,sc⟩ := hs
  have h := (ra.mul sb).sub (rb.mul sa)
  exact ⟨(((rb.mul sc).sub (rc.mul sb)).div h).mono (by omega),
    (((rc.mul sa).sub (ra.mul sc)).div h).mono (by omega)⟩

private theorem candidate_size {r w : ℕ} {S : Finset Row} {q : Quad} {p : ℝ × ℝ}
    (hS : ∀ l ∈ S, RowBound r l) (hq : QuadBound w q) (hp : p ∈ candidates S q) :
    Encoded (8*(2*r+2*w+2)+2) p.1 ∧ Encoded (8*(2*r+2*w+2)+2) p.2 := by
  obtain ⟨xx,xy,yy,x,y,_⟩ := hq
  have le : r ≤ 2*r+2*w+2 := by omega
  have h : w ≤ 2*r+2*w+2 := by omega
  rcases mem_insert.mp hp with rfl | hp
  · exact intersect_size (r := q.dx) (s := q.dy)
      ⟨(Encoded.two.mul xx).mono (by omega),xy.mono h,x.mono h⟩
      ⟨xy.mono h,(Encoded.two.mul yy).mono (by omega),y.mono h⟩
  rcases mem_union.mp hp with edge | vertex
  · obtain ⟨l,hl,rfl⟩ := mem_image.mp edge
    obtain ⟨a,b,_⟩ := hS l hl
    exact intersect_size (s := q.edge l) ((hS l hl).mono le)
      ⟨(((Encoded.two.mul b).mul xx).sub (a.mul xy)).mono (by omega),
        ((b.mul xy).sub ((Encoded.two.mul a).mul yy)).mono (by omega),
        ((b.mul x).sub (a.mul y)).mono (by omega)⟩
  · obtain ⟨⟨l,s⟩,hs,rfl⟩ := mem_image.mp vertex
    exact intersect_size ((hS l (mem_product.mp hs).1).mono le)
      ((hS s (mem_product.mp hs).2).mono le)

private theorem eval_size {b t : ℕ} {q : Quad} {p : ℝ × ℝ} (hq : QuadBound b q)
    (hx : Encoded t p.1) (hy : Encoded t p.2) : Encoded (6*b+8*t+5) (q.eval p) := by
  rw [Quad.eval,sq,sq]
  obtain ⟨xx,xy,yy,x,y,f⟩ := hq
  exact ((((((xx.mul (hx.mul hx)).add ((xy.mul hx).mul hy)).add (yy.mul (hy.mul hy))).add
    (x.mul hx)).add (y.mul hy)).add f).mono (by omega)

variable [DecidableEq ι] {b : ℕ}

/-- Every trial point and its value have representations with a number of
bits linear in the input coefficient bound and quadratic in the leaf count.
The estimates count even repeated uses of the same denominator separately. -/
theorem trial_size (d : M.InputBound b) {z : ℝ × (ι → ℝ)} (hz : z ∈ M.trials) :
    let k := 3216*(Fintype.card ι + 1)^2*(b+1)
    Encoded k z.1 ∧ (∀ i, Encoded k (z.2 i)) ∧ Encoded k (M.obj z.1 z.2) := by
  classical
  obtain ⟨u,c,_,p,hp,rfl⟩ := M.mem_trials.mp hz
  have hq := d.objective u c
  obtain ⟨hx,hy⟩ := candidate_size (d.constraints u c) hq (mem_filter.mp hp).1
  let n := Fintype.card ι
  have le : 134*quadBits n b + 131*rowBits n b + 149 ≤ 3216*(n+1)^2*(b+1) := by
    unfold quadBits rowBits
    ring_nf
    omega
  unfold n at le
  refine ⟨hx.mono (by omega),fun i => ?_,?_⟩
  · obtain ⟨a,e,f⟩ := d.leaves u c i
    exact (((a.mul hx).add (e.mul hy)).add f).mono (by omega)
  · change Encoded (3216*(Fintype.card ι + 1)^2*(b+1)) (M.obj p.1 (M.liftPoint u c p))
    rw [← M.objective_eval]
    exact (eval_size hq hx hy).mono (by omega)

end Minlp.BudgetStar.Model
