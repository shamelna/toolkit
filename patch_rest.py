import io, re
p = r'VSM Studio/index.html'
s = io.open(p, encoding='utf-8').read()

# 1. renderLanes — book maps have no tinted bands or lane labels
a = s.index('function renderLanes(){')
b = s.index('function renderConns(){')
s = s[:a] + "function renderLanes(){ document.getElementById('layer-lane').innerHTML=''; }\n\n" + s[b:]

# 2. renderKaizen — scalloped cloud with text inside (book form), keeps type colours
a = s.index('function renderKaizen(){')
b = s.index('// ═════', a)
new_kz = r'''function renderKaizen(){
  const layer=document.getElementById('layer-kz');
  layer.innerHTML='';
  kzs.forEach(k=>{
    const g=document.createElementNS('http://www.w3.org/2000/svg','g');
    g.setAttribute('class','kburst');
    const cols={burst:'#E63329',warning:'#F07D26',lightning:'#D9A800',idea:'#1B6CA8'};
    const col=cols[k.type]||'#E63329';
    const t=(k.label||'kaizen');
    const rx=Math.max(30,t.length*3.4+14), ry=rx*0.62;
    // scalloped cloud outline (LtS burst shape)
    const bumps=10; let path='';
    for(let i=0;i<bumps;i++){
      const a1=(2*Math.PI/bumps)*i, a2=(2*Math.PI/bumps)*(i+1);
      const am=a1+(a2-a1)/2;
      const x2=(k.x+rx*Math.cos(a2)).toFixed(1), y2=(k.y+ry*Math.sin(a2)).toFixed(1);
      const cxx=(k.x+rx*1.32*Math.cos(am)).toFixed(1), cyy=(k.y+ry*1.32*Math.sin(am)).toFixed(1);
      path+=(i===0?'M':'')+`Q${cxx},${cyy} ${x2},${y2} `;
    }
    path+='Z';
    g.innerHTML=`<path d="${path}" fill="white" stroke="${col}" stroke-width="2.2"/>
<text x="${k.x}" y="${k.y+3.5}" text-anchor="middle" font-family="${MAPS}" font-style="italic" font-size="10" fill="${INK}">${t}</text>`;
    g.addEventListener('click',()=>{const l=prompt('Kaizen note:',k.label);if(l!==null){k.label=l;render();}});
    layer.appendChild(g);
  });
}

function genStar(cx,cy,pts,or,ir){
  let p='';
  for(let i=0;i<pts*2;i++){
    const r=i%2===0?or:ir;
    const a=(Math.PI/pts)*i-Math.PI/2;
    p+=(i===0?'M':'L')+`${(cx+r*Math.cos(a)).toFixed(1)},${(cy+r*Math.sin(a)).toFixed(1)} `;
  }
  return p+'Z';
}

'''
s = s[:a] + new_kz + s[b:]

# 3. ladder — clip to content right edge instead of full canvas
old = "const tlY=590; const tlLeft=50; const tlRight=CW-50;"
new = "const tlY=590; const tlLeft=50; const tlRight=Math.min(CW-50,Math.max(...nodes.map(n=>n.x+n.w),60)+60);"
assert old in s
s = s.replace(old,new)

# 4. CS fixture — book has PC->SHIPPING 'Daily Ship Schedule' info conn; labels stay boxed
old = "[5,7,9,11,13].forEach(pid=>conns.push({id:cid++,from:2,to:pid,type:'info',label:'Weekly Schedule'}));"
new = "[5,7,9,11,13].forEach((pid,i)=>conns.push({id:cid++,from:2,to:pid,type:'info',label:i===2?'Weekly Schedule':''}));\n  conns.push({id:cid++,from:2,to:15,type:'info',label:'Daily Ship Schedule'});"
assert old in s
s = s.replace(old,new)

io.open(p,'w',encoding='utf-8').write(s)
print('lanes/kz/ladder/fixture patched')
