import io
p = r'VSM Studio/index.html'
s = io.open(p, encoding='utf-8').read()

a = s.index('function renderConns(){')
b = s.index('function renderNodes(){')

new_conns = r'''function renderConns(){
  const layer=document.getElementById('layer-conn');
  layer.innerHTML='';
  // shared helpers
  const card=(x,y,hatched)=>{ // dog-eared kanban card centred on (x,y)
    let h=`<path d="M${x-9},${y-7} L${x+4},${y-7} L${x+9},${y-2} L${x+9},${y+7} L${x-9},${y+7} Z M${x+4},${y-7} L${x+4},${y-2} L${x+9},${y-2}" fill="white" stroke="${INK}" stroke-width="1.4"/>`;
    if(hatched) for(let i=0;i<4;i++) h+=`<line x1="${x-8+i*5}" y1="${y+6}" x2="${x-3+i*5}" y2="${y-6}" stroke="${INK}" stroke-width=".9"/>`;
    return h;
  };
  const pullArrow=(x,y)=>{ // circular withdrawal arrow (LtS standalone glyph)
    return`<path d="M${x+9},${y-4} A10,10 0 1 1 ${x-2},${y+10}" fill="none" stroke="${INK}" stroke-width="1.8"/>
<polygon points="${x+11},${y-7} ${x+13},${y+1} ${x+4},${y-2}" fill="${INK}"/>`;
  };
  const truckGlyph=(x,y)=>{ // side-view truck centred on (x,y)
    return`<g transform="translate(${(x-14).toFixed(1)},${(y-9).toFixed(1)})">
<rect x="0" y="0" width="17" height="11" fill="white" stroke="${INK}" stroke-width="1.3"/>
<path d="M17,3 L23,3 L26,6.5 L26,11 L17,11 Z" fill="white" stroke="${INK}" stroke-width="1.3"/>
<circle cx="5" cy="13" r="2.6" fill="${INK}"/><circle cx="15" cy="13" r="2.6" fill="${INK}"/><circle cx="22" cy="13" r="2.6" fill="${INK}"/></g>`;
  };
  const boxLabel=(x,y,t)=>{ // book label: text inside a small bordered box
    const bw=Math.max(32,t.length*4.9+10);
    return`<rect x="${(x-bw/2).toFixed(1)}" y="${(y-9).toFixed(1)}" width="${bw.toFixed(1)}" height="16" fill="white" stroke="${INK}" stroke-width=".9"/>
<text x="${x}" y="${y+2.5}" text-anchor="middle" font-family="${MAPS}" font-style="italic" font-size="8.5" fill="${INK}">${t}</text>`;
  };
  const txtLabel=(x,y,t)=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="${MAPS}" font-style="italic" font-size="9" fill="${INK}">${t}</text>`;

  conns.forEach(c=>{
    const fn=nodes.find(n=>n.id===c.from);
    const tn=nodes.find(n=>n.id===c.to);
    if(!fn||!tn) return;
    const ct=CONN_TYPES[c.type]||CONN_TYPES.push;
    const isInfo=['info','elec'].includes(c.type);
    let fx,fy,tx,ty,pathD;

    if(isInfo){
      const srcCY=fn.y+fn.h/2, dstCY=tn.y+tn.h/2;
      if(srcCY>dstCY){ fx=fn.x+fn.w/2; fy=fn.y; tx=tn.x+tn.w/2; ty=tn.y+tn.h; }
      else { fx=fn.x+fn.w/2; fy=fn.y+fn.h; tx=tn.x+tn.w/2; ty=tn.y; }
      const sameConns=conns.filter(cc=>cc.type===c.type&&cc.to===c.to&&cc.id<c.id);
      const off=sameConns.length*16-8;
      pathD=`M ${fx+off} ${fy} L ${tx+off} ${ty}`;
      fx+=off; tx+=off;
    } else {
      fx=fn.x+fn.w; fy=fn.y+(fn.type==='process'?fn.h/2-34:fn.h/2);
      tx=tn.x; ty=tn.y+(tn.type==='process'?tn.h/2-34:tn.h/2);
      pathD=`M ${fx} ${fy} L ${tx} ${ty}`;
    }

    const g=document.createElementNS('http://www.w3.org/2000/svg','g');
    g.setAttribute('class','arrow-connector');
    const mx=(fx+tx)/2, my=(fy+ty)/2;
    const dx=tx-fx, dy=ty-fy, len=Math.hypot(dx,dy)||1;
    const ang=Math.atan2(dy,dx)*180/Math.PI;

    if(c.type==='push'){
      // LtS push arrow — banded bar + solid head
      const band=11, head=Math.min(20,Math.max(13,len*0.22)), bodyLen=len-head;
      let s='';
      for(let x=0,k=0;x<bodyLen-0.5;k++){
        const seg=Math.min(9,bodyLen-x);
        s+=`<rect x="${x.toFixed(1)}" y="${(-band/2).toFixed(1)}" width="${seg.toFixed(1)}" height="${band}" fill="${k%2?'#fff':INK}" stroke="${INK}" stroke-width="1"/>`;
        x+=seg;
      }
      s+=`<polygon points="${len.toFixed(1)},0 ${bodyLen.toFixed(1)},${(-band*0.95).toFixed(1)} ${bodyLen.toFixed(1)},${(band*0.95).toFixed(1)}" fill="${INK}"/>`;
      g.innerHTML=`<g transform="translate(${fx.toFixed(1)},${fy.toFixed(1)}) rotate(${ang.toFixed(2)})">${s}</g>
      <path d="${pathD}" fill="none" stroke="transparent" stroke-width="12"/>`
      +(c.label?txtLabel(mx,my-10,c.label):'');
    } else if(c.type==='elec'){
      // LtS electronic info — single sharp zigzag bolt on a thin arrow
      const px=-dy/len, py=dx/len;
      const p1=0.42, p2=0.5, p3=0.58, amp=7;
      const zPath=`M ${fx} ${fy} L ${fx+dx*p1} ${fy+dy*p1} L ${fx+dx*p2+px*amp} ${fy+dy*p2+py*amp} L ${fx+dx*p3} ${fy+dy*p3} L ${tx} ${ty}`;
      g.innerHTML=`<path d="${zPath}" fill="none" stroke="${INK}" stroke-width="1.6" marker-end="url(#ah-info)"/>
      <path d="${pathD}" fill="none" stroke="transparent" stroke-width="10"/>`
      +(c.label?boxLabel(mx,my-14,c.label):'');
    } else if(c.type==='info'){
      g.innerHTML=`<path d="${pathD}" fill="none" stroke="${INK}" stroke-width="1.6" marker-end="url(#ah-info)"/>
      <path d="${pathD}" fill="none" stroke="transparent" stroke-width="10"/>`
      +(c.label?boxLabel(mx,my-12,c.label):'');
    } else if(c.type==='truck'){
      // LtS "movement of material" — hollow outline arrow + truck glyph at midpoint
      const hw=4.5, hh=9;
      const shaft=Math.max(len-hh*1.6,10);
      const poly=`0,${-hw} ${shaft},${-hw} ${shaft},${-hh} ${len},0 ${shaft},${hh} ${shaft},${hw} 0,${hw}`;
      g.innerHTML=`<g transform="translate(${fx.toFixed(1)},${fy.toFixed(1)}) rotate(${ang.toFixed(2)})">
<polygon points="${poly}" fill="white" stroke="${INK}" stroke-width="1.6"/></g>
<path d="${pathD}" fill="none" stroke="transparent" stroke-width="14"/>
${truckGlyph(mx,my+16)}
`+(c.label?txtLabel(mx,my-14,c.label):'');
    } else if(c.type==='pull'){
      // LtS withdrawal — circular pull glyph at midpoint on a light dashed path
      g.innerHTML=`<path d="${pathD}" fill="none" stroke="${INK}" stroke-width="1.4" stroke-dasharray="6,4"/>
      <path d="${pathD}" fill="none" stroke="transparent" stroke-width="12"/>
      ${pullArrow(mx,my)}
      `+(c.label?txtLabel(mx,my-16,c.label):'');
    } else {
      // kanban paths — dashed line carrying a card glyph (wk hatched, pk plain)
      g.innerHTML=`<path d="${pathD}" fill="none" stroke="${INK}" stroke-width="1.5" stroke-dasharray="7,4" marker-end="url(#ah-info)"/>
      <path d="${pathD}" fill="none" stroke="transparent" stroke-width="12"/>
      ${card(mx,my,c.type==='wk')}
      `+(c.label?txtLabel(mx,my-14,c.label):'');
    }
    layer.appendChild(g);
  });
}

'''
s = s[:a] + new_conns + s[b:]
io.open(p,'w',encoding='utf-8').write(s)
print('conns rewritten')
