#!/usr/bin/env python3
import argparse, json, os, resource, signal
from fractions import Fraction

N = 3550956192638534
U = 2240403915564471
Z = N - U
BASIN = 1 << 71
SERIES_N = 220
MAX_VISITS = 5000
MAX_PREFIXES = 8
visits = 0

def visit(k=1):
    global visits
    visits += k
    if visits > MAX_VISITS:
        raise RuntimeError('visit cap exceeded')

def limits():
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    resource.setrlimit(resource.RLIMIT_AS, (128*1024*1024, 128*1024*1024))
    signal.alarm(30)

def ln_bounds_int(x):
    y = Fraction(x-1, x+1)
    y2 = y*y
    term = y
    s = Fraction(0)
    for k in range(SERIES_N+1):
        visit()
        s += term / (2*k+1)
        term *= y2
    low = 2*s
    tail = 2*(y**(2*SERIES_N+3)) / ((2*SERIES_N+3)*(1-y2))
    return low, low+tail

def summary(x):
    return {'ratio_18': format(x.numerator/x.denominator,'.18e'),
            'num_bits': x.numerator.bit_length(), 'den_bits': x.denominator.bit_length()}

def a(t):
    return ((t+1)*Z)//U - (t*Z)//U

def m(t):
    return (t*N)//U

def prefix_rho(tau):
    rho=0
    for s in range(tau):
        visit()
        rho = 3*rho + (1 << m(s))
    return rho

def v2(x):
    return (x & -x).bit_length()-1

def fixed_head(t0):
    L=[0]*(t0+40)
    L[t0]=1
    cur=1
    edge=t0
    while cur<4:
        if a(edge)==1:
            cur+=1
        L[edge+1]=cur
        edge+=1
    while a(edge)!=1:
        L[edge+1]=4
        edge+=1
    d=edge
    L[d+1]=0
    s=d+1
    while a(s)!=0:
        s+=1
    g=[]
    for t in range(d+1):
        visit()
        g.append(a(t)+L[t]-L[t+1])
    return d,s,g

def follow(x, expected):
    state=x
    for t,gexp in enumerate(expected):
        visit()
        if state<=0 or state%2==0:
            return {'passed':False,'failure':'nonpositive_or_even_state','phase':t}
        y=3*state+1
        gact=v2(y)-1
        if gact!=gexp:
            return {'passed':False,'failure':'gap_mismatch','phase':t,
                    'expected_gap':gexp,'actual_gap':gact}
        state = y >> (gact+1)
    return {'passed':True,'phases_checked':len(expected),'end_state':state}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output',required=True); args=ap.parse_args()
    limits()
    ln2_lo,ln2_hi=ln_bounds_int(2)
    ln3_lo,ln3_hi=ln_bounds_int(3)
    lam_lo=ln3_lo/ln2_hi; lam_hi=ln3_hi/ln2_lo
    eps_lo=Fraction(N)-U*lam_hi; eps_hi=Fraction(N)-U*lam_lo
    if not (0<eps_lo<=eps_hi<1): raise RuntimeError('nearest-upper certification failed')
    xlo=ln2_lo*eps_lo; xhi=ln2_hi*eps_hi
    if not (0<xlo<=xhi<1): raise RuntimeError('delta bound precondition failed')
    delta_lo=xlo; delta_hi=xhi/(1-xhi)
    M_lo=Fraction(U)/(6*delta_hi)
    M_hi=Fraction(2*U)/(3*delta_lo)

    safe=[]
    t=2
    while len(safe)<MAX_PREFIXES and t<256:
        visit()
        if a(t-1)==1:
            j=m(t)-1
            if (1<<j) > M_hi:
                safe.append(t)
        t+=1
    if len(safe)!=MAX_PREFIXES: raise RuntimeError('did not find eight safe prefixes')

    rows=[]
    os.makedirs(os.path.dirname(args.output),exist_ok=True)
    for t0 in safe:
        visit()
        j=m(t0)-1
        c=(t0*Z)//U - 1
        rho=prefix_rho(t0)
        mod=1<<j
        xc=(-rho*pow(pow(3,t0,mod),-1,mod))%mod
        num=pow(3,t0)*xc+rho
        if num%mod: raise RuntimeError('S104 quotient not integral')
        Y=num//mod
        lift_odd=bool(Y&1)

        if xc < BASIN:
            window='below_basin'; first='below_basin'; final='failed'
        elif Fraction(xc)>M_hi:
            window='above_M_upper'; first='above_M_upper'; final='failed'
        elif Fraction(xc)<=M_lo:
            window='definite_inside'
            if xc%3==0:
                first='root_divisible_by_3'; final='failed'
            elif not lift_odd:
                first='even_first_lift'; final='failed'
            else:
                d,s,g=fixed_head(t0); head=follow(xc,g)
                if head['passed']:
                    first='none_through_fixed_head'; final='live'
                else:
                    first='fixed_head_'+head['failure']; final='failed'
        else:
            window='ambiguous_vs_M'
            if xc%3==0:
                first='root_divisible_by_3_if_in_window'; final='failed_if_in_window'
            elif not lift_odd:
                first='even_first_lift'; final='failed'
            else:
                d,s,g=fixed_head(t0); head=follow(xc,g)
                if head['passed']:
                    first='none_through_fixed_head'; final='unresolved_window'
                else:
                    first='fixed_head_'+head['failure']; final='failed'
        rec={'t0':t0,'c':c,'j0':j,'safe_power_gt_M_hi':True,'xc':xc,
             'xc_bits':xc.bit_length(),'xc_mod3':xc%3,'window':window,
             'Y_parity':Y&1,'Y_v2':v2(Y) if Y else None,'first_failure':first,'final':final}
        if 'head' in locals() and (window in ('definite_inside','ambiguous_vs_M')) and xc%3!=0 and lift_odd:
            rec['head']=head; rec['fixed_head_d']=d; rec['fixed_head_s']=s
            del head
        rows.append(rec)
        with open(args.output+'.checkpoint.json','w') as f:
            json.dump({'status':'checkpoint','prefixes':rows,'visits':visits},f,indent=2)

    result={'status':'passed','row':{'n':N,'u':U,'z':Z},
            'epsilon_lo':summary(eps_lo),'epsilon_hi':summary(eps_hi),
            'M_lo':summary(M_lo),'M_hi':summary(M_hi),
            'safe_prefixes':rows,'visits':visits}
    with open(args.output,'w') as f: json.dump(result,f,indent=2)
    print(json.dumps({'status':'passed','visits':visits,'t0':safe,
                      'final':[r['final'] for r in rows],
                      'first_failure':[r['first_failure'] for r in rows]}))

if __name__=='__main__': main()
