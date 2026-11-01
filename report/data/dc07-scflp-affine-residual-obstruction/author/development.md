# DC07 fixed SCFLP tensor after affine correction

The assigned lexical-rational source-schema probe has a certified nonzero tensor, **-4825/2** in unweighted recourse units. It rules out a representation additive in the original customer-demand axes even after arbitrary scenario-specific affine functions of the original facility variables are removed. All sixteen prescribed optima have feasible primal solutions and equal-value feasible dual solutions. This is a private source/theory result. Native numerical transfer, production implementation, actual workload, performance and report integration remain unqualified.

The prior DC07 generic product counterexample, cover theory, newsvendor solution, reserve theory and accepted source dispositions retain their original scopes. This result answers the narrower SCFLP discriminator. It creates no new SOURCE/math/DATA vote or ROOT adoption.

## Exact source model and probe domain

The complete captured application files and CAP input match both immutable SCIP revisions `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` and `b4a481d944097755c652877421d4d40ba043f3fa`. Complete byte sizes, SHA256s, Git blob ids and material roles are in `authenticate-v1.stdout.json`. The old candidate manifest is `b267e932681846ba3d4311b02cb6f5686165429716db7d5b00267090df4d6952`; its 113 members and the sealed packet's 146 members were reauthenticated without executing any historical program.

Use customer index i=0,...,49, facility index j=0,...,15 and scenario index s=0,...,3. The selected mode is linear. Every original facility variable x_j is binary with bounds [0,1]. Every original transport coordinate z_ijs=`customer(i,j,s)` exists, is continuous and has bounds [0,+infinity). Let K_j and f_j be the original CAP capacity and setup cost. If r_ij is a raw CAP transport token and m_i is the original deterministic customer demand, the exact lexical-rational interpretation is c_ij=r_ij/m_i. **The altered probe demands do not replace m_i in this normalization.**

Let A={(i,j):c_ij>0}. The original physical rows and objective are

    sum_{j:(i,j) in A} z_ijs >= d_is                  for every i,s
    sum_{i:(i,j) in A} z_ijs - K_j*x_j <= 0          for every j,s
    sum_j K_j*x_j >= max(0,max_s sum_i d_is)
    min sum_j f_j*x_j + (1/4)*sum_{s,i,j} c_ij*z_ijs.

`probdata_scflp.c` lines 185–329 build the extensive form; lines 331–538 build the master and subproblems; lines 868–905 dispatch. The two maximum-demand computations start at zero. Neither physical row incidence nor objective normalization is inferred from documentation alone. Benders subproblems have same-name continuous facility copies in [0,1] with zero objective; at a fixed state they take the same values as the master facilities. Framework auxiliary variables and cuts are outside the original physical coordinate set and outside this execution qualification.

The complete 884-token CAP reparse checks the physical line layout (217 lines: dimension line, sixteen facility lines, fifty blocks of demand plus 7/7/2 cost tokens). It compares every capacity, setup cost, deterministic demand, raw cost and normalized cost with E11's authenticated map. There are 799 positive costs, no negatives, and one zero at (i,j)=(22,10). The variable `customer(22,10,s)` is disconnected from both physical row families and has zero objective coefficient. It remains an original nonnegative output coordinate and is explicitly zero in every certificate. All other zero-valued coordinates also retain their bounds and identities.

All sixteen capacities are 5000. Setup costs are 7500 except f_10=0. This zero setup cost is retained even though facility 10 is closed in the prescribed states. The complete reparse is `cap-token-map-v1.json`: every token has its original lexeme, one-based line/column, zero-based token position, exact value and semantic role; all 800 normalized coefficients are retained.

Let x00 open facilities {0,1}; x10 open {0,1,7}; x01 open {0,1,11}; x11 open {0,1,7,11}. All other facilities are closed. Thus x11=x10+x01-x00 in the original sixteen coordinates. Define four scenario columns in fixed order: s=0:LL=(2000,2000), s=1:HL=(3000,2000), s=2:LH=(2000,3000), s=3:HH=(3000,3000) for customers (0,1). All other 48 demands are zero. Each scenario has probability 1/4. These are altered source-schema probes, with no claim that the generator produced them.

Every column remains in the original problem. The common sufficient-capacity RHS is **6000**, from the HH total, in every certificate. The four LHS values are 10000,15000,15000,20000; all states satisfy the original master row, bounds and integrality. The common first-stage domain used for the contradiction can be the full binary domain satisfying this same worst-demand row. The four states are members; no optimization over first-stage states is claimed.

