#include "scip/scip.h"
#include "scip/scipdefplugins.h"
#include "scip/presol_constrainedcounts.c"
#include <stdio.h>

int main(int argc, char** argv)
{
   int argument;
   for( argument = 1; argument < argc; ++argument )
   {
      SCIP* scip = NULL;
      COUNTMODEL* model;
      SCIP_Bool accepted = FALSE;
      SCIP_RETCODE status;
      if( SCIPcreate(&scip) != SCIP_OKAY || SCIPincludeDefaultPlugins(scip) != SCIP_OKAY ) return 2;
      (void)SCIPsetIntParam(scip, "display/verblevel", 0);
      status = SCIPreadProb(scip, argv[argument], NULL);
      if( status == SCIP_OKAY && SCIPgetObjsense(scip) == SCIP_OBJSENSE_MINIMIZE
         && SCIPgetNOrigVars(scip) >= 7 && SCIPgetNOrigVars(scip) <= CC_COLS
         && SCIPgetNOrigConss(scip) >= 4 && SCIPgetNOrigConss(scip) <= CC_ROWS )
      {
         model = calloc(1, sizeof(*model));
         if( model == NULL ) return 2;
         model->scip = scip;
         model->vars = SCIPgetOrigVars(scip);
         model->ncols = SCIPgetNOrigVars(scip);
         accepted = recognize(model) && solveCounts(model);
         if( accepted )
         {
            int r;
            for( r = 0; r < SCIPgetNOrigConss(scip); ++r )
               if( strcmp(SCIPconshdlrGetName(SCIPconsGetHdlr(SCIPgetOrigConss(scip)[r])), "nonlinear") == 0 )
               {
                  int64_t value;
                  accepted = evaluateWitness(model, model->vars,
                     SCIPgetExprNonlinear(SCIPgetOrigConss(scip)[r]), 0, &value) && value == 0;
               }
         }
         if( accepted ) printf("ACCEPT\t%s\t%lld\n", argv[argument], (long long)model->best);
         free(model);
      }
      if( status != SCIP_OKAY ) printf("READ_ERROR\t%s\t%d\n", argv[argument], (int)status);
      if( SCIPfree(&scip) != SCIP_OKAY ) return 2;
   }
   return 0;
}
