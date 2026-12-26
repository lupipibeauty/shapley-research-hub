"""Offline single-round harness. Original files under upstream/ are unmodified."""
import sys, types, ast, json
from pathlib import Path
from typing import List
from nltk import word_tokenize as tokenize
from scipy.stats import rankdata
from rank_bm25 import BM25Okapi
root=Path(__file__).resolve().parent/'upstream'
sys.path.insert(0,str(root))
def word_tokenize(x):
    return tokenize(x,preserve_line=True)
def module(name,**items):
    m=types.ModuleType(name)
    vars(m).update(items)
    sys.modules[name]=m
    return m
def unavailable(*args,**kwargs):
    raise RuntimeError('Disabled in offline baseline')
class SingleRound:
    def __init__(self,**kw): self.max_query_depth=0
    def add_query(self,q): self.query=q
module('bazaar.qa_engine',QueryManager=SingleRound)
module('bazaar.py_utils',ensure_number=lambda x,**kw:x)
# Load exactly one original function without importing obsolete Guidance and torch.
source=(root/'bazaar/lem_utils.py').read_text(encoding='utf8')
node=ast.parse('def select_quotes_with_bm25_heuristic('+source.split('def select_quotes_with_bm25_heuristic(',1)[1].split('\n@',1)[0]).body[0]
exec(compile(ast.Module(body=[node],type_ignores=[]),'upstream/bazaar/lem_utils.py','exec'))
def offline(): return 'offline'
module('bazaar.lem_utils',default_llm_name=offline,default_embedding_name=offline,
       default_reranker_name=offline,select_quotes_with_debate=unavailable,
       rerank_quotes=unavailable,select_quotes_with_bm25_heuristic=select_quotes_with_bm25_heuristic)
import bazaar.database as db
db.word_tokenize=word_tokenize
from bazaar.schema import Block,Author,BuyerPrincipal,Query,BulletinBoard
import bazaar.simulator as sim

def trade(mode='original',budget=10,seed=42,selector=None,same_document=True):
    sim.BazaarAgentContext.bind_printer(lambda *args:None)
    offers=[('A','Regional freight rates','Annual breakdown of vehicle maintenance expenses.',6),
            ('B','Transport survey','Jiangxi freight rate averaged 85 per shipment.',9),
            ('C','Price index','Monthly warehouse rent increased slightly.',7),
            ('D','Survey copy','Jiangxi freight rate averaged 85 per shipment.',10)]
    vendors=[]
    for name,title,body,price in offers:
        doc=name
        if name=='D' and same_document: doc,title='B','Transport survey'
        block=Block(doc,title,'Results','2025',0,10,body)
        vendors.append(Author(name,name,'',public_blocks={block.block_id:block},
                              block_prices={block.block_id:price}))
    buyer=BuyerPrincipal('buyer',Query('Jiangxi freight rate',budget,0,urgency=6))
    views=[]
    def choose(quotes,budget,use_block_metadata_only,**kwargs):
        opts=[]
        for q in quotes:
            block=q.answer_blocks[0]
            opts.append(dict(id=block.document_id,price=q.price,
                 visible=block.metadata if use_block_metadata_only else block.content))
        views.append(opts)
        if selector:
            choice=selector(buyer.query.text,budget,opts)
            if choice is not None and choice not in [o['id'] for o in opts]:
                raise ValueError('Unknown offer')
            return [q for q,o in zip(quotes,opts) if o['id']==choice and o['price']<=budget]
        words=set(buyer.query.text.lower().split())
        score=lambda o:(len(words.intersection(o['visible'].lower().split())), -o['price'])
        best=max(opts,key=score)
        return [quotes[opts.index(best)]] if score(best)[0] else []
    sim.select_quotes_with_debate=choose
    market=sim.BazaarSimulator(BulletinBoard(),[buyer],vendors,seed=seed,
        buyer_agent_kwargs=dict(quote_review_top_k=3,num_quote_gathering_steps=2,
            max_query_depth=0,disable_answer_synthesis=True,
            quote_review_use_metadata_only=mode=='metadata',
            quote_selection_function_name='select_quotes_with_bm25_heuristic' if mode=='original' else 'select_quotes_with_debate'),
        vendor_agent_kwargs=dict(retriever_config=dict(filter_with_mips=False,use_query_keywords=False)))
    for _ in range(9):
        market.step()
        if market.all_buyer_agents_terminated: break
    agent=market.buyer_agents[0]
    assert buyer.answer is not None and not agent._exception_str
    received={v.principal.name:v.credit for v in market.vendor_agents}
    assert agent.credit>=0 and agent.credit+sum(received.values())==budget
    return dict(mode=mode,budget=budget,views=views,received=received,balance=agent.credit,
        bought=[q.issued_by.principal.name for q in agent._accepted_quotes],
        rejected=[q.issued_by.principal.name for q in agent._rejected_quotes],
        answer=buyer.answer.text)
if __name__=='__main__':
    print(json.dumps([trade(m) for m in ('original','metadata','inspect')],indent=2))
