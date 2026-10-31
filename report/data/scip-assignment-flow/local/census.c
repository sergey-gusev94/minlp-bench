/* Source recognition only; this executable never transforms or solves. */
#include "scip/scipdefplugins.h"
#include "/home/sgusev/worktrees/minlp-scip-assignment-flow/src/scip/presol_assignmentflow.c"
#include <stdio.h>
int main(int argc, char** argv)
{
   SCIP* scip;
   ASSIGNMENT source;
   SCIP_Bool admitted = FALSE;
   if( argc != 2 || SCIPcreate(&scip) != SCIP_OKAY ) return 1;
   if( SCIPincludeDefaultPlugins(scip) != SCIP_OKAY ) return 2;
   SCIPsetMessagehdlrQuiet(scip, TRUE);
   if( SCIPreadProb(scip, argv[1], NULL) != SCIP_OKAY ) return 3;
   memset(&source, 0, sizeof(source));
   source.vars = SCIPgetOrigVars(scip);
   source.nvars = SCIPgetNOrigVars(scip);
   if( source.nvars >= 4 && source.nvars <= MAXVARS && SCIPgetNOrigConss(scip) >= 3
      && SCIPgetNOrigConss(scip) <= MAXITEMS + 1 && SCIPgetObjsense(scip) == SCIP_OBJSENSE_MINIMIZE )
   {
      if( SCIPallocClearBufferArray(scip, &source.pair, source.nvars * source.nvars) != SCIP_OKAY ) return 4;
      admitted = recognizeAssignment(scip, &source);
      SCIPfreeBufferArray(scip, &source.pair);
   }
   printf("CENSUS %d\n", (int)admitted);
   if( SCIPfree(&scip) != SCIP_OKAY ) return 5;
   return 0;
}
