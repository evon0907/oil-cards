'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],app=$('#app');
const O=Object.fromEntries(OILS.map((o,i)=>[o.id,Object.assign(o,{no:i+1})]));
const NUM=['一','二','三','四','五','六','七','八','九','十','十一','十二','十三','十四'];
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* ---- 存在手機裡的資料 ---- */
const store={get(k,d){try{const v=localStorage.getItem('xq.'+k);return v===null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem('xq.'+k,JSON.stringify(v))}catch(e){}}};
let log=store.get('log',[]),turn=store.get('turn',{});if(!Array.isArray(log))log=[];if(!turn||typeof turn!=='object')turn={};
const S={tab:'draw',n:store.get('n',1),picks:null,use:'聞',need:null,ver:0,ml:null,pct:null};
/* ---- 牌面 ---- */
const cardHTML=(o,f)=>`<div class="card"><img src="img/b_${o.id}_${f}.webp" alt=""><img src="img/frame.webp" alt=""><img src="img/p_${o.id}.webp" alt=""><div class="poem">${o.sig[f].slice(0,4).map(l=>`<span>${l}</span>`).join('')}</div><div class="seal" aria-hidden="true">${o.seal}</div><div class="nm"><b>${o.zh}</b><i>${o.en}</i><em${o.blend?' class="zh"':''}>${o.la}</em></div></div>`;
const thumb=(id,f=0)=>`<span class="th"><img src="img/b_${id}_${f}.webp" alt="" loading="lazy"><img src="img/p_${id}.webp" alt="" loading="lazy"></span>`;
const rnd=n=>{const a=new Uint32Array(1),m=Math.floor(4294967296/n)*n;do crypto.getRandomValues(a);while(a[0]>=m);return a[0]%n};
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a};
const seg=(name,items,cur)=>`<div class="seg" role="group" data-seg="${name}">${items.map(([v,l])=>`<button type="button" data-v="${v}" aria-pressed="${String(v)===String(cur)}">${l}</button>`).join('')}</div>`;
const list=(a,t='ul')=>`<${t}>${a.map(x=>`<li>${esc(x)}</li>`).join('')}</${t}>`;
const chev='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 5-7 7 7 7"/></svg>';
/* ---- 抽卡 ---- */
let order=[],fanOff=0;
function viewDraw(){
  if(S.picks)return viewResult();
  order=shuffle(OILS.map(o=>o.id));
  app.innerHTML=`<section class="draw"><div class="bar"><h1>香籤</h1><button type="button" class="link" id="toLog"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.4"/><path d="M12 7.4V12l3 1.8"/></svg>紀錄</button></div><p class="lead">心裡想一件事，挑一張。</p>${installTip()}${seg('n',[[1,'1 張'],[2,'2 張'],[3,'3 張']],S.n)}<div class="fan" id="fan"></div><p class="tip" id="tip" aria-live="polite"></p><button type="button" class="ghost" id="shuf">洗牌</button></section>`;
  buildFan();$('#toLog').onclick=()=>go('log');$('#shuf').onclick=()=>{order=shuffle(order);buildFan(true)};
}
function buildFan(deal){
  const fan=$('#fan'),w=Math.max(104,Math.min(150,fan.clientHeight*.36)),r=w*5.6,step=4.7,max=(order.length-1)/2*step;let sel=[],vel=0,raf=0;fanOff=Math.max(-max,Math.min(max,fanOff));
  fan.classList.remove('go');fan.style.setProperty('--w',w+'px');fan.style.setProperty('--r',r+'px');
  fan.innerHTML=order.map((id,i)=>`<button type="button" class="t" data-i="${i}" aria-label="第 ${i+1} 張牌" aria-pressed="false" style="--a:0"></button>`).join('');
  const B=$$('button',fan),lay=()=>B.forEach((b,i)=>b.style.setProperty('--a',((i-(order.length-1)/2)*step+fanOff).toFixed(2)));
  const tip=()=>{const k=S.n-sel.length;$('#tip').innerHTML=sel.length&&k?`再挑 <b>${k}</b> 張`:'左右滑動，挑你有感覺的那張'};
  requestAnimationFrame(()=>requestAnimationFrame(lay));setTimeout(()=>B.forEach(b=>b.classList.contains('on')||b.classList.remove('t')),620);tip();
  const pick=i=>{const b=B[i];if(!b||fan.classList.contains('go'))return;b.classList.add('t');
    if(sel.includes(i)){sel=sel.filter(x=>x!==i);b.classList.remove('on');b.setAttribute('aria-pressed','false');return tip()}
    sel.push(i);b.classList.add('on');b.setAttribute('aria-pressed','true');tip();
    if(sel.length===S.n){const ids=sel.map(x=>order[x]);B.forEach(x=>x.classList.add('t'));setTimeout(()=>{if(!fan.isConnected)return;fan.classList.add('go');setTimeout(()=>fan.isConnected&&reveal(ids),still?0:380)},still?0:420)}};
  let d=null;
  fan.onpointerdown=e=>{if(e.button)return;cancelAnimationFrame(raf);d={x:e.clientX,y:e.clientY,o:fanOff,m:0,t:e.timeStamp,lx:e.clientX,id:e.pointerId};vel=0};
  fan.onpointermove=e=>{if(!d||e.pointerId!==d.id)return;const dx=e.clientX-d.x;if(!d.m&&Math.abs(dx)<7)return;if(!d.m){d.m=1;try{fan.setPointerCapture(e.pointerId)}catch(_){}B.forEach(b=>b.classList.remove('t'))}const g=57.3/(r+w*.9);vel=(e.clientX-d.lx)*g/Math.max(8,e.timeStamp-d.t)*16;d.lx=e.clientX;d.t=e.timeStamp;fanOff=Math.max(-max-3,Math.min(max+3,d.o+dx*g));lay()};
  const end=e=>{if(!d||e.pointerId!==d.id)return;const m=d.m;d=null;if(!m)return;fan.dataset.drag='1';setTimeout(()=>delete fan.dataset.drag,60);const roll=()=>{if(!fan.isConnected)return;vel*=.93;fanOff+=vel;const c=Math.max(-max,Math.min(max,fanOff));if(c!==fanOff){fanOff+=(c-fanOff)*.25;vel*=.6}lay();if(Math.abs(vel)>.02||Math.abs(c-fanOff)>.05)raf=requestAnimationFrame(roll)};roll()};
  fan.onpointerup=end;fan.onpointercancel=end;
  fan.onclick=e=>{const b=e.target.closest('button');if(b&&!fan.dataset.drag)pick(+b.dataset.i)};
  fan.onkeydown=e=>{if(e.key!=='ArrowLeft'&&e.key!=='ArrowRight')return;const i=B.indexOf(document.activeElement),j=Math.max(0,Math.min(B.length-1,i+(e.key==='ArrowRight'?1:-1)));B[j].focus()};
  B.forEach((b,i)=>b.onfocus=()=>{if(b.matches(':focus-visible')){fanOff=Math.max(-max,Math.min(max,-(i-(order.length-1)/2)*step));lay()}});
}
function reveal(ids){
  const picks=ids.map(id=>{const f=(turn[id]||0)%5;turn[id]=f+1;return{id,f}});store.set('turn',turn);
  log.unshift({t:Date.now(),p:picks.map(p=>[p.id,p.f])});log=log.slice(0,1000);store.set('log',log);
  S.picks=picks;S.use='聞';S.fresh=true;viewDraw();scrollTo(0,0);
}
const facts=(p)=>{const o=O[p.id];return`<div class="say"><small>第${NUM[o.no-1]}籤・${LIGHTS[p.f]}</small><p>${o.sig[p.f][4]}</p></div><dl class="facts"><dt>氣味</dt><dd>${o.scent}</dd><dt>常用在</dt><dd>${o.use} ${o.tags.join('')}</dd></dl><p class="key">🌿 芳療經驗${o.tags.includes('🔬')?'　🔬 有部分研究':''}</p>${o.note?`<p class="note">${o.zh}：${o.note}</p>`:''}`};
function useHTML(ps){
  const os=ps.map(p=>O[p.id]),nm=a=>a.map(o=>o.zh).join('、');
  if(S.use==='聞'){const drop=os.filter(o=>o.skin==='mix'||o.skin==='no'),rest=os.filter(o=>o.skin==='roll'||o.skin==='ready');
    return(drop.length?`<p>${nm(drop)}${drop.length>1?'各 1 滴，滴在同一張面紙上':' 1 滴，滴在面紙上'}。離鼻子一個拳頭，閉眼慢慢吸 3 到 5 口。</p>`:'')+(rest.length?`<p>${nm(rest)}點一點在手腕，湊近慢慢聞。</p>`:'')}
  const mix=os.filter(o=>o.skin==='mix'),ml=mix.length>2||mix.some(o=>CAP[o.id])?7.5:5,sun=mix.some(o=>o.sun);let h='';
  if(mix.length)h+=`<p>乳液 ${ml===5?'1 茶匙（5 ml）':'1 茶匙半（7.5 ml）'}，加${mix.map(o=>o.zh+' 1 滴').join('、')}。在掌心混勻，擦手臂、肩頸或小腿。</p>`;
  for(const o of os.filter(o=>o.skin==='roll'))h+=`<p>${o.zh}是滾珠瓶，直接點在手腕或後頸，不混乳液。</p>`;
  for(const o of os.filter(o=>o.skin==='ready'))h+=`<p>${o.zh}照瓶身的方式直接用，不混乳液。</p>`;
  const no=os.filter(o=>o.skin==='no');if(no.length)h+=`<p>${nm(no)}只聞，不要擦。</p>`;
  const nt=os.filter(o=>o.day);if(nt.length)h+=`<p>${nm(nt)}白天用，睡前先跳過。</p>`;
  if(sun)h+='<p>擦了台灣香橙，12 小時內避開日曬。</p>';
  return h+(no.length<os.length?'<p class="fine">第一次用的組合，先在手臂內側試一小點。</p>':'')}
