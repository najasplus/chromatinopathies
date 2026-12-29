from compare import FOCUS, MODELS
from check import rows
from pathlib import Path
from html import escape

raw={(r['genotype'],r['label']):r for r in rows('composition.tsv')}
adj={(r['genotype'],r['label']):r for r in rows('adjusted.tsv') if r['model']=='all'}
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1110" height="775" viewBox="0 0 1110 775">',
       '<rect width="100%" height="100%" fill="#fafbfc"/>',
       '<g font-family="Arial, sans-serif" fill="#16293b">']
def text(x,y,t,size=15,anchor='start',weight=400,color='#16293b'):
    parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(t)}</text>')
def rect(x,y,w,h,c):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/>')
text(30,40,'Cortical composition across Mouseome models',27,weight=700)
text(30,70,'Mean mutant minus WT share of recovered nuclei, percentage points. Each sample has equal weight.',17)
text(185,110,'E14.5  ·  Forebrain',17,weight=700)
text(700,110,'P14  ·  Cortex and hippocampus',17,weight=700)
titles=['Radial glia','Cortical plate','Intermediate','MGE','OPCs','Post-mitotic','Pre-myelinating']
sub=['','','progenitors','interneurons','','oligodendrocytes','oligodendrocytes']
for j,title in enumerate(titles):
    x=244+125*j+15*(j>=4)
    text(x,142,title,14,'middle',700)
    text(x,160,sub[j],13,'middle')
for i,m in enumerate(MODELS):
    y=175+41*i+10*sum(i>=k for k in (1,4,6,9))
    text(30,y+24,m.replace('+/-','+/−').replace('-/-','−/−').replace('-/y','−/y'),16,weight=700 if i<4 else 400)
    for j,key in enumerate(FOCUS['E14']+FOCUS['P14']):
        x=185+125*j+15*(j>=4)
        r=raw[m,key]
        v=float(r['delta'])
        a=float(adj[m,key]['delta'])
        stable=all(v*float(r[f'drop_{unit}_{end}'])>0 for unit in ['sample','batch'] for end in ['min','max'])
        c=(14,107,99) if v>0 else (157,65,28)
        level=min(1,abs(v)/12)**0.65
        color='rgb('+','.join(str(round(246+(z-246)*level)) for z in c)+')'
        rect(x,y,119,37,color)
        flag=('' if stable else '*')+('†' if v*a<0 else '')
        text(x+59,y+24,f'{v:+.2f}'+flag,16,'middle',600,'white' if level>.67 else '#122536')
text(30,703,'*  Dropping one sample or multiplex can change the sign.     †  The sign changes in the all-genotype adjusted model.',15)
text(30,729,'Teal indicates a higher share and brown a lower share. Ptchd1 uses male WT samples. Groups reuse controls.',15)
text(30,754,'Schwarz et al. (2026) · CELLxGENE labels and GSE328363 · 003C exploratory analysis · No adjustment for litter was possible.',13)
Path('comparison.svg').write_text('\n'.join(parts+['</g></svg>'])+'\n')

from analyze import load
import numpy as np
for age,labels in FOCUS.items():
    g,s,b,names,t=load(age)
    fractions=100*t/t.sum(1,keepdims=True)
    parts=parts[:3]
    stage='E14.5' if age=='E14' else 'P14'
    text(28,38,stage+' · Recovered fractions by sample',26,weight=700)
    text(28,69,'One dot per sample. Vertical lines mark group means. Each column has its own percentage scale.',16)
    width=920/len(labels)
    groups=['WT']+MODELS+['WT male']
    for i,group in enumerate(groups):
        yp=150+46*i
        color='#244563' if group.startswith('WT') else '#0c7568'
        if i%2==0:
            rect(20,yp-21,1070,42,'#eaf0f3')
        mask=(g==group) if group!='WT male' else (g=='WT')&(s=='m')
        text(32,yp+5,group.replace('+/-','+/−').replace('-/-','−/−').replace('-/y','−/y'),15,weight=600)
        text(154,yp+5,'n='+str(mask.sum()),13,'end')
        for j,key in enumerate(labels):
            x=176+j*width
            v=fractions[:,names.index(key)]
            lim=np.ceil(v.max()/5)*5
            scale=(width-38)/lim
            if i==0:
                title={'RG':'Radial glia','int Progenitors':'Intermediate progenitors','Interneurons MGE':'MGE interneurons'}.get(key,key)
                text(x+(width-38)/2,101,title,15,'middle',600)
                for a in [0,lim/2,lim]:
                    text(x+a*scale,122,f'{a:g}%',12,'middle')
            mean=x+v[mask].mean()*scale
            parts.append(f'<path d="M{x} {yp}h{width-38}" stroke="#c0ced4"/><path d="M{mean:.3f} {yp-17}v34" stroke="{color}" stroke-width="2.5"/>')
            for k,val in enumerate(sorted(v[mask])):
                xp=x+scale*val
                dy=(-6,6,-13,13)[k%4]
                parts.append(f'<circle cx="{xp:.3f}" cy="{yp+dy}" r="4.3" fill="{color}" stroke="white"/>')
    text(28,755,'Male WT is a subset of WT used for Ptchd1. Anonymous dots are sorted independently per column. Source: Schwarz et al. (2026).',14)
    Path('samples_'+age+'.svg').write_text('\n'.join(parts+['</g></svg>'])+'\n')
