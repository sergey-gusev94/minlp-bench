#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include <stdio.h>
#include <math.h>
#define CALL(x) do { SCIP_RETCODE code=(x); if(code!=SCIP_OKAY) { fprintf(stderr,"SCIP error %d at line %d\n",code,__LINE__); return 1; } } while(0)
typedef struct { const char* name; int xlo,xhi,ylo,yhi,ex,ey; double a,b,c; int maximum; double expected; } Case;
static Case cases[]={
{"zero_and_tie",-3,3,-2,2,1,1,1,-1,0,0,0},
{"negative_right_convex",-3,1,-2,2,1,1,1,3,-2,0,-4},
{"concave_signed",-3,2,-2,2,1,1,-2,1,3,0,-75},
{"linear_signed",-3,2,-2,2,1,1,0,-3,7,0,-11},
{"negative_laurent",-3,-1,-2,2,-1,1,2,3,1,0,-0.1111111111111111},
{"reciprocal_right",-3,1,-3,-1,1,-1,2,-1,0,0,-0.1111111111111111},
{"max_signed",-3,3,1,3,1,1,3,-2,1,1,262},
{"dyadic_coefficients",-2,2,1,4,1,-1,0.5,-1.5,0.25,0,-0.75}
};
int main(void) {
 for(size_t k=0;k<sizeof(cases)/sizeof(cases[0]);++k) {
  SCIP* scip=NULL; SCIP_VAR *x=NULL,*y=NULL,*e=NULL; SCIP_CONS* row=NULL; SCIP_Bool parsed=FALSE; char text[4096]; Case* c=&cases[k];
  CALL(SCIPcreate(&scip)); CALL(SCIPincludeDefaultPlugins(scip)); CALL(SCIPcreateProbBasic(scip,c->name));
  CALL(SCIPsetPresolving(scip,SCIP_PARAMSETTING_OFF,TRUE)); CALL(SCIPsetHeuristics(scip,SCIP_PARAMSETTING_OFF,TRUE));
  CALL(SCIPsetIntParam(scip,"presolving/maxrounds",1)); CALL(SCIPsetIntParam(scip,"presolving/finitefibers/maxrounds",1));
  CALL(SCIPsetBoolParam(scip,"presolving/finitefibers/enabled",TRUE)); CALL(SCIPsetIntParam(scip,"misc/usesymmetry",0));
  CALL(SCIPsetIntParam(scip,"lp/threads",1)); CALL(SCIPsetIntParam(scip,"parallel/maxnthreads",1)); CALL(SCIPsetRealParam(scip,"limits/time",300));
  CALL(SCIPsetObjsense(scip,c->maximum?SCIP_OBJSENSE_MAXIMIZE:SCIP_OBJSENSE_MINIMIZE));
  CALL(SCIPcreateVarBasic(scip,&x,"x",c->xlo,c->xhi,0,SCIP_VARTYPE_INTEGER)); CALL(SCIPaddVar(scip,x));
  CALL(SCIPcreateVarBasic(scip,&y,"y",c->ylo,c->yhi,0,SCIP_VARTYPE_INTEGER)); CALL(SCIPaddVar(scip,y));
  CALL(SCIPcreateVarBasic(scip,&e,"e",-SCIPinfinity(scip),SCIPinfinity(scip),1,SCIP_VARTYPE_CONTINUOUS)); CALL(SCIPaddVar(scip,e));
  snprintf(text,sizeof(text),"[nonlinear] <objective>: (%.17g)*((<x>^(%d))*(<y>^(%d)))^2+(%.17g)*((<x>^(%d))*(<y>^(%d)))+(%.17g)-<e> %s 0;",c->a,c->ex,c->ey,c->b,c->ex,c->ey,c->c,c->maximum?">=":"<=");
  CALL(SCIPparseCons(scip,&row,text,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,FALSE,FALSE,FALSE,&parsed)); if(!parsed) return 2;
  CALL(SCIPaddCons(scip,row)); CALL(SCIPreleaseCons(scip,&row)); CALL(SCIPsolve(scip));
  SCIP_PRESOL* presol=SCIPfindPresol(scip,"finitefibers");
  int fixed=SCIPpresolGetNFixedVars(presol); double actual=SCIPgetPrimalbound(scip);
  printf("MATH_PANEL name=%s expected=%.17g actual=%.17g status=%d fixed=%d calls=%d\n",c->name,c->expected,actual,SCIPgetStatus(scip),fixed,SCIPpresolGetNCalls(presol));
  if(SCIPgetStatus(scip)!=SCIP_STATUS_OPTIMAL || fixed!=2 || fabs(actual-c->expected)>1e-6*fmax(1,fabs(c->expected))) return 3;
  CALL(SCIPreleaseVar(scip,&x)); CALL(SCIPreleaseVar(scip,&y)); CALL(SCIPreleaseVar(scip,&e)); CALL(SCIPfree(&scip));
  if(BMSgetMemoryUsed()!=0) return 4;
 }
 return 0;
}
