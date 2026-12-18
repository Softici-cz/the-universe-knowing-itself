#include "common.h"
// Run an expanding window in event time. Every elapsed interval ends with
// a real expansion, including the last. Ties follow file order.
struct Stats {
    int64_t n=0,steps=0,timer=0,zeros=0;
    long double T=0,S=0,D=0,meanH=0;
    void add(double t,double d,int k,int f){
        n++;steps+=k;timer+=f;zeros+=(t==0);T+=t;S+=t*t;D+=d;if(t>0)meanH+=d/(t*t);
    }
    void dump(ostream& o){
        assert(n>0 && T>0 && S>0 && D>0 && D<=S*(1+1e-12L));
        o<<n<<','<<zeros<<','<<steps<<','<<timer<<','<<T<<','<<S<<','<<D<<','<<meanH;
    }
};
struct Clock {
    double b,stop,t0=0,t1=0,r,next_timer,d=0;
    int k=0,synthetic=0;
    RandomStream rng,poisson;
    Stats all,train,test;
    Clock(double rate,double end,uint64_t seed):b(rate),stop(end),rng(seed),poisson(seed+100000){
        r=rng.u(); next_timer=poisson.exp1()/b;
    }
    void step(double t,double delta,bool timer){
        assert(t>=t1 && delta>0 && delta<=r);
        d+=(t-t1)*(t-t1); t1=t; k++; synthetic+=timer;
        r+=delta;
        if(r>=1){
            all.add(t-t0,d,k,synthetic);
            if(t<=0.5*stop)train.add(t-t0,d,k,synthetic);
            else if(t0>=0.5*stop)test.add(t-t0,d,k,synthetic);
            t0=t; d=0; r=rng.u(); k=0;synthetic=0;
        }
    }
    inline void incoming(double t,double dist){
        while(next_timer<=t){
            step(next_timer,r*sqrt(rng.u()),true);
            next_timer+=poisson.exp1()/b;
        }
        if(dist<=r)step(t,dist,false);
    }
};
template<class T>
vector<T> load(string path,int64_t n){
    ifstream f(path,ios::binary);
    vector<T> data(n);
    f.read((char*)data.data(),n*sizeof(T));assert(f && f.peek()==EOF);
    return data;
}
int main(int argc,char** argv){
    assert(argc==6);
    string name=argv[2],base=string(argv[1])+"/"+name;
    int64_t n=stoll(argv[3]),stop=stoll(argv[4]);int seq=stoi(argv[5]);
    const auto t=load<int64_t>(base+".time",n);
    const auto pos=load<uint8_t>(base+".dist",n);
    assert(is_sorted(t.begin(),t.end())&&t.back()<=stop);
    string scenarios[]={"real","permuted","time_pixel","ppp_pixel","ppp_continuous"};
    vector<string> table(12);
    #pragma omp parallel for schedule(dynamic)
    for(int rep=0;rep<12;rep++){
      auto seed=864001ULL+2000000ULL*seq+rep*1000;
      RandomStream marks(seed),timing(seed+1),shuffleRng(seed+2);
      vector<uint8_t> perm=pos;
      for(int64_t i=n-1;i>0;i--)swap(perm[i],perm[int64_t(shuffleRng.u()*(i+1))]);
      ostringstream out;out<<setprecision(17);
      vector<Clock> clocks;
      double unit=n/double(stop);
      for(int scen=0;scen<5;scen++)
        for(int lev=0;lev<3;lev++)
          clocks.emplace_back(unit*pow(10.,lev-4),stop,seed+21+lev);
      // Negative controls use a fresh Poisson clock and positions sampled on
      // the pixel grid or its continuous counterpart. Units of time are ns.
      double ct=timing.exp1()/unit;
      for(int64_t i=0;i<n || ct<=stop;i++){
        double u=marks.u(),v=marks.u();
        double lattice=max(abs(2*int(u*180)-179),abs(2*int(v*180)-179))/180.;
        double continuous=max(abs(2*u-1),abs(2*v-1));
        if(i<n){
          for(int j=0;j<3;j++){
              clocks[j].incoming(t[i],pos[i]/180.);
              clocks[3+j].incoming(t[i],perm[i]/180.);
              clocks[6+j].incoming(t[i],lattice);
          }
        }
        if(ct<=stop){
          for(int j=0;j<3;j++){
              clocks[9+j].incoming(ct,lattice); clocks[12+j].incoming(ct,continuous);
          }
          ct+=timing.exp1()/unit;
        }
      }
      for(int j=0;j<15;j++){
        Clock& c=clocks[j]; c.incoming(stop,2);
        for(auto item:{make_pair("all",&c.all),make_pair("train",&c.train),make_pair("test",&c.test)}){
            out<<name<<','<<rep<<','<<seed<<','<<scenarios[j/3]<<','<<pow(10.,j%3-4)<<','<<c.b*1e9<<','<<item.first<<',';
            item.second->dump(out);out<<','<<(stop-c.t0)/double(stop)<<'\n';
        }
        assert(c.all.n-c.train.n-c.test.n<=1);
      }
      table[rep]=out.str();
    }
    cout<<"sequence,rep,seed,scenario,alpha,beta_hz,part,cycles,zero_cycles,jumps,extra_jumps,sum_ns,sum_sq_ns2,diag_ns2,sum_ratio_positive,tail_fraction\n";
    for(auto& line:table)cout<<line;
}
