from study import *
from collections import Counter
@lru_cache(None)
def common(m,a,b,c,x,y):
    # m=target among A,C. cash is independent of purchase. q same for both.
    best=(-100,)
    for p in (a,b,c):
        for q in (0,p,a,c):
            if q>p:continue
            net=p*(b>=p)
            for bit,v,e,k in [(1,a,x,2),(2,c,y,3)]:
                if m&bit:net+=q*(v>=q)-max(0,k+max(0,e-p)-max(0,v-q))
                else:net+=p*(v>=p)
            best=max(best,(net,p,q))
    return best
def run():
    rows=list(csv.DictReader(open('profiles.csv')))
    with open('controls.csv','w') as fp:
        w=csv.writer(fp);w.writerow('task weight no_reward_C no_reward_all_value_opt0 mix_strictly_more_than_cash_withoutD cash_gain_fixed_targets quality_fails_fixed_targets m_targets common_gain common_below_role Cpure_gain min_B_minus_C'.split())
        for t,name in enumerate(T):
            p=Counter();gap=100
            for row in rows:
                wt=int(row['count']);n,tau=[tuple(map(int,row[x].split())) for x in ('n','unknown')]
                sol,z=solve(n,tau,t)
                p['w']+=wt
                p['C']+=wt*(z[2]>0)
                p['a']+=wt*(abs(z[3]-opt(sol['social'],0)[0])<EPS)
                p['b']+=wt*(opt(sol['mixall'],0)[0]>opt(sol['cashall'],0)[0]+EPS)
                for m in range(8):
                    a,b,c=(20/3 if m&2 else 20/7),65/3-30/(2+n[m]),C(t,tau[m])
                    gap=min(gap,b-c)
                    pure=[price(a,b,0,ae,0,m&3,0)[0] for ae in (a,20/7)]
                    ix=common(m&3,a,b,c,a,C(t,tau[m&~2]))[0]
                    jx=common(m&3,a,b,c,20/7,C(t,tau[0]))[0]
                    assert sol['cashall'][m][0]<=jx+EPS and jx<=sol['mixall'][m][0]+EPS
                    p['common']+=wt*(jx>ix+EPS)
                    p['below']+=wt*(jx<sol['mixall'][m][0]-EPS)
                    # A itself is dual. Turning only C pure need not eliminate gains for A.
                    if abs(pure[1]-pure[0])>EPS and m&1:p['pure']+=wt
                    if not m&1:assert pure[0]==pure[1]
                    assert price(0,b,0,0,0,m&3,0)[0]==price(0,b,0,0,0,m&3,1)[0]
                    p['targets']+=wt
                    p['gain']+=wt*(sol['cashall'][m][0]>sol['cashind'][m][0]+EPS)
                    p['q']+=wt*(sol['cashall'][m][0]>sol['cashgate'][m][0]+EPS)
            print(name,p)
            w.writerow([name,*[p[i] for i in ['w','C','a','b','gain','q','targets','common','below','pure']],gap])
run()
