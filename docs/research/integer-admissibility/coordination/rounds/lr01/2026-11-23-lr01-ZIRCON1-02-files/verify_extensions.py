"""Fixed complement products and explicit native family: run.md section 2."""
from fractions import Fraction as F
from pathlib import Path
from math import prod
import hashlib
import json
import platform


def rat(x):
    x = F(x)
    return str(x.numerator)+"/"+str(x.denominator)


def family_case(h,e,t):
    assert h >= 2 and h % 2 == e % 2 == 0 and t >= 0
    c = 13+24*t
    m = c*2**(h+1)-1
    X = (2**e*m-1)//3
    p = 2*c*3**h-1
    r = (c*3**(h+1)-1)//2
    s = (c*3**(h+2)-1)//4
    y = (c*3**(h+3)+1)//8
    B = 2*c*3**h
    word = '1'+'0'*(e-1)+'1'*(h+1)+'0'+'11'
    n, u = e+h+4,h+4
    D = 2**n-3**u
    assert D > 0
    path=[X]
    observed=''
    for _ in range(n):
        v=path[-1]
        observed += str(v%2)
        path.append((3*v+1)//2 if v%2 else v//2)
    assert observed == word and path[-1] == y
    assert len(word)==n and word.count('1')==u
    assert min(path)==m and min(path)>2
    positions=[i for i,v in enumerate(path[:-1]) if v%2]
    odds=[path[i] for i in positions]
    ascents=[c*3**j*2**(h+1-j)-1 for j in range(h+1)]
    assert odds == [X]+ascents+[r,s]
    assert len(odds)==u and len(set(odds))==u
    assert X>y>s>B>p>r>ascents[-2]>=m
    ordered=sorted(odds)
    rank={v:i for i,v in enumerate(ordered)}
    next_odd={odds[i]:odds[i+1] for i in range(len(odds)-1)}
    lows=[v for v in ordered if v<B]
    sigma=[rank[next_odd[v]] for v in lows]
    expected=list(range(1,h))+[h+1,h+2,h]
    assert sigma==expected
    breaks=[j for j in range(len(lows)-1) if sigma[j+1]!=sigma[j]+1]
    assert breaks==[h-2,h]
    Glo,Ghi=ascents[-2],p
    assert [v for v in odds if Glo<v<Ghi]==[r]
    assert 3*p+1==4*r and 3*p>2*B-1

    theta=F(3**u,2**n)
    rho=2**(e+h+1)+(2**e+1)*3**(h+3)
    assert 2**n*y-3**u*X==rho
    xi=F(rho,D)
    assert xi==(F(1,8)+F(2**e+1,3)*theta)/(1-theta)
    C=prod((1+F(1,3*v) for v in odds),start=F(1))
    factored=(1+F(1,3*X))*(1+(1-F(2,3)**(h+1))/m)*(1+F(5,9*r))
    assert C==factored==F(y,X)/theta
    assert 0<C-1<F(2,m)
    assert 0<xi/X< F(9*3**(h//2),13*2**(h+1)-1)<=F(27,103)
    delta=1-xi/X
    absolute=X-xi
    assert delta==F(X-y,X)/(1-theta)>F(76,103)
    assert absolute==X*delta
    lower=(3+theta)/(4*theta)
    upper=(5-theta)/(4*theta)
    assert C<lower<1/theta<upper
    X0=(2**e*(13*2**(h+1)-1)-1)//3
    assert 0<X0<2**n and X==X0+2**n*t
    assert X0==F(13,24)*2**n-F(2**e+1,3)
    rec=dict(h=h,e=e,t=t,c=c,n=n,u=u,word=word,X=X,y=y,m=m,B=B,
        p=p,r=r,s=s,G=[Glo,Ghi],break_indices=breaks,
        theta=rat(theta),D=D,rho=rho,xi=rat(xi),C=rat(C),
        lower_correction=rat(lower),upper_correction=rat(upper),
        C_below_L=True,absolute_root_gap=rat(absolute),relative_root_gap=rat(delta),
        root_share_approx=float(xi/X),endpoint_ratio_approx=float(F(y,X)),
        minimum_index=path.index(m),odd_sources_count=len(odds),
        path_sha256=hashlib.sha256(json.dumps(path,separators=(',',':')).encode()).hexdigest())
    if h<=12:
        rec['path']=path
        rec['odd_sources']=odds
        rec['sorted_odd_sources']=ordered
        rec['low_next_rank_map']=sigma
    return rec


def main():
    base=Path(__file__).parent
    source=base/'uniform_reset_capacity.json'
    data=json.loads(source.read_text())
    L=F(data['constants']['L'])
    Ustar=F(data['constants']['Ustar'])
    Ps={row['q']:F(row['P']) for row in data['valuation_results']}
    complements=[]
    for absent in [2,3]:
        P=prod((v for q,v in Ps.items() if q!=absent),start=F(1))
        cap=Ustar*P
        complements.append(dict(absent_q=absent,P_complement=rat(P),
            capacity=rat(cap),capacity_below_L=cap<L,
            deficit_ratio=rat(L/cap),L_minus_capacity=rat(L-cap),
            gap_approx=float(L-cap),
            log_deficit_rational_lower=rat((L-cap)/L)))
    low_deficits=[dict(q=q,ratio=rat(L/(Ustar*P)),
        rational_log_lower=rat((L-Ustar*P)/L)) for q,P in Ps.items()]
    cases=[]
    for h in [2,4,6,12]:
        least_even=min(e for e in range(2,h+5,2) if 2**(e+h+4)>3**(h+4))
        for e in sorted({h+4,least_even}):
            for t in [0,1,7]:
                cases.append(family_case(h,e,t))
    for h,e,t in [(78,48,0),(608,358,0)]:
        cases.append(family_case(h,e,t))
    assert len(cases)==26 and max(c['n'] for c in cases)==970
    out=dict(python=platform.python_version(),
        checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        input_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        complements=complements,low_reset_deficits=low_deficits,
        family_case_count=len(cases),family_cases=cases)
    target=base/'extensions.json'
    target.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(complements=[{k:r[k] for k in ['absent_q','capacity_below_L','gap_approx']} for r in complements],
        family_case_count=len(cases),all_family_assertions_passed=True,
        examples=[{k:r[k] for k in ['h','e','t','n','u','X','y','root_share_approx','endpoint_ratio_approx']} for r in cases if (r['h']==2 and r['e']==6 and r['t']==0) or r['h']>12],
        artifact=target.name),indent=2))


if __name__=='__main__':
    main()
