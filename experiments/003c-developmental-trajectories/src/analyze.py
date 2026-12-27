"""Descriptive analysis of published aggregates. No sample identifiers exported."""
import csv, gzip, hashlib, json, math, re, statistics as st
from collections import Counter, defaultdict
from pathlib import Path
import openpyxl

cache = Path('../cache')
cfg = json.loads(Path('config.yaml').read_text())
ages = list(cfg['calibration'])
models = sorted(p.stem[2:] for p in cache.glob('2_*.tsv'))
assert len(models)==11 and 'Setd5' in models

def write(name, header, rows):
    with open(f'results/{name}.tsv','w') as f:
        out = csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)

def read(path):
    with open(path) as f:
        yield from csv.DictReader(f, delimiter='\t')

def verify():
    hashes = {r['id']:r['sha256'] for r in read('snapshot.tsv')}
    for k in cfg['inputs']:
        if hashlib.sha256((cache/k/'body').read_bytes()).hexdigest()!=hashes[k]:
            raise ValueError(k)
    xml = (cache/'xml/body').read_text()
    for k in ('aws','awsFig','awsInfo'):
        assert hashlib.md5((cache/k/'body').read_bytes()).hexdigest() in xml

def coverage():
    features = {}
    for r in read(cache/'features/body'):
        fields = r['sequence'],r['multiplexed_sample']
        assert features.setdefault(r['id'],fields)==fields
    soft = gzip.open(cache/'soft/body','rt').read()
    batches = re.findall(r'!Sample_title = GEX counts of multiplex (\w+)',soft)
    assert len(set(batches))==len(batches)==45
    with open(cache/'samples/body','rb') as f:
        rows = list(openpyxl.load_workbook(f, read_only=True).active.values)[1:]
    groups = defaultdict(list)
    seen = set()
    for r in rows:
        if not any(r) or r[7] is True:
            continue
        assert r[7] is None
        batch = r[6]
        key = 'HTO_'+batch+'_'+r[5][1]
        assert batch in batches and key not in seen
        assert features[key]==(r[5].split('_')[-1],'; '.join(map(str,r[:3])))
        seen.add(key)
        g,sex=r[1].split('; ')
        age = {'Forebrain; e14.5':'E14.5','CTX (L); P4':'P4',
               'CTX (L); P14':'P14','Cerebellum; P4':'CB_P4'}[r[2]]
        groups[age,g.replace('C57BL6/J','WT').replace(' ','')].append((r[0],sex,batch))
    assert seen==set(features) and len(seen)==251
    print('retained',len(seen),'distinct IDs',len({r[0] for group in groups.values() for r in group}))
    out=[]
    for (age,g),rows in sorted(groups.items()):
        wt=groups[age,'WT']
        shared={r[2] for r in rows}&{r[2] for r in wt}
        assert len(rows)==len(set(r[0] for r in rows))
        out.append([age,g,len(rows),sum(r[1]=='f' for r in rows),sum(r[1]=='m' for r in rows),
                    len(shared),sum(r[2] in shared for r in rows),sum(r[2] in shared for r in wt)])
    gate=[]
    for age,g,n,f,m,b,x,y in out:
        if g=='Setd5+/-' and age!='CB_P4':
            gate.append([age,b,x,y,'blocked' if min(x,y)<3 else 'requires further checks'])
    write('gate_log','stage shared_batches Setd5_in_shared WT_in_shared primary_matrix',gate)
    write('coverage','stage genotype samples female male shared_batches_vs_WT samples_in_shared WT_in_shared',out)

def composition():
    totals, out=[],[]
    for i,age in enumerate(ages,8):
        data = {}
        sums = Counter()
        for row in read(cache/f'1_T{i},.tsv'):
            g,label,n=row.values()
            assert (g,label) not in data
            data[g,label]=int(n)
            sums[g]+=int(n)
        total=sum(sums.values())
        expected=cfg['calibration'][age]
        status='pass' if expected==total else 'quarantine'
        totals.append([age,expected,total,total-expected,status])
        if status!='pass' or age=='CB_P4':
            continue
        for (g,label),n in sorted(data.items()):
            wt=data.get(('WT',label))
            pct=100*n/sums[g]
            out.append([age,g,label,n,sums[g],round(pct,4),
                        'NA' if wt is None else round(pct-100*wt/sums['WT'],4)])
    write('source_reproduction','stage article table1 delta status',totals)
    write('composition','stage genotype label n denominator percent delta_pp_vs_WT',out)

def rg():
    effects={}
    panel=[]
    for model in models:
        with open(cache/f'2_{model}.tsv') as f:
            assert f.readline().strip().lower()==model.lower()
            rows=csv.DictReader(f, delimiter='\t')
            d={}
            for r in rows:
                gene=r['']
                assert gene and gene not in d
                d[gene]=r
        effects[model]=d
        for gene in cfg['genes']:
            panel.append([model,gene]+[d.get(gene,{}).get(k) or 'NA' for k in
                          ['baseMean','log2FoldChange','lfcSE','pvalue','padj']])
    common=sorted(set.intersection(*(set(d) for d in effects.values())))
    assert len(common)>10000
    out=[]
    vectors={}
    for model,d in effects.items():
        v=[float(d[g]['log2FoldChange']) for g in common]
        assert all(map(math.isfinite,v))
        vectors[model]=v
        out.append([model,len(d),len(v),sum(d[g]['padj'] in ('','NA') for g in common),st.median(map(abs,v)),math.sqrt(st.mean(x*x for x in v)),
                    math.sqrt(st.mean(float(d[g]['lfcSE'])**2 for g in common)),
                    min(float(d[g]['padj']) for g in common if d[g]['padj'] not in ('','NA'))])
    write('rg1','model reported shared missing_padj median_abs_log2FC rms_log2FC rms_SE min_padj Pearson_vs_Setd5',
          [r+[st.correlation(vectors[r[0]],vectors['Setd5'])] for r in out])
    write('rg1_panel','model gene baseMean log2FC SE p padj',panel)

def selective():
    out, pathways=[],[]
    for i in [3,4,5]:
        for model in models:
            groups=defaultdict(list)
            for r in read(cache/f'{i}_{model}.tsv'):
                assert r['comparison'].lower()==model.lower()+' vs wt'
                if r['tissue']!='cx' or r['timepoint']=='p4':
                    continue
                assert r['timepoint'] in ('e14','p14')
                key=(i,model,r['timepoint'],r['sex'],r['celltype'])
                if i==5:
                    key+=('positive' if float(r['NES'])>0 else 'negative',)
                groups[key].append(r)
            for key,rows in sorted(groups.items()):
                if i==5:
                    for r in sorted(rows,key=lambda a:(float(a['p.adjust']),a['ID']))[:3]:
                        pathways.append(list(key)+[r[k] for k in ['ID','Description','NES','p.adjust']])
                else:
                    v=[float(r['log2FoldChange']) for r in rows]
                    out.append(list(key)+[len(v),sum(x>0 for x in v),st.median(v),max(float(r['padj']) for r in rows)])
    write('reported_de','table model stage sex label rows positive median_reported_log2FC max_padj',out)
    write('pathways','table model stage sex label sign GO term NES padj',pathways)

if __name__=='__main__':
    verify()
    coverage()
    composition()
    rg()
    selective()
