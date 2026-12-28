import unittest
from analyze import *

class Checks(unittest.TestCase):
    def test_confounded(self):
        g=np.array([MUT,MUT,'WT','WT'])
        s=np.array(['m','f']*2)
        self.assertIsNone(weights(g,s,np.array([1,1,2,2])))

    def test_bridge(self):
        g=np.repeat([MUT,'WT','third','third'],2)
        s=np.array(['m','f']*4)
        b=np.repeat([1,2,1,2],2)
        y=5*(g==MUT)+30*(g=='third')+8*(s=='m')+40*(b==1)
        self.assertAlmostEqual(weights(g,s,b)@y,5)

    def test_direct_and_all(self):
        g,s,b,l,t=load('E14')
        mask=np.isin(g,['WT',MUT])
        self.assertIsNone(weights(g[mask],s[mask],b[mask]))
        w=weights(g,s,b)
        self.assertAlmostEqual(sum(w[g==MUT]),1)
        self.assertAlmostEqual(sum(w[g=='WT']),-1)
        for v in set(b):
            self.assertAlmostEqual(sum(w[b==v]),0)
        self.assertAlmostEqual(w@(100*t[:,l.index('RG')]/t.sum(1)),7.40976,5)

    def test_summaries(self):
        with open('composition.tsv') as f:
            rows=list(csv.DictReader(f,delimiter='\t'))
        self.assertEqual(len(rows),38)
        self.assertEqual({r['stage'] for r in rows},{'E14','P14'})
        for stage in ['E14','P14']:
            self.assertAlmostEqual(sum(float(r['delta']) for r in rows if r['stage']==stage),0,3)
        rg=next(r for r in rows if r['label']=='RG')
        self.assertAlmostEqual(float(rg['Het_pooled']),100*956/3726,5)
        self.assertGreater(float(rg['drop_batch_min']),0)
