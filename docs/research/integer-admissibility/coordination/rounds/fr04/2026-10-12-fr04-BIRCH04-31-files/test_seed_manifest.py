"""Pure arithmetic seed manifest reproducibility; no trajectory execution."""
import hashlib
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from independent_replay import ROOT_HI, ROOT_LO, S129_J, valuation2
from make_manifest import declared_seeds, write_manifest


class SeedManifestTests(unittest.TestCase):
    def test_explicit_64_roots_and_strata(self):
        rows=declared_seeds()
        self.assertEqual(len(rows),64)
        self.assertEqual([r['ordinal'] for r in rows],list(range(64)))
        self.assertEqual(len({r['seed_id'] for r in rows}),64)
        self.assertEqual(len({r['root'] for r in rows}),64)
        self.assertEqual({r['stratum'] for r in rows},
            {'uniform_odd_numeric_band_UNLICENSED','forced_S129_first_shift_bit_UNLICENSED'})
        for r in rows:
            x=int(r['root'])
            self.assertTrue(ROOT_LO<=x<ROOT_HI and x%2==1)
            if r['ordinal']>=32:
                self.assertIn(r['necessary_first_shift_bit'],S129_J)
                self.assertEqual(valuation2(7153*x+1568693),r['necessary_first_shift_bit'])
            else:
                self.assertNotIn('necessary_first_shift_bit',r)

    def test_regenerated_seed_csv_exact_hash_and_license_status(self):
        with TemporaryDirectory() as tmp:
            a=Path(tmp)/'roots.csv'
            b=Path(tmp)/'manifest.json'
            write_manifest(a,b)
            self.assertEqual(hashlib.sha256(a.read_bytes()).hexdigest(),
                '1a48ef52a015fc76edcce76ac6e978464f4532da31b75bf1aa472f530634605b')
            d=json.loads(b.read_text())
            self.assertEqual(d['license_state'],'UNLICENSED_DEVELOPMENT_ONLY')
            self.assertEqual(d['caps']['total_odd_steps'],65536)
            self.assertEqual(d['seed_count'],64)
            self.assertIn('BLOCKED',d['runtime_execution'])


if __name__=='__main__':
    unittest.main()
