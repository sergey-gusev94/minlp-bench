// Structural source census: no optimizing, witness, or timing selection.
#include "/home/sgusev/worktrees/minlp-scip-binary-count-forest/src/scip/presol_binarycountforest.cpp"
#include "scip/scipdefplugins.h"
#include <iostream>
bool forest(const std::vector<std::vector<Rational>>& q) {
 std::vector<int> p(q.size());for(size_t i=0;i<p.size();++i)p[i]=i;
 auto root=[&](int i){while(p[i]!=i)i=p[i];return i;};
 for(size_t i=0;i<q.size();++i)for(size_t j=0;j<i;++j)if(q[i][j]!=0){int a=root(i),b=root(j);if(a==b)return false;p[a]=b;}return true;
}
int main(int argc,char**argv){
 for(int a=1;a<argc;++a){
 SCIP* scip=nullptr;SCIPcreate(&scip);SCIPincludeDefaultPlugins(scip);SCIPsetIntParam(scip,"display/verblevel",0);
 if(SCIPreadProb(scip,argv[a],nullptr)!=SCIP_OKAY)return 1;
 bool admitted=false;int count=0,n=0;
 try{Work w;Source s=source(scip,w);n=s.variables.size();
 std::vector<std::vector<Rational>> q(n,std::vector<Rational>(n,0));
 for(const auto& term:s.objective)if(term.first.size()==2&&term.first[0]!=term.first[1]){int i=term.first[0],j=term.first[1];q[i][j]+=term.second;q[j][i]+=term.second;}
 if(forest(q)){count=n;admitted=true;}else{
 std::vector<std::vector<int>>groups;
 for(int i=0;i<n;++i){bool found=false;for(auto&g:groups){int r=g[0];bool same=true;for(int k=0;k<n;++k)if(k!=i&&k!=r&&q[i][k]!=q[r][k]){same=false;break;}if(same){g.push_back(i);found=true;break;}}if(!found){if(groups.size()==8)throw Decline();groups.push_back({i});}}
 count=groups.size();std::vector<std::vector<Rational>> quotient(count,std::vector<Rational>(count,0));
 for(int g=0;g<count;++g)for(int h=0;h<g;++h){auto value=q[groups[g][0]][groups[h][0]];for(int i:groups[g])for(int j:groups[h])if(q[i][j]!=value)throw Decline();quotient[g][h]=quotient[h][g]=value;}
 admitted=forest(quotient);}
 }catch(const Decline&){}
 std::cout<<(admitted?"ADMITTED ":"REFUSED ")<<argv[a]<<" variables="<<n<<" groups="<<count<<"\n";SCIPfree(&scip);
 }
}