function viewResult(){
  const P=S.picks;
  app.innerHTML=`<section><div class="bar"><button type="button" class="back" id="again0">${chev}再抽一次</button></div><div class="deck" id="deck">${P.map(p=>`<div class="slot"><div class="flip${S.fresh?'':' up'}">${cardHTML(O[p.id],p.f)}<div class="bk"></div></div></div>`).join('')}</div>${P.length>1?`<div class="dots" aria-hidden="true">${P.map((_,i)=>`<i class="${i?'':'on'}"></i>`).join('')}</div>`:''}<div id="facts" aria-live="polite"></div><h2>怎麼用</h2><div class="box">${seg('use',[['聞','聞'],['擦','混乳液擦']],S.use)}<div id="use"></div></div><button type="button" class="main" id="again">再抽一次</button></section>`;
  const deck=$('#deck'),size=()=>deck.style.setProperty('--cw',Math.round(Math.min(innerWidth*.8,340,(innerHeight-270)*.6))+'px');size();onresize=()=>deck.isConnected&&size();
  $('#use').innerHTML=useHTML(P);const again=()=>{S.picks=null;viewDraw();scrollTo(0,0)};$('#again').onclick=$('#again0').onclick=again;
  let cur=-1;const show=i=>{if(i===cur)return;cur=i;$('#facts').innerHTML=facts(P[i]);$$('.dots i').forEach((d,k)=>d.classList.toggle('on',k===i))};
  const near=()=>{const c=deck.scrollLeft+deck.clientWidth/2;let b=0,m=1e9;$$('.slot',deck).forEach((s,i)=>{const x=Math.abs(s.offsetLeft+s.offsetWidth/2-c);if(x<m){m=x;b=i}});return b};
  if(S.fresh){S.fresh=false;const F=$$('.flip',deck),ready=Promise.all($$('img',deck).map(i=>i.decode?i.decode().catch(()=>{}):0));$('#facts').style.opacity=0;Promise.race([ready,new Promise(r=>setTimeout(r,1500))]).then(()=>{F.forEach((f,i)=>setTimeout(()=>f.classList.add('up'),still?0:260+i*260));setTimeout(()=>{const x=$('#facts');if(x){x.style.transition='opacity .5s';x.style.opacity=1}},still?0:900)})}
  show(0);let q=0;deck.onscroll=()=>{cancelAnimationFrame(q);q=requestAnimationFrame(()=>deck.isConnected&&show(near()))};
}
/* ---- 配方 ---- */
function viewMix(){
  if(S.need)return viewNeed();
  app.innerHTML=`<section><div class="bar"><h1>配方</h1></div><p class="lead">今天哪裡需要照顧？</p><div class="needs">${NEEDS.map(n=>`<button type="button" class="need" data-need="${n.id}"><img class="b" src="img/b_${n.oil}_0.webp" alt=""><img class="p" src="img/p_${n.oil}.webp" alt=""><span>${n.zh}</span></button>`).join('')}</div><p class="fine">這裡是芳療參考，不能代替看醫生。</p></section>`;
}
/* 一滴算 0.05 ml。總滴數照比例分，依蘭和香蜂草另外守住上限 */
function drops(parts,ml,pct){
  const total=Math.max(1,Math.round(ml*20*pct/100)),sum=parts.reduce((s,p)=>s+p[1],0),cap=id=>CAP[id]?Math.floor(ml*20*CAP[id]/100+1e-9):1e9;
  const a=parts.map(([id,w])=>{const x=total*w/sum;return{id,x,d:Math.min(Math.floor(x),cap(id))}});let left=total-a.reduce((s,q)=>s+q.d,0);
  while(left>0){const c=a.filter(q=>q.d<cap(q.id)).sort((p,q)=>(q.x-q.d)-(p.x-p.d))[0];if(!c)break;c.d++;left--}
  return{total:a.reduce((s,q)=>s+q.d,0),by:Object.fromEntries(a.map(q=>[q.id,q.d]))}}
