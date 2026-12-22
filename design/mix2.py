import re
P='/home/claude/t/mix/index.html';s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
s=s.replace("background:var(--bg);transition:background-color .4s}","background:var(--bg)}").replace("${EASE},background-color .4s`","${EASE}`").replace("transition:background-color .4s,color .4s}","}")
# ================= css: menus and bar follow the device's text size
j=s.index('<script>\nconst CONFIG');css,js=s[:j],s[j:]
SKIP=re.compile(r'\.tx|\.num|#big|\.hd|h1|sup|@|\.ttl|\.in |\.ring|\.tg|#hand|:root(\[|$)|input|\.dab|\.cr|\.on\b|\.pin|\.sr')
def rule(m):
    sel,d=m.group(1),m.group(2)
    if SKIP.search(sel) and not re.search(r':root\[data-look="4"\] (#top|#at)',sel): return m.group(0)
    u='--ub' if re.search(r'#(nav|hear|act|at|hY|nt|bar)\b',sel) else '--us'
    d=re.sub(r'font-size:(\d+(?:\.\d+)?)px',lambda k:f'font-size:calc({k[1]}px*var({u}))',d)
    d=re.sub(r'(font:[^;]*?)(\d+(?:\.\d+)?)px(?=[/ ])',lambda k:f'{k[1]}calc({k[2]}px*var({u}))',d)
    d=re.sub(r'(?<![-\w])((?:min-)?height:)(4[4-9]|5\d|6\d|7[0-8])px',lambda k:f'{k[1]}calc({k[2]}px*var({u}))',d)
    return sel+'{'+d+'}'
