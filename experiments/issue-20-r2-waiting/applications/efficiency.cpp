#include "common.h"
// Independent streams for radii, event positions, waiting times, and logger.
int main(){
    constexpr int n=100000;
    vector<string> table(1000);
    #pragma omp parallel for schedule(dynamic)
    for(int rep=0;rep<1000;rep++){
        auto seed=400500600ULL+rep*10;
        RandomStream start(seed),position(seed+1),ticks(seed+2),logs(seed+3);
        long double T=0,S=0,D=0,M=0;
        int n1=0,n2=0;
        for(int i=0;i<n;i++){
            double r=start.u(),t=0,wt=0;
            while(r<1){
                double dt=ticks.exp1()/(5.+50000.*r*r);
                t+=dt;D+=dt*dt;wt+=dt;n1++;
                double x=fabs(2*position.u()-1),y=fabs(2*position.u()-1);
                r+=r*max(x,y);
                if(r>=1||logs.u()>=.1){M+=wt*wt;wt=0;n2++;}
            }
            T+=t;S+=t*t;
        }
        assert(D<=M && M<=S && n2<=n1);
        ostringstream s;
        s<<setprecision(17)<<rep<<','<<seed<<','<<n<<','<<n1<<','<<n2<<','<<T<<','<<S<<','<<D<<','<<M<<'\n';
        table[rep]=s.str();
    }
    cout<<"rep,seed,n,total_steps,logged_steps,T,S,D,M\n";
    for(auto& row:table)cout<<row;
}
