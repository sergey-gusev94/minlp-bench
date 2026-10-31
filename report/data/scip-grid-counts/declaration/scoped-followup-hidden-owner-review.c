/* Scoped dispatch probes for exact grid SHA 83b6f2aa. */
#include "/home/sgusev/worktrees/minlp-scip-grid-counts/tests/src/presol/gridcounts.c"

static int hiddenchecks;

static SCIP_DECL_CONSCHECK(hiddenOwnerCheck)
{
   ++hiddenchecks;
   *result = SCIP_INFEASIBLE; /* A legitimate globally infeasible hidden model. */
   return SCIP_OKAY;
}
static SCIP_DECL_CONSENFOLP(hiddenOwnerEnfolp)
{
   *result = SCIP_CUTOFF;
   return SCIP_OKAY;
}
static SCIP_DECL_CONSENFOPS(hiddenOwnerEnfops)
{
   *result = SCIP_CUTOFF;
   return SCIP_OKAY;
}
static SCIP_DECL_CONSLOCK(hiddenOwnerLocks)
{
   return SCIP_OKAY;
}

Test(gridcounts, reviewer_needscons_false_checker_screens_certificate)
{
   const int a[] = {1, 2};
   const int b[] = {1, 1};
   const int c[] = {0, 0};
   SCIP_CONSHDLR* hidden;
   createModel(5, 2, a, b, c, 0);
   SCIP_CALL( SCIPincludeConshdlrBasic(scip, &hidden, "review-hidden-owner",
      "infeasible hidden model with no explicit constraint objects", 300000000,
      300000000, -1, FALSE, hiddenOwnerEnfolp, hiddenOwnerEnfops,
      hiddenOwnerCheck, hiddenOwnerLocks, NULL) );
   SCIP_CALL( SCIPsetBoolParam(scip, "presolving/gridcounts/enabled", TRUE) );
   hiddenchecks = 0;
   SCIP_CALL( SCIPpresolve(scip) );
   cr_assert_gt(hiddenchecks, 0);
   cr_assert_eq(SCIPgetNOrigConss(scip), 6);
   cr_assert_eq(SCIPpresolGetNFixedVars(SCIPfindPresol(scip, "gridcounts")), 0);
}

Test(gridcounts, reviewer_countsols_screens_certificate)
{
   const int a[] = {1, 2};
   const int b[] = {1, 1};
   const int c[] = {0, 0};
   createModel(5, 2, a, b, c, 0);
   SCIP_CALL( SCIPsetBoolParam(scip, "constraints/countsols/active", TRUE) );
   SCIP_CALL( SCIPsetBoolParam(scip, "presolving/gridcounts/enabled", TRUE) );
   SCIP_CALL( SCIPpresolve(scip) );
   cr_assert_eq(SCIPpresolGetNFixedVars(SCIPfindPresol(scip, "gridcounts")), 0);
}

Test(gridcounts, reviewer_probe_hidden_clique)
{
   const int a[] = {1, 2};
   const int b[] = {1, 1};
   const int c[] = {0, 0};
   GRID grid;
   int64_t objective;
   SCIP_VAR* clique[2];
   SCIP_Bool infeasible;
   int found = 0;
   int i;
   createModel(5, 2, a, b, c, 0);
   memset(&grid, 0, sizeof(grid));
   grid.vars = SCIPgetOrigVars(scip);
   grid.nvars = SCIPgetNOrigVars(scip);
   SCIP_CALL( SCIPallocClearBufferArray(scip, &grid.pairs, grid.nvars * grid.nvars) );
   cr_assert(recognize(scip, &grid));
   cr_assert(construct(&grid, &objective));
   SCIP_CALL( SCIPtransformProb(scip) );
   for( i = 0; i < grid.nvars && found < 2; ++i )
      if( grid.point[i] && grid.group[i] == 0 )
      {
         SCIP_CALL( SCIPgetTransformedVar(scip, grid.vars[i], &clique[found]) );
         ++found;
      }
   cr_assert_eq(found, 2);
   SCIP_CALL( SCIPaddClique(scip, clique, NULL, 2, FALSE, &infeasible, NULL) );
   cr_assert_not(infeasible);
   SCIPfreeBufferArray(scip, &grid.pairs);
   SCIP_CALL( SCIPsetBoolParam(scip, "presolving/gridcounts/enabled", TRUE) );
   SCIP_CALL( SCIPsolve(scip) );
   fprintf(stderr, "HIDDEN-CLIQUE grid status=%d fixed=%d primal=%.17g dual=%.17g\n",
      (int)SCIPgetStatus(scip), SCIPpresolGetNFixedVars(SCIPfindPresol(scip, "gridcounts")),
      SCIPgetPrimalbound(scip), SCIPgetDualbound(scip));
}
