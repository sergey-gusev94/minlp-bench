#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/cons_linear.h"
#include "scip/cons_nonlinear.h"
#include "scip/expr_sum.h"
#include "scip/expr_value.h"
#include "scip/pub_expr.h"
#include "scip/pub_presol.h"
#include "blockmemshell/memory.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CALL(x) do { SCIP_RETCODE rc=(x); if(rc!=SCIP_OKAY) { fprintf(stderr,"CALL failed %s: %d\n",#x,(int)rc); return 2; } } while(0)
static SCIP_CONS* observedowner;
static SCIP_VAR** observedvars;
static SCIP_Real* observedvalues;
static int observedn;
static SCIP_DECL_PRESOLEXEC(observeCurrent)
{
 SCIP_CONS* live=NULL;SCIP_SOL* point=NULL;int j;
 *result=SCIP_DIDNOTRUN;if(nrounds!=0)return SCIP_OKAY;
 SCIP_CALL(SCIPgetTransformedCons(scip,observedowner,&live));
 if(live==NULL||strcmp(SCIPconshdlrGetName(SCIPconsGetHdlr(live)),"nonlinear")!=0)return SCIP_OKAY;
 SCIP_CALL(SCIPcreateSol(scip,&point,NULL));
 for(j=0;j<observedn;++j){SCIP_VAR* current=NULL;SCIP_CALL(SCIPgetTransformedVar(scip,observedvars[j],&current));SCIP_CALL(SCIPsetSolVal(scip,point,current,observedvalues[j]));}
 SCIP_CALL(SCIPevalExpr(scip,SCIPgetExprNonlinear(live),point,0));
 printf("PRELIVE_ROOT invalid=%d value=%.17g active=%d enabled=%d deleted=%d\n",SCIPexprGetEvalValue(SCIPgetExprNonlinear(live))==SCIP_INVALID,SCIPexprGetEvalValue(SCIPgetExprNonlinear(live)),SCIPconsIsActive(live),SCIPconsIsEnabled(live),SCIPconsIsDeleted(live));
 SCIP_CALL(SCIPfreeSol(scip,&point));return SCIP_OKAY;
}
int main(int argc,char**argv)
{
 SCIP* scip=NULL;SCIP_VAR* vars[5]={NULL,NULL,NULL,NULL,NULL};SCIP_CONS* owner=NULL;SCIP_EXPR* expr=NULL;SCIP_EXPR* chain=NULL;SCIP_EXPR* wrapped=NULL;SCIP_SOL* sol=NULL;
 SCIP_Bool feasible=FALSE;int n=0,i,wrappedmode;const char* feature;const char* expression;char parameter[128];SCIP_Real values[5]={0,0,0,0,0};
 if(argc!=3 && argc!=4)return 2;wrappedmode=atoi(argv[2]);
 feature=strcmp(argv[1],"fiber")==0?"finitefibers":strcmp(argv[1],"forest")==0?"binarycountforest":"pottselimination";
 CALL(SCIPcreate(&scip));CALL(SCIPincludeDefaultPlugins(scip));CALL(SCIPcreateProbBasic(scip,"raw-witness-audit"));
 CALL(SCIPsetIntParam(scip,"display/verblevel",4));CALL(SCIPsetIntParam(scip,"lp/threads",1));CALL(SCIPsetIntParam(scip,"parallel/maxnthreads",1));
 CALL(SCIPsetHeuristics(scip,SCIP_PARAMSETTING_OFF,TRUE));CALL(SCIPsetSeparating(scip,SCIP_PARAMSETTING_OFF,TRUE));CALL(SCIPsetPresolving(scip,SCIP_PARAMSETTING_OFF,TRUE));CALL(SCIPsetIntParam(scip,"presolving/maxrounds",1));
 snprintf(parameter,sizeof(parameter),"presolving/%s/maxrounds",feature);CALL(SCIPsetIntParam(scip,parameter,1));snprintf(parameter,sizeof(parameter),"presolving/%s/enabled",feature);CALL(SCIPsetBoolParam(scip,parameter,argc==4?atoi(argv[3]):TRUE));
 CALL(SCIPsetLongintParam(scip,"limits/nodes",0));CALL(SCIPsetRealParam(scip,"limits/time",600));
 if(strcmp(argv[1],"fiber")==0)
 {
  n=1;CALL(SCIPcreateVarBasic(scip,&vars[0],"x",-1,1,1,SCIP_VARTYPE_INTEGER));CALL(SCIPaddVar(scip,vars[0]));expression="<x>^2";values[0]=0;
 }
 else
 {
  n=strcmp(argv[1],"forest")==0?3:5;
  for(i=0;i<n-1;++i){char name[16];snprintf(name,sizeof(name),"x%d",i);CALL(SCIPcreateVarBasic(scip,&vars[i],name,0,1,0,SCIP_VARTYPE_BINARY));CALL(SCIPaddVar(scip,vars[i]));}
  CALL(SCIPcreateVarBasic(scip,&vars[n-1],"e",-SCIPinfinity(scip),SCIPinfinity(scip),1,SCIP_VARTYPE_CONTINUOUS));CALL(SCIPaddVar(scip,vars[n-1]));
  if(n==3){expression="-<x0>-<x1>-<e>";values[0]=values[1]=1;values[2]=-2;}
  else
  {
   SCIP_Real coefficients[2]={1,1};SCIP_CONS* row=NULL;
   for(i=0;i<2;++i){CALL(SCIPcreateConsBasicLinear(scip,&row,i?"group1":"group0",2,vars+2*i,coefficients,1,1));CALL(SCIPaddCons(scip,row));CALL(SCIPreleaseCons(scip,&row));}
   expression="-3*<x0>-2*<x2>-<e>";values[0]=values[2]=1;values[1]=values[3]=0;values[4]=-5;
  }
 }
 CALL(SCIPparseExpr(scip,&expr,expression,NULL,NULL,NULL));CALL(SCIPcreateConsBasicNonlinear(scip,&owner,"source",expr,-SCIPinfinity(scip),0));CALL(SCIPaddCons(scip,owner));CALL(SCIPreleaseExpr(scip,&expr));
 if(wrappedmode)
 {
  SCIP_Real factor=549755813888.0;SCIP_Real scales[2]={1,0};SCIP_EXPR* children[2];
  CALL(SCIPcreateExprValue(scip,&chain,1,NULL,NULL));
  for(i=0;i<30;++i){SCIP_EXPR* next=NULL;CALL(SCIPcreateExprSum(scip,&next,1,&chain,&factor,0,NULL,NULL));CALL(SCIPreleaseExpr(scip,&chain));chain=next;}
  children[0]=SCIPgetExprNonlinear(owner);children[1]=chain;
  CALL(SCIPcreateExprSum(scip,&wrapped,2,children,scales,0,NULL,NULL));CALL(SCIPchgExprNonlinear(scip,owner,wrapped));
  CALL(SCIPevalExpr(scip,chain,NULL,0));printf("RAW_CHILD invalid=%d value=%.17g\n",SCIPexprGetEvalValue(chain)==SCIP_INVALID,SCIPexprGetEvalValue(chain));
 }
 { SCIP_PRESOL* observer=NULL;observedowner=owner;observedvars=vars;observedvalues=values;observedn=n;CALL(SCIPincludePresolBasic(scip,&observer,"observe-current-raw","read-only prepublication root observation",500000000,1,SCIP_PRESOLTIMING_FAST,observeCurrent,NULL)); }
 SCIPprintVersion(scip,NULL);CALL(SCIPpresolve(scip));
 printf("PRODUCTION feature=%s wrapped=%d calls=%d fixed=%d bounds=%d sols=%d status=%d\n",feature,wrappedmode,SCIPpresolGetNCalls(SCIPfindPresol(scip,feature)),SCIPpresolGetNFixedVars(SCIPfindPresol(scip,feature)),SCIPpresolGetNChgBds(SCIPfindPresol(scip,feature)),SCIPgetNSols(scip),(int)SCIPgetStatus(scip));
 CALL(SCIPcreateOrigSol(scip,&sol,NULL));for(i=0;i<n;++i)CALL(SCIPsetSolVal(scip,sol,vars[i],values[i]));
 CALL(SCIPevalExpr(scip,SCIPgetExprNonlinear(owner),sol,0));printf("RAW_ROOT invalid=%d value=%.17g\n",SCIPexprGetEvalValue(SCIPgetExprNonlinear(owner))==SCIP_INVALID,SCIPexprGetEvalValue(SCIPgetExprNonlinear(owner)));
 {
  SCIP_CONS* live=NULL;CALL(SCIPgetTransformedCons(scip,owner,&live));
  if(live!=NULL && strcmp(SCIPconshdlrGetName(SCIPconsGetHdlr(live)),"nonlinear")==0)
  { CALL(SCIPevalExpr(scip,SCIPgetExprNonlinear(live),sol,0));printf("LIVE_ROOT invalid=%d value=%.17g active=%d deleted=%d\n",SCIPexprGetEvalValue(SCIPgetExprNonlinear(live))==SCIP_INVALID,SCIPexprGetEvalValue(SCIPgetExprNonlinear(live)),SCIPconsIsActive(live),SCIPconsIsDeleted(live)); }
 }
 CALL(SCIPcheckSolOrig(scip,sol,&feasible,FALSE,TRUE));printf("ORIGINAL_POINT_CHECK feasible=%d\n",feasible);CALL(SCIPfreeSol(scip,&sol));
 CALL(SCIPsetLongintParam(scip,"limits/nodes",1));CALL(SCIPsolve(scip));printf("FULL_SOLVE status=%d primal=%.17g fixed=%d bounds=%d\n",(int)SCIPgetStatus(scip),SCIPgetPrimalbound(scip),SCIPpresolGetNFixedVars(SCIPfindPresol(scip,feature)),SCIPpresolGetNChgBds(SCIPfindPresol(scip,feature)));
 if(wrapped!=NULL)CALL(SCIPreleaseExpr(scip,&wrapped));if(chain!=NULL)CALL(SCIPreleaseExpr(scip,&chain));CALL(SCIPreleaseCons(scip,&owner));for(i=0;i<n;++i)CALL(SCIPreleaseVar(scip,&vars[i]));CALL(SCIPfree(&scip));printf("MEMORY bytes=%lld\n",(long long)BMSgetMemoryUsed());return BMSgetMemoryUsed()!=0;
}
