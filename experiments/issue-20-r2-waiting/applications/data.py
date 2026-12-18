"""Read the authors' original files. No third-party data are redistributed."""
from pathlib import Path
import numpy as np
import sys, zipfile, hashlib, json
from urllib.request import urlopen
import pandas as pd
ROOT=Path(__file__).resolve().parent
DIR=ROOT/'results'
HASH={'shapes_rotation':'56aade6bf53dcf73e8fe40905ccac8385cd7606bc9a85103bf2c9f9045117551',
      'shapes_translation':'83f46d6906a1d43ebda80e744b67ea221d5d183a6d82a875ec9297e1c5faac6f'}
URL='https://rpg.ifi.uzh.ch/datasets/davis/'
def prepare(folder,name):
    folder.mkdir(exist_ok=True,parents=True)
    file=folder/(name+'.zip')
    if not file.exists():
        with urlopen(URL+file.name,timeout=140) as s:raw=s.read()
        if hashlib.sha256(raw).hexdigest()!=HASH[name]:raise ValueError('Unexpected file content')
        file.write_bytes(raw)
    with file.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==HASH[name]
    ts=[];dist=[];n=0;bad=0;first=np.inf;last=-np.inf
    with zipfile.ZipFile(file) as z, z.open('events.txt') as f:
        for v in pd.read_csv(f,sep=' ',header=None,names=['t','x','y','s'],dtype={'t':'float64','x':'int32','y':'int32','s':'int32'},chunksize=1000000,float_precision='round_trip'):
            n+=len(v)
            t=np.rint(v.t.to_numpy()*1e9).astype('int64')
            bad+=np.sum(t[1:]<t[:-1])+int(t[0]<last)
            first=min(first,t.min());last=max(last,t.max())
            assert v.x.between(0,239).all() and v.y.between(0,179).all()
            d=np.maximum(abs(2*v.x.to_numpy()-239),abs(2*v.y.to_numpy()-179))
            ix=d<180
            ts.append(t[ix]);dist.append(d[ix].astype('uint8'))
    t=np.concatenate(ts);d=np.concatenate(dist);m=len(t)
    if np.any(t[1:]<t[:-1]):
        order=np.argsort(t,kind='stable')
        t=t[order];d=d[order]
    assert first>=0 and last>first and d.min()>0 and d.max()<180
    t=t-first
    t.astype('<i8').tofile(folder/(name+'.time'))
    d.tofile(folder/(name+'.dist'))
    rec=dict(name=name,url=URL+file.name,sha256=HASH[name],rows=n,kept=m,first_ns=int(first),last_ns=int(last),
             time_ns=int(last-first),backward=int(bad),ties=int((t[1:]==t[:-1]).sum()),rate_hz=m*1e9/(last-first))
    print(rec, flush=True)
    return rec
if __name__=='__main__':
    data=[prepare(Path(sys.argv[1]),n) for n in HASH]
    (DIR/'sources.json').write_text(json.dumps(data,indent=2)+'\n')
