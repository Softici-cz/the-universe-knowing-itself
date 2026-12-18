"""Generate formal random jump models only. A reproducible sampling without replacement."""
import random,json
from pathlib import Path
out=Path(__file__).resolve().parent
seed=0xF348913
rng=random.Random(seed)
models=[]
for i,d in enumerate(range(2,12),1):
    case='F%02d'%i
    norms=rng.sample([4,6,8,10,12,14,16,18],6)
    central=rng.sample(range(1,13),6)
    saturation=rng.sample(range(1,17),6)
    rules=[]
    for j in range(6):
        powers=sorted(rng.sample(range(1,8),rng.randrange(2,6)))
        coeffs=[rng.randrange(1,15) for k in powers]
        rules.append(dict(id=case+'.'+str(j),p=norms[j],a=central[j],
                          terms=list(zip(powers,coeffs)),sat=saturation[j],l=rng.randrange(1,5)))
    models.append(dict(id=case,d=d,variants=rules))
(out/'spec.json').write_text(json.dumps(dict(seed=seed,models=models,rejected=[]),indent=2)+'\n')
