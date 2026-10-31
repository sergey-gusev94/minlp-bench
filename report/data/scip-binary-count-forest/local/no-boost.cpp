#include "scip/scip.h"
#include "scip/presol_binarycountforest.h"
int main() { SCIP* s=nullptr; if(SCIPcreate(&s)!=SCIP_OKAY)return 1;
if(SCIPincludePresolBinarycountforest(s)!=SCIP_OKAY)return 2;
SCIP_Bool enabled=TRUE;if(SCIPgetBoolParam(s,"presolving/binarycountforest/enabled",&enabled)!=SCIP_OKAY||enabled)return 3;
if(SCIPsetBoolParam(s,"presolving/binarycountforest/enabled",TRUE)!=SCIP_INVALIDCALL)return 4;
if(SCIPgetBoolParam(s,"presolving/binarycountforest/enabled",&enabled)!=SCIP_OKAY||enabled)return 5;
return SCIPfree(&s)==SCIP_OKAY?0:6;}
