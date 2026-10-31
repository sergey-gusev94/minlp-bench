/* Directed interval scalar tape, linked to unchanged AB5 intervalarith objects. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <fenv.h>
#include <float.h>
#include <xmmintrin.h>
#include "scip/intervalarith.h"
#define MAXOPS 10000
static SCIP_INTERVAL v[MAXOPS];
static int valid[MAXOPS];
static const double infinity=1e20;
static int acceptable(SCIP_INTERVAL x){return isfinite(x.inf)&&isfinite(x.sup)&&x.inf<=x.sup&&x.inf>-infinity&&x.sup<infinity;}
int main(int argc,char**argv){
 unsigned n=0;char line[256],op,a[100],b[100],extra;int i,j,ok,mode=FE_TONEAREST;SCIP_INTERVAL z;
 if(argc==2){if(!strcmp(argv[1],"down"))mode=FE_DOWNWARD;else if(!strcmp(argv[1],"up"))mode=FE_UPWARD;else if(!strcmp(argv[1],"zero"))mode=FE_TOWARDZERO;else return 2;}
 if(fesetround(mode) || fegetround()!=mode || !SCIPintervalHasRoundingControl())return 3;
 /* Qualification is limited to IEEE binary64 SSE with gradual underflow. */
 if(FLT_RADIX!=2 || DBL_MANT_DIG!=53 || DBL_MAX_EXP!=1024 || sizeof(double)!=8 || (_mm_getcsr() & ((1u<<15)|(1u<<6))))return 4;
 while(fgets(line,sizeof(line),stdin)){
  if(n==MAXOPS || !strchr(line,'\n'))return 5;
  z.inf=z.sup=NAN;ok=0;op=line[0];
  if(op=='F' && sscanf(line,"F %99s %99s %c",a,b,&extra)==2){
   char *ea,*eb;z.inf=strtod(a,&ea);z.sup=strtod(b,&eb);ok=!*ea&&!*eb&&acceptable(z);
  }else if((op=='A'||op=='M'||op=='S') && sscanf(line+1,"%d %d %c",&i,&j,&extra)==2 && i>=0 && j>=0 && (unsigned)i<n && (unsigned)j<n && valid[i] && valid[j]){
   if(op=='A')SCIPintervalAdd(infinity,&z,v[i],v[j]);
   if(op=='M')SCIPintervalMul(infinity,&z,v[i],v[j]);
   if(op=='S')SCIPintervalSub(infinity,&z,v[i],v[j]);
   ok=acceptable(z);
  }else if(op=='P' && sscanf(line+1,"%d %c",&i,&extra)==1 && i>=0 && (unsigned)i<n && valid[i]){
   /* Monotone exact positive part on endpoints; -0 and +0 both denote zero. */
   z.inf=v[i].inf>0?v[i].inf:0;z.sup=v[i].sup>0?v[i].sup:0;ok=acceptable(z);
  }
  if(SCIPintervalGetRoundingMode()!=mode || fegetround()!=mode){fesetround(mode);return 6;}
  v[n]=z;valid[n++]=ok;
  if(ok)printf("%a %a\n",z.inf,z.sup);else puts("R");
 }
 fprintf(stderr,"directed operations=%u mode=%d restored=%d mxcsr=%u capacity_bytes=%zu\n",n,mode,fegetround()==mode,_mm_getcsr(),sizeof(v)+sizeof(valid));
 return ferror(stdin)?7:0;
}
