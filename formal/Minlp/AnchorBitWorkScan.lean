module

public import Minlp.AnchorBitWorkStack

@[expose] public section

/-!
# A linear arithmetic schedule for the mixed tests

The sweep computes four prefix sums in one pass and obtains suffix sums by
subtraction. Every quadratic has its own sign, endpoint and vertex tests.
A failed mixed test returns one of the evaluated rational arguments.
-/

namespace Minlp.AnchorEnvelope.Sweep
open Finset BorderedZ DoubleAnchor.Sweep

variable {A : Finset ℚ} {p : ℚ → ℚ} {S : Set ℚ} {W n N : ℕ}
  {a b m v t l u : ℚ} {L : Atoms} {q w : Fin n → ℚ}

theorem Desc.lt (d : Desc L) {i j : Fin L.length} (h : i < j) :
    (L.get j).1 < (L.get i).1 :=
  List.pairwise_iff_getElem.mp d i j i.isLt j.isLt h

/-- In the descending stack output, the next larger atom is the preceding
entry. For a new left endpoint it is the last entry, if one exists. -/
theorem Desc.next (d : Desc L) (hb : ∀ z ∈ support L, z ≤ b) (i : Fin L.length) :
    nextAtom (support L) b (L.get i).1 =
      if h : 0 < i.val then (L.get ⟨i.val-1,by omega⟩).1 else b := by
  unfold nextAtom
  split
  · rename_i h
    let r : Fin L.length := ⟨i.val-1,by omega⟩
    have hr : (L.get r).1 ∈ support L := mem_image_of_mem _ (mem_univ r)
    apply le_antisymm (min'_le _ _ (mem_insert_of_mem (mem_filter.mpr
      ⟨hr,d.lt (show r < i by show i.val-1 < i.val; omega)⟩)))
    apply le_min'
    intro z hz
    rcases mem_insert.mp hz with rfl|hz
    · exact hb _ hr
    obtain ⟨hj,lt⟩ := mem_filter.mp hz
    obtain ⟨j,_,rfl⟩ := mem_image.mp hj
    rcases lt_trichotomy j r with lt'|rfl|gt
    · exact (d.lt lt').le
    · exact le_rfl
    have hji : i ≤ j := by show i.val ≤ j.val; change i.val-1 < j.val at gt; omega
    rcases hji.eq_or_lt with rfl|lt'
    · exact (lt_irrefl _ lt).elim
    exact (lt.asymm (d.lt lt')).elim
  rename_i h
  apply le_antisymm (min'_le _ _ (mem_insert_self _ _))
  apply le_min'
  intro z hz
  rcases mem_insert.mp hz with rfl|hz
  · exact le_rfl
  obtain ⟨hj,lt⟩ := mem_filter.mp hz
  obtain ⟨j,_,rfl⟩ := mem_image.mp hj
  have hij : i ≤ j := by show i.val ≤ j.val; omega
  rcases hij.eq_or_lt with rfl|lt'
  · exact (lt_irrefl _ lt).elim
  exact (lt.asymm (d.lt lt')).elim

theorem Desc.start (d : Desc L) (h : ∀ z ∈ support L, z ∈ Set.Icc a b)
    (hn : a ∉ support L) :
    nextAtom (support L) b a =
      if e : 0 < L.length then (L.get ⟨L.length-1,by omega⟩).1 else b := by
  unfold nextAtom
  split
  · rename_i e
    let r : Fin L.length := ⟨L.length-1,by omega⟩
    have hr : (L.get r).1 ∈ support L := mem_image_of_mem _ (mem_univ r)
    have lt := (h _ hr).1.lt_of_ne (fun k => hn (k.symm ▸ hr))
    apply le_antisymm (min'_le _ _ (mem_insert_of_mem (mem_filter.mpr ⟨hr,lt⟩)))
    apply le_min'
    intro z hz
    rcases mem_insert.mp hz with rfl|hz
    · exact (h _ hr).2
    obtain ⟨j,_,rfl⟩ := mem_image.mp (mem_filter.mp hz).1
    have hj : j ≤ r := by show j.val ≤ L.length-1; omega
    rcases hj.eq_or_lt with rfl|lt'
    · exact le_rfl
    exact (d.lt lt').le
  rename_i e
  apply le_antisymm (min'_le _ _ (mem_insert_self _ _))
  apply le_min'
  intro z hz
  rcases mem_insert.mp hz with rfl|hz
  · exact le_rfl
  obtain ⟨j,_,_⟩ := mem_image.mp (mem_filter.mp hz).1
  exact (e (Nat.zero_lt_of_lt j.isLt)).elim

def prefixSums (A : Finset ℚ) (f : ℚ → ℚ) : Set ℚ :=
  insert (∑ x ∈ A, f x) (Set.range fun l => ∑ x ∈ lo A l, f x)

theorem prefix_bound {f : ℚ → ℚ} (h : ∀ x ∈ A, Short S (f x))
    (hn : A.card ≤ N) (hs : Bound S W) : Bound (prefixSums A f) (accum W N) := by
  have subsum (B : Finset ℚ) (e : B ⊆ A) : Small (accum W N) (∑ x ∈ B, f x) := by
    have z := (card_le_card e).trans hn
    exact (Small.sum B (fun x hx => (h x (e hx)).size hs)).mono
      (Nat.mul_le_mul_right _ (by omega))
  rintro x (rfl|⟨l,rfl⟩)
  · exact subsum A (Finset.Subset.refl _)
  exact subsum _ (filter_subset _ _)

theorem prefix_emits {f : ℚ → ℚ} (h : ∀ x ∈ A, Short S (f x))
    (hn : A.card ≤ N) (hs : Bound S W) :
    Emits S (accum W N) (2*A.card+1) (prefixSums A f) := by
  induction A using Finset.induction_on_max with
  | empty =>
    have eq : prefixSums ∅ f = {0} := by ext; simp [prefixSums,lo]
    rw [eq,card_empty,Nat.mul_zero,Nat.zero_add]
    exact (Emits.eval hs Code.zero.short).raise ((grow_le _).trans (accum_le _ _))
  | insert x A hx ih =>
    have hx' : x ∉ A := fun hi => lt_irrefl _ (hx _ hi)
    rw [card_insert_of_notMem hx'] at hn
    have hA := fun y (hy : y ∈ A) => h y (mem_insert_of_mem hy)
    have hf := h x (mem_insert_self _ _)
    have old := ih hA (by omega)
    have new := (Emits.eval hs hf).raise ((grow_le _).trans (accum_le _ N))
    have b₁ : Bound {f x} (accum W N) := by
      simpa [Bound] using (hf.size hs).mono (accum_le W N)
    have b₂ := prefix_bound hA (N := N) (by omega) hs
    have s : (∑ i ∈ A, f i) ∈ prefixSums A f := Or.inl rfl
    have add := Emits.eval (b₁.union b₂)
      ((Code.read (x := f x) (Or.inl rfl)).add (.read (Or.inr s))).short
    rw [card_insert_of_notMem hx']
    refine ((new.keep old).seq add.save).slots (by omega) |>.out ?_
    have all : (∑ i ∈ insert x A, f i) ∈ ({f x} ∪ prefixSums A f) ∪
        ({f x + ∑ i ∈ A, f i} : Set ℚ) := Or.inr (sum_insert hx')
    rintro y (rfl|⟨l,rfl⟩)
    · exact all
    dsimp only
    by_cases hl : x ≤ l
    · have e : lo (insert x A) l = insert x A := by
        apply filter_true_of_mem
        intro z hz
        exact (mem_insert.mp hz).elim (fun h => h.symm ▸ hl)
          (fun hz' => (hx _ hz').le.trans hl)
      rw [e]
      exact all
    have e : lo (insert x A) l = lo A l := by simp [lo,filter_insert,hl]
    rw [e]
    exact Or.inl (Or.inr (Or.inr ⟨l,rfl⟩))

def moments (A : Finset ℚ) (p : ℚ → ℚ) : Set ℚ :=
  prefixSums A p ∪ prefixSums A (fun x => p x*x) ∪
  prefixSums A (fun x => p x*x^2) ∪ prefixSums A (fun x => p x/x)

theorem moments_emits (hp : ∀ x ∈ A, x ∈ S ∧ p x ∈ S)
    (hn : A.card ≤ N) (hs : Bound S W) :
    Emits S (accum W N) (4*(2*A.card+1)) (moments A p) := by
  have x := fun y (hy : y ∈ A) => Code.read (hp y hy).1
  have z := fun y (hy : y ∈ A) => Code.read (hp y hy).2
  unfold moments
  rw [show 4*(2*A.card+1) = (2*A.card+1)+(2*A.card+1)+(2*A.card+1)+(2*A.card+1) by omega]
  exact .keep (.keep (.keep
    (prefix_emits (fun i hi => (z i hi).short) hn hs)
    (prefix_emits (fun i hi => ((z i hi).mul (x i hi)).short) hn hs))
    (prefix_emits (fun i hi => ((z i hi).mul (x i hi).sq).short) hn hs))
    (prefix_emits (fun i hi => ((z i hi).div (x i hi)).short) hn hs)

private theorem prefixes {f : ℚ → ℚ} (h : prefixSums A f ⊆ S) (l : ℚ) :
    Code S (∑ x ∈ lo A l, f x) 0 ∧ Code S (∑ x ∈ hi A l, f x) 1 := by
  have h₁ := Code.read (h (show (∑ x ∈ lo A l, f x) ∈ prefixSums A f from Or.inr ⟨l,rfl⟩))
  have h₂ := Code.read (h (show (∑ x ∈ A, f x) ∈ prefixSums A f from Or.inl rfl))
  have e : (∑ x ∈ hi A l, f x) = (∑ x ∈ A, f x) - ∑ x ∈ lo A l, f x := by
    rw [eq_sub_iff_add_eq,add_comm]
    simpa only [lo,hi,not_le] using sum_filter_add_sum_filter_not A (fun x => x ≤ l) f
  exact ⟨h₁,e.symm ▸ h₂.sub h₁⟩

def Simple (S : Set ℚ) (Q : Quadratic ℚ) :=
  ∃ i j k, Code S Q.a i ∧ Code S Q.b j ∧ Code S Q.c k ∧ i ≤ 5 ∧ j ≤ 5 ∧ k ≤ 5

theorem cell_coefficients (h : moments A p ⊆ S) (d : Loaded S a b m v t q w) (l : ℚ) :
    Simple S (first A p a v t l) ∧ Simple S (second A p b v t l) := by
  obtain ⟨i,I⟩ := prefixes (show prefixSums A p ⊆ S from
    fun _ e => h (Or.inl (Or.inl (Or.inl e)))) l
  obtain ⟨j,J⟩ := prefixes (show prefixSums A (fun x => p x*x) ⊆ S from
    fun _ e => h (Or.inl (Or.inl (Or.inr e)))) l
  obtain ⟨k,K⟩ := prefixes (show prefixSums A (fun x => p x*x^2) ⊆ S from
    fun _ e => h (Or.inl (Or.inr e))) l
  obtain ⟨r,R⟩ := prefixes (show prefixSums A (fun x => p x/x) ⊆ S from
    fun _ e => h (Or.inr e)) l
  have x := Code.read d.left
  have y := Code.read d.right
  have z := Code.read d.recip
  have s := Code.read d.square
  exact ⟨⟨_,_,_,(i.add (x.mul R)).sub (x.mul z),Code.two.mul ((x.mul i).sub j),
    (s.sub (x.mul j)).sub K,by decide,by decide,by decide⟩,
    ⟨_,_,_,((y.mul z).sub (y.mul r)).sub I,Code.two.mul (J.sub (y.mul I)),
      (s.neg.add k).add (y.mul J),by decide,by decide,by decide⟩⟩

/-- Testing the vertex unconditionally uses the total rational division
operation. Its value is ignored unless the leading coefficient is positive
and the vertex lies in the cell. -/
def tests (l u : ℚ) (Q : Quadratic ℚ) : Set ℚ :=
  {Q.a,Q.vertex,Q.vertex-l,u-Q.vertex,Q.eval l,Q.eval u,Q.eval Q.vertex}

theorem Simple.emits {Q : Quadratic ℚ} (h : Simple S Q)
    (hs : Bound S W) (hl : l ∈ S) (hu : u ∈ S) :
    Emits S W 7 (tests l u Q) := by
  obtain ⟨i,j,k,x,y,z,_,_,_⟩ := h
  have vertex := y.neg.div (Code.two.mul x)
  have eval {r : ℚ} {d : ℕ} (hr : Code S r d) (hd : d ≤ 13) :
      Short S (Q.eval r) := ((((x.mul hr).add y).mul hr).add z).short (by omega)
  exact .cons hs (x.short (by omega)) (.cons hs (vertex.short (by omega))
    (.cons hs ((vertex.sub (.read hl)).short (by omega))
      (.cons hs (((Code.read hu).sub vertex).short (by omega))
        (.cons hs (eval (.read hl) (by decide))
          (.pair hs (eval (.read hu) (by decide)) (eval vertex (by omega)))))))

def scanTrace (A : Finset ℚ) (p : ℚ → ℚ) (a b v t : ℚ) : Set ℚ :=
  insert (t-recip A p) (⋃ l ∈ insert a A,
    tests l (nextAtom A b l) (first A p a v t l) ∪
    tests l (nextAtom A b l) (second A p b v t l))

/-- Testing the endpoints against the emitted atoms handles a coincident
endpoint without a separate search or an extra cell. -/
def boundaries (A : Finset ℚ) (a b : ℚ) : Set ℚ := ⋃ x ∈ A, {x-a,b-x}

theorem scan_emits (hs : Bound S W) (d : Loaded S a b m v t q w)
    (hp : ∀ x ∈ A, x ∈ S ∧ p x ∈ S) (hn : A.card ≤ N) :
    Emits S (grow (accum W N)) (24*N+19)
      ((S ∪ (moments A p ∪ boundaries A a b)) ∪ scanTrace A p a b v t) := by
  let T := S ∪ (moments A p ∪ boundaries A a b)
  have ends : Emits S W (A.card*2) (boundaries A a b) :=
    Emits.each A _ (fun x hx => Emits.pair hs
      ((Code.read (hp x hx).1).sub (.read d.left)).short
      ((Code.read d.right).sub (.read (hp x hx).1)).short)
  have old := ((moments_emits hp hn hs).keep
    (ends.raise ((grow_le _).trans (accum_le _ N)))).save
  have ht : Bound T (grow (accum W N)) :=
    old.bound (hs.mono ((grow_le _).trans ((accum_le _ _).trans (grow_le _))))
  have d' := d.extend (show S ⊆ T from Set.subset_union_left)
  have r : recip A p ∈ T := Or.inr (Or.inl (Or.inr (Or.inl rfl)))
  have e : Emits T (grow (accum W N)) (1+(insert a A).card*14)
      (scanTrace A p a b v t) := by
    refine Emits.cons ht ((Code.read d'.recip).sub (.read r)).short
      (Emits.each _ _ (fun l hl => ?_))
    have x : l ∈ T := (mem_insert.mp hl).elim (fun h => h.symm ▸ d'.left)
      (fun h => Or.inl (hp _ h).1)
    have y : nextAtom A b l ∈ T := by
      have h : nextAtom A b l ∈ insert b (hi A l) := min'_mem _ _
      exact (mem_insert.mp h).elim (fun he => he.symm ▸ d'.right)
        (fun he => Or.inl (hp _ (mem_filter.mp he).1).1)
    obtain ⟨f,g⟩ := cell_coefficients (show moments A p ⊆ T from
      fun _ h => Or.inr (Or.inl h)) d' l
    exact (f.emits ht x y).keep (g.emits ht x y)
  have c := card_insert_le a A
  exact ((old.raise (grow_le _)).seq e.save).slots (by omega)

private theorem probe_info {Q : Quadratic ℚ} {z : ℚ} (hlu : l ≤ u)
    (hz : z ∈ probes l u Q) :
    (z : ℝ) ∈ Set.Icc (l : ℝ) u ∧ (z = l ∨ z = u ∨ z = Q.vertex) := by
  unfold probes at hz
  split at hz
  · rename_i h
    simp only [mem_insert,mem_singleton] at hz
    exact ⟨by rcases hz with rfl|rfl|rfl <;> simp [hlu,h.2.1,h.2.2],hz⟩
  simp only [mem_insert,mem_singleton] at hz
  rcases hz with rfl|rfl <;> simp [hlu]

/-- Find a failed probe among the evaluated arguments. Its rational value
is already in the working registers when the cut is generated. -/
theorem failed_scan (ha : 0 < a) (hab : a ≤ b)
    (hint : ∀ x ∈ A, x ∈ Set.Icc a b) (hs : ∀ x ∈ A, x ∈ S)
    (h₁ : a ∈ S) (h₂ : b ∈ S) {μ : Law}
    (he : ∀ f : ℝ → ℝ, μ.expect f = ∑ x ∈ A, (p x : ℝ)*f x)
    (hn : ¬ scan A p a b v t) :
    ∃ z ∈ S ∪ scanTrace A p a b v t, (z : ℝ) ∈ Set.Icc (a : ℝ) (b : ℝ) ∧
      ((v : ℝ)-a*(z : ℝ)^2*t < μ.expect (DoubleAnchor.A a z) ∨
       -(v : ℝ)+b*(z : ℝ)^2*t < μ.expect (DoubleAnchor.B b z)) := by
  unfold scan at hn
  push Not at hn
  obtain ⟨x,hx,hfail⟩ := hn
  have hxi : x ∈ Set.Icc a b :=
    (mem_insert.mp hx).elim (fun e => e.symm ▸ Set.left_mem_Icc.mpr hab) (hint x)
  have hxS : x ∈ S := (mem_insert.mp hx).elim (fun e => e.symm ▸ h₁) (hs x)
  have hu : nextAtom A b x ∈ insert b (hi A x) := min'_mem _ _
  have huS : nextAtom A b x ∈ S := (mem_insert.mp hu).elim (fun e => e.symm ▸ h₂)
    (fun h => hs _ (mem_filter.mp h).1)
  have hxu : x ≤ nextAtom A b x := (mem_insert.mp hu).elim
    (fun e => e.symm ▸ hxi.2) (fun h => (mem_filter.mp h).2.le)
  have valid {z : ℝ} (hz : z ∈ Set.Icc (x : ℝ) (nextAtom A b x : ℝ)) :
      z ∈ Set.Icc (a : ℝ) (b : ℝ) :=
    ⟨(Rat.cast_le.mpr hxi.1).trans hz.1, hz.2.trans (Rat.cast_le.mpr
      (min'_le _ _ (mem_insert_self _ _)))⟩
  have reg {Q : Quadratic ℚ} {z : ℚ} (h : z = x ∨ z = nextAtom A b x ∨ z = Q.vertex)
      (e : Q = first A p a v t x ∨ Q = second A p b v t x) : z ∈ S ∪ scanTrace A p a b v t := by
    rcases h with rfl|rfl|rfl
    · exact Or.inl hxS
    · exact Or.inl huS
    refine Or.inr (Or.inr (Set.mem_iUnion.mpr ⟨x,Set.mem_iUnion.mpr ⟨hx,?_⟩⟩))
    rcases e with rfl|rfl <;> simp [tests]
  by_cases h : ∀ z ∈ probes x (nextAtom A b x) (first A p a v t x),
      0 ≤ (first A p a v t x).eval z
  · obtain ⟨z,hz,hneg⟩ := hfail h
    obtain ⟨cell,c⟩ := probe_info hxu hz
    refine ⟨z,reg c (Or.inr rfl),valid cell,Or.inr ?_⟩
    have eq := second_slack A p a b v t x ha hxi.1 cell
    rw [← he] at eq
    apply sub_neg.mp
    rw [← eq]
    simpa only [liftQ,Quadratic.eval,Rat.cast_add,Rat.cast_mul,Rat.cast_zero] using
      (Rat.cast_lt (K := ℝ) |>.mpr hneg)
  push Not at h
  obtain ⟨z,hz,hneg⟩ := h
  obtain ⟨cell,c⟩ := probe_info hxu hz
  refine ⟨z,reg c (Or.inl rfl),valid cell,Or.inl ?_⟩
  have eq := first_slack A p a b v t x ha hxi.1 cell
  rw [← he] at eq
  apply sub_neg.mp
  rw [← eq]
  simpa only [liftQ,Quadratic.eval,Rat.cast_add,Rat.cast_mul,Rat.cast_zero] using
    (Rat.cast_lt (K := ℝ) |>.mpr hneg)

end Minlp.AnchorEnvelope.Sweep
