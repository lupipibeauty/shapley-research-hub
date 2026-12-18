"""Regenerate the vector figure without external fonts or plotting packages."""
from pathlib import Path
import csv,json,math
from scipy.integrate import quad
root=Path(__file__).resolve().parent
data=json.loads((root/'checks.json').read_text())
with (root/'phase.csv').open() as f: phase=list(csv.DictReader(f))
teal='#00766f';navy='#1d324e';red='#b83f2c';gray='#586879'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="475" viewBox="0 0 1160 475">',
     '<rect width="1160" height="475" fill="white"/><g font-family="Noto Sans CJK SC, Microsoft YaHei, sans-serif">']
def line(x,y,a,b,col,w=1,dash=''):
    svg.append(f'<path d="M{x} {y} L{a} {b}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash or "none"}"/>')
def txt(x,y,s,col=navy,sz=15,anchor='start',bold=400):
    svg.append(f'<text x="{x}" y="{y}" fill="{col}" font-size="{sz}" font-weight="{bold}" text-anchor="{anchor}">{s}</text>')
def curve(points,col):
    coords=' '.join('%.2f,%.2f'%p for p in points)
    svg.append(f'<polyline points="{coords}" stroke="{col}" stroke-width="3.2" fill="none"/>')
def dot(x,y,col):
    svg.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{col}" stroke="white" stroke-width="1.5"/>')
def loss(q):
    a=q/(2*math.sqrt(8/3))
    return 120*q*q/256*math.exp(-a*a/2)*quad(lambda x:math.exp(-x*x/2)/math.sqrt(2*math.pi)/math.cosh(a*x),-12,12)[0]
x=lambda q:72+q*46
y=lambda d:365-d*98
X=lambda k:665+180*k
Y=lambda r:365-(r-.84)*1550
txt(38,38,'哪类运单最难扣除？',navy,22,bold=700)
txt(38,69,'两张运单同时提交时的使用价值损失',gray)
txt(624,38,'准确扣重会让更多企业交齐吗？',navy,22,bold=700)
txt(624,69,'允许按提交信息改价，纵轴为高需求企业平均交齐率',gray)
for v in range(6):
    a=v/2;line(72,y(a),532,y(a),'#dee6ef');txt(59,y(a)+5,'%g'%a,gray,14,'end')
for v in range(0,11,2):txt(x(v),388,str(v),gray,14,'middle')
line(72,y(2),532,y(2),red,1.5,'5 4')
curve([(x(i/25),y(loss(i/25))) for i in range(251)],teal)
dot(x(data['q_fixture']),y(data['d_fixture']),red)
txt(277,115,'原样本 4.013',red,16)
txt(374,160,'少交动机改变的界线',red,14)
txt(300,425,'两张运单的费用差额',navy,16,'middle')
for v in range(84,101,4):
    line(X(0),Y(v/100),X(2.55),Y(v/100),'#dee6ef');txt(652,Y(v/100)+5,str(v)+'%',gray,14,'end')
for v in range(6):txt(X(v/2),388,'%g'%(v/2),gray,14,'middle')
k=data['kstar'];line(X(k),Y(.84),X(k),Y(1),red,1.3,'4 4')
pts=[(X(float(r['k'])),Y(float(r['ordinary_reuse']))) for r in phase if float(r['k'])<=2.5]
curve(pts,navy);rate=float(phase[0]['exact_reuse'])
curve([(X(0),Y(rate)),(X(2.5),Y(rate)),(X(2.5),Y(1))],teal)
dot(X(k),Y(rate),red)
txt(681,Y(rate)-11,'准确扣重',teal,15)
txt(681,Y(.86)+5,'普通汇总',navy,15)
txt(X(k)-9,150,'分界点 1.688',red,15,'end')
txt(890,425,'每张合格运单扣除成本后的净奖励',navy,16,'middle')
txt(38,461,'R48  合成模型。左图虚线对应每张净奖励 1.5。右图在 2.5 的临界点采用交齐的均衡。',gray,14)
(root/'boundary.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n',encoding='utf-8')
