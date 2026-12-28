from analyze import load, MUT, Path
import numpy as np

g,_,_,names,tab=load('E14')
y=100*tab/tab.sum(1,keepdims=True)
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="570" viewBox="0 0 920 570">',
       '<rect width="100%" height="100%" fill="#fafbfc"/>',
       '<g font-family="Arial, sans-serif" fill="#16293b">']
def text(x,y,label,size=15,anchor='start',weight=400):
    parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}">{label}</text>')
text(30,40,'E14.5 forebrain · share of recovered nuclei',26,weight=700)
text(30,70,'Each dot represents one sample. Vertical bars mark group means. Each panel has its own percentage scale.',15)
for i,(key,title,lim) in enumerate([('RG','Radial glia',40),('Cortical Plate','Cortical plate',60),
                                     ('int Progenitors','Intermediate progenitors',12),('Interneurons MGE','MGE interneurons',16)]):
    x=30+(i%2)*452
    top=114+(i//2)*205
    text(x,top,title,18,weight=700)
    for k in range(5):
        xp=x+82+k*68
        parts.append(f'<path d="M{xp} {top+19}v107" stroke="#d3dde6"/>')
        text(xp,top+146,f'{lim*k//4}%',13,'middle')
    for j,(group,label,color) in enumerate([('WT','WT','#3e5874'),(MUT,'Setd5+/−','#08786d')]):
        v=np.sort(y[g==group,names.index(key)])
        base=top+44+j*54
        text(x,base+5,label)
        mean=x+82+v.mean()/lim*272
        parts.append(f'<path d="M{mean:.3f} {base-21}v42" stroke="{color}" stroke-width="3"/>')
        for u,dy in zip(v,[-6,6,-6,6,-6,6],strict=True):
            parts.append(f'<circle cx="{x+82+u/lim*272:.3f}" cy="{base+dy}" r="5" fill="{color}" stroke="white"/>')
        text(x+423,base+5,f'{v.mean():.2f}%',15,'end',700)
text(30,516,'Six samples per group. No multiplex contains both groups. These data cannot isolate a genotype effect.',15)
text(30,545,'Schwarz et al. (2026) · CELLxGENE observation labels matched to GSE328363 · 003C exploratory follow-up',13)
Path('samples.svg').write_text('\n'.join(parts+['</g></svg>'])+'\n')
