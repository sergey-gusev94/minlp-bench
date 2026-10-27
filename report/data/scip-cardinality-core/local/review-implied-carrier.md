# Implied-integral carrier follow-up

The read-only public-API probe passes at native SCIP cardinality-core commit
`f16c99e1a160f4fdf04f6318dd9b70032cb8b5c6`. No production change was needed.

The question was whether a continuous carrier annotated `WEAK` or `STRONG`
implied integral could let a fractional source optimum reach publication, or
have its bound rounded before the full model rejected the point.

The probe uses binary `x,y`, the row `x+y=1`, a continuous carrier `z` with
unit minimizing objective, and the dyadic epigraph `z>=0.5+0.5*x`. The source
quadratic alone has minimum 0.5. A standard `NeedsCons=FALSE` owner supplies
the omitted feasibility restriction, with proper check, LP/pseudo enforcement
and variable-lock callbacks:

- For `WEAK`, the owner enforces `z>=1`. The complete model has an integer
  optimal carrier, as required by the weak annotation; nonoptimal fractional
  feasible values remain permitted.
- For `STRONG`, the owner enforces `z=1`. Every feasible carrier is integral,
  as required by the strong annotation.

The original carrier is annotated with public `SCIPchgVarImplType`; its declared
variable type remains continuous. Both models have an integer feasible optimum
of 1. These are truthful annotations of the complete model, rather than marking
an otherwise fractional optimum integral without an enforcing constraint.

An independent lower-priority presolver constructs the source winner
`(x,y,z)=(0,1,0.5)` and invokes both native feasibility checks separately. In
all four annotation/on-off combinations, `SCIPcheckSol` and
`SCIPcheckSolOrig` each reject the point. With the feature on, the owner's
fractional-candidate counter increases by one, so the shortcut itself reaches
the checked-witness path and is refused. Both arms publish zero feature bounds
and no presolve incumbent. Full native solves then return optimal primal and
dual objective 1 in all four cases. Thus no bound rounding or invalid primal
publication occurs in this supported case.

An implied-integral annotation is a promise maintained by the model's constraint
handlers, as documented in `src/scip/type_var.h`; it is not a new unchecked
constraint that makes a fractional model integral by declaration alone. For an
otherwise closed admitted source with sole unit carrier objective, a valid weak
annotation already implies an integral optimal objective value; a valid strong
annotation implies every feasible carrier is integral. A bare annotation
contradicting that model would be an invalid caller assertion and is not a
supported counterexample. When another legitimate owner excludes the source
winner, the complete native checks must reject it, as this probe demonstrates.

Reproduce with `bash review-implied-carrier.sh` from this evidence directory.
The source is `review-implied-carrier.c` and the recorded output is
`review-implied-carrier.log`. The solver branch remains clean at the same SHA.
