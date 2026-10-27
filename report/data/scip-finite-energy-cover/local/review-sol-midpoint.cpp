#include "scip/presol_finiteenergycover.cpp"
#include "scip/scipdefplugins.h"
#include <iostream>
#include <random>
void okay(SCIP_RETCODE code) { if(code!=SCIP_OKAY) std::abort(); }
struct Fixture
{
 SCIP* scip=NULL; std::vector<SCIP_VAR*> vars; Model model;
 Fixture(int n):model(NULL)
 {
  okay(SCIPcreate(&scip));okay(SCIPincludeDefaultPlugins(scip));okay(SCIPcreateProbBasic(scip,"oracle"));model.scip=scip;
  model.budget.deadline=std::chrono::steady_clock::now()+std::chrono::seconds(10);
  for(int i=0;i<n;++i){SCIP_VAR*var=NULL;okay(SCIPcreateVarBasic(scip,&var,("x"+std::to_string(i)).c_str(),-3,3,0,SCIP_VARTYPE_INTEGER));okay(SCIPaddVar(scip,var));vars.push_back(var);model.active.push_back(i);}
  model.original=vars;model.current=vars;model.fixed.assign(n,false);model.point.resize(n);
 }
 ~Fixture(){for(auto&v:vars)okay(SCIPreleaseVar(scip,&v));okay(SCIPfree(&scip));}
 void row(Polynomial p){Row r;r.polynomial=std::move(p);r.haslower=false;r.hasupper=true;r.upper=Fraction();model.rows.push_back(std::move(r));}
};
int main()
{
 std::mt19937 random(983491);int checked=0;long points=0;
 for(int sample=0;sample<200;++sample)
 {
  int n=1+random()%4;Fixture fixture(n);auto&model=fixture.model;
  Polynomial q[2];Fraction budget(random()%4,4);
  for(int side=0;side<2;++side)insert(q[side],Term(-1,-1),-budget);
  for(int i=0;i<n;++i)
  {
   int a=1+random()%5,c=int(random()%3)-1;
   for(int side=0;side<2;++side)
   {
    int slope=(side?1:-1)*4*a;
    insert(q[side],Term(i,i),Fraction(a));
    insert(q[side],Term(-1,i),Fraction(-2*a*c+slope));
    insert(q[side],Term(-1,-1),Fraction(a*c*c-slope*c));
   }
   insert(model.objective,Term(-1,i),Fraction(int(random()%11)-5));
  }
  fixture.row(q[0]);fixture.row(q[1]);auto candidates=resources(model);
  Answer answer=midpointCover(model,candidates,NULL);
  if(!answer.complete||!answer.haspoint)return 1;
  bool found=false;Fraction best;std::vector<Fraction> point(n);
  int total=1;for(int i=0;i<n;++i)total*=7;
  for(int mask=0;mask<total;++mask)
  {
   int rest=mask;for(int i=0;i<n;++i){point[i]=Fraction(rest%7-3);rest/=7;}
   bool feasible=true;
   for(const auto&p:q){Fraction value;for(const auto&t:p){Fraction z=t.second;if(t.first.first>=0)z=z*point[t.first.first];if(t.first.second>=0)z=z*point[t.first.second];value=value+z;}if(value.n>0)feasible=false;}
   if(feasible){Fraction objective;for(const auto&t:model.objective)objective=objective+t.second*point[t.first.second];if(!found||objective<best){best=objective;found=true;}}
   ++points;
  }
  if(!found||answer.value!=best)return 2;
  ++checked;
 }
 for(int target:{32,33})
 {
  Fixture fixture(1);std::vector<Polynomial> candidates;
  for(int i=0;i<9;++i)
  {
   Polynomial p;insert(p,Term(0,0),Fraction(1));
   int slope=10+10*i;if(i==(target==32?7:8))slope=-60;
   insert(p,Term(-1,0),Fraction(slope));fixture.row(p);candidates.push_back(p);
  }
  Answer answer=midpointCover(fixture.model,candidates,NULL);
  if(target==32&&!(answer.complete&&answer.haspoint))return 3;
  if(target==33&&answer.complete)return 4;
 }
 std::cout<<checked<<" complete original two-row models / "<<points<<" integer points matched; pair32 admitted and pair33 skipped\n";
}
