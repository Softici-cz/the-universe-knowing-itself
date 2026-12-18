"""SimPy implementation of two competing clocks with one exponential timeout per source.
A new pair is sampled on every state change. Losing events have no callback.
Windows are actual 2D coordinate samples; the logger has a separate random stream.
"""
import math, random, json, statistics, csv
from pathlib import Path
import simpy
from concurrent.futures import ProcessPoolExecutor
ROOT=Path(__file__).resolve().parent
def run(rep):
    seed=2891133+rep*10
    init=random.Random(seed)
    timing=random.Random(seed+1)
    point=random.Random(seed+2)
    seen=random.Random(seed+3)
    env=simpy.Environment()
    a=50000;beta=5;N=60000
    def advance():
        T,D,M,S,k=0.,0.,0.,0.,0
        for _ in range(N):
            r=init.random()
            start=prev=last=env.now
            while r<1.:
                f=env.timeout(timing.expovariate(beta))
                g=env.timeout(timing.expovariate(a*r*r))
                yield f | g
                x,y=point.uniform(-r,r),point.uniform(-r,r)
                r+=max(abs(x),abs(y))
                k+=1
                D+=(env.now-prev)**2
                prev=env.now
                if r>=1 or seen.random()>=.1:
                    M+=(env.now-last)**2
                    last=env.now
            z=env.now-start
            S+=z*z
            T+=z
        return [T,D,M,S,k]
    T,D,M,S,k=env.run(until=env.process(advance()))
    return dict(block=rep,seed=seed,n=N,beta=beta,a=a,T=T,D=D,M=M,S=S,k=k,R=D/S,R10=M/S,wait_to_next=D/(2*T),wait_to_end=S/(2*T))
if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool:
        rows=list(pool.map(run,range(20)))
    with (ROOT/'results/simpy.csv').open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0]);out.writeheader();out.writerows(rows)
    print(sum(z['n'] for z in rows),sum(z['D'] for z in rows)/sum(z['S'] for z in rows),sum(z['M'] for z in rows)/sum(z['S'] for z in rows))
