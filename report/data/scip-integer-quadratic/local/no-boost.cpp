#include "scip/scip.h"
#include "scip/presol_integerquadratic.h"
int main() { SCIP* s=nullptr; if(SCIPcreate(&s)!=SCIP_OKAY)return 1;
if(SCIPincludePresolIntegerquadratic(s)!=SCIP_OKAY)return 2;
SCIP_Bool enabled=TRUE;if(SCIPgetBoolParam(s,"presolving/integerquadratic/enabled",&enabled)!=SCIP_OKAY||enabled)return 3;
if(SCIPsetBoolParam(s,"presolving/integerquadratic/enabled",TRUE)!=SCIP_INVALIDCALL)return 4;
if(SCIPgetBoolParam(s,"presolving/integerquadratic/enabled",&enabled)!=SCIP_OKAY||enabled)return 5;
return SCIPfree(&s)==SCIP_OKAY?0:6;}
