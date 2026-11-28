// v672: GOKU BLUE — ADM tem e luta; golpes, KAMEHAMEHA, SUPER COMBO, TRANSFORMAÇÃO (vídeo), ULTIMATE (vídeo + voa longe e explode); jogador comum NÃO vê
const {chromium}=require('playwright');const SH=process.env.SH||'/tmp/';
(async()=>{let ok=1;const chk=(c,m)=>{console.log((c?'OK  ':'FALHA ')+m);if(!c)ok=0};
const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:915,height:412}});p.on('pageerror',e=>errs.push(e.message));await p.route(/fonts\.g|firestore|workers\.dev\/fs/,r=>r.abort());
await p.addInitScript(()=>{if(!sessionStorage.d){sessionStorage.d=1;localStorage.clear();Object.assign(localStorage,{tw_nome:'"Denilson ADM"',tw_tit:'["adm"]',rk_ini:'1',rk_xpv2:'1',ft_q:'1',admT:JSON.stringify({hp:1,en:1,noai:1,vfx:0,a:'gokub',b:'goku',s:'cupula'})})}});
await p.goto('file:///home/claude/fui-do-templo-a-pk-2/www/index.html');await p.waitForFunction(()=>!document.getElementById('goSelect').disabled,null,{timeout:120000});await p.waitForTimeout(2500);
const own=await p.evaluate(()=>JSON.parse(localStorage.rk_own||'[]'));chk(own.includes('gokub'),'ADM já tem o GOKU BLUE na conta ('+own.join(',')+')');
await p.click('#admTB');await p.waitForTimeout(300);await p.click('#admGo');await p.waitForFunction(()=>__dbg.G.mode==='fight'&&__dbg.G.phase==='fight',null,{timeout:60000});await p.waitForTimeout(3000);
const W=ms=>p.waitForTimeout(ms),shot=n=>p.screenshot({path:SH+'gb_'+n+'.png'}),ev=f=>p.evaluate(f);
chk(await ev(()=>__dbg.G.p[0].def.id==='gokub'),'luta com o GOKU BLUE');await ev(()=>{const o=__dbg.G.p[1];o.mhp=60000;o.hp=60000});await shot('normal_parado');
const btn=await ev(()=>{const e=document.getElementById('bPunch');return e?getComputedStyle(e).backgroundImage:''});chk(/webp/.test(btn),'botões personalizados (arte do dono)');
/* socos e chutes */
await ev(()=>{const G=__dbg.G,[a,o]=G.p;a.x=400;o.x=560;a.facing=1;o.hp=o.mhp;a.state='idle'});await W(200);const h0=await ev(()=>__dbg.G.p[1].hp);
for(let i=0;i<5;i++){await p.keyboard.press('j');await W(140);if(i===2)await shot('normal_soco')}await W(500);for(let i=0;i<3;i++){await p.keyboard.press('k');await W(160);if(i===1)await shot('normal_chute')}await W(700);
const h1=await ev(()=>__dbg.G.p[1].hp);chk(h1<h0,'socos e chutes acertam (-'+Math.round(h0-h1)+')');
/* KAMEHAMEHA */
await ev(()=>{const G=__dbg.G,[a,o]=G.p;a.x=250;o.x=750;a.facing=1;a.ki=100;o.hp=o.mhp;a.state='idle';o.state='idle';o.inv=0});await W(300);const k0=await ev(()=>__dbg.G.p[1].hp);
await p.keyboard.press('l');await W(560);await shot('normal_kame');await W(900);const k1=await ev(()=>__dbg.G.p[1].hp);chk(k1<k0,'KAMEHAMEHA acerta de longe (-'+Math.round(k0-k1)+')');await W(500);
/* SUPER COMBO */
await ev(()=>{const G=__dbg.G,[a,o]=G.p;a.x=400;o.x=560;a.facing=1;a.ki=100;a.sb=3;o.hp=o.mhp;a.state='idle';o.state='idle';o.inv=0});await W(300);const c0=await ev(()=>__dbg.G.p[1].hp);
await p.keyboard.press('i');await W(450);await shot('normal_supercombo');await W(1500);const c1=await ev(()=>__dbg.G.p[1].hp);chk(c0-c1>200,'SUPER COMBO (-'+Math.round(c0-c1)+')');await W(800);
/* TRANSFORMAÇÃO */
await ev(()=>{const a=__dbg.G.p[0];a.sb=3;a.state='idle'});await W(200);await p.keyboard.press('u');await W(300);
let tr=await ev(()=>!!__dbg.G.trans&&!!__dbg.G.trans.gbk);if(!tr){await W(4000);await ev(()=>{const a=__dbg.G.p[0];a.sb=3;a.state='idle'});await p.keyboard.press('u');await W(300);tr=await ev(()=>!!__dbg.G.trans&&!!__dbg.G.trans.gbk)}
chk(tr,'transformação começa (vídeo)');await W(2500);await shot('trans_video');
await p.waitForFunction(()=>!__dbg.G.trans,null,{timeout:20000});await W(300);chk(await ev(()=>__dbg.G.p[0].form===1),'virou SUPER SAIYAJIN BLUE');await shot('blue_parado');
await ev(()=>{__dbg.G.p[0].state='charge'});await W(400);await shot('blue_aura');await ev(()=>{__dbg.G.p[0].state='idle'});
await ev(()=>{const G=__dbg.G,[a,o]=G.p;a.x=400;o.x=560;a.facing=1;o.hp=o.mhp;a.state='idle';o.state='idle'});await W(200);const b0=await ev(()=>__dbg.G.p[1].hp);
for(let i=0;i<5;i++){await p.keyboard.press('j');await W(130);if(i===3)await shot('blue_soco')}await W(600);for(let i=0;i<3;i++){await p.keyboard.press('k');await W(150);if(i===1)await shot('blue_chute')}await W(600);
const b1=await ev(()=>__dbg.G.p[1].hp);chk(b0-b1>h0-h1,'transformado bate MAIS forte (-'+Math.round(b0-b1)+' contra -'+Math.round(h0-h1)+')');
await ev(()=>{const G=__dbg.G,[a,o]=G.p;a.x=250;o.x=750;a.facing=1;a.ki=100;a.formT=99999;a.state='idle';o.state='idle';o.inv=0});await W(300);await p.keyboard.press('l');await W(500);await shot('blue_kame');await W(1200);
/* ULTIMATE */
await ev(()=>{const G=__dbg.G,[a,o]=G.p;a.x=300;o.x=550;a.facing=1;a.ki=100;a.formT=99999;o.hp=o.mhp;a.state='idle';o.state='idle'});await W(300);const u0=await ev(()=>__dbg.G.p[1].hp);
await p.keyboard.press('o');await W(300);chk(await ev(()=>!!__dbg.G.trans&&!!__dbg.G.trans.u),'ULTIMATE começa (vídeo)');await W(2000);await shot('ult_video');
const fly0=await ev(()=>Math.round(__dbg.G.p[1].y));const E=await ev(()=>__gbT.E());await p.waitForFunction(E=>__dbg.G.trans&&__dbg.G.trans.t>=E.GBUE+14,E,{timeout:20000}).catch(()=>{});await shot('ult_voando');
const fly=await ev(()=>{const d=__dbg.G.p[1];return {y:Math.round(__dbg.G.p[1].y),k:JSON.stringify(d.rushKey)}});
await p.waitForFunction(E=>__dbg.G.trans&&__dbg.G.trans.t>=E.GBUE+37,E,{timeout:20000}).catch(()=>{});await shot('ult_explosao');const fx=await ev(()=>__gbT.fx());
await p.waitForFunction(()=>!__dbg.G.trans,null,{timeout:20000});await W(300);const u1=await ev(()=>__dbg.G.p[1].hp);await shot('ult_fim');
chk(fly.y<fly0-40,'inimigo VOA longe ('+JSON.stringify(fly)+')');chk(fx>10,'EXPLOSÃO quando cai ('+fx+' efeitos)');chk(u0-u1>800,'ULTIMATE dá MUITO dano: -'+Math.round(u0-u1));
/* jogador comum NÃO vê nem tem */
const p2=await b.newPage({viewport:{width:915,height:412}});await p2.route(/fonts\.g|firestore|workers\.dev\/fs/,r=>r.abort());
await p2.addInitScript(()=>{if(!sessionStorage.d){sessionStorage.d=1;localStorage.clear();Object.assign(localStorage,{tw_nome:'"Bia"',rk_ini:'1',rk_xpv2:'1',ft_q:'1',rk_own:'["goku","gokub"]'})}});
await p2.goto('file:///home/claude/fui-do-templo-a-pk-2/www/index.html');await p2.waitForFunction(()=>!document.getElementById('goSelect').disabled,null,{timeout:120000});await p2.waitForTimeout(2500);
const r2=await p2.evaluate(()=>({own:JSON.parse(localStorage.rk_own||'[]'),allc:false,tile:(()=>{const t=document.querySelector('#roster .tile[data-c="gokub"]');return t?!t.hidden:false})()}));
chk(!r2.own.includes('gokub')&&!r2.allc&&!r2.tile,'jogador comum não tem e não vê o GOKU BLUE ('+JSON.stringify(r2)+')');
console.log(errs.length?'ERROS '+errs.slice(0,5).join(' | '):'sem erros');console.log(ok&&!errs.length?'TUDO OK':'FALHOU');await b.close()})();
