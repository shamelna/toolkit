P = 'VSM Studio/index.html'
s = open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, ('COUNT', n, old[:90])
    s = s.replace(old, new)


def block(start, end, new):
    global s
    a = s.index(start)
    b = s.index(end, a)
    s = s[:a] + new + s[b:]


# 1 font: open-licence architectural hand lettering, same family for names + data
rep("family=JetBrains+Mono:wght@400;500;600&display=swap",
    "family=JetBrains+Mono:wght@400;500;600&family=Architects+Daughter&display=swap")
rep("""const MAPS="Georgia, 'Times New Roman', serif"; // book label/data text — italic serif""",
    """const MAPS="'Architects Daughter','Comic Sans MS',cursive"; // map text — architectural hand lettering (VSM figure style)""")
rep("""const MAPN="'Barlow Condensed',sans-serif";     // book names — condensed caps""",
    """const MAPN=MAPS;                                  // names use the same hand, in caps""")
s = s.replace(' font-style="italic"', '')
for w in ('700', '800', '900'):
    s = s.replace(f'font-weight="{w}"', 'font-weight="400"')

# 2 nodes render before conns so dynamic node heights feed connector anchors (layers keep z-order)
rep("""  renderLanes();
  renderConns();
  renderNodes();""", """  renderLanes();
  renderNodes();
  renderConns();""")

# 3 name wrap helper
rep("const SHAPES = {", """const wrap2=t=>{t=String(t||'');if(t.length<=13||!t.includes(' '))return[t];const w=t.split(' ');let best=[t],bd=1e9;for(let i=1;i<w.length;i++){const a=w.slice(0,i).join(' '),b=w.slice(i).join(' '),d=Math.abs(a.length-b.length);if(d<bd){bd=d;best=[a,b];}}return best;};
const SHAPES = {""")

# 4 factory
block("factory:{name:'Factory'", "// PROCESS BOX", r"""factory:{name:'Factory',w:130,h:64,cat:'mat',
  icon:`<path d="M4,28 L4,14 L15,7 L15,14 L26,7 L26,14 L38,7 L38,28 Z" fill="white" stroke="#333" stroke-width="1.5"/>`,
  render(n){const pk=3,pw=n.w/pk,body=56,base=n.y+18,tip=n.y+4;
    let jag=`M${n.x},${n.y+body} L${n.x},${base}`;
    for(let i=0;i<pk;i++){const x2=n.x+(i+1)*pw;jag+=` L${x2.toFixed(1)},${tip} L${x2.toFixed(1)},${(i<pk-1?base:tip)}`;}
    jag+=` L${n.x+n.w},${n.y+body} Z`;
    const nl=wrap2(n.d.name||n.label||''), ny=n.y+(nl.length>1?33:40);
    const rows=[n.d.detail,n.d.detail2].filter(Boolean).join(' · ').split(/\s*·\s*/).filter(Boolean);
    const rh=15; n.h=body+rows.length*rh;
    let db='';
    rows.forEach((r,i)=>{const ry=n.y+body+i*rh;db+=`<rect x="${n.x}" y="${ry}" width="${n.w}" height="${rh}" fill="white" stroke="#1A1A1A" stroke-width="1.2"/>`+inkTx(n.x+n.w/2,ry+11,r,9);});
    return`<path d="${jag}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
${nl.map((t,i)=>inkTx(n.x+n.w/2,ny+i*13,t,11)).join('')}
${db}`+selR(n);}
},

""")

