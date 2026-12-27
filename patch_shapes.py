import io
p = r'VSM Studio/index.html'
s = io.open(p, encoding='utf-8').read()

start = s.index('const SHAPES = {')
end = s.index('const INK=', start)

new_shapes = r'''const MAPS='Georgia, "Times New Roman", serif'; // book label/data text — italic serif
const MAPN="'Barlow Condensed',sans-serif";     // book names — condensed caps
const selR=n=>`<rect class="sel" x="${n.x-3}" y="${n.y-3}" width="${n.w+6}" height="${n.h+6}" rx="4" fill="none" stroke="#E6BF3A" stroke-width="2" stroke-dasharray="5,3"/>`;
const inkTx=(x,y,t,fs=9,anchor='middle')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="${MAPS}" font-style="italic" font-size="${fs}" fill="#1A1A1A">${t}</text>`;

const SHAPES = {

// FACTORY / SUPPLIER — box with sawtooth peaks across the top (LtS factory silhouette)
factory:{name:'Factory',w:110,h:75,cat:'mat',
  icon:`<path d="M4,28 L4,12 L9,6 L14,12 L19,6 L24,12 L29,6 L34,12 L38,6 L38,12 L38,28 Z" fill="white" stroke="#333" stroke-width="1.5"/>`,
  render(n){const pk=4,pw=n.w/pk;let jag=`M${n.x},${n.y+n.h} L${n.x},${n.y+16}`;
    for(let i=0;i<pk;i++) jag+=` L${(n.x+i*pw+pw/2).toFixed(1)},${n.y+6} L${(n.x+(i+1)*pw).toFixed(1)},${n.y+16}`;
    jag+=` L${n.x+n.w},${n.y+n.h} Z`;
    const nm=n.d.name||n.label||'', nfs=nm.length>16?10.5:12.5;
    return`<path d="${jag}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
${inkTx(n.x+n.w/2,n.y+40,nm,nfs)}
${inkTx(n.x+n.w/2,n.y+55,n.d.detail||'',9)}
${inkTx(n.x+n.w/2,n.y+68,n.d.detail2||'',9)}`+selR(n);}
},

// PROCESS BOX — rect + operator person icon + attached data box (LtS)
process:{name:'Process',w:140,h:132,cat:'mat',
  icon:`<rect x="2" y="2" width="38" height="22" rx="1" fill="white" stroke="#333" stroke-width="1.5"/><circle cx="9" cy="27" r="2.5" fill="none" stroke="#333" stroke-width="1.2"/><path d="M5,32 a4.5,4.5 0 0 1 8,0" fill="none" stroke="#333" stroke-width="1.2"/>`,
  render(n){
    const ct=parseFloat(n.d.ct)||0, takt=meta.taktTime||60;
    const isB=ct>takt, isW=ct>takt*.85&&!isB;
    const bc=isB?'#E63329':isW?'#F07D26':'#1A1A1A';
    const ops=parseInt(n.d.operators)||1;
    const boxH=n.h-68, dbY=n.y+boxH;
    const px=n.x+16, py=n.y+boxH-14;
    const opGlyph=`<circle cx="${px}" cy="${py}" r="4" fill="none" stroke="#1A1A1A" stroke-width="1.4"/>
<path d="M${px-8},${py+11} a8,8 0 0 1 16,0" fill="none" stroke="#1A1A1A" stroke-width="1.4"/>
<text x="${px+13}" y="${py+10}" font-family="${MAPS}" font-style="italic" font-size="10" fill="#1A1A1A">${ops}</text>`;
    const rows=[
      n.d.ct!==''&&n.d.ct!==undefined?`C/T = ${n.d.ct} sec${n.d.work?' · Σ '+n.d.work+'s':''}`:null,
      n.d.co!==''&&n.d.co!==undefined?`C/O = ${n.d.co}`:null,
      n.d.uptime!==''&&n.d.uptime!==undefined?`Uptime = ${n.d.uptime}%`:null,
      n.d.shifts?`${n.d.shifts} Shifts`:null,
      n.d.avail?`${n.d.avail} sec. avail.`:null,
      n.d.epe?`EPE = ${n.d.epe}`:null,
    ].filter(Boolean).slice(0,6);
    const rh=68/Math.max(rows.length,1);
    let db=`<rect x="${n.x}" y="${dbY}" width="${n.w}" height="68" fill="white" stroke="#1A1A1A" stroke-width="1.4"/>`;
    for(let i=1;i<rows.length;i++) db+=`<line x1="${n.x}" y1="${dbY+i*rh}" x2="${n.x+n.w}" y2="${dbY+i*rh}" stroke="#BBB" stroke-width=".7"/>`;
    rows.forEach((r,i)=>{db+=`<text x="${n.x+5}" y="${dbY+i*rh+rh*0.72}" font-family="${MAPS}" font-style="italic" font-size="${r.length>26?7.5:9}" fill="#1A1A1A">${r}</text>`;});
    return`<rect x="${n.x}" y="${n.y}" width="${n.w}" height="${boxH}" fill="white" stroke="${bc}" stroke-width="${isB?2.5:1.8}" class="node-body"/>
<text x="${n.x+n.w/2}" y="${n.y+20}" text-anchor="middle" font-family="${MAPN}" font-size="13" font-weight="800" fill="#1A1A1A">${n.label}</text>
${inkTx(n.x+n.w/2,n.y+34,n.d.machine||'',9)}
${opGlyph}
${db}`+selR(n);
  }
},

// INVENTORY TRIANGLE — white triangle, I-beam, qty+days below (LtS)
inventory:{name:'Inventory',w:88,h:84,cat:'mat',
  icon:`<path d="M21,3 L37,27 L5,27 Z" fill="white" stroke="#333" stroke-width="1.5"/><line x1="14" y1="16" x2="28" y2="16" stroke="#333" stroke-width="1.4"/><line x1="21" y1="10" x2="21" y2="22" stroke="#333" stroke-width="1.4"/><line x1="14" y1="22" x2="28" y2="22" stroke="#333" stroke-width="1.4"/>`,
  render(n){const tw=n.w-8,th=n.h-28,tx=n.x+4,ty=n.y;
    const q1=n.d.qtyL?`${n.d.qtyL} L`:'', q2=n.d.qtyR?`${n.d.qtyR} R`:'';
    return`<path d="M${tx+tw/2},${ty+2} L${tx+tw-2},${ty+th} L${tx+2},${ty+th} Z" fill="white" stroke="#1A1A1A" stroke-width="2" class="node-body"/>
<line x1="${tx+tw/2-9}" y1="${ty+th*0.38}" x2="${tx+tw/2+9}" y2="${ty+th*0.38}" stroke="#1A1A1A" stroke-width="1.5"/>
<line x1="${tx+tw/2}" y1="${ty+th*0.38}" x2="${tx+tw/2}" y2="${ty+th*0.72}" stroke="#1A1A1A" stroke-width="1.5"/>
<line x1="${tx+tw/2-9}" y1="${ty+th*0.72}" x2="${tx+tw/2+9}" y2="${ty+th*0.72}" stroke="#1A1A1A" stroke-width="1.5"/>
${n.d.qty?inkTx(tx+tw/2,ty+th+12,n.d.qty,9):''}
${q1?inkTx(tx+tw/2,ty+th+(n.d.qty?23:12),q1,8.5):''}
${q2?inkTx(tx+tw/2,ty+th+(n.d.qty?34:23),q2,8.5):''}
<text x="${tx+tw/2}" y="${ty+th+44}" text-anchor="middle" font-family="${MAPN}" font-size="9.5" font-weight="700" fill="#1A1A1A">${n.d.days?n.d.days+' days':''}</text>`+selR(n);
  }
},

// PRODUCTION CONTROL — box + MRP/IT sub-box bottom-left (LtS glossary)
prodctrl:{name:'Prod. Control',w:130,h:65,cat:'mat',
  icon:`<rect x="2" y="3" width="38" height="24" fill="white" stroke="#333" stroke-width="1.5"/><rect x="6" y="15" width="12" height="10" fill="white" stroke="#333" stroke-width="1.2"/>`,
  render(n){return`<rect x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
<text x="${n.x+n.w/2}" y="${n.y+18}" text-anchor="middle" font-family="${MAPN}" font-size="11" font-weight="800" fill="#1A1A1A">${n.label||'PRODUCTION CONTROL'}</text>
${n.d.system?`<rect x="${n.x+8}" y="${n.y+n.h-26}" width="34" height="18" fill="white" stroke="#1A1A1A" stroke-width="1.2"/>
<text x="${n.x+25}" y="${n.y+n.h-13}" text-anchor="middle" font-family="${MAPN}" font-size="9" font-weight="700" fill="#1A1A1A">${n.d.system}</text>`:''}
${inkTx(n.x+n.w/2+10,n.y+36,n.d.detail||'',8.5)}
${inkTx(n.x+n.w/2+10,n.y+50,n.d.detail2||'',8.5)}`+selR(n);
  }
},

// SUPERMARKET — open bracket, open side faces the supplying process (LtS)
supermarket:{name:'Supermarket',w:105,h:78,cat:'mat',
  icon:`<path d="M30,4 v24 M30,10 H10 M30,16 H10 M30,22 H10" fill="none" stroke="#333" stroke-width="1.6"/>`,
  render(n){const sx=n.x,sy=n.y,sw=n.w,sh=40;
    let shelves='';
    for(let i=0;i<3;i++) shelves+=`<line x1="${sx}" y1="${sy+sh*(i+1)/4}" x2="${sx+sw-14}" y2="${sy+sh*(i+1)/4}" stroke="#1A1A1A" stroke-width="1.6"/>`;
    return`<line x1="${sx+sw-14}" y1="${sy+sh/4}" x2="${sx+sw-14}" y2="${sy+sh}" stroke="#1A1A1A" stroke-width="2" class="node-body"/>
${shelves}
<text x="${sx+sw/2}" y="${sy+sh+16}" text-anchor="middle" font-family="${MAPN}" font-size="10" font-weight="800" fill="#1A1A1A">SUPERMARKET</text>
${inkTx(sx+sw/2,sy+sh+30,(n.d.qtyL?n.d.qtyL+'L / '+n.d.qtyR+'R':(n.d.qty||'?')+' pcs')+(n.d.days?' · '+n.d.days+'d':''),8.5)}`+selR(n);
  }
},

// SHIPPING — plain box, caps name + italic detail (LtS)
shipping:{name:'Shipping',w:110,h:60,cat:'mat',
  icon:`<rect x="2" y="4" width="38" height="22" fill="white" stroke="#333" stroke-width="1.5"/>`,
  render(n){return`<rect x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
<text x="${n.x+n.w/2}" y="${n.y+22}" text-anchor="middle" font-family="${MAPN}" font-size="13" font-weight="800" fill="#1A1A1A">${n.label||'SHIPPING'}</text>
${inkTx(n.x+n.w/2,n.y+40,n.d.detail||'Staging',9.5)}
${inkTx(n.x+n.w/2,n.y+53,n.d.detail2||'',9)}`+selR(n);
  }
},

// TRUCK — side-view truck, frequency inside the box body (LtS glossary)
truck:{name:'Truck',w:88,h:56,cat:'mat',
  icon:`<rect x="2" y="6" width="24" height="16" fill="white" stroke="#333" stroke-width="1.4"/><path d="M26,10 h8 l4,5 v7 h-12 Z" fill="white" stroke="#333" stroke-width="1.4"/><circle cx="9" cy="24" r="3.5" fill="#333"/><circle cx="30" cy="24" r="3.5" fill="#333"/>`,
  render(n){const bw=n.w*0.62, bh=n.h*0.55;
    return`<rect x="${n.x}" y="${n.y+8}" width="${bw}" height="${bh}" fill="white" stroke="#1A1A1A" stroke-width="1.6" class="node-body"/>
<path d="M${n.x+bw},${n.y+14} L${n.x+bw+14},${n.y+14} L${n.x+n.w},${n.y+22} L${n.x+n.w},${n.y+8+bh} L${n.x+bw},${n.y+8+bh} Z" fill="white" stroke="#1A1A1A" stroke-width="1.6"/>
<circle cx="${n.x+12}" cy="${n.y+12+bh}" r="5" fill="#1A1A1A"/>
<circle cx="${n.x+n.w-12}" cy="${n.y+12+bh}" r="5" fill="#1A1A1A"/>
${inkTx(n.x+bw/2,n.y+8+bh/2+3,n.d.detail||n.label||'',8.5)}`+selR(n);
  }
},

// KANBAN CARD — dog-eared card, hatched when withdrawal type (LtS)
kanban:{name:'Kanban Card',w:90,h:52,cat:'sym',
  icon:`<path d="M4,6 h26 l8,8 v14 h-34 Z M30,6 v8 h8" fill="white" stroke="#333" stroke-width="1.5"/>`,
  render(n){const w=(n.d.type||'').toLowerCase().includes('withdraw');
    let hatch='';
    if(w) for(let i=0;i<5;i++) hatch+=`<line x1="${n.x+4+i*16}" y1="${n.y+n.h-4}" x2="${n.x+16+i*16}" y2="${n.y+4}" stroke="#1A1A1A" stroke-width="1"/>`;
    return`<path d="M${n.x},${n.y} L${n.x+n.w-10},${n.y} L${n.x+n.w},${n.y+10} L${n.x+n.w},${n.y+n.h} L${n.x},${n.y+n.h} Z M${n.x+n.w-10},${n.y} L${n.x+n.w-10},${n.y+10} L${n.x+n.w},${n.y+10}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
${hatch}
${inkTx(n.x+n.w/2,n.y+20,n.d.qty||'20',13)}
${inkTx(n.x+n.w/2,n.y+34,n.d.type||'Production',8.5)}
${inkTx(n.x+n.w/2,n.y+46,n.d.part||'',8)}`+selR(n);
  }
},

// HEIJUNKA — box with OXOX marking (LtS)
heijunka:{name:'OXOX / Heijunka',w:100,h:55,cat:'sym',
  icon:`<rect x="2" y="6" width="38" height="20" fill="white" stroke="#333" stroke-width="1.5"/><text x="21" y="20" text-anchor="middle" font-size="10" font-family="Georgia,serif" font-weight="700">OXOX</text>`,
  render(n){return`<rect x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h-12}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
<text x="${n.x+n.w/2}" y="${n.y+30}" text-anchor="middle" font-family="${MAPN}" font-size="17" font-weight="900" fill="#1A1A1A">${n.label||'OXOX'}</text>
${inkTx(n.x+n.w/2,n.y+n.h+2,n.d.pitch||'',8.5)}`+selR(n);
  }
},

// FIFO LANE — "FIFO ->" between two rules, max noted (LtS)
fifo:{name:'FIFO Lane',w:110,h:48,cat:'sym',
  icon:`<line x1="2" y1="10" x2="40" y2="10" stroke="#333" stroke-width="1.5"/><line x1="2" y1="24" x2="40" y2="24" stroke="#333" stroke-width="1.5"/><text x="21" y="20" text-anchor="middle" font-size="7.5" font-family="Georgia,serif" font-style="italic">FIFO</text>`,
  render(n){return`<line x1="${n.x}" y1="${n.y+10}" x2="${n.x+n.w}" y2="${n.y+10}" stroke="#1A1A1A" stroke-width="1.6" class="node-body"/>
<line x1="${n.x}" y1="${n.y+30}" x2="${n.x+n.w}" y2="${n.y+30}" stroke="#1A1A1A" stroke-width="1.6"/>
<text x="${n.x+n.w/2}" y="${n.y+26}" text-anchor="middle" font-family="${MAPN}" font-size="11" font-weight="800" fill="#1A1A1A">FIFO →</text>
${inkTx(n.x+n.w/2,n.y+44,'max. '+(n.d.max||'?')+' pcs',8.5)}`+selR(n);
  }
},

// INFO BOX — small bordered label box (LtS label form)
infobox:{name:'Info Box',w:90,h:42,cat:'inf',
  icon:`<rect x="4" y="8" width="34" height="16" fill="white" stroke="#333" stroke-width="1.5"/>`,
  render(n){return`<rect x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" fill="white" stroke="#1A1A1A" stroke-width="1.5" class="node-body"/>
${inkTx(n.x+n.w/2,n.y+18,n.label,10)}
${inkTx(n.x+n.w/2,n.y+32,n.d.detail||'',8.5)}`+selR(n);
  }
},

// SIGNAL KANBAN — inverted triangle (LtS)
signal:{name:'Signal Kanban',w:70,h:66,cat:'sym',
  icon:`<path d="M5,6 L37,6 L21,28 Z" fill="white" stroke="#333" stroke-width="1.8"/>`,
  render(n){const tw=n.w-8,th=n.h-26,tx=n.x+4,ty=n.y;
    return`<path d="M${tx+2},${ty+4} L${tx+tw-2},${ty+4} L${tx+tw/2},${ty+th} Z" fill="white" stroke="#1A1A1A" stroke-width="2" class="node-body"/>
${inkTx(tx+tw/2,ty+th*0.45,n.label||'',9)}
${inkTx(tx+tw/2,ty+th+16,n.d.detail||'signal kanban',8)}`+selR(n);
  }
},

// KANBAN POST — open-top box on a stand (LtS)
kanbanpost:{name:'Kanban Post',w:96,h:62,cat:'sym',
  icon:`<path d="M8,4 v14 h26 v-14 M21,18 v10 M14,28 h14" fill="none" stroke="#333" stroke-width="1.5"/>`,
  render(n){const bw=n.w*0.55, bx=n.x+(n.w-bw)/2;
    return`<path d="M${bx},${n.y+2} L${bx},${n.y+24} L${bx+bw},${n.y+24} L${bx+bw},${n.y+2}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
<line x1="${n.x+n.w/2}" y1="${n.y+24}" x2="${n.x+n.w/2}" y2="${n.y+44}" stroke="#1A1A1A" stroke-width="1.8"/>
<line x1="${n.x+n.w/2-12}" y1="${n.y+44}" x2="${n.x+n.w/2+12}" y2="${n.y+44}" stroke="#1A1A1A" stroke-width="1.8"/>
${inkTx(n.x+n.w/2,n.y+58,n.d.detail||'kanban post',8)}`+selR(n);
  }
},

// SAFETY STOCK — vertical stack of cells (LtS buffer symbol)
safetystock:{name:'Safety Stock',w:88,h:84,cat:'mat',
  icon:`<rect x="14" y="4" width="14" height="26" fill="white" stroke="#333" stroke-width="1.5"/><line x1="14" y1="12" x2="28" y2="12" stroke="#333" stroke-width="1.2"/><line x1="14" y1="21" x2="28" y2="21" stroke="#333" stroke-width="1.2"/>`,
  render(n){const cw=34, cx=n.x+(n.w-cw)/2, ch=(n.h-30)/3;
    return`<rect x="${cx}" y="${n.y}" width="${cw}" height="${ch*3}" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
<line x1="${cx}" y1="${n.y+ch}" x2="${cx+cw}" y2="${n.y+ch}" stroke="#1A1A1A" stroke-width="1.4"/>
<line x1="${cx}" y1="${n.y+ch*2}" x2="${cx+cw}" y2="${n.y+ch*2}" stroke="#1A1A1A" stroke-width="1.4"/>
${inkTx(n.x+n.w/2,n.y+ch*3+14,'buffer / safety stock',8)}
${inkTx(n.x+n.w/2,n.y+ch*3+26,(n.d.qty||'?')+' pcs'+(n.d.days?' · '+n.d.days+'d':''),8.5)}`+selR(n);
  }
},

// SEQUENCED PULL — ball in lane (LtS)
seqpull:{name:'Sequenced Pull',w:72,h:56,cat:'sym',
  icon:`<circle cx="14" cy="16" r="9" fill="white" stroke="#333" stroke-width="1.5"/><circle cx="14" cy="16" r="4" fill="#333"/><circle cx="32" cy="16" r="9" fill="white" stroke="#333" stroke-width="1.5"/>`,
  render(n){return`<circle cx="${n.x+14}" cy="${n.y+16}" r="12" fill="white" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
<circle cx="${n.x+14}" cy="${n.y+16}" r="5" fill="#1A1A1A"/>
${inkTx(n.x+n.w/2,n.y+42,n.d.detail||'sequenced pull',8)}`+selR(n);
  }
},

// GO SEE — eyeglasses (LtS gemba icon)
gosee:{name:'Go See',w:80,h:48,cat:'sym',
  icon:`<circle cx="13" cy="18" r="6" fill="none" stroke="#333" stroke-width="1.5"/><circle cx="29" cy="18" r="6" fill="none" stroke="#333" stroke-width="1.5"/><path d="M19,17 h4 M7,15 L3,8 M35,15 L39,8" fill="none" stroke="#333" stroke-width="1.5"/>`,
  render(n){const cy=n.y+16;
    return`<circle cx="${n.x+18}" cy="${cy}" r="9" fill="none" stroke="#1A1A1A" stroke-width="1.8" class="node-body"/>
<circle cx="${n.x+42}" cy="${cy}" r="9" fill="none" stroke="#1A1A1A" stroke-width="1.8"/>
<path d="M${n.x+27},${cy-1} h6 M${n.x+9},${cy-3} L${n.x+3},${cy-11} M${n.x+51},${cy-3} L${n.x+57},${cy-11}" fill="none" stroke="#1A1A1A" stroke-width="1.8"/>
${inkTx(n.x+30,n.y+42,n.d.detail||'go see',8)}`+selR(n);
  }
},

// DATA BOX — ruled box, italic rows (LtS)
databox:{name:'Data Box',w:120,h:70,cat:'inf',
  icon:`<rect x="4" y="5" width="34" height="22" fill="white" stroke="#333" stroke-width="1.5"/><line x1="4" y1="12" x2="38" y2="12" stroke="#999" stroke-width="1"/><line x1="4" y1="19" x2="38" y2="19" stroke="#999" stroke-width="1"/>`,
  render(n){const rows=[n.d.r1,n.d.r2,n.d.r3,n.d.r4].filter(Boolean).slice(0,4);
    let s=`<rect x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" fill="white" stroke="#1A1A1A" stroke-width="1.6" class="node-body"/>`;
    for(let i=1;i<4;i++) s+=`<line x1="${n.x}" y1="${n.y+i*n.h/4}" x2="${n.x+n.w}" y2="${n.y+i*n.h/4}" stroke="#BBB" stroke-width=".7"/>`;
    rows.forEach((r,i)=>{s+=`<text x="${n.x+6}" y="${n.y+i*n.h/4+n.h/8+3}" font-family="${MAPS}" font-style="italic" font-size="${r.length>22?7.5:9}" fill="#1A1A1A">${r}</text>`;});
    return s+selR(n);
  }
},
};

'''
s = s[:start] + new_shapes + s[end:]
io.open(p, 'w', encoding='utf-8').write(s)
print('shapes rewritten:', end-start, '->', len(new_shapes))
