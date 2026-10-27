#include "/home/sgusev/worktrees/minlp-scip-integer-quadratic/src/scip/presol_integerquadratic.cpp"
#include "scip/scipdefplugins.h"
#include "scip/expr_sum.h"
#include "scip/expr_value.h"
#include "scip/expr_product.h"
#include "scip/expr_pow.h"
#include <cassert>
#include <limits>
#include <iostream>
int main()
{
 for(double bad:{SCIP_INVALID,-SCIP_INVALID,std::numeric_limits<double>::infinity(),std::numeric_limits<double>::quiet_NaN()}) {
  bool refused=false;try{finiteReplay(bad);}catch(const Decline&){refused=true;}assert(refused);
 }
 assert(finiteReplay(std::nextafter(SCIP_INVALID,0))<SCIP_INVALID);
 SCIP* scip=nullptr;assert(SCIPcreate(&scip)==SCIP_OKAY);assert(SCIPincludeDefaultPlugins(scip)==SCIP_OKAY);assert(SCIPcreateProbBasic(scip,"independent-replay")==SCIP_OKAY);
 std::vector<SCIP_VAR*> variables;std::vector<double> point;
 auto rejected=[&](SCIP_EXPR* expr){Work w;w.scip=scip;bool refused=false;try{replayExpression(scip,expr,variables,point,w);}catch(const Decline&){refused=true;}assert(refused);};
 auto chain=[&](int exponent,int depth){SCIP_EXPR* expr;assert(SCIPcreateExprValue(scip,&expr,1,nullptr,nullptr)==SCIP_OKAY);double factor=std::ldexp(1.,exponent);for(int i=0;i<depth;++i){SCIP_EXPR* next;assert(SCIPcreateExprSum(scip,&next,1,&expr,&factor,0,nullptr,nullptr)==SCIP_OKAY);SCIPreleaseExpr(scip,&expr);expr=next;}return expr;};
 SCIP_EXPR* finite=chain(10,30);Work w;w.scip=scip;assert(replayExpression(scip,finite,variables,point,w)==std::ldexp(1.,300));SCIPreleaseExpr(scip,&finite);
 SCIP_EXPR* huge=chain(40,30);rejected(huge);
 SCIP_EXPR* wrapped;double zero=0;
 assert(SCIPcreateExprSum(scip,&wrapped,1,&huge,&zero,0,nullptr,nullptr)==SCIP_OKAY);rejected(wrapped);SCIPreleaseExpr(scip,&wrapped);
 assert(SCIPcreateExprProduct(scip,&wrapped,1,&huge,0,nullptr,nullptr)==SCIP_OKAY);rejected(wrapped);SCIPreleaseExpr(scip,&wrapped);
 assert(SCIPcreateExprPow(scip,&wrapped,huge,0,nullptr,nullptr)==SCIP_OKAY);rejected(wrapped);SCIPreleaseExpr(scip,&wrapped);SCIPreleaseExpr(scip,&huge);
 SCIP_EXPR* deep=chain(0,65);rejected(deep);SCIPreleaseExpr(scip,&deep);
 SCIP_EXPR* small=chain(0,1);Work spent;spent.operations=199999;bool refused=false;try{replayExpression(scip,small,variables,point,spent);}catch(const Decline&){refused=true;}assert(refused);SCIPreleaseExpr(scip,&small);
 assert(SCIPfree(&scip)==SCIP_OKAY);
 std::cout<<"raw replay checks pass: sentinel/nonfinite boundary,finite2^300,overflow2^1200,erasedSUM/PROD/power0,depth65,shared work exhaustion\n";
}