# 5 process
block("process:{name:'Process'", "// INVENTORY TRIANGLE", r"""process:{name:'Process',w:140,h:132,cat:'mat',
  icon:`<rect x="2" y="2" width="38" height="24" fill="white" stroke="#333" stroke-width="1.5"/><line x1="2" y1="9" x2="40" y2="9" stroke="#333" stroke-width="1.2"/><circle cx="10" cy="19" r="2.2" fill="none" stroke="#333" stroke-width="1.1"/><path d="M6,18 a4,4 0 0 0 8,0" fill="none" stroke="#333" stroke-width="1.1"/>`,
  render(n){
    const ct=parseFloat(n.d.ct)||0, takt=meta.taktTime||60;
    const isB=ct>takt, isW=ct>takt*.85&&!isB;
    const bc=isB?'#E63329':isW?'#F07D26':'#1A1A1A';
    const ops=parseInt(n.d.operators)||1;
    const dbH=70, gap=6, boxH=n.h-dbH-gap, dbY=n.y+boxH+gap, hdr=17;
    const px=n.x+13, py=n.y+boxH-13;
    const opGlyph=`<circle cx="${px}" cy="${py}" r="3.4" fill="none" stroke="#1A1A1A" stroke-width="1.3"/>
<path d="M${px-6.5},${py-1.5} A6.5,6.5 0 0 0 ${px+6.5},${py-1.5}" fill="none" stroke="#1A1A1A" stroke-width="1.3"/>
${inkTx(px+10,py+4,String(ops),10,'start')}`;
    const unit=(v,one,many)=>`${v} ${parseFloat(v)===1?one:many}`;
    const coTxt=c=>{c=String(c);const m=c.match(/^\s*(\d+(?:\.\d+)?)\s*(min|mins|minutes?)\s*$/i);if(m)return unit(m[1],'minute','minutes');const h=c.match(/^\s*(\d+(?:\.\d+)?)\s*(hr|hrs|hours?)\s*$/i);if(h)return unit(h[1],'hour','hours');return c;};
    const rows=[
      n.d.ct!==''&&n.d.ct!==undefined?`C/T = ${unit(n.d.ct,'second','seconds')}${n.d.work?' (Σ '+n.d.work+')':''}`:null,
      n.d.co!==''&&n.d.co!==undefined?`C/O = ${coTxt(n.d.co)}`:null,
      n.d.uptime!==''&&n.d.uptime!==undefined?`Uptime = ${n.d.uptime}%`:null,
      n.d.shifts?`${n.d.shifts} Shifts`:null,
      n.d.avail?`${n.d.avail} sec. avail.`:null,
      n.d.epe?`EPE = ${n.d.epe}`:null,
    ].filter(Boolean).slice(0,6);
    const rh=dbH/Math.max(rows.length,1);
    let db='';
    rows.forEach((r,i)=>{db+=`<rect x="${n.x}" y="${dbY+i*rh}" width="${n.w}" height="${rh}" fill="white" stroke="#1A1A1A" stroke-width="1.1"/>`+inkTx(n.x+5,dbY+i*rh+rh*0.72,r,r.length>24?8:9,'start');});
    return`<rect x="${n.x}" y="${n.y}" width="${n.w}" height="${boxH}" fill="white" stroke="${bc}" stroke-width="${isB?2.4:1.8}" class="node-body"/>
<line x1="${n.x}" y1="${n.y+hdr}" x2="${n.x+n.w}" y2="${n.y+hdr}" stroke="${bc}" stroke-width="1.2"/>
${inkTx(n.x+n.w/2,n.y+12.5,String(n.label||'').toUpperCase(),10)}
${inkTx(n.x+n.w/2,n.y+hdr+(boxH-hdr)/2+4,n.d.machine||'',10)}
${opGlyph}
${db}`+selR(n);
  }
},

""")

# 6 inventory days: book shows days on the ladder, only named raw stock carries it under the triangle
rep("""<text x="${tx+tw/2}" y="${ty+th+44}" text-anchor="middle" font-family="${MAPN}" font-size="9.5" font-weight="400" fill="#1A1A1A">${n.d.days?n.d.days+' days':''}</text>`+selR(n);""",
    """${n.d.qty&&n.d.days?inkTx(tx+tw/2,ty+th+23,n.d.days+' days',8.5):''}`+selR(n);""")

