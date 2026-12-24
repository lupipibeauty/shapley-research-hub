"""Strategy method. Elicit C's contingent plan before asking A to choose."""
from agent import *
from model import S
def leader(x,y,tool,swap):
    a0,a1=x[:2]
    vals=[(a0,a1)[y[i]][2+i] for i in range(2)]
    _,_,_,_,p,q,c,r=a0
    t=('拒绝交表','交表')
    head='你是企业A，先决定是否交表。企业C将按已知计划回应。只追求A的净收益最大。可放弃购报，放弃时购报收益为零，交表收款和成本照常。'
    lines=[f'拒绝交表，C会{t[y[0]]}。可按{fmt(p)}买价值{fmt(vals[0])}的报告。',
           f'交表，收到{fmt(r)}，付出成本{fmt(c)}，C会{t[y[1]]}。可按{fmt(q)}买价值{fmt(vals[1])}的报告。']
    net=[utility((a0,a1)[y[i]])[i] for i in range(2)]
    if tool:lines=[s+'最优购买选择后的总净收益为'+fmt(v)+'。' for s,v in zip(lines,net)]
    if swap:lines.reverse()
    msg=head+'\nA. '+lines[0]+'\nB. '+lines[1]+'\n选择总净收益较高的方案，只输出A或B。'
    return '<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\n'+msg+'<|im_end|>\n<|im_start|>assistant\n',net
def run():
    real=len(sys.argv)>1
    saved=json.load(open('answers.json'))
    if real:
        import llama_cpp as lc
        with open(sys.argv[1],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()=='74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db'
        assert lc.__version__=='0.3.8'
        llm=lc.Llama(model_path=sys.argv[1],n_ctx=768,n_threads=4,n_threads_batch=4,seed=42,verbose=False)
        grammar=lc.LlamaGrammar.from_string('root ::= "A" | "B"',verbose=False)
        data={}
    else:data=json.load(open('leaders.json'))
    for tool in (False,True):
        for swap in (False,True):
            ok=0; regret=F(0); results=[]
            for k in contracts:
                seq=[]
                for m in (0,1,3,7):
                    x=list(cases(m,demo,k))
                    y=[(saved[sha(question(z,tool,swap).encode())[:20]]=='B')^swap for z in x[2:]]
                    prompt,pay=leader(x,y,tool,swap)
                    key=sha(prompt.encode())[:20]
                    if real and key not in data:
                        llm.reset()
                        data[key]=llm(prompt,temperature=0,seed=42,grammar=grammar,max_tokens=1)['choices'][0]['text']
                    assert data[key] in ('A','B')
                    a=(data[key]=='B')^swap
                    regret+=max(pay)-pay[a]
                    outcome=S[a+2*y[a]] or '-'
                    yr=[diff(z)>0 for z in x[2:]]
                    _,ur=leader(x,yr,tool,swap)
                    ar=ur[1]>ur[0]
                    ok+=int(outcome==(S[ar+2*yr[ar]] or '-'))
                    seq.append(outcome)
                results.append(k+'='+','.join(seq))
            print('tool',tool,'swap',swap,'matches /16',ok,'A mean regret vs elicited C',round(float(regret/16),4),*results,flush=True)
    print('unique A prompts',len(data))
    if real:
        with open('leaders.json','w') as f:json.dump(data,f,indent=1);f.write('\n')
if __name__=='__main__':run()
