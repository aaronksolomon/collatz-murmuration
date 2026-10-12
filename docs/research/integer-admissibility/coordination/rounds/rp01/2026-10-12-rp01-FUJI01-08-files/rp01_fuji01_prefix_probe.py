
"""FUJI01/08 preregistered finite prefix-compatible legal bridge pilot."""
import math, json
from decimal import Decimal, localcontext
from pathlib import Path

ROWS=[(485,306,179),(3197,2017,1180),(4757,3001,1756)]
POLICIES=["ascending","descending"]

def vp(v,p):
    if not v:return None
    v=abs(v);e=0
    while v%p==0:e+=1;v//=p
    return e

def residues(word,limit):
    R=0; A=1; C=0; out={}
    for j,bit in enumerate(word[:limit]):
        x,rem=divmod(A*R+C,1<<j)
        assert rem==0
        R+=((bit-x)&1)<<j
        if bit:
            C=3*C+(1<<j);A*=3
        out[j+1]=R
    return out

def run(n,u,z,policy):
    D=(1<<n)-3**u
    assert D>1 and math.gcd(n,u)==1 and 0<z<u and n==u+z
    a=[(t+1)*z//u-t*z//u for t in range(u)]
    mech=sum((1<<(t+t*z//u))*3**(u-t-1) for t in range(u))
    B=1
    while (1<<B)*D<=mech:B+=1
    T=B-2;r=(1<<(B-1))-1;nu=vp(3**(B-1)-1,2)
    L=[0]*(u+1)
    for t in range(T+1):L[t]=t*z//u
    L[T+1]=(B-1)*z//u-nu
    out=dict(n=n,u=u,z=z,policy=policy,B=B,seed=r,nu=nu,T=T,
             m_floor=mech//D,post_gap_height=L[T+1])
    if L[T+1]<0:return {**out,'status':'negative_postgap_height'}
    x=T+1
    while L[x]>0:
        L[x+1]=L[x]-1
        x+=1
    U0=x
    s=pow(z,-1,u);d=min(s,u-s)
    H=2
    while 5*(H*3)+10<d:H*=3
    out.update(U0=U0,s=s,d=d,H=H)
    if H<=2 or not 5*H+10<d:return {**out,'status':'height_not_activated'}
    bump=None
    for start in range(u//4,u//2+1):
        if start<=U0+2:continue
        ones=[]
        cursor=start
        while len(ones)<2*H-1 and cursor<u-H-2:
            if a[cursor]:ones.append(cursor)
            cursor+=1
        if len(ones)<2*H-1:continue
        top=ones[-1]+1;end=top+H
        neigh={(top+s)%u,(top-s)%u}
        if end>=u-1 or end-start>=d or any(q<=U0 or start<=q<=end for q in neigh):continue
        bump=(start,top,end,neigh,set(ones[::2]))
        break
    if bump is None:return {**out,'status':'no_protected_bump'}
    start,top,end,neigh,rises=bump
    for t in range(start,top):L[t+1]=L[t]+(t in rises)
    assert L[top]==H
    for t in range(top,end):L[t+1]=L[t]-1
    assert L[end]==0
    N=u//300
    eligible=[]
    for t in range(2,u-2):
        if a[t-2]!=1 or a[t-1]!=1:continue
        if any(L[j]>0 for j in (t-2,t-1,t,t+1)):continue
        if t-1 in neigh or t in neigh:continue
        if any(L[(t+sign*s)%u]>0 for sign in (-1,1)):continue
        eligible.append(t)
    forbids={1,2,s%u,(-s)%u,(s+1)%u,(s-1)%u,(-s+1)%u,(-s-1)%u}
    forbids|={(-j)%u for j in list(forbids)}
    chosen=[]
    for t in (eligible if policy=='ascending' else reversed(eligible)):
        if all((t-c)%u not in forbids for c in chosen):
            chosen.append(t)
            if len(chosen)==N:break
    out.update(start=start,top=top,end=end,eligible=len(eligible),N_target=N,N_chosen=len(chosen))
    if len(chosen)<N:return {**out,'status':'too_few_gadgets'}
    for t in chosen:L[t-1]=1;L[t]=2
    g=[a[t]+L[t]-L[t+1] for t in range(u)]
    assert min(g)>=0 and sum(g)==z and L[0]==L[u]==0
    word=[]
    for gap in g:word.extend([1]+[0]*gap)
    assert len(word)==n and sum(word)==u
    actual=sum((1<<(t+t*z//u-L[t]))*3**(u-1-t) for t in range(u))
    M=max(L)
    ht=[0]*u
    for t in range(u):ht[t*z%u]=L[t]
    q=[(1<<(M+1))-(1<<(M-ht[-1]))]
    q.extend((1<<(M-ht[j]))-(1<<(M-ht[j-1])) for j in range(1,u))
    rt=top*z%u
    hi_ok=(1<=rt<=z-1 and q[rt]==(1<<(M-H))-(1<<M)
           and q[rt+1]==(1<<M)-(1<<(M-H)) and vp(q[rt],3)==1+vp(H//2,3))
    ga_ok=all(q[t*z%u]==-3*(1<<(M-2)) and vp(q[t*z%u],3)==1 for t in chosen)
    caps=residues(word,min(n,4*B))
    horizon=B+nu
    prefix_ok=(caps[B]==caps[horizon]==r and r*D<mech
               and caps[B]==(actual*pow(D,-1,1<<B))%(1<<B))
    assert prefix_ok and hi_ok and ga_ok
    V=sum(abs(L[t+1]-L[t]) for t in range(u))
    eta=math.expm1(math.log1p(D/(3**u))/u)
    E_B=math.ceil(math.log2(2+(2**M)/eta))
    with localcontext() as c:
        c.prec=16
        loss=str(Decimal(mech-actual)/Decimal(mech))
        needed=str(Decimal(mech-r*D)/Decimal(mech))
    fail=next(((b,v) for b,v in caps.items() if b>horizon and v*D>mech),None)
    out.update(status='verified',peak_rank=rt,max_height=M,gapmax=max(g),
               expected_high_depth=1+vp(H//2,3),num_v3_one=sum(bool(v) and vp(v,3)==1 for v in q[1:]),
               support=sum(v>0 for v in L[:-1]),V=V,EG_B=E_B,EG_capacity=(V+1)*E_B+1,
               EG_reject=(n>(V+1)*E_B+1),R_B=caps[B],R_horizon=caps[horizon],
               horizon=horizon,prefix_ok=prefix_ok,hi_ok=hi_ok,gadgets_ok=ga_ok,
               rho_mod_D_zero=(actual%D==0),loss_fraction=loss,seed_needed_fraction=needed,
               seed_matches_full_rho=(actual==r*D),
               first_later_cylinder_fail=(dict(b=fail[0],residue=fail[1]) if fail else None))
    return out

def main():
    results=[run(*x,mode) for x in ROWS for mode in POLICIES]
    (Path(__file__).parent/'results.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))

if __name__=='__main__':main()
