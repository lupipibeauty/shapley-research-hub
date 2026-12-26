"""Run python reproduce.py in this directory. Inputs are synthetic historical report memberships."""
from testbench import *
from check import check
from pair import pair
import csv

def verify_input():
    for f,_,l,m in R:
        for key in keys:
            s={'a0','e1'}
            if 'A' in key:s.add('a1')
            if 'C' in key:
                s.update(['e2','e3'])
                for j in range(3):
                    if (('A'in key or f&(1<<j)) and ('D'in key or l&(1<<j))):
                        s.add('a'+str(j+2))
            assert sorted(s)==sorted(m[key])
def results():
    cache={}
    for v,cd in hist:
        x=np.array(v,float)
        e=calc(x,1)
        p=calc(x,2)
        rent=[e[0]-calc(x,1,i)[0] for i in range(3)]
        assert abs(sum(rent)-e[1])<1e-7
        assert min(rent)>-1e-8 and p[0]-p[1]>=e[0]-e[1]-1e-8 and e[0]>=p[0]-1e-8
        cache[v]=[*e,*p,*rent,e[0]-e[1]-x[0],p[0]-p[1]-x[0]]
    fields=['welfare','cost','probA','probC','probD','probACD','probEmpty']
    data=[]
    with open('states.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['F','R','C_ledger','base','free_welfare','free_probC']+['efficient_'+x for x in fields]+['profitopt_'+x for x in fields]+['rent_A','rent_C','rent_D','efficient_gain_vs_base','profitopt_gain_vs_base'])
        for a,_,b,m in R:
            for h in books:
                v,c=zip(*(values(tuple(sorted(m[z])),len(set(m[z])-h)) for z in keys))
                cp=min(1,max(0,float(c[2]-c[0])/6))
                row=[float(v[0]),float(v[0])+cp*float(v[2]-v[0])-3*cp**2,cp,*cache[v]]
                if row[-2]<0:assert {'e2','e3'}<=h and len(m['C'])==4
                data.append(row)
                w.writerow([a,b,' '.join(sorted(h)),*row])
                if (a,b)==(4,0) and h in [{'e2','e3','o3'},{'a3','e3','o3'}]:print(sorted(h),np.array(row))
    x=np.array(data)
    print('averages',x.mean(axis=0))
    print('below base', (x[:,-2]<0).sum(), 'worst gap vs base',x[:,-2].min())
    print('positive extra profit under optimal mechanism',x[:,-1].min())
    print('minimum efficient total profit',min(x[:,0]+x[:,-2]))
    print('state-conditional efficiency loss interval',min(x[:,3]-x[:,10]),max(x[:,3]-x[:,10]))
if __name__=='__main__':
    verify_input()
    results()
    pair()
    check()
