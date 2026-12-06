// Node.js; run after run.js; produces fixed-price game and overlap verification
const fs=require("fs"),cp=require("child_process"),path=require("path");
const x=JSON.parse(fs.readFileSync(path.join(__dirname,"results.json"),"utf8"));
const raw=JSON.parse(cp.execFileSync(process.execPath,[path.join(__dirname,"verify_raw.js")],{encoding:"utf8"}));
const data=x.b4.filter(y=>y.h===.5),costs={N:0,Q:.05,R:.1};
const matrix=data.map(y=>({policy:y.policy,u1:y.d1*(1.2-.2)-costs[y.policy[0]],u2:y.d2*(1.2-.2)-costs[y.policy[1]],loss:y.loss,d1:y.d1,d2:y.d2,both:y.both,none:y.none}));
const fixedEq=matrix.filter(y=>matrix.every(z=>z.policy[1]!==y.policy[1]||z.u1<=y.u1+1e-9)&&matrix.every(z=>z.policy[0]!==y.policy[0]||z.u2<=y.u2+1e-9));
function buyFromGroups(gs,p1,p2){let d1=0,d2=0,loss=0;for(const x of gs){const L=[x.risk[0],x.risk[1]+p1,x.risk[2]+p2,x.risk[3]+p1+p2],m=Math.min(...L),opts=[0,1,2,3].filter(k=>Math.abs(L[k]-m)<1e-9);for(const k of opts){d1+=x.prob*(k&1)/opts.length;d2+=x.prob*((k>>1)&1)/opts.length;loss+=x.prob*m/opts.length;}}return {d1,d2,loss};}
const deviation=buyFromGroups(data.find(x=>x.policy==="NQ").groups,1.1,1.2);
const atNN=buyFromGroups(data.find(x=>x.policy==="NN").groups,1,1);
const continuous=buyFromGroups(data.find(x=>x.policy==="NN").groups,1.004,1);
const hThreshold=(()=>{function two(h,a,b){const den=a*b-h*h;return 1/(.25+(a+b-2*h)/den)}function f(h){return (2*two(h,1,4)+two(h,1,1)+two(h,4,4))/2-1.6}let a=0,b=.25;for(let i=0;i<60;i++){let m=(a+b)/2;if(f(m)>0)b=m;else a=m;}return (a+b)/2;})();
console.log(JSON.stringify({raw,fixedPrice:{h:.5,q:.5,p:1.2,deliveryCost:.2,qualityCost:.05,previewCost:.1,matrix,equilibria:fixedEq},deviationFromQQ:{policy:"NQ",p1:1.1,p2:1.2,profit1:.9*deviation.d1,...deviation},NNbaseline:atNN,hThreshold,totalProfiles:x.b5.reduce((s,y)=>s+y.profiles,0),continuousDeviation:{p1:1.004,p2:1,profit1:.804*continuous.d1,...continuous}},null,2));
