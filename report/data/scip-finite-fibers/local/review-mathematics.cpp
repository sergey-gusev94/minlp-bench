#include "/home/sgusev/work/minlp-campaign/finite-fibers/scip/review-source-final.cpp"
#include <iostream>
#include <sstream>
#include <cassert>
SCIP* fresh()
{
 SCIP* s=nullptr;assert(SCIPcreate(&s)==SCIP_OKAY);assert(SCIPincludeDefaultPlugins(s)==SCIP_OKAY);assert(SCIPcreateProbBasic(s,"independent-fibers")==SCIP_OKAY);SCIPsetIntParam(s,"display/verblevel",0);return s;
}
void variable(SCIP* s,const char* name,double lo,double hi,double cost,SCIP_VARTYPE type)
{
 SCIP_VAR* v;assert(SCIPcreateVarBasic(s,&v,name,lo,hi,cost,type)==SCIP_OKAY);assert(SCIPaddVar(s,v)==SCIP_OKAY);SCIPreleaseVar(s,&v);
}
void row(SCIP* s,const std::string& text)
{
 SCIP_CONS* c;SCIP_Bool success;assert(SCIPparseCons(s,&c,text.c_str(),TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,FALSE,FALSE,FALSE,&success)==SCIP_OKAY);assert(success);SCIPaddCons(s,c);SCIPreleaseCons(s,&c);
}
Answer proof(SCIP* s)
{
 SCIPtransformProb(s);Budget budget(s);Model m=capture(s,budget);Answer result;
 try{result=productImage(m,budget);}catch(const Refusal&){try{result=quadraticFiber(m,budget);}catch(const Refusal&){result=fibers(m,budget);}}
 checkLive(s,m,result,budget);return result;
}
int main()
{
 unsigned state=902711;int count=0;
 auto random=[&](){state=state*1664525u+1013904223u;return int((state>>16)%11u)-5;};
 for(int trial=0;trial<80;++trial)
 {
  SCIP* s=fresh();bool maximize=trial%2;SCIPsetObjsense(s,maximize?SCIP_OBJSENSE_MAXIMIZE:SCIP_OBJSENSE_MINIMIZE);
  variable(s,"x",-3,-1,0,SCIP_VARTYPE_INTEGER);variable(s,"y",1,3,0,SCIP_VARTYPE_INTEGER);variable(s,"z",1,3,0,SCIP_VARTYPE_INTEGER);variable(s,"w",1,3,0,SCIP_VARTYPE_INTEGER);variable(s,"t",-SCIPinfinity(s),SCIPinfinity(s),1,SCIP_VARTYPE_CONTINUOUS);
  int a=random(),b=random(),c=random();std::ostringstream text;text<<"[nonlinear] <obj>: ("<<a<<")*(<x>*<y>*(<z>*<w>)^(-1))^2+("<<b<<")*<x>*<y>*(<z>*<w>)^(-1)+("<<c<<")-<t> "<<(maximize?">=":"<=")<<" 0;";row(s,text.str());
  bool have=false;Q best;
  for(int x=-3;x<=-1;++x)for(int y=1;y<=3;++y)for(int z=1;z<=3;++z)for(int w=1;w<=3;++w){Q image=Q(x*y)/Q(z*w),value=a*image*image+b*image+c;if(!have||(maximize?value>best:value<best)){have=true;best=value;}}
  Answer answer=proof(s);assert(answer.feasible);assert((maximize?-answer.value:answer.value)==best);SCIPfree(&s);++count;
 }
 for(int trial=0;trial<40;++trial)
 {
  SCIP* s=fresh();bool maximize=trial%2;SCIPsetObjsense(s,maximize?SCIP_OBJSENSE_MAXIMIZE:SCIP_OBJSENSE_MINIMIZE);
  variable(s,"x",1,4,0,SCIP_VARTYPE_INTEGER);variable(s,"y",1,4,0,SCIP_VARTYPE_INTEGER);variable(s,"z",-SCIPinfinity(s),SCIPinfinity(s),0,SCIP_VARTYPE_CONTINUOUS);variable(s,"w",0,SCIPinfinity(s),0,SCIP_VARTYPE_CONTINUOUS);variable(s,"t",-SCIPinfinity(s),SCIPinfinity(s),1,SCIP_VARTYPE_CONTINUOUS);
  int d=2+std::abs(random())%4,e=2+std::abs(random())%4,a=random(),b=random();std::ostringstream rz,rw,ro;rz<<"[nonlinear] <zdef>: "<<d<<"*<z>-<x>^2-<y> == 1;";rw<<"[nonlinear] <wdef>: "<<e<<"*<w>-<z>*<y> == "<<a<<";";ro<<"[nonlinear] <obj>: (<z>-1)^2+<w>^2+("<<b<<")*<x>-<t> "<<(maximize?">=":"<=")<<" 0;";row(s,rz.str());row(s,rw.str());row(s,ro.str());
  bool have=false;Q best;
  for(int x=1;x<=4;++x)for(int y=1;y<=4;++y){Q z=Q(x*x+y+1)/d,w=(z*y+a)/e;if(w<0)continue;Q value=(z-1)*(z-1)+w*w+b*x;if(!have||(maximize?value>best:value<best)){have=true;best=value;}}
  Answer answer=proof(s);assert(have&&answer.feasible);assert((maximize?-answer.value:answer.value)==best);SCIPfree(&s);++count;
 }
 for(int mode=0;mode<2;++mode)
 {
  SCIP* s=fresh();variable(s,"y",0,10,0,SCIP_VARTYPE_CONTINUOUS);variable(s,"z",0,3,0,SCIP_VARTYPE_INTEGER);variable(s,"w",0,10,0,SCIP_VARTYPE_INTEGER);variable(s,"t",-SCIPinfinity(s),SCIPinfinity(s),1,SCIP_VARTYPE_CONTINUOUS);
  row(s,mode?"[linear] <d1>: <y> +<z> == 3;":"[linear] <d1>: <y> -<z> == 0;");row(s,"[linear] <d2>: <y> -<w> == 0;");row(s,"[nonlinear] <obj>: (<y>-5)^2-<t> <= 0;");Answer answer=proof(s);assert(answer.feasible && answer.value==4);SCIPfree(&s);++count;
 }
 {
  SCIP* s=fresh();variable(s,"x",0,1,0,SCIP_VARTYPE_BINARY);variable(s,"y",0,1,0,SCIP_VARTYPE_BINARY);variable(s,"w",-SCIPinfinity(s),SCIPinfinity(s),1,SCIP_VARTYPE_CONTINUOUS);row(s,"[nonlinear] <obj>: -6*<x>-6*<y>+<x>*<y>-<w> <= 0;");SCIPtransformProb(s);SCIP_VAR* tx[2];SCIPgetTransformedVar(s,SCIPfindVar(s,"x"),&tx[0]);SCIPgetTransformedVar(s,SCIPfindVar(s,"y"),&tx[1]);SCIP_Bool infeasible;SCIPaddClique(s,tx,nullptr,2,FALSE,&infeasible,nullptr);assert(!infeasible);bool refused=false;try{proof(s);}catch(const Refusal&){refused=true;}assert(refused);SCIPfree(&s);
 }
 std::cout<<"Independent native signed Laurent/triangular/multiple-decoder cases passed: "<<count<<"; hidden-clique refused"<<std::endl;
}
