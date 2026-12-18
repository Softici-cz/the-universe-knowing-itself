#include "common.h"
// Lindley's recursion, one server, FIFO, no vacations or setup.
int main(){
    vector<string> result(40);
    constexpr double beta=5.,a=50000.,load=.75;
    const double mu=atan(sqrt(a/beta))/(sqrt(a*beta)*(2*log(2.)-1)),arrivals=load/mu;
    #pragma omp parallel for schedule(dynamic)
    for(int rep=0;rep<40;rep++){
        auto seed=1728900ULL+rep*3;
        RandomStream gap(seed),step(seed+1),res(seed+2);
        double w=0;
        long double sum=0,t1=0,t2=0,d=0,incoming=0;
        const int n=1000000,warm=100000;
        for(int i=-warm;i<n;i++){
            double t=0,r=step.u(),diag=0;
            while(r<1){
                double tau=res.exp1()/(beta+a*r*r);t+=tau;diag+=tau*tau;
                r*=1.+sqrt(step.u());
            }
            double gi=gap.exp1()/arrivals;
            if(i>=0){sum+=w;t1+=t;t2+=t*t;d+=diag;incoming+=gi;}
            w=max(0.,w+t-gi);
        }
        ostringstream s;
        s<<setprecision(17)<<rep<<','<<seed<<','<<n<<','<<warm<<','<<mu<<','<<arrivals<<','<<sum/n<<','<<t1/n<<','<<t2/n<<','<<d/n<<','<<t1/incoming<<'\n';
        result[rep]=s.str();
    }
    cout<<"rep,seed,n,warm,ET_model,lambda,wait_s,ET,ET2,ED,rho_sample\n";
    for(auto& z:result)cout<<z;
}