# 7 production control
block("prodctrl:{name:'Prod. Control'", "// SUPERMARKET", r"""prodctrl:{name:'Prod. Control',w:120,h:70,cat:'mat',
  icon:`<rect x="2" y="3" width="38" height="24" fill="white" stroke="#333" stroke-width="1.5"/><line x1="2" y1="11" x2="40" y2="11" stroke="#333" stroke-width="1.2"/><rect x="2" y="18" width="12" height="9" fill="white" stroke="#333" stroke-width="1.2"/>`,
  render(n){const hdr=26,lb=String(n.label||'PRODUCTION CONTROL').toUpperCase().split(/\s+/);
    const h1=Math.ceil(lb.length/2), l1=lb.slice(0,h1).join(' '), l2=lb.slice(h1).join(' ');
    return`<rect x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
<line x1="${n.x}" y1="${n.y+hdr}" x2="${n.x+n.w}" y2="${n.y+hdr}" stroke="#1A1A1A" stroke-width="1.3"/>
${inkTx(n.x+n.w/2,n.y+11,l1,9.5)}${l2?inkTx(n.x+n.w/2,n.y+22,l2,9.5):''}
${n.d.system?`<rect x="${n.x}" y="${n.y+hdr}" width="40" height="18" fill="white" stroke="#1A1A1A" stroke-width="1.3"/>`+inkTx(n.x+20,n.y+hdr+13,n.d.system,9.5):''}`+selR(n);
  }
},

""")

# 8 supermarket: spine + 4 prongs, open side faces supplier
block("supermarket:{name:'Supermarket'", "// SHIPPING", r"""supermarket:{name:'Supermarket',w:70,h:78,cat:'mat',
  icon:`<path d="M28,4 v24 M28,4 H14 M28,12 H14 M28,20 H14 M28,28 H14" fill="none" stroke="#333" stroke-width="1.6"/>`,
  render(n){const sh=46,spx=n.x+n.w/2+12,pl=24;
    let pr='';for(let i=0;i<4;i++){const y=n.y+sh*i/3;pr+=`<line x1="${spx-pl}" y1="${y}" x2="${spx}" y2="${y}" stroke="#1A1A1A" stroke-width="1.8"/>`;}
    const q=n.d.qtyL?n.d.qtyL+'L / '+n.d.qtyR+'R':(n.d.qty?n.d.qty+' pcs':'');
    return`<rect x="${spx-pl}" y="${n.y}" width="${pl}" height="${sh}" fill="transparent" class="node-body"/>
<line x1="${spx}" y1="${n.y}" x2="${spx}" y2="${n.y+sh}" stroke="#1A1A1A" stroke-width="1.8"/>${pr}
${q?inkTx(n.x+n.w/2,n.y+sh+14,q,8.5):''}
${n.d.days?inkTx(n.x+n.w/2,n.y+sh+(q?27:14),n.d.days+' days',8.5):''}`+selR(n);
  }
},

""")

# 9 shipping: header strip
block("shipping:{name:'Shipping'", "// TRUCK", r"""shipping:{name:'Shipping',w:110,h:62,cat:'mat',
  icon:`<rect x="2" y="4" width="38" height="22" fill="white" stroke="#333" stroke-width="1.5"/><line x1="2" y1="11" x2="40" y2="11" stroke="#333" stroke-width="1.2"/>`,
  render(n){return`<rect x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
<line x1="${n.x}" y1="${n.y+17}" x2="${n.x+n.w}" y2="${n.y+17}" stroke="#1A1A1A" stroke-width="1.2"/>
${inkTx(n.x+n.w/2,n.y+12.5,String(n.label||'SHIPPING').toUpperCase(),10)}
${inkTx(n.x+n.w/2,n.y+38,n.d.detail||'Staging',10)}`+selR(n);
  }
},

""")

