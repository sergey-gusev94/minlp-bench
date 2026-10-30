/* Output-local facility probe, never installed in SCIP or used to certify a cap. */
#include <stdio.h>
#include "scip/scip.h"
#include "scip/rational.h"
#include "scip/intervalarith.h"

int main(void)
{
   SCIP_RATIONAL* r = NULL;
   SCIP_INTERVAL a, b, difference;
   SCIP_ROUNDMODE saved = SCIPintervalGetRoundingMode();
#ifdef SCIP_WITH_BOOST
   const int exactbackend = 1;
#else
   const int exactbackend = 0;
#endif
   if( SCIPrationalCreate(&r) != SCIP_OKAY )
      return 2;
   SCIPrationalSetReal(r, 1.2);
   printf("{\"SCIP_WITH_BOOST\":%d,\"rational_set_input\":\"%a\","
      "\"rational_get_real\":\"%a\",\"rational_sign\":%d,",
      exactbackend, 1.2, SCIPrationalGetReal(r), SCIPrationalGetSign(r));
   SCIPrationalFree(&r);
   /* Intersecting enclosures are insufficient to prove equality of exact inputs. */
   SCIPintervalSetBounds(&a, 1.0, 1.0000000000000002);
   SCIPintervalSetBounds(&b, 1.0000000000000002, 1.0000000000000004);
   SCIPintervalSub(1e20, &difference, a, b);
   printf("\"interval_difference\":[\"%a\",\"%a\"],"
      "\"rounding_mode_restored\":%s}\n", SCIPintervalGetInf(difference),
      SCIPintervalGetSup(difference), SCIPintervalGetRoundingMode() == saved ? "true" : "false");
   return 0;
}
