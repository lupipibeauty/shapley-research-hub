"""Exact cross-source moment and linear-summary experiment; synthetic factorial population.
R1 directions inherited; no data privacy or cost assumptions. Python+sympy.
"""
from itertools import product, combinations, permutations
from pathlib import Path
import csv, sqlite3, math
import sympy as s
P=Path(__file__).parent
Q=s.Rational

def write(name, rows):
    with (P/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def fit(C, indices, y):
    if not indices:return s.zeros(1,0),C[y,y]
    b=C.extract([y],indices)*C.extract(indices,indices).inv()
    return b,s.factor(C[y,y]-(b*C.extract(indices,[y]))[0])

def shap(v):
    p=[sum((v[m|1<<i]-v[m])/Q(3*math.comb(2,m.bit_count())) for m in range(8) if not m>>i&1) for i in range(3)]
    pp=[0]*3
    for order in permutations(range(3)):
        m=0
        for i in order:pp[i]+=(v[m|1<<i]-v[m])/6;m|=1<<i
    assert all(abs(float(a-b))<1e-12 for a,b in zip(p,pp))
    assert abs(float(sum(p)-v[7]))<1e-12
    return p

rows=[]; ranks=[]; alloc=[]; moments=[]; samples=[]
for name,r,aligned in [('R1_mixed',1,False),('aligned_control',1,True),('repeated_mixed',2,False)]:
    directions=[(1,3)]*r+[(3,1)]*r+([(2,2),(1,1)] if aligned else [(3,1),(-1,3)])
    n=len(directions); a=2*r; y=n
    owners=[list(range(a)),[a],[a+1]]
    X=s.Matrix(directions); C=(X*X.T+s.eye(n)).row_join(X*s.Matrix([1,1]));C=C.col_join(s.Matrix([[sum(d) for d in directions]+[2]]))
    obs=[]
    for rid,z in enumerate(product([-1,1],repeat=n+2)):
        v=[d[0]*z[0]+d[1]*z[1]+z[j+2] for j,d in enumerate(directions)]+[z[0]+z[1]]
        obs.append(v)
        samples.append(dict(scenario=name,rid=rid,**{f'x{j}':(v[j] if j<n else '') for j in range(6)},target=v[-1]))
    M=s.Matrix(obs); assert M.T*M/len(obs)==C and all(sum(M[:,j])==0 for j in range(n+1))
    conn=sqlite3.connect(':memory:')
    for owner,ids in enumerate(owners+[[y]]):
        conn.execute('CREATE TABLE t%d(rid INTEGER PRIMARY KEY,%s)'%(owner,','.join(f'x{j} INTEGER' for j in ids)))
        conn.executemany('INSERT INTO t%d VALUES(%s)'%(owner,','.join('?' for _ in range(1+len(ids)))),[(rid,*[v[j] for j in ids]) for rid,v in enumerate(obs)])
    join='t0 JOIN t1 USING(rid) JOIN t2 USING(rid) JOIN t3 USING(rid)'
    for j in range(n+1):
        for k in range(j,n+1):
            cnt,smj,smk,cross=conn.execute(f'SELECT COUNT(*),SUM(x{j}),SUM(x{k}),SUM(x{j}*x{k}) FROM '+join).fetchone()
            assert Q(cross,cnt)-Q(smj,cnt)*Q(smk,cnt)==C[j,k]
            moments.append(dict(scenario=name,j=j,k=k,n=cnt,sum_j=smj,sum_k=smk,cross=cross,covariance=str(C[j,k])))
    conn.close()
    # Collect A coefficients over each context containing A. Row span is exact certificate.
    coeff=[]
    for m in [1,3,5,7]:
        idx=[j for i in range(3) if m>>i&1 for j in owners[i]]
        b,e=fit(C,idx,y);coeff.append(b[:,:a])
        ranks.append(dict(scenario=name,mask=m,A_coeff=';'.join(map(str,b[:,:a])),raw_mse=str(e)))
    stack=s.Matrix.vstack(*coeff); ends=s.Matrix.vstack(coeff[0],coeff[-1]);basis=s.Matrix.vstack(*stack.rowspace())
    assert ends.rank()==1 and basis.rank()==(1 if aligned else 2)
    print(name,'nrows',len(obs),'local A dimensions',a,'endpoint rank',ends.rank(),'all-context rank',stack.rank(),'basis',basis)
    values={}
    for method,Aproj in [('raw',s.eye(a)),('endpoint',s.ones(1,a)),('all_context',basis)]:
        for m in range(8):
            R=[];idx=[]
            if m&1:
                for j in range(Aproj.rows):R.append(list(Aproj[j,:])+[0]*(n+1-a))
            for i in [1,2]:
                if m>>i&1:R.append([int(j==owners[i][0]) for j in range(n+1)])
            R.append([int(j==y) for j in range(n+1)])
            R=s.Matrix(R);T=R*C*R.T; beta,mse=fit(T,list(range(R.rows-1)),R.rows-1)
            # direct prediction on finite population independently checks exact MSE
            Z=M*R.T; pred=Z[:,:-1]*beta.T if beta.cols else s.zeros(len(obs),1)
            err=Z[:,-1]-pred; assert (err.T*err)[0]/len(obs)==mse
            values[method,m]=mse
            if method=='all_context':assert mse==values['raw',m]
            if method=='endpoint' and m in [0,1,2,4,6,7]:assert mse==values['raw',m]
            rows.append(dict(scenario=name,method=method,mask=m,A_dimension=Aproj.rows,mse=str(mse),mse_value=str(2-mse),gaussian_log_value=math.log(float(2/mse))/2))
    if aligned:assert all(values['endpoint',m]==values['raw',m] for m in range(8))
    else:assert all(values['endpoint',m]>values['raw',m] for m in [3,5])
    for value in ['mse','gaussian_log']:
        for method in ['raw','endpoint','all_context']:
            v=[2-values[method,m] if value=='mse' else math.log(float(2/values[method,m]))/2 for m in range(8)]
            for i,p in enumerate(shap(v)):
                alloc.append(dict(scenario=name,value=value,method=method,owner='ABC'[i],contribution=float(p),pay=float(1000*p/v[7])))
    print('MSE raw',[str(values['raw',m]) for m in range(8)],'endpoint',[str(values['endpoint',m]) for m in range(8)])
write('coalitions.csv',rows);write('rank_certificate.csv',ranks);write('allocations.csv',alloc);write('sql_moments.csv',moments);write('population.csv',samples)
print('PASS:',len(rows),'coalition/method cases,',len(moments),'SQL moment queries,',len(samples),'synthetic records; exact MSE and subset/permutation allocation checks')
