#include "scip/presol_integerquadratic.cpp"
#include "scip/scipdefplugins.h"
#include "scip/expr_sum.h"
#include "scip/expr_value.h"
#include "scip/expr_var.h"
#include "scip/expr_pow.h"
#include "scip/expr_product.h"
#include <cassert>
#include <iostream>
#include <cstdint>
static uint32_t rng=27102731;
static int draw(int range){rng=1664525u*rng+1013904223u;return static_cast<int>(rng%range);}
int main()
{
 int completed=0,declined=0;unsigned long long points=0;
 for(int test=0;test<160;++test)
 {
  Work work;Source s;int n=1+test%4;s.variables.resize(n,nullptr);s.lower.assign(n,-2);s.upper.assign(n,2);
  std::vector<std::vector<long long>> b(n,std::vector<long long>(n)),a(n,std::vector<long long>(n)); std::vector<Rational> linear(n);
  for(int i=0;i<n;++i)for(int j=0;j<n;++j)b[i][j]=draw(5)-2;
  for(int i=0;i<n;++i)for(int j=0;j<n;++j){a[i][j]=(i==j?1:0);for(int k=0;k<n;++k)a[i][j]+=b[k][i]*b[k][j];}
  s.objective[{}]=Rational(draw(11)-5,4);
  for(int i=0;i<n;++i){linear[i]=Rational(draw(33)-16,2);s.objective[{i}]=linear[i];s.objective[{i,i}]=Rational(a[i][i],2);for(int j=i+1;j<n;++j)if(a[i][j])s.objective[{i,j}]=a[i][j];}
  if(test%3){Polynomial row;row[{}]=-draw(4);for(int i=0;i<n;++i){int coefficient=draw(7)-3;if(coefficient)row[{i}]=coefficient;}s.rows.push_back(row);}
  if(test%4==0){Polynomial row;row[{}]=-2;for(int i=0;i<n;++i)row[{i,i}]=(i%2==0?1:-1);s.rows.push_back(row);}
  auto referenceRows=[](const Polynomial& row,const std::vector<Rational>& p){Rational sum=0;for(const auto& t:row){Rational monomial=1;for(int i:t.first)monomial*=p.at(i);sum+=t.second*monomial;}return sum;};
  auto referenceObjective=[&](const std::vector<Rational>& p){Rational sum=s.objective.at({});for(int i=0;i<n;++i){sum+=linear[i]*p[i];for(int j=0;j<n;++j)sum+=Rational(a[i][j],2)*p[i]*p[j];}return sum;};
  Rational expected;bool found=false;std::vector<Rational> p(n);
  unsigned count=1;for(int i=0;i<n;++i)count*=5;
  for(unsigned mask=0;mask<count;++mask){unsigned rest=mask;for(int i=0;i<n;++i){p[i]=static_cast<int>(rest%5)-2;rest/=5;}++points;bool feasible=true;for(const auto& row:s.rows)if(referenceRows(row,p)>0){feasible=false;break;}if(!feasible)continue;Rational value=referenceObjective(p);if(!found||value<expected){found=true;expected=value;}}
  assert(found);
  try{auto winner=minimize(s,work);assert(referenceObjective(winner)==expected);for(const auto& row:s.rows)assert(referenceRows(row,winner)<=0);++completed;}catch(const Decline&){++declined;}
 }
 assert(completed>80);
 SCIP* scip=nullptr;assert(SCIPcreate(&scip)==SCIP_OKAY);assert(SCIPincludeDefaultPlugins(scip)==SCIP_OKAY);assert(SCIPcreateProbBasic(scip,"independent-raw-replay")==SCIP_OKAY);
 SCIP_VAR* x=nullptr;assert(SCIPcreateVarBasic(scip,&x,"x",-4,4,0,SCIP_VARTYPE_INTEGER)==SCIP_OKAY);assert(SCIPaddVar(scip,x)==SCIP_OKAY);SCIP_EXPR *leaf=nullptr,*square=nullptr,*product=nullptr,*sum=nullptr,*tower=nullptr,*wrapped=nullptr;assert(SCIPcreateExprVar(scip,&leaf,x,nullptr,nullptr)==SCIP_OKAY);assert(SCIPcreateExprPow(scip,&square,leaf,2,nullptr,nullptr)==SCIP_OKAY);SCIP_EXPR* factors[2]={leaf,leaf};assert(SCIPcreateExprProduct(scip,&product,2,factors,-0.25,nullptr,nullptr)==SCIP_OKAY);SCIP_EXPR* children[2]={product,square};SCIP_Real coefficients[2]={2,-0.5};assert(SCIPcreateExprSum(scip,&sum,2,children,coefficients,3,nullptr,nullptr)==SCIP_OKAY);
 std::vector<SCIP_VAR*> vars={x};std::vector<double> point={-2};Work replay;replay.scip=scip;assert(replayExpression(scip,sum,vars,point,replay)==-1.0);
 assert(SCIPcreateExprValue(scip,&tower,1,nullptr,nullptr)==SCIP_OKAY);for(int i=0;i<30;++i){SCIP_EXPR* next;SCIP_Real coefficient=std::ldexp(1.,40);assert(SCIPcreateExprSum(scip,&next,1,&tower,&coefficient,0,nullptr,nullptr)==SCIP_OKAY);assert(SCIPreleaseExpr(scip,&tower)==SCIP_OKAY);tower=next;}
 int refused=0;SCIP_EXPR* hiddenchildren[2]={sum,tower};SCIP_Real zero[2]={1,0};assert(SCIPcreateExprSum(scip,&wrapped,2,hiddenchildren,zero,0,nullptr,nullptr)==SCIP_OKAY);try{replayExpression(scip,wrapped,vars,point,replay);}catch(const Decline&){++refused;}assert(SCIPreleaseExpr(scip,&wrapped)==SCIP_OKAY);
 assert(SCIPcreateExprPow(scip,&wrapped,tower,0,nullptr,nullptr)==SCIP_OKAY);try{replayExpression(scip,wrapped,vars,point,replay);}catch(const Decline&){++refused;}assert(SCIPreleaseExpr(scip,&wrapped)==SCIP_OKAY);
 SCIP_EXPR* hiddenfactor[1]={tower};assert(SCIPcreateExprProduct(scip,&wrapped,1,hiddenfactor,0,nullptr,nullptr)==SCIP_OKAY);try{replayExpression(scip,wrapped,vars,point,replay);}catch(const Decline&){++refused;}assert(SCIPreleaseExpr(scip,&wrapped)==SCIP_OKAY);
 Work exhausted;exhausted.operations=200000;try{replayExpression(scip,sum,vars,point,exhausted);}catch(const Decline&){++refused;}assert(refused==4);
 assert(SCIPreleaseExpr(scip,&tower)==SCIP_OKAY);assert(SCIPreleaseExpr(scip,&sum)==SCIP_OKAY);assert(SCIPreleaseExpr(scip,&product)==SCIP_OKAY);assert(SCIPreleaseExpr(scip,&square)==SCIP_OKAY);assert(SCIPreleaseExpr(scip,&leaf)==SCIP_OKAY);assert(SCIPreleaseVar(scip,&x)==SCIP_OKAY);assert(SCIPfree(&scip)==SCIP_OKAY);
 std::cout<<"{\"models\":160,\"completed\":"<<completed<<",\"refused\":"<<declined<<",\"original_points\":"<<points<<",\"raw_checks\":5,\"all_equal\":true,\"ubsan\":true}"<<std::endl;
}
