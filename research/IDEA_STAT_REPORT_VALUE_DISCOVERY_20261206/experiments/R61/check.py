from testbench import *
from scipy.stats import qmc
def check():
    qmcx=qmc.Sobol(3,seed=841).random_base2(15)*lim
    cost=qmcx@bits.T
    rows=[]
    neg=set()
    for (val,cd),n in hist.items():
        v=np.array(val,float)
        r=[]
        for m in [1,2]:
            obj=v-m*cost
            i=obj.argmax(1)
            x=cost[np.arange(len(i)),i]
            r.extend([(v[i]-x).mean(),x.mean(),(i==7).mean()])
        rows.append([n]+r)
        if r[0]-r[1]<v[0]:neg.add((val,cd))
    print('QMC',np.average(np.array(rows)[:,1:],weights=np.array(rows)[:,0],axis=0))
    labels=Counter()
    for f,k,l,m in R:
        for h in books:
            v,c=zip(*(values(tuple(sorted(m[z])),len(set(m[z])-h)) for z in keys))
            if (v,c[2]-c[0]) in neg:
                labels[f.bit_count(),k.bit_count(),l.bit_count(),len(h&set(m[""])),len(h&set(m['C'])),len(h&set(m['ACD']))]+=1
    print(labels,sum(labels.values()))
if __name__=="__main__":check()
