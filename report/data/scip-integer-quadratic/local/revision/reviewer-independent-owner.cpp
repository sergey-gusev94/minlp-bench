#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/cons_nonlinear.h"
#include "scip/expr_var.h"
#include <cassert>
#include <cstdio>
static int before=-1,after=-1,checked=-1;
static SCIP_DECL_PRESOLEXEC(addLocalAtRoot)
{
 *result=SCIP_DIDNOTRUN;if(nrounds!=0||before!=-1)return SCIP_OKAY;SCIP_VAR* x=nullptr;SCIP_EXPR* expression=nullptr;SCIP_CONS* row=nullptr;
 SCIP_CALL(SCIPgetTransformedVar(scip,SCIPfindVar(scip,"x"),&x));SCIP_CALL(SCIPcreateExprVar(scip,&expression,x,nullptr,nullptr));SCIP_CALL(SCIPcreateConsBasicNonlinear(scip,&row,"root-local",expression,1,SCIPinfinity(scip)));SCIP_CALL(SCIPreleaseExpr(scip,&expression));before=SCIPgetNConss(scip);SCIP_CALL(SCIPaddConsLocal(scip,row,nullptr));after=SCIPgetNConss(scip);checked=SCIPconshdlrGetNCheckConss(SCIPconsGetHdlr(row));assert(!SCIPconsIsLocal(row));SCIP_CALL(SCIPreleaseCons(scip,&row));++*naddconss;*result=SCIP_SUCCESS;return SCIP_OKAY;
}
int main()
{
 SCIP* scip=nullptr;assert(SCIPcreate(&scip)==SCIP_OKAY);assert(SCIPincludeDefaultPlugins(scip)==SCIP_OKAY);assert(SCIPcreateProbBasic(scip,"public-root-owner-check")==SCIP_OKAY);assert(SCIPsetIntParam(scip,"display/verblevel",0)==SCIP_OKAY);
 for(int i=0;i<2;++i){SCIP_VAR* v=nullptr;assert(SCIPcreateVarBasic(scip,&v,i?"e":"x",i?-SCIPinfinity(scip):0,i?SCIPinfinity(scip):2,i?1:0,i?SCIP_VARTYPE_CONTINUOUS:SCIP_VARTYPE_INTEGER)==SCIP_OKAY);assert(SCIPaddVar(scip,v)==SCIP_OKAY);assert(SCIPreleaseVar(scip,&v)==SCIP_OKAY);}
 SCIP_CONS* cons=nullptr;SCIP_Bool success;assert(SCIPparseCons(scip,&cons,"[nonlinear] <objective>: <x>^2 - <e> <= 0;",TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,FALSE,FALSE,FALSE,&success)==SCIP_OKAY&&success);assert(SCIPaddCons(scip,cons)==SCIP_OKAY);assert(SCIPreleaseCons(scip,&cons)==SCIP_OKAY);
 assert(SCIPsetPresolving(scip,SCIP_PARAMSETTING_OFF,TRUE)==SCIP_OKAY);assert(SCIPsetHeuristics(scip,SCIP_PARAMSETTING_OFF,TRUE)==SCIP_OKAY);assert(SCIPsetIntParam(scip,"presolving/maxrounds",1)==SCIP_OKAY);assert(SCIPsetIntParam(scip,"presolving/integerquadratic/maxrounds",1)==SCIP_OKAY);assert(SCIPsetBoolParam(scip,"presolving/integerquadratic/enabled",TRUE)==SCIP_OKAY);SCIP_PRESOL* probe=nullptr;assert(SCIPincludePresolBasic(scip,&probe,"independent-local-owner","root local promotion",20000000,1,SCIP_PRESOLTIMING_FAST,addLocalAtRoot,nullptr)==SCIP_OKAY);assert(SCIPpresolve(scip)==SCIP_OKAY);int fixes=SCIPpresolGetNFixedVars(SCIPfindPresol(scip,"integerquadratic"));assert(before==1&&after==2&&checked==2&&fixes==0);assert(SCIPfree(&scip)==SCIP_OKAY);std::printf("{\"global_before\":%d,\"global_after\":%d,\"checked_after\":%d,\"feature_fixings\":%d,\"passed\":true}\n",before,after,checked,fixes);
}
