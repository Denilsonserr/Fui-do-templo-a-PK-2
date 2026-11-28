import json,sys,os
# v672: GOKU (forma normal) → SUPER SAIYAJIN BLUE (sid gb / gbf, id gokub). Artes do dono: ferramentas/personagens/gokub/
#   (seg_gb.py -> work/cut, build_gb.py ai -> build/gb_ai.json, imgs_gb.py -> build/imgs.json, videos/build_videos.py -> build/videos.json, hud_gb.py -> build/hud_gokub.json)
# Lógica: reaproveita a do YUTA (como o Sung e o Alucard): isYt também vale para 'gb'. Sem Rika e sem o contra-ataque passivo do Yuta.
# Pedido do dono: estilo dos personagens novos (Broly/Gogeta), MUITO forte: soco rápido, chute com energia, defesa, SUPER COMBO (última folha),
#   Ki = KAMEHAMEHA (raio desenhado no jogo), TRANSFORMAÇÃO em vídeo (sem som), ULTIMATE em vídeo (sem som) e no fim o inimigo toma o golpe,
#   voa longe, cai e EXPLODE. Maior bônus de transformação do jogo até agora. Ninguém tem: só o ADM (rk.js gbRelChk) até o passe novo.
P=sys.argv[1];s=open(P,encoding='utf8').read()
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','personagens','gokub','build')
_f=os.path.join(D,'gb_ai.json');J=json.load(open(_f if os.path.exists(_f) else os.path.join(D,'gb_fast.json')))
IM=json.load(open(os.path.join(D,'imgs.json')));V=json.load(open(os.path.join(D,'videos.json')));HU=json.load(open(os.path.join(D,'hud_gokub.json')))
def rep(a,b,n=1):
    global s;c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
