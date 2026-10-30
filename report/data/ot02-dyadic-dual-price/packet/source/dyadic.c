/* Diagnostic scalar tape replayer; no SCIP state, general rational, or division. */
#include <stdint.h>
#include <float.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <errno.h>
#include <limits.h>
#include <ctype.h>
typedef unsigned __int128 U;
typedef struct { U m; int e,s,valid; } D;
#define MAXOPS 100000
static D values[MAXOPS];
static unsigned maxraw,maxstored;
static int bits(U n){int k=0;while(n){n>>=1;k++;}return k;}
static D refuse(void){D z={0,0,0,0};return z;}
static D norm(U m,int e,int s){
 D z;unsigned b=(unsigned)bits(m);if(b>maxraw)maxraw=b;
 if(!m){z=(D){0,0,0,1};return z;}
 while(!(m&1)){m>>=1;e++;}
 b=(unsigned)bits(m);if(b>120 || e < -4096 || e>4096)return refuse();
 if(b>maxstored)maxstored=b;z=(D){m,e,s,1};return z;
}
static D input(const char* p){
 char* end;double x=strtod(p,&end);uint64_t u,frac;unsigned ex;
 if(*end || !isfinite(x) || sizeof(x)!=8 || sizeof(u)!=8)return refuse();
 memcpy(&u,&x,8);ex=(unsigned)((u>>52)&2047);frac=u&UINT64_C(0xfffffffffffff);
 if(ex==2047)return refuse();
 if(ex)frac|=UINT64_C(0x10000000000000);
 return norm((U)frac,ex?(int)ex-1023-52:-1074,(u>>63)?-1:1);
}
static D neg(D a){a.s=-a.s;return a;}
static D add(D a,D b){
 int e,da,db;U x,y,z;if(!a.valid || !b.valid)return refuse();
 if(!a.m)return b;if(!b.m)return a;
 e=a.e<b.e?a.e:b.e;da=a.e-e;db=b.e-e;
 /* Every shift fits <=120 bits, and their sum fits <=121, below unsigned128. */
 if(da>120 || db>120 || bits(a.m)+da>120 || bits(b.m)+db>120)return refuse();
 x=a.m<<da;y=b.m<<db;
 if((unsigned)bits(x)>maxraw)maxraw=(unsigned)bits(x);
 if((unsigned)bits(y)>maxraw)maxraw=(unsigned)bits(y);
 if(a.s==b.s){z=x+y;return norm(z,e,a.s);}
 return x>=y?norm(x-y,e,a.s):norm(y-x,e,b.s);
}
static D mul(D a,D b){
 if(!a.valid || !b.valid)return refuse();
 /* Conservative check before product; never wrap, even if reduced result is small. */
 if(bits(a.m)+bits(b.m)>127)return refuse();
 return norm(a.m*b.m,a.e+b.e,a.s*b.s);
}
static int compare(D a,D b){
 int ta,tb,e,da,db,r;U x,y;
 if(a.s!=b.s)return a.s>b.s?1:-1;
 if(!a.s)return 0;
 ta=bits(a.m)+a.e;tb=bits(b.m)+b.e;
 if(ta!=tb)return (ta>tb?1:-1)*a.s;
 /* Equal top exponent implies aligned magnitudes each have <=120 bits. */
 e=a.e<b.e?a.e:b.e;da=a.e-e;db=b.e-e;
 x=a.m<<da;y=b.m<<db;
 if((unsigned)bits(x)>maxraw)maxraw=(unsigned)bits(x);
 if((unsigned)bits(y)>maxraw)maxraw=(unsigned)bits(y);
 r=x>y?1:x<y?-1:0;return r*a.s;
}
static void printu(U u){char s[48];int n=0;do{s[n++]=(char)('0'+u%10);u/=10;}while(u);while(n)putchar(s[--n]);}
static int indices(const char* p,int* i,int* j,int count){
 char* end;long a;int k;
 for(k=0;k<count;k++){
  errno=0;a=strtol(p,&end,10);
  if(end==p || errno || a<0 || a>=MAXOPS)return 0;
  if(k==0)*i=(int)a;else *j=(int)a;p=end;
 }
 while(isspace((unsigned char)*p))p++;
 return !*p;
}
int main(void){
 char line[256],op,tok[128],extra;unsigned n=0;int i,j,k;D z;
 if(FLT_RADIX!=2 || DBL_MANT_DIG!=53 || DBL_MAX_EXP!=1024 || sizeof(double)!=8)return 4;
 while(fgets(line,sizeof(line),stdin)){
  if(n==MAXOPS || !strchr(line,'\n')){fputs("TAPE_BUDGET\n",stderr);return 2;}
  op=line[0];z=refuse();
  if(op=='F' && sscanf(line,"F %127s %c",tok,&extra)==1)z=input(tok);
  else if((op=='A'||op=='M'||op=='C') && indices(line+1,&i,&j,2) && i>=0 && j>=0 && (unsigned)i<n && (unsigned)j<n){
   if(op=='A')z=add(values[i],values[j]);
   if(op=='M')z=mul(values[i],values[j]);
   if(op=='C' && values[i].valid && values[j].valid){k=compare(values[i],values[j]);z=norm(k<0?(U)(-k):(U)k,0,k<0?-1:1);}
  }else if(op=='N' && indices(line+1,&i,&j,1) && i>=0 && (unsigned)i<n)z=neg(values[i]);
  values[n++]=z;
  if(!z.valid)puts("R");else{printf("%d ",z.s);printu(z.m);printf(" %d\n",z.e);}
 }
 fflush(stdout);
 fprintf(stderr,"widths raw=%u stored=%u operations=%u capacity_bytes=%zu\n",maxraw,maxstored,n,sizeof(values));
 return ferror(stdin)?3:0;
}
