#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/cons_linear.h"
#include "scip/cons_nonlinear.h"
#include "scip/pub_cons.h"
#include "scip/pub_presol.h"
#include "scip/pub_var.h"
#include <math.h>
#include <stdio.h>

static SCIP_VAR* vars[3];
static SCIP_VAR* livez;
static SCIP_IMPLINTTYPE impltype;
static int fractionalchecks;
static int explicitchecks;

/* WEAK: z>=1 leaves an integer optimum; STRONG: z=1 makes every feasible
 * carrier integral. These constraints make both annotations truthful.
 */
static SCIP_DECL_CONSLOCK(carrierLock) { return SCIP_OKAY; }
static SCIP_DECL_CONSINIT(carrierInit)
{
   SCIP_CALL( SCIPgetTransformedVar(scip, vars[2], &livez) );
   SCIP_CALL( SCIPaddVarLocks(scip, livez, 1, 1) );
   return SCIP_OKAY;
}
static SCIP_DECL_CONSCHECK(carrierCheck)
{
   SCIP_Real value = SCIPgetSolVal(scip, sol, vars[2]);
   if( value == 0.5 ) ++fractionalchecks;
   *result = (value >= 1 && (impltype == SCIP_IMPLINTTYPE_WEAK || value == 1))
      ? SCIP_FEASIBLE : SCIP_INFEASIBLE;
   return SCIP_OKAY;
}
static SCIP_RETCODE enforceCarrier(SCIP* scip, SCIP_RESULT* result)
{
   SCIP_Bool infeasible = FALSE, lower = FALSE, upper = FALSE;
   SCIP_CALL( SCIPtightenVarLb(scip, livez, 1, TRUE, &infeasible, &lower) );
   if( !infeasible && impltype == SCIP_IMPLINTTYPE_STRONG )
      SCIP_CALL( SCIPtightenVarUb(scip, livez, 1, TRUE, &infeasible, &upper) );
   *result = infeasible ? SCIP_CUTOFF : (lower || upper ? SCIP_REDUCEDDOM : SCIP_FEASIBLE);
   return SCIP_OKAY;
}
static SCIP_DECL_CONSENFOLP(carrierLP) { return enforceCarrier(scip, result); }
static SCIP_DECL_CONSENFOPS(carrierPS) { return enforceCarrier(scip, result); }

static SCIP_DECL_PRESOLEXEC(checkFractionalPoint)
{
   SCIP_SOL* sol = NULL;
   SCIP_VAR* live[3];
   SCIP_Bool current = TRUE, original = TRUE;
   int i;
   *result = SCIP_DIDNOTFIND;
   SCIP_CALL( SCIPcreateSol(scip, &sol, NULL) );
   for( i = 0; i < 3; ++i ) SCIP_CALL( SCIPgetTransformedVar(scip, vars[i], &live[i]) );
   SCIP_CALL( SCIPsetSolVal(scip, sol, live[0], 0) );
   SCIP_CALL( SCIPsetSolVal(scip, sol, live[1], 1) );
   SCIP_CALL( SCIPsetSolVal(scip, sol, live[2], 0.5) );
   SCIP_CALL( SCIPcheckSol(scip, sol, FALSE, TRUE, TRUE, TRUE, TRUE, &current) );
   SCIP_CALL( SCIPcheckSolOrig(scip, sol, &original, FALSE, TRUE) );
   SCIP_CALL( SCIPfreeSol(scip, &sol) );
   printf("explicit fractional point: impl=%d current=%d original=%d\n", impltype, current, original);
   if( current || original ) return SCIP_ERROR;
   ++explicitchecks;
   return SCIP_OKAY;
}