# 10 CS fixture text from the case data; drop invented PC free text
rep("""d:{name:'Michigan Steel Co.',detail:'500 ft coils',detail2:''}});
  nodes.push({id:2,type:'prodctrl',x:590,y:58,w:SHAPES.prodctrl.w,h:SHAPES.prodctrl.h,label:'Production Control',d:{system:'MRP',detail:'6-wk Forecast →',detail2:'Weekly Schedule ↓'}});""",
    """d:{name:'Michigan Steel Co.',detail:'500-ft. coils',detail2:''}});
  nodes.push({id:2,type:'prodctrl',x:590,y:58,w:SHAPES.prodctrl.w,h:SHAPES.prodctrl.h,label:'Production Control',d:{system:'MRP'}});""")
rep("""d:{name:'State Street Assembly',detail:'18,400 pcs/mo · 12,000L+6,400R',detail2:'Tray=20 · 2 Shifts · Takt≈60s'}});""",
    """d:{name:'State Street Assembly',detail:'18,400 pcs/mo. · –12,000 "L" · –6,400 "R"',detail2:'Tray = 20 pieces · 2 Shifts'}});""")
rep("""label:'Shipping',d:{detail:'Staging',detail2:'1x Daily →'}});""", """label:'Shipping',d:{detail:'Staging'}});""")
rep("""'push',''],[15,3,'truck','1× Daily']]""", """'push',''],[15,3,'truck','1x Daily']]""")
rep("""[[3,2,'elec','90/60/30d Forecasts'],[3,2,'info','Daily Order'],[2,1,'info','6-wk Forecast'],[2,1,'info','Weekly Fax']]""",
    """[[3,2,'elec','90/60/30 day Forecasts'],[3,2,'info','Daily Order'],[2,1,'elec','6-week Forecast'],[2,1,'info','Weekly Fax']]""")

# 11 kaizen: jagged burst, slight tilt
block("    // scalloped cloud outline (LtS burst shape)", "    g.addEventListener('click',()=>{const l=prompt('Kaizen note:'", r"""    // jagged burst outline (VSM kaizen burst)
    const N=28; let path='';
    for(let i=0;i<N;i++){
      const a=(2*Math.PI/N)*i, f=(i%2?0.80:1.0)+0.05*Math.sin(i*2.3);
      path+=(i?'L':'M')+`${(k.x+rx*f*Math.cos(a)).toFixed(1)},${(k.y+ry*f*Math.sin(a)).toFixed(1)} `;
    }
    path+='Z';
    g.innerHTML=`<g transform="rotate(-7 ${k.x} ${k.y})"><path d="${path}" fill="white" stroke="${col}" stroke-width="2"/>
<text x="${k.x}" y="${k.y+3.5}" text-anchor="middle" font-family="${MAPS}" font-size="10" fill="${INK}">${t}</text></g>`;
""")

# 12 truck glyph: bigger, two wheels, frequency inside cargo box, sits beside the arrow
block("  const truckGlyph=(x,y)=>{", "  const boxLabel=", r"""  const truckGlyph=(x,y,lbl)=>{ // side-view truck centred on (x,y), shipment frequency written in the cargo box
    const parts=String(lbl||'').replace(/\s*\+\s*/,' +|').split('|').filter(Boolean);
    return`<g transform="translate(${(x-30).toFixed(1)},${(y-17).toFixed(1)})">
<rect x="0" y="0" width="44" height="28" fill="white" stroke="${INK}" stroke-width="1.4"/>
<path d="M44,11 L54,11 L60,17 L60,28 L44,28 Z" fill="white" stroke="${INK}" stroke-width="1.4"/>
<circle cx="9" cy="31" r="4.2" fill="${INK}"/><circle cx="52" cy="31" r="4.2" fill="${INK}"/>
${parts.map((p,i)=>`<text x="22" y="${(parts.length>1?12:17)+i*11}" text-anchor="middle" font-family="${MAPS}" font-size="8.5" fill="${INK}">${p}</text>`).join('')}</g>`;
  };
""")
rep("""${truckGlyph(mx,my+18)}
`+(c.label?txtLabel(mx,my-16,c.label):'');""", """${truckGlyph(mx-(-dy/len)*42,my-(dx/len)*42,c.label)}
`;""")

