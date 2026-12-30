(emit) => {
"use strict"
const assert = (x)=>{if(!x) throw Error("guard")}
function tower(n) {
  const X=2**n
  const low=(a,b)=>a<=X && 2*b*b<=(X-a)*(X-a)
  let all=0,f=0,g=0,open=0,chains=0,max=0,df=0,dg=0,b0=0
  // Partition by a.  Strip is (2b+1)^2 >= 2a^2 and 2b^2 <= (a+1)^2.
  for(let a=0;a<=X/2;a++) {
    while((2*b0+1)*(2*b0+1)<2*a*a) b0++
    for(let b=b0;2*b*b<=(a+1)*(a+1);b++) {
      if(a+b===0 || !low(a,b)) continue
      all++
      if(n<=15) {
        let x=a,y=b
        for(let i=1;i<=2*n;i++){
          let z=x
          x=(z&1)?z+y:y
          y=(z&1)?y+(z+1)/2:z/2
          if(!low(x,y))break
          if(i===n) df++
          if(i===2*n) dg++
        }
      }
      if(!(a&1)||low(a+b,b+(a+1)/2)) continue
      chains++
      let x=a,y=b,h=0
      do {
        h++
        let z=x
        if((2*z+1)*(2*z+1)<8*y*y){
          x=2*z-2*y+1
          y=2*y-z-1
        } else {
          x=2*y
          y=z
        }
        assert(x>=0&&y>=0&&h<=2*X)
      } while(low(x,y))
      open+=h
      max=Math.max(max,h)
      f+=Math.max(0,h-n)
      g+=Math.max(0,h-2*n)
    }
  }
  const cyc=all-open
  f+=cyc
  g+=cyc
  assert(cyc>=0 && (n>15 || (f===df&&g===dg)))
  return [all,f,g,chains,max,cyc]
}
function integer(n,q) {
  const X=2**n
  let f=0,g=0
  for(let s=1;s<=X;s++) {
    let t=s,i=0
    while(i<2*n){
      if(t&1)t=t*q+1
      t=t>>>1
      if(t>X) break
      ++i
    }
    if(i>=n)f++
    if(i===2*n)g++
  }
  return [X,f,g]
}
function mul([a,b],[c,d]){return [a*c+2n*b*d,b*c+a*d]}
function minus([a,b],[c,d]){return [a-c,b-d]}
function scale([a,b],k){return [a*k,b*k]}
function positive([a,b]){
  if(!b)return a>0n
  return b>0n ? a>=0n||2n*b*b>a*a : a>0n&&a*a>2n*b*b
}
function ref(m){
  const p=[[1n,0n]],q=[[1n,0n]],o=[]
  const P=m==='tower'?[0n,1n]:[2n,0n],Q=m==='tower'?[1n,1n]:[BigInt(m),0n]
  let dp=new Map([[0,1n]])
  for(let t=1;t<=52;t++) {
    p.push(mul(P,p[t-1]))
    q.push(mul(Q,q[t-1]))
    let next=new Map()
    for(let [k,c] of dp)for(let e=0;e<=1;e++){
      // Prepend a bit.  Peak is max(1,new multiplier times old peak).
      let u=(k>>6)+e,v=(k&63)+1
      let j=positive(minus(q[u],p[v]))?(64*u+v):0
      next.set(j,(next.get(j)||0n)+c)
    }
    dp=next
    let top=[0n,0n],num=0n
    for(let [k,c] of dp){
      num+=c
      top=minus(top,scale(mul(p[k&63],q[t-(k>>6)]),-c))
    }
    assert(num===2n**BigInt(t))
    o.push([top,scale(q[t],num)])
  }
  return o
}
function ratio(model,size,f){
  let a=scale(model[1],BigInt(f)),b=scale(model[0],BigInt(size))
  let lo=0n,hi=10000000n
  const test=x=>positive(minus(scale(b,x),scale(a,1000000n)))
  assert(test(hi))
  while(hi-lo>1n){
    let j=(lo+hi)/2n
    if(test(j)) hi=j
    else lo=j
  }
  return [Number(lo), !test(950000n)&&!positive(minus(scale(a,20n),scale(b,21n)))]
}
const models=['tower',3,5].map(ref)
for(let n=8;n<=26;n++){
  for(let i=0;i<3;i++){
    let m=['tower',3,5][i], v=i===0?tower(n):integer(n,m)
    let [s,f,g]=v, [r,h]=ratio(models[i][n-1],s,f),[u,b]=ratio(models[i][2*n-1],s,g)
    assert(Number.isSafeInteger(g*s)&&Number.isSafeInteger(f*f))
    emit([m,n,...v,'/',r,u,h&&b,g*s>f*f].join(' '))
  }
}
}
