#include "scip/presol_reflectionrescue.cpp"
#include "scip/scipdefplugins.h"
#include "scip/scipgithash.h"
#include <fstream>
#include <iostream>
#include <string>
int main(){if(std::string(SCIPgetGitHash()).substr(0,10)!="881467871d")return 3;std::ifstream in("/home/sgusev/work/minlp-campaign/reflection-rescue/scip/census-inputs.txt");std::string name;while(std::getline(in,name)){SCIP*s=nullptr;SCIPcreate(&s);SCIPincludeDefaultPlugins(s);SCIPsetIntParam(s,"display/verblevel",0);std::string file="/home/sgusev/minlp-bench-data/minlplib/nl/"+name+".nl";SCIP_RETCODE rc=SCIPreadProb(s,file.c_str(),nullptr);if(rc!=SCIP_OKAY){std::cout<<"CENSUS "<<name<<"|reader error|0\n";SCIPfree(&s);continue;}SCIPtransformProb(s);try{std::function<bool()> stop=[](){return false;};Source source=capture(s,stop);unsigned reach=1;for(const auto&t:source.polynomial)if(t.first)reach=std::max(reach,unsigned(lastbit(t.first)-firstbit(t.first)+1));if(reach<=16)throw Refusal("ordinary small-window source");Limits limit;limit.dpwork=0;try{minimize(source.polynomial,int(source.original.size()),stop,limit);throw Refusal("unexpected dense return");}catch(const Refusal&e){if(std::string(e.what())=="reflection DP work forecast")std::cout<<"CENSUS "<<name<<"|source admitted before dense work|1\n";else throw;}}catch(const Refusal&e){std::cout<<"CENSUS "<<name<<"|"<<e.what()<<"|0\n";}SCIPfree(&s);}return 0;}
