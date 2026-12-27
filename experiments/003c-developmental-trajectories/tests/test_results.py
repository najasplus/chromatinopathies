import csv, unittest
from pathlib import Path
import xml.etree.ElementTree as ET

def table(name):
    with open('results/'+name+'.tsv') as f:
        return list(csv.DictReader(f, delimiter='\t'))

class Checks(unittest.TestCase):
    def test_denominators(self):
        rows=table('composition')
        for r in rows:
            self.assertAlmostEqual(100*int(r['n'])/int(r['denominator']),float(r['percent']),4)
        rg=next(r for r in rows if r['label']=='RG' and r['genotype']=='Setd5+/-')
        self.assertAlmostEqual(float(rg['delta_pp_vs_WT']),100*(956/3726-594/3319),4)
        ET.parse('figures/e14.svg')

    def test_quarantine(self):
        self.assertEqual([r['delta'] for r in table('source_reproduction')],['0','-3986','0','0'])
        for name in ['composition','reported_de','pathways']:
            self.assertFalse(any(r['stage'].lower()=='p4' for r in table(name)))

    def test_allocation(self):
        rows=table('coverage')
        self.assertEqual(sum(int(r['samples']) for r in rows),251)
        for r in rows:
            if r['genotype']=='Setd5+/-':
                self.assertLess(int(r['samples_in_shared']),3)

    def test_gene_keys(self):
        self.assertEqual(len(table('rg1')),11)
        self.assertEqual({r['shared'] for r in table('rg1')},{'14057'})
        self.assertTrue(all(float(r['max_padj'])<=0.05 for r in table('reported_de')))
        self.assertFalse(any(r['model']=='Setd5' and r['stage']=='p14' and r['table']=='4'
                             for r in table('reported_de')))

    def test_budget(self):
        with open('snapshot.tsv') as f:
            rows=list(csv.DictReader(f, delimiter='\t'))
        self.assertLessEqual(sum(int(r['charged']) for r in rows),150000000)
        self.assertTrue(all(int(r['charged'])>=int(r['bytes']) for r in rows))
        self.assertEqual(len(set(r['id'] for r in rows)),len(rows))

class SourceChecks(unittest.TestCase):
    def test_paper_controls(self):
        def effects(model):
            with open('../cache/2_'+model+'.tsv') as f:
                next(f)
                return {r['']:r for r in csv.DictReader(f, delimiter='\t')}
        h=effects('Hnrnpu')
        self.assertEqual(sum(float(r['padj'])<0.1 for r in h.values() if r['padj'] not in ('NA','')),171)
        for group in [h,effects('Kdm6b'),effects('Kmt5b')]:
            self.assertLess(float(group['Setbp1']['log2FoldChange']),0)
            self.assertLess(float(group['Setbp1']['padj']),0.1)

    def test_selected_row(self):
        with open('../cache/3_Setd5.tsv') as f:
            rows=[r for r in csv.DictReader(f,delimiter='\t') if r['timepoint']=='e14']
        self.assertEqual([r['gene'] for r in rows],['Unc5c'])
        self.assertAlmostEqual(float(rows[0]['log2FoldChange']),-1.54219,5)
