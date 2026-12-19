from solve import *
def feasible(x,y,q):
    ends={0,.5,1}
    events=Counter();n=0;lo=0;hi=1
    for (c,d),(v,h) in zip(state(1,*x),state(1,*y)):
        u,w=max(0,d-q),max(0,h-q)
        if max(u,w)<3:return False
        if u<3:lo=max(lo,(3-u)/(w-u))
        if w<3:hi=min(hi,(3-u)/(w-u))
        u,w=max(0,c-q),max(0,v-q)
        n+=int(u>=3)
        if (u>=3)!=(w>=3):
            z=(3-u)/(w-u)
            events[z,int(w>u)]+=1;ends.add(z)
    if lo>.5 or hi<.5:return False
    left=right=False
    for p in sorted(ends|{lo,hi}):
        n+=events[p,1]
        if lo<=p<=hi and n*max(H-q,0)+(165-n)*max(L-q,0)>=330:
            left|=p<=.5;right|=p>=.5
        n-=events[p,0]
    return left and right
def best(x,y):
    # Feasibility is monotone in q. At threshold ties take the closure from below.
    lo=0;hi=H-2
    for i in range(36):
        q=(hi+lo)/2
        if feasible(x,y,q):lo=q
        else:hi=q
    return lo,hi
def main():
    count=Counter()
    with open('signals.csv','w') as out:
        w=csv.writer(out);w.writerow('c1 ac1 c2 ac2 none full opt_low opt_high'.split())
        for row in list(csv.reader(open('pairs.csv')))[1:]:
            f,r,g,s=map(int,row[:4]);a,b,c,d=map(float,row[4:])
            top,h=best((f,r),(g,s))
            assert top+1e-8>=max(b,d)
            count[(round(d-b,7)>0,top>max(b,d)+1e-8)]+=1
            w.writerow([f,r,g,s,b,d,top,h])
    print('full beats none, partial strictly beats both',count)
    with open('witness.csv','w') as out:
        w=csv.writer(out);w.writerow('ledger c1 c2 d launch1 launch2 launchPool'.split())
        for i,(c,d),(v,u) in zip(I,state(1,1,7),state(1,2,7)):
            assert d==u
            w.writerow(['+'.join(sorted(i)),c,v,d,int(c>=7.5),int(v>=7.5),int((c+v)/2>=7.5)])
if __name__=='__main__':main()
