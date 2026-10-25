"""Verify and splice previously recorded native prefixes; generate no new edge.
AGATE1/06. Author validation only, not independent noncoauthor review.
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import resource
import signal
import time

EXPECTED = 'c435c81de8b111142e5198ccea0b429e85c777c558a37391e758699a543b4864'
N, U = 10456, 6597
PAIRS = {(485+1054*i,306+665*i) for i in range(10)}


def check(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--input',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    start=time.monotonic()
    signal.alarm(30)
    args.out.mkdir(exist_ok=False,parents=True)
    log=(args.out/'run.log').open('x')
    def progress(message: str) -> None:
        log.write(message+'\n'); log.flush(); print(message,flush=True)
    try:
        data=args.input.read_bytes()
        check(hashlib.sha256(data).hexdigest()==EXPECTED,'source SHA256 mismatch')
        rows=[json.loads(line) for line in data.splitlines()]
        check(len(rows)==298,'expected exact original298 rows')
        check(len({r['m'] for r in rows})==298,'duplicate original roots')
        check(Counter(r['failure']['reason'] for r in rows)=={
            'missed_first_hit_deadline':218,'advance_at_least_two':80},'source reasons')
        edges:dict[int,int]={}; origins:dict[int,list[list[int]]]={}
        counts=Counter(); all_nodes=set(); original_paths={}
        def record(x:int,y:int,m:int,j:int,line:int,bit:int) -> None:
            check(x>0 and y>0 and x%2==bit,'source positivity or recorded parity')
            check(y==((3*x+1)//2 if bit else x//2),'recorded native edge mismatch')
            if x in edges: check(edges[x]==y,'incompatible duplicate successors')
            edges[x]=y; origins.setdefault(x,[]).append([m,j,line])
            all_nodes.update((x,y)); counts['source_edge_replays']+=1
            check(counts['source_edge_replays']<=6932,'source-edge budget')
        for line,r in enumerate(rows,1):
            m=r['m']; p=r['seed_prefix']; x=m; path=[x]
            check(479990<=m<=959978 and m%12 in (7,11),'root outside source class')
            check(len(p)==20 and r['seed_depth']==20,'source head depth')
            for j,ch in enumerate(p):
                bit=int(ch); check(x%2==bit,'head does not realize recorded source bits')
                y=(3*x+1)//2 if bit else x//2
                record(x,y,m,j,line,bit); path.append(y);x=y
            check(p.count('1')==r['seed_odd_count'],'head odd count')
            suffix=r['states_after_seed'];bits=r['bits_after_seed']
            check(suffix[0]==x and len(suffix)==len(bits)+1,'saved suffix shape')
            for k,ch in enumerate(bits):
                record(suffix[k],suffix[k+1],m,20+k,line,int(ch))
                path.append(suffix[k+1])
            check(len(path)-1==r['failure']['boundary'],'old path boundary')
            check(path[-1]==r['failure']['endpoint'],'old endpoint')
            original_paths[m]=path
        check(counts['source_edge_replays']==6932,'source replay total')
        check(len(edges)<=6932 and len(all_nodes)<=7230,'graph budget')
        graph={str(x):{'next':edges[x],'origins':origins[x]} for x in sorted(edges)}
        with (args.out/'graph.json').open('x') as f: json.dump(graph,f,separators=(',',':'),sort_keys=True)
        progress(f"source_replays={counts['source_edge_replays']} vertices={len(all_nodes)} distinct_edges={len(edges)}")
        output=[]; classifications=Counter(); old80=Counter(); gained=[]; expanded=[]
        with (args.out/'root-results.jsonl').open('x') as out:
            for r in rows:
                m=r['m'];x=m;path=[x];seen={x:0};a=0;status='';witness={}
                old_depth=len(original_paths[m])-1
                while True:
                    if x not in edges:
                        status='OPEN_FRONTIER';witness={'vertex':x};break
                    y=edges[x];a+=x%2;path.append(y);j=len(path)-1
                    counts['graph_edge_traversals']+=1
                    check(counts['graph_edge_traversals']<=2200000,'graph-walk budget')
                    if y<m:
                        status='REJECT_MINIMUM';witness={'state':y};break
                    if y in seen:
                        period=j-seen[y]
                        if period<N:
                            status='REJECT_EARLY_REPEAT';witness={'state':y,'first_at':seen[y],'repeat_at':j,'period':period};break
                    if j<N and (1<<j)>3**a and (j,a) not in PAIRS:
                        status='REJECT_COUNT';witness={'length':j,'odds':a};break
                    if j==N:
                        status='POTENTIAL_RETURN' if y==m and a==U else 'REJECT_RETURN'
                        witness={'endpoint':y,'odds':a};break
                    seen[y]=j;x=y
                    check(j<=7230,'path-vertex budget')
                rec={'m':m,'old_reason':r['failure']['reason'],'old_boundary':old_depth,
                     'status':status,'boundary':len(path)-1,'odd_count':a,
                     'extra_recorded_edges':max(0,len(path)-1-old_depth),'witness':witness,'path':path}
                out.write(json.dumps(rec,separators=(',',':'))+'\n');out.flush();output.append(rec)
                classifications[status]+=1
                if rec['extra_recorded_edges']>0:expanded.append(m)
                if r['failure']['reason']=='advance_at_least_two':
                    old80[status]+=1
                    if status.startswith('REJECT'):gained.append(m)
        check(not any(r['status']=='POTENTIAL_RETURN' for r in output),'potential return requires independent review')
        compression={'source_transition_observations':counts['source_edge_replays'],
                     'unique_edges':len(edges),'duplicate_observations':counts['source_edge_replays']-len(edges),
                     'vertices':len(all_nodes),'leaves':len(all_nodes-set(edges)),
                     'multiply_observed_sources':sum(len(v)>1 for v in origins.values())}
        summary={'status':'PASS_SAVED_EDGE_TRANSFER','author':'AGATE1','independent_noncoauthor_review':False,
                 'source_sha256':EXPECTED,'source_rows':298,'row':[N,U],
                 'unknown_native_edges':0,'new_roots':0,'source_edge_replays':counts['source_edge_replays'],
                 'graph_edge_traversals':counts['graph_edge_traversals'], 'compression':compression,
                 'root_statuses':dict(classifications),'old80_statuses':dict(old80),
                 'new_rejected_escapes':gained,'roots_extended_by_saved_edges':expanded,
                 'maximum_graph_path':max(r['boundary'] for r in output),
                 'maximum_extra_recorded_edges':max(r['extra_recorded_edges'] for r in output),
                 'graph_sha256':hashlib.sha256((args.out/'graph.json').read_bytes()).hexdigest(),
                 'root_results_sha256':hashlib.sha256((args.out/'root-results.jsonl').read_bytes()).hexdigest(),
                 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                 'elapsed_seconds':time.monotonic()-start,
                 'peak_resident_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        check(summary['peak_resident_kib']<=256*1024,'resident-memory budget')
        with (args.out/'summary.json').open('x') as f:json.dump(summary,f,indent=2,sort_keys=True);f.write('\n')
        progress(json.dumps(summary,sort_keys=True))
    except Exception as exc:
        with (args.out/'failure.json').open('x') as f:json.dump({'error':repr(exc)},f)
        raise
    finally:
        log.close();signal.alarm(0)

if __name__=='__main__':main()