css=re.sub(r'([^{}]+)\{([^{}]*)\}',rule,css)
new='''<style>
:root{--us:1;--ub:1}
:root[data-look="4"] .tx{font-size:calc(var(--size)*.95*var(--us))}
.huge .acts,.huge .mine,.huge .th{grid-template-columns:repeat(2,minmax(0,1fr))}.huge .mine{grid-template-columns:1fr}.huge .mine .card{min-height:0}.huge .seg.s{flex-direction:column;border-radius:22px}.huge .seg.s::before{display:none}.huge .seg.s [aria-pressed=true]{background:var(--card)}
.huge .today{flex-wrap:wrap}.huge .today .a{padding-right:14px}.huge .today .r{margin:0 16px 16px}
/* books: one to a line, chapters as plain numbers */
.bpg{padding-top:4px}
.bpg .bk{display:block;margin:0 0 6px}.bpg h3{margin:22px 4px 2px;font-size:calc(14px*var(--us))}.bpg h3:first-child{margin-top:4px}
.bpg .bk>button{display:flex;justify-content:space-between;width:100%;min-height:calc(54px*var(--us));padding:0 4px;border-radius:0;border-bottom:1px solid var(--line);font-size:calc(18px*var(--us));font-weight:500;background:none!important}
.bpg .bk>button em{font-style:normal;font-weight:400;font-size:calc(15px*var(--us));color:var(--muted);transition:opacity .2s}
.bpg .bk>button[aria-expanded=true]{border-color:transparent;font-weight:700;background:none!important}.bpg [aria-expanded=true] em{opacity:0}
.bpg .bk>button:active{color:var(--accent)}
.fold{border-bottom:1px solid transparent}.fold.open{border-color:var(--line)}
.fold .grid{grid-template-columns:repeat(auto-fill,minmax(calc(48px*var(--us)),1fr));gap:0;margin:0;padding:0 0 12px}.fold{margin:0 -8px}.bpg .bk .fold.open{border:0;box-shadow:inset 8px 0 0 transparent;background:linear-gradient(var(--line),var(--line)) 8px 100%/calc(100% - 16px) 1px no-repeat}
.fold .grid button{height:calc(48px*var(--us));display:grid;place-items:center;background:none!important;font-size:calc(17px*var(--us));font-weight:500;color:var(--fg);border-radius:50%}
.fold .grid button:active{color:var(--accent)}.fold .grid [aria-current]{background:none!important;color:var(--on);position:relative;isolation:isolate;font-weight:700}
.fold .grid [aria-current]::before{content:"";position:absolute;z-index:-1;left:50%;top:50%;width:calc(38px*var(--us));height:calc(38px*var(--us));transform:translate(-50%,-50%);border-radius:50%;background:var(--accent)}
.lately{flex:none;display:flex;align-items:center;gap:2px;overflow-x:auto;scrollbar-width:none;padding:0 20px;margin:-6px 0 8px}.lately::-webkit-scrollbar{display:none}.lately span{flex:none;color:var(--muted);font-size:calc(14px*var(--us));margin:0 8px 0 4px}.lately button{flex:none;min-height:44px;padding:0 10px;border-radius:14px;font-size:calc(15px*var(--us));font-weight:600;color:var(--accent);white-space:nowrap}
/* choosing verses by keyboard, screen reader, or press and drag */
.v:has(.vb:focus-visible){outline:2px solid var(--accent);outline-offset:3px}.vb{padding:0;border:0}
.v .vb.sr{white-space:nowrap}
@media(pointer:coarse){.tx{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}}
.holding #bar{transform:translate(-50%,calc(100% + 40px));opacity:0;pointer-events:none}
/* plans, ticked by hand */
.tickday{display:flex;align-items:center;gap:12px;margin:34px 0 0;width:100%;min-height:64px;padding:10px 18px;border-radius:20px;background:var(--sub);text-align:left;font:600 calc(16px*var(--us))/1.35 var(--fu)}.tickday small{display:block;font-weight:400;font-size:calc(14px*var(--us));color:var(--muted)}
.box{flex:none;width:28px;height:28px;border-radius:9px;border:2px solid var(--muted);display:grid;place-items:center;color:transparent;transition:background-color .25s,border-color .25s}.box svg{width:18px;height:18px;stroke-width:3.2}[aria-pressed=true]>.box{background:var(--accent);border-color:var(--accent);color:var(--on)}
.pl .day{display:flex;align-items:center;gap:12px;width:100%;margin-top:6px;padding:0;border:0;border-radius:0;min-height:calc(52px*var(--us));text-align:left;font-size:calc(17px*var(--us))}.pl .day span:last-child{flex:1}
.pl .late{margin:8px 0 0;font-size:calc(15px*var(--us));color:var(--muted)}
.pg{overflow-x:hidden}.in{overflow-x:clip}.v .vb.sr{width:0;margin:0}
.pl div{flex-wrap:wrap}.pl div button{white-space:nowrap;padding:0 16px}
/* the bar floats: a crisp edge, a lit rim and a real shadow */
:root[data-g="1"] :is(#bar,#back){border:1px solid color-mix(in srgb,var(--fg) 7%,transparent)!important;box-shadow:0 2px 8px rgba(30,20,8,.06),0 12px 36px rgba(30,20,8,.16)!important}
:root[data-g="1"][data-t=night] :is(#bar,#back){border-color:rgba(255,240,215,.1)!important;box-shadow:0 2px 8px rgba(0,0,0,.35),0 14px 40px rgba(0,0,0,.6)!important}
:root[data-g="1"] :is(#bar,#back)::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;box-shadow:inset 0 1px 0 rgba(255,255,255,.45)}
:root[data-g="1"][data-t=night] :is(#bar,#back)::after{box-shadow:inset 0 1px 0 rgba(255,240,215,.06)}
:root[data-g="1"] :is(#bar:not(.pick),#back)::before{background:color-mix(in srgb,var(--gt) 64%,transparent)}
#bar,#bar.pick{border-radius:var(--br)!important}#back{border-radius:22px!important}:root[data-g="1"] #bar::before{clip-path:inset(48px round calc(var(--br) - 1px))}:root[data-g="1"] #back::before{clip-path:inset(48px round 21px)}:root[data-g="1"] #bar::after{border-radius:calc(var(--br) - 1px)}:root[data-g="1"] #back::after{border-radius:21px}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
.sz{touch-action:pan-y;gap:4px}.sz button{flex:none;width:44px;height:44px;border-radius:50%;font-weight:600;font-size:15px}.sz button+*{}.sz button:last-child{font-size:25px}@media(pointer:coarse){#size{pointer-events:none}}
.snug #hand{cursor:default}
/* the menu's footer keeps its place at the bottom */
.pane.foot1{min-height:100%;display:flex;flex-direction:column;padding-bottom:0}.foot1>*{flex:none}
.foot1 .end{position:sticky;bottom:0;z-index:1;margin:auto -20px 0;padding:4px 24px 8px;justify-content:space-between;border-top:1px solid var(--line);background:var(--card)}
.foot1 .bkup{margin-bottom:16px}
/* sliding through chapters: the same reference as the page header, on glass, with a line to show where you are */
#big{display:block;padding:0;background:color-mix(in srgb,var(--bg) 45%,transparent);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}
#big .scr{position:absolute;left:50%;bottom:calc(env(safe-area-inset-bottom) + 92px*var(--ub));width:min(384px,calc(100% - 24px));padding:22px 24px 16px;border-radius:28px;background:var(--card);border:1px solid color-mix(in srgb,var(--fg) 7%,transparent);box-shadow:0 2px 8px rgba(30,20,8,.06),0 12px 36px rgba(30,20,8,.16);transform:translate(-50%,16px) scale(.97);transition:transform .35s var(--e)}
#big.up .scr{transform:translate(-50%,0)}
#big p{margin:0 0 18px;display:flex;align-items:baseline;justify-content:center;flex-wrap:wrap;gap:0 .24em;font:700 42px/1.1 DM,sans-serif;letter-spacing:-.035em}
#big p b{font:inherit;letter-spacing:inherit;text-indent:0;color:var(--fg)}#big p span{font:inherit;color:var(--accent);font-variant-numeric:tabular-nums lining-nums}
#big i{display:block;position:relative;height:12px;margin:0 7px}
#big i::after{content:"";position:absolute;top:0;bottom:0;left:calc(-50%/var(--k));right:calc(-50%/var(--k));background:radial-gradient(circle,color-mix(in srgb,var(--fg) 34%,transparent) 1.7px,transparent 2.2px) 0 50%/calc(100%/(var(--k) + 1)) 100%}
#big i::before{content:"";position:absolute;left:0;top:5px;height:2px;width:calc(var(--f)*100%);border-radius:2px;background:var(--accent);transition:width .12s linear}
#big.many i::after{display:none}#big u{z-index:1}#big.lg p{font-size:30px}
#big.many i{background:linear-gradient(var(--line),var(--line)) 0 50%/100% 2px no-repeat}
#big u{position:absolute;top:-2px;left:calc(var(--f)*100%);width:16px;height:16px;margin-left:-8px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 4px var(--card);transition:left .12s linear}
#big small{display:flex;justify-content:space-between;margin-top:8px;font-size:14px;color:var(--muted)}#big em{font-style:normal;min-width:14px;text-align:center}
.li.bkup{margin-top:10px;padding:0 16px;font-weight:600;font-size:calc(16px*var(--us));border-radius:20px;background:color-mix(in srgb,var(--fg) 4.5%,transparent)}
.say2{font-size:calc(16px*var(--us));line-height:1.55;margin:4px 4px 16px;color:var(--muted)}
</style>
'''
k=css.rindex('</head>');css=css[:k]+new+css[k:]
css=css.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="text-scale" content="scale">',1) if '<meta charset="utf-8">' in css else css.replace('<title>','<meta name="text-scale" content="scale">\n<title>',1)
css=css.replace('<b>1×</b>Speed</button>','<b>1×</b><span>Options</span></button>').replace('<b id="ref"></b>','<b id="ref" aria-live="polite"></b>')
s=css+js
# ================= 1 a button in front of every verse
r("""const n=seen.has(v)""","""const n=seen.has(v)""",0)
r("n=seen.has(v)||v===1&&!look.vl?'':`<sup>${ks.s?.[v]||v}</sup>`;seen.add(v);return`<span class=\"v\" data-v=\"${v}\"${m?` data-h=\"${m}\"`:''}>${n}","n=(seen.has(v)?'':`<button class=\"vb sr\" tabindex=\"${seen.size?-1:0}\" aria-pressed=\"false\">${vname(p,v,ks)}</button>`)+(seen.has(v)||v===1&&!look.vl?'':`<sup aria-hidden=\"true\">${ks.s?.[v]||v}</sup>`);seen.add(v);return`<span class=\"v\" data-v=\"${v}\"${m?` data-h=\"${m}\"`:''}>${n}")
r("function drawn(e){","const vname=(p,v,ks)=>{const h=tint(p,v),k=holds(p,v);return'Verse '+(ks?.s?.[v]||v)+(h?', '+COL[h][0].toLowerCase()+' highlight':k?', saved':'')};\nfunction drawn(e){")
r("e.classList.toggle('sel',sel.has(+e.dataset.v)));","{const on=sel.has(+e.dataset.v);e.classList.toggle('sel',on);e.querySelector('.vb')?.setAttribute('aria-pressed',on)});")
r("h?x.dataset.h=h:x.removeAttribute('data-h')}));","h?x.dataset.h=h:x.removeAttribute('data-h');const q=x.querySelector('.vb');if(q)q.textContent=vname(e._p,+x.dataset.v,have(e._p))}));")
r("addEventListener('keydown',e=>{if(e.key==='Escape')","""stage.addEventListener('keydown',e=>{const b=e.target.closest?.('.vb');if(!b||!/^(ArrowDown|ArrowUp|Home|End)$/.test(e.key))return;e.preventDefault();const a=[...pg[1].querySelectorAll('.vb')],i=a.indexOf(b),n=a[{ArrowDown:i+1,ArrowUp:i-1,Home:0,End:a.length-1}[e.key]];if(!n)return;b.tabIndex=-1;n.tabIndex=0;n.focus({preventScroll:true});const c=n.parentNode.getBoundingClientRect();if(c.top<80||c.bottom>innerHeight-200)pg[1].scrollBy({top:c.top-innerHeight*.35})});
addEventListener('keydown',e=>{if(e.key==='Escape')""")
# ================= 2 text size
r("ls:'normal'};","ls:'normal',ui:'auto'};")
r("function style(){","""/* the device's own text size: Apple's body text, or the browser's default size */
const asks=()=>{const e=document.createElement('p');e.style.cssText='position:absolute;visibility:hidden;font:medium serif';document.body.append(e);let k=parseFloat(getComputedStyle(e).fontSize)/16;if(CSS.supports('font','-apple-system-body')){e.style.font='-apple-system-body';k=Math.max(k,parseFloat(getComputedStyle(e).fontSize)/17)}e.remove();return k};
addEventListener('visibilitychange',()=>document.hidden||style());
function style(){{const k=Math.max(1,Math.min(1.6,look.ui==='auto'?asks():+look.ui||1));root.style.setProperty('--us',k);root.style.setProperty('--ub',Math.min(k,1.22));root.classList.toggle('huge',k>=1.3)}""")
r("+seg('Line spacing','lh'","+seg('Menu and button size','ui',[['auto','As device'],['1.25','Large'],['1.5','Larger']])+seg('Line spacing','lh'")
r("look[k]=v;t.parentNode.style","look[k]=v;if(k==='ui')setTimeout(fit,30);t.parentNode.style")
# ================= books: one column, plain numbers, lately read
r("""${b.c>1?' aria-expanded="false"':''}>${b.n}</button>`""","""${b.c>1?' aria-expanded="false"':''}>${b.n}<em aria-label="${b.c} chapter${b.c>1?'s':''}">${b.c}</em></button>`""")
r("const l=[...t.parentNode.querySelectorAll('[data-book]')],i=l.indexOf(t);f=","f=");r("(l[i|1]||l.at(-1)).after(f)","t.after(f)")
r("cls:'books',h:()=>`<div","cls:'books',h:()=>{const l=been.filter(x=>x.b!==at.b||x.c!==at.c).slice(0,5);return(l.length?`<div class=\"lately\"><span>Recent</span>${l.map(x=>`<button class=\"p\" data-go=\"${x.b}:${x.c}\">${label(x)}</button>`).join('')}</div>`:'')+`<div")
r(".join('')+'</div>').join('')+'</div>'},\n search:",".join('')+'</div>').join('')+'</div>'}},\n search:")
r("function settle(){","""/* chapters you stayed on for a few seconds, newest first */
let been=get('been',[]),stay;
function settle(){clearTimeout(stay);{const p={b:at.b,c:at.c};stay=setTimeout(()=>{been=[p,...been.filter(x=>x.b!==p.b||x.c!==p.c)].slice(0,6);put('been',been)},6000)}""")
# ================= 6 back to the exact place
r("$('bar').addEventListener('focusin'","""let mark;stage.addEventListener('scroll',e=>{if(e.target!==pg[1])return;clearTimeout(mark);mark=setTimeout(()=>{const f=[...pg[1].querySelectorAll('.v')].find(x=>x.getBoundingClientRect().bottom>100);put('spot',{b:at.b,c:at.c,v:pg[1].scrollTop>60&&f?+f.dataset.v:1})},300)},true);
$('bar').addEventListener('focusin'""")
r("style();jump(at,begin);","""style();jump(at,begin);{const o=get('spot',0);if(!begin&&o?.v>1&&o.b===at.b&&o.c===at.c)wake(pg[1]).then(()=>requestAnimationFrame(()=>{const x=pg[1].querySelector(`[data-v="${o.v}"]`);if(x&&at.b===o.b&&at.c===o.c){last=pg[1].scrollTop=Math.max(0,x.getBoundingClientRect().top-pg[1].getBoundingClientRect().top-64);prog()}}))}""")
r("if(s!==pg[1])return;const y=s.scrollTop","if(s!==pg[1])return;if(s.scrollLeft)s.scrollLeft=0;const y=s.scrollTop")
r('if(run>36){bar(0)','if(run>innerHeight*.5){bar(0)')
# ================= the size slider only follows a sideways drag, never a finger passing over it
r("/* pull it down to close */","""let sz0=null;
sh.addEventListener('pointerdown',e=>{const q=e.target.closest('.sz');if(!q||e.pointerType==='mouse'||e.target.closest('button'))return;const i=$('size');sz0={x:e.clientX,y:e.clientY,s:+i.value,w:i.offsetWidth-28,i,q}});
sh.addEventListener('pointermove',e=>{const k=sz0;if(!k)return;const dx=e.clientX-k.x;if(!k.on){if(Math.abs(e.clientY-k.y)>8&&Math.abs(e.clientY-k.y)>Math.abs(dx)){sz0=null;return}if(Math.abs(dx)<8)return;k.on=true;k.x=e.clientX;try{k.q.setPointerCapture(e.pointerId)}catch{}return}const n=Math.max(16,Math.min(28,Math.round(k.s+(e.clientX-k.x)/k.w*12)));if(n!==look.s){k.i.value=look.s=n;style()}});
['pointerup','pointercancel'].forEach(n=>sh.addEventListener(n,()=>sz0=null));
/* pull it down to close */""")
r('<div class="sz"><span aria-hidden="true">A</span>','<div class="sz"><button data-sz="-1" aria-label="Smaller text">A</button>')
r('value="${look.s}"><span aria-hidden="true">A</span></div>','value="${look.s}"><button data-sz="1" aria-label="Bigger text">A</button></div>')
r("if(d.start){plans[d.start]=today();","if(d.sz){look.s=Math.max(16,Math.min(28,look.s+ +d.sz));$('size').value=look.s;style()}\n else if(d.start){plans[d.start]=today();")
# ================= a panel only grows if there is more to see, and only as far as it needs
cut("const rest0=()=>{","\n","""const allOf=()=>{const s=stack.at(-1),h=panes.style.height;panes.style.height='auto';const n=s.e.scrollHeight;panes.style.height=h;return n};
const rest0=()=>{const v=V[stack.at(-1).k],m=innerHeight*(v.tall?.86:v.low?.5:v.high?.84:.72)-gr0().offsetHeight;return v.tall?m:Math.min(m,allOf())};
const topmost=()=>{const s=stack.at(-1);return V[s.k].tall||s.k==='note'&&writing?most():Math.min(most(),Math.max(rest0(),allOf()))},more1=()=>topmost()>rest0()+3;""")
cut("const fit=()=>{","\n","const fit=()=>{if(!stack.length)return;const m=more1();if(!m&&full){full=false;sh.classList.remove('full')}sh.classList.toggle('snug',!m);$('hand').setAttribute('aria-label',m?full?'Make this panel smaller':'Make this panel bigger':'Close this panel');panes.style.height=(full?topmost():rest0())+'px'};")
cut("const grow=on=>{","\n","const grow=on=>{full=on;sh.classList.toggle('full',on);fit()};")
r("const h=k.h-k.d,top=most()","const h=k.h-k.d,top=k.top")
r("h:panes.offsetHeight,base:rest0()});","h:panes.offsetHeight,base:rest0(),top:topmost()});")
r("grow(k.v<-.35?true:k.v>.35?false:h>(k.base+most())/2)","grow(k.v<-.35?true:k.v>.35?false:h>(k.base+k.top)/2)")
r("k.tap?grow(!full):grow(full)","k.tap?more1()?grow(!full):hide():grow(full)")
r("if(e.detail===0)grow(!full)","if(e.detail===0)more1()?grow(!full):hide()")
r(" menu:{t:()=>"," menu:{high:1,cls:'foot1',t:()=>")
# ================= the chapter slide
r('<div id="big" aria-hidden="true"><b></b><span></span></div>','<div id="big" aria-hidden="true"><div class="scr"><p><b></b> <span></span></p><i><u></u></i><small><em>1</em><em></em></small></div></div>')
r("big.firstChild.textContent=B[at.b].n;big.classList.add('up')","big.querySelector('b').textContent=label(at).replace(/ \\d+$/,'');big.querySelector('em+em').textContent=n;big.style.setProperty('--k',n-1);big.classList.toggle('many',n>40);big.classList.toggle('lg',B[at.b].n.length>11);sc.was=0;big.classList.add('up')")
r("big.lastChild.textContent=sc.n;","if(sc.n!==sc.was){big.querySelector('span').textContent=sc.n;big.style.setProperty('--f',(sc.n-1)/(n-1));if(sc.was)try{navigator.vibrate?.(4)}catch{}sc.was=sc.n}")
# ================= 8 press, hold and drag
r("const paint=()=>","""/* press and hold a verse, then drag over the ones you want */
let hd1=null;const under=(x,y)=>{for(const d of [0,-11,11,-20]){const v=+document.elementFromPoint(x,y+d)?.closest('.v')?.dataset.v;if(v)return v}return 0};
function reach(){const v=under(hd1.x,hd1.y);if(v&&v!==hd1.to){hd1.to=v;const[a,z]=[Math.min(hd1.v,v),Math.max(hd1.v,v)];sel=new Set(hd1.base);pg[1].querySelectorAll('.v').forEach(e=>{const n=+e.dataset.v;if(n>=a&&n<=z)sel.add(n)});pick()}}
stage.addEventListener('touchstart',e=>{clearTimeout(hd1?.t);hd1=null;const o=e.touches[0],v=e.touches.length===1&&e.target.closest('.tx')&&!e.target.closest('.pin')&&under(o.clientX,o.clientY);if(!v)return;const k=hd1={v,x:o.clientX,y:o.clientY,x0:o.clientX,y0:o.clientY,base:[...sel]};
 k.t=setTimeout(()=>{if(hd1!==k)return;k.on=true;g=null;moved=true;if(!k.base.length)cur=null;try{navigator.vibrate?.(12)}catch{}root.classList.add('holding');reach();
  (function edge(){if(hd1!==k)return;const d=k.y<100?-1:k.y>innerHeight-90?1:0;if(d&&k.to){pg[1].scrollTop+=d*5;reach()}requestAnimationFrame(edge)})()},420)},{passive:true});
stage.addEventListener('touchmove',e=>{const k=hd1;if(!k)return;const o=e.touches[0];k.x=o.clientX;k.y=o.clientY;if(k.on){if(e.cancelable)e.preventDefault();reach()}else if(Math.hypot(k.x-k.x0,k.y-k.y0)>9){clearTimeout(k.t);hd1=null}},{passive:false});
['touchend','touchcancel'].forEach(n=>stage.addEventListener(n,e=>{const k=hd1;hd1=null;if(!k)return;clearTimeout(k.t);if(!k.on)return;if(e.cancelable)e.preventDefault();root.classList.remove('holding');moved=false;pick();const x=[...pg[1].querySelectorAll(`[data-v="${k.to||k.v}"]`)].at(-1);setTimeout(()=>{if(!x||!sel.size)return;const o=x.getBoundingClientRect().bottom-$('bar').getBoundingClientRect().top+20;if(o>0)pg[1].scrollBy({top:o,behavior:calm.matches?'auto':'smooth'})},480)}));
stage.addEventListener('contextmenu',e=>{if(e.target.closest('.v')&&matchMedia('(pointer:coarse)').matches)e.preventDefault()});
const paint=()=>""")
# ================= 4 plans ticked off by hand: {s:start, n:days done}
cut("const due=p=>{","\n","""for(const k in plans)if(typeof plans[k]==='number')plans[k]={s:plans[k],n:Math.max(0,Math.floor(Date.now()/864e5)-plans[k])};
const whole=p=>{const a=[];for(const[x,y]of p.r)for(let b=x;b<=y;b++)for(let c=1;c<=B[b].c;c++)a.push({b,c});return a};
const due=(p,d)=>{const all=whole(p),q=plans[p.k],n=Math.min(q.n,p.d),day=d||n+1;if(day>p.d)return{end:true,n};const r=all.slice(Math.floor((day-1)*all.length/p.d),Math.floor(day*all.length/p.d)),a=r[0],z=r.at(-1);return{day,a,z,done:n,late:Math.min(p.d,today()-q.s+1)-day,n:a===z?label(a):a.b===z.b?label(a)+'–'+z.c:label(a)+' to '+label(z)}};
const TICK='<span class="box" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m5 12 5 5 9-10"/></svg></span>';
/* the last chapter of a day's reading ends with a box to tick */
function ticks(e){const p=e._p;e.querySelectorAll('.tickday').forEach(x=>x.remove());const o=e.querySelector('.tx');if(!p||!o)return;PL.forEach(q=>{if(!plans[q.k])return;const d=due(q),was=q.k===just?.k&&due(q,just.d),on=was&&was.z.b===p.b&&was.z.c===p.c;if(!on&&(d.end||d.z.b!==p.b||d.z.c!==p.c))return;
 const b=document.createElement('button');b.className='tickday';b.dataset.tick=q.k;b.setAttribute('aria-pressed',!!on);b.innerHTML=TICK+(on?`<span>Day ${just.d} done<small>${d.end?'That’s the whole plan. Well done':'Next: '+d.n}</small></span>`:`<span>Finished day ${d.day}<small>${d.n}</small></span>`);o.after(b)})}
let just=null;
function tickday(k){const q=PL.find(x=>x.k===k),was=just;if(was?.k===k&&plans[k].n===was.d){plans[k].n--;just=null}else{plans[k].n++;just={k,d:plans[k].n}}put('plans',plans);pg.forEach(ticks)}""")
r("innerHTML);pins(e)" if "innerHTML);pins(e)" in s else "</p></div>`;pins(e);","</p></div>`;pins(e);ticks(e);")
r("if(e.target.closest('.retry'))return jump(at);","const td=e.target.closest('.tickday');if(td)return tickday(td.dataset.tick);if(e.target.closest('.retry'))return jump(at);")
i=s.index("let day='';if(pn){");j=s.index("else day=",i)
s=s[:i]+"""let day=PL.filter(p=>plans[p.k]).map(p=>{const q=due(p);return q.end?`<button class="card" data-push="plans" style="margin-bottom:10px"><b>${p.n}<em>Finished</em></b><span>Well done. Tap to start again or choose another</span></button>`:`<div class="card today"><button class="a" data-push="plans" aria-label="Reading plans. ${q.n}, day ${q.day} of ${p.d}"><div class="ring" style="--d:${q.done/p.d*100}%"><span>${q.day}</span></div><div><p>${q.n}</p><u>${q.late>0?'Pick up where you left off':'Day '+q.day+' of '+p.d}</u></div></button><button class="r" data-go="${q.a.b}:${q.a.c}" aria-label="Read ${q.n}">Read</button></div>`}).join('');
  if(!day)day="""+s[j+len("else day="):]
