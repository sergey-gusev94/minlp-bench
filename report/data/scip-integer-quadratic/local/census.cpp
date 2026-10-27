// Structural census only; no optimization or performance outcomes are inspected.
#define SCIP_WITH_INTEGERQUADRATIC
#include "/home/sgusev/worktrees/minlp-scip-integer-quadratic/src/scip/presol_integerquadratic.cpp"
#include "scip/scipdefplugins.h"
#include <iostream>
int main(int argc,char** argv) {
 for(int t=1;t<argc;++t) {
  SCIP* scip=nullptr;
  if(SCIPcreate(&scip)!=SCIP_OKAY) return 1;
  SCIPincludeDefaultPlugins(scip);
  SCIPsetIntParam(scip,"display/verblevel",0);
  if(SCIPreadProb(scip,argv[t],nullptr)!=SCIP_OKAY) return 2;
  bool admitted=false;
  try {
   Work work; Source input=source(scip,work);
   size_t n=input.variables.size();
   std::vector<std::vector<Rational>> matrix(n,std::vector<Rational>(n));
   for(const auto& term:input.objective) if(term.first.size()==2) {
    int i=term.first[0],j=term.first[1];
    if(i==j)matrix[i][i]+=term.second;
    else {matrix[i][j]+=term.second/2;matrix[j][i]+=term.second/2;}
   }
   // Independent Schur-complement PD test, without LDL factors or search.
   for(size_t k=0;k<n;++k) {
    if(matrix[k][k]<=0)throw Decline();
    for(size_t i=k+1;i<n;++i)for(size_t j=k+1;j<n;++j)
      matrix[i][j]=work.checked(matrix[i][j]-matrix[i][k]*matrix[k][j]/matrix[k][k]);
   }
   admitted=true;
  }catch(const Decline&){}
  std::cout<<(admitted?"ADMITTED ":"REFUSED ")<<argv[t]<<"\n";
  SCIPfree(&scip);
 }
}
