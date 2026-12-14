"""Spuštění ze složky kolo-10. Soubory mají kódování UTF-8."""
import csv
import hashlib
from pathlib import Path
from math import asinh, sqrt, pi, log
import numpy as np

def rng(i):
    for line in Path('plan/otisky.sha256').read_text().splitlines():
        h,p=line.split('  ')
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
    s=int(Path('test/seed.txt').read_text().strip(),16)
    return np.random.default_rng(np.random.SeedSequence(s).spawn(3)[i])

def save(name,rows):
    root=Path('vystupy')
    root.mkdir(exist_ok=True)
    file=root/(name+'.csv')
    with file.open('w',encoding='utf-8',newline='') as f:
        csvout=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        csvout.writeheader()
        csvout.writerows(rows)

C=pi/4+log(2+sqrt(3))/(2*sqrt(3))
L=asinh(1)/sqrt(2)
D=(13-15*L)/8
B=2*C-1-(pi+L)/3
D11=21*D/16-1/8
T=B/(C-1)
def dd(d):
    assert d>=3 and d%2==1
    v=1-L
    for j in range(3,d,2):
        v=1-j*v/(j-1)
    return v
def w(n):
    v=1.
    for i in range(n):
        v*=((2*i+1)*(2*i+2))/((4*i+3)*(4*i+5))
    return v
def aa(n):
    return dd(4*n+3)*w(n)
