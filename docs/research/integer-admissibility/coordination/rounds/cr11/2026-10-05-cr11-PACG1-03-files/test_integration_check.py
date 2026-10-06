"""Engineering regression only: temporary synthetic Git histories; no Collatz checks."""
from __future__ import annotations
import csv
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
import integration_check as target

class IntegrationChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        self.g('init', '-q')
        self.g('config', 'user.name', 'Synthetic Test')
        self.g('config', 'user.email', 'test@example.invalid')
        (self.repo / 'round').mkdir()
        (self.repo / 'round/a.md').write_text('old\n')
        self.commit()
        base = self.head()
        old_blob = self.g('rev-parse', 'HEAD:round/a.md').strip()
        parent = {'baseline': base, 'sources': [{'id':'a','path':'round/a.md','blob':old_blob}],
                  'claims':[{'id':'G01','action':'hold_for_independent_review'}]}
        parent_bytes = json.dumps(parent).encode()
        (self.repo / 'round/parent.json').write_bytes(parent_bytes)
        (self.repo / 'round/a.md').write_text('new\n')
        (self.repo / 'round/b.md').write_text('review\n')
        self.commit()
        cutoff = self.head()
        self.cutoff = cutoff
        self.rows = [
            {'id':'a','path':'a.md','blob':self.g('rev-parse','HEAD:round/a.md').strip(),
             'change':'modified','coverage':'metadata_only','packets':'D01'},
            {'id':'b','path':'b.md','blob':self.g('rev-parse','HEAD:round/b.md').strip(),
             'change':'added','coverage':'full_text_read','packets':'D01'}]
        self.manifest = {'schema_version':2,'baseline':base,'cutoff':cutoff,
            'cutoff_tree':self.g('rev-parse','HEAD:round').strip(),'scope':'round',
            'parent':{'path':'round/parent.json','blob':target.blob_hash(parent_bytes)},
            'inventory':{'file':'inventory.tsv','blob':''},
            'already_delivered_paths':['parent.json'],'publication_paths':['own.md'],
            'claim_updates':[{'id':'G01','state':'reviewed','review_source':'b','reviewed_blob':old_blob}],
            'packets':[{'id':'D01','state':'reviewed','sources':['a','b'],'depends_on':['G01'],
                        'basis':'synthetic review record','scope':'metadata only','holds':[]}]}
        self.path = self.root / 'manifest.json'
        self.save()
    def g(self,*args):
        return subprocess.run(['git','-C',str(self.repo),*args],check=True,
                              capture_output=True,text=True).stdout
    def commit(self):
        self.g('add','.')
        self.g('commit','-qm','synthetic')
    def head(self):
        return self.g('rev-parse','HEAD').strip()
    def save(self):
        inv = self.root/'inventory.tsv'
        with inv.open('w',newline='') as f:
            out=csv.DictWriter(f,fieldnames=['id','path','blob','change','coverage','packets'],
                               delimiter='\t',lineterminator='\n')
            out.writeheader();out.writerows(self.rows)
        self.manifest['inventory']['blob']=target.blob_hash(inv.read_bytes())
        self.path.write_text(json.dumps(self.manifest))
    def check(self):
        return target.check(self.repo,self.path)
    def test_clean_and_inherited_update(self):
        r=self.check()
        self.assertEqual((r['provenance_ok'],r['requires_delta_intake'],r['inventory_files'],
                          r['inherited_claim_actions']['G01'],r['canonical_promotion_performed']),
                         (True,False,2,'reviewed',False))
    def test_added_modified_deleted(self):
        (self.repo/'round/c.md').write_text('new peer')
        (self.repo/'round/a.md').write_text('changed again')
        (self.repo/'round/b.md').unlink()
        self.commit()
        r=self.check()
        self.assertEqual({p:d['change'] for p,d in r['post_cutoff_changes'].items()},
                         {'a.md':'modified','b.md':'deleted','c.md':'added'})
    def test_dirty_and_untracked(self):
        (self.repo/'round/a.md').write_text('dirty')
        (self.repo/'round/untracked.md').write_text('draft')
        r=self.check()
        self.assertTrue(r['requires_delta_intake'] and len(r['working_tree_records'])==2)
    def test_staged_deletion(self):
        self.g('rm','-q','round/b.md')
        self.assertTrue(self.check()['requires_delta_intake'])
    def test_exact_publication_exemption(self):
        (self.repo/'round/own.md').write_text('owned publication')
        self.commit()
        self.assertFalse(self.check()['requires_delta_intake'])
    def test_no_wildcard_agent_exemption(self):
        (self.repo/'round/OTHER-PACG1-new.md').write_text('not explicitly exempt')
        self.commit()
        self.assertIn('OTHER-PACG1-new.md',self.check()['post_cutoff_changes'])
    def test_cannot_exempt_frozen_source(self):
        self.manifest['publication_paths'].append('a.md');self.save()
        with self.assertRaises(ValueError):self.check()
    def test_complete_delta_required(self):
        self.rows.pop();self.save()
        with self.assertRaises(ValueError):self.check()
    def test_inventory_tamper(self):
        (self.root/'inventory.tsv').write_text('tampered')
        with self.assertRaises(ValueError):self.check()
    def test_bad_source_pin(self):
        self.rows[0]['blob']='0'*40;self.save()
        with self.assertRaises(ValueError):self.check()
    def test_unknown_dependency(self):
        self.manifest['packets'][0]['depends_on']=['unknown'];self.save()
        with self.assertRaises(ValueError):self.check()
    def test_cycle_dependency(self):
        self.manifest['packets'][0]['depends_on']=['D01'];self.save()
        with self.assertRaises(ValueError):self.check()
    def test_unknown_status(self):
        self.manifest['packets'][0]['state']='automatically_proven';self.save()
        with self.assertRaises(ValueError):self.check()
    def test_hold_requires_reason(self):
        self.manifest['packets'][0]['state']='hold';self.save()
        with self.assertRaises(ValueError):self.check()
    def test_hold_stays_held(self):
        self.manifest['packets'][0].update(state='hold',holds=['review missing']);self.save()
        self.assertEqual(self.check()['ordered_work_packets'][0]['operation'],'hold')
    def test_path_traversal(self):
        self.manifest['inventory']['file']='../elsewhere';self.save()
        with self.assertRaises(ValueError):self.check()
    def test_unknown_route(self):
        self.rows[0]['packets']='missing';self.save()
        with self.assertRaises(ValueError):self.check()
    def test_frozen_tree_pin(self):
        self.manifest['cutoff_tree']='0'*40;self.save()
        with self.assertRaises(ValueError):self.check()

if __name__=='__main__':unittest.main(verbosity=2)
