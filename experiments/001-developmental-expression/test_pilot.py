import math
import unittest
from unittest.mock import patch
from coverage import coverage
from report import summarize
from source import Census, C


class PilotTests(unittest.TestCase):
    key = ('a','lung','type','week','assay','cell')

    def test_denominators(self):
        rows = list(summarize([(self.key,100,{'SETD5':2}),
                               (self.key,300,{'SETD5':0})]))
        self.assertEqual(rows[0][6:9], [2,400,math.log(400)])
        self.assertEqual(rows[0][-4:], [.5,100,2,5000])
        self.assertEqual(rows[1][-4:], ['NA']*4)

    def test_zero_and_donors(self):
        data = [( (d,*self.key[1:]),10,{'SETD5':0}) for d in ['a','b']]
        rows = [r for r in summarize(data) if r[9]=='SETD5']
        self.assertEqual(len(rows),2)
        self.assertNotEqual(rows[0][0],rows[1][0])
        self.assertEqual(rows[0][-4:],[0]*4)

    def test_invalid(self):
        for n in (0,1):
            with self.assertRaises(ValueError):
                list(summarize([(self.key,n,{'SETD5':2})]))

    def test_gate(self):
        rows = [dict(gene='SETD5', donor=d, tissue=t, stage='w', cell_type='c',
                     cells='30',count='0',detected_fraction='0')
                for t in 'xy' for d in 'abc']
        self.assertTrue(coverage(rows)[1])
        rows[0]['stage']='later'
        self.assertFalse(coverage(rows)[1])

    def test_budget(self):
        with patch.dict(C,bytes=100):
            with self.assertRaisesRegex(OSError,'budget'):
                Census().fetch(0)
