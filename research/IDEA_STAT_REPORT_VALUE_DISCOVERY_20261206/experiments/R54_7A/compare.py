from study import *
from fractions import Fraction as F
def rows(f):return list(csv.DictReader(open(f+'.csv')))
profiles=rows('profiles')
records=rows('optima')
examples=set();summ={}
with open('summary.csv','w') as fp, open('examples.csv','w') as eg:
    out=csv.writer(fp);ex=csv.writer(eg)
    out.writerow('task mode weight increase decrease same platform_earlier_than_social platform_later_than_social noD_gain D_gain withD_equals_FB withoutD_equals_FB'.split())
    ex.writerow('task direction id weight F K R ledger n unknown policy p0 pD set0 setD profit0 profitD Dcut'.split())
    for (_,task),xs in it.groupby(records,key=lambda x:(x['id'],x['task'])):
        z={x['regime']:x for x in xs}
        w=profiles[int(_)];n=int(w['count']);s=float(z['social']['cutoff'])
        for mode in ['cash','mix']:
            a,b=z[mode+'ind'],z[mode+'all']
            v,u=[float(h['cutoff']) for h in (a,b)]
            f=summ.setdefault((task,mode),Counter())
            f['weight']+=n
            sig='increase' if u>v+EPS else ('decrease' if u<v-EPS else 'same')
            f[sig]+=n
            if u>s+EPS:f['earlier']+=n
            if u<s-EPS:f['later']+=n
            for i in ['0','D']:
                if float(b['profit'+i])>float(a['profit'+i])+EPS:f[i]+=n
                if abs(float(b['welfare'+i])-float(z['social']['profit'+i]))<EPS:f['efficient'+i]+=n
            if sig!='same' and (task,sig) not in examples and v>=-EPS and u>=-EPS:
                examples.add((task,sig))
                for h in [a,b,z['social'],z['mixind']]:
                    ex.writerow([task,sig,*w.values(),h['regime'],*[str(F(float(h[j])).limit_denominator(100000)) if j[:4]!='list' else h[j] for j in ['p0','pD','list0','listD','profit0','profitD','cutoff']]])
    for k,f in summ.items():out.writerow([*k,*[f[x] for x in 'weight increase decrease same earlier later 0 D efficientD efficient0'.split()]])
