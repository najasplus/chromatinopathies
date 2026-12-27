from analyze import read
from pathlib import Path
from html import escape

rows = list(read('results/composition.tsv'))
labels = sorted([r for r in rows if r['stage']=='E14.5' and r['genotype']=='Setd5+/-'],
                key=lambda r:-float(r['delta_pp_vs_WT']))
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="830" height="536" viewBox="0 0 830 536">',
       '<rect width="100%" height="100%" fill="#f7fafb"/>',
       '<g font-family="Arial, sans-serif" fill="#16293b" font-size="15">']
def label(x,y,t,size=15,anchor='start'):
    parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}">{escape(t)}</text>')
label(24,36,'E14.5 forebrain  ·  Setd5+/− minus WT',23)
label(24,62,'Difference in share of recovered nuclei, percentage points')
label(24,98,'Author label')
for x,t in [(286,'WT'),(370,'Setd5+/−'),(592,'0'),(803,'Δ pp')]:
    label(x,98,t,14,'end' if x!=592 else 'middle')
for i,r in enumerate(labels):
    y=128+30*i
    wt=next(w for w in rows if w['stage']=='E14.5' and w['genotype']=='WT' and w['label']==r['label'])
    d=float(r['delta_pp_vs_WT'])
    color='#117969' if d>=0 else '#ae4a22'
    label(24,y,r['label'])
    for x,s in [(286,wt),(370,r)]:
        label(x,y,f"{float(s['percent']):.2f}%",15,'end')
    parts.append(f'<rect x="{592+min(0,d*21):.3f}" y="{y-12}" height="13" width="{abs(d*21):.3f}" fill="{color}"/>')
    label(803,y,f'{d:+.2f}',15,'end')
parts.append('<path d="M592 106V470" stroke="#516878"/>')
label(24,497,'Pooled nuclei · WT 3,319 and Setd5+/− 3,726 · Genotype and sequencing batch are confounded.',14)
label(24,519,'Schwarz et al. (2026), Supplementary Table 1, T8 · CC BY 4.0 · Percentages computed for 003C.',14)
Path('figures/e14.svg').write_text('\n'.join(parts+['</g></svg>'])+'\n')
