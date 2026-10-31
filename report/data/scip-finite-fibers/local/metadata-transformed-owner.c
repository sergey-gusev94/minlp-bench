/* Supplementary public-API admission audit; production source is unchanged. */
#include "/home/sgusev/worktrees/minlp-scip-finite-fibers/tests/src/presol/finitefibers.c"
static SCIP_DECL_PRESOLEXEC(auditTransformedOwner)
{
   SCIP_VAR* extra;
   SCIP_VAR* inputs[2];
   SCIP_VAR* rowvars[3];
   SCIP_CONS* link;
   SCIP_Real coefficients[2] = {1.0, 1.0};
   SCIP_Real rowcoefs[3] = {1.0, -1.0, -1.0};
   SCIP_Bool infeasible;
   SCIP_Bool aggregated;
   SCIP_Bool present = FALSE;
   *result = SCIP_DIDNOTRUN;
   if( nrounds != 0 ) return SCIP_OKAY;
   SCIP_CALL( SCIPgetTransformedVar(scip, SCIPfindVar(scip, "x"), &inputs[0]) );
   SCIP_CALL( SCIPgetTransformedVar(scip, SCIPfindVar(scip, "y"), &inputs[1]) );
   SCIP_CALL( SCIPcreateVarBasic(scip, &extra, "transformed-only-sum", 0, 1, 0, SCIP_VARTYPE_CONTINUOUS) );
   SCIP_CALL( SCIPaddVar(scip, extra) );
   rowvars[0] = extra; rowvars[1] = inputs[0]; rowvars[2] = inputs[1];
   SCIP_CALL( SCIPcreateConsBasicLinear(scip, &link, "transformed-only-link", 3, rowvars, rowcoefs, 0, 0) );
   SCIP_CALL( SCIPaddCons(scip, link) );
   SCIP_CALL( SCIPmultiaggregateVar(scip, extra, 2, inputs, coefficients, 0, &infeasible, &aggregated) );
   cr_assert(!infeasible && aggregated);
   cr_assert_eq(SCIPvarGetStatus(extra), SCIP_VARSTATUS_MULTAGGR);
   SCIP_CALL( SCIPdelCons(scip, link) );
   SCIP_CALL( SCIPreleaseCons(scip, &link) );
   for( int i = 0; i < SCIPgetNFixedVars(scip); ++i )
      if( SCIPgetFixedVars(scip)[i] == extra ) present = TRUE;
   cr_assert(present);
   cr_assert_eq(SCIPgetNOrigVars(scip), 3);
   cr_assert_eq(SCIPgetNVars(scip), 3);
   cr_assert_eq(SCIPgetNOrigConss(scip), 1);
   cr_assert_eq(SCIPgetNConss(scip), 1);
   cr_assert_eq(SCIPgetNCliques(scip), 0);
   for( int i = 0; i < 2; ++i )
   {
      cr_assert_eq(SCIPvarGetNVlbs(inputs[i]), 0);
      cr_assert_eq(SCIPvarGetNVubs(inputs[i]), 0);
      cr_assert_eq(SCIPvarGetNImpls(inputs[i], FALSE), 0);
      cr_assert_eq(SCIPvarGetNImpls(inputs[i], TRUE), 0);
   }
   cr_log_info("transformed-only bounded MULTAGGR owner: original/live vars=%d/%d, rows=%d/%d, inactive=%d, present=%d, cliques=0, VLB/VUB/implications=0",
      SCIPgetNOrigVars(scip), SCIPgetNVars(scip), SCIPgetNOrigConss(scip), SCIPgetNConss(scip), SCIPgetNFixedVars(scip), present);
   SCIP_CALL( SCIPreleaseVar(scip, &extra) );
   ++*naggrvars; ++*ndelconss;
   *result = SCIP_SUCCESS;
   return SCIP_OKAY;
}
Test(finitefibers, audit_transformed_only_bounded_multiaggregated_owner)
{
   SCIP_PRESOL* presol;
   variable("x", 0, 1, 0, SCIP_VARTYPE_BINARY);
   variable("y", 0, 1, 0, SCIP_VARTYPE_BINARY);
   variable("t", -SCIPinfinity(scip), SCIPinfinity(scip), 1, SCIP_VARTYPE_CONTINUOUS);
   constraint("[nonlinear] <objective>: -6*<x>-6*<y>+<x>*<y>-<t> <= 0;");
   SCIP_CALL( SCIPsetHeuristics(scip, SCIP_PARAMSETTING_OFF, TRUE) );
   SCIP_CALL( SCIPincludePresolBasic(scip, &presol, "audit-transformed-owner", "bounded transformed-only owner",
      300000000, 1, SCIP_PRESOLTIMING_FAST, auditTransformedOwner, NULL) );
   SCIP_CALL( SCIPpresolve(scip) );
   cr_assert_gt(SCIPpresolGetNCalls(SCIPfindPresol(scip, "finitefibers")), 0);
   cr_assert_eq(fixings(), 0);
}
