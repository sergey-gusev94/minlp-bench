module

public import Minlp.AnchorBitWorkStack
public import Minlp.AnchorBitWorkSupports

@[expose] public section

/-!
# Linear-time emission of a strict lower cut

At neighboring support locations we subtract the supporting affine functions.
The intervening active leaf supplies the mass and first moment that multiply
the two differences. The resulting expression telescopes on the candidate.
On any graph point the leaf or its complement is in the unit interval,
so the expression stays below the anchor.
-/

namespace Minlp.AnchorEnvelope.Sweep
open Finset

variable {n k W : ℕ} {a b m t u : ℚ} {q w : Fin n → ℚ} {S : Set ℚ}
  {F : ℝ → ℝ} {T : ℚ → Tangent} {test : ℚ → ℚ}
  {s : Stack m} {x : Line} {f : Point n → ℝ}

/-- Size of an affine expression with every coefficient in the output registers. -/
inductive Priced (S : Set ℚ) : (Point n → ℝ) → ℕ → Prop
  | constant {r : ℚ} (h : r ∈ S) : Priced S (fun _ => (r : ℝ)) 1
  | mean : Priced S (fun y => y.1) 1
  | anchor : Priced S (fun y => y.2.1) 1
  | mass (i : Fin n) : Priced S (fun y => y.2.2.1 i) 1
  | moment (i : Fin n) : Priced S (fun y => y.2.2.2 i) 1
  | add {f g : Point n → ℝ} {i j : ℕ} (hf : Priced S f i) (hg : Priced S g j) :
      Priced S (fun y => f y + g y) (i+j+1)
  | sub {f g : Point n → ℝ} {i j : ℕ} (hf : Priced S f i) (hg : Priced S g j) :
      Priced S (fun y => f y - g y) (i+j+1)
  | scale {r : ℚ} {f : Point n → ℝ} {i : ℕ} (hr : r ∈ S) (hf : Priced S f i) :
      Priced S (fun y => (r:ℝ)*f y) (i+1)
  | pad {f : Point n → ℝ} {i j : ℕ} (hf : Priced S f i) (h : i ≤ j) :
      Priced S f j

theorem Priced.extend {R : Set ℚ} (h : Priced S f k) (e : S ⊆ R) : Priced R f k := by
  induction h with
  | constant h => exact .constant (e h)
  | mean => exact .mean
  | anchor => exact .anchor
  | mass i => exact .mass i
  | moment i => exact .moment i
  | add _ _ i j => exact .add i j
  | sub _ _ i j => exact .sub i j
  | scale h _ i => exact .scale (e h) i
  | pad _ h i => exact .pad i h

theorem Priced.affine (h : Priced S f k) : Reciprocal.AffineQ (n := n) f := by
  induction h with
  | constant _ => exact .const _
  | mean => exact .mean
  | anchor => exact .anchor
  | mass i => exact .mass i
  | moment i => exact .moment i
  | add _ _ i j => exact .add i j
  | sub _ _ i j => exact .sub i j
  | scale _ _ i => exact .scale _ i
  | pad _ _ i => exact i

theorem Priced.combo (h : Priced S f k) (x y : Point n) {r s : ℝ} (e : r+s = 1) :
    f (r • x + s • y) = r*f x + s*f y := by
  induction h with
  | constant _ => rw [← add_mul,e,one_mul]
  | mean | anchor | mass | moment => rfl
  | add _ _ i j => dsimp only; rw [i,j]; ring
  | sub _ _ i j => dsimp only; rw [i,j]; ring
  | scale _ _ i => dsimp only; rw [i]; ring
  | pad _ _ i => exact i

noncomputable def candidate (m t : ℚ) (q w : Fin n → ℚ) : Point n :=
  ((m:ℝ),(t:ℝ),fun j => (q j:ℝ),fun j => (w j:ℝ))

noncomputable def Line.weight (x : Line) (y : Point n) : ℝ :=
  if h : x.leaf < n then
    if x.flip then 1-y.2.2.1 ⟨x.leaf,h⟩ else y.2.2.1 ⟨x.leaf,h⟩
  else 0

noncomputable def Line.product (x : Line) (y : Point n) : ℝ :=
  if h : x.leaf < n then
    if x.flip then y.1-y.2.2.2 ⟨x.leaf,h⟩ else y.2.2.2 ⟨x.leaf,h⟩
  else 0

theorem Origin.coordinates (h : Origin m q w x) (t : ℚ) :
    x.weight (candidate m t q w) = x.q ∧ x.product (candidate m t q w) = x.w := by
  obtain ⟨⟨j,rfl⟩,_⟩ := (inputs_mem _).mp h
  unfold source
  split <;> simp [Line.weight,Line.product,candidate]

