import csv,subprocess,sys
from collections import Counter
for name in ['sign','cash','joint']:
    subprocess.run([sys.executable,name+'.py'],check=True)
def rows(name):return list(csv.DictReader(open(name+'.csv')))
assert len(rows('states'))==351
assert len(rows('joint'))==13
for line in rows('joint'):
    def same(t):return (t['R1'],t['R2'])==(line['R1'],line['R2'])
    late,early=[float(i['profit']) for i in rows('cash') if same(i)]
    assert abs(late-float(line['profit']))<1e-7 and early<=late+1e-7 and float(line['gap'])<=1e-6
assert sum(float(i['any'])>max(float(i['none']),float(i['full']))+1e-6 for i in rows('states'))==12
x=[i for i in rows('classes') if i['R1']=='0' and i['R2']=='3']
assert abs(float(x[-1]['profit'])-(365/21+14/3+4.5)*131/132)<1e-9
assert abs(float(x[-1]['profit'])-float(x[0]['profit'])-5/693)<1e-8
print('verified')
