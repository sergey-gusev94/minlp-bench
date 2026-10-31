/* JC02 release source-admission observer. No row, bound or model edits. */
#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/cons_nonlinear.h"
#include "scip/expr.h"
#include "scip/expr_var.h"
#include "scip/expr_pow.h"
#include "scip/expr_product.h"
#include <stdio.h>
#include <string.h>
static int visits;
static void outputvar(SCIP* scip, SCIP_VAR* v, SCIP_Bool native)
{
   printf("VAR\t%d\t%s\t%d\t%a\t%a\t%a\n", SCIPvarGetIndex(v),SCIPvarGetName(v),
      (int)SCIPvarGetType(v),SCIPvarGetLbGlobal(v),SCIPvarGetUbGlobal(v),
      native ? SCIPgetSolVal(scip,NULL,v) : 0.0);
}
static SCIP_RETCODE inspect(SCIP* scip, SCIP_Bool native)
{
   SCIP_CONSHDLR* ch=SCIPfindConshdlr(scip,"nonlinear");
   SCIP_CONS** conss=native?SCIPconshdlrGetConss(ch):SCIPgetOrigConss(scip);
   int n=native?SCIPconshdlrGetNConss(ch):SCIPgetNOrigConss(scip);
   SCIP_EXPRITER* it=NULL; int i;
   printf("POINT\t%d\t%lld\t%lld\t%d\t%d\t%d\n",visits,SCIPgetNNodes(scip),SCIPgetNLPIterations(scip),native?SCIPgetNCuts(scip):0,native?SCIPgetNSepaRounds(scip):0,native?(int)SCIPgetLPSolstat(scip):0);
   SCIP_CALL(SCIPcreateExpriter(scip,&it));
   SCIP_CALL(SCIPexpriterInit(it,NULL,SCIP_EXPRITER_DFS,FALSE));
   for(i=0;i<n;++i)
   {
      SCIP_EXPR* e;
      if(SCIPconsGetHdlr(conss[i])!=ch) continue;
      for(e=SCIPexpriterRestartDFS(it,SCIPgetExprNonlinear(conss[i]));!SCIPexpriterIsEnd(it);e=SCIPexpriterGetNext(it))
      {
         SCIP_EXPR** kids=SCIPexprGetChildren(e);
         SCIP_VAR *a=NULL,*b=NULL,*q=NULL;
         SCIP_Bool square=SCIPisExprPower(scip,e)&&SCIPgetExponentExprPow(e)==2.0;
         SCIP_Bool product=SCIPisExprProduct(scip,e)&&SCIPexprGetNChildren(e)==2&&(!native||SCIPgetCoefExprProduct(e)==1.0);
         if(!square&&!product) continue;
         /* Authenticate every input as a real variable expression. */
         if(!SCIPisExprVar(scip,kids[0])||(!square&&!SCIPisExprVar(scip,kids[1])))continue;
         if(native) {a=SCIPgetExprAuxVarNonlinear(kids[0]);b=square?a:SCIPgetExprAuxVarNonlinear(kids[1]);q=SCIPgetExprAuxVarNonlinear(e);}
         else {if(SCIPisExprVar(scip,kids[0])) a=SCIPgetVarExprVar(kids[0]);if(square)b=a;else if(SCIPisExprVar(scip,kids[1]))b=SCIPgetVarExprVar(kids[1]);}
         if(a==NULL||b==NULL)continue;
         outputvar(scip,a,native);if(a!=b)outputvar(scip,b,native);
         printf("%s\t%d\t%d\t%d\t%d\t%d\t%a\n",square?"SQUARE":"PRODUCT",SCIPvarGetIndex(a),SCIPvarGetIndex(b),q?SCIPvarGetIndex(q):-1,
            native?SCIPgetExprNLocksPosNonlinear(e):0,native?SCIPgetExprNLocksNegNonlinear(e):0,q&&native?SCIPgetSolVal(scip,NULL,q):0.0);
      }
   }
   SCIPfreeExpriter(&it); fflush(stdout); return SCIP_OKAY;
}
static SCIP_DECL_SEPAEXECLP(observe)
{
   *result=SCIP_DIDNOTFIND;
   if(SCIPgetDepth(scip)!=0||visits>=64)return SCIP_OKAY;
   ++visits;SCIP_CALL(inspect(scip,TRUE));return SCIP_OKAY;
}
static SCIP_RETCODE execute(const char* mode,const char* file)
{
   SCIP* scip=NULL; SCIP_SEPA* s=NULL;
   SCIP_CALL(SCIPcreate(&scip));SCIP_CALL(SCIPincludeDefaultPlugins(scip));SCIPsetMessagehdlrQuiet(scip,TRUE);
   SCIP_CALL(SCIPreadProb(scip,file,NULL));
   if(strcmp(mode,"native")==0)
   {
      SCIP_CALL(SCIPincludeSepaBasic(scip,&s,"jc02_delayed_observer","read-only admission observer",-1000000,0,1.0,FALSE,TRUE,observe,NULL,NULL));
      SCIP_CALL(SCIPsetIntParam(scip,"lp/threads",1));SCIP_CALL(SCIPsetIntParam(scip,"parallel/maxnthreads",1));
      SCIP_CALL(SCIPsetLongintParam(scip,"limits/nodes",1));SCIP_CALL(SCIPsetRealParam(scip,"limits/time",10.0));
      SCIP_CALL(SCIPsolve(scip));
   }
   else {SCIP_CALL(inspect(scip,FALSE));}
   printf("END\t%d\t%d\n",visits,(int)SCIPgetStatus(scip));SCIP_CALL(SCIPfree(&scip));return SCIP_OKAY;
}
int main(int argc,char** argv){if(argc!=3)return 2;return execute(argv[1],argv[2])==SCIP_OKAY?0:1;}
