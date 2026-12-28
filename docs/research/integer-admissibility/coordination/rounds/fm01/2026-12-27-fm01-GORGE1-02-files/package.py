from csv import reader,writer
from base64 import b64encode
from zlib import compress
from math import isqrt
from collections import Counter
from pathlib import Path
from sys import setrecursionlimit

def data(s):
    return Path(s).read_text().splitlines()

maps=['pp','pm','mp','mm','lo','hi']
pref=lambda s:'F' if s not in ('lo','hi') else ''
def collect():
    with open('cycles.csv','w') as file,open('atlas.csv','w') as af,open('exits.csv','w') as ex,open('inner.csv','w') as fr:
        af.write('map,b,a0,count,ids_zlib_base64\n')
        ex.write('map,a,b,cap\n')
        fr.write('map,first_a,first_b,exit_a,exit_b,steps,returned\n')
        for s in maps:
            t=pref(s)+s
            ls=list(reader(data(t+'.csv')))
            if s==maps[0]:file.write(','.join(ls[0])+'\n')
            targets=Counter()
            for row in ls[1:]:
                row[0]=s
                file.write(','.join(row)+'\n')
                targets[int(row[1])]=int(row[-2])
            assert sum(targets.values())==237495
            observed=Counter()
            atlas=data(t+'.atlas')
            assert len(atlas)==2*isqrt(400000//7)+1
            for j,line in enumerate(atlas):
                b,a,*v=map(int,line.split())
                h=isqrt(400000-7*b*b)
                assert b==j-isqrt(400000//7) and a==-((h+b)//2) and a+len(v)-1==(h-b)//2
                observed.update(v)
                af.write(f"{s},{b},{a},{len(v)},{b64encode(compress(bytes(v),9)).decode()}\n")
            assert all(observed[i]==targets[i] for i in set(observed)|set(targets))
            if t[0]=='F':
                deep=set()
                for line in data(t+'.front'):
                    fr.write(line+'\n')
                    _,_,_,i,j,k,y=line.split(',')
                    if y=='0':deep.add((i+','+j,int(k)))
                lengths=dict(deep)
                for line in data(t+'.open'):
                    ex.write(f"{s},{line},{lengths.get(line,8388608)}\n")
                print(s,'deep terminals',len(deep))
            print(s,'open',ls[-1][-3:],'nplus',len(ls)-3,'within 100k',sum(int(row[4])<=100000 for row in ls[2:-1]))
if __name__=='__main__':collect()
