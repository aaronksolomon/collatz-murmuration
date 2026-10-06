"""Focused mechanical tests; no repository mutation or mathematical search."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

spec=importlib.util.spec_from_file_location('place',Path(__file__).with_name('place_integration.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class PlacementTests(unittest.TestCase):
 def test_path_guard(self):
  with tempfile.TemporaryDirectory() as d:
   r=Path(d)
   for bad in ('../outside','/outside',''):
    with self.assertRaises(ValueError):m.safe(r,bad)
   self.assertEqual(m.safe(r,'docs/a.md'),r/'docs/a.md')
 def test_sections_fail_closed(self):
  self.assertEqual(m.section('first\nSTART\nbody\nSTOP\nend','START','STOP'),'START\nbody\n')
  for s in ('none','START twice START'):
   with self.assertRaises(ValueError):m.section(s,'START',None)
  with self.assertRaises(ValueError):m.section('START','START','missing')
 def test_append_states_and_history(self):
  base=b'original\n';pre=b'prior\n';new=b'current\n';h=m.blob(base)
  for current in (base,base+pre,base+pre+new):
   self.assertEqual(m.append_version(current,h,pre,new),base+pre+new)
  with self.assertRaises(ValueError):m.append_version(base+b'user edit\n',h,pre,new)
 def test_rebase_and_provenance(self):
  text='[x](../old.md) [f](../old.md#fragment) [w](https://example.org/x)\n[K]: ../old.md\n'
  out=m.rebase(text,'docs/round/files/a.md','docs/results/new.md',{'docs/round/old.md':'docs/results/canonical.md'})
  self.assertIn('(canonical.md)',out);self.assertIn('(../round/old.md#fragment)',out)
  self.assertIn('https://example.org/x',out);self.assertIn('[K]: canonical.md',out)
 def test_render_tags_and_status(self):
  plan={'review_path':'docs/review.md','sources':{'X':{'path':'docs/source.md'}},'aliases':{'OLD.':'NEW.'}}
  spec={'path':'docs/results/new.md','title':'New','status':'Proposed','tag_prefix':'NEW','parts':[{'source':'X','start':'## Start','stop':'## End'}]}
  raw='## Start\n**Candidate lemma; analytic proof below. Bound Result.**\n```math\nx=1\n```\n```math\ny=2\n\\tag{OLD.2}\n```\n## End\n'
  out=m.render(spec,{'X':raw},plan).decode()
  self.assertIn('Status: Proved;',out);self.assertIn('\\tag{NEW.aux1}',out);self.assertIn('\\tag{NEW.2}',out)
  self.assertNotIn('## End',out)
  with self.assertRaises(ValueError):m.render(spec,{'X':raw.replace('x=1','x=1\n\\tag{OLD.2}')},plan)
 def test_conflict_before_write(self):
  with tempfile.TemporaryDirectory() as d:
   r=Path(d);(r/'a').write_bytes(b'old');(r/'b').write_bytes(b'user')
   with self.assertRaises(ValueError):m.install(r,{'a':b'new','b':b'new'},{'a':b'old','b':b'expected'})
   self.assertEqual((r/'a').read_bytes(),b'old');self.assertEqual((r/'b').read_bytes(),b'user')
 def test_install_idempotence(self):
  with tempfile.TemporaryDirectory() as d:
   r=Path(d);out={'a':b'new','sub/b':b'other'}
   m.install(r,out,{'a':None,'sub/b':None});m.install(r,out,out)
   self.assertEqual((r/'a').read_bytes(),b'new');self.assertEqual((r/'sub/b').read_bytes(),b'other')
 def test_full_synthetic_preflight(self):
  with tempfile.TemporaryDirectory() as d:
   r=Path(d)
   data={'docs/source.md':b'## S\n```math\nx=1\n```\n## Z\n', 'docs/index.md':b'base\n', 'docs/review.md':b'review\n', 'docs/research/results-file-standard.md':b'standard\n', 'docs/existing.md':b'canonical\n'}
   for p,b in data.items():q=r/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
   prior={'required_result_blobs':{'docs/existing.md':m.blob(data['docs/existing.md'])},'appends':[{'path':'docs/index.md','before_blob':m.blob(data['docs/index.md']),'append_text':'prior\n'}]}
   b=(json.dumps(prior)+'\n').encode();(r/'prior.json').write_bytes(b)
   plan={'review_path':'docs/review.md','sources':{'X':{'path':'docs/source.md','blob':m.blob(data['docs/source.md'])}},'required_result_blobs':{},'files':[{'path':'docs/new.md','title':'New','status':'Proposed','tag_prefix':'TEST','parts':[{'source':'X','start':'## S','stop':'## Z'}]}],'namespace_dirs':[],'proposed_codes':[], 'prerequisite_plan':{'path':'prior.json','blob':m.blob(b)},'appends':[{'path':'docs/index.md','text':'current\n'}]}
   out,old=m.prepare(r,r,plan);self.assertEqual(out['docs/index.md'],b'base\nprior\ncurrent\n')
   m.install(r,out,old);out2,old2=m.prepare(r,r,plan);self.assertEqual(out2,old2)
   (r/'docs/source.md').write_bytes(b'changed')
   with self.assertRaises(ValueError):m.prepare(r,r,plan)

if __name__=='__main__':unittest.main()