cj=lambda o:json.dumps(o,separators=(',',':'))
rep("const isYt=f=>!!f&&(f.def.sid==='yt'||f.def.sid==='sj'||f.def.sid==='al');","const isYt=f=>!!f&&(f.def.sid==='yt'||f.def.sid==='sj'||f.def.sid==='al'||f.def.sid==='gb');const isGkb=f=>!!f&&f.def.sid==='gb';")
rep("const ssid=f=>f.def.sid==='al'?(f.form?'ald':'al'):","const ssid=f=>f.def.sid==='gb'?(f.form?'gbf':'gb'):f.def.sid==='al'?(f.form?'ald':'al'):")
rep("s==='al'?['al','ald']:","s==='gb'?['gb','gbf']:s==='al'?['al','ald']:")
rep("loadImg('alucard','","loadImg('gokub','%s');loadImg('alucard','"%IM['port'])
rep("  alucard:{sid:'al',","  gokub:{sid:'gb',id:'gokub',name:'GOKU BLUE',cn:'O SAIYAJIN DEUS',energy:'#3fa8ff',energy2:'#e6f6ff',fe:'#3fa8ff',fe2:'#e6f6ff',walk:7,power:1.14,frame:'#1f6fff',\n    hx:92,hy:180,bx:110,by:156,blade:'ki',beamName:'KAMEHAMEHA',beamNameF:'KAMEHAMEHA BLUE',rushName:'SUPER COMBO',formName:'SUPER SAIYAJIN BLUE',formSub:'KI DIVINO · O MAIOR PODER DO JOGO'},\n  alucard:{sid:'al',")
rep('const PTH={','const PTH={"gokub": "%s",'%IM['pth'])
rep("const FULLIMG={","const FULLIMG={gokub:'%s',"%IM['full'])
rep("SPRH.ald=","SPRH.gb=%s;SPRH.gbf=%s;SPRH.ald="%(cj(J['gb']),cj(J['gbf'])))
rep("(function(){for(const sid of ['al','ald',","(function(){for(const sid of ['gb','gbf','al','ald',")
rep("const ROS={alucard:","const ROS={gokub:{c:'#1f6fff',d:'Goku com treino de deus. Socos rápidos, chutes com energia e defesa firme. Ki = KAMEHAMEHA. Combo = SUPER COMBO. TRANSFORMAÇÃO: SUPER SAIYAJIN BLUE — o maior bônus do jogo. ULTIMATE (transformado): o inimigo voa longe e explode.'},alucard:")
rep("HAIR.ald=1.2;HAND.ald={};RUSHK.ald=RUSHK.al;","HAIR.ald=1.2;HAND.ald={};RUSHK.ald=RUSHK.al;HAIR.gb=1.2;HAND.gb={};RUSHK.gb=[['cmb',3],['cmb',6],['cmb',9],['cmb',11],['cmb',12],['cmb',13]];HAIR.gbf=1.2;HAND.gbf={};RUSHK.gbf=RUSHK.gb;")
rep("f.def.sid==='al'||f.def.sid==='sk');","f.def.sid==='al'||f.def.sid==='gb'||f.def.sid==='sk');")
rep("sid==='al'||sid==='ald'||sid==='sk'||","sid==='al'||sid==='ald'||sid==='gb'||sid==='gbf'||sid==='sk'||")
rep("const PFFS={","const PFFS={gb:['gbf'],")
# sem Rika e sem o contra-ataque passivo do Yuta
rep("function ytRika(f,o){if(isAuc(f))return;","function ytRika(f,o){if(isAuc(f)||isGkb(f))return;")
rep("if(d.hp>0&&isYt(d)&&!isAuc(d)&&","if(d.hp>0&&isYt(d)&&!isAuc(d)&&!isGkb(d)&&")
# SUPER COMBO (última folha, 16 quadros): rápido, 12 acertos + final forte
rep("'Dança das Sombras!':isAuc(f)?'SUPER COMBO!':","'Dança das Sombras!':isGkb(f)?(M?'SUPER COMBO BLUE!':'SUPER COMBO!'):isAuc(f)?'SUPER COMBO!':")
rep("if(f.state==='ytc'){const D=M?3:isAuc(f)?3:4,","if(f.state==='ytc'){const D=M?3:isAuc(f)||isGkb(f)?3:4,")
rep("const HK=isAuc(f)?","const HK=isGkb(f)?(M?{1:30,2:30,3:32,4:32,5:34,6:34,7:36,8:36,9:38,10:40,11:42,12:44}:{1:26,2:26,3:28,4:28,5:30,6:30,7:32,8:32,9:34,10:34,11:36,12:38}):isAuc(f)?")
rep("const h={dmg:isAuc(f)?160:","const h={dmg:isGkb(f)?(M?240:175):isAuc(f)?160:")
# Ki = KAMEHAMEHA
rep("  if(f.state==='ytk'&&isAuc(f))return aucKiStep(f,o,t);","  if(f.state==='ytk'&&isAuc(f))return aucKiStep(f,o,t);\n  if(f.state==='ytk'&&isGkb(f))return gbKiStep(f,o,t);")
rep("if(f.state==='ytk')return['ki1',","if(f.state==='ytk'&&isGkb(f))return gbKiKey(f,t);if(f.state==='ytk')return['ki1',")
rep("function ytQuick(f){","function ytQuick(f){if(isGkb(f))return gbQuick(f);")
# transformação e ultimate (vídeos do dono, sem som)
rep("function ytSuper(f,o){","function ytSuper(f,o){if(isGkb(f))return gbUlt(f,o);")
rep("function startTransform(f){","function startTransform(f){if(f.def.sid==='gb')return gbTransStart(f);")
rep("if(T.auc)return aucUpdT(T,f,t);","if(T.gbk)return gbUpdT(T,f,t);if(T.auc)return aucUpdT(T,f,t);")
rep("if(G.trans&&G.trans.auc&&aucFull()){","if(G.trans&&G.trans.gbk&&gbFull()){if(G.mode==='fight')drawHUD();return}if(G.trans&&G.trans.auc&&aucFull()){")
rep("function srReady(f){","function srReady(f){if(f.def.sid==='gb')return !!f.form&&f.ki>=100&&!G.trans;")
rep("function trySR(f,o){if(f.def.sid==='sj'||f.def.sid==='al')","function trySR(f,o){if(f.def.sid==='sj'||f.def.sid==='al'||f.def.sid==='gb')")
# MAIOR bônus de transformação do jogo: dano ×1,75 extra (o Alucard tem 1,6) e recebe ×0,65 (o Alucard 0,7)
rep("*(a.form&&a.def.sid==='al'?1.6:1)","*(a.form&&a.def.sid==='al'?1.6:1)*(a.form&&a.def.sid==='gb'?1.75:1)")
rep("*(d.form&&d.def.sid==='al'?.7:1)","*(d.form&&d.def.sid==='al'?.7:1)*(d.form&&d.def.sid==='gb'?.65:1)")
# botão SUPER/ULTIMATE e lista de personagens (o rk.js gbRelChk tira de quem não é ADM)
rep("'sung','alucard'].includes(inn.def.id);","'sung','alucard','gokub'].includes(inn.def.id);")
rep("'sung','alucard'].includes(id);camReset(1.25)}","'sung','alucard','gokub'].includes(id);camReset(1.25)}")
rep("G.pick==='sung'||G.pick==='alucard');","G.pick==='sung'||G.pick==='alucard'||G.pick==='gokub');")
rep("'sung','alucard'];const ROS={","'sung','alucard','gokub'];const ROS={")
# botões personalizados (artes do dono): normal laranja, transformado azul (raios azuis nos botões)
rep("const HUDA={","const HUDA={\"gokub\":%s,"%cj(HU))
rep("const HUTH={","const HUTH={gokub:{c:'#3fa8ff',c2:'#e6f6ff',bc:'#5ab8ff',bc2:'#ffffff'},")
# efeitos desenhados (Kamehameha, explosão da ultimate)
rep("drawAfx();drawParts();aucDrawFX();","drawAfx();drawParts();aucDrawFX();gbDrawFX();")
rep("function aucTick(){aucFxTick();","function aucTick(){gbTick();aucFxTick();")
rep("function ytAura(f,k){","function ytAura(f,k){if(isGkb(f))return gbAura(f,k);",1)
JS=r"""
/* ================= v672: GOKU BLUE ================= */
const GBV=__GBV__,GBTF=[],GBUF=[],GBTD=4,GBTE=Math.round(GBV.t.length*GBTD),GBUD=3,GBUE=Math.round(GBV.u.length*GBUD),GBBL=120;let GBLP=null,GBOK=0,GBNOW=false,GBFX=[];
const GBC=['#2f7dff','#5ab8ff','#bfe8ff','#ffffff'];
function gbLoad(){if(GBLP)return GBLP;GBLP=Promise.all([...skImL(GBV.t,GBTF),...skImL(GBV.u,GBUF)]).then(()=>{GBOK=1});return GBLP}
/* cores azuis nos efeitos do Yuta (impacto, explosão) quando é o Goku */
{const _yi=ytImpact;ytImpact=function(a,d,h,fin){if(isGkb(a))return gbImpact(a,d,h,fin);return _yi.apply(this,arguments)}}
{const _yb=ytBurst;ytBurst=function(x,y,big){if(GBNOW)return gbBurst(x,y,big);return _yb.apply(this,arguments)}}
{const _ys=ytStep;ytStep=function(f){GBNOW=isGkb(f);try{return _ys.apply(this,arguments)}finally{GBNOW=false}}}
function gbBurst(x,y,big){ring(x,y,'#3fa8ff',big?230:120,big?20:12,big?6:4);ring(x,y,'#ffffff',big?110:60,10,3);for(let i=0;i<(big?28:12);i++){const an=Math.random()*TAU,v=rand(3,big?14:8);addP({x,y,vx:Math.cos(an)*v,vy:Math.sin(an)*v-1,life:rand(14,26),max:26,c:pick(GBC),type:'glow',sz:rand(3,big?10:7),g:.1})}
  if(big){flashL(x,y,'#3fa8ff',440,.85,18);G.shake=Math.max(G.shake,10)}}
function gbImpact(a,d,h,fin){const x=h.px||d.x,y=h.py||d.y-150,M=!!a.form;ring(x,y,M?'#5ab8ff':'#ffd27a',fin?170:M?90:64,fin?18:10,fin?6:3);
  for(let i=0;i<(fin?18:M?10:6);i++){const an=-Math.PI*.9+Math.random()*Math.PI*1.8,v=rand(3,fin?12:8);addP({x,y,vx:Math.cos(an)*v*a.facing,vy:Math.sin(an)*v-1,life:rand(12,22),max:22,c:M?pick(GBC):Math.random()<.5?'#ffd27a':'#ffffff',type:'glow',sz:rand(3,fin?9:6),g:.25})}
  for(let i=0;i<(M?8:5);i++)spark(x,y,i%2?'#ffffff':M?'#5ab8ff':'#ffb040',1,rand(4,10));
  if(M&&Math.random()<.5)zArcs(d,x,y+150,ZPAL.blue,3,.8);
  if(fin){flashL(x,y,M?'#3fa8ff':'#ffd27a',420,.85,16);G.shake=Math.max(G.shake,10);G.hitstop=Math.max(G.hitstop,7);ring(x,y,'#ffffff',90,12,4);G.ck.vx+=a.facing*2.5}}
/* ---------- KAMEHAMEHA (Ki): carrega a esfera nas mãos e solta o raio (vários acertos + final que joga longe) ---------- */
function gbQuick(f){const c=f.form?18:22;if(f.ki<c){if(!f.cpu)say(f,'PRECISA DE '+c+' KI');return false}f.ki-=c;f.state='ytk';f.st=0;f.vx=0;f.move=null;f.guard=false;f.gbH=0;f.gbHit=0;
  fzTag(f,'KA-ME-HA-ME...');txt(f.x,f.y-320,'KA-ME-HA-ME...','#bfe8ff');try{SFX.powerUp()}catch(e){}return true}
const gbKT=f=>f.form?{c:18,b:34}:{c:26,b:30};
function gbHand(f){const S=SPRH[ssid(f)].kame,fr=S&&S[7];return [f.x+f.facing*(fr?Math.max(70,fr.rx):95),f.y-(fr?Math.max(110,fr.ry):150)]}
function gbKiKey(f,t){const K=gbKT(f);if(t<K.c)return['kame',Math.min(4,Math.floor(t/(K.c/5)))];return['kame',Math.min(9,5+Math.floor((t-K.c)/3))]}
function gbKiStep(f,o,t){const K=gbKT(f),M=!!f.form,END=K.c+K.b+10;f.vx=0;f.guard=false;
  const[hx,hy]=gbHand(f);
  if(t<K.c){if(G.hitstop<=0&&t%2===0)addP({x:hx+rand(-60,60),y:hy+rand(-60,60),vx:(hx-(hx+rand(-60,60)))*.08,vy:0,life:12,max:12,c:pick(GBC),type:'glow',sz:rand(3,6),g:0});return}
  if(t===K.c){fzTag(f,'HAAAAA!');txt(f.x,f.y-330,M?'KAMEHAMEHA BLUE!':'KAMEHAMEHA!','#9fd8ff');G.flash=6;G.flashCol='#bfe8ff';G.shake=Math.max(G.shake,10);flashL(hx,hy,'#5ab8ff',380,.9,14);try{SFX.blast()}catch(e){}f.vx=-f.facing*3}
  const bt=t-K.c;
  if(bt<K.b&&o&&!o.ko&&o.inv<=0&&Math.sign(o.x-f.x)===f.facing&&Math.abs((o.y-150)-hy)<190){
    if(bt%4===0&&bt<K.b-4){f.gbHit++;const h={dmg:M?15:10,kb:1.4,hs:4,px:o.x-f.facing*30,py:hy,kind:'beam'};if(applyHit(f,o,h)){spark(o.x-f.facing*20,hy,'#ffffff',3,rand(4,9));ring(o.x-f.facing*20,hy,'#5ab8ff',60,8,3)}if(o.hp<=0){ko(f,o);return}}
    if(bt===K.b-4){const h={dmg:M?75:48,kb:11,launch:-7,heavy:1,hs:16,px:o.x-f.facing*30,py:hy,kind:'beam'};if(applyHit(f,o,h)){gbBurst(o.x,hy,1)}if(o.hp<=0)ko(f,o)}}
  if(t>=END)neutral(f)}
function gbBeamDraw(f){if(f.state!=='ytk')return;const K=gbKT(f),t=f.st,M=!!f.form,[hx,hy]=gbHand(f),dir=f.facing;ctx.save();ctx.globalCompositeOperation='lighter';
  if(t<K.c+4){const r=(M?34:26)*Math.min(1,t/K.c)+Math.sin(t*.9)*3;const g=ctx.createRadialGradient(hx,hy,0,hx,hy,r*2.2);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(140,210,255,.9)');g.addColorStop(1,'rgba(40,120,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(hx,hy,r*2.2,0,TAU);ctx.fill()}
  const bt=t-K.c;if(bt>=0&&bt<K.b+6){const grow=Math.min(1,bt/5),fade=bt>K.b?1-(bt-K.b)/6:1,W=(M?78:58)*fade*(1+.06*Math.sin(t*1.3)),x1=dir>0?WW+80:-80,L=Math.abs(x1-hx)*grow,xe=hx+dir*L;
    for(const[w,c,a]of[[W*1.5,'40,120,255',.35],[W,'90,184,255',.75],[W*.55,'190,232,255',.95],[W*.25,'255,255,255',1]]){const gr=ctx.createLinearGradient(0,hy-w/2,0,hy+w/2);gr.addColorStop(0,`rgba(${c},0)`);gr.addColorStop(.5,`rgba(${c},${a*fade})`);gr.addColorStop(1,`rgba(${c},0)`);ctx.fillStyle=gr;ctx.fillRect(Math.min(hx,xe),hy-w/2,L,w)}
    const g=ctx.createRadialGradient(hx,hy,0,hx,hy,W*1.4);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.4,'rgba(120,200,255,.8)');g.addColorStop(1,'rgba(40,120,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(hx,hy,W*1.4,0,TAU);ctx.fill();
    if(M){ctx.strokeStyle=`rgba(220,245,255,${.8*fade})`;ctx.lineWidth=2;for(let q=0;q<3;q++){ctx.beginPath();let x=hx,y=hy+rand(-W*.4,W*.4);ctx.moveTo(x,y);while(Math.abs(x-hx)<L){x+=dir*rand(40,90);y=hy+rand(-W*.55,W*.55);ctx.lineTo(x,y)}ctx.stroke()}}}
  ctx.restore()}
/* ---------- aura: normal = brilho branco fraco (forte carregando); BLUE = chama azul grande com raios ---------- */
let GBAU=null;
function gbBlue(){if(GBAU)return GBAU;const I=GJAU.img;if(!I||!I.complete||!I.naturalWidth)return null;const c=document.createElement('canvas');c.width=I.naturalWidth;c.height=I.naturalHeight;const g=c.getContext('2d');g.drawImage(I,0,0);
  try{const d=g.getImageData(0,0,c.width,c.height),a=d.data;for(let i=0;i<a.length;i+=4){const L=Math.max(a[i],a[i+1],a[i+2]);a[i]=Math.min(255,L*.25);a[i+1]=Math.min(255,L*.72);a[i+2]=Math.min(255,L*1.15)}g.putImageData(d,0,0)}catch(e){g.globalCompositeOperation='source-atop';g.fillStyle='rgba(60,160,255,.85)';g.fillRect(0,0,c.width,c.height)}return GBAU=c}
function gbAura(f,k){const t=G.frame,ch=f.state==='charge',P=gbBlue(),A=GJAU;
  if(!f.form){if(ch&&P){const i=Math.floor(t/3)%A.n,h=300,w=h*A.w/A.h*.8;ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=.32;ctx.translate(f.x,f.y-h*.47);ctx.scale((t>>4)%2?f.facing:-f.facing,1);ctx.filter='saturate(0) brightness(1.6)';ctx.drawImage(P,0,i*A.h,A.w,A.h,-w/2,-h/2,w,h);ctx.restore()}
    if(ch&&G.hitstop<=0&&t%2===0)addP({x:f.x+rand(-50,50),y:f.y-rand(20,240),vx:0,vy:-rand(1,2.4),life:20,max:20,c:'#ffffff',type:'glow',sz:rand(2,4),g:0});return}
  /* v673: aura do VEGETA (pedido do dono), mais forte: chama azul em camadas + redemoinho + brilho maior + 2ª chama branca + raios */
  vgAura(f,f.x,f.y,1,t);
  {const KW=auraTex('kic','#bfe8ff'),AX=AUX.kic;if(KW&&AX){const h=560*(ch?1.12:1)*(1+.04*Math.sin(t*.4)),w=h*AX.w/AX.h;ctx.save();ctx.globalCompositeOperation='screen';blitF(KW,AX.n,((t+9)/3|0),f.x,f.y-h*.43,w*1.05,h,(t>>4)%2?1:-1,ch?.5:.34);ctx.restore()}}
  if(G.hitstop<=0&&t%(ch?1:2)===0)addP({x:f.x+rand(-70,70),y:f.y-rand(10,290),vx:rand(-.5,.5),vy:-rand(1.6,3.6),life:rand(16,28),max:28,c:pick(GBC),type:'glow',sz:rand(2.5,6),g:0});
  if(G.hitstop<=0&&t%5===0)spark(f.x+rand(-70,70),f.y-rand(40,280),Math.random()<.5?'#bfe6ff':'#ffffff',2,4,'bolt');
  zArcs(f,f.x,f.y,ZPAL.blue,ch?8:5,ch?.95:.65)}
/* ---------- tick: carrega os vídeos, rastro azul correndo, botões azuis ---------- */
function gbTick(){if(!GBLP&&G.p.some(isGkb))gbLoad();
  try{const p0=G.p[0];if(p0&&!p0.cpu){const C=$('controls');if(C)C.classList.toggle('gbf',isGkb(p0)&&!!p0.form)}}catch(e){}
  for(const f of G.p){if(!isGkb(f)||f.ko||G.hitstop>0)continue;const mv=Math.abs(f.vx)>1.5&&/run|dash|attack|walk/.test(f.state);
    if(f.form&&mv&&G.frame%3===0)f.ghosts.push({key:spriteKey(f),x:f.x,y:f.y,facing:f.facing,life:12,col:'#3fa8ff'});
    else if(!f.form&&mv&&/run|dash/.test(f.state)&&G.frame%4===0)f.ghosts.push({key:spriteKey(f),x:f.x,y:f.y,facing:f.facing,life:8,col:'#ffd27a'})}
  const n=[];for(const e of GBFX){if(G.hitstop<=0){e.t++;if(e.k==='smk'){e.x+=e.vx;e.y+=e.vy;e.s+=.9;e.vx*=.97}if(e.k==='rock'){e.vy+=.6;e.x+=e.vx;e.y+=e.vy;e.r+=e.vr;if(e.y>FLOOR){e.y=FLOOR;e.vy*=-.3;e.vx*=.6}}}if(e.t<e.life)n.push(e)}GBFX=n;if(G.mode!=='fight')GBFX=[]}
function gbDrawFX(){for(const f of G.p)if(isGkb(f))gbBeamDraw(f);if(!GBFX.length)return;ctx.save();
  for(const e of GBFX){const p=e.t/e.life;
    if(e.k==='smk'){ctx.globalCompositeOperation='source-over';ctx.globalAlpha=.4*(1-p);ctx.fillStyle=e.c||'#4a4a55';ctx.beginPath();ctx.arc(e.x,e.y,e.s,0,TAU);ctx.fill()}
    if(e.k==='rock'){ctx.globalCompositeOperation='source-over';ctx.globalAlpha=1-p*p;ctx.save();ctx.translate(e.x,e.y);ctx.rotate(e.r);ctx.fillStyle='#5a4a3a';ctx.fillRect(-e.s/2,-e.s/2,e.s,e.s*.8);ctx.fillStyle='#7a6a55';ctx.fillRect(-e.s/2,-e.s/2,e.s*.6,e.s*.3);ctx.restore()}
    if(e.k==='boom'){ctx.globalCompositeOperation='lighter';const r=e.r*(.3+p*.9),a=1-p;const g=ctx.createRadialGradient(e.x,e.y,0,e.x,e.y,r);g.addColorStop(0,`rgba(255,255,255,${a})`);g.addColorStop(.3,`rgba(160,220,255,${a*.9})`);g.addColorStop(.6,`rgba(60,140,255,${a*.6})`);g.addColorStop(1,'rgba(20,60,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(e.x,e.y,r,r*.75,0,0,TAU);ctx.fill()}
    if(e.k==='pil'){ctx.globalCompositeOperation='lighter';const a=1-p,w=e.w*(1-p*.5),hh=e.h*Math.min(1,e.t/6);const g=ctx.createLinearGradient(e.x-w,0,e.x+w,0);g.addColorStop(0,'rgba(60,140,255,0)');g.addColorStop(.5,`rgba(220,245,255,${a})`);g.addColorStop(1,'rgba(60,140,255,0)');ctx.fillStyle=g;ctx.fillRect(e.x-w,FLOOR-hh,w*2,hh)}}
  ctx.restore()}
/* ---------- TRANSFORMAÇÃO (vídeo do dono, sem som) ---------- */
function gbTransStart(f){if(G.trans&&G.trans.f!==f)return false;if(!GBOK){gbLoad();if(!f.cpu)say(f,'CARREGANDO...');return false}
  f.sb=Math.max(0,(f.sb||0)-SB_COST);f.state='transform';f.st=0;f.vx=0;f.vy=0;f.inv=999;G.trans={f,t:0,gbk:1};try{SFX.powerUp()}catch(e){}buzz(60);return true}
function gbUlt(f,o){if(!f.form){if(!f.cpu)say(f,'TRANSFORME-SE PRIMEIRO');return false}if(f.ki<100){if(!f.cpu)say(f,'PRECISA DE 100 KI');return false}if(!o||o.ko||G.trans)return false;
  if(!GBOK){gbLoad();if(!f.cpu)say(f,'CARREGANDO...');return false}
  f.ki-=100;f.state='transform';f.st=0;f.vx=0;f.vy=0;f.inv=999;f.flying=false;f.y=FLOOR;f.grounded=true;o.hypHard=0;o.iceHard=0;G.trans={f,o,t:0,gbk:1,u:1,n:0};try{SFX.superUp()}catch(e){}buzz(70);return true}
function gbFull(){const T=G.trans;if(T.u){if(T.t>=GBUE)return false;gkFull(GBUF,GBV.u.length,Math.floor(T.t/GBUD),Math.min(1,T.t/5,(GBUE-T.t)/5+.25));return true}
  if(T.t>=GBTE)return false;gkFull(GBTF,GBV.t.length,Math.floor(T.t/GBTD),Math.min(1,T.t/6,(GBTE-T.t)/6+.25));return true}
function gbBoom(x,y,big){GBFX.push({k:'boom',x,y,r:big?420:200,t:0,life:big?34:20});GBFX.push({k:'pil',x,y,w:big?90:50,h:big?620:300,t:0,life:big?30:18});
  for(const r of (big?[460,300,160]:[220,110]))ring(x,y-40,r===160||r===110?'#ffffff':'#3fa8ff',r,big?28:16,big?8:5);
  for(let i=0;i<(big?60:24);i++)spark(x,y-60,i%3?'#5ab8ff':i%2?'#ffffff':'#ffb040',1,rand(6,big?20:12));
  for(let i=0;i<(big?22:8);i++)GBFX.push({k:'smk',x:x+rand(-80,80),y:y-rand(10,120),vx:rand(-3,3),vy:-rand(.5,2.5),s:rand(20,40),t:0,life:rand(40,70)|0,c:Math.random()<.5?'#3a3a48':'#5a5a68'});
  for(let i=0;i<(big?16:6);i++)GBFX.push({k:'rock',x:x+rand(-40,40),y:y-20,vx:rand(-9,9),vy:-rand(8,18),r:0,vr:rand(-.4,.4),s:rand(8,18),t:0,life:60});
  flashL(x,y-80,'#5ab8ff',big?900:420,1,big?24:14);G.flash=big?16:8;G.flashCol='#e6f6ff';G.shake=Math.max(G.shake,big?32:14);try{SFX.boom();SFX.crater()}catch(e){}}
function gbUpdT(T,f,t){
  if(!T.u){if(t<GBTE)return;
    if(t===GBTE){f.form=1;f.formT=FORM_T;f.flick=0;G.flash=14;G.flashCol='#bfe8ff';G.shake=24;
      for(const r of [380,240,120])ring(f.x,f.y-150,r===120?'#ffffff':'#3fa8ff',r,26,7);for(let i=0;i<44;i++)spark(f.x,f.y-150,i%3?'#5ab8ff':'#ffffff',1,rand(5,16));
      try{SFX.transform()}catch(e){}banner('SUPER SAIYAJIN BLUE!','#5ab8ff',100,'KI DIVINO — o maior poder do jogo');buzz(150)}
    if(t>GBTE&&t%2===0)addP({x:f.x+rand(-80,80),y:f.y-rand(30,280),vx:0,vy:-rand(1,2.4),life:22,max:22,c:pick(GBC),type:'glow',sz:rand(3,7),g:0});
    if(t>=GBTE+30){G.trans=null;f.inv=15;neutral(f);G.tz=1}return}
  /* ULTIMATE: depois do vídeo o inimigo toma o golpe final, VOA LONGE, cai e EXPLODE */
  const d=T.o,e=t-GBUE;if(e<0)return;
  if(!d||d.ko){gbUltEnd(T,f,d);return}
  const dir=f.facing,FLY=34;
  if(e===0){d.x=clamp(f.x+dir*150,90,WW-90);d.facing=-dir;d.y=FLOOR;d.grounded=false;d.flying=false;d.vx=0;d.vy=0;T.x0=d.x;T.x1=clamp(f.x+dir*900,80,WW-80);if(Math.abs(T.x1-T.x0)<300)T.x1=clamp(T.x0+dir*300,80,WW-80);
    G.flash=12;G.flashCol='#e6f6ff';G.shake=24;gbBurst(d.x,d.y-160,1);banner('SUPER KAMEHAMEHA BLUE!','#5ab8ff',80,'ULTIMATE');
    applyHit(f,d,{dmg:70,kb:0,hs:8,lock:1,heavy:1,px:d.x,py:d.y-160,kind:'beam'});if(d.hp<=0){ko(f,d);gbUltEnd(T,f,d);return}}
  f.rushKey=e<FLY?['palm',Math.min(7,(e/3)|0)]:['win',Math.min(7,((e-FLY)/5)|0)];f.y=FLOOR;
  if(e<FLY){const u=e/FLY;d.state='rushed';d.rushKey=u<.5?['launch',Math.min(5,(e/3)|0)]:['fall',Math.min(4,((e-FLY/2)/4)|0)];d.x=T.x0+(T.x1-T.x0)*u;d.y=FLOOR-Math.sin(u*Math.PI)*190;d.vx=0;d.vy=0;
    if(G.frame%2===0)d.ghosts.push({key:spriteKey(d),x:d.x,y:d.y,facing:d.facing,life:10,col:'#5ab8ff'});
    if(e%3===0)addP({x:d.x,y:d.y-150,vx:-dir*rand(2,5),vy:rand(-1,1),life:20,max:20,c:pick(GBC),type:'glow',sz:rand(4,8),g:0});
    if(e%7===3){applyHit(f,d,{dmg:30,kb:0,hs:3,lock:1,px:d.x,py:d.y-150,kind:'beam'});spark(d.x,d.y-150,'#ffffff',4,8);if(d.hp<=0){ko(f,d);gbUltEnd(T,f,d);return}}
    G.tz=1.05;G.tzx=sxs((f.x+d.x)/2);G.tzy=sys(FLOOR-170)}
  else{d.state='rushed';d.rushKey=['drop',Math.min(2,((e-FLY)/3)|0)];d.x=T.x1;d.y=FLOOR;d.grounded=true;d.vx=0;d.vy=0;G.tz=1.08;G.tzx=sxs(d.x);G.tzy=sys(FLOOR-150)}
  if(e===FLY){gbBoom(d.x,FLOOR,1);banner('BOOOM!','#bfe8ff',60,'');applyHit(f,d,{dmg:360,kb:0,hs:14,lock:1,heavy:1,px:d.x,py:FLOOR-60,kind:'beam'});if(d.hp<=0){ko(f,d);T.kod=1}}
  if(e===FLY+12)gbBoom(d.x+rand(-60,60),FLOOR,0);
  if(e>FLY&&e%5===0)GBFX.push({k:'smk',x:d.x+rand(-90,90),y:FLOOR-rand(0,60),vx:rand(-1,1),vy:-rand(1,2),s:rand(18,30),t:0,life:50,c:'#3a3a48'});
  if(e>=GBBL||(T.kod&&e>=FLY+40))gbUltEnd(T,f,d)}
function gbUltEnd(T,f,d){G.trans=null;G.tz=1;f.rushKey=null;f.inv=20;neutral(f);if(d){d.rushKey=null;if(!d.ko){d.state='down';d.st=0;d.downX=30;d.vx=0;d.vy=0;d.y=FLOOR;d.grounded=true}}}
try{window.__gbT={ki:f=>gbQuick(f),ult:(f,o)=>gbUlt(f,o),trans:f=>gbTransStart(f),load:()=>gbLoad(),ok:()=>GBOK,fx:()=>GBFX.length,E:()=>({GBTE,GBUE,GBBL})}}catch(e){}
function ytAura(f,k){if(isGkb(f))return gbAura(f,k);"""
rep("function ytAura(f,k){if(isGkb(f))return gbAura(f,k);",JS.replace('__GBV__',cj(V)))
# brilho azul nos botões quando transformado
rep("#controls.alf .b{","#controls.gbf .b{filter:drop-shadow(0 0 .5em #3fa8ff) drop-shadow(0 0 .15em #0a3a9a)} #controls.gbf::before{content:\"\";position:absolute;inset:0;pointer-events:none;background:radial-gradient(circle at 10% 78%,rgba(40,140,255,.22),transparent 32%),radial-gradient(circle at 86% 66%,rgba(40,140,255,.24),transparent 36%);animation:mfPul 1.6s ease-in-out infinite} #controls.alf .b{")
open(P,'w',encoding='utf8').write(s);print('goku blue ok',len(s))
