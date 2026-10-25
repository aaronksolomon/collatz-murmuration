"""Source-provenance checker for AGATE1/06 saved-history composition.
Separate author implementation; not independent noncoauthor review.
Rebuilds saved head states by affine sums, never extends an unsupplied edge.
"""
from __future__ import annotations
import argparse,hashlib,json,resource,signal,time
from collections import Counter
from pathlib import Path
EXPECTED='c435c81de8b111142e5198ccea0b429e85c777c558a37391e758699a543b4864'
N,U=10456,6597
PAIRS={(485+1054*i,306+665*i) for i in range(10)}

def require(p:bool,m:str)->None:
 if not p:raise AssertionError(m)

def main()->None:
 ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--run',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
 signal.alarm(30);start=time.monotonic()
 raw=a.input.read_bytes();require(hashlib.sha256(raw).hexdigest()==EXPECTED,'source hash')
 original=[json.loads(z) for z in raw.splitlines()]
 edges={};refs={};verified=0;byroot={}
 for line,row in enumerate(original,1):
  m=row['m'];A=1;B=0;states=[m]
  for j,ch in enumerate(row['seed_prefix']):
   w=int(ch);A*=3**w;B=3**w*B+w*2**j
   Q,R=divmod(A*m+B,2**(j+1));require(R==0,'head affine integrality')
   require(states[-1]%2==w,'head source parity');states.append(Q)
  require(states[-1]==row['states_after_seed'][0],'head endpoint match')
  states.extend(row['states_after_seed'][1:])
  bits=row['seed_prefix']+row['bits_after_seed']
  require(len(states)==len(bits)+1==row['failure']['boundary']+1,'source length')
  for j,(x,y) in enumerate(zip(states,states[1:])):
   w=int(bits[j]);require(x%2==w and 2*y==(1+2*w)*x+w,'source edge')
   if x in edges:require(edges[x]==y,'edge determinism')
   edges[x]=y;refs.setdefault(x,[]).append([m,j,line]);verified+=1
  byroot[m]=(row,states)
 require(verified==6932 and len(byroot)==298,'source coverage/replay count')
 graph=json.loads((a.run/'graph.json').read_bytes())
 require({int(x):v['next'] for x,v in graph.items()}==edges,'published graph edge set')
 require(all(graph[str(x)]['origins']==refs[x] for x in refs),'all edge provenance')
 results=[json.loads(z) for z in (a.run/'root-results.jsonl').read_bytes().splitlines()]
 require(len(results)==298 and {r['m'] for r in results}==set(byroot),'root result coverage')
 statuses=Counter();old80=Counter();traversals=0;new_rejections=[];extensions=[]
 rules=[]
 for r in results:
  m=r['m'];old,known=byroot[m];p=r['path'];require(p[0]==m,'original root')
  require(r['old_reason']==old['failure']['reason'] and r['old_boundary']==len(known)-1,'old predicate preserved')
  require(p[:min(len(p),len(known))]==known[:min(len(p),len(known))],'original prefix equality')
  odd=0;expected=None;prior={m:0}
  for j,(x,y) in enumerate(zip(p,p[1:]),1):
   require(x in edges and edges[x]==y,'unsupplied native edge');odd+=x%2;traversals+=1
   flags=[]
   if y<m:flags.append('REJECT_MINIMUM')
   if y in prior and j-prior[y]<N:flags.append('REJECT_EARLY_REPEAT')
   if j<N and 2**j>3**odd and (j,odd) not in PAIRS:flags.append('REJECT_COUNT')
   if j==N:flags.append('POTENTIAL_RETURN' if y==m and odd==U else 'REJECT_RETURN')
   if flags:
    require(j==len(p)-1,'path continued beyond first rejecting predicate');expected=flags[0]
   prior.setdefault(y,j)
  if expected is None:
   require(p[-1] not in edges,'stopped at a supplied successor without rejection');expected='OPEN_FRONTIER'
  require(r['status']==expected and r['boundary']==len(p)-1 and r['odd_count']==odd,'root outcome')
  ext=max(0,len(p)-len(known));require(ext==r['extra_recorded_edges'],'extension count')
  if ext:extensions.append(m)
  statuses[expected]+=1
  if old['failure']['reason']=='advance_at_least_two':
   old80[expected]+=1
   if expected.startswith('REJECT'):
    new_rejections.append(m)
    # Exact reusable affine descent lift, using only the verified stored path.
    Q=0;A=0
    for j,x in enumerate(p[:-1]):w=x%2;Q=(3**w)*Q+w*(1<<j);A+=w
    length=len(p)-1;delta=(1<<length)-3**A
    require(delta>0 and Q<delta*m,'strict affine descent')
    residue=(-Q*pow(3**A,-1,1<<length))%(1<<length)
    require(residue==m and residue*delta>Q,'least residue descends')
    rules.append({'residue':residue,'modulus':1<<length,'length':length,'odd_count':A,'translation':Q,'denominator_minus_multiplier':delta,'threshold_floor':Q//delta,'endpoint_at_least_residue':p[-1],'word':''.join(str(x%2) for x in p[:-1])})
 require(traversals<=2200000,'traversal limit')
 s=json.loads((a.run/'summary.json').read_bytes())
 require(dict(statuses)==s['root_statuses'] and dict(old80)==s['old80_statuses'],'status totals')
 require(new_rejections==s['new_rejected_escapes'] and extensions==s['roots_extended_by_saved_edges'],'gain lists')
 require(traversals==s['graph_edge_traversals'],'traversal counter')
 for name,key in [('graph.json','graph_sha256'),('root-results.jsonl','root_results_sha256')]:require(hashlib.sha256((a.run/name).read_bytes()).hexdigest()==s[key],'result hash')
 require(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<=256*1024,'RSS cap')
 output={'status':'PASS_AUTHOR_SOURCE_PROVENANCE_CHECK','author':'AGATE1','independent_noncoauthor_review':False,'source_edge_replays':verified,'graph_traversals':traversals,'unknown_native_edges':0,'root_count':len(results),'old80_statuses':dict(old80),'new_rejected_escapes':new_rejections,'descent_cylinder_rules':rules,'source_sha256':EXPECTED,'producer_summary_sha256':hashlib.sha256((a.run/'summary.json').read_bytes()).hexdigest(),'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-start}
 with a.output.open('x') as f:json.dump(output,f,indent=2,sort_keys=True);f.write('\n')
 print(json.dumps(output,sort_keys=True));signal.alarm(0)
if __name__=='__main__':main()
