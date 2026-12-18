"""Reproduce the R2 study from archived intermediate results, or recompute all experiments."""
import argparse,sys,subprocess,hashlib,os
from pathlib import Path
base=Path(__file__).resolve().parent
def verify(name):
    for line in (base/name).read_text().splitlines():
        expected,file=line.split('  ',1)
        got=hashlib.sha256((base/file).read_bytes()).hexdigest()
        if got!=expected:raise RuntimeError('File mismatch '+file)
    print(name,'OK',flush=True)
def run(*args,stdout=None):
    cmd=list(map(str,args))
    print('>',*cmd,flush=True)
    subprocess.run(cmd,cwd=base,check=True,stdout=stdout)
def script(name,*args):
    run(sys.executable,'-B',name+'.py',*args)
if __name__=='__main__':
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):raise RuntimeError('Enable Python assertions')
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--cache',type=Path,default=base/'cache')
    for s in ['full','integrity','simulations','camera','pdf']:a.add_argument('--'+s,action='store_true')
    opt=a.parse_args()
    cache=opt.cache.resolve()
    os.environ.setdefault('OMP_NUM_THREADS','5')
    os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
    if opt.integrity:verify('SHA256SUMS')
    for prefix in ['plan','followup','efficiency']:verify(prefix+'.sha256')
    script('theory')
    if opt.simulations or opt.camera or opt.full:cache.mkdir(exist_ok=True,parents=True)
    def build(stem):
        run('g++','-std=c++17','-O3','-fopenmp',stem+'.cpp','-o',cache/stem)
    if opt.full or opt.simulations:
        for stem in ['synthetic','queue','efficiency']:
            build(stem)
            if stem=='synthetic':script('synthetic',cache)
            else:
                with (base/'results'/(stem+'.csv')).open('w') as f:run(cache/stem,stdout=f)
        script('independent')
    if opt.full or opt.camera:
        script('data',cache)
        build('replay')
        script('replay',cache)
    for name in ['stats','compare','calculator']:script(name)
    if opt.full or opt.pdf:script('report')
    print('OK')
