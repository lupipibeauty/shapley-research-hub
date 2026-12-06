// node verify_raw.js: exact enumeration of aggregate sample means, iid row errors +/-2
function verifyRaw(){
 const rows={independent:{A:{buyer:[0],p1:[1,2,3,4],p2:[5]},B:{buyer:[0],p1:[5],p2:[1,2,3,4]}},shared:{A:{buyer:[0],p1:[1,2,3,4],p2:[1]},B:{buyer:[0],p1:[1],p2:[1,2,3,4]}}};
 const output={};
 for(const [name,regions] of Object.entries(rows)){
  output[name]={};
  for(const [g,s] of Object.entries(regions)){
   const a=4/s.p1.length,b=4/s.p2.length,h=4*s.p1.filter(id=>s.p2.includes(id)).length/(s.p1.length*s.p2.length),den=a*b-h*h;
   const I1=(b-h)/den,I2=(a-h)/den, I=.25+I1+I2, w=[.25/I,I1/I,I2/I];
   const ids=[...new Set([...s.buyer,...s.p1,...s.p2])];let sum=0,avg=0;
   for(let mask=0;mask<2**ids.length;mask++){
    const mean=set=>set.reduce((x,id)=>x+(((mask>>ids.indexOf(id))&1)?2:-2),0)/set.length;
    const est=w[0]*mean(s.buyer)+w[1]*mean(s.p1)+w[2]*mean(s.p2);
    sum+=est*est;avg+=est;
   }
   output[name][g]={records:s,variances:[4,a,b],covariance:h,weights:w,enumeratedStates:2**ids.length,mean:avg/(2**ids.length),mse:sum/(2**ids.length),theory:1/I};
  }
  output[name].totalMSE=output[name].A.mse+output[name].B.mse;
 }
 if(Math.abs(output.independent.totalMSE-4/3)>1e-10||Math.abs(output.shared.totalMSE-1.6)>1e-10)throw Error("raw check");
 return output;
}
console.log(JSON.stringify(verifyRaw(),null,2));
