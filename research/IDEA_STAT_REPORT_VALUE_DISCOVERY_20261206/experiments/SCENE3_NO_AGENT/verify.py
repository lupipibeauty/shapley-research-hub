"""Recompute the experiment with ordinary contracts. Python 3.12 + numpy, scipy.
No agent, external dataset or optimizer tolerance is needed to check a dual certificate.
Run from this directory with --check for the saved certificates (standard library).
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json, sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'SCENE3_V1'))
from model import Q, values, ledgers, reports, con, own
H,L=F(20,3),F(20,7)
# Outcome columns: C buys under none, A, C, AC, then C gets no report.
# Pool the last class using its highest surplus from A net of both real costs.
G=(L,L-2,H-3,H-5,max(F(0),L,L-2,H-3,H-5))
D0=F(175,18)
def show(a):return str(a)+' ('+format(float(a),'.6f')+')'
def contract(s,v):
    # Normalized payment = price paid by C when buying, because costs reimbursed.
    t,d=v[2:4]
    if s=='private':
        # k=7/4. Select C only in the tie.
        return (2,D0-F(7,4)) if d-t<=F(7,4) else (3,D0)
    if s=='joint_value':
        if d<=F(21,2) and t==F(35,4):return (2,F(35,4))
        return (3,d)
    if s=='full':
        return (2,t) if d-t<2 else (3,d)
    if s=='cost':
        return (2,F(7)) if d-t<2 else (3,F(9))
    assert s=='partial'
    if t<F(15,2): return (3,D0)
    if t==F(15,2):return (2,t) if d<F(21,2) else (3,F(21,2))
    assert t==F(35,4)
    return (2,t) if d<F(245,22) else (3,F(245,22))
def totals(s,vc):
    gain=sw=F(0); outcomes=Counter()
    for v,w in vc.items():
        o,p=contract(s,v)
        assert v[o]>=p
        gain+=w*(p+G[o]); sw+=w*(v[o]+G[o])
        outcomes['C' if o==2 else 'AC']+=w
        if s in ('full','private','cost','joint_value'):
            assert v[o]+G[o]==max(x+y for x,y in zip(v,G))
    return gain,sw,dict(outcomes)
def check_menu(s,vc):
    menus=set(contract(s,v) for v in vc)
    e=F(1,10000)
    # Slight perturbations implement all selected options by strict choice.
    for v in vc:
        j,p=contract(s,v)
        def price(o,z):
            if s in ('private','joint_value'):return z-e*(2 if o==2 else 1)
            if s=='partial':return z-e*(2 if o==3 else 1)
            return z-e
        assert v[j]-p>=max([0]+[v[o]-z for o,z in menus])
        assert v[j]-price(j,p)>max([0]+[v[o]-price(o,z) for o,z in menus if (o,z)!=(j,p)])
        assert v[0]<15 and v[1]<15
        # A always has value H with C. Matching A's cost plus e makes authorization strict.
        assert H-(H-e)>0 and (2+e)-2>0
def make_dual(V,W,l):
    # For type i and report j, u_i >= u_j + (v_i-v_j) x_j.
    # linprog is only used to find multipliers. Use exact arithmetic below.
    import numpy as np
    from scipy.optimize import linprog
    n,m=len(V),len(G)
    v=np.array(V,float);w=np.array(W,float)
    obj=np.column_stack([w[:,None]*(v+np.asarray(G,float))*(1+float(l)),-w])
    pairs=[(i,j) for i in range(n) for j in range(n) if i!=j]
    rows=np.zeros((len(pairs),n,m+1))
    for k,(i,j) in enumerate(pairs):
        rows[k,i,-1]=-1
        rows[k,j,-1]=1
        rows[k,j,:m]=v[i]-v[j]
    eq=np.zeros((n,n,m+1))
    for i in range(n):eq[i,i,:m]=1
    sol=linprog(-obj.ravel(),A_ub=rows.reshape(len(pairs),-1),b_ub=np.zeros(len(pairs)),
                A_eq=eq.reshape(n,-1),b_eq=np.ones(n),bounds=(0,None),method='highs')
    assert sol.success
    edges=[(i,j,-float(z)) for (i,j),z in zip(pairs,sol.ineqlin.marginals) if -z>1e-8]
    # Recover a rational solution from the tight linear constraints of this basis.
    rows=[]
    def tight(row,rhs):
        if abs(sum(x*z for x,(_,_,z) in zip(row,edges))-float(rhs))<1e-7:
            rows.append(list(map(F,row))+[F(rhs)])
    for j in range(n):
        tight([int(a==j)-int(b==j) for a,b,_ in edges],W[j])
        f=int(np.argmax(sol.x.reshape(n,m+1)[j,:m]))
        for o in range(m):
            if o==f:continue
            tight([V[a][o]-V[j][o]-V[a][f]+V[j][f] if b==j else 0 for a,b,_ in edges],
                  W[j]*(1+l)*(V[j][o]+G[o]-V[j][f]-G[f]))
    piv={}
    for r in rows:
        for col,vrow in piv.items():
            if r[col]:r=[x-r[col]*y for x,y in zip(r,vrow)]
        col=next((j for j,x in enumerate(r[:-1]) if x),None)
        if col is None:
            assert not r[-1]
            continue
        piv[col]=[x/r[col] for x in r]
    ans=[F(z).limit_denominator(10**8) for _,_,z in edges]
    for j,r in reversed(list(piv.items())):
        ans[j]=r[-1]-sum(x*y for k,(x,y) in enumerate(zip(r,ans)) if k!=j)
    return [[i,j,str(x)] for (i,j,_),x in zip(edges,ans)]
def verify_bound(V,W,l,cert):
    # Upper bound on profit + l*welfare for any lottery satisfying IC and IR.
    n=len(V)
    rem=list(W)
    upper=[[W[j]*(1+l)*(x+y) for x,y in zip(V[j],G)] for j in range(n)]
    for i,j,val in cert:
        z=F(val)
        assert z>=0 and i!=j and 0<=i<n and 0<=j<n
        rem[i]-=z
        rem[j]+=z
        for o in range(len(G)):upper[j][o]-=z*(V[i][o]-V[j][o])
    assert min(rem)>=0,(min(rem),float(min(rem)),l,len(V))
    return sum(max(row) for row in upper)
def state_check():
    # Historical F-copy, with the same ledger and the same observable counts.
    I={'e2','a2','o1'}
    rows=[]
    for a in ['a2','a3']:
        con.execute("delete from cost_obs where source='copy'")
        con.execute("insert into cost_obs select 'copy',shipment_token,cost from cost_obs where source='A' and shipment_token=?",('invoice_'+a,))
        ids,R=reports(0)
        rows.append((ids,R))
        v=[70*(F(1,4)-F(1,4+len(x-I))) for x in ids]
        print('alternate fee',a,'region 1 counts',list(map(len,ids)),'C-only value',v[2],'AC value',v[3],'increment',v[3]-v[2])
        assert v[3]-v[2]==(3 if a=='a2' else F(7,4))
        assert all((20-F(120,6+len(x-own[0])))==(L if j<2 else H) for j,x in enumerate(ids))
    assert list(map(len,rows[0][0]))==list(map(len,rows[1][0]))
    for j in [0,1,3]:
        assert rows[0][0][j]==rows[1][0][j]
        for x,y in zip(rows[0][1][j],rows[1][1][j]):
            assert all(abs(a-b)<1e-9 for a,b in zip(x,y))
    con.execute("delete from cost_obs where source='copy'")
def run():
    path=root/'dual.json'
    replay='--check' in sys.argv
    certs=json.loads(path.read_text()) if replay else {}
    state_check()
    base=None
    for k in range(8):
        vc=Counter(values(k,I)[1]+(F(0),) for I in ledgers)
        assert sum(vc.values())==165
        stats={s:totals(s,vc) for s in ('cost','private','partial','joint_value','full')}
        if k==0:
            base=stats
            for s,(g,w,c) in stats.items():
                print(s,c,'profit',show(g/165),'welfare',show(w/165),'C rent',show((w-g)/165))
            print('private -> partial: lost welfare',show((stats['private'][1]-stats['partial'][1])/165))
            for t in sorted(set(v[2] for v in vc)):
                print('t',t,'d counts',[(str(d),sum(w for v,w in vc.items() if v[2:4]==(t,d))) for d in sorted(set(v[3] for v in vc if v[2]==t))])
        assert stats==base
        check_menu('cost',vc)
        for t in [None,*sorted(set(v[2] for v in vc))]:
            group={v:w for v,w in vc.items() if t is None or v[2]==t}
            s='private' if t is None else 'partial'
            check_menu(s,group)
            V=sorted(group);W=[group[v] for v in V]
            rev,sw,_=totals(s,group)
            for l in (F(-1,100),F(1,100)):
                tag=f'{k}|{t}|{l}'
                if not replay:certs[tag]=make_dual(V,W,l)
                b=verify_bound(V,W,l,certs[tag])
                assert b==rev+l*sw,(tag,b-rev-l*sw)
        for v in vc:
            check_menu('full',{v:vc[v]})
            assert contract('joint_value',v)==contract('full',v)
        for d in set(v[3] for v in vc):
            check_menu('joint_value',{v:w for v,w in vc.items() if v[3]==d})
        # In t=7.5, the best common payment for an efficient allocation is D0.
        sub={v:w for v,w in vc.items() if v[2]==F(15,2)}
        assert all(v[3]-v[2]>2 for v in sub)
        assert min(v[3] for v in sub)==D0
        assert sum(sub.values())==84
        assert totals('partial',sub)[0]/84-(G[3]+D0)==F(31,63)
        assert (stats['full'][1]-stats['partial'][1])/165==F(16,495)
    assert len(certs)==80
    if not replay:path.write_text(json.dumps(certs,sort_keys=True,indent=None,separators=(',',':'))+'\n')
    print('All 8 K masks passed, 80 exact dual bounds. IR, IC and strict menu perturbations checked.')
if __name__=='__main__':run()
