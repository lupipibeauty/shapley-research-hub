"""Find highest welfare among mechanisms preserving baseline revenue conditional on inventory and book."""
from testbench import *
import csv
def main():
    cache={}
    for v,cd in hist:
        z=np.array(v,float)
        e=calc(z,1)
        def gain(y):return y[0]-y[1]-z[0]
        if gain(e)>=0:
            cache[v]=[1,e[0],gain(e),0]
            continue
        lo,hi=1,2
        assert gain(calc(z,hi))>=0
        for _ in range(36):
            mid=(lo+hi)/2
            if gain(calc(z,mid))>=0:hi=mid
            else:lo=mid
        r=calc(z,hi)
        assert abs(gain(r))<1e-7 and e[0]>=r[0]-1e-8 and r[0]>=calc(z,2)[0]-1e-8
        cache[v]=[hi,r[0],gain(r),e[0]-r[0]]
    out=[]
    with open('constrained.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['F','R','C_ledger','cost_multiplier','constrained_welfare','profit_increment','loss_vs_first_best'])
        for a,_,b,m in R:
            for h in books:
                v=tuple(values(tuple(sorted(m[z])),len(set(m[z])-h))[0] for z in keys)
                row=cache[v]
                w.writerow([a,b,' '.join(sorted(h)),*row])
                out.append(row)
                if (a,b)==(4,0) and h=={'e2','e3','o3'}:print('pair',row)
    x=np.array(out)
    print('mean',x.mean(axis=0))
    print('number affected, max loss, avg loss for binding',sum(x[:,0]>1),max(x[:,3]),x[x[:,0]>1,3].mean())
if __name__=='__main__':main()
