// Deterministic quadrature; node run.js > results.json
function run(){
 const vs=[.25,4],alphas=vs.map(v=>1/(1+v)),n=4;
 const normal=(z,varr)=>Math.exp(-z*z/(2*varr))/Math.sqrt(2*Math.PI*varr);
 function gamma(a){if(a===.5)return Math.sqrt(Math.PI);if(a===1)return 1;return (a-1)*gamma(a-1);}
 function chiLogDensity(logt,df,v){const a=df/2,scale=2*n*v;return Math.exp(a*(logt-Math.log(scale))-Math.exp(logt)/scale-Math.log(gamma(a)));}
 const scenarios=[
  {name:"none",z:false,df:0,g:0},
  {name:"quality_exact",z:false,df:0,exact:true,g:0},
  {name:"quality_RSS",z:false,df:6,g:0},
  {name:"national_preview",z:true,noise:1,df:0,g:1},
  {name:"national_plus_RSS",z:true,noise:1,df:6,g:1},
  {name:"national_plus_exact",z:true,noise:1,df:0,exact:true,g:1},
  {name:"region_preview",z:true,noise:1,df:0,g:.5},
  {name:"region_plus_RSS",z:true,noise:1,df:6,g:.5},
  {name:"region_plus_exact",z:true,noise:1,df:0,exact:true,g:.5},
  {name:"two_raw_A",z:true,noise:2,df:1,g:.5}
 ];
 function calc(s,N){
  let mass=0,free=[0,0],rem=[0,0],sumFull=0, maxV=[0,0],h=[new Float64Array(1502),new Float64Array(1502)];
  let zz=s.z?Array.from({length:N},(_,j)=>{let L=10*Math.sqrt(1+s.noise*vs[1]),step=2*L/N,z=-L+(j+.5)*step;return {z,w:vs.map(v=>normal(z,1+s.noise*v)*step)}}):[{z:0,w:[1,1]}];
  let tt=s.exact?[{w:[1,0]},{w:[0,1]}]:s.df?Array.from({length:N},(_,j)=>{const a=-36,b=Math.log(2*n*vs[1]*100),step=(b-a)/N,t=a+(j+.5)*step;return {w:vs.map(v=>chiLogDensity(t,s.df,v)*step)}}):[{w:[1,1]}];
  const beta=vs.map(v=>s.z?1/(1+s.noise*v):0);
  for(const z of zz)for(const t of tt){
   const w0=.5*z.w[0]*t.w[0],w1=.5*z.w[1]*t.w[1],w=w0+w1;if(w<1e-30)continue;
   const q=w0/w,eb=q*beta[0]+(1-q)*beta[1],vb=q*(1-q)*(beta[0]-beta[1])**2,ea=q*alphas[0]+(1-q)*alphas[1];
   mass+=w;sumFull+=w*(1-ea);
   for(let j=0;j<2;j++){
    const g=s.z?(s.name.startsWith("national")?(j===0?1:0):s.g):0;
    const risk=1-g*eb+g*z.z*z.z*vb, V=Math.max(0,risk-(1-ea));
    free[j]+=w*(1-risk);rem[j]+=w*V;maxV[j]=Math.max(maxV[j],V);
    let bin=Math.min(1501,Math.floor((V+1e-10)*1000));h[j][bin]+=w;
   }
  }
  return {name:s.name,mass,fullRisk:sumFull/mass,tasks:[0,1].map(j=>{
   let surv=0,best={p:0,revenue:0},fixed={};
   for(let b=1501;b>=0;b--){surv+=h[j][b]/mass;if(b<=1500){let p=b/1000,r=p*surv;if(r>best.revenue+1e-10)best={p,revenue:r};if([300,500,600,700,800].includes(b))fixed[p]={purchase:surv,revenue:r};}}
   return {task:j===0?"plus":"minus",freeValue:free[j]/mass,remaining:rem[j]/mass,identityError:free[j]/mass+rem[j]/mass-.5,maxV:maxV[j],bestFixedGrid:best,fixed};
  })};
 }
 const coarse=scenarios.map(s=>calc(s,400)),fine=scenarios.map(s=>calc(s,800));
 const checks={maxMassError:Math.max(...fine.map(x=>Math.abs(x.mass-1))),maxIdentityError:Math.max(...fine.flatMap(x=>x.tasks.map(t=>Math.abs(t.identityError)))),maxValueGridDifference:Math.max(...fine.flatMap((x,i)=>x.tasks.map((t,j)=>Math.abs(t.remaining-coarse[i].tasks[j].remaining))))};
 if(checks.maxIdentityError>1e-6||checks.maxMassError>1e-6||checks.maxValueGridDifference>1e-6)throw Error(JSON.stringify(checks));
 const z=2,pr=normal(z,1.25)/(normal(z,1.25)+normal(z,5));
 return {parameters:{n,vs,prior:[.5,.5],priorCov:"I2",finalProduct:"Y and certified true v",priceGrid:[0,1.5,.001]},checks,example:{z,highProbability:pr,meanUnknown:z*(.2+.6*pr),meanHigh:1.6,meanLow:.4,conditionalQualityValue:pr*(1-pr)*1.44},fine,coarse};
}
console.log(JSON.stringify(run(),null,2));
