// Node.js deterministic quadrature; node run.js > results.json
function run(){
 const v=[.25,4],prior=[.5,.5], normal=(x,s)=>Math.exp(-x*x/(2*s))/Math.sqrt(2*Math.PI*s);
 const specs=[{name:"none",s:[Infinity,Infinity]},{name:"independent_matched_variance",s:[2.125,2.125]},{name:"independent_s1",s:[1,1]},...[.25,.5,1,2,4].map(k=>({name:"shared_k"+k,s:v.map(t=>k*t)}))];
 function monopoly(items){
  const sorted=items.filter(a=>a.w>0&&a.mass>0).sort((a,b)=>b.w-a.w);let sum=0,best={p:0,rev:0,demand:0};
  for(let i=0;i<sorted.length;i++){sum+=sorted[i].mass; if(i+1===sorted.length||Math.abs(sorted[i+1].w-sorted[i].w)>1e-12){let r=sorted[i].w*sum;if(r>best.rev+1e-12)best={p:sorted[i].w,rev:r,demand:sum};}}
  return best;
 }
 function one(spec,N){
  const a=spec.s.map(s=>Number.isFinite(s)?1/(1+s):0), r=a.map(z=>1-z);
  const full=r.map((z,i)=>z*v[i]/(z+v[i])), wp=r.map((z,i)=>z-full[i]), wm=v.map(z=>1/(1+z));
  let mass=0,direct=0,remainP=0,remainM=0,baseP=0,baseM=0,states=[];
  const L=spec.name==="none"?0:10*Math.sqrt(1+Math.max(...spec.s)),dx=2*L/N;
  for(let j=0;j<(L===0?1:N);j++){
   const x=L===0?0:-L+(j+.5)*dx;
   const m=v.map((t,i)=>L===0?.5:.5*normal(x,1+spec.s[i])*dx),w=m[0]+m[1];if(w===0)continue;
   const q=m[0]/w,delta=x*x*q*(1-q)*(a[0]-a[1])**2;
   const p=q*wp[0]+(1-q)*wp[1],mm=q*wm[0]+(1-q)*wm[1];
   mass+=w;direct+=w*delta;remainP+=w*p;remainM+=w*mm;baseP+=w*(p+delta);baseM+=w*mm;
   states.push({mass:w,plus:p+delta,minus:mm});
  }
  const rows=[];
  for(let j=0;j<=20;j++){
   const b=j/20;
   const baseline=monopoly(states.flatMap(x=>[{w:x.plus,mass:x.mass*b/mass},{w:x.minus,mass:x.mass*(1-b)/mass}]));
   const fixed=monopoly(v.flatMap((_,i)=>[{w:wp[i],mass:.5*b},{w:wm[i],mass:.5*(1-b)}]));
   const conditional=v.map((_,i)=>monopoly([{w:wp[i],mass:b},{w:wm[i],mass:1-b}]));
   const rev=conditional.reduce((s,z)=>s+z.rev/2,0);
   rows.push({b,baseline,fixed,conditional,conditionalRev:rev,difference:rev-baseline.rev});
  }
  return {name:spec.name,s:spec.s,qualityKnown:{plus:wp,minus:wm},mass,direct:direct/mass,remaining:{plus:remainP/mass,minus:remainM/mass},base:{plus:baseP/mass,minus:baseM/mass},rows};
 }
 let fine=specs.map(x=>one(x,16000)),coarse=specs.map(x=>one(x,8000));
 let checks={massError:Math.max(...fine.map(x=>Math.abs(x.mass-1))),valueDiff:Math.max(...fine.map((x,i)=>Math.abs(x.direct-coarse[i].direct))),revDiff:Math.max(...fine.flatMap((x,i)=>x.rows.map((z,j)=>Math.abs(z.baseline.rev-coarse[i].rows[j].baseline.rev))))};
 if(checks.massError>1e-10||checks.valueDiff>1e-8)throw Error(JSON.stringify(checks));
 return {params:{v,prior,taskProbability:"b=Pr(plus)",conditionalPrice:"public verifiable v; x and task private",commonPrior:true},checks,fine,coarse};
}
console.log(JSON.stringify(run(),null,2));
