#include "scip/scip.h"
/* Recognition runs at TRANSFORMED without solving. The production stop query
 * is valid in its PRESOLVING callback but may query a gap unavailable here. */
#define SCIPisStopped(scip) FALSE
#include "/home/sgusev/worktrees/minlp-scip-integer-aggregate-row/src/scip/presol_integeraggrow.cpp"
#undef SCIPisStopped
#include "scip/scipdefplugins.h"
#include <fstream>
#include <iostream>
int main(int argc, char** argv)
{
   if( argc != 2 ) return 2;
   std::ifstream input(argv[1]);
   std::string name;
   while( std::getline(input, name) )
   {
      SCIP* scip = nullptr;
      if( SCIPcreate(&scip) != SCIP_OKAY || SCIPincludeDefaultPlugins(scip) != SCIP_OKAY ) return 3;
      SCIPsetIntParam(scip, "display/verblevel", 0);
      std::string path = "/home/sgusev/minlp-bench-data/minlplib/nl/" + name + ".nl";
      SCIP_RETCODE rc = SCIPreadProb(scip, path.c_str(), nullptr);
      if( rc == SCIP_OKAY ) rc = SCIPtransformProb(scip);
      if( rc != SCIP_OKAY )
         std::cout << name << "\tread-error\t" << int(rc) << std::endl;
      else
      {
         Budget budget(scip);
         std::map<SCIP_CONS*, SCIP_CONS*> originals;
         int matches = 0;
         try
         {
            for( int i = 0; i < SCIPgetNOrigConss(scip); ++i )
            {
               budget.step(); SCIP_CONS* transformed = nullptr;
               SCIPgetTransformedCons(scip, SCIPgetOrigConss(scip)[i], &transformed);
               originals[transformed] = SCIPgetOrigConss(scip)[i];
            }
            for( int i = 0; i < SCIPgetNConss(scip); ++i )
            {
               budget.step(); SCIP_CONS* cons = SCIPgetConss(scip)[i];
               if( !ownsRow(cons) ) continue;
               try
               {
                  auto original = originals.find(cons);
                  if( original != originals.end() )
                  {
                     if( std::strcmp(SCIPconshdlrGetName(SCIPconsGetHdlr(original->second)), "nonlinear") != 0 ) throw Refusal();
                     PolynomialRow source;
                     (void)parse(SCIPgetExprNonlinear(original->second), source, budget, true);
                  }
                  PolynomialRow row;
                  row.terms = parse(SCIPgetExprNonlinear(cons), row, budget, false);
                  bool found = false;
                  if( !SCIPisInfinity(scip, SCIPgetRhsNonlinear(cons)) )
                     try { (void)derive(row, 1, SCIPgetRhsNonlinear(cons), budget); found = true; } catch( const Refusal& ) {}
                  if( !found && !SCIPisInfinity(scip, -SCIPgetLhsNonlinear(cons)) )
                     try { (void)derive(row, -1, SCIPgetLhsNonlinear(cons), budget); found = true; } catch( const Refusal& ) {}
                  if( found && !budget.exhausted ) ++matches;
               }
               catch( const Refusal& ) { if( budget.exhausted ) break; }
            }
         }
         catch( const Refusal& ) {}
         std::cout << name << "\t" << (matches ? "eligible" : budget.exhausted ? "budget" : "no-match")
            << "\t" << matches << std::endl;
      }
      SCIPfree(&scip);
   }
}
