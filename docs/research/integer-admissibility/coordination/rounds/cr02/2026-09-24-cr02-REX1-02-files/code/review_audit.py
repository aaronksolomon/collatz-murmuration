"""Independent bounded CR-02 review checks; see the accompanying run.md."""
from __future__ import annotations
import itertools, json, math, sys, time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


def require(test: bool, message: str) -> None:
    if not test:
        raise AssertionError(message)


def emit(out: Path, event: dict) -> None:
    out.mkdir(parents=True, exist_ok=True)
    with (out / 'progress.jsonl').open('a') as f:
        f.write(json.dumps(event, sort_keys=True) + '\n')
    print(json.dumps(event, sort_keys=True), flush=True)


def rise(L: tuple | list) -> int:
    return sum(max(0, L[(t+1) % len(L)]-v) for t, v in enumerate(L))


def variation(A: tuple | list, heights: tuple | list) -> int:
    return rise(heights)


def profiles(a: list[int]):
    def extend(L: tuple[int, ...]):
        if len(L) == len(a):
            yield L
        else:
            for h in range(L[-1] + a[len(L)-1] + 1):
                yield from extend(L + (h,))
    yield from extend((0,))


def small(out: Path) -> dict:
    c = Counter()
    for n in range(5, 15):
        for u in range(3, n):
            z = n-u
            if not (0 < z < u and math.gcd(u,z)==1 and 2**n-3**u>1):
                continue
            m = [t*n//u for t in range(u+1)]
            a = [m[t+1]-m[t]-1 for t in range(u)]
            ps = list(profiles(a)); c['rows'] += 1; c['profiles'] += len(ps)
            for L in ps:
                O = [t for t in range(u) if L[(t+1)%u] == L[t]+1]
                A = sorted({0,1,u-1,*O,*[(t+1)%u for t in O]})
                require(len(O)==rise(L), 'rise count')
                require(len(A)<=min(u,2*rise(L)+3), 'cover budget')
                require(rise([L[t] for t in A])==rise(L), 'cover variation')
                require(all(L[(t+1)%u]<=L[t] for t in range(u) if t not in O), 'hidden rise')
                c['cover_records'] += 1
            for mask in range(1 << (u-1)):
                A = (0,) + tuple(t for t in range(1,u) if mask >> (t-1) & 1)
                groups = defaultdict(list)
                for L in ps:
                    groups[tuple(L[t] for t in A)].append(L)
                for hs, completions in groups.items():
                    V = rise(hs); c['anchor_groups'] += 1
                    require(min(map(rise,completions))==V, 'minimum rise')
                    known = dict(zip(A, hs))
                    AA = (*A,u); hh = (*hs,hs[0])
                    for R in range(z):
                        feasible = [L for L in completions if rise(L)<=R]
                        require(bool(feasible)==(V<=R), 'rise feasibility')
                        if not feasible:
                            continue
                        for j in range(len(A)):
                            p,q = AA[j:j+2]; hp,hq = hh[j:j+2]
                            for i in range(p+1,q):
                                lo = max(0,hq-sum(a[i:q]),min(hp,hq)-(R-V))
                                hi = min(hp+sum(a[p:i]),max(hp,hq)+(R-V))
                                actual = {L[i] for L in feasible}
                                require(actual==set(range(lo,hi+1)), 'one-point envelope')
                                c['envelope_checks'] += 1
            emit(out, {'phase':'small-row','n':n,'u':u,'profiles':len(ps)})
    floors = {1:1,2:1,4:0,5:2,7:3,8:4}; minima = {r:99 for r in floors}
    for Y in range(1,1000,2):
        if Y%3==0: continue
        for k in range(1,13):
            raw=(1<<k)*Y-1
            expected=(raw%3==0 and raw//3>0 and raw//3%2==1 and raw//3%3!=0)
            require(expected == (((1<<k)*Y)%9 in (4,7)), 'PRE equivalence')
            c['pre_checks'] += 1
        for h,hp in itertools.product(range(8),repeat=2):
            raw=(1<<(2+h))*Y-1
            if raw%3 or (raw//3)%3==0: continue
            Z=raw//3; k=1+hp-h
            if k<1: continue
            raw2=(1<<k)*Z-1
            if raw2%3 or (raw2//3)%3==0: continue
            require(max(h,hp)>=floors[Y%9], 'terminal floor')
            minima[Y%9]=min(minima[Y%9],max(h,hp)); c['two_edge_checks']+=1
    require(minima==floors, 'terminal minima attained across test residues')
    controls=[(0,0,1,1,2,1,0,0,0,1,1,0,0),(0,0,1,1,2,0,0,0,0,1,1,1,0),(0,0,1,1,2,0,0,1,0,1,1,0,0)]
    require([rise(L) for L in controls]==[3,3,4], 'control rises')
    require(all(Counter(L)==Counter(controls[0]) for L in controls), 'control histogram')
    A=(0,1,2,3,4,8,9,12)
    require(all(tuple(L[t] for t in A)==tuple(controls[0][t] for t in A) for L in controls), 'control anchors')
    return {'status':'passed','counts':dict(c),'terminal_floors':floors,'controls_checked':3}


def oddnext(x: int) -> int:
    x=3*x+1
    return x // (x & -x)


def steps(x: int, ell: int) -> tuple[int,str]:
    word=''
    for _ in range(ell):
        word += str(x%2); x=(3*x+1)//2 if x%2 else x//2
    return x,word


def witness(out: Path) -> dict:
    n,u=24727,15601; z=n-u; alpha=3**u; D=2**n-alpha
    require(D>1 and math.gcd(u,z)==1 and alpha>=15000*D, 'fixed row gates')
    m=[t*n//u for t in range(u+1)]; a=[m[t+1]-m[t]-1 for t in range(u)]
    weights=[]; w=alpha//3
    for t in range(u):
        weights.append(w)
        if t+1<u: w=(w << (m[t+1]-m[t]))//3
    mech=sum(weights); E0={t for t in range(u) if a[t]==0}
    L7=[int(t in E0-{0}) for t in range(u)]; L6=L7.copy(); L6[7]=0; L6[6]=1
    E=[t for t in range(10,u-2,2) if a[t-1]==1]; q=1+len(E)//2; S=set(E[:q-1])
    L4=[int(t not in (0,1,u-1)) for t in range(u)]
    for t in S|{4}: L4[t]=2
    Lb6=L4.copy(); Lb6[4]=1; Lb6[6]=2
    sources={'low7':L7,'low6':L6,'high4':L4,'high6':Lb6}; rot={}
    for name,L in sources.items():
        require(all(L[(t+1)%u]<=L[t]+a[t] for t in range(u)), 'legal source '+name)
        for start in (0,1,u-1):
            total=0; w=alpha//3
            for s in range(u):
                t=(start+s)%u; total += w*(4>>L[t])
                if s+1<u: w=(w << (1+a[t]))//3
            rot[name,start]=total
        emit(out, {'phase':'source-kernel','source':name})
    require(rot['low6',0]-rot['low7',0]==1024*3**(u-8), 'height-one width')
    require(rot['high6',0]-rot['high4',0]==64*3**(u-7), 'height-two width')
    specs=[('CFOX-original','low7','low6',31,72,2,1,154642999),('CFOX-paired','low7','low6',175,216,2,1,None),('TIGR-S1A','high4','high6',67,108,1,2,94519615),('TIGR-S1B','low7','low6',31,216,2,1,154643071)]
    results=[]
    for label,left,right,res,mod,ell,H,expected in specs:
        L,R=sources[left],sources[right]; nl,nr=rot[left,0],rot[right,0]
        require(Counter(L)==Counter(R) and rise(L)==rise(R), 'common record')
        x=res+mod*((Fraction(nl,4*D)-res)//mod+1)
        require(nl<4*D*x<nr and (expected is None or x==expected), 'interior root')
        tau=Fraction(4*D*x-nl,nr-nl)
        anchors=(x,(3*x+1)//2,(4*x-1)//3)
        for t,value in zip((0,1,u-1),anchors):
            mixed=Fraction((tau.denominator-tau.numerator)*rot[left,t]+tau.numerator*rot[right,t],tau.denominator*4*D)
            require(mixed==value,'independent Green anchor')
        require(x%4==3 and (4*x)%3==1,'PS boundary pins')
        lower=alpha+(2**n)//4-3*2**(u-1)
        require(lower<=D*x<=mech,'PS root hull')
        require(all(s>0 and s%2 and s%3 for s in anchors) and len(set(anchors))==3,'integer anchors')
        require(len({oddnext(s) for s in anchors})==3,'OddNext injection')
        starts=(anchors[0],anchors[2]) if ell==2 else (anchors[0],)
        actual=[steps(s,ell) for s in starts]
        require([w for _,w in actual]==(['11','10'] if ell==2 else ['1']), 'actual words')
        require(len({v for v,_ in actual})==len(starts),'endpoint injection')
        hist=Counter(L); r=rise(L); sigma=u-hist[0]; loss=mech-D*x
        require(1<=r<=sigma and H<=r<=z-1,'rise metadata')
        require(12*loss>sigma*alpha and 9*loss>r*alpha,'root-loss metadata')
        ell0=0
        while (1<<ell0)*D<2*mech: ell0+=1
        require(3*r>=hist[0] and hist[0]<=(2*ell0+1)*3**ell0,'zero-height entropy gate')
        for d in range(1,ell+1):
            N=len({word[:d] for _,word in actual})
            require(3*r>=N and N<=(2*d+1)*3**d,'observed entropy gate')
        Y=anchors[2]; pre=[h for h in range(H+1) if (pow(2,2+h,9)*(Y%9))%9 in (4,7)]
        pairs=[]
        for h,hp in itertools.product(range(H+1),repeat=2):
            raw=(1<<(2+h))*Y-1; k=1+hp-h
            if raw%3 or (raw//3)%3==0 or k<1: continue
            raw2=(1<<k)*(raw//3)-1
            if raw2%3==0 and (raw2//3)%3!=0: pairs.append((hp,h))
        require(not pairs,'submitted S1 two-edge rejection')
        if label!='TIGR-S1B': require(not pre, 'submitted S1 one-edge rejection')
        row={'label':label,'root':x,'anchors':anchors,'histogram':dict(hist),'rise':r,'observed_endpoints':[v for v,_ in actual],'pre_heights':pre,'two_edge_pairs':pairs,'green_anchors_checked':3,'exact_saturation':'constant anchors and ceiling-attaining feasible tuple'}
        results.append(row); emit(out,{'phase':'witness','label':label,'root':x,'status':'passed'})
    toggles=[t for t in range(1,u) if a[t]==0 and a[(t-1)%u]==a[(t-2)%u]==1]
    require(len(toggles)==2*z-u-1,'independent-toggle count')
    moved=L7.copy()
    for t in toggles: moved[t]=0; moved[t-1]=1
    require(Counter(moved)==Counter(L7) and rise(moved)==rise(L7),'all-toggle record')
    require(all(moved[(t+1)%u]<=moved[t]+a[t] for t in range(u)),'all-toggle legality')
    return {'status':'passed','row':[n,u,z],'mechanical_root_floor':mech//D,'witnesses':results,'kernel_checks':12,'height_one_toggle_exponent':len(toggles),'height_two_count_bits':math.comb(len(E)+2,q).bit_length()}


def main() -> None:
    if len(sys.argv)!=3 or sys.argv[1] not in ('small','witness'):
        raise SystemExit('usage: review_audit.py small|witness OUTDIR')
    phase=sys.argv[1]; out=Path(sys.argv[2]); t=time.monotonic()
    try:
        result=(small if phase=='small' else witness)(out)
    except Exception as exc:
        emit(out,{'phase':phase,'status':'failed','error':repr(exc)})
        raise
    result.update(phase=phase,wall_seconds=time.monotonic()-t,python=sys.version.split()[0])
    (out/(phase+'.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    emit(out,{'phase':phase,'status':result['status'],'wall_seconds':result['wall_seconds']})

if __name__=='__main__':
    main()
