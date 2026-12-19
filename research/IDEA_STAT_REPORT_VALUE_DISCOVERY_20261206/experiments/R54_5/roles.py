from solve import *
def solve():
    x=state(1,1,7);y=state(1,2,7)
    lines={(round(c-3,12),round(v-c,12)) for (c,d),(v,h) in zip(x,y)}
    ps={0,.5,1}
    for (a,b),(c,d) in it.combinations(lines,2):
        if abs(b-d)>1e-9 and 0<(c-a)/(b-d)<1:ps.add((c-a)/(b-d))
    out=[]
    for p in sorted(ps):
        costs=sorted([(1-p)*c+p*v-3 for (c,_),(v,_) in zip(x,y)],reverse=True)
        for k in range(1,len(I)+1):
            f=k/len(I)
            qa=H-2/f if f*(H-L)>=2 else L+f*(H-L)-2
            qc=costs[k-1]
            out.append((qa+qc,qa,qc,k,p))
    with open('roles.csv','w') as fp:
        w=csv.writer(fp);w.writerow('net qA qC starters_needed posterior'.split());w.writerows(out)
    for p in [0,.5,1,None]:
        print('role prices',p,max(i for i in out if i[-1]==p or p is None))
solve()
