// Node.js; deterministic enumeration; run: node run.js > results.json
function run() {
  const eps=1e-9, states=[[0,0],[0,1],[1,0],[1,1]], policies=["N","Q","R"], masks=[0,1,2,3], v=(t,g)=>t===g?1:4;
  const probs=q=>[(1-q)/2,q/2,q/2,(1-q)/2];
  function info(a,b,h){const den=a*b-h*h;return Math.abs(den)<eps?1/a:(a+b-2*h)/den;}
  function risk(t,pol,mask,h,dim=2) {
    let loss=0;
    for(let g=0;g<dim;g++){
      const included=[0,1].filter(i=>((mask>>i)&1)||(pol[i]==="R"&&t[i]===g));
      let I=0.25;
      if(included.length===1)I+=1/v(t[included[0]],g);
      if(included.length===2)I+=info(v(t[0],g),v(t[1],g),h);
      loss+=1/I;
    }
    return loss;
  }
  function groups(pol,h,q){
    const ps=probs(q), map=new Map();
    states.forEach((t,k)=>{
      const key=t.map((x,i)=>pol[i]==="N"?"?":String(x)).join("");
      if(!ps[k])return;
      if(!map.has(key))map.set(key,{key,prob:0,sum:[0,0,0,0]});
      const a=map.get(key);a.prob+=ps[k];
      masks.forEach(m=>a.sum[m]+=ps[k]*risk(t,pol,m,h));
    });
    return [...map.values()].map(a=>({key:a.key,prob:a.prob,r:a.sum.map(x=>x/a.prob)}));
  }
  function buy(gs,p1,p2){
    let u=0,r=0,d1=0,d2=0,none=0,both=0,groupsDetail=[];
    const prices=[0,p1,p2,p1+p2];
    for(const a of gs){
      const L=a.r.map((x,m)=>x+prices[m]), min=Math.min(...L), opts=masks.filter(m=>Math.abs(L[m]-min)<eps);
      const w=a.prob/opts.length;
      for(const m of opts){u+=w*L[m];r+=w*a.r[m];d1+=w*(m&1);d2+=w*((m>>1)&1);none+=w*(m===0);both+=w*(m===3)}
      groupsDetail.push({key:a.key,prob:a.prob,risk:a.r,choice:opts,loss:min});
    }
    return {loss:u,risk:r,d1,d2,none,both,spend:p1*d1+p2*d2,groups:groupsDetail};
  }
  const b0={continuous:{n1:5,n2:0,loss:.4},finite:{none:4,only1:.8+1.2,only2:2+1.2,both:2/3+2.4}};
  const b1=states.map(t=>({types:t,risk:masks.map(m=>risk(t,["N","N"],m,0)),choice:buy([{key:"known",prob:1,r:masks.map(m=>risk(t,["N","N"],m,0))}],1.2,1.2).groups[0].choice}));
  const b2=[0,.1,.2,.3,.4,.5,.6,.7,.8,.9,1].map(q=>{let a=buy(groups(["N","N"],0,q),1.2,1.2),b=buy(groups(["Q","Q"],0,q),1.2,1.2);return {q,unknown:a.loss,known:b.loss,infoValue:a.loss-b.loss,unknownBoth:a.both,knownBoth:b.both}});
  const b3=[0,.25,.5,.75,1].map(h=>{const a=risk([0,1],["N","N"],3,h),b=risk([0,0],["N","N"],3,h);const u=buy(groups(["N","N"],h,.5),1.2,1.2),k=buy(groups(["Q","Q"],h,.5),1.2,1.2);return {h,opposite:a,same:b,unknownLoss:u.loss,knownLoss:k.loss,unknownBoth:u.both,knownBoth:k.both,qThreshold:(b+2.4-4)/(b-a)}});
  const b4=[];
  for(const h of [0,.5,1])for(const a of policies)for(const b of policies){const x=buy(groups([a,b],h,.5),1.2,1.2);b4.push({h,policy:a+b,...x});}
  function game(h,q,step,c,cQ,cR,allowed=policies){
    const n=Math.round(5.2/step), A=allowed.flatMap(pol=>Array.from({length:n+1},(_,i)=>({pol,p:+(i*step).toFixed(6)}))), N=A.length;
    const gs={};for(const a of allowed)for(const b of allowed)gs[a+b]=groups([a,b],h,q);
    const costs={N:0,Q:cQ,R:cR}, U1=new Float64Array(N*N),U2=new Float64Array(N*N);
    const max1=Array(N).fill(-Infinity),max2=Array(N).fill(-Infinity);
    for(let i=0;i<N;i++)for(let j=0;j<N;j++){
      const a=A[i],b=A[j],g=gs[a.pol+b.pol];let d1=0,d2=0;
      for(const x of g){
        const L=[x.r[0],x.r[1]+a.p,x.r[2]+b.p,x.r[3]+a.p+b.p], m=Math.min(...L);let count=0,s1=0,s2=0;
        for(let k=0;k<4;k++)if(Math.abs(L[k]-m)<eps){count++;s1+=k&1;s2+=(k>>1)&1;}
        d1+=x.prob*s1/count;d2+=x.prob*s2/count;
      }
      const u=(a.p-c)*d1-costs[a.pol],v2=(b.p-c)*d2-costs[b.pol]; U1[i*N+j]=u;U2[i*N+j]=v2;
      max1[j]=Math.max(max1[j],u);max2[i]=Math.max(max2[i],v2);
    }
    const eq=[];let minRegret=Infinity;
    for(let i=0;i<N;i++)for(let j=0;j<N;j++){
      const r1=max1[j]-U1[i*N+j],r2=max2[i]-U2[i*N+j];minRegret=Math.min(minRegret,Math.max(r1,r2));
      if(r1<eps&&r2<eps){const a=A[i],b=A[j],x=buy(gs[a.pol+b.pol],a.p,b.p);eq.push({a:a.pol,p1:a.p,b:b.pol,p2:b.p,u1:U1[i*N+j],u2:U2[i*N+j],loss:x.loss,risk:x.risk,spend:x.spend,d1:x.d1,d2:x.d2,both:x.both,none:x.none,maxRegret:Math.max(r1,r2)});}
    }
    return {h,q,step,c,cQ,cR,allowed,strategies:N,profiles:N*N,minRegret,equilibria:eq};
  }
  const b5=[];
  for(const h of [0,.5,1])for(const [cQ,cR] of [[0,0],[.05,.1],[.2,.4]])b5.push(game(h,.5,.1,.2,cQ,cR));
  for(const h of [0,.5,1])b5.push(game(h,.5,.05,.2,.05,.1));
  b5.push(game(.5,.5,.1,.2,0,0,["N"]));
  b5.push(game(.5,.5,.1,.2,.05,.1,["N","Q"]));
  for(const q of [.2,.8])b5.push(game(.5,q,.1,.2,.05,.1));
  const b5summary=b5.map(({equilibria,...x})=>({...x,count:equilibria.length,examples:equilibria.slice(0,8)}));
  if(Math.abs(b1[1].risk[3]-4/3)>eps||Math.abs(b1[0].risk[3]-16/9)>eps||b5.some(x=>x.equilibria.some(e=>e.maxRegret>eps)))throw Error("validation");
  return {b0,b1,b2,b3,b4,b5,b5summary};
}
console.log(JSON.stringify(run(),null,2));
