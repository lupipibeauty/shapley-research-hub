// Node.js; node partial.js > partial_results.json
function run(){
 const vs=[.25,4], normal=(x,s)=>Math.exp(-x*x/(2*s))/Math.sqrt(2*Math.PI*s);
 function rev(items){items.sort((a,b)=>b.w-a.w);let sum=0,best={p:0,r:0,d:0};for(let i=0;i<items.length;i++){sum+=items[i].m;if(i+1===items.length||Math.abs(items[i].w-items[i+1].w)>1e-12){let r=items[i].w*sum;if(r>best.r+1e-12)best={p:items[i].w,r,d:sum}}}return best;}
 function calc(k,b,t,N){
 const s=vs.map(v=>k*v),a=s.map(v=>1/(1+v)),r=a.map(z=>1-z),wp=r.map((z,i)=>z*z/(z+vs[i])),wm=vs.map(v=>1/(1+v)),L=10*Math.sqrt(1+s[1]),dx=2*L/N;
 let groups=[[],[]], directRisk=0,mass=0,rem=0;
 for(let j=0;j<N;j++){
  let x=-L+(j+.5)*dx,base=vs.map((v,i)=>.5*normal(x,1+s[i])*dx),mb=base[0]+base[1],q0=base[0]/mb;
  for(let h=0;h<2;h++){
   let w0=base[0]*(h===0?t:1-t),w1=base[1]*(h===1?t:1-t),m=w0+w1;if(m===0)continue;
   let q=w0/m,delta=x*x*q*(1-q)*(a[0]-a[1])**2;
   let plus=q*wp[0]+(1-q)*wp[1]+delta,minus=q*wm[0]+(1-q)*wm[1];
   let d=b*x*x*(q-q0)**2*(a[0]-a[1])**2;
   directRisk+=m*d;rem+=m*(b*plus+(1-b)*minus);mass+=m;
   if(b>0)groups[h].push({w:plus,m:b*m});
   if(b<1)groups[h].push({w:minus,m:(1-b)*m});
  }
 }
 let fixed=rev(groups.flat()), conditional=groups.map(g=>rev(g));
 return {k,b,t,mass,direct:directRisk/mass,remaining:rem/mass,fixed:{...fixed,r:fixed.r/mass,d:fixed.d/mass},conditional,conditionalRev:conditional.reduce((z,x)=>z+x.r,0)/mass};
 }
 const kValues=[.25,.5,1,2,4], bValues=[0,.25,.5,.75,1], tValues=Array.from({length:11},(_,i)=>.5+i*.05);
 const data=[];for(const k of kValues)for(const b of bValues)for(const t of tValues)data.push(calc(k,b,t,6000));
 const summary=[];for(const k of kValues)for(const b of bValues){const g=data.filter(z=>z.k===k&&z.b===b),a=g[0],e=g.at(-1),best=g.reduce((x,y)=>x.conditionalRev>y.conditionalRev?x:y),bestFixed=g.reduce((x,y)=>x.fixed.r>y.fixed.r?x:y);summary.push({k,b,no:a.conditionalRev,exact:e.conditionalRev,bestT:best.t,best:best.conditionalRev,bestFixedT:bestFixed.t,bestFixed:bestFixed.fixed.r,directAtBest:best.direct,exactDirect:e.direct});}
 const refine=[];for(const s of summary.filter(z=>z.bestT>.5&&z.bestT<1)){let g=[.5,s.bestT,1].map(t=>calc(s.k,s.b,t,24000));refine.push({k:s.k,b:s.b,rows:g});}
 return {data,summary,refine};
}
console.log(JSON.stringify(run(),null,2));
