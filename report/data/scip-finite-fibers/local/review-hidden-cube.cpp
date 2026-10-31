#include "/home/sgusev/work/minlp-campaign/finite-fibers/scip/review-source-576e.cpp"
#include <iostream>
int main()
{
 SCIP* s=nullptr;SCIPcreate(&s);SCIPincludeDefaultPlugins(s);SCIPcreateProbBasic(s,"review-hidden");SCIPsetIntParam(s,"display/verblevel",0);
 SCIP_VAR* xs[3];const char* names[]={"x","y","w"};
 for(int i=0;i<3;++i){SCIPcreateVarBasic(s,&xs[i],names[i],i==2?-SCIPinfinity(s):0,i==2?SCIPinfinity(s):1,i==2?1:0,i==2?SCIP_VARTYPE_CONTINUOUS:SCIP_VARTYPE_BINARY);SCIPaddVar(s,xs[i]);}
 SCIP_CONS* row;SCIP_Bool success;SCIPparseCons(s,&row,"[nonlinear] <obj>: -6*<x>-6*<y>+<x>*<y>-<w> <= 0;",TRUE,TRUE,TRUE,TRUE,TRUE,FALSE,FALSE,FALSE,FALSE,FALSE,&success);if(!success)return 2;SCIPaddCons(s,row);SCIPreleaseCons(s,&row);
 SCIPtransformProb(s);SCIP_VAR* tx[2];SCIPgetTransformedVar(s,xs[0],&tx[0]);SCIPgetTransformedVar(s,xs[1],&tx[1]);SCIP_Bool infeasible;SCIPaddClique(s,tx,nullptr,2,FALSE,&infeasible,nullptr);
 try{Budget budget(s);Model m=capture(s,budget);Answer answer=quadraticFiber(m,budget);checkLive(s,m,answer,budget);std::cout<<"accepted hidden-clique witness x="<<answer.point[m.indices[xs[0]]]<<" y="<<answer.point[m.indices[xs[1]]]<<" clique_count="<<SCIPgetNCliques(s)<<std::endl;}
 catch(const Refusal&){std::cout<<"declined"<<std::endl;}
 for(auto& v:xs)SCIPreleaseVar(s,&v);SCIPfree(&s);
}
