#include "/home/sgusev/worktrees/minlp-scip-integer-quadratic/src/scip/presol_integerquadratic.cpp"
#include <random>
#include <functional>
#include <iostream>
#include <cassert>
int main()
{
 std::mt19937 rng(2026102719U); unsigned accepted=0,refused=0; unsigned long long points=0;
 for(int t=0;t<1600;++t)
 {
  const int n=1+t%5; Source s; s.variables.resize(n,nullptr);
  std::vector<std::vector<Rational>> b(n,std::vector<Rational>(n));
  std::vector<Rational> diagonal(n),linear(n); const Rational constant((int)(rng()%13)-6,4);
  for(int i=0;i<n;++i) {
   for(int j=0;j<n;++j)b[i][j]=Rational((int)(rng()%9)-4,2);
   diagonal[i]=Rational(i+2,8); linear[i]=Rational((int)(rng()%25)-12,8);
   long long lo=(int)(rng()%5)-3, hi=lo+1+static_cast<long long>(rng()%4); s.lower.push_back(lo);s.upper.push_back(hi);
   s.objective[{i}]=linear[i];
  }
  s.objective[{}]=constant;
  for(int i=0;i<n;++i)for(int j=i;j<n;++j) {
   Rational a=i==j?diagonal[i]:Rational(0);
   for(int k=0;k<n;++k)a+=b[k][i]*b[k][j];
   s.objective[{i,j}]=i==j?a:2*a;
  }
  std::vector<Rational> known(n);for(int i=0;i<n;++i)known[i]=s.lower[i]+static_cast<long long>(rng()%static_cast<unsigned long long>(s.upper[i]-s.lower[i]+1));
  const Rational cross=(t%2)?Rational(-1,2):Rational(3,4), square=(t%3)?Rational(1,4):Rational(-1,2);
  auto rowvalue=[&](const std::vector<Rational>& p){return Rational(cross*p[0]*p[n-1]+square*p[n/2]*p[n/2]);};
  const Rational threshold=rowvalue(known)+Rational(rng()%5,4);
  if(t%4!=0) { Polynomial row; Key k={0,n-1};std::sort(k.begin(),k.end());row[k]+=cross;row[{n/2,n/2}]+=square;row[{}]-=threshold;s.rows.push_back(row); }
  auto feasible=[&](const std::vector<Rational>&p){return t%4==0||rowvalue(p)<=threshold;};
  auto objective=[&](const std::vector<Rational>&p) {
   Rational value=constant;
   for(int i=0;i<n;++i) { Rational z=0;for(int j=0;j<n;++j)z+=b[i][j]*p[j];value+=z*z+diagonal[i]*p[i]*p[i]+linear[i]*p[i]; }
   return value;
  };
  bool found=false; Rational best; std::vector<Rational> point(n);
  std::function<void(int)> enumerate=[&](int i) {
   if(i<n){for(long long x=s.lower[i];x<=s.upper[i];++x){point[i]=x;enumerate(i+1);}return;}
   ++points;if(!feasible(point))return;Rational value=objective(point);if(!found||value<best){found=true;best=value;}
  };enumerate(0);assert(found);
  Work work;
  try {
   auto winner=minimize(s,work);assert(feasible(winner));
   for(int i=0;i<n;++i)assert(denominator(winner[i])==1&&winner[i]>=s.lower[i]&&winner[i]<=s.upper[i]);
   if(objective(winner)!=best){std::cerr<<"wrong trial "<<t<<"\n";return 1;}++accepted;
  } catch(const Decline&){++refused;}
 }
 for(int a=-47;a<=47;++a)for(int b=1;b<=23;++b){Rational v(a,b);long long f=floorInteger(v);assert(Rational(f)<=v&&v<Rational(f+1));}
 for(double x:{0.0,1.0,-1.0,std::nextafter(1.0,2.0),std::numeric_limits<double>::denorm_min(),std::numeric_limits<double>::min(),std::numeric_limits<double>::max()}){Work w;assert(exact(x,w).convert_to<double>()==x);}
 Work w;assert(w.checked(Rational((Integer(1)<<4096)-1))>0);bool declined=false;
 try{w.checked(Rational(Integer(1)<<4096));}catch(const Decline&){declined=true;}assert(declined);
 std::cout<<"1600 independent rational SPD/box models; "<<points<<" original points; "<<accepted<<" exact accepted; "<<refused<<" safe refusals;2185 signed-floor and7 binary64 boundary checks pass\n";
}
