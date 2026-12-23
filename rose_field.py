"""
A field of red roses that never has to be picked.

Run:   pip install streamlit
       streamlit run rose_field.py
"""
import json
import streamlit as st

# ---- change the words here ----
NAME = "ma Thiri"
SUB = "here are the roses for you"
MSG = "May your new year bloom gently, full of good health, easy laughter and every happiness you wish for."

st.set_page_config(page_title="Happy birthday, ma Thiri", page_icon="🌹", layout="wide")
st.markdown(
    """<style>
header[data-testid="stHeader"], [data-testid="stToolbar"], footer {display:none}
.stApp {background:#10062a}
.block-container, [data-testid="stMainBlockContainer"] {padding:0; max-width:100%}
[data-testid="stVerticalBlock"] {gap:0}
[data-testid="stElementContainer"]:has(style) {display:none}
iframe {display:block; width:100%; height:100vh !important; height:100dvh !important; border:0}
</style>""",
    unsafe_allow_html=True,
)


def js(s: str) -> str:
    return json.dumps(s).replace("</", "<\\/")


HTML = r"""
<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;1,9..144,300&family=Jost:wght@300;400&display=swap" rel="stylesheet">
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#10062a}
canvas{display:block;width:100%;height:100%}
#ov{position:absolute;top:10%;left:0;width:100%;text-align:center;pointer-events:none;padding:0 7%;box-sizing:border-box;color:#fff5ec;text-shadow:0 2px 18px rgba(30,0,30,.75)}
.rv{opacity:0;animation:rise 1.8s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes rise{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
#e{margin:0;font:italic 300 clamp(22px,3.2vw,40px)/1.2 'Fraunces',Georgia,serif;animation-delay:4.2s}
#n{margin:.04em 0 .12em;font:300 clamp(60px,10vw,132px)/1 'Fraunces',Georgia,serif;letter-spacing:-.025em;font-variation-settings:'opsz' 144;animation-delay:4.7s}
#s{margin:0;font:300 clamp(17px,2vw,25px)/1.4 'Jost',sans-serif;letter-spacing:.06em;color:#ffdcae;animation-delay:5.4s}
#m{text-wrap:balance;margin:1.1em auto 0;max-width:32em;font:300 clamp(14px,1.45vw,18px)/1.65 'Jost',sans-serif;animation-delay:6.2s}
#hint{position:absolute;bottom:8px;width:100%;text-align:center;font:300 13px 'Jost',sans-serif;color:#ffe6df;pointer-events:none;text-shadow:0 1px 6px #000;animation-delay:9s}
#song{pointer-events:auto;cursor:pointer;margin-top:4px;padding:.55em 1.4em;border:1px solid #ffdcae;border-radius:99px;background:rgba(40,8,45,.55);color:#fff5ec;font:400 15px 'Jost',sans-serif}
#song:hover{background:rgba(120,30,70,.7)}
@media (prefers-reduced-motion:reduce){.rv{animation:none;opacity:1}}
</style></head><body>
<canvas id="c"></canvas>
<div id="ov"><p id="e" class="rv">Happy birthday to you,</p><h1 id="n" class="rv"></h1><p id="s" class="rv"></p><p id="m" class="rv"></p><div class="rv" style="animation-delay:7s"><button id="song" type="button">♪ Play the birthday song</button></div></div>
<div id="hint" class="rv">tap the cake to make a wish, or anywhere to bloom the roses</div>
<script>
const NAME=__NAME__, MSG=__MSG__, SUB=__SUB__;
document.getElementById('n').textContent=NAME; document.getElementById('s').textContent=SUB; document.getElementById('m').textContent=MSG;
const cv=document.getElementById('c'), ctx=cv.getContext('2d'), TAU=Math.PI*2;
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
const ease=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
let seed=1; const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
let W,H,DPR,hz,bg,fog,sunG,vig,roses=[],pet=[],flies=[],mx=0,tmx=0,gust=0,last=0,rip=[],nextRip=9,bal=[],con=[],popped=0;

/* ---------- one petal outline, extends along +y from the flower's heart ---------- */
function petalPath(g,r,w,k){
  g.beginPath(); g.moveTo(0,0);
  g.bezierCurveTo(-w*1.05,r*.12,-w*1.3,r*.8,-w*.45,r*.99);
  g.quadraticCurveTo(0,r*(1.02+.07*(1-k)),w*.45,r*.99);
  g.bezierCurveTo(w*1.3,r*.8,w*1.05,r*.12,0,0); g.closePath();
}

/* ---------- a rose bloom: petals laid on the golden angle, outer to inner ---------- */
function makeRose(S,hue,N,Rf,sd,b){
  seed=sd; const c=document.createElement('canvas'); c.width=c.height=S;
  const g=c.getContext('2d'); g.translate(S/2,S/2);
  const R=S*.46*Rf, GA=2.39996, sa=clamp(1-b*1.8,0,1);
  if(sa>0){g.save();g.globalAlpha=sa;                                    /* green sepals hug the bud */
    for(let i=0;i<5;i++){g.save();g.rotate(i*TAU/5+.3);
      const sl=R*.62,sw=R*.17,sg=g.createLinearGradient(0,0,0,sl);sg.addColorStop(0,'#17381a');sg.addColorStop(1,'#4f8a35');
      g.fillStyle=sg;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-sw*1.6,sl*.45,0,sl);g.quadraticCurveTo(sw*1.6,sl*.45,0,0);g.fill();g.restore();}
    g.restore();}
  for(let n=N;n>=1;n--){
    const k=n/N, o=clamp((b-(1-k)*.55)/.45,0,1), so=o*o*(3-2*o);       /* outer petals open first */
    const ro=R*(.16+.84*Math.pow(k,.7))*(1+(rnd()-.5)*.1), rc=R*(.12+.32*k), r=rc+(ro-rc)*so;
    const wo=ro*(.6+.42*k)*(1+(rnd()-.5)*.12), w=rc*1.05+(wo-rc*1.05)*so, a=n*GA+(rnd()-.5)*.12, L=(.8+.4*k)*(.72+.28*so);
    g.save(); g.rotate(a);
    g.shadowColor='rgba(25,0,6,.65)'; g.shadowBlur=S*.03;          /* petals shade the ones below */
    const f=g.createLinearGradient(0,0,0,r);
    f.addColorStop(0,`hsl(${hue},92%,${9*L}%)`); f.addColorStop(.4,`hsl(${hue},90%,${20*L}%)`);
    f.addColorStop(.85,`hsl(${hue+3},86%,${34*L}%)`); f.addColorStop(1,`hsl(${hue+6},84%,${46*L}%)`);
    petalPath(g,r,w,k); g.fillStyle=f; g.fill(); g.shadowBlur=0;
    const h=g.createRadialGradient(0,r*.97,0,0,r*.97,w*1.1);        /* velvet sheen on the lip */
    h.addColorStop(0,'rgba(255,110,100,.42)'); h.addColorStop(1,'rgba(255,60,60,0)');
    g.fillStyle=h; g.fill();
    g.lineWidth=S*.0025; g.strokeStyle='rgba(30,0,6,.22)';           /* veins */
    for(let v=-1;v<=1;v++){g.beginPath();g.moveTo(0,r*.1);g.quadraticCurveTo(v*w*.45,r*.5,v*w*.6,r*.93);g.stroke();}
    g.strokeStyle='rgba(255,170,160,.28)'; g.lineWidth=S*.004; petalPath(g,r,w,k); g.stroke();
    g.restore();
  }
  g.globalCompositeOperation='source-atop';
  let d=g.createRadialGradient(0,0,0,0,0,R*.5);                      /* deep heart */
  d.addColorStop(0,'rgba(12,0,3,.6)'); d.addColorStop(1,'rgba(12,0,3,0)');
  g.fillStyle=d; g.fillRect(-S/2,-S/2,S,S);
  d=g.createRadialGradient(-R*.35,-R*.4,0,-R*.35,-R*.4,R*1.1);       /* soft sun from upper left */
  d.addColorStop(0,'rgba(255,200,190,.22)'); d.addColorStop(1,'rgba(255,200,190,0)');
  g.fillStyle=d; g.fillRect(-S/2,-S/2,S,S);
  return c;
}
function makeLeaf(l){
  const c=document.createElement('canvas'); c.width=256; c.height=128; const g=c.getContext('2d'); g.translate(8,64);
  g.beginPath(); g.moveTo(0,0); g.bezierCurveTo(50,-62,170,-52,240,0); g.bezierCurveTo(170,52,50,62,0,0);
  const f=g.createLinearGradient(0,-50,0,50); f.addColorStop(0,`hsl(108,55%,${l+10}%)`); f.addColorStop(1,`hsl(128,60%,${l-8}%)`);
  g.fillStyle=f; g.fill(); g.strokeStyle='rgba(190,235,150,.45)'; g.lineWidth=3;
  g.beginPath(); g.moveTo(0,0); g.lineTo(225,0); g.stroke(); g.lineWidth=1.5;
  for(let i=1;i<6;i++){const x=i*36; g.beginPath(); g.moveTo(x,0); g.lineTo(x+26,-24+i*2); g.moveTo(x,0); g.lineTo(x+26,24-i*2); g.stroke();}
  return c;
}
/* every variety is pre-painted at 12 stages of blooming, bud -> fully open */
const F=12, SZ=256, VAR=[[352,48,3],[357,44,9],[348,50,21]];
const sprites=VAR.map(([h,n,sd])=>[...Array(F)].map((_,i)=>makeRose(SZ,h,n,1,sd,i/(F-1))));
const leaves=[makeLeaf(24),makeLeaf(32)];
const petalSp=(()=>{const c=document.createElement('canvas');c.width=64;c.height=96;const g=c.getContext('2d');g.translate(32,8);
  petalPath(g,82,22,.5);const f=g.createLinearGradient(0,0,0,82);f.addColorStop(0,'#5a0410');f.addColorStop(.6,'#b3101f');f.addColorStop(1,'#e22d3b');
  g.fillStyle=f;g.fill();return c;})();
const glow=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');
  const f=g.createRadialGradient(32,32,0,32,32,32);f.addColorStop(0,'rgba(255,235,170,1)');f.addColorStop(.25,'rgba(255,200,110,.45)');f.addColorStop(1,'rgba(255,170,80,0)');
  g.fillStyle=f;g.fillRect(0,0,64,64);return c;})();

/* ---------- dusk sky, sun, stars, hills (painted once) ---------- */
function buildBG(){
  bg=document.createElement('canvas'); bg.width=W*DPR; bg.height=H*DPR; const g=bg.getContext('2d'); g.scale(DPR,DPR);
  let s=g.createLinearGradient(0,0,0,hz+20);
  [[0,'#10062a'],[.35,'#3b1352'],[.62,'#9a2f5a'],[.85,'#f0705e'],[1,'#ffc58a']].forEach(a=>s.addColorStop(a[0],a[1]));
  g.fillStyle=s; g.fillRect(0,0,W,H); seed=5;
  for(let i=0;i<150;i++){const y=rnd()*hz*.8; g.fillStyle=`rgba(255,240,230,${(.15+rnd()*.6)*(1-y/hz)})`; g.beginPath(); g.arc(rnd()*W,y,rnd()*1.3+.2,0,TAU); g.fill();}
  const sx=W*.68, sy=hz-H*.02, sg=g.createRadialGradient(sx,sy,0,sx,sy,H*.55);
  sg.addColorStop(0,'rgba(255,235,180,.95)'); sg.addColorStop(.12,'rgba(255,170,110,.5)'); sg.addColorStop(1,'rgba(255,120,100,0)');
  g.fillStyle=sg; g.fillRect(0,0,W,H);
  g.fillStyle='#ffe9b8'; g.beginPath(); g.arc(sx,sy,H*.045,0,TAU); g.fill();
  ['#6a2754','#44194a','#26102f'].forEach((col,i)=>{
    const base=hz-H*(.05-i*.017), amp=H*(.04-i*.008), p=i*2.1;
    g.fillStyle=col; g.beginPath(); g.moveTo(0,hz+6);
    for(let x=0;x<=W;x+=6) g.lineTo(x,base-amp*(Math.sin(x*.004+p)+.5*Math.sin(x*.011+p*2)));
    g.lineTo(W,hz+6); g.fill();
  });
  const gr=g.createLinearGradient(0,hz,0,H); gr.addColorStop(0,'#2a1530'); gr.addColorStop(1,'#07160b');
  g.fillStyle=gr; g.fillRect(0,hz,W,H-hz);
}

/* ---------- the field: rows from the horizon to your feet ---------- */
function layout(){
  seed=77; roses=[]; const ROWS=15;
  for(let r=0;r<ROWS;r++){
    const t=r/(ROWS-1), d=Math.pow(t,1.7), y=hz+H*.035+d*H*.5, head=H*(.03+.095*d), sp=head*.78, n=Math.ceil(W/sp)+3;
    for(let i=0;i<n;i++){
      const x=(i-1.5)*sp+(rnd()-.5)*sp*.7+(r%2)*sp*.4;
      roses.push({r,d,x,y:y+(rnd()-.5)*head*.25,head:head*(.85+rnd()*.35),v:(rnd()*3)|0,rot:(rnd()-.5),ph:rnd()*TAU,sh:.85+rnd()*.3,delay:Math.abs(x-W/2)/W*1.8+r*.07,lf:rnd()<.5?0:1});
    }
  }
  pet=[...Array(20)].map(()=>({x:rnd()*W,y:rnd()*H,vy:25+rnd()*35,s:.25+rnd()*.35,ph:rnd()*TAU,rot:rnd()*TAU,vr:(rnd()-.5)*2.5}));
  flies=[...Array(20)].map(()=>({x:rnd()*W,y:hz+rnd()*H*.5,ph:rnd()*TAU,s:10+rnd()*20}));
  bal=[...Array(8)].map((_,i)=>({x:W*(i<4?.04+i*.045:.825+(i-4)*.045),y:H*(.1+rnd()*1.2),r:20+rnd()*20,v:16+rnd()*16,ph:rnd()*TAU,c:BC[i%5]}));
  con=[...Array(50)].map(()=>({x:rnd()*W,y:rnd()*H,vx:0,vy:40,w:5+rnd()*6,h:9+rnd()*8,c:CC[(rnd()*CC.length)|0],rot:rnd()*TAU,vr:(rnd()-.5)*5,ph:rnd()*TAU}));
}
const LIVE=11; let back, prev=0;
function buildBack(){
  back=document.createElement('canvas'); back.width=W*DPR; back.height=H*DPR; const g=back.getContext('2d'); g.scale(DPR,DPR);
  let cr=0;
  for(const o of roses){
    if(o.r>=LIVE) break;
    if(o.r!==cr){g.globalCompositeOperation='source-atop'; g.fillStyle=fog; g.fillRect(0,hz-90,W,H); g.globalCompositeOperation='source-over'; cr=o.r;}
    const hd=o.head, hy=o.y-hd*1.25*o.sh;
    g.strokeStyle='#1c4620'; g.lineWidth=Math.max(1,hd*.035); g.beginPath(); g.moveTo(o.x,o.y); g.lineTo(o.x,hy); g.stroke();
    for(const a of [-1,-Math.PI+1]){g.save(); g.translate(o.x,o.y); g.rotate(a); g.drawImage(leaves[o.lf],0,-hd*.18,hd*.7,hd*.35); g.restore();}
    g.save(); g.translate(o.x,hy); g.scale(1,.9); g.rotate(o.rot); g.drawImage(sprites[o.v][F-1],-hd/2,-hd/2,hd,hd); g.restore();
  }
  g.globalCompositeOperation='source-atop'; g.globalAlpha=.22; g.fillStyle=sunG; g.fillRect(0,0,W,H);
}
function resize(){
  DPR=Math.min(devicePixelRatio||1,1); W=innerWidth; H=innerHeight; hz=H*.5;
  cv.width=W*DPR; cv.height=H*DPR; ctx.setTransform(DPR,0,0,DPR,0,0);
  buildBG(); layout();
  fog=ctx.createLinearGradient(0,hz-90,0,hz+140); fog.addColorStop(0,'rgba(255,150,140,0)'); fog.addColorStop(1,'rgba(255,150,140,.065)');
  sunG=ctx.createRadialGradient(W*.68,hz,0,W*.68,hz,H*.7); sunG.addColorStop(0,'rgba(255,190,120,.9)'); sunG.addColorStop(1,'rgba(255,120,90,0)');
  vig=ctx.createRadialGradient(W/2,H*.55,H*.45,W/2,H*.55,Math.max(W,H)*.8); vig.addColorStop(0,'rgba(8,0,10,0)'); vig.addColorStop(1,'rgba(8,0,10,.55)');
  buildBack();
  const bc=bg.getContext('2d'); bc.fillStyle=vig; bc.fillRect(0,0,W,H);
}
function leaf(v,x,y,a,len){ctx.save();ctx.translate(x,y);ctx.rotate(a);ctx.drawImage(leaves[v],0,-len*.25,len,len*.5);ctx.restore();}

function bunting(t){
  const cols=['#e9475a','#ffd9a0','#fff1e6','#f08a9b','#d9a441'], sag=Math.min(H*.06,52), s=Math.max(13,Math.min(24,W*.017));
  for(const [x0,x1] of [[0,W/2],[W/2,W]]){
    const n=Math.max(5,Math.round((x1-x0)/(s*2.3))), pt=u=>[x0+(x1-x0)*u, 4+4*sag*u*(1-u)];
    ctx.strokeStyle='rgba(255,230,200,.75)'; ctx.lineWidth=1.5; ctx.beginPath(); ctx.moveTo(x0,4); ctx.quadraticCurveTo((x0+x1)/2,4+2*sag,x1,4); ctx.stroke();
    for(let i=0;i<n;i++){const [x,y]=pt((i+.5)/n), sw=Math.sin(t*1.4+i*.7+x0)*.1;
      ctx.save(); ctx.translate(x,y); ctx.rotate(sw); ctx.fillStyle=cols[i%5];
      ctx.beginPath(); ctx.moveTo(-s*.7,0); ctx.lineTo(s*.7,0); ctx.lineTo(0,s*1.45); ctx.fill(); ctx.restore();}
  }
}
let out=-99;                                     /* when the candles were blown out */
const cakeBox=()=>{const u=Math.min(H*.2,W*.42,190); return {u,x:W/2,y:H-48};};
function cake(t){
  const e=ease(clamp((t-3.4)/1.2,0,1)); if(e<=0) return;
  const {u,x,y}=cakeBox(); ctx.save(); ctx.translate(x,y); ctx.scale(e,e);
  ctx.fillStyle='rgba(10,0,10,.45)'; ctx.beginPath(); ctx.ellipse(0,4,u*.8,u*.11,0,0,TAU); ctx.fill();
  ctx.fillStyle='#e8c27a'; ctx.beginPath(); ctx.ellipse(0,0,u*.68,u*.09,0,0,TAU); ctx.fill();
  const tier=(w,b,h,c1,c2)=>{const top=b-h, g=ctx.createLinearGradient(-w,0,w,0); g.addColorStop(0,c2); g.addColorStop(.4,c1); g.addColorStop(1,c2);
    ctx.fillStyle=g; ctx.beginPath(); ctx.ellipse(0,b,w,w*.12,0,0,Math.PI); ctx.lineTo(-w,top); ctx.lineTo(w,top); ctx.fill();
    ctx.fillStyle='#fff6ee'; ctx.beginPath(); ctx.ellipse(0,top,w,w*.13,0,0,TAU); ctx.fill();
    for(let i=0;i<9;i++){const a=Math.PI*(i+.5)/9, dx=Math.cos(a)*w*.97, dy=top+Math.sin(a)*w*.12; ctx.beginPath(); ctx.ellipse(dx,dy+u*.02,w*.07,u*(.03+.025*(i%2)),0,0,TAU); ctx.fill();}};
  tier(u*.56,-u*.03,u*.26,'#f6a5ae','#b84a62'); tier(u*.38,-u*.31,u*.21,'#ffd4d2','#cd7785');
  const lit=t-out>5;
  for(let i=0;i<5;i++){const cx=(i-2)*u*.13, base=-u*.52+(i%2?u*.02:0), h=u*.17;
    ctx.fillStyle=i%2?'#f4c66d':'#fff1d6'; ctx.fillRect(cx-u*.012,base-h,u*.024,h);
    const fy=base-h-u*.04;
    if(lit){const f=1+.14*Math.sin(t*11+i*2); ctx.globalCompositeOperation='lighter'; ctx.drawImage(glow,cx-u*.14,fy-u*.14,u*.28,u*.28); ctx.globalCompositeOperation='source-over';
      ctx.fillStyle='#ffdf7e'; ctx.beginPath(); ctx.ellipse(cx,fy,u*.018,u*.04*f,Math.sin(t*5+i)*.12,0,TAU); ctx.fill();}
    else{ctx.strokeStyle='rgba(235,225,235,.6)'; ctx.lineWidth=1.5; ctx.beginPath(); ctx.moveTo(cx,base-h); ctx.bezierCurveTo(cx-6,fy-8,cx+7,fy-18,cx+Math.sin(t*2+i)*5,fy-32); ctx.stroke();}
  }
  ctx.restore();
}

function frame(ms){
  requestAnimationFrame(frame); if(ms-prev<31) return; prev=ms;
  const t=ms/1000, dt=Math.min(.05,t-last); last=t; mx+=(tmx-mx)*.05; gust*=.97;
  if(t>nextRip){ripple(W*(.2+Math.random()*.6),H*(.62+Math.random()*.2),t); nextRip=t+8+Math.random()*3;}
  rip=rip.filter(r=>t-r.t<6);
  if(!popped&&t>4.4){popped=1; burst(0,H,1); burst(W,H,-1);}
  ctx.globalAlpha=1; ctx.globalCompositeOperation='source-over'; ctx.drawImage(bg,0,0,W,H);
  ctx.globalAlpha=clamp((t-.4)/2,0,1); ctx.drawImage(back,0,0,W,H); ctx.globalAlpha=1;
  let cr=LIVE-1;
  for(const o of roses){
    if(o.r<LIVE) continue;
    if(o.r!==cr){ctx.fillStyle=fog; ctx.fillRect(0,hz-90,W,H); cr=o.r;}        /* atmospheric haze between rows */
    const e=ease(clamp((t-.4-o.delay)/1.3,0,1)); if(e<=0) continue;
    let b=clamp((t-1.2-o.delay)/2.8,0,1); b=b*b*(3-2*b);                        /* stems rise, then the whole field opens */
    if(b>=1) b=.9+.1*Math.sin(t*.7-o.x*.004-o.r*.35);                          /* afterwards it breathes as one */
    for(const rp of rip){const ph=((t-rp.t)*380-Math.hypot(o.x-rp.x,(o.y-rp.y)*2.2))/420; if(ph>0&&ph<1) b-=.55*Math.sin(Math.PI*ph);}
    b=clamp(b,0,1);               /* roses bloom outward from the centre */
    const w=(1+gust)*(Math.sin(t*1.1+o.x*.006+o.r*.5)*.6+Math.sin(t*2.3+o.ph)*.15);
    const hd=o.head, sH=hd*1.25*o.sh*e, bx=o.x+mx*(-8-70*o.d), by=o.y;
    const hx=bx+w*hd*.12, hy=by-sH, cx=bx+w*hd*.03, cy=by-sH*.55;
    leaf(o.lf,bx,by,-1.0+w*.05,hd*.7*e); leaf(o.lf,bx,by,-Math.PI+1.0+w*.05,hd*.7*e);
    ctx.strokeStyle='#1c4620'; ctx.lineWidth=Math.max(1,hd*.035); ctx.lineCap='round';
    ctx.beginPath(); ctx.moveTo(bx,by); ctx.quadraticCurveTo(cx,cy,hx,hy); ctx.stroke();
    for(const [p,a] of [[.35,-.7],[.58,-Math.PI+.7]]){const q=1-p; leaf(1,q*q*bx+2*q*p*cx+p*p*hx,q*q*by+2*q*p*cy+p*p*hy,a+w*.08,hd*.5*e);}
    ctx.save(); ctx.translate(hx,hy); ctx.scale(1,.9); ctx.rotate(o.rot+w*.12);
    {const sz=hd*Math.min(e,1.1), fi=b*(F-1), i=Math.min(F-2,Math.floor(fi)), f=fi-i, sp=sprites[o.v];
      ctx.drawImage(sp[i],-sz/2,-sz/2,sz,sz);
      if(f>.02&&f<.98){ctx.globalAlpha=f; ctx.drawImage(sp[i+1],-sz/2,-sz/2,sz,sz); ctx.globalAlpha=1;}} ctx.restore();
  }
  ctx.globalCompositeOperation='lighter';
  for(const f of flies){                                                     /* golden fireflies */
    const x=f.x+Math.sin(t*.4+f.ph)*30, y=f.y+Math.cos(t*.5+f.ph*2)*20;
    ctx.globalAlpha=Math.max(0,Math.sin(t*1.6+f.ph))*.8; ctx.drawImage(glow,x-f.s/2,y-f.s/2,f.s,f.s);
  }
  ctx.globalCompositeOperation='source-over'; ctx.globalAlpha=.92;
  for(const p of pet){                                                       /* petals the wind lifts away */
    p.vy+=(30+p.s*60-p.vy)*dt*.9; p.y+=p.vy*dt; p.x+=(Math.sin(t*.8+p.ph)*20+18+gust*70)*dt; p.rot+=p.vr*dt;
    if(p.y>H+30){p.y=-30;p.x=Math.random()*W;} if(p.x>W+30)p.x=-30;
    ctx.save(); ctx.translate(p.x,p.y); ctx.rotate(p.rot); ctx.scale(p.s,p.s*Math.cos(t*1.3+p.ph));
    ctx.drawImage(petalSp,-32,-48); ctx.restore();
  }
  const ca=clamp((t-4.5)/2,0,1);
  for(const c of con){                                                       /* gold and blush confetti */
    c.vx+=(0-c.vx)*dt*1.2; c.vy+=(40+c.w*5-c.vy)*dt*.8; c.x+=(c.vx+Math.sin(t*1.2+c.ph)*16)*dt; c.y+=c.vy*dt; c.rot+=c.vr*dt;
    if(c.y>H+20){c.y=-20;c.x=Math.random()*W;} if(c.x<-30)c.x=W+30; if(c.x>W+30)c.x=-30;
    ctx.globalAlpha=.9*ca; ctx.save(); ctx.translate(c.x,c.y); ctx.rotate(c.rot); ctx.scale(1,Math.cos(t*3+c.ph));
    ctx.fillStyle=c.c; ctx.fillRect(-c.w/2,-c.h/2,c.w,c.h); ctx.restore();
  }
  for(const b of bal){b.y-=b.v*dt; if(b.y<-b.r*3-100){b.y=H+b.r*3+100;} ctx.globalAlpha=.94*ca; balloon(b,t);}
  ctx.globalAlpha=1;
  cake(t); bunting(t);
}
addEventListener('resize',resize);
const BC=[['#ff7d86','#a3111f'],['#ffd3d6','#e58a97'],['#ffe7a8','#c98f2a'],['#fff3e6','#d9b9a6'],['#ff5a66','#7a0a18']];
const CC=['#f6c76a','#ffe6a8','#ff8d98','#ffd3d6','#fff4ea','#d63a4d'];
function balloon(b,t){
  const x=b.x+Math.sin(t*.6+b.ph)*22, r=b.r; ctx.save(); ctx.translate(x,b.y);
  ctx.strokeStyle='rgba(255,235,220,.55)'; ctx.lineWidth=1; ctx.beginPath(); ctx.moveTo(0,r*1.18);
  ctx.bezierCurveTo(-10,r*1.18+30,12,r*1.18+60,-4+Math.sin(t+b.ph)*8,r*1.18+95); ctx.stroke();
  const g=ctx.createRadialGradient(-r*.35,-r*.4,r*.1,0,0,r*1.2); g.addColorStop(0,b.c[0]); g.addColorStop(1,b.c[1]);
  ctx.fillStyle=g; ctx.beginPath(); ctx.ellipse(0,0,r*.82,r,0,0,TAU); ctx.fill();
  ctx.fillStyle=b.c[1]; ctx.beginPath(); ctx.moveTo(0,r*.98); ctx.lineTo(-5,r*1.18); ctx.lineTo(5,r*1.18); ctx.fill();
  ctx.fillStyle='rgba(255,255,255,.5)'; ctx.beginPath(); ctx.ellipse(-r*.32,-r*.42,r*.13,r*.24,.5,0,TAU); ctx.fill(); ctx.restore();
}
function burst(x,y,dx){for(let i=0;i<16;i++){const c=con[(Math.random()*con.length)|0]; c.x=x+(Math.random()-.5)*60; c.y=y; c.vx=dx*(150+Math.random()*250)+(Math.random()-.5)*220; c.vy=-(220+Math.random()*330);}}
function ripple(x,y,t){                                                     /* a wave of blooming crosses the field */
  rip.push({x,y,t}); burst(x,y,0);
  for(let i=0;i<16;i++){const p=pet[(Math.random()*pet.length)|0]; p.x=x+(Math.random()-.5)*160; p.y=y-Math.random()*40; p.vy=-90-Math.random()*90;}
}
/* ---------- birthday song, played as a music box (no audio file needed) ---------- */
const btn=document.getElementById('song'); let ac=null, playing=false, endT, started=false;
const TUNE=[[392,.75],[392,.25],[440,1],[392,1],[523.25,1],[493.88,2],
 [392,.75],[392,.25],[440,1],[392,1],[587.33,1],[523.25,2],
 [392,.75],[392,.25],[783.99,1],[659.25,1],[523.25,1],[493.88,1],[440,2],
 [698.46,.75],[698.46,.25],[659.25,1],[523.25,1],[587.33,1],[523.25,2.5]];
function stopSong(){clearTimeout(endT); if(ac) ac.close(); ac=null; playing=false; btn.textContent='♪ Play the birthday song';}
function playSong(){
  stopSong(); const A=window.AudioContext||window.webkitAudioContext; if(!A) return;
  ac=new A(); ac.resume(); playing=started=true; btn.textContent='Stop the song';
  let at=ac.currentTime+.1; const beat=.52;
  for(let round=0;round<2;round++){
    for(const [f,d] of TUNE){
      for(const [m,v] of [[1,.22],[2,.06],[.5,.07]]){
        const o=ac.createOscillator(), g=ac.createGain(); o.type=m<1?'sine':'triangle'; o.frequency.value=f*m;
        g.gain.setValueAtTime(0,at); g.gain.linearRampToValueAtTime(v,at+.015); g.gain.exponentialRampToValueAtTime(.001,at+d*beat+.45);
        o.connect(g).connect(ac.destination); o.start(at); o.stop(at+d*beat+.5);
      }
      at+=d*beat;
    }
    at+=beat*1.5;
  }
  endT=setTimeout(stopSong,(at-ac.currentTime+.5)*1000);
}
btn.addEventListener('pointerdown',e=>e.stopPropagation());
btn.addEventListener('click',()=>playing?stopSong():playSong());
addEventListener('click',e=>{if(!started&&e.target!==btn) playSong();});   /* first tap anywhere starts it */
addEventListener('pointerdown',e=>{const {u,x,y}=cakeBox();
  if(Math.abs(e.clientX-x)<u*.7&&e.clientY>y-u){out=last; burst(x,y-u*.6,0);} else ripple(e.clientX,e.clientY,last);});
addEventListener('pointermove',e=>{tmx=(e.clientX/W-.5)*2; gust=Math.min(2,gust+Math.abs(e.movementX||0)*.01);});
resize(); requestAnimationFrame(frame);
</script></body></html>
"""

st.iframe(HTML.replace("__NAME__", js(NAME)).replace("__MSG__", js(MSG)).replace("__SUB__", js(SUB)), height=760)
