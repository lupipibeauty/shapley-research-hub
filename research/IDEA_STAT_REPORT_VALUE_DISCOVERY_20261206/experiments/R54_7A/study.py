"""Execute original R54-2B SQLite queries; group economically identical valuations."""
from seed import con,P,itertools as it,csv,json,own
from functools import lru_cache
from collections import Counter
import math,sys
NAMES=['','A','C','AC','D','AD','CD','ACD']
T=['national','local1','local2','choose']
J=['a2','a3','a4']
I=list(map(set,it.combinations(['a0','a1',*J,'e1','e2','e3','o1','o2','o3'],3)))
EPS=1e-8
def build():
    sql=(P/'multi.sql').read_text()
    con.execute("create table regional_input as select case when shipment_id in ('a2','a3','a4') then 'D' else 'D0' end source,* from shipment")
    orig=iter(open(sys.argv[1])) if len(sys.argv)>1 else None
    groups=Counter();witness={}
    for f,k,r in it.product(range(8),repeat=3):
        for tab,mask,src,col in [('cost_obs',f,'A','shipment_token,cost'),('crosswalk',k,'C','shipment_token,shipment_id'),('regional_input',r,'D','shipment_id,region,units')]:
            con.execute("delete from "+tab+" where source='copy'")
            for j,a in enumerate(J):
                if mask>>j&1:con.execute("insert into "+tab+" select 'copy',"+col+' from '+tab+' where source=? and '+col.split(',')[0]+'=?',(src,a if src=='D' else 'invoice_'+a))
        ids={};rows={}
        for s in NAMES:
            con.execute('delete from active_sources')
            con.executemany('insert into active_sources values (?)',[(x,) for x in ['D0','K0','copy',*s]])
            rows[s]=list(map(list,con.execute(sql)))
            q={z[0] for z in con.execute(sql.split('group_stats AS')[0].rstrip(', \n')+' SELECT shipment_id FROM linked JOIN shipment USING(shipment_id) WHERE region=0')}
            assert len(q)==rows[s][0][1] and rows[s][1][1]==6
            assert len(q-own[0])==(3 if 'C' in s else 1)
            ids[s]=sorted(q)
        if orig is not None:assert json.loads(next(orig))==[f,k,r,ids,rows]
        Q=list(map(set,ids.values()));n=tuple(map(len,Q))
        for i,ledger in enumerate(I):
            key=(n,tuple(len(q-ledger) for q in Q))
            groups[key]+=1;witness.setdefault(key,(f,k,r,i))
    print('SQL 4096; historical comparison',bool(orig),'profiles',len(groups),'weight',sum(groups.values()))
    with open('profiles.csv','w') as fp:
        w=csv.writer(fp);w.writerow('id count F K R ledger n unknown'.split())
        for j,(key,weight) in enumerate(groups.items()):
            f,k,r,i=witness[key]
            w.writerow([j,weight,f,k,r,'+'.join(sorted(I[i])),*[' '.join(map(str,z)) for z in key]])
    return groups
def C(t,n):
    u=1/4-1/(4+n)
    return [30*(u+2/9),70*u,35/3,17.5*math.sqrt((u+2/9)/(7/12))][t]
@lru_cache(None)
def price(a,b,c,ae,ce,m,role):
    # D cost left symbolic. ae and ce are outside values after refusal.
    w=[a,c];e=[ae,ce];cost=[2,3]
    candidates={0,a,b,c,ae,ce,max(0,a-2),max(0,c-3)}
    best=(-1e6,)
    for p in candidates:
        net=p*(b+1e-11>=p);wel=b*(b+1e-11>=p);reward=0
        for i in range(2):
            if m&(1<<i):
                q=min(p,w[i]) if role else p
                pay=max(0,cost[i]+max(0,e[i]-p)-max(0,w[i]-q))
                net-=pay;reward+=pay;wel-=cost[i]
            else:q=p
            if w[i]+1e-11>=q:net+=q;wel+=w[i]
        best=max(best,(net,p,reward,wel))
    return best
def solve(n,tau,t):
    a=[20/3 if m&2 else 20/7 for m in range(8)]
    b=[65/3-30/(2+x) for x in n]
    c=[C(t,x) for x in tau]
    y={'social':[(a[i]+b[i]+c[i]-2*(i&1)-3*bool(i&2),0,0,0) for i in range(8)]}
    for role in (0,1):
        for policy in ['ind','gate','all']:
            data=[]
            for i in range(8):
                def outside(bit):
                    z=i&~bit
                    return 0 if policy=='all' or (policy=='gate' and n[z]<n[i]) else z
                data.append(price(a[i],b[i],c[i],a[outside(1)],c[outside(2)],i&3,role))
            y[('mix' if role else 'cash')+policy]=data
    # No reward simultaneous game. A and D strictly decline. Compare both C choices at ties.
    z=[]
    for p in [0,a[0],a[2],b[0],b[2],c[0],c[2],max(0,c[2]-3)]:
        gain=max(0,c[2]-p)-max(0,c[0]-p)-3
        for i in (0,2):
            if gain*(1 if i else -1)>=-EPS:
                buyers=[v[i] for v in [a,b,c] if v[i]+1e-11>=p]
                z.append((p*len(buyers),p,i,sum(buyers)-3*(i>0)))
    return y,max(z)
def opt(v,u):
    ids=range(4*u,4*u+4)
    h=max(v[i][0] for i in ids)
    picks=[i for i in ids if h-v[i][0]<EPS]
    return h,'/'.join(NAMES[i] or '-' for i in picks),*v[picks[0]][1:]
def main():
    groups=build()
    file=open('optima.csv','w');out=csv.writer(file)
    out.writerow('id task regime profit0 list0 p0 cash0 welfare0 profitD listD pD cashD welfareD cutoff'.split())
    f=open('autonomous.csv','w');wa=csv.writer(f);wa.writerow('id task profit p C welfare'.split())
    for t,name in enumerate(T):
        counts=Counter()
        for j,((n,tau),weight) in enumerate(groups.items()):
            y,z=solve(n,tau,t)
            wa.writerow([j,name,z[0],z[1],z[2]//2,z[3]])
            counts['autonomous_C']+=weight*bool(z[2])
            cuts={}
            for reg,v in y.items():
                x,h=opt(v,0),opt(v,1)
                cuts[reg]=h[0]-x[0]
                out.writerow([j,name,reg,*x,*h,cuts[reg]])
            for mode in ['mix','cash']:
                ind,gate,allv=[y[mode+k] for k in ['ind','gate','all']]
                for branch in [0,1]:
                    a,g,r=[opt(v,branch) for v in (ind,gate,allv)]
                    assert abs(r[0]-g[0])<EPS and r[0]+EPS>=a[0]
                    if r[0]-a[0]>EPS:counts[mode+'gain'+str(branch)]+=weight
                    if r[1]!=a[1]:counts[mode+'list'+str(branch)]+=weight
                d=cuts[mode+'all']-cuts[mode+'ind']
                if abs(d)>EPS:counts[mode+('up' if d>0 else 'down')]+=weight
        print(name,counts)
    f.close();file.close()
if __name__=='__main__':main()
