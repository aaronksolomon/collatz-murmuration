# BI01 GALENA1/01 · exact run log

## Run 1 · preregistration, 2026-12-18 Pacific

Q5, Proposition G. For each $K$ from 2 through 1024 compare all pairs of distinct length-$r$ positions across the base-$b$ words $a^1,\ldots,a^K$, overlap allowed and no external padding. Both $(a,b)=(3,2),(2,3)$. Freeze $R(K)\le\lceil5\log_b K\rceil+2$, where $R$ is the longest repeat. One violation rejects this proposed inequality. Dependent control $(4,2)$ through 32. Analytic Frobenius and independent uniform word controls in the work file. For each length find the first exponent with a match, stop at first wholly absent length. Byte keys use exact equality. Recheck witnesses arithmetically and check the final number of keys. Checkpoints at powers of two. Output appended below, no large artifacts.

Sandbox Darwin arm64, system Python 3.9.6, one process, no packages. Command after saving the following source as `work/galena_repeats.py` from the repository-independent scratch working directory is `/usr/bin/timeout 250 /usr/bin/python3 work/galena_repeats.py`. Wall limit 250 seconds, 240-second alarm, 2 GB data limit. At most 1.1 million stored keys of length at most 1624 with one location each. No other research execution.

```python
import resource
import signal

signal.alarm(240)
resource.setrlimit(resource.RLIMIT_DATA, (2000000000, 2000000000))

def digits(v, b):
    out = bytearray()
    while v:
        v, d = divmod(v, b)
        out.append(d)
    return bytes(out)

def first(words, r):
    seen = {}
    for k, word in enumerate(words, 1):
        for j in range(len(word) - r + 1):
            key = word[j:j+r]
            if key in seen:
                return seen[key], (k, j), len(seen)
            seen[key] = (k, j)
    return None, None, len(seen)

def ceiling(k, b):
    power, m = 1, 0
    while power < k**5:
        power *= b
        m += 1
    return m + 2

def scan(a, b, limit):
    words = [digits(a**k, b) for k in range(1, limit+1)]
    ends = [2**i for i in range(1, 11) if 2**i <= limit]
    best = {k: 0 for k in ends}
    record = []
    failed = []
    print(a, b, limit, sum(map(len, words)))
    for r in range(1, max(map(len, words))+2):
        left, right, unique = first(words, r)
        if left is None:
            assert unique == sum(max(0, len(w)-r+1) for w in words)
            print("no repeat", r, unique)
            break
        u, i = left
        v, j = right
        assert left != right and u <= v
        assert a**u // b**i % b**r == a**v // b**j % b**r
        record.append((r, left, right))
        if r > ceiling(max(2, v), b):
            failed.append(record[-1])
        for k in ends:
            if v <= k:
                best[k] = r
    print("records", best)
    print("longest", record[-1], "first violation", min(failed, key=lambda x:x[2]) if failed else None)
    print("onsets", [pair[2][0] for pair in record])

scan(3, 2, 1024)
scan(2, 3, 1024)
scan(4, 2, 32)
```

**Outcome 1.** The host refused the requested data limit at line 5 with ValueError before any powers or comparisons. No counters or output.

## Run 2 · preregistration

Same input, controls, hypothesis, environment, command, time limits and checkpoints as Run 1. Replace the rejected limit call by a 2 GB peak resident memory check before every word. At most 1624 additional keys per word, below the 8 GB allowance even allowing for dictionary growth. Print peak bytes at exit. Full replacement source follows.

