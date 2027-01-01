"""Offline infrastructure tests only. No policy outputs are LLM observations."""
from collections import Counter
from market import *
import sys

def blocked(f,*a):
    try:f(*a)
    except (ValueError,RuntimeError):return
    raise AssertionError('invalid action accepted')
def emit(file,seq):
    with open(file,'w') as f:
        for v in seq:f.write(json.dumps(v,ensure_ascii=False,sort_keys=True)+'\n')
def run():
    worlds=list(generate());assert len(worlds)==60 and worlds==list(generate())
    assert len({x['cell'] for x in SAMPLE})==12
    assert len({s for x in SAMPLE for s in x['ids']})==36
    assert Counter(x['need'] for x in SAMPLE)=={1:4,2:4,3:4}
    assert SAMPLE[0]['ids']==[189,315,654] and SAMPLE[0]['target']==44
    d=Path('generated');d.mkdir(exist_ok=True)
    emit(d/'private_worlds.jsonl',worlds)
    schedule=[(w['key'],arm) for w in worlds for arm in range(6)]
    random.Random(10665).shuffle(schedule)
    emit(d/'schedule.jsonl',schedule)
    for arm in range(6):
        emit(d/f'E{arm}.jsonl',(packet(w,arm,k) for w in worlds for k in ABC))
    count=0;scope=Counter()
    for w in worlds:
        x=SAMPLE[w['sample']]
        assert sorted(w['ids'])==x['ids']
        for i,k in enumerate(ABC):
            options=[]
            for b,c in itertools.product([0,1],repeat=2):
                net=[]
                for v in [0,1]:
                    a=[b,c];a.insert(i,v)
                    g=scenario(x,a,i)['reduction']*w['types'][k]['weight']
                    net.append(max(0,g-w['price'])+v*(w['reward']-w['types'][k]['cost']))
                options.append(net[1]-net[0])
            scope[x['need'], 'switch' if min(options)<0<max(options) else 'fixed']+=1
        for arm in range(6):
            for k in ABC:
                z=deepcopy(w)
                for j in ABC:
                    if j!=k:z['types'][j]={'cost':999,'weight':999}
                assert packet(z,arm,k)==packet(w,arm,k)
                assert set(packet(w,arm,k))=={'prompt','public','private'}
                assert packet(w,arm,k)['public']==packet(w,0,k)['public']
                assert packet(w,arm,k)['private']==packet(w,0,k)['private']
            m=Market(w,arm)
            blocked(m.offer,'B');blocked(m.commit,'C',2);blocked(m.request,'B','actual')
            if arm>=3:
                blocked(m.commit,'A',1);blocked(m.forecast,'A',[.2]*4)
                m.forecast('A',[.25]*4);blocked(m.forecast,'A',[.25]*4)
            else:blocked(m.forecast,'A',[.25]*4)
            m.commit('A',1);blocked(m.commit,'A',0);blocked(m.request,'A','coverage')
            blocked(m.offer,'C');blocked(m.buy,'B',1)
            assert m.request('C','scenario','000')==Market(w,arm).request('C','scenario','000')
        for a in STATES:
            for purchases in STATES:
                history=[]
                for order in ('ABC','CBA'):
                    m=Market(w,3)
                    for k in order:
                        m.forecast(k,[.25]*4);m.commit(k,a[ABC.index(k)])
                    blocked(m.settle)
                    for k in ABC:m.buy(k,purchases[ABC.index(k)])
                    blocked(m.buy,'A',0)
                    out=m.settle()
                    assert out['outside_purchase']==int(sum(a)>=x['need'])
                    history.append(out)
                assert history[0]==history[1]
                count+=1
    print('12 distinct cells / 36 distinct candidate sellers / 60 private worlds')
    print('paired assignments',len(schedule),'isolated role packets',len(schedule)*3)
    print('settlement checks',count,'each in two submission orders')
    print('change in sign of marginal own payoff across peer choices',sorted(scope.items()))
    print('PASS: private fields, treatment pairing, invalid actions, sealed votes, accounting, reproducibility')
    if len(sys.argv)>1: compare_old(Path(sys.argv[1]).resolve())

def compare_old(old):
    sys.path.insert(0,str(old))
    import pandas as pd,numpy as np
    from production import kernel
    raw=pd.read_csv(old/'summer/matrix.csv');checks=0
    for x in SAMPLE:
        t=raw[raw.cell==x['cell']].pivot(index='seller',columns='route',values='intersection').fillna(0)
        v=t.loc[x['ids']].values;u=t.drop(x['ids']).values
        assert list(zip(t.columns,u.sum(0),(u>0).sum(0)))==list(map(tuple,x['base']))
        assert len(u)==x['base_sellers'] and np.all(v.sum(1)==1)
        for a in STATES:
            r=np.vstack([u,np.array(a)[:,None]*v]);n=r.sum(0)
            flag=(n>=5)&((r>0).sum(0)>=2)
            for i in range(3):
                own=v[[i]]
                val=kernel(own,(n-a[i]*v[i])[None,None,:],flag[None,None,:],np.ones((1,1),bool),own.argmax(1))[1].item()
                s=scenario(x,a,i)
                assert math.isclose(s['reduction'],val,abs_tol=1e-12)
                assert list(t.columns[flag])==s['catalog']
                checks+=1
    print('PASS: legacy kernel and published catalog comparisons',checks)
if __name__=='__main__':run()
