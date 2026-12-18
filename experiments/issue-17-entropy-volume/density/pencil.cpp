#include <cstdio>
#include <cmath>
#include <cassert>
#include <cstring>
#include <vector>
#include <algorithm>
#include <quadmath.h>
using Q=__float128;
using namespace std;
// Stationary value on the hyperplane sum w_i = 1, via full pivoting.
int main(int argc,char**argv){
 char a[120],b[120],out[120];vector<Q> X,Y;
 while(scanf("%119s%119s",a,b)==2){X.push_back(strtoflt128(a,NULL));Y.push_back(strtoflt128(b,NULL));}
 int d=sqrt(X.size());assert(d>1 && d*d==int(X.size()));
 for(int arg=1;arg<argc;arg++){
   Q p=strtoflt128(argv[arg],NULL);
   vector<Q> m(X.size());
   for(int i=0;i<d*d;i++)m[i]=X[i]*(1-p)+Y[i]*p;
   for(int i=1;i<d;i++)for(int j=0;j<d;j++)m[i*d+j]-=m[j];
   for(int i=0;i<d;i++)for(int j=1;j<d;j++)m[i*d+j]-=m[i*d];
   for(int k=1;k<d;k++){
     int r=k,c=k;Q v=0;
     for(int i=k;i<d;i++)for(int j=k;j<d;j++)
       if(fabsq(m[i*d+j])>v){r=i;c=j;v=fabsq(m[i*d+j]);}
     if(v<1e-27Q)break;
     for(int i=0;i<d;i++)swap(m[i*d+k],m[i*d+c]);
     for(int j=0;j<d;j++)swap(m[k*d+j],m[r*d+j]);
     for(int i=0;i<d;i++)if(i==0||i>k){
        Q f=m[i*d+k]/m[k*d+k];
        m[i*d]-=f*m[k*d];for(int j=k+1;j<d;j++)m[i*d+j]-=f*m[k*d+j];
     }
     quadmath_snprintf(out,sizeof(out),"%.31Qf",m[0]*2/(1+p));
     printf("%s %d %.3e %s\n",argv[arg],k,(double)v,out);
   }
 }
}