function viewNeed(){
  const n=NEEDS.find(x=>x.id===S.need),v=n.v[S.ver];if(S.ml===null){S.ml=v.ml||10;S.pct=v.pct||2}
  const ids=(v.p||v.d||v.r||[]).map(x=>x[0]),kind=v.k||'mix';
  const caut=[...n.care];if(kind==='mix'&&ids.includes('orange'))caut.push('有台灣香橙：擦了 12 小時內避開日曬。');if(kind==='mix'&&ids.includes('turmeric'))caut.push('薑黃會染色，等乾了再穿淺色衣服。');if(ids.includes('frankincense')||(kind==='ready'&&n.id==='head'))caut.push((ids.includes('frankincense')?'乳香':'容解')+'睡前不用。');if(kind==='mix')caut.push('第一次用，先在手臂內側試一小點，等一天。');if(ids.some(i=>O[i].skin==='no'))caut.push(ids.filter(i=>O[i].skin==='no').map(i=>O[i].zh).join('、')+'只聞，不碰到皮膚。');
  app.innerHTML=`<section><div class="bar"><button type="button" class="back" id="back">${chev}配方</button></div><h1>${n.zh}</h1>${n.first?`<p class="first">${n.first}</p>`:''}<div style="margin-top:16px">${seg('ver',n.v.map((x,i)=>[i,x.n]),S.ver)}</div><p class="vt">${v.t}</p><div class="box" id="mixbox"></div><h2>怎麼做</h2>${list(n.how,'ol')}${caut.length?`<h2>注意</h2>${list(caut)}`:''}<h2>什麼時候看醫生</h2><div class="doc">${list(n.doc)}</div><h2>根據</h2><p class="fine" style="margin:0 0 4px">🌿 配方的搭配來自芳療經驗。🔬 下面是相關研究和醫療資料，要連網才打得開。</p><ul class="refs">${n.ref.map(k=>`<li><a href="${R[k][1]}" target="_blank" rel="noopener">${R[k][0]}</a></li>`).join('')}</ul><p class="fine">這裡是芳療參考，不能代替看醫生。</p></section>`;
  $('#back').onclick=()=>{S.need=null;viewMix();scrollTo(0,S.my||0)};fillMix(n,v,kind);
}
function fillMix(n,v,kind){
  const box=$('#mixbox'),oil=(id,why,q)=>`<li class="${q===0?'off':''}">${thumb(id)}<div><b>${O[id].zh}</b><small>${q===0?'這瓶太小，先不放':why}</small></div>${q===undefined?'':`<strong>${q}<u>滴</u></strong>`}</li>`,baseLi=(ml,b)=>`<li><span class="th base"></span><div><b>${BASES[b||'jojoba']}</b><small>基底油</small></div>${ml?`<strong>${ml}<u>ml</u></strong>`:''}</li>`;
  if(kind==='smell')box.innerHTML=`<ul class="oils" style="border-top:0;margin-top:-6px">${v.d.map(([id,q])=>oil(id,O[id].scent,q)).join('')}</ul><p style="margin-top:12px">${v.s||SNIFF}</p>`;
  else if(kind==='ready')box.innerHTML=`<ul class="oils" style="border-top:0;margin-top:-6px">${v.r.map(([id,w])=>oil(id,w)).join('')}</ul><p class="sum">現成的，不用調。</p>`;
  else if(kind==='plain')box.innerHTML=`<ul class="oils" style="border-top:0;margin-top:-6px">${baseLi(0,v.base)}</ul><p style="margin-top:12px">${v.s}</p>`;
  else if(kind==='steps')box.innerHTML=list(v.s,'ol');
  else{const max=v.max||6,min=max<=1?.5:1;box.innerHTML=`<div class="row"><span>瓶子大小</span></div><div class="chips" data-seg="ml">${[5,10,15,30,50].map(m=>`<button type="button" data-v="${m}" aria-pressed="${m===S.ml}" aria-label="${m} 毫升">${m}</button>`).join('')}</div><div class="row"><label for="pct">濃度</label><output id="po"></output></div><input type="range" id="pct" min="${min}" max="${max}" step=".5" value="${S.pct}"><ul class="oils" id="ol" aria-live="polite"></ul><p class="sum" id="sm"></p>`;
    const paint=()=>{const k=drops(v.p,S.ml,S.pct),real=Math.round(k.total*5/S.ml*10)/10;$('#po').textContent=S.pct+'%';$('#ol').innerHTML=baseLi(S.ml,v.base)+v.p.map(([id,,w])=>oil(id,w,k.by[id])).join('');$('#sm').textContent=`共 ${k.total} 滴，實際約 ${real}%。`+(S.pct>5?'每天連續擦，建議 5% 以下。':'')};
    $('#pct').oninput=e=>{S.pct=+e.target.value;paint()};box.paint=paint;paint()}
}
/* ---- 紀錄 ---- */
function viewLog(){
  const day=t=>new Date(t).toLocaleDateString('zh-TW',{month:'long',day:'numeric',weekday:'short'}),hm=t=>new Date(t).toLocaleTimeString('zh-TW',{hour:'2-digit',minute:'2-digit',hour12:false}),ok=log.filter(e=>e&&Array.isArray(e.p)&&e.p.every(p=>O[p[0]]));
  app.innerHTML=`<section><div class="bar"><button type="button" class="back" id="back">${chev}抽卡</button></div><h1>紀錄</h1>${ok.length?`<ul class="log">${ok.map(e=>`<li><span class="ths">${e.p.map(p=>thumb(p[0],p[1])).join('')}</span><div><b>${e.p.map(p=>O[p[0]].zh).join('、')}</b><small>${day(e.t)} ${hm(e.t)}</small></div></li>`).join('')}</ul><button type="button" class="ghost" id="clr">清除全部紀錄</button>`:'<p class="empty">還沒有紀錄。抽一張牌，就會記在這裡。</p>'}<p class="fine">紀錄只存在這支手機裡。刪掉主畫面的圖示，紀錄也會不見。</p></section>`;
  $('#back').onclick=()=>go('draw');const c=$('#clr');if(c)c.onclick=()=>{if(c.dataset.sure){log=[];store.set('log',log);viewLog()}else{c.dataset.sure=1;c.textContent='再按一次，確定清除'}};
}
/* ---- 切換 ---- */
function go(t){S.tab=t;({draw:viewDraw,mix:viewMix,log:viewLog})[t]();$$('.tabs button').forEach(b=>b.dataset.tab===(t==='log'?'draw':t)?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));scrollTo(0,0)}
$('.tabs').onclick=e=>{const b=e.target.closest('button');if(!b)return;const t=b.dataset.tab;if(t==='mix'&&S.tab==='mix')S.need=null;if(t==='draw'&&S.tab==='draw')S.picks=null;go(t)};
app.addEventListener('click',e=>{
  const nd=e.target.closest('[data-need]');if(nd){S.my=scrollY;S.need=nd.dataset.need;S.ver=0;S.ml=S.pct=null;viewNeed();scrollTo(0,0);return}
  const b=e.target.closest('[data-seg] button');if(!b)return;const g=b.parentNode,v=b.dataset.v;$$('button',g).forEach(x=>x.setAttribute('aria-pressed',x===b));
  if(g.dataset.seg==='n'){S.n=+v;store.set('n',S.n);buildFan()}
  if(g.dataset.seg==='use'){S.use=v;$('#use').innerHTML=useHTML(S.picks)}
  if(g.dataset.seg==='ver'){S.ver=+v;S.ml=S.pct=null;const y=scrollY;viewNeed();scrollTo(0,y);const f=$(`[data-seg=ver] [data-v="${v}"]`);f&&f.focus({preventScroll:true})}
  if(g.dataset.seg==='ml'){S.ml=+v;$('#mixbox').paint()}
});
/* ---- 安裝與離線 ---- */
const standalone=navigator.standalone===true||matchMedia('(display-mode:standalone)').matches;
function installTip(){return standalone||store.get('hideTip',0)?'':'<div class="inst" id="inst"><span>用 Safari 的分享按鈕，選「加入主畫面」，就會變成 App。裝好後連網打開一次，之後沒網路也能用。</span><button type="button" aria-label="關閉提示" onclick="store.set(\'hideTip\',1);this.parentNode.remove();buildFan()">×</button></div>'}
let tt;function toast(m,label,fn){const t=$('#toast');t.textContent=m;if(label){const b=document.createElement('button');b.type='button';b.textContent=label;b.onclick=fn;t.append(b)}t.classList.add('on');clearTimeout(tt);if(!label)tt=setTimeout(()=>t.classList.remove('on'),3800)}
if('serviceWorker'in navigator&&location.protocol!=='file:'){
  const had=!!navigator.serviceWorker.controller;let asked=false;
  navigator.serviceWorker.register('sw.js').then(r=>{const w=s=>s&&s.addEventListener('statechange',()=>{if(s.state==='installed'&&had)toast('有新版本','更新',()=>{asked=true;s.postMessage('go')})});w(r.installing);r.addEventListener('updatefound',()=>w(r.installing));if(r.waiting&&had)toast('有新版本','更新',()=>{asked=true;r.waiting.postMessage('go')})}).catch(()=>{});
  navigator.serviceWorker.ready.then(()=>{if(!store.get('off',0)){store.set('off',1);toast('準備好了，沒網路也能用')}});
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(asked)location.reload()});
  if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{});
}
go('draw');
