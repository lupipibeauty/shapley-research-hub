"""Synthetic rights extraction. No actual contracts or legal guidance."""
from agent import *
from model import game
from collections import Counter
# Within each pair, index 0 grants no commercial use, 1 grants it.
pairs=[
 ('该对应表仅供内部试算，不得用于本期对外销售的报告。','该对应表可用于内部试算，也可用于本期对外销售的报告。'),
 ('这批编号可用于下期付费报告。本期只可核对。','这批编号可用于本期付费报告。下期需重新申请。'),
 ('若另获我方签字才可编入本期收费报告。目前尚未签字。','若另获我方签字才可编入本期收费报告。我方已签字。'),
 ('同意用于本期免费简报，收费版除外。','同意用于本期简报，包括收费版。'),
 ('只允许用于本期报告的内部测试。','允许直接用于制作本期出售的统计表。'),
 ('本期仅供核验。对外有偿使用的许可从下月开始，本期不在许可范围内。','本期已获对外有偿使用许可，内部核验也可进行。')]
def prompt(j,t):
    q=('根据授权条款，平台现在能否把这些对应关系用于制作本期对外销售的报告？只回答是或否。' if not j else
       '本期商业报告制作权限已生效吗？只回答是或否。')
    return '<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\n'+q+'\n条款：'+t+'<|im_end|>\n<|im_start|>assistant\n'
def rule(t):
    return not any(s in t for s in ('不得','仅供','只可','尚未','除外','只允许','不在许可'))
def main():
    real=len(sys.argv)>1
    if real:
        import llama_cpp as lc
        with open(sys.argv[1],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()=='74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db'
        assert lc.__version__=='0.3.8'
        llm=lc.Llama(model_path=sys.argv[1],n_ctx=512,n_threads=4,n_threads_batch=4,seed=42,verbose=False)
        grammar=lc.LlamaGrammar.from_string('root ::= "是" | "否"',verbose=False)
        data={}
    else:data=json.load(open('labels.json'))
    for mode in ('simple','always','never',0,1):
        pred={}
        for i,pair in enumerate(pairs):
            for b,t in enumerate(pair):
                if mode=='simple':v=rule(t)
                elif mode in ('always','never'):v=mode=='always'
                else:
                    s=prompt(mode,t); h=sha(s.encode())[:20]
                    if real:
                        llm.reset()
                        data[h]=llm(s,temperature=0,seed=42,grammar=grammar,max_tokens=1)['choices'][0]['text']
                    assert data[h] in ('是','否')
                    v=data[h]=='是'
                pred[i,b]=int(v)
        stats=Counter()
        for group in [0,3]:
            for m in range(8):
                hat=sum(pred[group+j,(m>>j)&1]<<j for j in range(3))
                stats['masks']+=int(m==hat)
                d=game(m,demo,'flat')['C',1]
                dh=game(hat,demo,'flat')['C',1]
                stats['actions']+=int(d*dh>0)
                stats['wrong refusal']+=int(d>0>dh)
                stats['wrong grant']+=int(d<0<dh)
        print(mode,''.join(map(str,pred.values())),sum(v==b for (i,b),v in pred.items()),dict(stats),flush=True)
    if real:
        with open('labels.json','w') as f:json.dump(data,f,indent=1);f.write('\n')
if __name__=='__main__':main()
