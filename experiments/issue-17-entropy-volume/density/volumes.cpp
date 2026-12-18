// 'open h b' builds three tables. 'cycle n' sums over binary bracelets.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <cassert>
#include <vector>
#include <string>
#include <quadmath.h>
#include <omp.h>
using Q=__float128;
using namespace std;
constexpr Q pi=M_PIq;
constexpr int N=96;
string str(Q v){char tmp[96];quadmath_snprintf(tmp,sizeof(tmp),"%.33Qg",v);return tmp;}
// Lambda(t) = t(1-log(2t))+ t sum_{k>=1} zeta(2k)(t/pi)^(2k)/(k(2k+1)).
// Tabulate Taylor coefficients using (-cot)' = 1+cot^2.
const int P=15, G=512;
Q co[G+1][P+1];
void tables(){
 Q z[64]={};
 for(int k=1;k<64;k++){
  z[k]=1;
  if(k<=5)continue;
  for(int m=2;m<2000;m++){Q a=powq((Q)m,-2*k);z[k]+=a;if(a<1e-38Q)break;}
 }
 Q t=pi*pi;
 z[1]=t/6; z[2]=t*t/90; z[3]=t*t*t/945; z[4]=t*t*t*t/9450;z[5]=t*t*t*t*t/93555;
 for(int k=1;k<=G;k++){
   Q x=pi*k/(2*G),y=x*x/t,*c=co[k],p=0;
   for(int j=63;j>0;j--)p=(p+z[j]/(j*(2*j+1)))*y;
   c[0]=x*(1-logq(2*x)+p);c[1]=-logq(2*sinq(x));c[2]=-cosq(x)/sinq(x)/2;
   for(int n=0;n+3<=P;++n){
     Q s=(n==0);
     for(int j=0;j<=n;++j)s+=c[j+2]*c[n-j+2]*((j+2)*(j+1)*(n-j+2)*(n-j+1));
     c[n+3]=s/((n+3)*(n+2)*(n+1));
   }
 }
}
inline Q lob(Q x){
 int s=1;if(x>pi/2){x=pi-x;s=-1;}
 int k=int(double(x)*(2*G/M_PI)+0.5);assert(k>=70 && k<=G);
 Q d=x-(pi/(2*G))*k, y=co[k][P];
 for(int j=P-1;j>=0;--j)y=y*d+co[k][j];
 return s*y;
}
// Positive definite negative Hessian, at most two off-diagonals.
// For the cycle the last two unknowns form a dense border.
struct Chain{
 double w[N],g[N],A[N][N];
 int l[N],m[N],r[N],type[N],n,s,rank;

