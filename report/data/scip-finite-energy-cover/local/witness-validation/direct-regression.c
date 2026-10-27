#include <execinfo.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
void finiteenergycover_original_expression_evaluation_before_fixings_impl(void);
static void trace(int sig){ void* a[64];int n=backtrace(a,64);fprintf(stderr,"signal=%d\n",sig);backtrace_symbols_fd(a,n,2);_Exit(128+sig);}
int main(void){signal(SIGSEGV,trace);signal(SIGABRT,trace);finiteenergycover_original_expression_evaluation_before_fixings_impl();return 0;}