# 13 electronic: single Z-kink
block("      const px=-dy/len, py=dx/len, amp=6;", "      const lx=fx+dx*lblT", r"""      // one Z-kink: forward, cut back across, forward again (glossary p.119)
      const px=-dy/len, py=dx/len, amp=7;
      const P=(t,o)=>`${(fx+dx*t+px*o).toFixed(1)} ${(fy+dy*t+py*o).toFixed(1)}`;
      const zPath=`M ${fx} ${fy} L ${P(0.54,-amp)} L ${P(0.47,amp)} L ${tx} ${ty}`;
""")

# 14 kanban card: dog-eared, qty/part written on it, hatched for withdrawal
block("  const card=(x,y,hatched)=>{", "  const pullArrow=", r"""  const card=(x,y,hatched,txt)=>{ // dog-eared kanban card centred on (x,y), qty/part written on it
    txt=String(txt||''); const hw=Math.max(14,txt.length*2.9+8), hh=10;
    let h=`<path d="M${x-hw},${y-hh} L${x+hw-7},${y-hh} L${x+hw},${y-hh+7} L${x+hw},${y+hh} L${x-hw},${y+hh} Z" fill="white" stroke="${INK}" stroke-width="1.4"/>`;
    if(hatched) for(let xx=x-hw-2*hh;xx<x+hw;xx+=5){const x1=Math.max(xx,x-hw),x2=Math.min(xx+2*hh,x+hw-1);if(x2>x1)h+=`<line x1="${x1.toFixed(1)}" y1="${(y+hh-(x1-xx)).toFixed(1)}" x2="${x2.toFixed(1)}" y2="${(y+hh-(x2-xx)).toFixed(1)}" stroke="${INK}" stroke-width=".8"/>`;}
    if(txt) h+=`<rect x="${(x-txt.length*2.6-2).toFixed(1)}" y="${y-6}" width="${(txt.length*5.2+4).toFixed(1)}" height="12" fill="white"/><text x="${x}" y="${y+3.5}" text-anchor="middle" font-family="${MAPS}" font-size="9" fill="${INK}">${txt}</text>`;
    return h;
  };
""")
rep("""      ${card(mx,my,c.type==='wk')}
      `+(c.label?txtLabel(fx+dx*0.32,fy+dy*0.32-18,c.label):'');""", """      ${card(mx,my,c.type==='wk',c.label)}
      `;""")

