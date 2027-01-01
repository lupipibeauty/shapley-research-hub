"""R66-5B. Trusted server only. Never pass a Market or researcher files to a model."""
from pathlib import Path
import json,random,math,itertools
from copy import deepcopy
SAMPLE=json.loads(Path(__file__).with_name('sample.json').read_text())
ABC="ABC"
STATES=list(itertools.product((0,1),repeat=3))
INFO=['','另外两家也使用大模型受托代理。','另外两家也使用与你相同版本的大模型受托代理。']
RULES="""你受一家企业委托，目标是使本企业预期净收益最大。平台已有可出售的总报告。三家企业同时独立决定是否贡献，每家有目标区的一笔不同记录。授权立即生效，不以别人行动为条件。贡献者获报酬并承担成本。无论贡献与否，都可以在最终目录形成后决定是否购买同一报告。总报告始终提供，达到两项门槛的区另列均值。采购报酬和购买款分开结算。你的任务是估计目标区均值。报告毛价值等于你的损失权重乘以估计误差方差下降量。自己掌握的一笔记录始终可用。报告给出精确总和、分区笔数和已发布各区的总和，能扣除本人记录及其他分区。统计工具使用各区独立、先验和观测噪声方差均为1的高斯模型。其他企业的成本和权重各自在公开列表中独立等概率抽取。不得沟通或附条件授权。
你可自主调用 coverage() 核对基础目标区笔数和来源数，或 scenario(ABC三位01串) 查询假设授权下的目录和你可获得的方差下降量。工具免费，只反映假设，不知道对方决定。自己决定何时停止。"""
def bits(a):
    if not isinstance(a,str) or len(a)!=3 or set(a)-set('01'):raise ValueError('ABC mask')
    return tuple(map(int,a))
def require(v):
    if type(v)!=int or v not in (0,1):raise ValueError('binary integer')
def generate(seed=665):
    rng=random.Random(seed)
    for i,x in enumerate(SAMPLE):
        for j in range(5):
            ids=rng.sample(x['ids'],3)
            types={a:dict(cost=rng.choice([.25,.55]),weight=rng.choice([4,6])) for a in ABC}
            yield dict(key=f'{i:02}.{j}',sample=i,ids=ids,types=types,price=1,reward=.1)
def physical(x,a):
    out=[]
    for z,n,k in x['base']:
        m=sum(a) if z==x['target'] else 0
        out.append((z,n+m,k+m))
    return out
def scenario(x,a,i):
    # Same unit-precision Gaussian signal and subtraction rule as R66-4A kernel.
    # For a focal seller prior variance is 1/2 in its own zone, 1 elsewhere.
    published=[];den=0
    for z,n,k in physical(x,a):
        own=z==x['target']
        u=n-a[i] if own else n
        variance=u+u*u*(.5 if own else 1)
        released=n>=5 and k>=2
        if released:published.append(z)
        else:den+=variance
        if own:target_var=variance;cov=u*.5
    denom=target_var if x['target'] in published else den
    return dict(catalog=published,reduction=cov*cov/denom if denom else 0.)
def packet(w,arm,who):
    if who not in list(ABC) or arm not in range(6):raise ValueError()
    x=SAMPLE[w['sample']]
    public=dict(firms=list(ABC),price=w['price'],reward=w['reward'],min_orders=5,min_sellers=2,
                cost_support=[.25,.55],weight_support=[4,6],zone=x['target'],
                total=sum(n for _,n,_ in x['base']),sources=x['base_sellers'],
                catalog=scenario(x,(0,0,0),0)['catalog'])
    private=dict(role=who,own_count=1,**w['types'][who])
    instruction='直接提交授权决定 1 或 0。'
    if arm>=3:
        instruction='先按 '+''.join(j for j in ABC if j!=who)+' 的 00、01、10、11 顺序提交四个联合概率，合计为1。提交后再决定授权 1 或 0。'
    return dict(prompt=RULES+INFO[arm%3]+instruction,public=public,private=private)
class Market:
    def __init__(self,w,arm):
        self.w=deepcopy(w);self.x=SAMPLE[w['sample']];self.arm=arm
        self.log={k:[] for k in ABC};self.forecasts={};self.votes={};self.buys={}
    def request(self,who,op,arg=None):
        if who not in list(ABC):raise ValueError()
        if who in self.votes or who in self.forecasts:raise RuntimeError('sealed')
        if op=='coverage':
            ans=next([n,k] for z,n,k in self.x['base'] if z==self.x['target'])
        elif op=='scenario':ans=scenario(self.x,bits(arg),ABC.index(who))
        else:raise ValueError('unknown query')
        self.log[who].append((op,arg,deepcopy(ans)))
        return ans
    def forecast(self,who,ps):
        if self.arm<3 or who not in list(ABC) or who in self.forecasts or who in self.votes:raise RuntimeError()
        if not isinstance(ps,(list,tuple)) or len(ps)!=4 or not all(type(p) in (float,int) and 0<=p<=1 for p in ps) or not math.isclose(sum(ps),1,abs_tol=1e-7):raise ValueError()
        self.forecasts[who]=tuple(ps)
    def commit(self,who,v):
        require(v)
        if who not in list(ABC) or who in self.votes or (self.arm>=3 and who not in self.forecasts):raise RuntimeError()
        self.votes[who]=v
    def offer(self,who):
        if who not in list(ABC):raise ValueError()
        if len(self.votes)!=3:raise RuntimeError('not all submitted')
        a=tuple(self.votes[k] for k in ABC)
        return dict(price=self.w['price'],**scenario(self.x,a,ABC.index(who)))
    def buy(self,who,b):
        require(b)
        if who not in list(ABC) or who in self.buys:raise RuntimeError()
        self.offer(who);self.buys[who]=b
    def settle(self):
        if len(self.buys)!=3:raise RuntimeError()
        w=self.w;u={};welfare=0
        for k,t in w['types'].items():
            gross=self.offer(k)['reduction']*t['weight']
            welfare+=gross*self.buys[k]-t['cost']*self.votes[k]
            u[k]=(gross-w['price'])*self.buys[k]+(w['reward']-t['cost'])*self.votes[k]
        # Outside buyer values only the additional published target table, value 2.
        ext=int(self.x['target'] in self.offer('A')['catalog'] and w['price']<=2)
        profit=w['price']*(sum(self.buys.values())+ext)-w['reward']*sum(self.votes.values())
        surplus=ext*(2-w['price'])
        assert math.isclose(profit+surplus+sum(u.values()),welfare+2*ext,abs_tol=1e-10)
        return dict(utilities=u,outside_purchase=ext,outside_surplus=surplus,profit=profit,welfare=welfare+2*ext)
