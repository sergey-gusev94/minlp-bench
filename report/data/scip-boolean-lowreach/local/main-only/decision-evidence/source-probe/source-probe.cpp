#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/pub_presol.h"
#include "scip/pub_prop.h"
#include <algorithm>
#include <cstdio>
#include <cstring>
#define CALL(x) do { SCIP_RETCODE code = (x); if( code != SCIP_OKAY ) { std::fprintf(stderr,"SCIP error %d at %d\n",int(code),__LINE__); return 1; } } while(0)
static SCIP_DECL_PRESOLEXEC(before)
{
   int otherpresol = -1;
   int proppriority = -1;
   for( int i = 0; i < SCIPgetNPresols(scip); ++i )
   {
      SCIP_PRESOL* other = SCIPgetPresols(scip)[i];
      if( std::strcmp(SCIPpresolGetName(other), "booleanlowreach") != 0
         && std::strcmp(SCIPpresolGetName(other), "guard-before") != 0
         && std::strcmp(SCIPpresolGetName(other), "guard-after") != 0 )
         otherpresol = std::max(otherpresol, SCIPpresolGetPriority(other));
   }
   for( int i = 0; i < SCIPgetNProps(scip); ++i )
      proppriority = std::max(proppriority, SCIPpropGetPresolPriority(SCIPgetProps(scip)[i]));
   SCIP_PRESOL* boolean = SCIPfindPresol(scip, "booleanlowreach");
   std::printf("SOURCE_GUARD before round=%d depth=%d nvars=%d norigvars=%d nconss=%d norigconss=%d binary=%d integer=%d continuous=%d fixedowners=%d BooleanCalls=%d BooleanPriority=%d otherPresolMax=%d propMax=%d\n",
      nrounds, SCIPgetSubscipDepth(scip), SCIPgetNVars(scip), SCIPgetNOrigVars(scip), SCIPgetNConss(scip), SCIPgetNOrigConss(scip),
      SCIPgetNBinVars(scip), SCIPgetNIntVars(scip), SCIPgetNContVars(scip), SCIPgetNFixedVars(scip),
      SCIPpresolGetNCalls(boolean), SCIPpresolGetPriority(boolean), otherpresol, proppriority);
   *result = SCIP_DIDNOTFIND;
   return SCIP_OKAY;
}
static SCIP_DECL_PRESOLEXEC(after)
{
   SCIP_PRESOL* boolean = SCIPfindPresol(scip, "booleanlowreach");
   std::printf("SOURCE_GUARD after round=%d BooleanCalls=%d changes=%d fixed=%d aggregated=%d deleted=%d conss=%d\n",
      nrounds, SCIPpresolGetNCalls(boolean), SCIPpresolGetNChgBds(boolean), SCIPpresolGetNFixedVars(boolean),
      SCIPpresolGetNAggrVars(boolean), SCIPpresolGetNDelConss(boolean), SCIPgetNConss(scip));
   SCIP_CALL( SCIPinterruptSolve(scip) );
   *result = SCIP_DIDNOTFIND;
   return SCIP_OKAY;
}
int main(int argc,char** argv)
{
   if( argc != 2 ) return 2;
   SCIP* scip = nullptr;
   SCIP_PRESOL* observer = nullptr;
   CALL(SCIPcreate(&scip));
   SCIPprintVersion(scip,nullptr);
   CALL(SCIPincludeDefaultPlugins(scip));
   CALL(SCIPsetIntParam(scip,"display/verblevel",0));
   CALL(SCIPsetIntParam(scip,"lp/threads",1));
   CALL(SCIPsetIntParam(scip,"parallel/maxnthreads",1));
   CALL(SCIPsetBoolParam(scip,"presolving/booleanlowreach/enabled",TRUE));
   CALL(SCIPsetRealParam(scip,"limits/time",3600));
   CALL(SCIPsetLongintParam(scip,"limits/nodes",0));
   CALL(SCIPincludePresolBasic(scip,&observer,"guard-before","read-only first-callback observer",100000001,1,SCIP_PRESOLTIMING_FAST,before,nullptr));
   CALL(SCIPincludePresolBasic(scip,&observer,"guard-after","stop before remaining presolve and branch-and-bound",99999999,1,SCIP_PRESOLTIMING_FAST,after,nullptr));
   CALL(SCIPreadProb(scip,argv[1],nullptr));
   CALL(SCIPpresolve(scip));
   CALL(SCIPfree(&scip));
   return 0;
}
