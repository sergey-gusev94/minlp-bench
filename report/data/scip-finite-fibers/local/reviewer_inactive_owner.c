/* Independent bounded original owner after legal multiaggregation. */
#define main original_grid_main
#include "reviewer_adversarial.c"
#undef main
static SCIP_VAR* originalOwner;
static SCIP_CONS* originalLink;
static int ownerChecks;
static SCIP_DECL_PRESOLEXEC(aggregateOwner)
{
   SCIP_VAR* target; SCIP_VAR* xs[2]; SCIP_CONS* link;
   SCIP_Real weights[2]={1,1}; SCIP_Bool infeasible,aggregated;
   *result=SCIP_DIDNOTRUN;
   if(nrounds!=0)return SCIP_OKAY;
   SCIP_CALL(SCIPgetTransformedVar(scip,originalOwner,&target));
   if(SCIPvarGetStatus(target)!=SCIP_VARSTATUS_LOOSE)return SCIP_OKAY;
   SCIP_CALL(SCIPgetTransformedVar(scip,SCIPfindVar(scip,"x"),&xs[0]));
   SCIP_CALL(SCIPgetTransformedVar(scip,SCIPfindVar(scip,"y"),&xs[1]));
   SCIP_CALL(SCIPmultiaggregateVar(scip,target,2,xs,weights,0,&infeasible,&aggregated));
   assert(!infeasible&&aggregated);
   assert(SCIPvarGetStatus(target)==SCIP_VARSTATUS_MULTAGGR);
   int listed=0;
   for(int i=0;i<SCIPgetNFixedVars(scip);++i)if(SCIPgetFixedVars(scip)[i]==target)listed=1;
   assert(listed);
   ++ownerChecks;
   SCIP_CALL(SCIPgetTransformedCons(scip,originalLink,&link));
   SCIP_CALL(SCIPdelCons(scip,link));
   ++*naggrvars;++*ndelconss;*result=SCIP_SUCCESS;
   return SCIP_OKAY;
}
int main(void)
{
   SCIP_PRESOL* p;
   setup(0);
   SCIP_CALL_ABORT(SCIPsetHeuristics(scip,SCIP_PARAMSETTING_OFF,TRUE));
   variable("x",0,1,0,SCIP_VARTYPE_BINARY);
   variable("y",0,1,0,SCIP_VARTYPE_BINARY);
   variable("z",0,1,0,SCIP_VARTYPE_CONTINUOUS);
   variable("t",-SCIPinfinity(scip),SCIPinfinity(scip),1,SCIP_VARTYPE_CONTINUOUS);
   row("[linear] <bounded-link>: <z>-<x>-<y> == 0;");
   row("[nonlinear] <objective>: -6*<x>-6*<y>+<x>*<y>-<t> <= 0;");
   originalOwner=SCIPfindVar(scip,"z");originalLink=SCIPfindCons(scip,"bounded-link");
   SCIP_CALL_ABORT(SCIPincludePresolBasic(scip,&p,"review-inactive-owner","legal bounded original multiaggregation",10000000,1,SCIP_PRESOLTIMING_FAST,aggregateOwner,NULL));
   SCIP_CALL_ABORT(SCIPpresolve(scip));
   assert(ownerChecks==1);
   p=SCIPfindPresol(scip,"finitefibers");
   assert(SCIPpresolGetNCalls(p)>0);
   assert(SCIPpresolGetNFixedVars(p)==0);
   SCIP_CALL_ABORT(SCIPfree(&scip));
   puts("Independent bounded MULTAGGR owner: present in fixed/aggregated array; feature executed with zero fixings; bounded owner guard passed");
   return 0;
}
