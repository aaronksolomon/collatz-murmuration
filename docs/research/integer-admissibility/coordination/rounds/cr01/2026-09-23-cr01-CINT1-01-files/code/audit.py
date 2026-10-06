#!/usr/bin/env python3
"""Independent bounded CINT1 audit. Standard library only; exact comparisons."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import prod
from functools import lru_cache
from pathlib import Path
import hashlib, json, signal, time

OUT = Path(__file__).with_name('audit.json')
start = time.process_time()
report = {'status':'running', 'groups':{}, 'failures':[], 'visits':0}

def checkpoint():
    raw = Path(__file__).read_bytes()
    report['source_sha256'] = hashlib.sha256(raw).hexdigest()
    report['source_git_blob'] = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    report['cpu_seconds'] = time.process_time()-start
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True)+'\n')

def visit():
    report['visits'] += 1
    if report['visits'] > 500000:
        raise RuntimeError('Preregistered complete-visit limit exceeded')

def check(ok, label, detail=None):
    if not ok:
        report['failures'].append({'label':label, 'detail':repr(detail)})
        checkpoint()
        raise AssertionError((label, detail))

def cost(x):
    return F(3*x+1, 3*x)

def inventory(grid, caps):
    used=[]
    for cap in sorted(caps, reverse=True):
        eligible=[k for k in grid if k<=cap and (not used or k<used[-1])]
        if not eligible: return None
        used.append(max(eligible))
    return sorted(used)

def transport_opt(grid, entrances, caps):
    z=inventory(grid,caps)
    if z is None: return None
    free=set(range(len(caps))); assign={}
    for k in reversed(z):
        i=min((i for i in free if caps[i]>=k), key=lambda i:(entrances[i],i))
        assign[i]=k; free.remove(i)
    return prod(cost(entrances[i]+8*assign[i]) for i in range(len(caps)))

@lru_cache(None)
def iterate(x, ell):
    word=[]
    for _ in range(ell):
        b=x%2; word.append(b); x=(3*x+1)//2 if b else x//2
    return x, tuple(word)

def oddnext(x):
    x=3*x+1
    return x//(x & -x)

def optimizer_checks():
    counts={'models':0,'feasible':0,'common_cap_gaps':0,'one_grid_models':0}
    for grid in ((0,1,2,3),(0,2,3),(1,3,4)):
        for n in range(1,4):
            for ent in product((1,3,5),repeat=n):
                for caps in product((1,2,3,4),repeat=n):
                    counts['models']+=1; vals=set()
                    for ks in permutations(grid,n):
                        if all(k<=c for k,c in zip(ks,caps)):
                            visit(); vals.add(prod(cost(r+8*k) for r,k in zip(ent,ks)))
                    got=transport_opt(grid,ent,caps)
                    check((got is None)==(not vals),'T1 feasibility',(grid,ent,caps))
                    if not vals: continue
                    counts['feasible']+=1
                    check(got==min(vals),'T1 optimum',(grid,ent,caps,got,min(vals)))
                    if len(set(caps))==1:
                        counts['common_cap_gaps']+=1
                        ks=sorted(inventory(grid,caps),reverse=True); rs=sorted(ent)
                        p0=prod(cost(r+8*k) for r,k in zip(rs,ks)); candidates=[]
                        pred=[k for k in grid if k<ks[-1]]
                        if pred:
                            alt=ks[:-1]+[max(pred)]
                            candidates.append(prod(cost(r+8*k) for r,k in zip(rs,alt)))
                        for i in range(n-1):
                            if rs[i]<rs[i+1]:
                                alt=ks.copy(); alt[i],alt[i+1]=alt[i+1],alt[i]
                                candidates.append(prod(cost(r+8*k) for r,k in zip(rs,alt)))
                        spectrum=sorted(vals)
                        check(p0==spectrum[0],'T2 minimum')
                        check((min(candidates) if candidates else None)==(spectrum[1] if len(spectrum)>1 else None),'T2 first gap',(grid,ent,caps))
    for grid in ((1,3,5,7,9),(1,5,7,11)):
        for n in range(1,4):
            for caps in product(grid,repeat=n):
                counts['one_grid_models']+=1
                vals=set()
                for xs in permutations(grid,n):
                    if all(x<=c for x,c in zip(xs,caps)):
                        visit(); vals.add(prod(cost(x) for x in xs))
                z=inventory(grid,caps)
                check((z is None)==(not vals),'B feasibility')
                if z is None: continue
                p0=prod(map(cost,z)); alt=[]
                check(p0==min(vals),'B min')
                for i,x in enumerate(z):
                    pred=[v for v in grid if v<x]
                    if pred and (i==0 or max(pred)>z[i-1]):
                        alt.append(p0*cost(max(pred))/cost(x))
                spectrum=sorted(vals)
                check((min(alt) if alt else None)==(spectrum[1] if len(spectrum)>1 else None),'C first gap',(grid,caps))
    report['groups']['optimizers']=counts; checkpoint()

def repair_checks():
    counts={'models':0,'feasible_inventory_visits':0,'F_injective':0,'both_injective':0,'forced_reject_models':0}
    for cap in range(7):
        grids=[[r+512*k for k in range(cap+1) if (r+512*k)%3] for r in (305,307)]
        for multiplicities in product((1,2),repeat=2):
            counts['models']+=1
            if any(len(g)<m for g,m in zip(grids,multiplicities)): continue
            z=[a for g,m in zip(grids,multiplicities) for a in g[-m:]]
            gamma={}; forced=set()
            for g,m in zip(grids,multiplicities):
                for a in g[-m:]:
                    pos=g.index(a)
                    if pos: gamma[a]=cost(g[pos-1])/cost(a)
                    else: forced.add(a)
            p0=prod(map(cost,z)); fs={a:iterate(a,9)[0] for a in z}; gs={a:oddnext(a) for a in z}
            fibers={}
            for a in z: fibers.setdefault(fs[a],[]).append(a)
            single=F(1)
            for fiber in fibers.values():
                fixed=forced.intersection(fiber)
                if len(fixed)>1: single=None; break
                retained=next(iter(fixed)) if fixed else max(fiber,key=gamma.get)
                single*=prod(gamma[a] for a in fiber if a!=retained)
            joint=[]
            for mask in range(1<<len(z)):
                kept={a for i,a in enumerate(z) if mask>>i&1}
                if forced<=kept and len({fs[a] for a in kept})==len(kept) and len({gs[a] for a in kept})==len(kept):
                    joint.append(prod(gamma[a] for a in z if a not in kept))
            joint=min(joint) if joint else None
            if single is None or joint is None: counts['forced_reject_models']+=1
            for groups in product(*(list(combinations(g,m)) for g,m in zip(grids,multiplicities))):
                xs=sum(groups,()); visit(); counts['feasible_inventory_visits']+=1
                p=prod(map(cost,xs)); goodF=len({iterate(x,9)[0] for x in xs})==len(xs)
                goodG=len({oddnext(x) for x in xs})==len(xs)
                if goodF:
                    counts['F_injective']+=1
                    check(single is not None and p>=p0*single,'CR lower bound',(cap,multiplicities,xs))
                if goodF and goodG:
                    counts['both_injective']+=1
                    check(joint is not None and p>=p0*joint,'2C lower bound',(cap,multiplicities,xs))
    report['groups']['repair']=counts; checkpoint()

def affine_checks():
    counts={'cycles':0,'motif_gate_cycles':0,'sharp_variance_cases':0}
    motifs={(0,1),(0,2),(0,1,2),(0,2,1),(0,2,3,1)}
    for a in (1,2,3,5):
        for b in sorted({a+1,2*a,3*a+1}):
            dlt=b-a
            for n in range(2,7):
                for states in combinations(range(7),n):
                    for tail in permutations(states[1:]):
                        visit(); counts['cycles']+=1
                        xs=(states[0],)+tail; ys=xs[1:]+xs[:1]
                        labels=[b*y-a*x for x,y in zip(xs,ys)]; width=max(labels)-min(labels)
                        check(width>=dlt*(max(xs)-min(xs))+2*a,'K1 span')
                        check(all(width>=b*abs(y-x)+a for x,y in zip(xs,ys)),'K1 jump')
                        if width<3*b+a:
                            counts['motif_gate_cycles']+=1
                            check(tuple(x-xs[0] for x in xs) in motifs,'K2 motifs',(a,b,xs,width))
                        vr_num=n*sum(v*v for v in labels)-sum(labels)**2
                        vx_num=n*sum(x*x for x in xs)-sum(xs)**2
                        energy=sum((y-x)**2 for x,y in zip(xs,ys))
                        check(vr_num==dlt*dlt*vx_num+a*b*n*energy,'V1 identity')
                        bound12=dlt*dlt*(n*n-1)*n*n+12*a*b*(4*n*n-6*n)
                        check(12*vr_num>=bound12,'V1 lower bound',(a,b,xs))
                        if 12*vr_num==bound12: counts['sharp_variance_cases']+=1
    report['groups']['affine']=counts; checkpoint()

def family_checks():
    for k in range(21):
        check(iterate(305+1536*k,9)[0]==49+243*k==iterate(307+1536*k,9)[0],'CFOX diamond',k)
    for h in range(1,4):
        ell=18*h+2; q=1<<ell; ra=(8*q-5)//9; rb=(5*q-2)//6
        for k in (1,2):
            check(iterate(ra+q*k,ell)==(8+9*k,(1,1)+(0,)*(ell-2)),'RABT cylinder A',(h,k))
            check(iterate(rb+q*k,ell)==(8+9*k,(1,)+(0,)*(ell-2)+(1,)),'RABT cylinder B',(h,k))
            check((ra+q*k)%3 and (rb+q*k)%3,'RABT units')
    n,u=485,306; a=3**u; b=2**n; dlt=b-a
    low=a+b//4-3*2**(u-1); high=sum(2**((t*n)//u)*3**(u-1-t) for t in range(u))
    constant=5*3**(u-2)+2**(n-2); receipts=[]
    for period in (4,5,1000):
        if period%2==0: ranks=list(range(0,period,2))+list(range(period-1,0,-2))
        else: ranks=[0]+list(range(1,period-1,2))+[period-1]+list(range(period-3,1,-2))
        check(sorted(ranks)==list(range(period)),'zigzag population')
        nxt=ranks[1:]+ranks[:1]; eta=[b*y-a*x for x,y in zip(ranks,nxt)]
        lb=low-12*min(eta); ub=high-12*max(eta)
        rmin=(lb+dlt-1)//dlt; root=rmin+(7-rmin)%12
        check(dlt*root<=ub,'H1 exact fitting inequality',period)
        xs=[root+12*k for k in ranks]; ys=xs[1:]+xs[:1]; labels=[]
        for x,y in zip(xs,ys):
            visit(); label=b*y-a*x; labels.append(label)
            check(x%12==7 and x>0 and low<=dlt*x<=high,'H1 state window',period)
            check(low<=label<=high and (label-constant)%12==0,'H1 hull target',period)
        energy=sum((y-x)**2 for x,y in zip(xs,ys))
        check(energy==144*(4*period-6),'H1 energy')
        check(max(labels)-min(labels)==12*(4*a+(period-(3 if period%2==0 else 2))*dlt),'H1 width')
        actual,word=iterate(root,n)
        receipts.append({'period':period,'first_state':root,'first_prescribed_endpoint':ys[0], 'maximum_state':max(xs),'root_integer_cap':high//dlt,'actual_endpoint':actual,'actual_odd_count':sum(word),'block_attained':actual==ys[0] and sum(word)==u})
    report['groups']['families']={'diamond_parameters':21,'RABT_h_values':3,'hull_edge_checks':1009,'hull_witnesses':receipts}; checkpoint()

# Capacity matching is implemented independently as a small expanded-bin DFS.
def match(domains, capacities):
    used={k:0 for k in capacities}
    domains=sorted(domains,key=len)
    def rec(i):
        if i==len(domains): return True
        for binid in domains[i]:
            if used[binid]<capacities[binid]:
                used[binid]+=1
                if rec(i+1): return True
                used[binid]-=1
        return False
    return rec(0)

def atom_checks():
    fixtures=[(0,0,9,None),(1,1,13,None),(1,1,20,1),(2,4,22,None),(2,4,40,1),(2,7,31,0),(3,13,45,None),(1,2,17,2)]
    count=0
    for size in range(1,5):
        for ids in combinations(range(len(fixtures)),size):
            count+=1
            domains=[fixtures[i] for i in ids]
            nodes={(0,0)}
            for q,r,c,ex in domains:
                nodes.add((q,r))
                if ex is not None: nodes.add((q+1,r+3**q*ex))
            def contains(node,y):
                q,r=node; return y%(3**q)==r
            def descendant(child,parent):
                return child[0]>parent[0] and child[1]%(3**parent[0])==parent[1]
            children={v:[c for c in nodes if descendant(c,v) and not any(descendant(c,w) and descendant(w,v) for w in nodes)] for v in nodes}
            def cylcount(node, ceiling):
                q,r=node; modulus=3**q; pos=r if r else modulus
                return max(0,1+(ceiling-pos)//modulus)
            def atomcount(node,ceiling):
                return cylcount(node,ceiling)-sum(cylcount(c,ceiling) for c in children[node])
            breaks=[0]+sorted({d[2] for d in domains}); bins={}; bin_members={}
            for v in nodes:
                for lo,hi in zip(breaks,breaks[1:]):
                    vals=[x for x in range(lo+1,hi+1) if contains(v,x) and not any(contains(c,x) for c in children[v])]
                    cap=atomcount(v,hi)-atomcount(v,lo)
                    check(cap==len(vals),'atom count',(v,lo,hi))
                    if vals: bins[(v,hi)]=cap; bin_members[(v,hi)]=vals
            direct=[]; compressed=[]
            for q,r,ceiling,ex in domains:
                vals={x for x in range(1,ceiling+1) if x%(3**q)==r and (ex is None or x%(3**(q+1))!=r+3**q*ex)}
                direct.append(vals); eligible=[]
                for key,vs in bin_members.items():
                    inclusion=[x in vals for x in vs]
                    check(all(inclusion) or not any(inclusion),'atom membership signature')
                    if all(inclusion): eligible.append(key)
                compressed.append(eligible)
            check(match(direct,{x:1 for x in range(1,46)})==match(compressed,bins),'atom flow equivalence',ids)
    report['groups']['atom_flow']={'instances':count}; checkpoint()

def timeout(signum, frame):
    raise TimeoutError('Preregistered 45-second CPU limit')

signal.signal(signal.SIGPROF,timeout)
signal.setitimer(signal.ITIMER_PROF,45)
try:
    optimizer_checks(); repair_checks(); affine_checks(); family_checks(); atom_checks()
    report['status']='completed'
except BaseException as exc:
    report['status']='stopped'; report['exception']=repr(exc)
    raise
finally:
    signal.setitimer(signal.ITIMER_PROF,0)
    checkpoint()
    print(json.dumps(report,indent=2,sort_keys=True))