The reauthenticated selected costs are

| Customer i | j=0 | j=1 | j=7 | j=11 |
| --- | --- | --- | --- | --- |
| 0 | 3693/80 | 2837/40 | 527/20 | 573/20 |
| 1 | 2947/80 | 2509/40 | 521/20 | 409/20 |

Costs for every closed facility and zero-demand customer also enter the complete checks. This table alone is not the coefficient authority.

## Complete primal and dual certificates

For fixed x and d define Q(x,d) as the minimum of sum c_ij*z_ij over **all 800** nonnegative original transport coordinates and all original fixed-state capacity/demand rows. Keep the sufficient-capacity row as a checked condition on x. A dual lower bound is

    B(alpha,beta)=sum_i alpha_i*d_i - sum_j beta_j*K_j*x_j,
    alpha_i>=0, beta_j>=0,
    alpha_i-beta_j<=c_ij for every (i,j) in A.

For the disconnected zero coordinate its coefficient inequality is 0<=0, since its demand and capacity coefficients are both zero. It would be incorrect to impose alpha_22-beta_10 there as if a physical arc existed.

For any primal-feasible z and dual-feasible alpha,beta, multiply demand rows by alpha and capacity rows by -beta to obtain

    B <= sum_{(i,j) in A} (alpha_i-beta_j)*z_ij
      <= sum_{i,j} c_ij*z_ij.

This proves weak duality directly, with no assumption about a numerical LP solver or invocation of an optimizer. Equality between a feasible primal cost and this bound proves its global fixed-state optimum.

All unlisted primal coordinates and demand multipliers are exactly zero. The following rules specify every case; the saved JSON expands all sixteen cases and every capacity price.

For x00,x10,x01 take primary facility p=0,7,11 respectively. For LL,HL,LH send d_0 and d_1 entirely from p. For HH:

- x00: z_0,0=2000, z_0,1=1000, z_1,0=3000.
- x10: z_0,7=3000, z_1,7=2000, z_1,0=1000.
- x01: z_0,11=3000, z_1,11=2000, z_1,0=1000.

For x11 and every column send z_0,7=d_0 and z_1,11=d_1. In every rule all remaining coordinates, including customer 22/facility 10, are zero.

For LL,HL,LH at x00,x10,x01 take (alpha_0,alpha_1)=(c_0p,c_1p). For HH use the following exact demand multipliers and nonzero open-facility price:

| State | alpha_0 | alpha_1 | Nonzero open-facility beta |
| --- | --- | --- | --- |
| x00 | 2837/40 | 308/5 | beta_0=1981/80 |
| x10 | 2971/80 | 2947/80 | beta_7=863/80 |
| x01 | 3603/80 | 2947/80 | beta_11=1311/80 |

For x11 in every column take (alpha_0,alpha_1)=(527/20,409/20). For **every** facility j in **every** case set

    beta_j=max(0, max_{i:(i,j) in A}(alpha_i-c_ij)).

This formula covers closed facilities too. The displayed open prices result from it; all other open prices are zero. Closed facilities have K_j*x_j=0, so their prices enforce inequalities without altering the lower-bound objective. For i>=2, alpha_i=0 and c_ij>0 makes their positive-arc inequalities valid. Every multiplier sign and every coefficient inequality is nevertheless checked against the complete matrix. All primal demand rows are tight; all nonzero beta_j correspond to tight capacity rows. Every positive primal arc has zero reduced cost.

`certificates-v1.json` has explicit sixteen-entry facility and capacity-price vectors, sparse named positive primal coordinates, sparse demand multipliers, all fifty demand slacks, all sixteen capacity slacks, exact equal objectives and the explicit unused zero coordinate. Its identity/default rules expand to every original coordinate and row. Combining the four scenario certificates at one fixed state gives a complete original physical solution with 3216 variables (16 facilities plus 3200 transports) and 265 rows (200 demands,64 capacities,one master row). These are four separate fixed-state completions; no cross-state witness is assembled.

## Values and double cancellation

The exact unweighted recourse values are

| State | LL | HL | LH | HH | D(x)=HH-HL-LH+LL |
| --- | --- | --- | --- | --- | --- |
| x00 | 166000 | 424325/2 | 405675/2 | 547525/2 | 49525/2 |
| x10 | 104800 | 131150 | 130850 | 335975/2 | 21575/2 |
| x01 | 98200 | 126850 | 118650 | 327375/2 | 32775/2 |
| x11 | 93600 | 119950 | 114050 | 140400 | 0 |

