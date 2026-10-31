/* Private observational plugin. No solver state, row, bound, policy or result changes. */
#include <stdio.h>
#include <stdarg.h>
#include <string.h>
#include <time.h>
#include <fenv.h>
#include "scip/scip.h"
#include "scip/cons_linear.h"
#include "scip/cons_nonlinear.h"
#include "scip/expr_var.h"
#include "scip/expr_pow.h"
#include "scip/expr_sum.h"
#include "scip/expr_product.h"
#include "scip/expr_value.h"
#include "scip/pub_event.h"
/* Prospective refusal caps; a refused/failed dump never interrupts SCIP. */
#define MAXBYTES (64UL*1024UL*1024UL)
#define MAXITEMS 20000
#define MAXNNZ 1000000
#define MAXEVENTS 200000
static FILE* stream;
static unsigned long bytes,work,events;
static int failed,captured,accepted,applied,rowid=-1;
static SCIP_Longint applylp;
static clock_t elapsed;
static void out(const char* format,...) {
 char buf[4096];int n;va_list ap;
 if(failed || !stream)return;
 va_start(ap,format);n=vsnprintf(buf,sizeof(buf),format,ap);va_end(ap);
 if(n<0 || n>=(int)sizeof(buf) || bytes+(unsigned)n>MAXBYTES || ++work>4000000){failed=1;return;}
 if(fwrite(buf,1,(size_t)n,stream)!=(size_t)n){failed=1;return;}bytes+=(unsigned)n;
}
static void variable(SCIP_VAR* v) {
 int s=(int)SCIPvarGetStatus(v),j;
 out("VAR id=%d name=%s status=%d type=%d deleted=%d obj=%a lbglobal=%a ubglobal=%a lblocal=%a ublocal=%a",SCIPvarGetIndex(v),SCIPvarGetName(v),s,(int)SCIPvarGetType(v),SCIPvarIsDeleted(v),SCIPvarGetObj(v),SCIPvarGetLbGlobal(v),SCIPvarGetUbGlobal(v),SCIPvarGetLbLocal(v),SCIPvarGetUbLocal(v));
 if(s==SCIP_VARSTATUS_ORIGINAL){SCIP_VAR* t=SCIPvarGetTransVar(v);out(" trans=%d lborig=%a uborig=%a",t?SCIPvarGetIndex(t):-1,SCIPvarGetLbOriginal(v),SCIPvarGetUbOriginal(v));}
 if(s==SCIP_VARSTATUS_AGGREGATED)out(" target=%d scalar=%a constant=%a",SCIPvarGetIndex(SCIPvarGetAggrVar(v)),SCIPvarGetAggrScalar(v),SCIPvarGetAggrConstant(v));
 if(s==SCIP_VARSTATUS_MULTAGGR){int n=SCIPvarGetMultaggrNVars(v);out(" n=%d constant=%a",n,SCIPvarGetMultaggrConstant(v));if(n>MAXITEMS)failed=1;else for(j=0;j<n;j++)out(" %d:%a",SCIPvarGetIndex(SCIPvarGetMultaggrVars(v)[j]),SCIPvarGetMultaggrScalars(v)[j]);}
 if(s==SCIP_VARSTATUS_NEGATED)out(" target=%d constant=%a",SCIPvarGetIndex(SCIPvarGetNegationVar(v)),SCIPvarGetNegationConstant(v));
 out("\n");
}
/* Recursive reads bounded by depth and writer work. All numeric data use hexadecimal binary64. */
static void expression(SCIP* scip,SCIP_EXPR* e,int depth) {
 int i,n;if(depth>128 || failed){failed=1;return;}n=SCIPexprGetNChildren(e);if(n>MAXITEMS){failed=1;return;}
 out("(%s",SCIPexprhdlrGetName(SCIPexprGetHdlr(e)));
 if(SCIPisExprVar(scip,e))out(" id=%d",SCIPvarGetIndex(SCIPgetVarExprVar(e)));
 if(SCIPisExprValue(scip,e))out(" value=%a",SCIPgetValueExprValue(e));
 if(SCIPisExprPower(scip,e))out(" exponent=%a",SCIPgetExponentExprPow(e));
 if(SCIPisExprSum(scip,e)){out(" constant=%a coefs=",SCIPgetConstantExprSum(e));for(i=0;i<n;i++)out("%a,",SCIPgetCoefsExprSum(e)[i]);}
 if(SCIPisExprProduct(scip,e))out(" coefficient=%a",SCIPgetCoefExprProduct(e));
 for(i=0;i<n;i++){out(" ");expression(scip,SCIPexprGetChildren(e)[i],depth+1);}out(")");
}
static void row(SCIP_ROW* r,const char* kind) {
 int j,n=SCIProwGetNNonz(r);SCIP_SEPA* s=SCIProwGetOriginSepa(r);
 out("%s id=%d name=%s lhs=%a rhs=%a constant=%a local=%d modifiable=%d removable=%d origin=%d sepa=%s inlp=%d n=%d",kind,SCIProwGetIndex(r),SCIProwGetName(r),SCIProwGetLhs(r),SCIProwGetRhs(r),SCIProwGetConstant(r),SCIProwIsLocal(r),SCIProwIsModifiable(r),SCIProwIsRemovable(r),(int)SCIProwGetOrigintype(r),s?SCIPsepaGetName(s):"-",SCIProwIsInLP(r),n);
 if(n>MAXNNZ){failed=1;return;}
 for(j=0;j<n;j++)out(" %d:%a",SCIPvarGetIndex(SCIPcolGetVar(SCIProwGetCols(r)[j])),SCIProwGetVals(r)[j]);out("\n");
}
static void snapshot(SCIP* scip) {
 int i,j,nv=SCIPgetNVars(scip),no=SCIPgetNOrigVars(scip),nc=SCIPgetNOrigConss(scip),nr=SCIPgetNLPRows(scip),nnz=0;
 if(nv>MAXITEMS || no>MAXITEMS || nc>MAXITEMS || nr>MAXITEMS || SCIPgetNLPCols(scip)>MAXITEMS){failed=1;return;}
 for(i=0;i<nr;i++){int n=SCIProwGetNNonz(SCIPgetLPRows(scip)[i]);if(n>MAXNNZ-nnz){failed=1;return;}nnz+=n;}
 out("SNAPSHOT originals=%d active=%d conss=%d rows=%d cols=%d nnz=%d lpstatus=%d objective=%a pending=%d sense=%d origscale=%a origoffset=%a transscale=%a transoffset=%a infinity=%a\n",no,nv,nc,nr,SCIPgetNLPCols(scip),nnz,(int)SCIPgetLPSolstat(scip),SCIPgetLPObjval(scip),SCIPgetNCuts(scip),(int)SCIPgetObjsense(scip),SCIPgetOrigObjscale(scip),SCIPgetOrigObjoffset(scip),SCIPgetTransObjscale(scip),SCIPgetTransObjoffset(scip),SCIPinfinity(scip));
 for(i=0;i<no;i++){
  SCIP_VAR* v=SCIPgetOrigVars(scip)[i];SCIP_VAR* t=SCIPvarGetTransVar(v);variable(v);
  if(t)variable(t); /* raw immediate history, never a normalized aggregate proof */
 }
 for(i=0;i<nv;i++){SCIP_VAR* v=SCIPgetVars(scip)[i];variable(v);out("ACTIVE id=%d value=%a inlp=%d\n",SCIPvarGetIndex(v),SCIPgetSolVal(scip,NULL,v),SCIPvarIsInLP(v));}
 for(i=0;i<SCIPgetNLPCols(scip);i++){SCIP_COL* c=SCIPgetLPCols(scip)[i];out("COL position=%d id=%d primal=%a lb=%a ub=%a obj=%a\n",i,SCIPvarGetIndex(SCIPcolGetVar(c)),SCIPcolGetPrimsol(c),SCIPcolGetLb(c),SCIPcolGetUb(c),SCIPcolGetObj(c));}
 for(i=0;i<nc;i++){
  SCIP_CONS* c=SCIPgetOrigConss(scip)[i];const char* h=SCIPconshdlrGetName(SCIPconsGetHdlr(c));
  out("CONS index=%d name=%s hdlr=%s original=%d deleted=%d local=%d modifiable=%d enforced=%d checked=%d ",i,SCIPconsGetName(c),h,SCIPconsIsOriginal(c),SCIPconsIsDeleted(c),SCIPconsIsLocal(c),SCIPconsIsModifiable(c),SCIPconsIsEnforced(c),SCIPconsIsChecked(c));
  if(!strcmp(h,"linear")){int n=SCIPgetNVarsLinear(scip,c);out("lhs=%a rhs=%a n=%d",SCIPgetLhsLinear(scip,c),SCIPgetRhsLinear(scip,c),n);if(n>MAXNNZ){failed=1;return;}for(j=0;j<n;j++)out(" %d:%a",SCIPvarGetIndex(SCIPgetVarsLinear(scip,c)[j]),SCIPgetValsLinear(scip,c)[j]);}
  else if(!strcmp(h,"nonlinear")){out("lhs=%a rhs=%a ",SCIPgetLhsNonlinear(c),SCIPgetRhsNonlinear(c));expression(scip,SCIPgetExprNonlinear(c),0);}
  else {out("UNSUPPORTED_SOURCE");failed=1;}
  out("\n");
 }
 for(i=0;i<nr;i++)row(SCIPgetLPRows(scip)[i],"ROW");
 out("END_SNAPSHOT\n");
}
static SCIP_DECL_EVENTEXEC(observe) {
 fenv_t environment;clock_t t=clock();SCIP_EVENTTYPE type=SCIPeventGetType(event);int saved=fegetenv(&environment)==0;
 if(!saved){failed=1;return SCIP_OKAY;}
 if(++events>MAXEVENTS){failed=1;goto finish;}
 if(type==SCIP_EVENTTYPE_LPSOLVED){
  out("LPSOLVED seq=%lu depth=%d nodes=%lld lps=%lld iterations=%lld status=%d pending=%d accepted=%d applied=%d rounds=%d\n",events,SCIPgetDepth(scip),(long long)SCIPgetNNodes(scip),(long long)SCIPgetNLPs(scip),(long long)SCIPgetNLPIterations(scip),(int)SCIPgetLPSolstat(scip),SCIPgetNCuts(scip),accepted,applied,SCIPgetNSepaRounds(scip));
  if(!captured && applied && SCIPgetDepth(scip)==0 && SCIPgetLPSolstat(scip)==SCIP_LPSOLSTAT_OPTIMAL && SCIPgetNLPs(scip)>applylp){int i,present=0;for(i=0;i<SCIPgetNLPRows(scip);i++)if(SCIProwGetIndex(SCIPgetLPRows(scip)[i])==rowid)present++;
   captured=1;out("QUALIFY present=%d rowid=%d applylp=%lld rounding=%d\n",present,rowid,(long long)applylp,fegetround());if(present!=1)failed=1;else snapshot(scip);
  }
 } else {
  SCIP_ROW* r=SCIPeventGetRow(event);
  if(SCIProwGetOriginSepa(r)==SCIPfindSepa(scip,"sharedscalar")){
   out("FIXED_EVENT type=%llu seq=%lu lps=%lld iterations=%lld pending=%d\n",(unsigned long long)type,events,(long long)SCIPgetNLPs(scip),(long long)SCIPgetNLPIterations(scip),SCIPgetNCuts(scip));row(r,"FIXED_ROW");
   if(type==SCIP_EVENTTYPE_ROWADDEDSEPA){accepted++;rowid=SCIProwGetIndex(r);}
   if(type==SCIP_EVENTTYPE_ROWADDEDLP){if(accepted!=1 || SCIProwGetIndex(r)!=rowid)failed=1;applied++;applylp=SCIPgetNLPs(scip);}
  }
 }
 finish:elapsed+=clock()-t;if(fesetenv(&environment)!=0)failed=1;return SCIP_OKAY;
}
static SCIP_EVENTTYPE mask(void){return SCIP_EVENTTYPE_LPSOLVED|SCIP_EVENTTYPE_ROWADDEDSEPA|SCIP_EVENTTYPE_ROWADDEDLP|SCIP_EVENTTYPE_ROWDELETEDLP|SCIP_EVENTTYPE_ROWDELETEDSEPA;}
static SCIP_DECL_EVENTINIT(init) {
 bytes=work=events=0;failed=captured=accepted=applied=0;rowid=-1;elapsed=0;applylp=-1;
 stream=fopen("observer.txt","wb");if(!stream)failed=1;
 SCIP_CALL(SCIPcatchEvent(scip,mask(),eventhdlr,NULL,NULL));return SCIP_OKAY;
}
static SCIP_DECL_EVENTEXIT(done) {
 SCIP_CALL(SCIPdropEvent(scip,mask(),eventhdlr,NULL,-1));
 if(stream){int closefailed;fprintf(stream,"OBSERVER_END failed=%d captured=%d accepted=%d applied=%d events=%lu work=%lu bytes_before_end=%lu cpu_ticks=%lld clocks_per_second=%ld\n",failed,captured,accepted,applied,events,work,bytes,(long long)elapsed,(long)CLOCKS_PER_SEC);closefailed=fclose(stream);stream=NULL;if(closefailed)fprintf(stderr,"OBSERVER_CLOSE_FAILED\n");}
 captured=accepted=applied=0;rowid=-1;return SCIP_OKAY;
}
SCIP_RETCODE includeDiagnosticObserver(SCIP* scip) {
 SCIP_EVENTHDLR* h=NULL;
 SCIP_CALL(SCIPincludeEventhdlrBasic(scip,&h,"jc04_observer","bounded read-only post-fixed checkpoint",observe,NULL));
 SCIP_CALL(SCIPsetEventhdlrInit(scip,h,init));SCIP_CALL(SCIPsetEventhdlrExit(scip,h,done));return SCIP_OKAY;
}
