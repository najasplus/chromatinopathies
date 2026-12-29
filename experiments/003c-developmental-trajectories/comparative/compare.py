"""One row per model, age and cell label. Run from comparative/."""
import sys
sys.path.insert(0,'../followup')
import numpy as np
from analyze import load, STAGES, weights, limits, export

MODELS=['Setd5+/-','Ash1l+/-','Kdm6b+/-','Kmt5b+/-','Wac+/-','Hnrnpu+/-',
        'Cul3+/-','Trip12+/-','Usp7+/-','Bckdk-/-','Ptchd1-/y']
FOCUS={'E14':['RG','Cortical Plate','int Progenitors','Interneurons MGE'],
       'P14':['OPCs','Oligo post-mitotic','Oligo pre-myelinated']}

def compute(age,data,target,summary,design,fit):
    g,s,b,labels,t=data
    assert set(g)==set(MODELS+['WT'])
    y=100*t/t.sum(1,keepdims=True)
    mut=g==target
    wt=g=='WT'
    if target=='Ptchd1-/y':
        assert all(s[mut]=='m')
        wt &= s=='m'
    direct=mut|wt
    common=set(b[mut])&set(b[wt])
    overlap=np.isin(b,sorted(common))
    def diff(mask):
        if not (np.any(mask&mut) and np.any(mask&wt)):
            return None
        return y[mask&mut].mean(0)-y[mask&wt].mean(0)

    if age!='P4':
        ds=[diff(np.arange(len(g))!=k) for k in np.flatnonzero(direct)]
        db=[diff(b!=v) for v in sorted(set(b[direct]))]
        assert all(v is not None for v in ds+db)
        d,f,m=diff(direct),diff(s=='f'),diff(s=='m')
        for j,label in enumerate(labels):
            row=[age,target,label]
            for arm in [wt,mut]:
                a=y[arm,j]
                row.extend([100*t[arm,j].sum()/t[arm].sum(),a.mean(),a.min(),a.max()])
            summary.append(row+[d[j],f[j] if f is not None else 'NA',m[j]]+limits(ds,j)+limits(db,j))

    def estimate(mask):
        w=weights(g[mask],s[mask],b[mask],target)
        return None if w is None else w@y[mask]
    for model,mask in [('direct',direct),('all',np.ones(len(g),bool))]:
        point=estimate(mask)
        dropb=[estimate(mask&(b!=v)) for v in sorted(set(b[mask]))]
        dropg=[estimate(mask&(g!=v)) for v in sorted(set(g[mask])-{target,'WT'})]
        design.append([age,target,model,mut.sum(),wt.sum(),len(common),(mut&overlap).sum(),
                       (wt&overlap).sum(),mask.sum(),point is not None,len(dropb),
                       sum(v is None for v in dropb),len(dropg),sum(v is None for v in dropg)])
        if point is not None and age!='P4':
            for j,label in enumerate(labels):
                fit.append([age,target,model,label,point[j]]+limits(dropb,j)+limits(dropg,j))

if __name__=='__main__':
    summary,design,fit=[],[],[]
    for age in STAGES:
        data=load(age)
        for target in MODELS:
            compute(age,data,target,summary,design,fit)
    export('composition','stage genotype label WT_pooled WT_mean WT_min WT_max mutant_pooled mutant_mean mutant_min mutant_max delta female_delta male_delta drop_sample_min drop_sample_max drop_batch_min drop_batch_max',summary)
    export('design','stage genotype model mutant_n WT_n shared_batches mutant_shared WT_shared samples estimable batches batch_deletions_lost other_models model_deletions_lost',design)
    export('adjusted','stage genotype model label delta drop_batch_min drop_batch_max drop_model_min drop_model_max',fit)
