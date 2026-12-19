from fractions import Fraction as F
import csv
from collections import Counter
import subprocess,sys
for file in ['figure5','solve','signals','roles']:
    subprocess.run([sys.executable,file+'.py']+(sys.argv[1:] if file=='solve' else []),check=True)
def read(name):
    return list(csv.DictReader(open(name+'.csv')))
rows=read('witness')
assert [sum(int(i[t]) for i in rows) for t in ['launch1','launch2','launchPool']]==[155,155,149]
assert sum(float(i['d'])<10 for i in rows)==56
assert sum(float(i['c1'])>=8.75 for i in rows)==95
P=F(56,3);H=F(20,3);capC=F(175,18)-3
assert F(109,165)*F(26,3)<capC
with open('profits.csv','w') as fp:
    w=csv.writer(fp);w.writerow('contract info A_net C_net B total exact'.split())
    for mode in ['common','role','role_cash']:
        for sig,k in [('none',149),('full',155)]:
            qa=H-F(330,k);qc=F(9,2)
            if mode=='common':qa=qc=min(qa,qc)
            if mode=='role_cash':qa=H-2;qc=capC
            if mode=='role':
                rr=read('roles')
                assert abs(max(float(i['net']) for i in rr if sig=='full' or float(i['posterior'])==.5)-float(qa+qc))<1e-9
            y=P+qa+qc
            w.writerow([mode,sig,float(qa),float(qc),float(P),float(y),str(y)])
            print(mode,sig,y,float(y))
