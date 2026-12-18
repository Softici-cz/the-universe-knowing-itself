"""Generate a standalone Czech calculator. The loss grid is computed by theory.py."""
from pathlib import Path
import csv,json
ROOT=Path(__file__).resolve().parent
def read(n):
    with open(ROOT/'results'/n) as f:return list(csv.DictReader(f))
r=read('simpy.csv')
tim=lambda f:1000*sum(float(x[f]) for x in r)/(2*sum(float(x['T']) for x in r))
template=(ROOT/'template.html').read_text(encoding='utf-8')
code=template.replace('___GRID___',json.dumps([float(x['R']) for x in read('loss_curve.csv')[:61]])).replace('___EX___',json.dumps([tim(k) for k in ['D','M','S']]))
(ROOT/'Kalkulacka_R2.html').write_text(code,encoding='utf-8')
