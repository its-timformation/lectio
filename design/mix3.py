P='/home/claude/t/mix/index.html';s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
css='''<style>
/* ---------- wide screens: panels at the side, verse options beside the verse ---------- */
#pop,#eL,#eR{display:none}
.wide{--cw:min(var(--w),calc(100vw - 32px));--ml:calc((100vw - var(--cw))/2);--mid:calc(var(--ml) + var(--cw)/2)}
.wide.open{--cw:min(var(--w),calc(100vw - 452px));--ml:max(16px,min(calc((100vw - var(--cw))/2),calc(100vw - 436px - var(--cw))))}
.wide .in{max-width:none;width:var(--cw);margin:0 0 0 var(--ml);transition:margin-left .48s var(--e)}
.wide :is(#bar,#back,#say,#big .scr){left:var(--mid)}
.wide #bar{transition:transform .45s var(--e),opacity .3s,left .48s var(--e)}
.wide #shade{display:none}.wide.broad #shade{display:block}
.wide #sheet{left:auto;right:16px;top:16px;bottom:16px;width:404px;padding-bottom:0;border-radius:24px;border:1px solid color-mix(in srgb,var(--fg) 7%,transparent);box-shadow:0 2px 8px rgba(30,20,8,.06),0 12px 40px rgba(30,20,8,.16);display:flex;flex-direction:column;transform:translateX(calc(100% + 48px));transition:transform .48s var(--e),visibility 0s .48s}
.wide #sheet.up{transform:none;transition:transform .48s var(--e)}
.wide.broad #sheet{width:min(1180px,calc(100vw - 32px))}
.wide #hand{display:none}.wide #grip{cursor:default;padding:12px 12px 6px;touch-action:auto}
.wide #panes{flex:1;height:auto!important;min-height:0}
.wide :is(.trow,.foot1>.mine){max-width:640px}
.wide #pic{max-height:46vh}
/* verse options */
.wide #pop{display:block;position:fixed;z-index:6;width:304px;border-radius:22px;border:1px solid color-mix(in srgb,var(--fg) 7%,transparent);box-shadow:0 2px 8px rgba(30,20,8,.06),0 12px 36px rgba(30,20,8,.18);opacity:0;visibility:hidden;transform:translateY(6px) scale(.985);transition:opacity .2s,transform .3s var(--e),visibility 0s .2s}
.wide #pop::before{content:"";position:absolute;z-index:-1;inset:-48px;clip-path:inset(48px round 21px);background:color-mix(in srgb,var(--gt) 72%,transparent);-webkit-backdrop-filter:blur(9px) saturate(1.5);backdrop-filter:blur(9px) saturate(1.5);pointer-events:none}
.wide #pop.pick{opacity:1;visibility:visible;transform:none;transition:opacity .2s,transform .3s var(--e)}#pop.pick #act{display:block;animation:none}
.wide #pop :is(.do button,.x){color:var(--fg)}
.wide.noting #pop{opacity:0;visibility:hidden}
@media(prefers-reduced-transparency:reduce){.wide #pop::before{background:var(--card)}}
.wide[data-hc] #pop::before{background:var(--card)}
/* arrows at the edges */
@media(hover:hover) and (min-width:1100px){.wide :is(#eL,#eR){display:grid;place-items:center;position:fixed;z-index:3;top:50%;width:52px;height:52px;margin-top:-26px;border-radius:50%;color:var(--muted);opacity:.55;transition:opacity .25s,background-color .25s,right .48s var(--e)}
.wide #eL{left:20px}.wide #eR{right:20px}.wide.open #eR{right:440px}.wide :is(#eL,#eR):hover{opacity:1;background:var(--sub)}.wide :is(#eL,#eR):disabled{opacity:0}
.wide.open #eL,.wide.open #eR{opacity:0;pointer-events:none}
.wide #pop.pick~:is(#eL,#eR){opacity:0;pointer-events:none}}
@media(hover:hover){.wide .v:not([data-h]):not(.sel):not(.now):hover{background:color-mix(in srgb,var(--fg) 4%,transparent)}.wide .row:hover{background:color-mix(in srgb,var(--fg) 5%,transparent)}}
.row[aria-current]{background:color-mix(in srgb,var(--accent) 12%,transparent)!important}
/* compare in columns */
.cols{display:grid;grid-template-columns:44px repeat(var(--n),minmax(230px,1fr));font-family:var(--fb);font-size:calc(18px*var(--us));line-height:1.6}
.cols>*{padding:12px 18px 12px 0;border-top:1px solid var(--line)}.cols b{position:sticky;top:-6px;z-index:1;padding:12px 18px 10px 0;border:0;background:var(--card);font:600 calc(15px*var(--us))/1.4 var(--fu)}.cols b small{display:block;font-weight:400;font-size:calc(13.5px*var(--us));color:var(--muted)}
.cols u{text-decoration:none;font:600 calc(14px*var(--us))/2 var(--fu);color:var(--accent)}.cols i{color:var(--muted)}
.pane.wd{overflow:auto}
</style>
'''
j=s.index('<script>\nconst CONFIG');k=s.rindex('</head>',0,j);s=s[:k]+css+s[k:]
arrow=lambda i,d:f'<button id="{i}" aria-hidden="true" tabindex="-1"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="{d}"/></svg></button>'
r('<nav id="bar" aria-label="Bible">','<div id="pop" role="region" aria-label="Chosen verses"></div>'+arrow('eL','m15 18-6-6 6-6')+arrow('eR','m9 18 6-6-6-6')+'\n<nav id="bar" aria-label="Bible">')
# ---- which layout
r("/* the bar steps aside while reading */","""/* wide screens (and tablets held sideways) get a side panel; everything else keeps the phone layout */
const WQ=matchMedia('(min-width:960px) and (min-aspect-ratio:1/1)');let wide=false;
const top1=()=>stack.at(-1),broad=()=>wide&&stack.some(x=>x.k==='compare'&&x.a.all);
function suit(){if(WQ.matches===wide)return;if(stack.length)hide();clear();wide=WQ.matches;root.classList.toggle('wide',wide);(wide?$('pop'):$('bar')).append($('act'));$('bar').classList.remove('pick');$('pop').classList.remove('pick');wide?$('sheet').removeAttribute('aria-modal'):$('sheet').setAttribute('aria-modal','true');finish();place(0)}
WQ.addEventListener('change',suit);
/* the options sit beside the column if there's room, otherwise just under or over the verse */
let anchor=0;
function beside(){if(!wide||!sel.size)return;const p=$('pop'),v=sel.has(anchor)?anchor:Math.max(...sel),q=[...pg[1].querySelectorAll(`[data-v="${v}"]`)],c=pg[1].querySelector('.in');if(!q.length||!c)return;
 const a=q[0].getClientRects()[0],z=q.at(-1).getBoundingClientRect(),o=c.getBoundingClientRect(),w=p.offsetWidth,h=p.offsetHeight,lim=innerWidth-(root.classList.contains('open')?428:0);let x,y=a.top-14;
 if(o.right-12+w+8<=lim)x=o.right-12;else if(o.left+12-w-8>=0)x=o.left+12-w;else{x=o.left+(o.width-w)/2;y=z.bottom+10;if(y+h>innerHeight-96)y=a.top-h-10}
 p.style.left=x+'px';p.style.top=Math.max(12,Math.min(innerHeight-h-12,y))+'px'}
stage.addEventListener('scroll',e=>{if(e.target===pg[1])beside()},{capture:true,passive:true});addEventListener('resize',beside);
stage.addEventListener('transitionend',e=>{if(e.propertyName==='margin-left')beside()});
stage.addEventListener('mousedown',e=>{if(e.shiftKey&&e.target.closest('.v'))e.preventDefault()});
addEventListener('pointermove',e=>{if(wide&&e.pointerType==='mouse'&&e.clientY>innerHeight-110&&$('bar').classList.contains('off'))bar(1)},{passive:true});
$('eL').onclick=()=>turn(-1);$('eR').onclick=()=>turn(1);
/* two fingers sideways on a trackpad. A flick keeps sending movement after it ends, so wait for it to die down */
let wh=null,wt,rest1=null;
stage.addEventListener('wheel',e=>{const dx=e.deltaX,n=Math.abs(dx),now=performance.now();if(e.ctrlKey||e.shiftKey||!wh&&n<=Math.abs(e.deltaY)*1.2)return;e.preventDefault();
 if(rest1){if(now-rest1.t<160&&!(n>24&&n>rest1.n*1.8)){rest1={t:now,n};return}rest1=null}
 if(!wh){finish();wh={x:0};wake(pg[dx>0?2:0])}wh.x-=dx;let x=wh.x;const d=x<0?1:-1,ok=step(at,d);if(!ok)x=Math.max(-60,Math.min(60,x*.22));clearTimeout(wt);
 if(ok&&Math.abs(x)>Math.min(180,innerWidth*.2)){wh=null;rest1={t:now,n};return turn(d,360)}
 place(x);wt=setTimeout(()=>{wh=null;place(0,300)},130)},{passive:false});

/* the bar steps aside while reading */""")
# ---- choosing
r("$('bar').classList.toggle('pick',sel.size>0);stage.classList","(wide?$('pop'):$('bar')).classList.toggle('pick',sel.size>0);stage.classList")
r("$('sw').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',cur?.h===b.dataset.h))}\nstage","$('sw').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',cur?.h===b.dataset.h));\n if(wide){beside();const t=top1();if(t?.k==='compare'&&!t.a.all){t.a={...at,v:a};head();redraw('compare')}}}\nstage")
r("const n=+v.dataset.v;if(!sel.size&&","const n=+v.dataset.v;if(e.shiftKey&&sel.size&&anchor){pg[1].querySelectorAll('.v').forEach(x=>{const m=+x.dataset.v;if(m>=Math.min(n,anchor)&&m<=Math.max(n,anchor))sel.add(m)});return pick()}anchor=n;if(!sel.size&&")
# ---- panels
r("function show(k,a){","function show(k,a){if(wide&&stack.length){const o=stack[0].k===k&&/^(menu|books|search|voice)$/.test(k)&&stack.length===1;if(o)return hide();tidy();full=false}")
r("stage.inert=$('bar').inert=true;(k==='search'","root.classList.add('open');stage.inert=$('bar').inert=!wide||broad();if(wide)beside();(k==='search'")
r("full=false;sh.classList.remove('full');sh.classList.remove('up','drag')","root.classList.remove('open','broad','noting');full=false;sh.classList.remove('full');sh.classList.remove('up','drag')")
r("function head(){const s=stack.at(-1),v=V[s.k];","function head(){const s=stack.at(-1),v=V[s.k];root.classList.toggle('broad',broad());root.classList.toggle('noting',s.k==='note'||s.k==='share');")
r("if(e.key==='Tab'){","if(e.key==='Tab'&&(!wide||broad())){")
r("if(stack.length||e.metaKey","if(stack.length&&(!wide||broad())||e.metaKey")
r("back=null;hide();go({b,c},v)}","const stay1=wide&&/^(search|saved|notes)$/.test(stack.at(-1).k);if(stay1){sh.querySelectorAll('.row[aria-current]').forEach(x=>x.removeAttribute('aria-current'));if(t.matches('.row'))t.setAttribute('aria-current','true')}else{back=null;hide()}go({b,c},v)}")
r("gr.addEventListener('pointerdown',e=>{","gr.addEventListener('pointerdown',e=>{if(wide)return;")
r("pu=q&&e.touches.length===1","pu=!wide&&q&&e.touches.length===1")
r("const paint=()=>","const paint=()=>{paint0();if(wide&&/^(saved|notes|menu)$/.test(top1()?.k))redraw(top1().k)};\nconst paint0=()=>")
r("function settle(){clearTimeout(stay);","function settle(){{const t=wide&&stack.at(-1);if(t?.k==='compare'&&t.a.all&&(t.a.b!==at.b||t.a.c!==at.c)){t.a={...at,v:[],all:true};head();redraw('compare')}$('eL').disabled=!step(at,-1);$('eR').disabled=!step(at,1)}clearTimeout(stay);")
# ---- compare in columns
r("return off.map(s=>`<p class=\"hint\">${fell.get(id(a,s))}</p>`).join('')+a.v.map(","const cell=(v,s)=>esc(verse(a,v,s))||(have(a,s).r?.[v]?'<i>With verse '+have(a,s).r[v]+'</i>':'<i>Not in this translation</i>');if(wide)return off.map(s=>`<p class=\"hint\">${fell.get(id(a,s))}</p>`).join('')+`<div class=\"cols\" style=\"--n:${ok.length}\"><b><span class=\"sr\">Verse</span></b>${ok.map(s=>`<b>${esc(tr(s).a)}<small>${esc(tr(s).n)}</small></b>`).join('')}${a.v.map(v=>`<u>${v}</u>`+ok.map(s=>`<div>${cell(v,s)}</div>`).join('')).join('')}</div>`;return off.map(s=>`<p class=\"hint\">${fell.get(id(a,s))}</p>`).join('')+a.v.map(")
r("style();jump(at,begin);","suit();style();jump(at,begin);")
r("color-mix(in srgb,var(--fg) 52%,var(--bg))","color-mix(in srgb,var(--fg) 64%,var(--bg))")
r("function redraw(k){","const reach1=()=>{const t=top1();if(broad()&&t.k==='compare'){t.e.tabIndex=0;t.e.setAttribute('aria-label','Translations side by side');t.e.setAttribute('role','region')}};\nfunction redraw(k){setTimeout(reach1);")
open(P,'w').write(s)
