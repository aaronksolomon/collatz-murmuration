#!/usr/bin/env python3
n=217_976_794_617
u=137_528_045_312
RHO=1_568_693
DREF=7_153
LO=1<<71
HI=1<<75
STEP_CAP=4096
BIT_CAP=4096

def m(t):
    return (n*t)//u

def mref(t):
    return (19*t)//12

def v2(a):
    c=0
    while a and a%2==0:
        a//=2
        c+=1
    return c

def crt(a,A,b,B):
    x=a + A*(((b-a)*pow(A,-1,B))%B)
    return x,A*B

def head_residue(s):
    A=1<<(s+1)
    return (((1<<s)-RHO)*pow(DREF,-1,A))%A

def terminal_root_residue(T):
    B=3**T
    rho=0
    for j in range(T):
        t=u-T+j
        rho=(rho + pow(2,m(t),B)*pow(3,T-1-j,B))%B
    return (rho*pow(pow(2,n,B),-1,B))%B

def local_suffix_data(T):
    p=u-T
    mp=m(p)
    B=3**(T+1)
    rho=0
    for j in range(T):
        t=p+j
        rho=(rho + pow(2,m(t)-mp,B)*pow(3,T-1-j,B))%B
    return n-mp,rho

def slope_fail(x):
    y=x
    odd=0
    maxbits=y.bit_length()
    for N in range(1,STEP_CAP+1):
        if y&1:
            odd+=1
            y=(3*y+1)//2
        else:
            y//=2
        maxbits=max(maxbits,y.bit_length())
        if maxbits>BIT_CAP:
            return ('bit-cap',N,None,odd,maxbits)
        gap=65*odd-41*N
        if gap<=0:
            return ('slope-fail',N,gap,odd,maxbits)
    return ('survives-cap',STEP_CAP,65*odd-41*STEP_CAP,odd,maxbits)

classes=[]
for r in range(1,29):
    if mref(r)-mref(r-1)==2:
        s=mref(r)-1
        classes.append((r,s))

assert [r for r,s in classes]==[
    2,4,6,7,9,11,12,14,16,18,19,21,23,24,26,28
]

rows=[]
t1_steps=t2_steps=0
t1_in=t2_in=0
t2_allowed=0

for r,s in classes:
    T0=0
    while (1<<(s+1))*3**T0 <= HI:
        T0+=1
    A=1<<(s+1)
    a=head_residue(s)

    B=3**T0
    b=terminal_root_residue(T0)
    x1,mod1=crt(a,A,b,B)
    assert mod1>HI
    t1=None
    if LO<=x1<HI:
        t1_in+=1
        assert v2(DREF*x1+RHO)==s
        t1=slope_fail(x1)
        assert t1[0]=='slope-fail'
        t1_steps+=t1[1]

    T=T0-1
    base=3**T
    lift=3**T0
    d,rho_lift=local_suffix_data(T)
    b2=(rho_lift%base)*pow(pow(2,d,base),-1,base)%base
    assert b2==terminal_root_residue(T)

    lifts=[]
    for j in range(3):
        br=b2+j*base
        numer=(pow(2,d,lift)*br-rho_lift)%lift
        assert numer%base==0
        entry=(numer//base)%3
        lifts.append((j,br,entry))

    forbidden=[x for x in lifts if x[2]==0]
    allowed=[x for x in lifts if x[2]!=0]
    assert len(forbidden)==1 and len(allowed)==2
    t2_allowed+=2

    cands=[]
    for j,br,entry in allowed:
        x2,mod2=crt(a,A,br,lift)
        assert mod2>HI
        rr=None
        if LO<=x2<HI:
            t2_in+=1
            assert v2(DREF*x2+RHO)==s
            rr=slope_fail(x2)
            assert rr[0]=='slope-fail'
            t2_steps+=rr[1]
        cands.append((j,entry,x2 if LO<=x2<HI else None,rr))

    rows.append((r,s,T0,x1 if LO<=x1<HI else None,t1,
                 forbidden[0][0],cands,T0+r))

assert len(rows)==16
assert t1_in==9
assert t2_allowed==32
assert t2_in==16
assert t1_steps==250
assert t2_steps==515
assert max((row[4][1] if row[4] else 0) for row in rows)==45
assert max((cand[3][1] if cand[3] else 0)
           for row in rows for cand in row[6])==50
assert {row[7] for row in rows}=={48}
assert max((row[2]-1)+row[0] for row in rows)==47
assert max((row[2]-2)+row[0] for row in rows)==46

print('GECKO independent exact replay: PASS')
print(
    f'classes={len(rows)} t1_in_window={t1_in} t1_steps={t1_steps} '
    f't2_allowed={t2_allowed} t2_in_window={t2_in} t2_steps={t2_steps}'
)
print('all T0+r=48; max(T+r): T1=47, T2=46')
for row in rows:
    r,s,T0,x1,t1,forbid,cands,total=row
    t1desc='absent' if x1 is None else \
        f'x={x1} N={t1[1]} gap={t1[2]}'
    cdesc=[]
    for j,entry,x,rr in cands:
        cdesc.append(
            f'j{j}/e{entry}:'+
            ('absent' if x is None else
             f'x={x} N={rr[1]} gap={rr[2]}')
        )
    print(
        f'r={r:2d} s={s:2d} T0={T0:2d} T0+r={total} '
        f'T1={t1desc}; forbid={forbid}; T2={"; ".join(cdesc)}'
    )
