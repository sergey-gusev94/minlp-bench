#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/cons_linear.h"
#include "scip/pub_presol.h"
#include "scip/pub_var.h"

struct Probe
{
   SCIP_VAR* originals[3];
   SCIP_VAR* owner;
   int withlink;
   int calls;
};

static SCIP_DECL_PRESOLEXEC(makeOwner)
{
   struct Probe* probe = (struct Probe*)SCIPpresolGetData(presol);
   SCIP_VAR* current[3] = {NULL, NULL, NULL};
   SCIP_CONS* link = NULL;
   SCIP_Real scalars[2] = {1.0, 1.0};
   SCIP_Bool infeasible = FALSE;
   SCIP_Bool aggregated = FALSE;
   *result = SCIP_DIDNOTFIND;
   if( probe->owner != NULL ) return SCIP_OKAY;
   ++probe->calls;
   SCIP_CALL( SCIPgetTransformedVars(scip, 3, probe->originals, current) );
   SCIP_CALL( SCIPcreateVarBasic(scip, &probe->owner, "transformed-only-sum", 1.0, 2.0,
      0.0, SCIP_VARTYPE_CONTINUOUS) );
   SCIP_CALL( SCIPaddVar(scip, probe->owner) );
   if( probe->withlink )
   {
      SCIP_VAR* linkvars[3] = {probe->owner, current[0], current[1]};
      SCIP_Real coefs[3] = {1.0, -1.0, -1.0};
      SCIP_CALL( SCIPcreateConsBasicLinear(scip, &link, "temporary-link", 3,
         linkvars, coefs, 0.0, 0.0) );
      SCIP_CALL( SCIPaddCons(scip, link) );
   }
   SCIP_CALL( SCIPmultiaggregateVar(scip, probe->owner, 2, current, scalars, 0.0,
      &infeasible, &aggregated) );
   if( infeasible || !aggregated ) return SCIP_ERROR;
   if( link != NULL )
   {
      SCIP_CALL( SCIPdelCons(scip, link) );
      SCIP_CALL( SCIPreleaseCons(scip, &link) );
      ++*naddconss;
      ++*ndelconss;
   }
   ++*naggrvars;
   *result = SCIP_SUCCESS;
   printf("after-multiaggregate: original=%d active=%d fixed=%d owner-status=%d owner-bounds=[%g,%g]\n",
      SCIPgetNOrigVars(scip), SCIPgetNVars(scip), SCIPgetNFixedVars(scip),
      (int)SCIPvarGetStatus(probe->owner), SCIPvarGetLbGlobal(probe->owner),
      SCIPvarGetUbGlobal(probe->owner));
   return SCIP_OKAY;
}

static SCIP_RETCODE runProbe(int withlink, SCIP_Bool ordinarypresolving)
{
   SCIP* scip = NULL;
   SCIP_PRESOL* presol = NULL;
   struct Probe probe;
   int i;
   memset(&probe, 0, sizeof(probe));
   probe.withlink = withlink;
   SCIP_CALL( SCIPcreate(&scip) );
   SCIP_CALL( SCIPincludeDefaultPlugins(scip) );
   SCIP_CALL( SCIPcreateProbBasic(scip, "hidden-owner-zero-objective") );
   SCIP_CALL( SCIPsetIntParam(scip, "display/verblevel", 0) );
   SCIP_CALL( SCIPsetIntParam(scip, "lp/threads", 1) );
   SCIP_CALL( SCIPsetIntParam(scip, "parallel/maxnthreads", 1) );
   SCIP_CALL( SCIPsetIntParam(scip, "misc/usesymmetry", 0) );
   SCIP_CALL( SCIPsetHeuristics(scip, SCIP_PARAMSETTING_OFF, TRUE) );
   SCIP_CALL( SCIPsetSeparating(scip, SCIP_PARAMSETTING_OFF, TRUE) );
   SCIP_CALL( SCIPsetPresolving(scip,
      ordinarypresolving ? SCIP_PARAMSETTING_DEFAULT : SCIP_PARAMSETTING_OFF, TRUE) );
   SCIP_CALL( SCIPsetIntParam(scip, "presolving/maxrounds", 1) );
   SCIP_CALL( SCIPsetLongintParam(scip, "limits/nodes", 100) );
   SCIP_CALL( SCIPsetRealParam(scip, "limits/time", 600.0) );
   for( i = 0; i < 3; ++i )
   {
      char name[16];
      (void)SCIPsnprintf(name, sizeof(name), "x%d", i);
      SCIP_CALL( SCIPcreateVarBasic(scip, &probe.originals[i], name, 0.0, 1.0,
         0.0, SCIP_VARTYPE_BINARY) );
      SCIP_CALL( SCIPaddVar(scip, probe.originals[i]) );
   }
   for( i = 0; i < 3; ++i )
   {
      SCIP_VAR* vars[2] = {probe.originals[i], probe.originals[(i+1)%3]};
      SCIP_Real coefs[2] = {1.0, -1.0};
      SCIP_CONS* cons = NULL;
      char name[16];
      (void)SCIPsnprintf(name, sizeof(name), "balance%d", i);
      SCIP_CALL( SCIPcreateConsBasicLinear(scip, &cons, name, 2, vars, coefs, 0.0, 0.0) );
      SCIP_CALL( SCIPaddCons(scip, cons) );
      SCIP_CALL( SCIPreleaseCons(scip, &cons) );
   }
   SCIP_CALL( SCIPincludePresolBasic(scip, &presol, "make-hidden-owner", "temporary native probe",
      13000000, 1, SCIP_PRESOLTIMING_FAST, makeOwner, (SCIP_PRESOLDATA*)&probe) );
   SCIP_CALL( SCIPsolve(scip) );
   printf("native-off: temporary-link=%d ordinary-presolve=%d calls=%d status=%d objective=%g",
      withlink, ordinarypresolving, probe.calls, (int)SCIPgetStatus(scip), SCIPgetPrimalbound(scip));
   if( SCIPgetBestSol(scip) != NULL )
   {
      for( i = 0; i < 3; ++i )
         printf(" x%d=%g", i, SCIPgetSolVal(scip, SCIPgetBestSol(scip), probe.originals[i]));
      if( probe.owner != NULL )
         printf(" owner-value=%g owner-bounds=[%g,%g]", SCIPgetSolVal(scip, SCIPgetBestSol(scip), probe.owner),
            SCIPvarGetLbGlobal(probe.owner), SCIPvarGetUbGlobal(probe.owner));
   }
   printf("\n");
   if( probe.owner != NULL ) SCIP_CALL( SCIPreleaseVar(scip, &probe.owner) );
   for( i = 0; i < 3; ++i ) SCIP_CALL( SCIPreleaseVar(scip, &probe.originals[i]) );
   SCIP_CALL( SCIPfree(&scip) );
   printf("remaining-block-memory=%lld\n", (long long)BMSgetMemoryUsed());
   return SCIP_OKAY;
}

int main(int argc, char** argv)
{
   SCIP_RETCODE code = runProbe(argc > 1 ? atoi(argv[1]) : 1, argc > 2 ? atoi(argv[2]) : 0);
   if( code != SCIP_OKAY ) fprintf(stderr, "native probe failed with SCIP code %d\n", (int)code);
   return code == SCIP_OKAY ? 0 : 1;
}
