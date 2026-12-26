from testbench import *
def pair():
    D={}
    for v,cd in hist:
        w=calc(np.array(v,float),1)
        D[v]=w[0]-w[1]-float(v[0]),w[0]-float(v[0]),w[1]
    groups=Counter()
    pairs=[]
    for f,k,l,m in R:
        seen={}
        for h in books:
            v,c=zip(*(values(tuple(sorted(m[z])),len(set(m[z])-h)) for z in keys))
            a,b,r=D[v]
            if a<0:
                groups[len(m["C"]),len(m["CD"]),len(m["AC"]),tuple(sorted(h&set(m["C"]))), "a1" in h]+=1
            key=(v[0],v[-1])
            if key not in seen:seen[key]=[]
            for a0,h0,v0 in seen[key]:
                if a*a0<0 and len(h0-h)==1:
                    pairs.append((abs(a-a0),f,k,l,sorted(h),sorted(h0),D[v],D[v0],list(map(float,v)),list(map(float,v0))))
            seen[key].append((a,h,v))
    print("groups",groups,sum(groups.values()),"pairs",len(pairs),max(pairs));print("closest",min(abs(w[0]) for w in D.values()))
if __name__=="__main__":pair()
