"""Run inside a folder with the three pinned sources listed in sources.json."""
import ast,copy,sys,json,hashlib
from pathlib import Path
from collections import defaultdict
from types import SimpleNamespace as Box
import numpy as np
import yaml
for f,h in json.loads(Path("sources.json").read_text())["files"].items():
    raw=Path(f).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==h,f
print('Source checks passed')
from dm.env.ci import SpecificEvolvingCIDataMarketEnv as CI
from dm.env.inc import SpecificEvolvingINCDataMarketEnv as INC
for Env in [CI,INC]:
 for share,buy in [(0,0),(1,0),(1,1)]:
    env=Env(T=1,K_max=1,d=2,user=dict(theta=[1,0],alpha=.4),
            platforms=[dict(X=[[1.,0.]],cost=[.1])],buyer=[dict(y=[1.,0.],beta=1.)])
    env.reset(seed=42)
    trace=[]
    for a in (0,1,0,share,.2,buy):
        mask=env._get_action_mask()
        trace.append((env.stage,int(mask.sum())))
        obs,mask,reward,done=env.step(np.array([a]*int(mask.sum())))
        if env.stage=="user_sharing":
            assert ("beta" in obs.obs)==(Env is CI)
    print(Env.__name__,share,buy,trace,reward)
    assert done
    assert trace[-1][1]==share and trace[-2][1]==share
    assert np.allclose([reward['user'],reward['buyer'],float(reward['platforms'][0])],{(0,0):[0,0,-.1],(1,0):[.5,0,.4],(1,1):[.3,.3,.6]}[share,buy])
# Execute original function bodies only. Stop the prompt builder before inference.
def extract(filename,name,stop=None):
    tree=ast.parse(Path(filename).read_text())
    (fn,)=[x for x in ast.walk(tree) if isinstance(x,ast.FunctionDef) and x.name==name]
    fn.decorator_list=[]
    if stop:
        pos=next(i for i,s in enumerate(fn.body) if isinstance(s,ast.Assign) and getattr(s.targets[0],"id",None)==stop)
        fn.body=fn.body[:pos+1]+[ast.Return(ast.Name(stop,ast.Load()))]
    ns={}
    exec('from __future__ import annotations\n'+ast.unparse(ast.fix_missing_locations(fn)),globals(),ns)
    return ns[name]
path='ib/bazaar/simulator.py'
options=extract('ib/bazaar/lem_utils.py','select_quotes_with_debate','options')
class Query:
    text='What is the delivery charge?'
    def compare_content(self,q):return q==self
query=Query()
class Quote:
    def __init__(self,tag,price):
        self.price=price
        self.query=query
        self.answer_blocks=[Box(content_with_metadata=tag+' full',metadata=tag+' metadata',content=tag)]
        self.tag=tag
        self.relevance_scores=[.9]
    def progress_quote(self):return self
    def get_block_content_hash(self):return self.tag
class Buyer:
    credit=8
    quote_review_use_metadata_only=False
    quote_review_num_tries=1
    quote_selection_model_name=None
    quote_selection_function_name='select_quotes_with_debate'
    print=lambda *a:None
    remove_duplicate_quotes=extract(path,'remove_duplicate_quotes')
    select_quote=extract(path,'select_quote')
def rerank_quotes(qs,**kw):
    seen.append('rerank-stub')
    return [1]*len(qs)
def select_quotes_with_debate(qs,**kw):
    seen.extend(options(qs,**kw))
    return []
for label in ['FUP-X','FUP-NOINSPECT-X','BM25-HEURISTIC-X']:
    cfg=yaml.safe_load(Path('ib/templates/'+label+'/Configurations/train_config.yml').read_text())['buyer_agent_kwargs']
    if 'BM25' in label:
        assert cfg['quote_selection_function_name']=='select_quotes_with_bm25_heuristic'
        print('IB BM25 config only, selector',cfg['quote_selection_function_name'])
        continue
    agent=Buyer()
    agent.__dict__.update(cfg,reranking_model_name=None)
    seen=[]
    agent.select_quote([Quote('X',9),Quote('Y',6),Quote('Y',4)])
    print('IB',label,seen)
    assert seen[-1]==dict(answer_block='Y '+('full' if label=='FUP-X' else 'metadata'),price=50)
    assert ('rerank-stub' in seen)==(label=='FUP-X')
# Use original recursive search, fixed leaf values in place of generated dialogue.
from mt.negotiation_llm.mcts.node import MCTSNode
class Probe:
    _search=extract('mt/negotiation_llm/mcts/negotiator.py','_search')
    exploration_weight=2.5
    use_realizations=False
    def _is_terminal_cached(self,h,*args):return bool(h),'accepted' if h else None
    def _calculate_reward(self,final_terms,**kw):return final_terms['score']
    def _expand_node(self,node,*args):
        node.available_strategies=['A','B']
        node.strategy_priors={'A':.5,'B':.5}
        return 0.
    def _get_or_create_child(self,node,a,*args,**kwargs):
        child=next((c for c in node.children if c.action_id==a),None)
        if child is None:child=node.add_child(a,.5)
        return child,[dict(speaker='buyer',offer={'score':self.values[a]})],None
for values in [(.2,.6),(.6,.2)]:
    probe=Probe()
    probe.values=values
    for runs in [3,5,10]:
        root=MCTSNode()
        for _ in range(runs):probe._search(root,[],{},5)
        stats=[(c.action_id,c.visit_count,round(c.avg_reward,3)) for c in root.children]
        print('MCTS',values,runs,stats,'choice',root.get_best_action().action_id)
        assert root.visit_count==runs and sum(c.visit_count for c in root.children)==runs-1
        assert all(np.isclose(c.avg_reward,values[c.action_id]) for c in root.children)
        if runs==10:assert root.get_best_action().action_id==int(np.argmax(values))
# Fixed actions. Two platforms can access one user's data, not two data owners.
for Env in (CI,INC):
 for a in ([0,0],[1,0],[0,1],[1,1]):
    env=Env(T=1,K_max=2,d=2,user=dict(theta=[1,0],alpha=.4),
            platforms=[dict(X=[[1.,0.],[0.,1.]],cost=[.1,.1])],buyer=[dict(y=[1.,0.],beta=1.)])
    env.reset(seed=42)
    for x in ([],[1,1],[0.,0.],a,[.2]*sum(a),[1]*sum(a)):
        obs,mask,reward,done=env.step(np.array(x))
    print(Env.__name__,a,'buyer',reward['buyer'],'user',reward['user'])
    assert done and np.isclose(reward['buyer'],.5*a[0]-.2*sum(a))
print("Two-platform validation passed")
print('All component checks passed')
