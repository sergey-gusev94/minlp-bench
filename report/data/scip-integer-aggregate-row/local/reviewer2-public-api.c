/* Independent review only; not solver production code. */
#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/cons_linear.h"
#include "scip/pub_presol.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>

#define CHECK(call) do { SCIP_RETCODE code = (call); assert(code == SCIP_OKAY); } while(0)

int main(void)
{
   unsigned seed = 149271U;
   long checked = 0;
   int trial;
   for( trial = 0; trial < 180; ++trial )
   {
      SCIP* scip = NULL;
      SCIP_CONS* source = NULL;
      SCIP_CONS* cut = NULL;
      SCIP_VAR* var = NULL;
      SCIP_Bool success;
      const char* names[] = {"x", "y", "z"};
      int weights[3], i, x, y, z, linear, offset, bound, orientation;
      double scale;
      char text[800];
      CHECK(SCIPcreate(&scip));
      CHECK(SCIPincludeDefaultPlugins(scip));
      /* Debug baseline owns the linked native library. */
      if( SCIPfindPresol(scip, "integeraggrow") == NULL )
         CHECK(SCIPincludePresolIntegeraggrow(scip));
      CHECK(SCIPcreateProbBasic(scip, "reviewer2"));
      CHECK(SCIPsetIntParam(scip, "display/verblevel", 0));
      CHECK(SCIPsetPresolving(scip, SCIP_PARAMSETTING_OFF, TRUE));
      CHECK(SCIPsetHeuristics(scip, SCIP_PARAMSETTING_OFF, TRUE));
      CHECK(SCIPsetSeparating(scip, SCIP_PARAMSETTING_OFF, TRUE));
      CHECK(SCIPsetIntParam(scip, "presolving/maxrounds", 1));
      CHECK(SCIPsetIntParam(scip, "presolving/integeraggrow/maxrounds", 1));
      CHECK(SCIPsetBoolParam(scip, "presolving/integeraggrow/enabled", TRUE));
      for( i = 0; i < 3; ++i )
      {
         seed = 1664525U * seed + 1013904223U;
         weights[i] = (int)(seed % 13) - 6;
         CHECK(SCIPcreateVarBasic(scip, &var, names[i], -4, 4, 0, SCIP_VARTYPE_INTEGER));
         CHECK(SCIPaddVar(scip, var));
         CHECK(SCIPreleaseVar(scip, &var));
      }
      if( weights[0] == 0 && weights[1] == 0 && weights[2] == 0 ) weights[1] = -3;
      seed = 1664525U * seed + 1013904223U; offset = (int)(seed % 17) - 8;
      seed = 1664525U * seed + 1013904223U; linear = (int)(seed % 15) - 7;
      seed = 1664525U * seed + 1013904223U; bound = (int)(seed % 41) - 10;
      scale = trial % 3 == 0 ? 0.25 : trial % 3 == 1 ? 0.5 : 2.0;
      orientation = trial % 3;
      /* We use exact dyadic inputs; an independent scaled-integer oracle below
       * avoids both root calculations and the implementation's rank logic. */
      (void)snprintf(text, sizeof(text),
         "[nonlinear] <q>: %.17g*(%.17g*<x>%+.17g*<y>%+.17g*<z>%+.17g)^2"
         "%+.17g*(%.17g*<x>%+.17g*<y>%+.17g*<z>%+.17g) %s %.17g;",
         orientation == 1 ? -scale : scale,
         0.25*weights[0], 0.25*weights[1], 0.25*weights[2], 0.5*offset,
         orientation == 1 ? -0.5*linear : 0.5*linear,
         0.25*weights[0], 0.25*weights[1], 0.25*weights[2], 0.5*offset,
         orientation == 1 ? ">=" : orientation == 2 ? "==" : "<=",
         orientation == 1 ? -0.125*bound : 0.125*bound);
      CHECK(SCIPparseCons(scip, &source, text, TRUE, TRUE, TRUE, TRUE, TRUE,
         FALSE, FALSE, FALSE, FALSE, FALSE, &success));
      assert(success);
      CHECK(SCIPaddCons(scip, source));
      CHECK(SCIPreleaseCons(scip, &source));
      CHECK(SCIPpresolve(scip));
      assert(SCIPpresolGetNAddConss(SCIPfindPresol(scip, "integeraggrow")) == 1);
      assert(SCIPfindCons(scip, "q") != NULL);
      for( i = 0; i < SCIPgetNConss(scip); ++i )
         if( strcmp(SCIPconsGetName(SCIPgetConss(scip)[i]), "integeraggrow_q") == 0 )
            cut = SCIPgetConss(scip)[i];
      assert(cut != NULL);
      for( x = -4; x <= 4; ++x ) for( y = -4; y <= 4; ++y ) for( z = -4; z <= 4; ++z )
      {
         int point[] = {x, y, z};
         long t4 = weights[0]*x + weights[1]*y + weights[2]*z + 2*offset;
         long scale4 = trial % 3 == 0 ? 1 : trial % 3 == 1 ? 2 : 8;
         long polynomial64 = scale4*t4*t4 + 8*linear*t4 - 8*bound;
         double aggregate = 0;
         int admitted, exact;
         for( i = 0; i < SCIPgetNVarsLinear(scip, cut); ++i )
         {
            const char* name = SCIPvarGetName(SCIPgetVarsLinear(scip, cut)[i]);
            int index = strcmp(name, "t_x") == 0 ? 0 : strcmp(name, "t_y") == 0 ? 1 : 2;
            aggregate += SCIPgetValsLinear(scip, cut)[i] * point[index];
         }
         admitted = aggregate >= SCIPgetLhsLinear(scip, cut) && aggregate <= SCIPgetRhsLinear(scip, cut);
         exact = polynomial64 <= 0;
         assert(admitted == exact);
         ++checked;
      }
      CHECK(SCIPfree(&scip));
      assert(BMSgetMemoryUsed() == 0);
   }
   printf("PASS: 180 public-API rank-one rows, %ld exact integer-grid comparisons; upper, concave lower and retained equality sources.\n", checked);
   return 0;
}
