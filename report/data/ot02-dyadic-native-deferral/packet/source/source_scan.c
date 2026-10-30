/* Read-only feasibility probe. No row recognition, cap calculation or publication. */
#include <stdio.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <time.h>
#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/cons_linear.h"
#include "scip/cons_nonlinear.h"
#include "scip/pub_expr.h"
#define NV 1024
#define TABLE 2048
#define WORK 20000
static SCIP_VAR* table[TABLE];
static unsigned steps,visits,scalars,rows,linearrefs;
static double deadline;
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static int tick(void){return ++steps<=100000 && now()<deadline;}
static unsigned slot(SCIP_VAR* v){return (unsigned)(((uintptr_t)v>>4)*UINT64_C(11400714819323198485))&(TABLE-1);}
static int put(SCIP_VAR* v){unsigned i=slot(v);while(table[i]){if(!tick()||table[i]==v)return 0;i=(i+1)&(TABLE-1);}table[i]=v;return tick();}
static int owned(SCIP_VAR* v){unsigned i=slot(v);while(table[i]){if(!tick())return 0;if(table[i]==v)return 1;i=(i+1)&(TABLE-1);}return 0;}
static int scalar(double x){++scalars;return tick()&&isfinite(x);}
static int walk(SCIP_EXPR* e,unsigned depth){
 const char* h;SCIP_EXPR** c;int n,i;
 if(!e||depth>128||++visits>WORK||!tick())return 0;
 h=SCIPexprhdlrGetName(SCIPexprGetHdlr(e));n=SCIPexprGetNChildren(e);c=SCIPexprGetChildren(e);
 if(n<0||n>4096)return 0;
 if(!strcmp(h,"var"))return n==0&&owned(SCIPgetVarExprVar(e));
 if(!strcmp(h,"val"))return n==0&&scalar(SCIPgetValueExprValue(e));
 if(!strcmp(h,"sum")){
  if(!scalar(SCIPgetConstantExprSum(e)))return 0;
  for(i=0;i<n;i++)if(!scalar(SCIPgetCoefsExprSum(e)[i]))return 0;
 }else if(!strcmp(h,"prod")){if(!scalar(SCIPgetCoefExprProduct(e)))return 0;}
 else if(!strcmp(h,"pow")){if(n!=1||!scalar(SCIPgetExponentExprPow(e))||SCIPgetExponentExprPow(e)!=2.0)return 0;}
 else return 0;
 for(i=0;i<n;i++)if(!walk(c[i],depth+1))return 0;
 return 1;
}
static int scan(SCIP* s,SCIP_VAR** target){
 SCIP_VAR** vs=SCIPgetOrigVars(s);SCIP_CONS** cs=SCIPgetOrigConss(s);int n=SCIPgetNOrigVars(s),m=SCIPgetNOrigConss(s),i,j;
 *target=NULL;deadline=now()+1.0;
 if(n<1||n>NV||m<1||m>1024||SCIPgetObjsense(s)!=SCIP_OBJSENSE_MINIMIZE||SCIPgetOrigObjoffset(s)!=0.0)return 0;
 for(i=0;i<n;i++){
  SCIP_Real c=SCIPvarGetObj(vs[i]);
  if(!tick()||!SCIPvarIsOriginal(vs[i])||!scalar(c))return 0;
  if(c!=0.0){if(c!=-1.0||*target)return 0;*target=vs[i];}
 }
 if(!*target)return 0;
 for(i=0;i<n;i++)if(!put(vs[i])||!scalar(SCIPvarGetLbOriginal(vs[i]))||!scalar(SCIPvarGetUbOriginal(vs[i])))return 0;
 for(i=0;i<m;i++){
  const char* h=SCIPconshdlrGetName(SCIPconsGetHdlr(cs[i]));++rows;if(!tick())return 0;
  if(!strcmp(h,"linear")){
   int k=SCIPgetNVarsLinear(s,cs[i]);SCIP_VAR** v=SCIPgetVarsLinear(s,cs[i]);SCIP_Real* a=SCIPgetValsLinear(s,cs[i]);
   if(k<0||k>4096||!scalar(SCIPgetLhsLinear(s,cs[i]))||!scalar(SCIPgetRhsLinear(s,cs[i])))return 0;
   for(j=0;j<k;j++){if(++linearrefs>WORK||!owned(v[j])||!scalar(a[j]))return 0;}
  }else if(!strcmp(h,"nonlinear")){
   if(!scalar(SCIPgetLhsNonlinear(cs[i]))||!scalar(SCIPgetRhsNonlinear(cs[i]))||!walk(SCIPgetExprNonlinear(cs[i]),0))return 0;
  }else return 0;
 }
 return 1;
}
static SCIP_RETCODE readback(SCIP* s,SCIP_VAR* orig,const char* label,int cycle){
 SCIP_VAR* trans=NULL;SCIP_VAR* back;SCIP_Real a=1.0,b=0.0;
 SCIP_CALL(SCIPgetTransformedVar(s,orig,&trans));
 if(!trans)return SCIP_INVALIDDATA;
 back=trans;SCIP_CALL(SCIPvarGetOrigvarSum(&back,&a,&b));
 printf("READBACK cycle=%d point=%s stage=%d status=%d active=%d direct=%d unit=%d ub=%a infinity=%d scalar=%a offset=%a\n",cycle,label,SCIPgetStage(s),SCIPgetStatus(s),SCIPvarIsActive(trans),SCIPvarIsTransformedOrigvar(trans),back==orig&&a==1.0&&b==0.0,SCIPvarGetUbGlobal(trans),SCIPisInfinity(s,SCIPvarGetUbGlobal(trans)),a,b);
 return SCIP_OKAY;
}
static SCIP_RETCODE probe(const char* path){
 SCIP* s=NULL;SCIP_VAR* target=NULL;int cycle;double t;
 SCIP_CALL(SCIPcreate(&s));SCIP_CALL(SCIPincludeDefaultPlugins(s));
 SCIP_CALL(SCIPsetIntParam(s,"lp/threads",1));SCIP_CALL(SCIPsetIntParam(s,"parallel/maxnthreads",1));
 SCIP_CALL(SCIPsetLongintParam(s,"limits/nodes",1));SCIP_CALL(SCIPsetRealParam(s,"limits/time",30.0));
 SCIP_CALL(SCIPreadProb(s,path,NULL));t=now();
 if(!scan(s,&target)){printf("SCAN_REFUSE visits=%u rows=%u steps=%u\n",visits,rows,steps);SCIP_CALL(SCIPfree(&s));return SCIP_OKAY;}
 printf("SCAN_SYNTAX_ONLY vars=%d rows=%u visits=%u scalar_inputs=%u linearrefs=%u steps=%u table_bytes=%zu elapsed_s=%.9f\n",SCIPgetNOrigVars(s),rows,visits,scalars,linearrefs,steps,sizeof(table),now()-t);
 /* This is deliberately not a recognizer: reaching this line grants no cap authority. */
 SCIP_CALL(SCIPcaptureVar(s,target));
 printf("ORIGINAL ub=%a infinity=%d\n",SCIPvarGetUbOriginal(target),SCIPisInfinity(s,SCIPvarGetUbOriginal(target)));
 for(cycle=0;cycle<2;cycle++){
  SCIP_CALL(SCIPtransformProb(s));SCIP_CALL(readback(s,target,"transformed",cycle));
  SCIP_CALL(SCIPpresolve(s));SCIP_CALL(readback(s,target,"presolved",cycle));
  SCIP_CALL(SCIPfreeTransform(s));
  printf("RESET cycle=%d stage=%d original_ub=%a\n",cycle,SCIPgetStage(s),SCIPvarGetUbOriginal(target));
 }
 SCIP_CALL(SCIPreleaseVar(s,&target));SCIP_CALL(SCIPfree(&s));return SCIP_OKAY;
}
int main(int argc,char** argv){SCIP_RETCODE r;if(argc!=2)return 2;r=probe(argv[1]);if(r!=SCIP_OKAY){SCIPprintError(r);return 1;}return 0;}