r(",pn=PL.find(p=>plans[p.k]!=null),I=",",I=")
i=s.index(" plans:{t:()=>'Reading plans'");j=s.index("\n};",i)
s=s[:i]+""" plans:{t:()=>'Reading plans',h:()=>[...PL].sort((a,b)=>!!plans[b.k]-!!plans[a.k]).map(p=>{const s=plans[p.k];if(!s)return`<div class="pl"><p>${p.n}</p><div><button class="p" data-start="${p.k}">Start</button></div></div>`;const q=due(p);
  if(q.end)return`<div class="pl"><p>${p.n}</p><small>Finished. Well done.</small><i style="--w:100%"></i><div><button class="p" data-start="${p.k}">Start again</button><button class="q p" data-stop="${p.k}">Remove</button></div></div>`;
  const prev=q.done?due(p,q.done):null;return`<div class="pl"><p>${p.n}</p><small>${q.done} of ${p.d} days done</small><i style="--w:${q.done/p.d*100}%"></i>${prev?`<button class="day" data-untick="${p.k}" aria-pressed="true">${TICK}<span>Day ${q.done}: ${prev.n}</span></button>`:''}<button class="day" data-tick="${p.k}" aria-pressed="false">${TICK}<span>Day ${q.day}: ${q.n}</span></button>${q.late>0?`<p class="late">The calendar is ${q.late} day${q.late>1?'s':''} ahead. No rush, carry on from here.</p>`:''}<div><button class="p" data-go="${q.a.b}:${q.a.c}">Read ${label(q.a)}</button>${q.late>0?`<button class="p" data-skip="${p.k}">Skip to today</button>`:''}<button class="q p" data-stop="${p.k}">Stop</button></div></div>`}).join('')},
"""+BK if False else s[:i]+""" plans:{t:()=>'Reading plans',h:()=>[...PL].sort((a,b)=>!!plans[b.k]-!!plans[a.k]).map(p=>{const s=plans[p.k];if(!s)return`<div class="pl"><p>${p.n}</p><div><button class="p" data-start="${p.k}">Start</button></div></div>`;const q=due(p);
  if(q.end)return`<div class="pl"><p>${p.n}</p><small>Finished. Well done.</small><i style="--w:100%"></i><div><button class="p" data-start="${p.k}">Start again</button><button class="q p" data-stop="${p.k}">Remove</button></div></div>`;
  const prev=q.done?due(p,q.done):null;return`<div class="pl"><p>${p.n}</p><small>${q.done} of ${p.d} days done</small><i style="--w:${q.done/p.d*100}%"></i>${prev?`<button class="day" data-untick="${p.k}" aria-pressed="true">${TICK}<span>Day ${q.done}: ${prev.n}</span></button>`:''}<button class="day" data-tick="${p.k}" aria-pressed="false">${TICK}<span>Day ${q.day}: ${q.n}</span></button>${q.late>0?`<p class="late">The calendar is ${q.late} day${q.late>1?'s':''} ahead. No rush, carry on from here.</p>`:''}<div><button class="p" data-go="${q.a.b}:${q.a.c}">Read ${label(q.a)}</button>${q.late>0?`<button class="p" data-skip="${p.k}">Skip to today</button>`:''}<button class="q p" data-stop="${p.k}">Stop</button></div></div>`}).join('')},
 voice:{t:()=>'Listening',h:()=>{const g1=(n,k,o,now)=>`<p class="lab" id="v-${k}">${n}</p><div class="seg s sl" role="group" aria-labelledby="v-${k}" style="--n:${o.length};--i:${Math.max(0,o.findIndex(x=>x[0]===now))}">${o.map(([v,t])=>`<button data-${k}="${v}" aria-pressed="${v===now}">${t}</button>`).join('')}</div>`;
  return g1('Speed','rate',[['0.8','0.8×'],['1','1×'],['1.2','1.2×'],['1.5','1.5×']],String(L.rate))+g1('Stop listening','stop',[['','Keep going'],['c','After chapter'],['15','15 min'],['30','30 min']],L.nap||'')}},
 backup:{t:()=>'Back up',h:()=>{const n=saves.filter(e=>e.v.length||e.n).length,d=get('copied',0);return`<p class="say2">Your saved verses, notes and plans are kept only on this device. Save a copy now and then, and you can bring it back here or on another phone.</p><button class="big" data-out ${n||Object.keys(plans).length?'':'disabled'}>Save a copy</button><label class="big sec" style="display:grid;place-items:center;cursor:pointer" for="inn">Bring back a copy</label><input class="sr" type="file" id="inn" accept=".json,application/json"><p class="fine">${d?'Last copy saved: '+when(d)+'. ':''}Bringing one back adds to what’s here. Nothing is removed.</p>`}}"""+s[j:]
