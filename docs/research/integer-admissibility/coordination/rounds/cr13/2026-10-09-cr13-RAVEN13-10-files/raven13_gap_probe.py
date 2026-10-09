"""RAVEN13/10 gap-closure arithmetic probe (Python 3 stdlib only)."""
from itertools import islice
import json
ROWS=((4,7),(5,8),(13,21),(13,22),(17,27))
MAX_WORDS_PER_ROW=400
MAX_ROOTS_PER_CLASS=8
MAX_ROOT=500
MAX_CHECKS=200000

def legal_words(u,n):
    m=[t*n//u for t in range(u+1)]
    def rec(t,H,e):
        if t==u:
            if H[-1]==0 and max(H)<=2: yield tuple(e),tuple(H)
            return
        for v in range(3):
            exp=m[t+1]-m[t]+H[-1]-v
            if 1<=exp<=3 and (t<u-1 or v==0):
                yield from rec(t+1,H+[v],e+[exp])
    yield from rec(0,[0],[])

def numerator(e):
    total=E=0
    for t,a in enumerate(e):
        total+=(1<<E)*3**(len(e)-1-t)
        E+=a
    return total

def root_class(e,t,b):
    E=A=0
    for i in range(t):
        A=3*A+(1<<E);E+=e[i]
    m2=1<<(E+1)
    r2=((1<<E)-A)*pow(3,-t,m2)%m2
    F=B=0
    for j in range(1,b+2):
        B=(1<<e[-j])*B+3**(j-1);F+=e[-j]
    m3=3**(b+1)
    r3=B*pow(2,-F,m3)%m3
    mod=m2*m3
    r=(r2+m2*(((r3-r2)*pow(m2,-1,m3))%m3))%mod
    first=r or mod
    return mod,[first+i*mod for i in range(MAX_ROOTS_PER_CLASS) if first+i*mod<=MAX_ROOT]

def actual_arms(e,x,t,b):
    y=x
    for a in e[:t]:
        v=3*y+1
        if v%(1<<a): return False
        y=v//(1<<a)
        if y<=0 or y%2==0: return False
    z=x
    for a in reversed(e[-b-1:]):
        v=(1<<a)*z-1
        if v%3: return False
        z=v//3
        if z<=0 or z%2==0: return False
    return True

def main():
    counts={};checks=found=closed=0;first=None
    for u,n in ROWS:
        D=(1<<n)-3**u
        if D<=0: continue
        words=hits=0
        for e,H in islice(legal_words(u,n),MAX_WORDS_PER_ROW):
            words+=1;rho=numerator(e)
            for t in (1,2,3):
                for b in (1,2,3):
                    if t+b>=u or b+1>u: continue
                    mod,roots=root_class(e,t,b)
                    for x in roots:
                        checks+=1
                        if checks>MAX_CHECKS: raise RuntimeError("check cap exceeded")
                        if not actual_arms(e,x,t,b): continue
                        delta=rho-D*x
                        if not delta: closed+=1;continue
                        assert delta%mod==0,(u,n,e,t,b,x,"CRT")
                        assert (1<<max(H))*abs(delta)>3**(t+b+1),(u,n,e,t,b,x,"strict")
                        found+=1;hits+=1
                        if first is None:
                            first=dict(u=u,n=n,D=D,e=e,H=H,t=t,b=b,gap=u-t-b,x=x,defect=delta,crt_modulus=mod)
        counts[f"{u},{n}"]=dict(legal_words=words,nonclosed_witnesses=hits)
    print(json.dumps(dict(rows=counts,checks=checks,nonclosed_verified=found,closed=closed,first_witness=first),sort_keys=True,indent=2))

if __name__=="__main__": main()
