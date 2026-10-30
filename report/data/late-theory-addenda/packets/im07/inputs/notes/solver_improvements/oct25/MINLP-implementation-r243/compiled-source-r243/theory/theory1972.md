# R117: extend compressed augmentations to fixed-size laminar category quotas

Status: derived only, unimplemented and untested. This is a proposed extension of the implementation, not a claim that laminar assignment or its network representation is new.

Consider n items, each assigned to one of k categories with additive costs. Category membership is a leaf of a rooted quota tree; upper capacities on tree arcs impose nested (laminar) quotas on unions of categories. Every item supplies one unit and all n units must reach the root sink. Assume the tree has a fixed number of nodes and the zero flow is feasible. Required lower quotas need an additional feasible-flow construction and are outside this first claim.

Represent item choices by item-to-leaf arcs, and category/group quotas by leaf/parent/root arcs. Compress an augmentation by retaining: the cheapest unassigned item for each leaf, the cheapest currently assigned item switch for each ordered leaf pair, and all residual tree arcs. Source plus leaves plus internal quota nodes plus sink form a constant-size graph when k/tree size is fixed.

A simple shortest path uses each leaf at most once. An assigned-item switch uses an item currently in its tail leaf; hence switch witnesses remain distinct. The new unassigned item cannot collide with them. Tree residual arcs update quota flows but do not require extra item witnesses. The path lifts to a valid original residual path of the same cost.

Each augmentation assigns one new item and changes at most k-1 existing item memberships. Lazy switch heaps insert at most k-1 entries per changed item. For fixed k, total heap work is O(n log n) arithmetic/comparisons and storage O(n), plus constant-size path computations and a final original-network dual certificate. Constants depend on k and the quota tree. Arbitrarily large category families do not inherit a linear-in-n constant.

Why relevant: the existing empty/off restriction is already a tiny nested quota. Minimum-loading or additional categorical design choices may introduce a few more states and laminar category limits. Reusing a generic fixed-tree master could avoid inventing a separate DP for each recognized nonlinear model class.

Limitations: crossing/nonlaminar quotas need not admit this tree network; arbitrary lower quotas require a feasible initial min-cost flow or a transformed formulation; item-specific group membership outside leaf categorization may enlarge the graph; state-dependent quotas break the stable-regime arguments unless separately handled. Full-network primal/dual verification and exhaustive intermediate-flow tests remain mandatory.
