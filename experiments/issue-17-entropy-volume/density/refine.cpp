// Projected gradient iterations for guessing a local rule. The certificate
// checks the final integers independently of the optimizer.
#include <cmath>
#include <cassert>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
struct Deriv{double l,m;};
int main(int argc,char **argv){
 assert(argc>=2);
 int h=atoi(argv[1]);assert(h>=4&&h<=12);
 vector<double> x;
 for(int k=4;k<=h;k++){
   const int D=1<<(2*k);
   vector<double> old=move(x),delta(2*D);x.resize(2*D);
   vector<Deriv> H(4*D),N(D);
   auto code=[&](int t){return (t&((1<<k)-1))+(((t>>(k+1))&((1<<k)-1))<<k);};
   auto dbl=[&](int t){return t&(1<<k);};
   auto expand=[&](int t){return (t&((1<<k)-1))+(1<<k)+((t>>k)<<(k+1));};
   for(int i=0;i<2*D;i++)
     x[i]=k==4?(i<D?1.01:1.24):old[(i>>1)%(D/4)+(i>=D)*(D/4)];
   for(int j=0;j<90;j++){
     #pragma omp parallel for
     for(int i=0;i<5*D;i++){
       bool extra=i>=4*D;
       int t=extra?expand(i-4*D):i;
       double a=x[extra?t%D:(dbl(t)?D+code(t):t%D)];
       double b=x[extra?D+i-4*D:(t/2)%D];
       double c=x[extra?t/2:(dbl(t>>1)?D+code(t>>1):t/4)];
       double p=extra?a+c:a+b-c, q=2*b-p;
       assert(p>0&&q>0&&b<M_PI/2);
       double X=sin(p),Y=sin(q),Z=sin(2*b);
       (extra?N[i-4*D]:H[i])=Deriv{log(Y/X),extra?2*log(Z/Y):log(Z*Z/(X*Y))};
     }
     double err=0;
     #pragma omp parallel for reduction(max:err)
     for(int i=0;i<D;i++){
       int u=expand(i); double d=0;
       for(int a:{0,1})for(int b:{0,1}){
          int t=2*i+a+b*(2*D);
          d+=H[t].m;
          d+=dbl(t)?N[code(t)].l:-H[((t%(2*D))<<1)+b].l;
          d+=dbl(t>>1)?N[code(t>>1)].l:H[(t>>1)+a*2*D].l;
       }
       double dn=N[i].m+(H[u].l+H[u+2*D].l-H[2*u].l-H[2*u+1].l)*0.5;
       delta[i]=0.22*delta[i]+0.15*(d/4);
       delta[D+i]=0.22*delta[D+i]+0.083*dn;
       x[i]+=delta[i];x[D+i]+=delta[D+i];
       err=max(err,max(abs(d/4),abs(dn)));
     }
     if(err<3e-13||j==89){
       fprintf(stderr,"h %d steps %d max gradient %.3g\n",k,j+1,err);break;
     }
   }
 }
 for(double a:x)printf("%lld\n",llround(a*(1LL<<42)));
}
