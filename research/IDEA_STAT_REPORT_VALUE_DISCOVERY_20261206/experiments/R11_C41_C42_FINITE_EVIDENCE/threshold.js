// node threshold.js > threshold_results.json
function run(){
 const vs=[.25,4], n=4, gamma=Math.sqrt(Math.PI)/2;
 function density(l,i){let scale=2*n*vs[i];return Math.exp(1.5*(l-Math.log(scale))-Math.exp(l)/scale-Math.log(gamma));}
 function calc(N,M){
 const gs=Array.from({length:2001},(_,i)=>{let q=i/2000,s=0,dt=200/M;for(let j=0;j<M;j++){let t=(j+.5)*dt,a=q*Math.exp(-t/2.5)/2.5,b=(1-q)*Math.exp(-t/10)/10,m=a+b;s+=t/2*(.8*a+.2*b)**2/m*dt;}return s;});
 const G=q=>{let x=q*2000,j=Math.floor(x);return j>=2000?gs[2000]:gs[j]+(x-j)*(gs[j+1]-gs[j]);};
 // split at cutoff to avoid discontinuous classification errors
 const threshold=6,lo=-25,hi=8,c=Math.log(threshold);
 const a=[];for(const [l,h,pass] of [[lo,c,true],[c,hi,false]])for(let i=0;i<N;i++){let dl=(h-l)/N,x=l+(i+.5)*dl;a.push({pass,m:vs.map((_,j)=>density(x,j)*dl)});}
 let modes={fixed:[{m:0,w:0,m0:0},{m:0,w:0,m0:0}],any:[{m:0,w:0,m0:0},{m:0,w:0,m0:0}],both:[{m:0,w:0,m0:0},{m:0,w:0,m0:0}]};
 for(let x of a)for(let y of a){let m0=.5*x.m[0]*y.m[0],m1=.5*x.m[1]*y.m[1],m=m0+m1;if(m<1e-40)continue;let val=G(m0/m);
 for(const [k,p] of Object.entries({fixed:x.pass,any:x.pass||y.pass,both:x.pass&&y.pass})){let z=modes[k][p?1:0];z.m+=m;z.w+=m*val;z.m0+=m0;}}
 return Object.fromEntries(Object.entries(modes).map(([k,z])=>{const mass=z.reduce((s,x)=>s+x.m,0);const a=z.map(s=>({prob:s.m/mass,w:s.w/s.m,q:s.m0/s.m}));let p=.65;return [k,{mass,fail:a[0],pass:a[1],revenueAt065:a.reduce((s,x)=>s+(x.w>=p?p*x.prob:0),0),bestUniform:Math.max(...a.map(x=>x.w*a.reduce((s,y)=>s+(y.w>=x.w?y.prob:0),0)))}]}));
 }
 const meanv=(.25+4)/2,ev2=(.25**2+4**2)/2,variancev=ev2-meanv**2;
 const varTotal=n*n*(12*ev2+2*(1+2*meanv+ev2)+49*variancev);
 return {threshold:6,price:.65,coarse:calc(300,5000),fine:calc(600,10000),totalRSS:{covWithSquaredContrast:2*n,variance:varTotal,lowerBoundSquaredTaskValue:(2*n)**2/varTotal}};
}
console.log(JSON.stringify(run(),null,2));
