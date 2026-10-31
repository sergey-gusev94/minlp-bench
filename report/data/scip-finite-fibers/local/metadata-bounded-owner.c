/* Supplementary public-API owner audit; production source is unchanged. */
#include "/home/sgusev/worktrees/minlp-scip-finite-fibers/tests/src/presol/finitefibers.c"
static SCIP_VAR* auditBounded;
static SCIP_CONS* auditLink;
static SCIP_DECL_PRESOLEXEC(auditAggregateBounded)
{
   SCIP_VAR* target;
   SCIP_VAR* inputs[2];
   SCIP_CONS* link;
   SCIP_Real coefficients[2] = {1.0, 1.0};
   SCIP_Bool infeasible;
   SCIP_Bool aggregated;
   SCIP_Bool present = FALSE;
   *result = SCIP_DIDNOTRUN;
   if( nrounds != 0 ) return SCIP_OKAY;
   SCIP_CALL( SCIPgetTransformedVar(scip, auditBounded, &target) );
   SCIP_CALL( SCIPgetTransformedVar(scip, SCIPfindVar(scip, "x"), &inputs[0]) );
   SCIP_CALL( SCIPgetTransformedVar(scip, SCIPfindVar(scip, "y"), &inputs[1]) );
   SCIP_CALL( SCIPmultiaggregateVar(scip, target, 2, inputs, coefficients, 0.0, &infeasible, &aggregated) );
   cr_assert(!infeasible && aggregated);
   cr_assert_eq(SCIPvarGetStatus(target), SCIP_VARSTATUS_MULTAGGR);
   for( int i = 0; i < SCIPgetNFixedVars(scip); ++i )
      if( SCIPgetFixedVars(scip)[i] == target ) present = TRUE;
   cr_assert(present, "MULTAGGR owner must appear in the public fixed/aggregated array");
   SCIP_CALL( SCIPgetTransformedCons(scip, auditLink, &link) );
   SCIP_CALL( SCIPdelCons(scip, link) );
   ++*naggrvars; ++*ndelconss;
   *result = SCIP_SUCCESS;
   cr_log_info("bounded owner status MULTAGGR=%d, present in fixed/aggregated array=%d, activevars=%d, inactivevars=%d",
      SCIPvarGetStatus(target), present, SCIPgetNVars(scip), SCIPgetNFixedVars(scip));
   return SCIP_OKAY;
}
Test(finitefibers, audit_original_bounded_multiaggregated_owner)
{
   SCIP_PRESOL* presol;
   variable("x", 0, 1, 0, SCIP_VARTYPE_BINARY);
   variable("y", 0, 1, 0, SCIP_VARTYPE_BINARY);
   variable("t", -SCIPinfinity(scip), SCIPinfinity(scip), 1, SCIP_VARTYPE_CONTINUOUS);
   SCIP_CALL( SCIPcreateVarBasic(scip, &auditBounded, "bounded-z", 0, 1, 0, SCIP_VARTYPE_CONTINUOUS) );
   SCIP_CALL( SCIPaddVar(scip, auditBounded) );
   constraint("[linear] <bounded-link>: <bounded-z>-<x>-<y> == 0;");
   auditLink = SCIPfindCons(scip, "bounded-link");
   constraint("[nonlinear] <objective>: -6*<x>-6*<y>+<x>*<y>-<t> <= 0;");
   SCIP_CALL( SCIPsetHeuristics(scip, SCIP_PARAMSETTING_OFF, TRUE) );
   SCIP_CALL( SCIPincludePresolBasic(scip, &presol, "audit-bounded-owner", "valid bounded owner elimination",
      300000000, 1, SCIP_PRESOLTIMING_FAST, auditAggregateBounded, NULL) );
   SCIP_CALL( SCIPpresolve(scip) );
   cr_assert_gt(SCIPpresolGetNCalls(SCIPfindPresol(scip, "finitefibers")), 0);
   cr_assert_eq(fixings(), 0);
   /* This probe verifies admission/ownership only. The baseline full-solve
    * continuation has a separate ON/OFF-matching infeasibility behavior. */
   SCIP_CALL( SCIPreleaseVar(scip, &auditBounded) );
}
