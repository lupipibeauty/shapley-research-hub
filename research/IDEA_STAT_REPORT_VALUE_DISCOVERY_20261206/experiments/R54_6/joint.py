from cash import *
def opt(r,s,eps=1e-6):
    T=Counter((x[1],y[1]) for x,y in zip(state(1,0,r),state(1,0,s)))
    def bound(q,m,Q,M):
        X={0,.5,1}
        for a,b in T:
            u=max(0,a-q)+m-3;v=max(0,b-q)+m-3
            if u*v<0:X.add(-u/(v-u))
        best=(-inf,)
        for p in {B0,B(r),B(s)}:
            base=p*(p<=B0)
            def at(t):
                z=base
                for (a,b),n in T.items():
                    if (1-t)*max(0,a-q)+t*max(0,b-q)+m>=3-1e-11:
                        z+=n/165*(A-base-M+(1-t)*(p*(p<=B(r))+Q*(a>=q))+t*(p*(p<=B(s))+Q*(b>=q)))
                return z
            vals={t:at(t) for t in X}
            best=max(best,(vals[.5],q,m,p,.5,.5,1))
            for l in X:
                if l>=.5:continue
                for h in X:
                    if h<=.5:continue
                    k=(h-.5)/(h-l)
                    best=max(best,(k*vals[l]+(1-k)*vals[h],q,m,p,l,h,k))
        return best
    queue=[]
    def put(a,b,c,d):
        nonlocal ans
        ans=max(ans,bound(a,d,a,d))
        heapq.heappush(queue,(-bound(a,d,b,c)[0],a,b,c,d))
    ans=(-inf,)
    for f in [0,1]:
        z,_,q,m,p=cash(r,s,f);ans=max(ans,bound(q,m,q,m))
    v=sorted(set([0]+[x for t in T for x in t]))
    # q below min value: every type buys, equivalent to a net price without cash.
    z=solve(r,s,"any")
    ans=max(ans,(z[0],z[2],0,*z[3:7]))
    for a,b in zip(v[1:],v[2:]):put(a,b,0,3)
    while -queue[0][0]>ans[0]+eps:
        _,a,b,c,d=heapq.heappop(queue)
        if b-a>d-c:
            x=(a+b)/2;put(a,x,c,d);put(x,b,c,d)
        else:
            x=(c+d)/2;put(a,b,c,x);put(a,b,x,d)
    return (*ans,max(0,-queue[0][0]-ans[0]),len(queue))
if __name__=='__main__':
    with open('joint.csv','w') as f:
        w=csv.writer(f);w.writerow('R1 R2 profit qC rC p postLow postHigh massLow gap boxes'.split())
        for i in csv.DictReader(open('classes.csv')):
            if i['mode']!='any':continue
            r,s=int(i['R1']),int(i['R2'])
            a=opt(r,s);print(r,s,a,flush=True);w.writerow([r,s,*a]);f.flush()
