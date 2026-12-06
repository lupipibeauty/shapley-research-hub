// Node.js; node run.js > results.json
function run(){
 const v=[.25,4],n=4,alpha=v.map(x=>1/(1+x)),gamma3=Math.sqrt(Math.PI)/2;
 function densityLog(l,i){let a=1.5,scale=2*n*v[i];return Math.exp(a*(l-Math.log(scale))-Math.exp(l)/scale-Math.log(gamma3));}
 const ent=q=>q>0&&q<1?-q*Math.log2(q)-(1-q)*Math.log2(1-q):0;
 function g(q,N=1000){let val=0,dt=500/N;for(let i=0;i<N;i++){let t=(i+.5)*dt, a=q*Math.exp(-t/2.5)/2.5,b=(1-q)*Math.exp(-t/10)/10,m=a+b;if(m>0)val+=t/2*(a*.8+b*.2)**2/m*dt;}return val;}
 // finer quadrature near origin, interpolated g(q)
 function grid(N,M){
 const gs=Array.from({length:2001},(_,i)=>g(i/2000,M));
 const G=q=>{let x=Math.max(0,Math.min(2000,q*2000)),j=Math.floor(x);return j===2000?gs[2000]:gs[j]+(x-j)*(gs[j+1]-gs[j]);};
 const lo=-25,hi=8,dl=(hi-lo)/N;
 const a=Array.from({length:N},(_,j)=>{let l=lo+(j+.5)*dl;return {t:Math.exp(l),m:v.map((_,i)=>densityLog(l,i)*dl)}});
 const modes=["fixed","minimum","maximum","pooled","none"], groups=Object.fromEntries(modes.map(k=>[k,new Map()]));
 let total=0,base=0,perfect=0;
 function add(mode,k,m0,m1,w,t){let mp=groups[mode],z=mp.get(k);if(!z){z={m0:0,m1:0,w:0,t};mp.set(k,z);}z.m0+=m0;z.m1+=m1;z.w+=w;}
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){
 const x=a[i],y=a[j],m0=.5*x.m[0]*y.m[0],m1=.5*x.m[1]*y.m[1],m=m0+m1;if(m<1e-40)continue;
 let q=m0/m,w=G(q),s=x.t+y.t;
 total+=m;base+=m*w;perfect+=m*(.2+.6*q);
 add("none",0,m0,m1,m*w,0);add("fixed",i,m0,m1,m*w,x.t);
 add("minimum",Math.min(i,j),m0,m1,m*w,Math.min(x.t,y.t));
 add("maximum",Math.max(i,j),m0,m1,m*w,Math.max(x.t,y.t));
 // pooled uses posterior exactly based on sum; bin log sum, use finer bins
 add("pooled",Math.floor(Math.log(s)/dl*4),m0,m1,m*w,s);
 }
 const rows={};
 for(const mode of modes){
 let arr=[...groups[mode].values()].map(z=>{let m=z.m0+z.m1,q=z.m0/m, naive=mode==="minimum"||mode==="maximum"?1/(1+Math.exp(-3*Math.log(4)+z.t*(1/2-1/32))):q; // 16^(3/2)=64
 return {...z,m:m/total,q,w:z.w/m,naive};});
 const revenue=(field)=>{const r=arr.slice().sort((a,b)=>b[field]-a[field]);let mass=0,best={p:0,r:0,d:0};for(let i=0;i<r.length;i++){mass+=r[i].m;if(i===r.length-1||Math.abs(r[i+1][field]-r[i][field])>1e-12){let p=r[i][field];if(p*mass>best.r)best={p,r:p*mass,d:mass};}}return best;};
 let out={mass:arr.reduce((s,z)=>s+z.m,0),meanQ:arr.reduce((s,z)=>s+z.m*z.q,0),qualityAccuracy:arr.reduce((s,z)=>s+z.m*Math.max(z.q,1-z.q),0),mutualInformation:1-arr.reduce((s,z)=>s+z.m*ent(z.q),0),meanW:arr.reduce((s,z)=>s+z.m*z.w,0),meanNaiveQ:arr.reduce((s,z)=>s+z.m*z.naive,0),falsePositive:arr.reduce((s,z)=>s+z.m1/total*(z.q>=.5?1:0),0)/.5,naiveFalsePositive:arr.reduce((s,z)=>s+z.m1/total*(z.naive>=.5?1:0),0)/.5,highTruePositive:arr.reduce((s,z)=>s+z.m0/total*(z.q>=.5?1:0),0)/.5,naiveHighTruePositive:arr.reduce((s,z)=>s+z.m0/total*(z.naive>=.5?1:0),0)/.5,bestFixed:revenue("w")};
 rows[mode]=out;
 }
 return {N,M,mass:total,fullValue:base/total,fullWithPerfect:perfect/total,fullYOnly:G(.5),rows};
 }
 const fine=grid(500,5000),coarse=grid(250,2500);
 // analytic selection likelihood at t=3, gamma(shape 3/2) survival via Simpson integration or numerical normal erf
 function erf(x){let t=1/(1+.3275911*x);return 1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-x*x);}
 function F(t,i){let x=t/(2*n*v[i]);return Math.max(0,Math.min(1,erf(Math.sqrt(x))-2*Math.sqrt(x/Math.PI)*Math.exp(-x)));}
 function posterior(t,mode){let a=v.map((_,i)=>Math.exp(1.5*(Math.log(t)-Math.log(2*n*v[i]))-t/(2*n*v[i])-Math.log(gamma3))/t*(mode==="min"?2*(1-F(t,i)):mode==="max"?2*F(t,i):1));return a[0]/(a[0]+a[1]);}
 const cases=[1,3,6,10,15].map(t=>({t,fixed:posterior(t,"fixed"),min:posterior(t,"min"),max:posterior(t,"max")}));
 if(Math.abs(fine.mass-1)>1e-8||Math.max(...Object.values(fine.rows).map(z=>Math.abs(z.meanW-fine.fullValue)))>1e-9)throw Error("validation");
 return {params:{n,v,prior:[.5,.5],fullProduct:"Y and both group RSS",noX:true},fine,coarse,cases};
}
console.log(JSON.stringify(run(),null,2));