static SCIP_RETCODE solveCase(SCIP_IMPLINTTYPE annotation, int enabled)
{
   SCIP* scip = NULL;
   SCIP_CONSHDLR* handler = NULL;
   SCIP_PRESOL* probe = NULL;
   SCIP_CONS* count = NULL;
   SCIP_CONS* row = NULL;
   SCIP_EXPR* expr = NULL;
   SCIP_Real coefs[2] = {1, 1};
   SCIP_Bool infeasible = FALSE;
   int i;
   impltype = annotation;
   fractionalchecks = explicitchecks = 0;
   SCIP_CALL( SCIPcreate(&scip) );
   SCIP_CALL( SCIPincludeDefaultPlugins(scip) );
   SCIP_CALL( SCIPcreateProbBasic(scip, "truthful-implied-carrier") );
   SCIP_CALL( SCIPsetIntParam(scip, "display/verblevel", 0) );
   SCIP_CALL( SCIPsetPresolving(scip, SCIP_PARAMSETTING_OFF, TRUE) );
   SCIP_CALL( SCIPsetHeuristics(scip, SCIP_PARAMSETTING_OFF, TRUE) );
   SCIP_CALL( SCIPsetSeparating(scip, SCIP_PARAMSETTING_OFF, TRUE) );
   SCIP_CALL( SCIPsetIntParam(scip, "presolving/maxrounds", 1) );
   SCIP_CALL( SCIPsetIntParam(scip, "presolving/cardinalitycore/maxrounds", 1) );
   SCIP_CALL( SCIPsetBoolParam(scip, "presolving/cardinalitycore/enabled", enabled) );
   for( i = 0; i < 3; ++i )
   {
      const char* name = i == 0 ? "x" : (i == 1 ? "y" : "z");
      SCIP_CALL( SCIPcreateVarBasic(scip, &vars[i], name, i == 2 ? -SCIPinfinity(scip) : 0,
         i == 2 ? SCIPinfinity(scip) : 1, i == 2 ? 1 : 0,
         i == 2 ? SCIP_VARTYPE_CONTINUOUS : SCIP_VARTYPE_BINARY) );
      SCIP_CALL( SCIPaddVar(scip, vars[i]) );
   }
   SCIP_CALL( SCIPchgVarImplType(scip, vars[2], annotation, &infeasible) );
   if( infeasible || SCIPvarGetType(vars[2]) != SCIP_VARTYPE_CONTINUOUS ) return SCIP_ERROR;
   SCIP_CALL( SCIPcreateConsBasicLinear(scip, &count, "count", 2, vars, coefs, 1, 1) );
   SCIP_CALL( SCIPaddCons(scip, count) );
   SCIP_CALL( SCIPparseExpr(scip, &expr, "0.5+0.5*<x>-<z>", NULL, NULL, NULL) );
   SCIP_CALL( SCIPcreateConsBasicNonlinear(scip, &row, "objective", expr, -SCIPinfinity(scip), 0) );
   SCIP_CALL( SCIPaddCons(scip, row) );
   SCIP_CALL( SCIPreleaseExpr(scip, &expr) );
   SCIP_CALL( SCIPincludeConshdlrBasic(scip, &handler, "carrier-owner", "truthful implied carrier domain",
      1000000, 1000000, 1, FALSE, carrierLP, carrierPS, carrierCheck, carrierLock, NULL) );
   SCIP_CALL( SCIPsetConshdlrInit(scip, handler, carrierInit) );
   SCIP_CALL( SCIPincludePresolBasic(scip, &probe, "check-fractional", "independent checker probe",
      99999999, 1, SCIP_PRESOLTIMING_FAST, checkFractionalPoint, NULL) );
   SCIP_CALL( SCIPsetIntParam(scip, "lp/threads", 1) );
   SCIP_CALL( SCIPsetIntParam(scip, "parallel/maxnthreads", 1) );
   SCIP_CALL( SCIPpresolve(scip) );
   printf("presolve: impl=%d enabled=%d fractionalchecks=%d boundchanges=%d incumbent=%d\n",
      annotation, enabled, fractionalchecks, SCIPpresolGetNChgBds(SCIPfindPresol(scip, "cardinalitycore")),
      SCIPgetBestSol(scip) != NULL);
   if( explicitchecks != 1 || SCIPgetBestSol(scip) != NULL
      || SCIPpresolGetNChgBds(SCIPfindPresol(scip, "cardinalitycore")) != 0 ) return SCIP_ERROR;
   SCIP_CALL( SCIPsolve(scip) );
   printf("solve: impl=%d enabled=%d status=%d primal=%.17g dual=%.17g\n",
      annotation, enabled, SCIPgetStatus(scip), SCIPgetPrimalbound(scip), SCIPgetDualbound(scip));
   if( SCIPgetStatus(scip) != SCIP_STATUS_OPTIMAL || fabs(SCIPgetPrimalbound(scip) - 1) > 1e-8
      || fabs(SCIPgetDualbound(scip) - 1) > 1e-8 ) return SCIP_ERROR;
   SCIP_CALL( SCIPreleaseCons(scip, &row) );
   SCIP_CALL( SCIPreleaseCons(scip, &count) );
   for( i = 0; i < 3; ++i ) SCIP_CALL( SCIPreleaseVar(scip, &vars[i]) );
   SCIP_CALL( SCIPfree(&scip) );
   return SCIP_OKAY;
}
int main(void)
{
   SCIP_CALL( solveCase(SCIP_IMPLINTTYPE_WEAK, 0) );
   SCIP_CALL( solveCase(SCIP_IMPLINTTYPE_WEAK, 1) );
   SCIP_CALL( solveCase(SCIP_IMPLINTTYPE_STRONG, 0) );
   SCIP_CALL( solveCase(SCIP_IMPLINTTYPE_STRONG, 1) );
   return 0;
}
