/* Output-only event handler linked with immutable AB5 objects. No cut creation/insertion. */
#include <stdio.h>
#include <time.h>
#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/cons_nonlinear.h"
#include "scip/expr_var.h"
#include "scip/expr_pow.h"
#include "scip/expr_sum.h"
#include "scip/expr_product.h"
#include "scip/pub_lp.h"
#include "scip/pub_var.h"
#include "scip/pub_expr.h"
static int captures=0;
static double obsseconds=0;
static void expr(FILE* f, SCIP_EXPR* e) {
 const char* n=SCIPexprhdlrGetName(SCIPexprGetHdlr(e)); int k=SCIPexprGetNChildren(e),i;
 fprintf(f,"(%s",n);
 if(!strcmp(n,"var"))fprintf(f," %s",SCIPvarGetName(SCIPgetVarExprVar(e)));
 if(!strcmp(n,"pow"))fprintf(f," %a",SCIPgetExponentExprPow(e));
 if(!strcmp(n,"sum")){fprintf(f," constant=%a coefs=",SCIPgetConstantExprSum(e));for(i=0;i<k;i++)fprintf(f,"%a,",SCIPgetCoefsExprSum(e)[i]);}
 if(!strcmp(n,"prod"))fprintf(f," coefficient=%a",SCIPgetCoefExprProduct(e));
 for(i=0;i<k;i++){fputc(' ',f);expr(f,SCIPexprGetChildren(e)[i]);}fputc(')',f);
}
static SCIP_DECL_EVENTEXEC(observe) {
 FILE* f; char path[100]; int i,j,nv; SCIP_VAR** ov; clock_t t=clock();char norm;
 if(captures>=2 || SCIPgetDepth(scip)!=0 || SCIPgetLPSolstat(scip)!=SCIP_LPSOLSTAT_OPTIMAL)return SCIP_OKAY;
 sprintf(path,"scip-checkpoint-%d.txt",captures);f=fopen(path,"w");if(!f)return SCIP_FILECREATEERROR;
 SCIP_CALL(SCIPgetCharParam(scip,"separating/efficacynorm",&norm));
 fprintf(f,"META event=LPSOLVED depth=%d node=%lld lpiterations=%lld rows=%d cols=%d lpobj=%a norm=%c time=%a\n",SCIPgetDepth(scip),(long long)SCIPgetNNodes(scip),(long long)SCIPgetNLPIterations(scip),SCIPgetNLPRows(scip),SCIPgetNLPCols(scip),SCIPgetLPObjval(scip),norm,SCIPgetSolvingTime(scip));
 ov=SCIPgetOrigVars(scip);nv=SCIPgetNOrigVars(scip);
 for(i=0;i<nv;i++){
  SCIP_VAR* tv;SCIP_VAR* a[10000];SCIP_Real c[10000],constant=0;int n=1,req=0;SCIP_RETCODE ret;
  SCIP_CALL(SCIPgetTransformedVar(scip,ov[i],&tv));a[0]=tv;c[0]=1;
  ret=SCIPgetProbvarLinearSum(scip,a,c,&n,10000,&constant,&req);
  fprintf(f,"ORIG %s value=%a lb=%a ub=%a transformed=%s status=%d mapret=%d n=%d required=%d constant=%a",SCIPvarGetName(ov[i]),SCIPgetSolVal(scip,NULL,ov[i]),SCIPvarGetLbOriginal(ov[i]),SCIPvarGetUbOriginal(ov[i]),SCIPvarGetName(tv),(int)SCIPvarGetStatus(tv),(int)ret,n,req,constant);
  if(ret==SCIP_OKAY && req<=10000)for(j=0;j<n;j++)fprintf(f," %s:%a",SCIPvarGetName(a[j]),c[j]);fputc('\n',f);
 }
 for(i=0;i<SCIPgetNVars(scip);i++){
  SCIP_VAR* v=SCIPgetVars(scip)[i];fprintf(f,"ACTIVE %s value=%a lbglobal=%a ubglobal=%a lblocal=%a ublocal=%a status=%d col=%d\n",SCIPvarGetName(v),SCIPgetSolVal(scip,NULL,v),SCIPvarGetLbGlobal(v),SCIPvarGetUbGlobal(v),SCIPvarGetLbLocal(v),SCIPvarGetUbLocal(v),(int)SCIPvarGetStatus(v),SCIPvarGetCol(v)!=NULL);
 }
 for(i=0;i<SCIPgetNLPRows(scip);i++){
  SCIP_ROW* row=SCIPgetLPRows(scip)[i];SCIP_COL** cs=SCIProwGetCols(row);SCIP_Real* vs=SCIProwGetVals(row);
  fprintf(f,"ROW %s lhs=%a rhs=%a constant=%a local=%d n=%d",SCIProwGetName(row),SCIProwGetLhs(row),SCIProwGetRhs(row),SCIProwGetConstant(row),SCIProwIsLocal(row),SCIProwGetNNonz(row));
  for(j=0;j<SCIProwGetNNonz(row);j++)fprintf(f," %s:%a",SCIPvarGetName(SCIPcolGetVar(cs[j])),vs[j]);fputc('\n',f);
 }
 fclose(f);sprintf(path,"scip-transformed-%d.cip",captures);SCIP_CALL(SCIPwriteTransProblem(scip,path,"cip",FALSE));
 captures++;obsseconds+=(double)(clock()-t)/CLOCKS_PER_SEC;return SCIP_OKAY;
}
static SCIP_DECL_EVENTINIT(init) {SCIP_CALL(SCIPcatchEvent(scip,SCIP_EVENTTYPE_LPSOLVED,eventhdlr,NULL,NULL));return SCIP_OKAY;}
static SCIP_DECL_EVENTEXIT(done) {SCIP_CALL(SCIPdropEvent(scip,SCIP_EVENTTYPE_LPSOLVED,eventhdlr,NULL,-1));return SCIP_OKAY;}
int main(void){
 SCIP* scip=NULL;SCIP_EVENTHDLR* h=NULL;FILE* f;int i;
 SCIP_CALL_ABORT(SCIPcreate(&scip));SCIP_CALL_ABORT(SCIPincludeDefaultPlugins(scip));
 SCIP_CALL_ABORT(SCIPincludeEventhdlrBasic(scip,&h,"jc04_observe","read-only LPSOLVED capture",observe,NULL));
 SCIP_CALL_ABORT(SCIPsetEventhdlrInit(scip,h,init));SCIP_CALL_ABORT(SCIPsetEventhdlrExit(scip,h,done));
 SCIP_CALL_ABORT(SCIPsetIntParam(scip,"lp/threads",1));SCIP_CALL_ABORT(SCIPsetIntParam(scip,"parallel/maxnthreads",1));
 SCIP_CALL_ABORT(SCIPsetLongintParam(scip,"limits/nodes",1));SCIP_CALL_ABORT(SCIPsetRealParam(scip,"limits/time",60));
 SCIP_CALL_ABORT(SCIPwriteParams(scip,"scip-settings.set",TRUE,FALSE));
 SCIP_CALL_ABORT(SCIPreadProb(scip,"/home/sgusev/minlp-bench-data/minlplib/nl/waterno2_06.nl",NULL));
 SCIP_CALL_ABORT(SCIPwriteOrigProblem(scip,"scip-original.cip","cip",FALSE));
 f=fopen("scip-loaded-expressions.txt","w");
 for(i=0;i<SCIPgetNOrigConss(scip);i++){
  SCIP_CONS* c=SCIPgetOrigConss(scip)[i];
  if(!strcmp(SCIPconshdlrGetName(SCIPconsGetHdlr(c)),"nonlinear")){
   fprintf(f,"EXPR %s lhs=%a rhs=%a ",SCIPconsGetName(c),SCIPgetLhsNonlinear(c),SCIPgetRhsNonlinear(c));expr(f,SCIPgetExprNonlinear(c));fputc('\n',f);
  }
 }fclose(f);
 SCIP_CALL_ABORT(SCIPsolve(scip));SCIP_CALL_ABORT(SCIPprintStatistics(scip,NULL));
 f=fopen("scip-summary.txt","w");fprintf(f,"captures=%d status=%d nodes=%lld lpiterations=%lld dual=%a primal=%a observation_cpu_seconds=%.9g\n",captures,SCIPgetStatus(scip),(long long)SCIPgetNNodes(scip),(long long)SCIPgetNLPIterations(scip),SCIPgetDualbound(scip),SCIPgetPrimalbound(scip),obsseconds);fclose(f);
 SCIP_CALL_ABORT(SCIPfree(&scip));return 0;
}
