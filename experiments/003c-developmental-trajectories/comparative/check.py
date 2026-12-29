import csv, sys
from pathlib import Path
from compare import FOCUS, MODELS
import xml.etree.ElementTree as ET

def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f,delimiter='\t'))

def validate(path):
    base={(r['stage'],r['genotype'],r['label']):r for r in rows('composition.tsv')}
    adj={(r['stage'],r['genotype'],r['label'],r['model']):r for r in rows('adjusted.tsv')}
    ref=rows(path)
    assert len(base)==len(ref)==418
    assert len(adj)==712
    assert len(set((r['age'],r['mut'],r['label']) for r in ref))==len(ref)
    for r in ref:
        k=r['age'],r['mut'],r['label']
        assert abs(float(base[k]['delta'])-float(r['delta']))<=5.01e-6
        for model in ['direct','all']:
            a=adj.get((*k,model))
            assert bool(a)==bool(r[model])
            if a:
                assert abs(float(a['delta'])-float(r[model]))<=5.01e-6
    print('Independent SVD check passed for 418 means, 418 all-model fits and 294 direct fits, plus 124 nonestimable results.')
    for file in ['composition','adjusted','design']:
        original=rows('../followup/'+file+'.tsv')
        current=[r for r in rows(file+'.tsv') if r['genotype']=='Setd5+/-']
        assert len(original)==len(current)
        for old,new in zip(original,current,strict=True):
            for col,v in old.items():
                assert new[col.replace('Het_', 'mutant_')]==v,(file,col)
    print('Setd5 replay matched every prior output field.')
    for age in FOCUS:
        for m in MODELS:
            subset=[v for k,v in base.items() if k[:2]==(age,m)]
            assert abs(sum(float(r['delta']) for r in subset))<0.0002
            assert all((r['female_delta']=='NA')==(m=='Ptchd1-/y') for r in subset)
    assert len(rows('design.tsv'))==66
    assert not any(k[0]=='P4' for k in list(base)+list(adj))
    assert len(ET.parse('comparison.svg').findall('.//{*}rect'))>=77
    print('Sex, compositional sums, P4 exclusion, design dimensions and SVG checks passed.')

if __name__=='__main__':
    validate(sys.argv[1] if len(sys.argv)>1 else 'independent.tmp')
