#!/usr/bin/env python3
"""Exact terminal-maximum collar check; no imported search code."""
from fractions import Fraction as F
import argparse,json,hashlib
from pathlib import Path
n,u=65,41
m=[t*n//u for t in range(u+1)];a=[m[t+1]-m[t]-1 for t in range(u)]

def unit(x):return x.denominator==1 and x>0 and int(x)%2 and int(x)%3

def inverse(z,e):
    x=F(2**e*z-1,3)
    return int(x) if unit(x) else None

def select_last(z):
    trace=[[u-1,z]]
    for t in range(u-2,-1,-1):
        flat=inverse(z,1+a[t]);rise=inverse(z,1) if a[t]==1 else None
        assert not(flat is not None and rise is not None)
        if flat is not None:z=flat;trace.append([t,z]);continue
        if rise is not None:return {'status':'rise','p':t,'r':rise,'trace':trace}
        return {'status':'blocked','t':t,'state':z,'trace':trace}
    return {'status':'no_rise','trace':trace}

def direct_last(z):
    ans=[]
    for p in range(1,u-1):
        if a[p]!=1:continue
        cur=F(z)
        for t in range(u-2,p,-1):cur=(2**(1+a[t])*cur-1)/3
        cur=(2*cur-1)/3
        if unit(cur):
            # Integrality of all intervening states follows from two ends;
            # verify explicitly rather than using that implication here.
            X=cur;good=True
            for t in range(p,u-1):
                e=1 if t==p else 1+a[t]
                X=(3*X+1)/2**e
                if not unit(X):good=False;break
            if good and X==z:ans.append([p,int(cur)])
    return ans

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    rows=[]
    for x in range(434,868):
        if x%4!=3 or 8*x%3!=1:continue
        z=F(8*x-1,3)
        if not unit(z):rows.append({'x':x,'status':'terminal_unit'});continue
        sel=select_last(int(z));direct=direct_last(int(z))
        got=[[sel['p'],sel['r']]] if sel['status']=='rise' and sel['p']>=1 else []
        assert got==direct,(x,sel,direct)
        rows.append({'x':x,'terminal':int(z),'selector':sel,'direct':direct})
    out={'row':[n,u],'H':1,'g':2,'root_interval':[434,867],'root_count':len(rows),'checks':sum('selector' in r for r in rows),'rows':rows,'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print('root count/checks:',out['root_count'],out['checks']);print('selected tails:',[(r['x'],r['direct']) for r in rows if r.get('direct')])
if __name__=='__main__':main()
