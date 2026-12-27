P='VSM Studio/index.html'
s=open(P,encoding='utf-8').read()
a=s.index("    if(isInfo){\n      const srcCY=fn.y+fn.h/2")
b=s.index("      pathD=`M ${fx} ${fy} L ${tx} ${ty}`;\n",a)+len("      pathD=`M ${fx} ${fy} L ${tx} ${ty}`;\n    }\n")
new=r"""    // every connector starts on its source shape and ends on its target shape:
    // aim centre-to-centre, then clip to each shape's visible outline
    const S0=shapeCentre(fn), T0=shapeCentre(tn);
    let S=[...S0], T=[...T0];
    if(isInfo){
      const pk=Math.min(c.from,c.to)+'-'+Math.max(c.from,c.to);
      const sibs=conns.filter(cc=>['info','elec'].includes(cc.type)&&Math.min(cc.from,cc.to)+'-'+Math.max(cc.from,cc.to)===pk);
      const idx=sibs.findIndex(cc=>cc.id===c.id), cnt=sibs.length;
      const l0=Math.hypot(T[0]-S[0],T[1]-S[1])||1;
      perpX=-(T[1]-S[1])/l0; perpY=(T[0]-S[0])/l0;
      const off=(idx-(cnt-1)/2)*15;
      S=[S[0]+perpX*off,S[1]+perpY*off]; T=[T[0]+perpX*off,T[1]+perpY*off];
      lblT=0.5+(idx-(cnt-1)/2)*0.24;
    }
    let A=clipOut(shapeOutline(fn),S,T), B=clipOut(shapeOutline(tn),T,S);
    if(c.type==='push'){
      const isStock=n=>['inventory','safetystock'].includes(n.type);
      const flat=Math.abs(T0[1]-S0[1])<=Math.abs(T0[0]-S0[0])*0.6;
      const pIn=conns.find(cc=>cc.type==='push'&&cc.to===fn.id), pOut=conns.find(cc=>cc.type==='push'&&cc.from===tn.id);
      // push flow passes behind the inventory triangle: process -> (inv) -> process reads as one arrow
      if(isStock(tn)&&pOut&&flat){ const nx=nodes.find(n=>n.id===pOut.to); if(nx&&nx.type!=='factory'){ B=[T0[0],A[1]]; noHead=true; } }
      if(isStock(fn)&&pIn&&flat){ const pv=nodes.find(n=>n.id===pIn.from); if(pv&&Math.abs(shapeCentre(pv)[1]-S0[1])<=Math.abs(pv.x-fn.x)*0.6){ const e=clipOut(shapeOutline(tn),[S0[0],T0[1]],T0); A=[S0[0],B[1]]; } }
    }
    fx=A[0]; fy=A[1]; tx=B[0]; ty=B[1];
    pathD=`M ${fx.toFixed(1)} ${fy.toFixed(1)} L ${tx.toFixed(1)} ${ty.toFixed(1)}`;
"""
s=s[:a]+new+s[b:]
helpers=r"""// ── shape geometry for connector anchoring: the visible outline of each node (convex polygon) ──
function shapeOutline(n){
  const R=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
  switch(n.type){
    case 'process': return R(n.x,n.y,n.w,n.h-76);
    case 'inventory': case 'safetystock': { if(n.type==='safetystock'){const cw=34,ch=(n.h-30)/3;return R(n.x+(n.w-cw)/2,n.y,cw,ch*3);} const tw=n.w-8,th=n.h-28,tx=n.x+4,ty=n.y; return [[tx+tw/2,ty+2],[tx+tw-2,ty+th],[tx+2,ty+th]]; }
    case 'signal': { const tw=n.w-8,th=n.h-26,tx=n.x+4,ty=n.y; return [[tx+2,ty+4],[tx+tw-2,ty+4],[tx+tw/2,ty+th]]; }
    case 'factory': return R(n.x,n.y+10,n.w,n.h-10);
    case 'heijunka': return R(n.x,n.y,n.w,n.h-12);
    case 'supermarket': { const spx=n.x+n.w/2+12; return R(spx-24,n.y,24,46); }
    case 'kanbanpost': { const bw=n.w*0.55,bx=n.x+(n.w-bw)/2; return R(bx-4,n.y+2,bw+8,42); }
    case 'fifo': return R(n.x,n.y+10,n.w,20);
    default: return R(n.x,n.y,n.w,n.h);
  }
}
function shapeCentre(n){const p=shapeOutline(n);const xs=p.map(q=>q[0]),ys=p.map(q=>q[1]);return[(Math.min(...xs)+Math.max(...xs))/2,(Math.min(...ys)+Math.max(...ys))/2];}
function clipOut(poly,P,Q){ // last point where segment P->Q crosses the outline (exit point)
  let best=null;
  for(let i=0;i<poly.length;i++){
    const [ax,ay]=poly[i],[bx,by]=poly[(i+1)%poly.length];
    const rx=Q[0]-P[0],ry=Q[1]-P[1],sx=bx-ax,sy=by-ay,den=rx*sy-ry*sx;
    if(Math.abs(den)<1e-9) continue;
    const t=((ax-P[0])*sy-(ay-P[1])*sx)/den, u=((ax-P[0])*ry-(ay-P[1])*rx)/den;
    if(t>=0&&t<=1&&u>=-1e-6&&u<=1+1e-6&&(best===null||t>best)) best=t;
  }
  return best===null?P:[P[0]+(Q[0]-P[0])*best,P[1]+(Q[1]-P[1])*best];
}

function renderConns(){"""
assert s.count("function renderConns(){")==1
s=s.replace("function renderConns(){",helpers,1)
open(P,'w',encoding='utf-8').write(s); print('ok')