Consequently

    T = D(x11)-D(x10)-D(x01)+D(x00)
      = 0 - 21575/2 - 32775/2 + 49525/2
      = -4825/2 != 0.

Suppose a schema-wide customer-axis representation existed on this original common first-stage domain:

    Q(x,d)=a_d(x)+h(x)+sum_{i=0}^{49} q_i(x,d_i),
    a_d(x)=b_d+v_d dot x,

with arbitrary scenario-specific coefficients b_d,v_d, arbitrary h and arbitrary functions q_i. No regularity, bounded variation or numeric approximation restriction is imposed here; rejecting this broader identity also rejects the more restrictive DC07 customer-axis hypothesis. The representation may depend on the full column through a_d; the q_i depend on that column only through the original individual demand d_i.

At fixed x, in D(x), h has coefficient 1-1-1+1=0. A q_0 evaluated at H occurs once with each sign, and so does q_0 at L; the same holds for q_1. Each other q_i is evaluated at demand zero in every column and also cancels. Hence

    D(x)=a_HH(x)-a_HL(x)-a_LH(x)+a_LL(x),

which is affine in the original facility coordinates. For any affine A(x)=b+v dot x, the facility difference is

    A(x11)-A(x10)-A(x01)+A(x00)
      = b*(1-1-1+1)+v dot (x11-x10-x01+x00)=0.

The certified T contradicts this necessary identity. A nonzero demand difference at only one fixed x would not do this: arbitrary scenario-affine constants could absorb it. The second cancellation is essential.

Setup costs are the original common affine term f dot x, with values 15000,22500,22500,30000. They cancel in the demand difference and do not change T. Multiplying each recourse response by its original probability 1/4 gives T/4=**-4825/8**, still nonzero; the complete original objective adds setup once, not four times. The saved full completions recompute setup plus the average of all four Q values. Source subproblem objective coefficients are c_ij/4, so alpha/4,beta/4 are equal-value dual certificates in those units.

## Calculation, authority and remaining evidence

Only the specified sixteen distinct fixed-state Q problems were considered. `tensor-certificates-v1.py` uses hand-specified feasible transport rules and exact `fractions.Fraction` arithmetic. It checks 12800 transport bounds,12800 dual coordinate inequalities (including the sixteen disconnected-coordinate inequalities),800 demand rows,256 capacity rows,256 facility bounds/integrality checks,16 master checks and1056 multiplier signs. It also checks complementarity and exact primal/dual equality. These are bounded certificate calculations, not a generic optimizer. `replay-serialized-v1.py` reads the retained identities back and rechecks the same sixteen cases and full fixed-state completions. Its distinct-case count remains sixteen; it adds no state or seed.

The exact source-template result does not establish a sign for native binary64 coefficients. The reader parses `%lf`, then divides parsed transport entries by parsed deterministic demand. No binary64/dyadic enclosure was attempted; native numeric transfer is explicitly **unqualified**. A later bounded enclosure on these same cases would have to bind parse/division/scaling semantics and certify objective intervals with a tensor interval excluding zero. It would still not qualify native solving, Benders correctness, original-solution export or performance.

The schema probe does not establish actual generated realization bytes, occurrence or prevalence, nor failure for every finite generated scenario set or every possible descriptor. A joint descriptor could encode demand interactions; this result addresses original per-customer axes only. Optional quadratic mode is outside the assignment, and no coefficient/scaling statement from the old quadratic map is imported into the linear proof.

For a later port ROOT would still need actual generated realization bytes, a suitable uniform response/selector proof on the full admitted domain, original feasibility projection, preservation of the all-scenario worst-demand master row, valid global lower bounds, all-original completion at one state, native numeric/export evidence and a total-cost comparison. This negative result supplies no candidate customer-axis grouping implementation. Exact identical-model or residual-response equality, existing extensive form/default Benders, and fixed-state native reuse remain conditional cheaper candidates; occurrence and payoff are unmeasured.

Changed source/input coefficients, demand law or seed, scenario identities, probability, first-stage domain or selected state invalidate affected evidence. New descriptors, added couplings or another mode need their own proof. The producer must pay source/input admission, all row/coefficient checks, exact arithmetic, certificate production, replay and output. The private Python calculation's elapsed field is recordkeeping, not a native timing or speed result. Costs, refusals and smallest gaps are recorded in `limits-and-costs.json`.

`ready_for_code=false`, `actual_report_integration_reviewed=false`, `performance_qualified=false`. ROOT owns later independent scoped review, report adoption and any observer/code or experiment release. Stop with the private seal.
