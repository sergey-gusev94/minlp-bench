/* Independent public-API checks against original integer grids. */
#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/pub_presol.h"
#include <assert.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static SCIP* scip;
static int totalfixings = 0;
static void setup(int maximize)
{
   SCIP_CALL_ABORT(SCIPcreate(&scip));
   SCIP_CALL_ABORT(SCIPincludeDefaultPlugins(scip));
   SCIP_CALL_ABORT(SCIPcreateProbBasic(scip,"independent-finite-review"));
   SCIP_CALL_ABORT(SCIPsetIntParam(scip,"display/verblevel",0));
   SCIP_CALL_ABORT(SCIPsetBoolParam(scip,"presolving/finitefibers/enabled",TRUE));
   SCIP_CALL_ABORT(SCIPsetObjsense(scip,maximize?SCIP_OBJSENSE_MAXIMIZE:SCIP_OBJSENSE_MINIMIZE));
}
static void variable(const char* name,double lo,double hi,double obj,SCIP_VARTYPE type)
{
   SCIP_VAR* v;
   SCIP_CALL_ABORT(SCIPcreateVarBasic(scip,&v,name,lo,hi,obj,type));
   SCIP_CALL_ABORT(SCIPaddVar(scip,v));
   SCIP_CALL_ABORT(SCIPreleaseVar(scip,&v));
}
static void row(const char* text)
{
   SCIP_CONS* c; SCIP_Bool success;
   SCIP_CALL_ABORT(SCIPparseCons(scip,&c,text,TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,FALSE,FALSE,FALSE,&success));
   assert(success);
   SCIP_CALL_ABORT(SCIPaddCons(scip,c));
   SCIP_CALL_ABORT(SCIPreleaseCons(scip,&c));
}
static void finish(double expected)
{
   SCIP_CALL_ABORT(SCIPsolve(scip));
   assert(SCIPgetStatus(scip)==SCIP_STATUS_OPTIMAL);
   if(fabs(SCIPgetPrimalbound(scip)-expected)>1e-6){fprintf(stderr,"expected %.17g observed %.17g\n",expected,SCIPgetPrimalbound(scip));abort();}
   totalfixings += SCIPpresolGetNFixedVars(SCIPfindPresol(scip,"finitefibers"));
   SCIP_CALL_ABORT(SCIPfree(&scip));
}
int main(void)
{
   unsigned int seed=71953;
   int models=0;
   for(int k=0;k<120;++k)
   {
      int maximize=k%2;
      int a,b,c;
      seed=seed*1664525u+1013904223u;a=(int)((seed>>16)%9)-4;
      seed=seed*1664525u+1013904223u;b=(int)((seed>>16)%15)-7;
      seed=seed*1664525u+1013904223u;c=(int)((seed>>16)%11)-5;
      if(a==0&&b==0)a=1;
      int expected=maximize?-10000000:10000000;
      for(int x=-3;x<=4;++x)for(int y=-4;y<=2;++y)
      {
         int image=x*y;int v=a*image*image+b*image+c;
         if(maximize?v>expected:v<expected)expected=v;
      }
      setup(maximize);
      variable("x",-3,4,0,SCIP_VARTYPE_INTEGER);
      variable("y",-4,2,0,SCIP_VARTYPE_INTEGER);
      variable("t",-SCIPinfinity(scip),SCIPinfinity(scip),1,SCIP_VARTYPE_CONTINUOUS);
      char text[1024];
      snprintf(text,sizeof(text),"[nonlinear] <objective>: (%d)*(<x>*<y>)^2+(%d)*<x>*<y>+(%d)-<t> %s 0;",a,b,c,maximize?">=":"<=");
      row(text);finish(expected);++models;
   }
   setup(0);
   variable("y",0,10,0,SCIP_VARTYPE_CONTINUOUS);
   variable("z",0,3,0,SCIP_VARTYPE_INTEGER);
   variable("w",0,10,0,SCIP_VARTYPE_INTEGER);
   variable("t",-SCIPinfinity(scip),SCIPinfinity(scip),1,SCIP_VARTYPE_CONTINUOUS);
   row("[linear] <first>: <y>-<z> == 0;");
   row("[linear] <second>: <y>-<w> == 0;");
   row("[nonlinear] <objective>: (<y>-5)^2-<t> <= 0;");
   finish(4);++models;
   setup(0);
   variable("y",-10,10,0,SCIP_VARTYPE_CONTINUOUS);
   variable("z",0,5,0,SCIP_VARTYPE_INTEGER);
   variable("t",-SCIPinfinity(scip),SCIPinfinity(scip),1,SCIP_VARTYPE_CONTINUOUS);
   row("[linear] <reflection>: <y>+<z> == 4;");
   row("[nonlinear] <objective>: (<y>-2)^2-<t> <= 0;");
   finish(0);++models;
   assert(totalfixings>0);
   printf("Independent original-grid/decoder models: %d; feature fixings: %d\n",models,totalfixings);
   return 0;
}
