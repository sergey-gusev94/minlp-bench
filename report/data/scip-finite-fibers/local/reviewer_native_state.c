/* Independent live native-state admission checks for the final review delta. */
#define main original_grid_main
#include "reviewer_adversarial.c"
#undef main
static int upper;
static SCIP_DECL_PRESOLEXEC(addNativeBound)
{
   SCIP_VAR* x; SCIP_VAR* y; SCIP_Bool infeasible; int changes=0;
   *result=SCIP_DIDNOTRUN;
   if(nrounds!=0)return SCIP_OKAY;
   SCIP_CALL(SCIPgetTransformedVar(scip,SCIPfindVar(scip,"x"),&x));
   SCIP_CALL(SCIPgetTransformedVar(scip,SCIPfindVar(scip,"y"),&y));
   if(upper){SCIP_CALL(SCIPaddVarVub(scip,x,y,1,0,&infeasible,&changes));}
   else{SCIP_CALL(SCIPaddVarVlb(scip,x,y,1,0,&infeasible,&changes));}
   assert(!infeasible);
   assert(SCIPvarGetNVlbs(x)+SCIPvarGetNVubs(x)>0);
   *result=SCIP_SUCCESS;
   return SCIP_OKAY;
}
static void checkRefusal(void)
{
   SCIP_CALL_ABORT(SCIPpresolve(scip));
   SCIP_PRESOL* p=SCIPfindPresol(scip,"finitefibers");
   assert(SCIPpresolGetNCalls(p)>0);
   assert(SCIPpresolGetNFixedVars(p)==0);
   SCIP_CALL_ABORT(SCIPfree(&scip));
}
int main(void)
{
   for(upper=0;upper<2;++upper)
   {
      SCIP_PRESOL* p;
      setup(0);
      SCIP_CALL_ABORT(SCIPsetHeuristics(scip,SCIP_PARAMSETTING_OFF,TRUE));
      variable("x",0,3,0,SCIP_VARTYPE_INTEGER);
      variable("y",0,3,0,SCIP_VARTYPE_INTEGER);
      variable("t",-SCIPinfinity(scip),SCIPinfinity(scip),1,SCIP_VARTYPE_CONTINUOUS);
      row(upper?"[nonlinear] <objective>: (<x>-3)^2+<y>^2-<t> <= 0;":"[nonlinear] <objective>: <x>^2+(<y>-3)^2-<t> <= 0;");
      SCIP_CALL_ABORT(SCIPincludePresolBasic(scip,&p,"independent-native-bound","install live native relation",10000000,1,SCIP_PRESOLTIMING_FAST,addNativeBound,NULL));
      checkRefusal();
   }
   setup(0);
   SCIP_CALL_ABORT(SCIPsetHeuristics(scip,SCIP_PARAMSETTING_OFF,TRUE));
   variable("x",0,1,0,SCIP_VARTYPE_BINARY);
   variable("y",0,3,0,SCIP_VARTYPE_INTEGER);
   variable("t",-SCIPinfinity(scip),SCIPinfinity(scip),1,SCIP_VARTYPE_CONTINUOUS);
   row("[nonlinear] <objective>: -<x>+(<y>-3)^2-<t> <= 0;");
   SCIP_CALL_ABORT(SCIPtransformProb(scip));
   SCIP_VAR* x; SCIP_VAR* y; SCIP_Bool infeasible; int changes=0;
   SCIP_CALL_ABORT(SCIPgetTransformedVar(scip,SCIPfindVar(scip,"x"),&x));
   SCIP_CALL_ABORT(SCIPgetTransformedVar(scip,SCIPfindVar(scip,"y"),&y));
   SCIP_CALL_ABORT(SCIPaddVarImplication(scip,x,TRUE,y,SCIP_BOUNDTYPE_UPPER,1,&infeasible,&changes));
   assert(!infeasible);
   assert(SCIPvarGetNImpls(x,TRUE)>0);
   checkRefusal();
   puts("Independent native-state refusals: 3; each feature callback executed without fixings");
   return 0;
}
