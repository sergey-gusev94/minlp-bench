#include "scip/scip.h"
#include "scip/lapack_calls.h"
#include "scip/nlpi_ipopt.h"
#include <stdio.h>
int main(void)
{
   printf("{\"SCIPisIpoptAvailableIpopt\":%d,\"SCIPlapackIsAvailable\":%d}\n",
      (int)SCIPisIpoptAvailableIpopt(),(int)SCIPlapackIsAvailable());
   return 0;
}
