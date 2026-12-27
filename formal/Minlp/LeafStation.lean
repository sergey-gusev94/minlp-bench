module

public import Minlp.LeafStationSigns
public import Minlp.LeafLocal

@[expose] public section

/-!
# The last stationary zero

If every cube zero had nonzero center derivative, the quadratic would
dominate the center interval product locally at every zero. Compactness
would give a single positive multiplier, contrary to tightness. The
stationary zeros form a compact set, so one has maximal center value.
-/

namespace Minlp.Leaf

variable {m : ℕ}
open Set

variable {p : Data m}

theorem Tight.exists_last (h : Tight p) : ∃ r u, Last p r u := by
  let Z := cube ∩ {w | val p w.1 w.2 = 0} ∩ {w | dt p w.1 w.2 = 0}
  have hc : IsCompact Z :=
    (compact_cube.inter_right (isClosed_eq (continuous_val p) continuous_const)).inter_right
      (isClosed_eq (continuous_dt p) continuous_const)
  have hne : Z.Nonempty := by
    by_contra he
    apply h.center
    refine dom_glue h.valid (fun t ht _ _ => ?_) ?_
    · linarith only [ht.2, sq_nonneg t]
    intro t ht y hy hv
    exact nonstat_bounds h.valid ht hy hv fun hd => he ⟨(t,y), ⟨⟨ht,hy⟩,hv⟩,hd⟩
  obtain ⟨⟨r,u⟩, ⟨⟨⟨hr,hu⟩,hz⟩,hd⟩, hm⟩ :=
    hc.exists_isMaxOn hne continuous_fst.continuousOn
  refine ⟨r,u,⟨⟨hr,hu,hz,hd⟩,?_⟩⟩
  intro t y s
  exact isMaxOn_iff.mp hm (t,y) ⟨⟨⟨s.time,s.point⟩,s.zero⟩,s.slope⟩

end Minlp.Leaf
