#include "scip/scip.h"
#undef SCIP_WITH_INTEGERQUADRATIC
#include "/home/sgusev/worktrees/minlp-scip-integer-quadratic/src/scip/presol_integerquadratic.cpp"
#include <iostream>
int main(){SCIP*s=nullptr;if(SCIPcreate(&s)!=SCIP_OKAY)return 1;if(SCIPincludePresolIntegerquadratic(s)!=SCIP_OKAY)return 2;SCIP_Bool on=TRUE;if(SCIPgetBoolParam(s,"presolving/integerquadratic/enabled",&on)!=SCIP_OKAY||on)return 3;int code=SCIPsetBoolParam(s,"presolving/integerquadratic/enabled",TRUE);if(SCIPgetBoolParam(s,"presolving/integerquadratic/enabled",&on)!=SCIP_OKAY||on)return 5;SCIPfree(&s);std::cout<<"code="<<code<<" expected="<<SCIP_INVALIDCALL<<"\n";if(code!=SCIP_INVALIDCALL)return 4;std::cout<<"no-Boost fallback: default off; explicit enable rejected\n";}