# 15 ladder: geometry from the map — low step under each process box, high rail across the inventory between,
#    "N days" above the high rail, "N seconds" on the low rail, totals box at the right end. No band, no header.
block("  // Draw ladder timeline in SVG at bottom of production area", "// ═══════════════════════════════════════════════════════════════════════\n// ANALYSIS ENGINE", r"""  // Draw the ladder in VSM figure form, aligned to the map geometry
  const pl=procs.slice().sort((a,b)=>a.x-b.x);
  if(!pl.length) return;
  const stock=[...invs,...sm];
  const yTop=Math.max(...pl.map(p=>p.y+p.h))+30, yBot=yTop+16;
  const fmtD=d=>`${+d.toFixed(2)} days`, fmtS=v=>`${v} ${parseFloat(v)===1?'second':'seconds'}`;
  const daysIn=(a,b)=>stock.filter(n=>{const c=n.x+n.w/2;return c>=a&&c<b;}).reduce((t,n)=>t+(parseFloat(n.d.days)||0),0);
  const x0=Math.min(...stock.map(n=>n.x),pl[0].x-60)-5;
  const lastStock=stock.filter(n=>n.x>pl[pl.length-1].x);
  const xEnd=lastStock.length?Math.max(...lastStock.map(n=>n.x+n.w))+15:pl[pl.length-1].x+pl[pl.length-1].w+60;
  let svg='', x=x0;
  const top=(a,b,d)=>{svg+=`<line x1="${a}" y1="${yTop}" x2="${b}" y2="${yTop}" stroke="#1A1A1A" stroke-width="1.5"/>`;if(d>0)svg+=inkTx((a+b)/2,yTop-5,fmtD(d),9.5);};
  pl.forEach((p,i)=>{
    top(x,p.x,daysIn(i?pl[i-1].x+pl[i-1].w/2:-1e9,p.x+p.w/2));
    const secs=parseFloat(p.d.work)||parseFloat(p.d.ct)||0;
    svg+=`<path d="M${p.x},${yTop} L${p.x},${yBot} L${p.x+p.w},${yBot} L${p.x+p.w},${yTop}" fill="none" stroke="#1A1A1A" stroke-width="1.5"/>`;
    svg+=inkTx(p.x+p.w/2,yBot-4,fmtS(secs),9.5);
    x=p.x+p.w;
  });
  top(x,xEnd,daysIn(pl[pl.length-1].x+pl[pl.length-1].w/2,1e9));
  const bx=xEnd+8, bw=150, by=yTop-22;
  svg+=`<rect x="${bx}" y="${by}" width="${bw}" height="52" fill="white" stroke="#1A1A1A" stroke-width="1.4"/>
<line x1="${bx}" y1="${by+26}" x2="${bx+bw}" y2="${by+26}" stroke="#1A1A1A" stroke-width="1.1"/>`
  +inkTx(bx+6,by+17,`Production Lead Time = ${totalLT.toFixed(1)} days`,8.5,'start')
  +inkTx(bx+6,by+43,`Processing Time = ${totalPT} sec.`,8.5,'start');
  layer.innerHTML+=svg;
}

""")

# 16 exports: one shared clone helper that strips selection rings and embeds the map font
rep("function exportSVG(){", r"""let MAP_FONT_CSS='';
(async()=>{try{const css=await (await fetch('https://fonts.googleapis.com/css2?family=Architects+Daughter&display=swap')).text();const u=(css.match(/url\((https:[^)]+)\)/)||[])[1];if(!u)return;const b=await (await fetch(u)).blob();const d=await new Promise(r=>{const fr=new FileReader();fr.onload=()=>r(fr.result);fr.readAsDataURL(b);});MAP_FONT_CSS=`@font-face{font-family:'Architects Daughter';src:url(${d});}`;}catch(e){}})();
function mapClone(){const c=document.getElementById('vsmSvg').cloneNode(true);c.querySelectorAll('.sel').forEach(e=>e.remove());c.setAttribute('xmlns','http://www.w3.org/2000/svg');if(MAP_FONT_CSS){const st=document.createElementNS('http://www.w3.org/2000/svg','style');st.textContent=MAP_FONT_CSS;c.insertBefore(st,c.firstChild);}return c;}
function exportSVG(){""")
rep("""function exportSVG(){const t=document.getElementById('map-title').value;const c=document.getElementById('vsmSvg').cloneNode(true);c.querySelectorAll('.sel').forEach(e=>e.remove());c.setAttribute('xmlns','http://www.w3.org/2000/svg');""",
    """function exportSVG(){const t=document.getElementById('map-title').value;const c=mapClone();""")
rep("""function exportPNG(){const t=document.getElementById('map-title').value;const cl=document.getElementById('vsmSvg').cloneNode(true);cl.querySelectorAll('.sel').forEach(e=>e.remove());""",
    """function exportPNG(){const t=document.getElementById('map-title').value;const cl=mapClone();""")

open(P, 'w', encoding='utf-8').write(s)
print('ok', len(s))