theorem Origin.price (h : Origin m q w x) (ho : 1 ∈ S) :
    Priced (n := n) S x.weight 3 ∧ Priced (n := n) S x.product 3 := by
  obtain ⟨⟨j,rfl⟩,_⟩ := (inputs_mem _).mp h
  unfold source Line.weight Line.product
  split
  · exact ⟨by simpa using
      (Priced.pad (Priced.mass (S := S) j) (by decide : 1 ≤ 3)),
      by simpa using
        (Priced.pad (Priced.moment (S := S) j) (by decide : 1 ≤ 3))⟩
  exact ⟨by simpa using
    (Priced.sub (Priced.constant ho) (Priced.mass j)),
    by simpa using
      (Priced.sub (S := S) Priced.mean (Priced.moment j))⟩

def Box (y : Point n) :=
  ∀ j, y.2.2.1 j ∈ Set.Icc (0:ℝ) 1 ∧ y.2.2.2 j = y.1*y.2.2.1 j

theorem Line.on_graph (x : Line) {y : Point n} (h : Box y) :
    x.weight y ∈ Set.Icc (0:ℝ) 1 ∧ x.product y = y.1*x.weight y := by
  unfold weight product
  split
  · rename_i hi
    obtain ⟨⟨lo,up⟩,eq⟩ := h ⟨x.leaf,hi⟩
    split
    · exact ⟨⟨by linarith,by linarith⟩,by rw [eq]; ring⟩
    exact ⟨⟨lo,up⟩,eq⟩
  simp

/-- Read the stack from its largest remaining intersection downward. The
parameter u is the node immediately above the remaining intersections. -/
noncomputable def Stack.cut (T : ℚ → Tangent) : Stack m → ℚ → Point n → ℝ
  | .base, u, y => (T u).atX y.1
  | .step p x, u, y =>
    let r := cross p.top x
    p.cut T r y + ((((T u).c-(T r).c : ℚ):ℝ)*x.weight y +
      (((T u).d-(T r).d : ℚ):ℝ)*x.product y)

def Stack.cutTrace (T : ℚ → Tangent) (test : ℚ → ℚ) : Stack m → ℚ → Set ℚ
  | .base, u => {test u,(T u).c,(T u).d}
  | .step p x, u =>
    let r := cross p.top x
    p.cutTrace T test r ∪ {test u,(T u).c-(T r).c,(T u).d-(T r).d}

theorem Stack.cut_emits (hs : Bound S W) (hc : Cheap S T test)
    (hl : Holds S s.atoms) (h : u ∈ S) :
    Emits S W (3*(s.atoms.length+1)) (s.cutTrace T test u) := by
  induction s generalizing u with
  | base =>
    obtain ⟨e,_,_,x,y,_,_⟩ := hc _ h
    exact .cons hs e (.pair hs (x.short (by omega)) (y.short (by omega)))
  | step p x ih =>
    obtain ⟨hr,hp⟩ := List.forall_mem_cons.mp (show
        ∀ z ∈ (cross p.top x,p.top.q-x.q)::p.atoms, z.1 ∈ S ∧ z.2 ∈ S from hl)
    obtain ⟨e,_,_,c,d,_,_⟩ := hc _ h
    obtain ⟨_,_,_,c',d',_,_⟩ := hc _ hr.1
    rw [atoms,List.length_cons,Nat.mul_succ]
    exact (ih hp hr.1).keep (.cons hs e
      (.pair hs ((c.sub c').short (by omega)) ((d.sub d').short (by omega))))

theorem Stack.cut_price (h : s.All (Origin m q w)) (ho : 1 ∈ S)
    (e : s.cutTrace T test u ⊆ S) :
    Priced (n := n) S (s.cut T u) (10*s.atoms.length+4) := by
  induction s generalizing u with
  | base =>
    have c := e (show (T u).c ∈ cutTrace T test (.base (m := m)) u by simp [cutTrace])
    have d := e (show (T u).d ∈ cutTrace T test (.base (m := m)) u by simp [cutTrace])
    exact Priced.add (i := 2) (j := 1) (.scale d .mean) (.constant c)
  | step p x ih =>
    let r := cross p.top x
    have i := ih (u := r) h.1 (fun _ he => e (Or.inl he))
    obtain ⟨a,b⟩ := Origin.price h.2 ho
    have c : (T u).c-(T r).c ∈ S := e (Or.inr (by simp [r]))
    have d : (T u).d-(T r).d ∈ S := e (Or.inr (by simp [r]))
    rw [atoms,List.length_cons]
    exact (i.add ((Priced.scale c a).add (Priced.scale d b))).pad (by omega)

