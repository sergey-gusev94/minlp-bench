/* Output-local, read-only baseline observer. No cap, rows or search changes. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <time.h>
#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/cons_linear.h"
#include "scip/cons_nonlinear.h"
#include "scip/pub_expr.h"
static FILE* out;
static SCIP_VAR** orig;
static int nv;
static unsigned visits,lookups;
static void need(int ok){if(!ok){fputs("CAPTURE_REFUSE\n",stderr);exit(6);}}
static int indexof(SCIP_VAR* v) { int i; for(i=0;i<nv;i++){need(++lookups<=20000000);if(orig[i]==v)return i;} abort(); }
static void expr(SCIP_EXPR* e, unsigned depth) {
 need(depth<=128 && ++visits<=20000);
 const char* type=SCIPexprhdlrGetName(SCIPexprGetHdlr(e));
 int n=SCIPexprGetNChildren(e),i; SCIP_EXPR** kids=SCIPexprGetChildren(e);need(n>=0 && n<=4096);
 fprintf(out,"{\"type\":\"%s\"",type);
 if(!strcmp(type,"var"))fprintf(out,",\"index\":%d",indexof(SCIPgetVarExprVar(e)));
 else if(!strcmp(type,"val"))fprintf(out,",\"value\":\"%a\"",SCIPgetValueExprValue(e));
 else if(!strcmp(type,"sum")) {
  fprintf(out,",\"constant\":\"%a\",\"coefs\":[",SCIPgetConstantExprSum(e));
  for(i=0;i<n;i++)fprintf(out,"%s\"%a\"",i?",":"",SCIPgetCoefsExprSum(e)[i]);fprintf(out,"]");
 } else if(!strcmp(type,"prod"))fprintf(out,",\"coef\":\"%a\"",SCIPgetCoefExprProduct(e));
 else if(!strcmp(type,"pow"))fprintf(out,",\"exponent\":\"%a\"",SCIPgetExponentExprPow(e));
 else {fprintf(stderr,"UNSUPPORTED expression %s\n",type);exit(4);}
 fprintf(out,",\"children\":[");for(i=0;i<n;i++){if(i)fprintf(out,",");expr(kids[i],depth+1);}fprintf(out,"]}");
}
static double wall(void){ struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9; }
static SCIP_RETCODE observe(const char* input,const char* raw) {
 SCIP* s=NULL;SCIP_CONS** cs;int nc,i,j;double t,readtime,presolvetime;SCIP_VAR* obj=NULL;
 SCIP_CALL(SCIPcreate(&s));SCIP_CALL(SCIPincludeDefaultPlugins(s));
 SCIP_CALL(SCIPsetIntParam(s,"lp/threads",1));SCIP_CALL(SCIPsetIntParam(s,"parallel/maxnthreads",1));
 SCIP_CALL(SCIPsetRealParam(s,"limits/time",5.0));
 t=wall();SCIP_CALL(SCIPreadProb(s,input,NULL));readtime=wall()-t;
 nv=SCIPgetNOrigVars(s);orig=SCIPgetOrigVars(s);nc=SCIPgetNOrigConss(s);cs=SCIPgetOrigConss(s);need(nv<=1024 && nc<=1024);
 out=fopen(raw,"w");if(!out)return SCIP_FILECREATEERROR;
 fprintf(out,"{\"authority\":\"SCIP original native expression tree, binary64 hex\",\"sense\":%d,\"offset\":\"%a\",\"infinity\":\"%a\",\"vars\":[",SCIPgetObjsense(s),SCIPgetOrigObjoffset(s),SCIPinfinity(s));
 for(i=0;i<nv;i++) {
  SCIP_VAR* v=orig[i];if(i)fprintf(out,",");
  fprintf(out,"{\"name\":\"%s\",\"lb\":\"%a\",\"ub\":\"%a\",\"obj\":\"%a\",\"type\":%d}",SCIPvarGetName(v),SCIPvarGetLbOriginal(v),SCIPvarGetUbOriginal(v),SCIPvarGetObj(v),SCIPvarGetType(v));
  if(SCIPvarGetObj(v)!=0.0){if(obj)abort();obj=v;}
 }
 fprintf(out,"],\"rows\":[");
 for(i=0;i<nc;i++) {
  const char* type=SCIPconshdlrGetName(SCIPconsGetHdlr(cs[i]));if(i)fprintf(out,",");
  fprintf(out,"{\"id\":\"%d\",\"handler\":\"%s\",",i,type);
  if(!strcmp(type,"linear")) {
   int n=SCIPgetNVarsLinear(s,cs[i]);SCIP_VAR** vs=SCIPgetVarsLinear(s,cs[i]);SCIP_Real* co=SCIPgetValsLinear(s,cs[i]);need(n>=0 && n<=4096);
   fprintf(out,"\"lb\":\"%a\",\"ub\":\"%a\",\"linear\":[",SCIPgetLhsLinear(s,cs[i]),SCIPgetRhsLinear(s,cs[i]));
   for(j=0;j<n;j++)fprintf(out,"%s[%d,\"%a\"]",j?",":"",indexof(vs[j]),co[j]);fprintf(out,"]}");
  } else if(!strcmp(type,"nonlinear")) {
   fprintf(out,"\"lb\":\"%a\",\"ub\":\"%a\",\"expr\":",SCIPgetLhsNonlinear(cs[i]),SCIPgetRhsNonlinear(cs[i]));expr(SCIPgetExprNonlinear(cs[i]),0);fprintf(out,"}");
  } else {fprintf(stderr,"UNSUPPORTED handler %s\n",type);exit(5);}
 }
 fprintf(out,"]}\n");fclose(out);out=NULL;
 fprintf(stdout,"original-read-only stage=%d vars=%d rows=%d expression_visits=%u lookup_steps=%u read_s=%.9f\n",SCIPgetStage(s),nv,nc,visits,lookups,readtime);
 SCIP_CALL(SCIPfree(&s));return SCIP_OKAY;
}
int main(int argc,char**argv){SCIP_RETCODE ret;if(argc!=3)return 2;ret=observe(argv[1],argv[2]);if(ret!=SCIP_OKAY){SCIPprintError(ret);return 1;}return 0;}
