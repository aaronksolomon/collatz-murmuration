"""FM01/GORGE1: compare an injective subtree with actual cubic chart transitions."""
from native import mul, divide, degree
from charts import normalize


def prod(a: int, b: int) -> int:
    return mul(a,b,2)


def wedge(j: int, h: int) -> int:
    c = prod(9 if j else 1, h)
    return sum(((c >> (2*i+1)) & 1) << i for i in range(c.bit_length()//2))


def cell(state: tuple[int,int], digit: int) -> tuple[int,int]:
    j,h = state
    if (h & 1) != digit:
        h ^= 9 if j else 1
    for _ in range(2):
        if h & 1:
            h = (h^3) >> 1
        else:
            h = prod(9, h >> 1)
            j ^= 1
    return j, normalize(h,9 if j else 1,2,2)[0]


def rules(p: int) -> list[tuple[int,str]]:
    residue = divide(p,7,2)[1]
    if residue not in (0,1,2):
        raise ValueError(("residue",p,residue))
    if not p & 1:
        moves = [(prod(9,p>>1),"0")]
        if not residue:
            moves.append(((p>>1)^1,"1"))
        return moves
    b, d = (p>>1)&1,p>>2
    e = b ^ prod(3,d)
    # W(tP)'s coefficient at x equals 1+b.
    moves = [(prod(7,e)^2,str(b)+"0")]
    if b or not residue:
        moves.append((prod(7,e),str(b)+"1"))
    if residue == 2 and not b and d & 1:
        moves.append((prod(7,e>>1),"111"))
    return moves


def tree() -> None:
    layer = {0: (1,0,0,0)}
    for gen in range(1,17):
        new = {}
        for p,(j,h,depth,single) in layer.items():
            choices = rules(p)
            streak = single+1 if len(choices)==1 else 0
            if streak > 3:
                raise ValueError(("unary",gen,p))
            for y,word in choices:
                state = (j,h)
                for a in word:
                    state = cell(state,int(a))
                if state[0] != 1 or wedge(*state) != prod(3,y) or y in new:
                    raise ValueError(("edge",gen,p,word,y,state,wedge(*state),new.get(y)))
                new[y] = (*state,depth+len(word),streak)
        if len(new) < (1 << (gen//4)):
            raise ValueError(("count",gen))
        print("tree",gen,len(new),max(v[2] for v in new.values()),max(v[3] for v in new.values()))
        layer = new


def quadratic() -> None:
    f = 234
    h = prod(5,f)^1
    if h != prod(173,7):
        raise ValueError(h)
    j, beta = 1,0
    gap = 0
    count = set()
    for i in range(1025):
        count.add((j,beta))
        if i in (0,1,4,16,64,256,512,1024):
            print("quad",i,len(count),j,degree(h,2),degree(beta,2))
        if i == 1024:
            break
        for r in range(4):
            if h & 1:
                h = (h^3) >> 1
            else:
                h = prod(7,h >> 1)
                j = (j+1)%4
            if i == 0 and r == 1 and h != 560:
                raise ValueError(("entrance",h))
        lead = 173
        for _ in range(j):
            lead = prod(lead,7)
        beta,_ = normalize(h,lead,2,4)
        gap = max(gap,degree(h,2)-degree(beta,2))
    print("max gap",gap)


if __name__ == "__main__":
    quadratic()
    tree()
