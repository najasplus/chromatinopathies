"""Independent validation of composition and estimability from categorical observation fields."""
import json, csv, numpy as np
from collections import Counter
from pathlib import Path
src=Path('../../cache')
dest=Path('independent.tmp')
def calculate(y,g,s,b,mut):
    # Partial out fixed effects on the indicator of the comparison genotype.
    # Include WT implicitly in batch columns, plus all nuisance genotype indicators.
    x=(g==mut).astype(float)
    nuisance=np.stack([b==v for v in sorted(set(b))]+[(s=='M')]+[g==v for v in sorted(set(g)-{'WT',mut})],axis=1).astype(float)
    # SVD and residualization of target indicator only, not a row-space solve.
    U,S,V=np.linalg.svd(nuisance,full_matrices=False)
    col=U[:,S>1e-10]
    r=x-col@(col.T@x)
    return r@y/(r@r) if np.linalg.norm(r)>1e-8 else [None]*y.shape[1]

def run(age,wr):
    data=json.loads((src/f'obs_{age}/columns.json').read_text())
    labels=sorted(set(data['final_annotation_merged']))
    samples={}
    groups={}
    for i,ident in enumerate(data['sample']):
        group=tuple(data[k][i] for k in ('genotype','sex','orig.ident'))
        assert groups.setdefault(ident,group)==group
        samples.setdefault(ident,Counter())[data['final_annotation_merged'][i]]+=1
    assert len(samples)=={'E14':72,'P14':74}[age]
    g,s,b=np.array(list(groups.values())).T
    y=np.array([[100.0*c[v]/sum(c.values()) for v in labels] for c in samples.values()])
    assert np.allclose(y.sum(1),100.0)
    for mut in sorted(set(g)-{'WT'}):
        ok=(g==mut)|(g=='WT')
        if mut.startswith('Ptchd1'):
            ok &= (s=='M')
        assert (ok & (g=='WT')).any() and (ok & (g==mut)).any()
        delta=y[ok&(g==mut)].mean(0)-y[ok&(g=='WT')].mean(0)
        allest=calculate(y,g,s,b,mut)
        direct=calculate(y[ok],g[ok],s[ok],b[ok],mut)
        for j,label in enumerate(labels):
            wr.writerow([age,mut,label,delta[j],allest[j],direct[j]])
if __name__=='__main__':
    with dest.open('w') as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow(['age','mut','label','delta','all','direct'])
        for age in ['E14','P14']:
            run(age,wr)