```python
import resource
import signal

signal.alarm(240)
def check_memory():
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 2000000000:
        raise MemoryError("2 GB working set")

def digits(v, b):
    out = bytearray()
    while v:
        v, d = divmod(v, b)
        out.append(d)
    return bytes(out)

def first(words, r):
    seen = {}
    for k, word in enumerate(words, 1):
        check_memory()
        for j in range(len(word) - r + 1):
            key = word[j:j+r]
            if key in seen:
                return seen[key], (k, j), len(seen)
            seen[key] = (k, j)
    return None, None, len(seen)

def ceiling(k, b):
    power, m = 1, 0
    while power < k**5:
        power *= b
        m += 1
    return m + 2

def scan(a, b, limit):
    words = [digits(a**k, b) for k in range(1, limit+1)]
    ends = [2**i for i in range(1, 11) if 2**i <= limit]
    best = {k: 0 for k in ends}
    record = []
    failed = []
    print(a, b, limit, sum(map(len, words)))
    for r in range(1, max(map(len, words))+2):
        left, right, unique = first(words, r)
        if left is None:
            assert unique == sum(max(0, len(w)-r+1) for w in words)
            print("no repeat", r, unique)
            break
        u, i = left
        v, j = right
        assert left != right and u <= v
        assert a**u // b**i % b**r == a**v // b**j % b**r
        record.append((r, left, right))
        if r > ceiling(max(2, v), b):
            failed.append(record[-1])
        for k in ends:
            if v <= k:
                best[k] = r
    print("records", best)
    print("longest", record[-1], "first violation", min(failed, key=lambda x:x[2]) if failed else None)
    print("onsets", [pair[2][0] for pair in record])

scan(3, 2, 1024)
scan(2, 3, 1024)
scan(4, 2, 32)
print("peak bytes on Darwin", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

**Outcome 2.** Exit 0. Raw stdout follows. Lines give multiplier, base, horizon, digit count, then first absent length with unique-window count, powers-of-two records, one witness and onsets (the first exponent with a collision for each length from 1 onward). Treat results as provisional until reproduction.

```text
3 2 1024 832301
no repeat 42 790814
records {2: 1, 4: 3, 8: 6, 16: 9, 32: 15, 64: 19, 128: 24, 256: 30, 512: 32, 1024: 41}
longest (41, (346, 65), (894, 1292)) first violation None
onsets [1, 3, 4, 5, 6, 7, 10, 10, 10, 18, 18, 18, 25, 25, 25, 39, 39, 49, 49, 66, 67, 89, 89, 89, 150, 150, 150, 150, 150, 150, 485, 485, 614, 757, 757, 894, 894, 894, 894, 894, 894]
2 3 1024 331624
no repeat 22 310443
records {2: 1, 4: 1, 8: 3, 16: 5, 32: 9, 64: 11, 128: 14, 256: 16, 512: 17, 1024: 21}
longest (21, (628, 336), (730, 37)) first violation None
onsets [2, 5, 6, 10, 16, 25, 26, 26, 26, 42, 63, 66, 93, 93, 146, 146, 318, 596, 611, 730, 730]
4 2 32 1088
no repeat 64 2
records {2: 3, 4: 7, 8: 15, 16: 31, 32: 63}
longest (63, (32, 0), (32, 1)) first violation (21, (11, 0), (11, 1))
onsets [1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 17, 18, 18, 19, 19, 20, 20, 21, 21, 22, 22, 23, 23, 24, 24, 25, 25, 26, 26, 27, 27, 28, 28, 29, 29, 30, 30, 31, 31, 32, 32]
peak bytes on Darwin 243351552
```

## Run 3 · preregistration

Independent exact reproduction of Run 2 using the sandbox V8 JavaScript cell, with native BigInt conversion to strings, scanning from the leading end and comparing exact string keys. Same domains, resolution, hypothesis and controls. Command is the following cell, 90-second deadline, 1.1 million key cap in each table, below the 8 GB allowance. For $r\ge3$, a violation is equivalent to $b^{r-3}\ge K^5$. Output the entire onset vector, final no-match count, cumulative unique insertions and final witness digits. On any difference retain the raw outputs and resolve before using them.

```js
const start=Date.now();
for(const [a,b,L] of [[3,2,1024],[2,3,1024],[4,2,32]]){
  let w=[],x=1n;
  for(let k=1;k<=L;k++){x*=BigInt(a);w.push(x.toString(b))}
  let count=0,level=[],last='',fail=null,distinct=0;
  for(let r=1;r<=w[L-1].length+1;r++){
    let keys=new Map(),hit=false;
    outer: for(let k=1;k<=L;k++){
      if(Date.now()-start>90000)throw Error('wall');
      for(let i=0;i+r<=w[k-1].length;i++){
        const d=w[k-1].slice(i,i+r),j=w[k-1].length-i-r;
        if(keys.has(d)){
          last=[r,keys.get(d),[k,j],d];level.push(k);hit=true;
          const z=Math.max(k,2);
          if(r>=3&&BigInt(b)**BigInt(r-3)>=BigInt(z)**5n&&fail===null)fail=last;
          break outer
        }
        keys.set(d,[k,j]);
        if(keys.size>1100000)throw Error('key limit')
      }
    }
    count+=keys.size;
    if(!hit){distinct=keys.size;break}
  }
  text({a,b,digits:w.reduce((s,z)=>s+z.length,0),level,last,fail,distinct,count})
}
```

**Outcome 3.** Completed. All three onset vectors agree exactly, as do digit totals, first absent length counts and the verdicts. The dependent control has ties. Scanning from the other end selects another pair at the same first violating exponent and another longest witness. The integer pairs have identical longest witnesses in both scans. No random trials. Positions in the output are zero-based from the units digit, the digits themselves are displayed most significant first.

```text
{"a":3,"b":2,"digits":832301,"level":[1,3,4,5,6,7,10,10,10,18,18,18,25,25,25,39,39,49,49,66,67,89,89,89,150,150,150,150,150,150,485,485,614,757,757,894,894,894,894,894,894],"last":[41,[346,65],[894,1292],"00011000011111001001100000111101110110010"],"fail":null,"distinct":790814,"count":5983104}
{"a":2,"b":3,"digits":331624,"level":[2,5,6,10,16,25,26,26,26,42,63,66,93,93,146,146,318,596,611,730,730],"last":[21,[628,336],[730,37],"202201111221121101001"],"fail":null,"distinct":310443,"count":871784}
{"a":4,"b":2,"digits":1088,"level":[1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13,14,14,15,15,16,16,17,17,18,18,19,19,20,20,21,21,22,22,23,23,24,24,25,25,26,26,27,27,28,28,29,29,30,30,31,31,32,32],"last":[63,[31,0],[32,2],"100000000000000000000000000000000000000000000000000000000000000"],"fail":[21,[10,0],[11,2],"100000000000000000000"],"distinct":2,"count":97}
```

These are two implementations by one author, pending cross-system review. Run 1 stopped before arithmetic. Three logged attempts total.