 void init(int bits,int k,double b,bool cyc){
  s=0;
  for(int i=0;i<k;i++){type[s++]=0;if(bits>>i&1)type[s++]=1;}
  if(!cyc)type[s]=0;
  n=cyc?s:s-1;rank=cyc?min(n,2):0;
  for(int j=0;j<s+!cyc;j++){
   l[j]=cyc?(j+s-1)%s:(j<=1?n+(j==0):j-2);
   m[j]=cyc?j:((j==0||j==s)?n:j-1);
   r[j]=cyc?(j+1)%s:(j>=s-1?n+(j==s):j);
   w[m[j]]=type[j]?1.25:0.93;
  }
  w[n]=b;w[n+1]=M_PI/3;
  s+=!cyc;
 }
 double step(){
  for(int j=0;j<n;j++){
    g[j]=0;
    for(int k=j;k<min(j+3,n);k++)A[j][k]=0;
    for(int k=n-rank;k<n;k++)A[j][k]=0;
  }
  for(int i=0;i<s;i++){
   int u=l[i],v=m[i],h=r[i],e=type[i];
   double x=w[u]+(e?w[h]:w[v]-w[h]),y=2*w[v]-x,z=M_PI-2*w[v];
   assert(min({x,y,z})>0);
   double X=sin(x),Y=sin(y),Z=sin(z),a=cos(x)/X,b=cos(y)/Y,c=cos(z)/Z;
   double d=log(Y/X);
   if(u<n)g[u]+=d;
   if(v<n)g[v]+=e?2*log(Z/Y):log(Z*Z/(X*Y));
   if(h<n)g[h]+=e?d:-d;
   int t[3]={u,v,h};double dx[3]={1.,e?0.:1.,e?1.:-1.},dy[3]={-1.,e?2.:1.,e?-1.:1.};
   for(int f=0;f<3;f++)for(int j=0;j<3;j++)
    if(t[f]<=t[j]&&t[j]<n)A[t[f]][t[j]]+=a*dx[f]*dx[j]+b*dy[f]*dy[j]+((f==1&&j==1)?4*c:0);
  }
  double err=0; for(int j=0;j<n;j++)err=max(err,abs(g[j]));
  if(err<6e-14)return err;
  for(int j=0;j<n;j++){
    int t[4],cnt=0;for(int k=j+1;k<min(j+3,n-rank);k++)t[cnt++]=k;
    for(int k=max(n-rank,j+1);k<n;k++)t[cnt++]=k;
    assert(A[j][j]>0);
    for(int k=0;k<cnt;k++){
      int v=t[k]; double f=A[j][v]/A[j][j];g[v]-=f*g[j];
      for(int a=k;a<cnt;a++) A[v][t[a]]-=f*A[j][t[a]];
    }
  }
  for(int j=n-1;j>=0;j--){
    for(int k=j+1;k<min(j+3,n-rank);k++)g[j]-=A[j][k]*g[k];
    for(int k=max(n-rank,j+1);k<n;k++)g[j]-=A[j][k]*g[k];
    g[j]/=A[j][j];w[j]+=g[j];
  }
  return err;
 }
 Q value(){
   int i=0;while(step()>=6e-14){i++;assert(i<15);}
   Q t=0;
   for(i=0;i<s;i++){
     Q a=w[l[i]],b=w[m[i]],c=w[r[i]],x=type[i]?a+c:a+b-c;
     t+=lob(x)+lob(2*b-x)+lob(pi-2*b);
   }
   return t;
 }
};
int rev(int x,int n){int y=0;while(n--){y=2*y+(x&1); x>>=1;}return y;}
// Pick only minimal representatives under reversal and rotation.
int period(int x,int n){int r=rev(x,n),p=0;for(int t=x;;){
  if(t<x||r<x)return 0;
  t=(t>>1)|((t&1)<<(n-1));r=(r>>1)|((r&1)<<(n-1));p++;
  if(t==x)break;
 }return p;}
void cycles(int n){
 vector<Q> vals(1<<n);
 #pragma omp parallel for schedule(dynamic,256)
 for(int i=0;i<(1<<n);i++){
   int m=period(i,n);if(!m)continue;
   Chain c;c.init(i,n,0,true);vals[i]=c.value()*m;
   int r=rev(i,n);for(int k=0;k<m&&r!=i;k++)r=(r>>1)|((r&1)<<(n-1));
   if(r!=i)vals[i]*=2;
 }
 vector<Q> sums(n+1);Q tot=0;
 for(int i=0;i<(1<<n);i++)sums[__builtin_popcount(i)]+=vals[i];
 for(int j=0;j<=n;j++){tot+=sums[j];printf("%d %d %s\n",n,j,str(sums[j]).c_str());}
 fprintf(stderr,"%d %s\n",n,str(4*tot/(3.0Q*n*(1<<n))).c_str());fflush(stdout);
}
int main(int argc,char**argv){
 assert(argc>=3);tables();
 int h=atoi(argv[2]);
 if(string(argv[1])=="words"){
   assert(h==12);
   for(int i=0;i<1<<h;i++){
     Chain c;c.init(rev(i,h),h,0,true);
     for(int j=h-1;j>=0;j--)putchar('1'+((i>>j)&1));
     printf(" %s\n",str(2*c.value()/c.s).c_str());
   }
 }else if(string(argv[1])=="cycle"){
   assert(h>=1&&h<=26);
   for(int n=argc>3?atoi(argv[3]):1;n<=h;n++)cycles(n);
 }else{
   assert(string(argv[1])=="open");
   assert(h>=1&&h<=11 && argc>3);
   int d=1<<h;double b=atof(argv[3]);
   vector<Q> val(3*d*d);
   #pragma omp parallel for schedule(dynamic,8)
   for(int i=0;i<d;i++)for(int j=0;j<=i;j++)for(int k=0;k<3;k++){
     Chain c;int x=rev(i,h)+((k==2)<<h)+(j<<(h+(k!=0)));
     c.init(x,2*h+(k!=0),b,false);
     val[(i*d+j)*3+k]=val[(j*d+i)*3+k]=c.value();
   }
   for(int i=0;i<d*d;i++)printf("%s %s\n",str(val[3*i+1]-val[3*i]).c_str(),str(val[3*i+2]-val[3*i]).c_str());
 }
}
