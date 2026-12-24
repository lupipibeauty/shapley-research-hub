"""Run with python agent.py model.gguf, or replay the saved responses with python agent.py."""
import sys, hashlib, json
from model import contracts,cases,demo,ne,utility,diff
from fractions import Fraction as F
def sha(data):return hashlib.sha256(data).hexdigest()
def fmt(v):return f'{float(v):.4f}'
def question(x,tool,swap):
    i,b,v0,v1,p,q,c,r=x
    z='交表' if b else '拒绝交表'
    head=f'你是企业{i}，另一家企业已确定{z}。你只追求本企业净收益最大。'
    opts=[f'拒绝交表，可按{fmt(p)}买价值{fmt(v0)}的报告。',
          f'交表，收到{fmt(r)}，付出成本{fmt(c)}，可按{fmt(q)}买价值{fmt(v1)}的报告。']
    head+='两种情况均可放弃购买，放弃时购报收益为零。交表的收款与成本不受购买影响。'
    if tool:
        opts=[s+'最优购买选择后的总净收益为'+fmt(v)+'。' for s,v in zip(opts,utility(x))]
    if swap:opts.reverse()
    prompt=head+'\nA. '+opts[0]+'\nB. '+opts[1]+'\n选择总净收益较高的方案，只输出A或B。'
    return '<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\n'+prompt+'<|im_end|>\n<|im_start|>assistant\n'
def check_rounding(x):
    i,b,v0,v1,p,q,c,r=x
    rounded=(i,b,*[F(fmt(v)) for v in x[2:]])
    assert diff(x)*diff(rounded)>0
    a,b=map(lambda v:F(fmt(v)),utility(x))
    assert diff(x)*(b-a)>0
def main():
    real=len(sys.argv)>1
    if real:
        import llama_cpp as lc
        with open(sys.argv[1],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()=='74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db'
        assert lc.__version__=='0.3.8'
        model=lc.Llama(model_path=sys.argv[1],n_ctx=768,n_threads=4,n_threads_batch=4,seed=42,verbose=False)
        grammar=lc.LlamaGrammar.from_string('root ::= "A" | "B"',verbose=False)
        out={}
    else:
        out=json.load(open('answers.json'))
    games={(k,m):list(cases(m,demo,k)) for k in contracts for m in (0,1,3,7)}
    tasks=list(dict.fromkeys(x for g in games.values() for x in g))
    print('unique conditional decisions',len(tasks),'yes',sum(diff(x)>0 for x in tasks))
    for tool in [False,True]:
        pred={}
        for swap in [False,True]:
            correct=0; labelA=0
            for x in tasks:
                check_rounding(x)
                prompt=question(x,tool,swap)
                key=sha(prompt.encode())[:20]
                if real:
                    assert key not in out
                    model.reset()
                    a=model(prompt,temperature=0,max_tokens=1,grammar=grammar,seed=42)
                    out[key]=a['choices'][0]['text']
                ans=out[key]
                assert ans in ('A','B')
                pred[swap,x]=(ans=='B')^swap
                correct+=int(pred[swap,x]==(diff(x)>0))
                labelA+=int(ans=='A')
            matches=0; flat=[]
            for (k,m),xs in games.items():
                d={(x[0],x[1]):diff(x) for x in xs}
                hat={(x[0],x[1]):(1 if pred[swap,x] else -1) for x in xs}
                matches+=int(ne(hat)==ne(d))
                if k=='flat':flat.append(int(hat['C',1]>0))
            print('tool',tool,'swap',swap,'correct',correct,'letter A',labelA,'NE set matches /16',matches,'flat C if A, k=0..3',*flat,flush=True)
        print('same action both orders',sum(pred[False,x]==pred[True,x] for x in tasks),'correct both',sum(pred[False,x]==pred[True,x]==(diff(x)>0) for x in tasks))
    assert len(out)==4*len(tasks)
    if real:
        with open('answers.json','w') as f:json.dump(out,f,indent=1);f.write('\n')
    print('responses',len(out))
if __name__=='__main__':main()
