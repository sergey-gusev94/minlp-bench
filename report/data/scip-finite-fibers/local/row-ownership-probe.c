/* Supplementary public-API audit; no production or committed test changes. */
#include "/home/sgusev/worktrees/minlp-scip-finite-fibers/tests/src/presol/finitefibers.c"
static void auditNonowningRow(SCIP_Bool impossible)
{
   for( int mode = 0; mode < 2; ++mode )
   {
      SCIP_CONS* original;
      SCIP_CONS* transformed;
      SCIP_Bool success;
      SCIP_VAR* current;
      variable("x", -10, 10, 1, SCIP_VARTYPE_INTEGER);
      SCIP_CALL( SCIPparseCons(scip, &original,
         impossible ? "[nonlinear] <not-owning>: <x>^2 <= -1;" : "[nonlinear] <not-owning>: <x>^2 <= 1;",
         TRUE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, &success) );
      cr_assert(success);
      cr_assert(!SCIPconsIsChecked(original) && !SCIPconsIsEnforced(original));
      SCIP_CALL( SCIPaddCons(scip, original) );
      SCIP_CALL( SCIPsetPresolving(scip, SCIP_PARAMSETTING_OFF, TRUE) );
      SCIP_CALL( SCIPsetHeuristics(scip, SCIP_PARAMSETTING_OFF, TRUE) );
      SCIP_CALL( SCIPsetIntParam(scip, "presolving/maxrounds", 1) );
      SCIP_CALL( SCIPsetIntParam(scip, "presolving/finitefibers/maxrounds", 1) );
      SCIP_CALL( SCIPsetBoolParam(scip, "presolving/finitefibers/enabled", mode != 0) );
      cr_assert(SCIPallowStrongDualReds(scip));
      SCIP_CALL( SCIPtransformProb(scip) );
      SCIP_CALL( SCIPgetTransformedCons(scip, original, &transformed) );
      SCIP_CALL( SCIPdisableCons(scip, transformed) );
      cr_assert(!SCIPconsIsEnabled(transformed));
      cr_assert(!SCIPconsIsChecked(transformed) && !SCIPconsIsEnforced(transformed));
      SCIP_CALL( SCIPgetTransformedVar(scip, SCIPfindVar(scip, "x"), &current) );
      cr_assert_float_eq(SCIPvarGetLbGlobal(current), -10, 0);
      cr_assert_float_eq(SCIPvarGetUbGlobal(current), 10, 0);
      SCIP_CALL( SCIPpresolve(scip) );
      if( mode ) cr_assert_gt(SCIPpresolGetNCalls(SCIPfindPresol(scip, "finitefibers")), 0);
      cr_assert_eq(fixings(), 0);
      SCIP_CALL( SCIPsolve(scip) );
      cr_assert_eq(SCIPgetStatus(scip), SCIP_STATUS_OPTIMAL);
      cr_assert_float_eq(SCIPgetPrimalbound(scip), -10, 1e-8);
      cr_log_info("unchecked/unenforced disabled row, impossible=%d, feature=%d: optimal=-10, feature fixings=0",
         impossible, mode);
      SCIP_CALL( SCIPreleaseCons(scip, &original) );
      teardown(); setup();
   }
}
Test(finitefibers, audit_nonowning_disabled_row_cannot_change_optimum)
{
   auditNonowningRow(FALSE);
}
Test(finitefibers, audit_nonowning_disabled_row_cannot_prove_infeasibility)
{
   auditNonowningRow(TRUE);
}
