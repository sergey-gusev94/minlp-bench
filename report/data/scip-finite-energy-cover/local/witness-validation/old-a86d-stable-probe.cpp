#include "/home/sgusev/work/minlp-campaign/finite-energy-cover/scip/witness-validation/old-a86d-producer.cpp"
#include "scip/scipdefplugins.h"
#include "scip/expr_value.h"
#include "scip/expr_sum.h"
#include <iostream>
static SCIP_VAR* originalx;
static SCIP_CONS* originalrow;
static SCIP_EXPR* originalchain;
static void okay(SCIP_RETCODE c){if(c!=SCIP_OKAY)std::abort();}
static SCIP_DECL_PRESOLEXEC(rawCoverProbe)
{
 *result=SCIP_DIDNOTRUN;if(nrounds!=0)return SCIP_OKAY;
 SCIP_SOL* sol=NULL;SCIP_CONS* live=NULL;SCIP_EXPR* zero=NULL;
 okay(SCIPcreateSol(scip,&sol,NULL));okay(SCIPsetSolVal(scip,sol,originalx,1));
 okay(SCIPgetTransformedCons(scip,originalrow,&live));
 okay(SCIPevalExpr(scip,SCIPgetExprNonlinear(originalrow),sol,0));
 std::cout<<"ORIGINAL rawinvalid="<<(SCIPexprGetEvalValue(SCIPgetExprNonlinear(originalrow))==SCIP_INVALID)<<"\n";
 okay(SCIPevalExpr(scip,SCIPgetExprNonlinear(live),sol,0));
 std::cout<<"LIVE before rawinvalid="<<(SCIPexprGetEvalValue(SCIPgetExprNonlinear(live))==SCIP_INVALID)<<"\n";
 /* Equivalent exact-polynomial presolve: remove the identically zero summand.
  * The retained original source stays unchanged. No model restriction changes. */
 SCIP_EXPR* base=SCIPexprGetChildren(SCIPgetExprNonlinear(live))[1];
 for(int depth=0;depth<30;++depth)base=SCIPexprGetChildren(base)[0];
 SCIPmultiplyByConstantExprSum(base,0.0);
 SCIP_Bool origok=FALSE,liveok=FALSE;
 okay(SCIPcheckSolOrig(scip,sol,&origok,FALSE,TRUE));
 okay(SCIPcheckSol(scip,sol,FALSE,TRUE,TRUE,TRUE,TRUE,&liveok));
 okay(SCIPfreeSol(scip,&sol));
 try{Model model(scip);capture(model);auto rows=resources(model);auto answer=singleton(model,rows);
 std::cout<<"CANONICAL accepted=1 complete="<<answer.complete<<" point="<<answer.haspoint<<" originalcheck="<<origok<<" livecheck="<<liveok<<"\n";}
 catch(const Decline&){std::cout<<"CANONICAL accepted=0 originalcheck="<<origok<<" livecheck="<<liveok<<"\n";}
 int fixes=0,other=0;SCIP_RESULT outcome;
 okay(presolExecFiniteenergycover(scip,SCIPfindPresol(scip,"finiteenergycover"),0,SCIP_PRESOLTIMING_FAST,
 0,0,0,0,0,0,0,0,0,0,&fixes,&other,&other,&other,&other,&other,&other,&other,&other,&other,&outcome));
 *nfixedvars+=fixes;*result=outcome;
 std::cout<<"PUBLIC actualcallback result="<<outcome<<" fixes="<<fixes<<"\n";
 return SCIP_OKAY;
}
int main(int argc,char**argv){SCIP*scip=NULL;okay(SCIPcreate(&scip));okay(SCIPincludeDefaultPlugins(scip));okay(SCIPcreateProbBasic(scip,"raw-cover"));
 okay(SCIPsetIntParam(scip,"display/verblevel",0));okay(SCIPsetIntParam(scip,"lp/threads",1));okay(SCIPsetIntParam(scip,"parallel/maxnthreads",1));
 okay(SCIPsetHeuristics(scip,SCIP_PARAMSETTING_OFF,TRUE));okay(SCIPsetBoolParam(scip,"presolving/finiteenergycover/enabled",argc<2 || std::string(argv[1])!="off"));
 okay(SCIPcreateVarBasic(scip,&originalx,"x",-2,2,-1,SCIP_VARTYPE_INTEGER));okay(SCIPaddVar(scip,originalx));SCIP_Bool success;
 okay(SCIPparseCons(scip,&originalrow,"[nonlinear] <energy>: <x>^2 -2<x> <= -1;",TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,FALSE,FALSE,FALSE,&success));if(!success)return 3;
 okay(SCIPaddCons(scip,originalrow));
 SCIP_EXPR* constants[4];double values[]={576460752303423488.0,1,-576460752303423488.0,-1};double ones[]={1,1,1,1};
 for(int i=0;i<4;++i)okay(SCIPcreateExprValue(scip,&constants[i],values[i],NULL,NULL));
 okay(SCIPcreateExprSum(scip,&originalchain,4,constants,ones,0,NULL,NULL));for(auto&v:constants)okay(SCIPreleaseExpr(scip,&v));
 double factor=1099511627776.0;for(int i=0;i<30;++i){SCIP_EXPR*next=NULL;okay(SCIPcreateExprSum(scip,&next,1,&originalchain,&factor,0,NULL,NULL));okay(SCIPreleaseExpr(scip,&originalchain));originalchain=next;}
 SCIP_EXPR* kids[]={SCIPgetExprNonlinear(originalrow),originalchain};double coeffs[]={1,0};SCIP_EXPR*wrapped=NULL;
 okay(SCIPcreateExprSum(scip,&wrapped,2,kids,coeffs,0,NULL,NULL));okay(SCIPchgExprNonlinear(scip,originalrow,wrapped));okay(SCIPreleaseExpr(scip,&wrapped));
 SCIP_PRESOL*observer=NULL;okay(SCIPincludePresolBasic(scip,&observer,"raw-cover-observer","equivalent zero removal and actual producer",200000000,1,SCIP_PRESOLTIMING_FAST,rawCoverProbe,NULL));
 okay(SCIPsolve(scip));std::cout<<"FULLSOLVE status="<<SCIPgetStatus(scip)<<" primal="<<SCIPgetPrimalbound(scip)<<" dual="<<SCIPgetDualbound(scip)<<"\n";
 okay(SCIPreleaseExpr(scip,&originalchain));okay(SCIPreleaseCons(scip,&originalrow));okay(SCIPreleaseVar(scip,&originalx));okay(SCIPfree(&scip));}