r("if(d.start){plans[d.start]=today();","if(d.tick||d.untick){const k=d.tick||d.untick;plans[k].n+=d.tick?1:-1;just=null;put('plans',plans);redraw('plans');pg.forEach(ticks)}else if(d.skip){plans[d.skip].n=Math.max(0,today()-plans[d.skip].s);put('plans',plans);redraw('plans');pg.forEach(ticks)}\n else if('rate'in d){L.rate=+d.rate;put('rate',L.rate);const w=L.play;redraw('voice');if(w)read();else face()}\n else if('stop'in d&&stack.at(-1).k==='voice'){nap(d.stop);redraw('voice')}\n else if('out'in d)out1();\n else if(d.start){plans[d.start]={s:today(),n:0};pg.forEach(p=>setTimeout(ticks,0,p));")
r("else if(d.stop){delete plans[d.stop];put('plans',plans);redraw('plans')}","else if(d.stop){delete plans[d.stop];put('plans',plans);redraw('plans');pg.forEach(ticks)}")
# ================= 5 sleep timer
r("$('hR').onclick=()=>{const r=[1,1.2,1.5,.8];L.rate=r[(r.indexOf(L.rate)+1)%4]||1;put('rate',L.rate);read()};","""$('hR').onclick=()=>show('voice');$('hR').setAttribute('aria-haspopup','dialog');
/* a sleep timer: after this chapter, or at the end of a verse once the time is up */
let napT;function nap(k){L.nap=k;clearInterval(napT);L.till=+k?Date.now()+k*6e4:0;if(L.till)napT=setInterval(face,15e3);face()}
const rested=()=>{quiet();say('Listening has stopped',4000)};""")
r("else if(d>0){if(!step(at,1))return quiet();return turn(1)}","else if(d>0){if(L.nap==='c')return rested();if(!step(at,1))return quiet();return turn(1)}")
r("u.onend=()=>{if(me===L.tok)onward(1)}","u.onend=()=>{if(me!==L.tok)return;if(L.till&&Date.now()>=L.till)return rested();onward(1)}")
r("function quiet(){","function quiet(){nap('');")
r("$('hR').firstChild.textContent=L.rate+'×'}","$('hR').firstChild.textContent=L.rate+'×';$('hR').lastChild.textContent=L.nap==='c'?'Then stop':L.till?Math.max(1,Math.ceil((L.till-Date.now())/6e4))+' min':'Options'}")
# ================= 3 backup
r("async function linkOut(){","""async function out1(){const t=JSON.stringify({app:'Bible by Honest',version:1,made:new Date().toISOString(),saves:saves.filter(e=>e.v.length||e.n),plans},null,1),b=new Blob([t],{type:'application/json'}),n='bible-backup-'+new Date().toLocaleDateString('en-CA')+'.json';
 if(dl)try{await dl.save({filename:n,data:b});put('copied',Date.now());redraw('backup');return say('Copy saved')}catch(e){if(e.code==='declined')return}
 const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);put('copied',Date.now());redraw('backup');say('Copy saved to your downloads',3000)}
/* only what we recognise is let in, and it's added to what's already here */
async function in1(f){let d;try{if(f.size>2e7)throw 0;d=JSON.parse(await f.text());if(!Array.isArray(d.saves))throw 0}catch{return say('That isn’t a Bible backup file',3500)}
 const S=(x,m)=>typeof x==='string'?x.slice(0,m):'',whole1=n=>Number.isInteger(n),old=JSON.stringify(saves);let n=0;
 for(const x of d.saves.slice(0,20000)){if(!x||!whole1(x.b)||!B[x.b]||!whole1(x.c)||x.c<1||x.c>B[x.b].c||!Array.isArray(x.v))continue;const v=[...new Set(x.v.filter(i=>whole1(i)&&i>0&&i<200))].sort((a,b)=>a-b),e={b:x.b,c:x.c,v,h:COL[x.h]?x.h:''};if(S(x.n,6000))e.n=S(x.n,6000);if(S(x.x,60000))e.x=S(x.x,60000);if(S(x.l,12))e.l=S(x.l,12);if(Number.isFinite(x.t))e.t=x.t;if(!v.length&&!e.n)continue;
  const m=saves.find(y=>y.b===e.b&&y.c===e.c&&y.v.join()===v.join());if(!m){saves.push(e);n++}else if(e.n&&!(m.n||'').includes(e.n)){m.n=[m.n,e.n].filter(Boolean).join('\\n\\n');n++}}
 for(const p of PL){const q=d.plans?.[p.k];if(q&&!plans[p.k]&&whole1(q.s)&&whole1(q.n)&&q.n>=0&&q.n<=p.d)plans[p.k]={s:q.s,n:q.n}}put('plans',plans);paint();pg.forEach(ticks);redraw('backup');say(n?n+(n===1?' passage':' passages')+' brought back':'Everything in that copy is already here',4000,n?undo(old):null)}
sh.addEventListener('change',e=>{if(e.target.id==='inn'&&e.target.files[0])in1(e.target.files[0])});
async function linkOut(){""")
r("""</div><div class="end">""","""</div><button class="li p bkup" data-push="backup">Back up<em></em>${GO}</button><div class="end">""")
# ================= starred translations
r("let cmp=get('cmp',null)||","let stars=get('stars',[]),cmp=get('cmp',null)||")
r("const S=[T,...cmp.filter(s=>s!==T)];","const S=[T,...stars.filter(s=>s!==T&&cmp.includes(s)),...cmp.filter(s=>s!==T&&!stars.includes(s))];")
i=s.index('row=t=>`<button class="tr p');j=s.index('`;',i)+1
s=s[:i]+'row=t=>{const on=stars.includes(t.s);return `<div class="trow">'+s[i+len('row=t=>`'):j-1]+'''<button class="star p" data-star="${esc(t.s)}" aria-pressed="${on}" aria-label="Star ${esc(t.n)}"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="m12 3.500 2.600 5.300 5.900.9-4.250 4.100 1 5.800L12 16.900l-5.250 2.700 1-5.800L3.500 9.700l5.900-.9z"/></svg></button></div>`}'''+s[j:]
r("return'<p class=\"lab\">Most read</p>'+A.filter(t=>rank(t)<99)","const F=A.filter(t=>stars.includes(t.s)).sort((x,y)=>stars.indexOf(x.s)-stars.indexOf(y.s)),A2=A.filter(t=>!stars.includes(t.s)),M=A2.filter(t=>rank(t)<99);return(F.length?'<p class=\"lab\">Starred</p>'+F.map(row).join(''):'')+(M.length?'<p class=\"lab\">Most read</p>':'')+M")
r("A.filter(t=>rank(t)>98)","A2.filter(t=>rank(t)>98)")
r("if(d.tick||d.untick){","if(d.star){const on=!stars.includes(d.star);stars=on?[...stars,d.star]:stars.filter(x=>x!==d.star);put('stars',stars);if(on&&!cmp.includes(d.star)){cmp=[...cmp,d.star];put('cmp',cmp)}redraw('trans');[...sh.querySelectorAll('[data-star]')].find(b=>b.dataset.star===d.star)?.focus({preventScroll:true})}\n else if(d.tick||d.untick){")
s=s.replace('</style>\n</head>','''.trow{display:flex;align-items:center}.trow .tr{flex:1}.star{flex:none;width:48px;height:48px;border-radius:50%;display:grid;place-items:center;color:var(--muted)}.star[aria-pressed=true]{color:var(--accent)}.star[aria-pressed=true] svg{fill:currentColor}
</style>
</head>''',1) if '</style>\n</head>' in s else s
assert '.trow{' in s
open(P,'w').write(s)
