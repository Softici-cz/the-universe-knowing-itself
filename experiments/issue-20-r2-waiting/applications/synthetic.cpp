#include "common.h"
struct Law {
    string name;double a,theta;
    int pl;vector<pair<int,double>> coeff;
};
struct Row {
    long double T=0,S=0,Ss=0,D=0,DD=0,DS=0,H=0;
    int steps=0;
    void add(double t,double d,int n){
        double s=t*t;
        T+=t;S+=s;D+=d;steps+=n;H+=d/s;DD+=d*d;Ss+=s*s;DS+=s*d;
    }
};
struct Case {
    string name;
    int law;double alpha=1e-4;int type=0;
};
constexpr array<double,4> rates{0,0.05,0.1,0.2};
inline double ipow(double r,int n){
    double p=1;while(n){if(n%2)p*=r;n/=2;if(n)r*=r;}return p;
}
// Times are in units of 1/beta. The auxiliary trigger and spatial trigger add.
// The observer always sees the end of the cycle but may miss interior changes.
inline void sample(const Case &sc,const Law& l,RandomStream &rng, RandomStream &logging,array<Row,4> &dest){
    double r=rng.u();
    if(sc.type==3)r=sqrt(r);
    if(sc.type==4)r=1-sqrt(1-r);
    double t=0;
    array<double,4> block{},diag{};
    array<int,4> steps{};
    for(int k=0;r<1;k++){
        assert(k<500);
        double h=r*r/sc.alpha,q0=1+h,q=q0;
        double weights[12];
        int i=0;
        for(auto [m,b]:l.coeff){weights[i++]=b*ipow(r,m)*h; q+=weights[i-1];}
        if(sc.type==1)q=max(1.,h);
        double tau=rng.exp1()/(sc.type==5?max(1.,q-1):q);t+=tau;
        double u=rng.u(),z=sqrt(u);
        if(!l.coeff.empty()){
            double pick=rng.u()*q-q0;
            if(pick>0){
                int j=0;
                while(j+1<i && pick>weights[j]){pick-=weights[j];j++;}
                z=pow(u,1./(2+l.coeff[j].first));
            }
        }
        double delta=r*z;
        if(l.theta>0)delta/=1+l.theta*ipow(delta,l.pl);
        if(sc.type==2)delta/=2;
        r+=delta;
        double mark=logging.u();
        for(int p=0;p<4;p++){
            block[p]+=tau;
            if(r>=1||mark>=rates[p]){
                steps[p]++; diag[p]+=block[p]*block[p];block[p]=0;
            }
        }
    }
    for(int p=0;p<4;p++){
        assert(diag[p]>0 && diag[p]<=t*t*(1+1e-11) && steps[p]>=1);
        if(p>0)assert(diag[p]>=diag[p-1]*(1-1e-11)&&steps[p]<=steps[p-1]);
        dest[p].add(t,diag[p],steps[p]);
    }
}
int main(int argc,char** argv){
    vector<Law> laws{{"uniform",1.,0.,0,{}}};
    for(int i=1;i<=6;i++){
        Law r;int n;cin>>r.name>>r.a>>r.theta>>r.pl>>n;
        assert(cin && n>0 && n<=12);
        for(int j=0;j<n;j++){
            int m,b;cin>>m>>b;assert(cin&&b>0);
            r.coeff.emplace_back(m,b/((1+m)*r.a));
        }
        laws.push_back(r);
    }
    if(argc==2 && string(argv[1])=="clock"){
        vector<string> tables(6*2*120);
        #pragma omp parallel for schedule(dynamic)
        for(int k=0;k<int(tables.size());k++){
            int li=k/240+1,cl=(k/120)%2,rep=k%120;
            auto& law=laws[li];
            auto seed=70000003ULL+2*k;
            RandomStream rng(seed),obs(seed+1);
            Case sc={law.name,li,0.001,cl?5:0};
            array<Row,4> rows{};
            for(int j=0;j<100000;j++)sample(sc,law,rng,obs,rows);
            auto &z=rows[0];ostringstream line;
            line<<setprecision(17)<<law.name<<','<<cl<<','<<(rep<20?"train":"test")<<','<<rep<<','<<seed<<",100000,"<<z.steps<<','<<z.T<<','<<z.S<<','<<z.D<<','<<z.H<<'\n';
            tables[k]=line.str();
        }
        cout<<"law,maxclock,part,rep,seed,n,steps,T,S,D,sumH\n";
        for(auto& line:tables)cout<<line;
        return 0;
    }
    vector<Case> models;
    for(int k=0;k<=6;k++)models.push_back({laws[k].name,k});
    models.push_back({"max_clock",0,1e-4,1});
    models.push_back({"half_jump",0,1e-4,2});
    models.push_back({"uniform_area",0,1e-4,3});
    models.push_back({"triangular",0,1e-4,4});
    for(double a:{1e-2,1e-3,1e-5,1e-6})models.push_back({"uniform",0,a});
    vector<string> tables(models.size()*100);
    #pragma omp parallel for schedule(dynamic)
    for(int k=0;k<int(tables.size());k++){
        const Case &sc=models[k/100];const auto&law=laws[sc.law];
        auto seed=610292024ULL+k*2;
        RandomStream rng(seed),observer(seed+1);
        ostringstream lines;lines<<setprecision(17);
        for(int sub=0;sub<10;sub++){
            array<Row,4> result{};
            for(int i=0;i<10000;i++)sample(sc,law,rng,observer,result);
            for(int p=0;p<4;p++){
                const auto& z=result[p];
                lines<<sc.name<<','<<sc.alpha<<','<<k%100<<','<<sub<<','<<seed<<','<<rates[p]<<",10000,"<<z.steps<<','<<z.T<<','<<z.S<<','<<z.D<<','<<z.Ss<<','<<z.DD<<','<<z.DS<<','<<z.H<<'\n';
            }
        }
        tables[k]=lines.str();
    }
    cout<<"law,alpha,rep,sub,seed,p,n,steps,T,S,D,SS,DD,DS,sumH\n";
    for(auto& lines:tables)cout<<lines;
}
