from sign import *
def cash(r,s,full):
    ts=Counter((x[1],y[1]) for x,y in zip(state(1,0,r),state(1,0,s)))
    # q beyond the largest value is equivalent to no C purchases.
    vals=sorted(set([0]+[i for t in ts for i in t]))
    post=[0,1] if full else [.5]
    best=(-inf,)
    for low,high in zip(vals,vals[1:]):
        lines={(0,0),(3,0)}
        for t in post:
            for a,b in ts:
                l=(1-t)*(a>=high);h=t*(b>=high)
                lines.add((3-l*a-h*b,l+h))
        qs={low,high}
        for (c,k),(d,j) in itertools.combinations(lines,2):
            if k!=j and low<(c-d)/(j-k)<high:qs.add((c-d)/(j-k))
        for q in qs:
            for m in {max(0,min(3,c+k*q)) for c,k in lines}:
                for p in [B0,B(r),B(s)]:
                    z=prob=0
                    for t in post:
                        for (a,b),n in ts.items():
                            yes=m+(1-t)*max(0,a-q)+t*max(0,b-q)>=3-1e-10
                            if yes:
                                prob+=n
                                z+=n*(A-m+(1-t)*(p*(p<=B(r))+q*(a>=q-1e-10))+t*(p*(p<=B(s))+q*(b>=q-1e-10)))
                            else:z+=n*p*(p<=B0)
                    best=max(best,(z/165/len(post),prob/165/len(post),q,m,p))
    return best
if __name__=='__main__':
    with open('cash.csv','w') as f:
        w=csv.writer(f);w.writerow('R1 R2 mode profit success qC rC p'.split())
        for i in csv.DictReader(open('classes.csv')):
            if i['mode']=='any':continue
            r,s=int(i['R1']),int(i['R2'])
            a=cash(r,s,i['mode']=='full')
            assert a[0]>=float(i['profit'])-1e-8
            w.writerow([r,s,i['mode'],*a])
            if a[0]>float(i['profit'])+1e-7 or (r,s)==(0,3): print(r,s,i['mode'],a)
