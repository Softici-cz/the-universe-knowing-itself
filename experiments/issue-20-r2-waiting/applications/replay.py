from pathlib import Path
import subprocess as sp,sys,json
root=Path(__file__).resolve().parent
cache=Path(sys.argv[1]).resolve()
for i,row in enumerate(json.loads((root/'results/sources.json').read_text())):
    name=row['name']
    with (root/f'results/{name}.csv').open('w') as f:
        sp.run([str(cache/'replay'),str(cache),name,str(row['kept']),str(row['time_ns']),str(i)],stdout=f,check=True)
    print(name,'OK',flush=True)
