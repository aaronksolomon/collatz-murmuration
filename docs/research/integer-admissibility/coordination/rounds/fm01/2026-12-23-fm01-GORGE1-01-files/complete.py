"""Complete the prespecified run F panel without stopping after counterexamples."""
import csv
from paired import guard, paired


def full(q: int, write) -> None:
    a = q*q
    h = ((a-1)&(1-a)).bit_length()-1
    records = []
    for d in range(1,65537):
        y = guard(a,d,128)
        if y > 4*d.bit_length()+6:
            s = a**d
            trace = []
            for _ in range(min(y+1,129)):
                r = s % 4
                trace.append(str(r))
                if r == 2:
                    break
                s = (a*s+(1 if r==3 else -r))//4
            print("refutation",q,d,y,"".join(trace))
        if y == 128:
            raise ValueError(("censored",q,d))
        records.append(y)
        if d & (d-1) == 0:
            print("maximum",q,d,max(records),records.index(max(records))+1)
    for length in range(1,11):
        period = 2**max(0,2*length-h)
        k = max(0,length-(h+1)//2)
        denom = 2 if h%2 and 2*length>h else 1
        if period > len(records):
            continue
        count = sum(v >= length for v in records[:period])
        if count*denom*4**k != period*3**k:
            raise ValueError(("density",q,length,count))
        write([q,length,period,count])
    print("density ok",q)


if __name__ == "__main__":
    with open("G.csv","w",newline="") as fp, open("G-density.csv","w",newline="") as fd:
        def writer(f, row):
            csv.writer(f,lineterminator="\n").writerow(row)
            f.flush()

        def record(row):
            q,d = row[:2]
            if max(row[5],row[8])+d > 3*d+6:
                print("individual exception",row)
            writer(fp,row)

        writer(fp,["q","d","population","guard","plus1","plusMax","plusRoot",
                   "minus1","minusMax","minusRoot","joint1","jointMax","jointPlusRoot"])
        writer(fd,["q","length","period","pass"])
        for q in (3,5,7,9):
            paired(q,record)
            full(q,lambda row: writer(fd,row))
