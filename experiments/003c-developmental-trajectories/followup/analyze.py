"""Exploratory equal-sample comparisons. Never export sample keys."""
import csv, json, hashlib, itertools
from collections import Counter
from pathlib import Path
import numpy as np
import openpyxl

ROOT=Path('../../cache')
MUT='Setd5+/-'
STAGES={'E14':('Forebrain; e14.5','E14.5','Forebrain',8,66969),
        'P4':('CTX (L); P4','P4','CTX-HC',9,56260),
        'P14':('CTX (L); P14','P14','CTX-HC',10,59974)}

def export(name,header,rows):
    with open(name+'.tsv','w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        for row in rows:
            assert len(row)==len(header.split())
            out.writerow([round(x,5) if isinstance(x,float) else x for x in row])

def load(age):
    tissue,stage,region,i,total=STAGES[age]
    with open('../snapshot.tsv') as f:
        expected=next(r['sha256'] for r in csv.DictReader(f,delimiter='\t') if r['id']=='samples')
    file=ROOT/'samples/body'
    assert hashlib.sha256(file.read_bytes()).hexdigest()==expected
    with file.open('rb') as f:
        rows=[r for r in openpyxl.load_workbook(f,read_only=True).active.values if r[2]==tissue and r[7] is None]
    meta={r[6]+'_'+r[5].split('_')[0]:r for r in rows}
    assert len(meta)==len(rows)==len(set(r[0] for r in rows))
    obs=json.loads((ROOT/('obs_'+age)/'columns.json').read_text())
    assert all(len(v)==total for v in obs.values()) and set(obs['sample'])==set(meta)
    assert set(obs['timepoint'])=={stage} and set(obs['tissue'])=={region}
    keys=sorted(meta)
    labels=sorted(set(obs['final_annotation_merged']))
    tab=np.zeros((len(keys),len(labels)),int)
    index={k:j for j,k in enumerate(keys)}
    for k,g,sex,h,b,label in zip(*(obs[x] for x in ['sample','genotype','sex','Used_Hash','orig.ident','final_annotation_merged']),strict=True):
        row=meta[k]
        assert row[6]==b and h==row[5]
        assert row[1].replace('C57BL6/J','WT').replace('Ptchd1 -','Ptchd1-')==g+'; '+sex.lower()
        tab[index[k],labels.index(label)]+=1
    group,sex,batch=map(np.array,zip(*[(meta[k][1].split(';')[0].replace('C57BL6/J','WT').replace(' ',''),meta[k][1][-1],meta[k][6]) for k in keys]))
    with open(ROOT/f'1_T{i},.tsv') as f:
        data=list(csv.reader(f,delimiter='\t'))[1:]
        published={(g,l):int(n) for g,l,n in data}
    assert len(published)==len(data) and set(published)<=set(itertools.product(group,labels))
    mismatch=[]
    for g in sorted(set(group)):
        got=tab[group==g].sum(0)
        assert all((g,l) in published or got[j]==0 for j,l in enumerate(labels))
        ref=np.array([published.get((g,l),0) for l in labels])
        if np.any(got!=ref):
            mismatch.append(g)
            assert age=='P4' and g=='Kmt5b+/-'
            candidates=[p for p in itertools.combinations(np.where(group==g)[0],2) if np.array_equal(tab[list(p)].sum(0),got-ref)]
            assert len(candidates)==1
            pair=list(candidates[0])
            assert len(set(batch[pair]))==1
            print('P4 unique pair, same multiplex, counts',sorted(tab[pair].sum(1)))
    assert bool(mismatch)==(age=='P4')
    print(stage,len(keys),'samples',total,'nuclei',len(data),'cells in table, discordant groups',mismatch)
    return group,sex,batch,labels,tab

def weights(g,s,b,target=MUT):
    # Solve X.T w = c. If this has no solution, c is not estimable.
    groups=sorted(set(g))
    if not {target,'WT'}<=set(groups):
        return None
    X=np.column_stack([g==v for v in groups]+[s=='m']+[b==v for v in sorted(set(b))]).astype(float)
    c=np.zeros(X.shape[1])
    c[groups.index(target)]=1
    c[groups.index('WT')]=-1
    w=np.linalg.lstsq(X.T,c,rcond=None)[0]
    if np.max(np.abs(X.T@w-c))>1e-9:
        return None
    return w

def adjusted(g,s,b,y,mask):
    w=weights(g[mask],s[mask],b[mask])
    return None if w is None else w@y[mask]

def limits(vals,j):
    valid=[v[j] for v in vals if v is not None]
    return [min(valid),max(valid)] if valid else ['NA','NA']

def calc(age,group,sex,batch,labels,tab,summary,design,fit):
    y=100*tab/tab.sum(1,keepdims=True)
    direct=np.isin(group,[MUT,'WT'])
    def delta(mask):
        return y[mask&(group==MUT)].mean(0)-y[mask&(group=='WT')].mean(0)
    if age!='P4':
        by_sample=[delta(np.arange(len(group))!=i) for i in np.where(direct)[0]]
        by_batch=[delta(batch!=b) for b in sorted(set(batch[direct]))]
        for j,label in enumerate(labels):
            row=[age,label]
            for g in ('WT',MUT):
                v=y[group==g,j]
                row.extend([100*tab[group==g,j].sum()/tab[group==g].sum(),v.mean(),v.min(),v.max()])
            summary.append(row+[delta(direct)[j],delta(sex=='f')[j],delta(sex=='m')[j]]+
                           limits(by_sample,j)+limits(by_batch,j))
    for model,mask in [('direct',direct),('all',np.ones(len(group),bool))]:
        point=adjusted(group,sex,batch,y,mask)
        dropb=[adjusted(group,sex,batch,y,mask&(batch!=b)) for b in sorted(set(batch[mask]))]
        dropg=[adjusted(group,sex,batch,y,mask&(group!=g)) for g in sorted(set(group[mask])-{MUT,'WT'})]
        design.append([age,model,int(mask.sum()),point is not None,len(dropb),
                       sum(v is None for v in dropb),len(dropg),sum(v is None for v in dropg)])
        if point is None or age=='P4':
            continue
        for j,label in enumerate(labels):
            fit.append([age,model,label,point[j]]+limits(dropb,j)+limits(dropg,j))

if __name__=='__main__':
    summary,design,fit=[],[],[]
    for age in STAGES:
        calc(age,*load(age),summary,design,fit)
    export('composition','stage label WT_pooled WT_mean WT_min WT_max Het_pooled Het_mean Het_min Het_max delta female_delta male_delta drop_sample_min drop_sample_max drop_batch_min drop_batch_max',summary)
    export('design','stage model samples estimable batches batch_deletions_lost other_models model_deletions_lost',design)
    export('adjusted','stage model label delta drop_batch_min drop_batch_max drop_model_min drop_model_max',fit)
