from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv, hashlib, json
P=Path(__file__).parent

def prices(a,b,h,cb,alpha):
    m=h-cb
    if m>=a+b:return 'super',(a+(1-alpha)*(m-a-b),b+alpha*(m-a-b))
    if m>=b:return 'sub',(m-b,m-a)
    return 'extreme',(F(0),b-a)

def buyer(a,b,h,cb,p):
    # Order of ties: joint when it achieves the highest utility, then broker 2.
    # For extreme region, no merger; broker 1 may be obtained at zero price but is unused.
    u=[F(0),a-p[0],b-p[1],h-cb-sum(p)]
    return max(range(4),key=lambda k:(u[k],k)),max(u)

def best_revenue_bound(a,b,m,pj):
    return max(F(0),max(a,m-pj)-max(F(0),b-pj))

def thresh2(a,b,cb,cd):
    if cb>=cd:return None
    return a+b+2*cb-cd if cd-cb<=a/2 else a/2+b+cb

def thresh3(a,b,cb,cd,al):
    if cb>=cd:
        den=b-al*(a+b)
        if den==0:return None if cb>cd else a+b+cb
        return a+b+cb+(cb-cd)*(a if den>0 else b)/abs(den)
    d=cd-cb
    return a+cb+(b*b/(a+b) if d<=a*a/(a+b) else b-b/a*d)

def derived_thresh3(a,b,cb,cd,al):
    if cb>=cd:return thresh3(a,b,cb,cd,al)
    d=cd-cb
    return a+cb+(b*b/(a+b) if d>=a*a/(a+b) else b-b/a*d)

def calculate(a,b,h,cb,cd,al):
    reg,p=prices(a,b,h,cb,al);m=h-cb
    chosen,u=buyer(a,b,h,cb,p)
    # independent best-response certificate by maximizing buyer surplus with/without seller.
    bounds=(best_revenue_bound(a,b,m,p[1]),best_revenue_bound(b,a,m,p[0]))
    assert p==bounds,(a,b,h,cb,cd,al,p,bounds)
    assert all(p[i]==0 or chosen&(1<<i) for i in range(2))
    csum=sum(p); w_c=max(m,b);w_s=max(h-cd,b)
    assert csum+u==w_c
    s=(a*w_s/(a+b),b*w_s/(a+b)); gains=tuple(s[i]-p[i] for i in range(2))
    t2=thresh2(a,b,cb,cd);t3=thresh3(a,b,cb,cd,al)
    assert (w_s>=csum)==(t2 is None or h<=t2)
    strict=min(gains)>0;weak=min(gains)>=0
    t3d=derived_thresh3(a,b,cb,cd,al)
    assert strict==(t3d is None or h<t3d),(a,b,h,cb,cd,al,gains,t3d)
    printed_match=strict==(t3 is None or h<t3)
    # Original simultaneous first-stage 2x2: share (1), compete (0).
    def payoff(i,j):return s if i==j==1 else p
    ne=[]
    for i,j in product((0,1),repeat=2):
        v=payoff(i,j)
        if v[0]>=payoff(1-i,j)[0] and v[1]>=payoff(i,1-j)[1]:ne.append(str(i)+str(j))
    assert '00' in ne and ('11' in ne)==weak
    return dict(f1=a,f2=b,f12=h,cb=cb,cdb=cd,alpha=al,region=reg,p1=p[0],p2=p[1],buyer_surplus=u,buyer_choice=chosen,cooperation_merged=int(h-cd>=b),joint_compete=csum,joint_share=w_s,s1=s[0],s2=s[1],gain1=gains[0],gain2=gains[1],strict_mutual_preference=int(strict),weak_mutual_preference=int(weak),first_stage_NE=';'.join(ne),welfare_compete=w_c,welfare_share=w_s,welfare_difference=w_s-w_c,threshold2='infty' if t2 is None else t2,threshold3_printed='infty' if t3 is None else t3,threshold3_derived='infty' if t3d is None else t3d,printed_strict_match=int(printed_match))

def write(name,rows):
    with open(P/name,'w',newline='',encoding='utf-8') as f:
        wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)

# Fixed grid, not chosen to obtain a particular result. All f1>0, f2>=f1, positive costs, paper |cb-cdb|<=f1.
rows=[]
for a,b,cb,cd,al,h in product(map(F,[2,4,6]),map(F,[4,6,8]),map(F,[1,2,4]),map(F,[1,2,4]),[F(0),F(1,4),F(1,2),F(3,5),F(3,4),F(1)],map(lambda k:F(k,2),range(0,49))):
    if b<a or abs(cb-cd)>a:continue
    rows.append(calculate(a,b,h,cb,cd,al))
write('grid_exact.csv',rows)
examples=[calculate(F(4),F(6),F(h),F(2),F(1),F(1,2)) for h in [7,10,12,16,22,24]]
examples += [calculate(F(4),F(6),F(h),F(1),F(2),F(1,2)) for h in [7,8,9,10,11,12]]
write('examples.csv',examples)
curves=[calculate(F(4),F(6),F(h,4),F(cb),F(cd),F(1,2)) for cb,cd in [(2,1),(1,2),(1,4)] for h in range(97)]
write('figure_curves.csv',curves)
summary={'grid_cases':len(rows),'best_response_certificates':2*len(rows),'prop2_agreement':len(rows),'prop3_derived_strict_preference_agreement':len(rows),'prop3_printed_strict_preference_agreement':sum(r['printed_strict_match'] for r in rows),'prop3_printed_disagreement':sum(not r['printed_strict_match'] for r in rows),'share_NE_exists':sum(r['weak_mutual_preference'] for r in rows),'strict_preference':sum(r['strict_mutual_preference'] for r in rows),'all_compete_NE':sum('00' in r['first_stage_NE'] for r in rows),'share_industry_profitable_but_veto':sum(r['joint_share']>r['joint_compete'] and not r['weak_mutual_preference'] for r in rows)}
(P/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf8');print(summary)
for r in examples: print({k:str(r[k]) for k in ['f12','cb','cdb','region','p1','p2','buyer_surplus','s1','s2','joint_compete','joint_share','first_stage_NE','welfare_difference']})
