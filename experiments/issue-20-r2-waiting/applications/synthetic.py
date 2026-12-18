from pathlib import Path
import json,sys,subprocess
root=Path(__file__).resolve().parent
pieces=[]
for v in json.loads((root/'reference/spec.json').read_text())['models'][0]['variants']:
    pieces.append(' '.join(map(str,[v['id'],v['a'],v['sat']/16,v['l']*v['p'],len(v['terms'])]+[i for k,b in v['terms'] for i in [k*v['p'],b]])))
for file,args in [('synthetic',[]),('clock',['clock'])]:
    with (root/('results/'+file+'.csv')).open('w') as f:
        subprocess.run([str(Path(sys.argv[1]).resolve()/'synthetic'),*args],input='\n'.join(pieces),text=True,stdout=f,check=True)
