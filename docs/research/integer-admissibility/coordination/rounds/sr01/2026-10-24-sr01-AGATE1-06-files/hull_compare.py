"""Two fixed saved-history comparisons; no native trajectory generation.
AGATE1/06 author checking only. Exact integer endpoints determine all verdicts.
"""
from __future__ import annotations
import argparse,hashlib,json,resource,signal,time
from pathlib import Path

SOURCE='691d992cc6c8ccd03bdbb5af83b45fc4899123e8ad38a3411dfb24f7650fc355'
N,U=10456,6597

def require(ok:bool,msg:str)->None:
 if not ok:raise AssertionError(msg)

def fingerprint(n:int)->dict:
 return {'bits':n.bit_length(),'sha256_ascii_hex':hashlib.sha256(hex(n).encode()).hexdigest()}

def main()->None:
 p=argparse.ArgumentParser();p.add_argument('--graph-results',type=Path,required=True);p.add_argument('--output',type=Path,required=True);args=p.parse_args()
 signal.alarm(30);started=time.monotonic();raw=args.graph_results.read_bytes()
 require(hashlib.sha256(raw).hexdigest()==SOURCE,'input hash')
 records={r['m']:r for r in map(json.loads,raw.splitlines())}
 powers=[1]
 for t in range(U):powers.append(3*powers[-1])
 D=(1<<N)-powers[U]
 caps={'minimum_deadline':[N-powers[U-t].bit_length() for t in range(U)],
       'canonical':[(N*t)//U for t in range(U)],
       'full_first_hit':[powers[t].bit_length()-1 for t in range(U)]}
 tail={}
 for name,arr in caps.items():
  S=[0]*(U+1)
  for t in range(U-1,-1,-1):S[t]=S[t+1]+(powers[U-1-t]<<arr[t])
  tail[name]=S
 out=[];evaluations=0
 for m in (623771,713467):
  row=records[m];path=row['path'];require(len(path)==28,'fixed path length')
  odd_positions=[];P=0;A=0;entries=[];at21={};expanding=True;address20=None
  for j,x in enumerate(path):
   if j:
    w=path[j-1]%2
    P=(3**w)*P+(w<<(j-1));A+=w
    if w:odd_positions.append(j-1)
   if 0<j<27:expanding=expanding and ((1<<j)<powers[A])
   if j==20:
    address20=(-P*pow(powers[A],-1,1<<20))%(1<<20)
    require(address20==m,'unique20bit entrance')
   E=(m<<(N-j))-powers[U-A]*x
   result={}
   for name,arr in caps.items():
    v=U-A;r=N-j;why=None
    if not (0<=v<=r):why='remaining_count'
    elif any(z>arr[t] for t,z in enumerate(odd_positions)):why='observed_position'
    elif v>0 and j>arr[A]:why='next_odd_deadline'
    if why is None:
     lower=powers[v]-(1<<v);upper=tail[name][A]>>j
     if E<lower:why='below_lower'
     elif E>upper:why='above_upper'
     if j==21:
      lo=powers[v]*P+(lower<<j);hi=powers[v]*P+tail[name][A]
      at21[name]={'j':j,'a':A,'prefix_numerator':P,'endpoint':x,
                  'lower_root_floor':lo//D,'upper_root_floor':hi//D,
                  'strictly_contains_original_integer':lo<D*m<hi,
                  'lower_numerator':fingerprint(lo),'upper_numerator':fingerprint(hi),
                  'lower_formula':'(3**(u-a))*prefix_numerator + 2**j*(3**(u-a)-2**(u-a))',
                  'upper_formula':'(3**(u-a))*prefix_numerator + sum(3**(u-1-t)*2**cap[t],t=a..u-1)'}
    result[name]=why or 'PASS';evaluations+=1
   entries.append({'boundary':j,'odd_count':A,'endpoint':x,'hulls':result})
  require(P==(370505455 if m==623771 else 407024591),'27bit translation')
  require(A==17 and ((powers[A]*m+P)>>27)==path[-1],'27bit affine endpoint')
  delta=(1<<27)-powers[17]
  out.append({'m':m,'unique20bit_address':address20,'old_stop':row['old_boundary'],
              'proper27bit_prefixes_expand':expanding,'descent_boundary':27,
              'endpoint27':path[-1],'affine_translation27':P,
              'affine_descent_threshold_floor':P//delta,
              'first_hull_failures':{name:next((e for e in entries if e['hulls'][name]!='PASS'),None) for name in caps},
              'boundary21_root_hulls':at21,'all_boundaries':entries})
 require(evaluations==168,'fixed evaluation count')
 require(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<=256*1024,'RSS budget')
 output={'status':'PASS_FIXED_SAVED_HULL_COMPARISON','author':'AGATE1','independent_noncoauthor_review':False,
         'row':[N,U],'source_sha256':SOURCE,'native_transitions':0,'new_roots':0,
         'cap_terms':3*U,'hull_evaluations':evaluations,'denominator':fingerprint(D),'records':out,
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-started}
 with args.output.open('x') as f:json.dump(output,f,indent=2,sort_keys=True);f.write('\n')
 print(json.dumps({k:v for k,v in output.items() if k!='records'},sort_keys=True))
 for r in out:print(json.dumps({'m':r['m'],'proper_prefixes_expand':r['proper27bit_prefixes_expand'],'first_failures':{k:(v['boundary'],v['hulls'][k]) if v else None for k,v in r['first_hull_failures'].items()},'hulls_at21':{k:(v['lower_root_floor'],v['upper_root_floor'],v['strictly_contains_original_integer']) for k,v in r['boundary21_root_hulls'].items()}},sort_keys=True))
 signal.alarm(0)
if __name__=='__main__':main()
