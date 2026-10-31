#include "/home/sgusev/worktrees/minlp-scip-low-energy-network/src/scip/presol_finiteenergycover.cpp"
#include "scip/scipdefplugins.h"
#include "scip/pub_presol.h"
#include <fstream>
#include <iostream>

struct CensusData { std::string state="not-called"; std::string route; };
static SCIP_DECL_PRESOLEXEC(census)
{
   auto* data=reinterpret_cast<CensusData*>(SCIPpresolGetData(presol));
   data->state="declined";
   try
   {
      Model model(scip);
      // Cohort selection is structural. Keep the production operation cap,
      // while avoiding classification by the host's 50 ms scheduling noise.
      model.budget.deadline=std::chrono::steady_clock::time_point::max();
      capture(model);
      auto options=resources(model);
      Answer answer=singleton(model,options);
      if(!answer.complete)
      {
         Graph graph;
         bool hasgraph=network(model,graph);
         if(hasgraph)
         {
            answer=integerRectangles(model,graph,options);
            if(!answer.complete)answer=binaryChords(model,graph);
         }
         if(!answer.complete)answer=midpointCover(model,options,hasgraph?&graph:nullptr);
      }
      if(answer.complete&&answer.haspoint)
      {
         (void)answer.value.exactDouble();
         std::vector<double> values;
         for(Fraction value:answer.point)values.push_back(value.exactDouble());
         SCIP_SOL* solution=nullptr;
         if(SCIPcreateSol(scip,&solution,nullptr)!=SCIP_OKAY)throw Decline();
         bool valid=true;
         for(std::size_t i=0;i<values.size();++i)
            if(SCIPsetSolVal(scip,solution,model.current[i],values[i])!=SCIP_OKAY)valid=false;
         SCIP_Bool feasible=FALSE;
         if(valid&&SCIPcheckSol(scip,solution,FALSE,TRUE,TRUE,TRUE,TRUE,&feasible)==SCIP_OKAY&&feasible
            &&(SCIPgetBestSol(scip)==nullptr||!SCIPisLT(scip,SCIPgetSolTransObj(scip,SCIPgetBestSol(scip)),SCIPgetSolTransObj(scip,solution))))
         {data->state="admitted";data->route=answer.route;}
         SCIPfreeSol(scip,&solution);
      }
   }
   catch(const Decline&){}
   *result=SCIP_DIDNOTFIND;
   return SCIPinterruptSolve(scip);
}
int main(int argc,char**argv)
{
   if(argc!=3)return 2;
   std::ifstream input(argv[1]);std::ofstream output(argv[2]);std::string path;
   while(std::getline(input,path))
   {
      SCIP* scip=nullptr;CensusData data;SCIP_PRESOL* presol=nullptr;
      if(SCIPcreate(&scip)!=SCIP_OKAY)return 3;
      SCIPsetMessagehdlrQuiet(scip,TRUE);
      SCIP_RETCODE code=SCIPincludeDefaultPlugins(scip);
      if(code==SCIP_OKAY)code=SCIPincludePresolBasic(scip,&presol,"finite-cover-census","read-only structural census",12000001,1,SCIP_PRESOLTIMING_FAST,census,reinterpret_cast<SCIP_PRESOLDATA*>(&data));
      if(code==SCIP_OKAY)code=SCIPsetLongintParam(scip,"limits/nodes",-1);
      if(code==SCIP_OKAY)code=SCIPsetRealParam(scip,"limits/time",600);
      if(code==SCIP_OKAY)code=SCIPsetIntParam(scip,"lp/threads",1);
      if(code==SCIP_OKAY)code=SCIPsetIntParam(scip,"parallel/maxnthreads",1);
      if(code==SCIP_OKAY)code=SCIPreadProb(scip,path.c_str(),nullptr);
      if(code==SCIP_OKAY)code=SCIPpresolve(scip);
      auto slash=path.find_last_of('/');auto name=path.substr(slash==std::string::npos?0:slash+1);name=name.substr(0,name.size()-3);
      output<<name<<'\t'<<data.state<<'\t'<<data.route<<'\t'<<int(code)<<'\n';output.flush();
      if(SCIPfree(&scip)!=SCIP_OKAY)return 4;
   }
}