def Inside (a b : ℚ) (L : Atoms) :=
  ∀ z ∈ L, (z.1 : ℝ) ∈ Set.Icc (a : ℝ) b

theorem Inside.of_valid {L : Atoms} (h : (asLaw L).Valid a b) : Inside a b L := by
  intro z hz
  obtain ⟨i,rfl⟩ := List.mem_iff_get.mp hz
  exact (h i).2

theorem expect_cons (x r : ℚ) (L : Atoms) (F : ℝ → ℝ) :
    (asLaw ((x,r)::L)).expect F = (r:ℝ)*F x+(asLaw L).expect F := by
  have eq (M : Atoms) : (asLaw M).expect F =
      (M.map fun z => (z.2 : ℝ)*F z.1).sum :=
        law_sum M (fun z => (z.2 : ℝ)*F z.1)
  rw [eq,eq,List.map_cons,List.sum_cons]

theorem cross_eq {x y : Line} (h : x.q < y.q) :
    ((y.q:ℝ)-x.q)*cross y x = (y.w:ℝ)-x.w := by
  have e := mul_div_cancel₀ (y.w-x.w) (sub_ne_zero.mpr h.ne')
  unfold cross
  exact_mod_cast e

/-- A partial stack contributes its completed atoms and one last affine
piece weighted by the coordinates of its top line. -/
theorem Stack.cut_at (hv : s.Valid) (h : s.All (Origin m q w))
    (hi : Inside a b s.atoms) (hc : Touch a b F T) (u t : ℚ) :
    s.cut T u (candidate m t q w) = (asLaw s.atoms).expect F +
      ((T u).d*s.top.w+(T u).c*(s.top.q:ℝ)) := by
  induction s generalizing u with
  | base =>
    rw [atoms,top,cut,Tangent.atX]
    have empty : (asLaw []).expect F = 0 :=
      (law_sum [] (fun z => (z.2 : ℝ)*F z.1)).trans (by simp)
    simp [candidate,empty]
  | step p x ih =>
    let r := cross p.top x
    have hi' : Inside a b p.atoms := fun _ hz => hi _ (List.mem_cons_of_mem _ hz)
    have hr : (r : ℝ) ∈ Set.Icc (a : ℝ) b := hi _ List.mem_cons_self
    obtain ⟨a',b'⟩ := Origin.coordinates h.2 t
    have eq := congrArg (fun z : ℝ => (T r).d*z) (cross_eq hv.2.1)
    rw [cut]
    rw [ih hv.1 h.1 hi',a',b',atoms,expect_cons,(hc _ hr).1,Tangent.atX,top]
    push_cast
    unfold r at eq
    linarith only [eq]

theorem Touch.order {r u : ℚ} (hc : Touch a b F T)
    (hr : (r:ℝ) ∈ Set.Icc (a : ℝ) b) (hu : (u:ℝ) ∈ Set.Icc (a : ℝ) b)
    (lt : r < u) (y : ℝ) :
    (y ≤ r → (T u).atX y ≤ (T r).atX y) ∧
    (u ≤ y → (T r).atX y ≤ (T u).atX y) := by
  have left := ((hc _ hu).2 r hr).trans_eq (hc r hr).1
  have right := ((hc _ hr).2 u hu).trans_eq (hc u hu).1
  unfold Tangent.atX at *
  have e : ((T r).d:ℝ) ≤ (T u).d := by
    by_contra! bad
    have diff := sub_pos.mpr (Rat.cast_lt (K := ℝ) |>.mpr lt)
    linarith only [left,right,mul_pos (sub_pos.mpr bad) diff]
  constructor
  · intro h
    linarith only [left,mul_nonneg (sub_nonneg.mpr e) (sub_nonneg.mpr h)]
  intro h
  linarith only [right,mul_nonneg (sub_nonneg.mpr e) (sub_nonneg.mpr h)]

theorem Stack.cut_le (hi : Inside a b s.atoms) (hc : Touch a b F T)
    (hu : (u:ℝ) ∈ Set.Icc (a : ℝ) b) (hd : Desc ((u,0)::s.atoms))
    {y : Point n} (hy : Box y) (hz : y.1 ∈ Set.Icc (a : ℝ) b) :
    s.cut T u y ≤ F y.1 ∧ ((u:ℝ) ≤ y.1 → s.cut T u y ≤ (T u).atX y.1) := by
  induction s generalizing u with
  | base => exact ⟨(hc _ hu).2 _ hz,fun _ => le_rfl⟩
  | step p x ih =>
    let r := cross p.top x
    have hr : (r:ℝ) ∈ Set.Icc (a : ℝ) b := hi _ List.mem_cons_self
    have hi' : Inside a b p.atoms := fun _ e => hi _ (List.mem_cons_of_mem _ e)
    obtain ⟨lt,ord⟩ := List.pairwise_cons.mp hd
    have e : r < u := lt _ List.mem_cons_self
    have ord' : Desc ((r,0)::p.atoms) := by
      obtain ⟨b,c⟩ := List.pairwise_cons.mp ord
      exact List.pairwise_cons.mpr ⟨b,c⟩
    obtain ⟨left,right⟩ := hc.order hr hu e y.1
    obtain ⟨low,high⟩ := ih hi' hr ord'
    obtain ⟨⟨h₁,h₂⟩,prod⟩ := x.on_graph hy
    have eq : (step p x).cut T u y = p.cut T r y + x.weight y *
        ((T u).atX y.1-(T r).atX y.1) := by
      rw [cut,prod,Tangent.atX,Tangent.atX]
      dsimp only [r]
      push_cast
      ring
    rw [eq]
    constructor
    · rcases le_total y.1 (r:ℝ) with l|g
      · exact (add_le_of_nonpos_right
          (mul_nonpos_of_nonneg_of_nonpos h₁ (sub_nonpos.mpr (left l)))).trans low
      have l := mul_le_mul_of_nonneg_left ((hc _ hr).2 _ hz) (sub_nonneg.mpr h₂)
      have g' := mul_le_mul_of_nonneg_left ((hc _ hu).2 _ hz) h₁
      linarith only [high g,l,g']
    intro h
    have g := (Rat.cast_le.mpr e.le).trans h
    linarith only [high g,mul_nonneg (sub_nonneg.mpr h₂) (sub_nonneg.mpr (right h))]

/-- The emitted affine minorant reads only the retained leaf tags.
It coincides with the entire anchor expectation on the tested candidate. -/
theorem lower_cut (hs : Bound S W) (ho : 1 ∈ S)
    (hl : Holds S (build m q w).1.atoms) (hi : Inside a b (build m q w).1.atoms)
    (hc : Touch a b F T) (cost : Cheap S T test) (t : ℚ) :
    ∃ (R : Set ℚ) (f : Point n → ℝ), Emits S W (3*(n+1)) R ∧
      Priced R f (10*n+4) ∧ f (candidate m t q w) = (asLaw (build m q w).1.atoms).expect F ∧
      ∀ y, Box y → y.1 ∈ Set.Icc (a:ℝ) b → f y ≤ F y.1 := by
  obtain ⟨p,e,hp,hd⟩ := final_stack m q w
  obtain ⟨hv,_,hn,_⟩ := build_spec m q w
  rw [e] at hd hv hn hl hi ⊢
  let r := cross p.top zeroLine
  let R := S ∪ p.cutTrace T test r
  have hr : (r : ℝ) ∈ Set.Icc (a : ℝ) b := hi _ List.mem_cons_self
  have hi' : Inside a b p.atoms := fun _ h => hi _ (List.mem_cons_of_mem _ h)
  have old : Holds S p.atoms := fun _ h => hl _ (List.mem_cons_of_mem _ h)
  have loc : r ∈ S := (hl _ List.mem_cons_self).1
  rw [Stack.atoms,List.length_cons] at hn
  refine ⟨R,p.cut T r,((Stack.cut_emits hs cost old loc).save).slots (by omega),
    (Stack.cut_price hp.1 (show 1 ∈ R from Or.inl ho)
      (show p.cutTrace T test r ⊆ R from Set.subset_union_right)).pad (by omega),?_,?_⟩
  · have eq := cross_eq hv.2.1
    change ((p.top.q:ℝ)-((0:ℚ):ℝ))*r = (p.top.w:ℝ)-((0:ℚ):ℝ) at eq
    simp only [Rat.cast_zero,sub_zero] at eq
    rw [Stack.cut_at hv.1 hp.1 hi' hc,Stack.atoms,expect_cons,(hc _ hr).1,Tangent.atX]
    change _ = (((p.top.q-(0:ℚ):ℚ):ℝ))*((T r).d*(r:ℝ)+(T r).c) + _
    rw [sub_zero,← eq]
    ring
  intro y hy hz
  obtain ⟨d,_⟩ := List.pairwise_cons.mp hd
  exact (Stack.cut_le hi' hc hr (List.pairwise_cons.mpr ⟨d,hp.2⟩) hy hz).1

end Minlp.AnchorEnvelope.Sweep
