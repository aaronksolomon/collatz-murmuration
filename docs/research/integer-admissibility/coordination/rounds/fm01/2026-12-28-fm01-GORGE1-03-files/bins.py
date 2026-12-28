from csv import DictReader,writer
from collections import Counter
from pathlib import Path

with open(Path('..')/'2026-12-27-fm01-GORGE1-02-files'/'cycles.csv') as f:
    data=list(DictReader(f))
with open('bins.csv','w') as f:
    w=writer(f,lineterminator='\n')
    w.writerow('map X total increment unique_periods periods_cumulative added_periods'.split())
    for s in ['pp','pm','mp','mm']:
        old=Counter()
        def spec(t):
            return ' '.join(str(k)+('x'+str(t[k]) if t[k]>1 else '') for k in sorted(t))
        for j in range(1,7):
            x=10**j
            c=Counter(int(r['n']) for r in data if r['map']==s and r['a']!='open' and 0<int(r['min'])<=x)
            assert all(c[k]>=old[k] for k in old)
            w.writerow([s,x,sum(c.values()),sum((c-old).values()),len(c),spec(c),spec(c-old)])
            print(s,x,sum(c.values()),'added',spec(c-old))
            old=c
