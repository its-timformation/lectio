import re
s=open('/home/claude/t/looks/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:100]);i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
# one look now: Clean's header, Crisp's body, frosted glass
cut('<div id="try">','<nav id="bar"','')
cut("const GN=[","style();jump(at,begin);","root.dataset.look=4;root.dataset.g=1;root.classList.add('sans');\n")
r("['DM','normal 600','DM']]","['SourceS','normal 600','DM']]")
r("'bible-looks-'","'bible-mix-'",2);r("<title>Bible styles to compare</title>","<title>Bible, new menus</title>")
css='''<style>
:root[data-look="4"]{--fb:SourceS,Georgia,serif;--ns:42px}
:root[data-look="4"] .tx{font-size:calc(var(--size)*.95);line-height:var(--lh,1.75)}
:root[data-look="4"] .in{padding-top:0}
/* the header is one big button */
.hd{cursor:pointer;margin:0 -26px 14px;padding:calc(env(safe-area-inset-top) + 58px) 26px 12px;display:flex;flex-wrap:wrap;align-items:center;gap:10px 12px}
:root[data-look="4"] .in .hd h1{display:block;flex:1 1 auto;margin:0}
.ttl{display:inline;text-align:left;font:inherit;letter-spacing:inherit;border-radius:12px;transition:opacity .2s}.ttl i{font-style:normal;color:var(--accent);white-space:nowrap}
.hd:active .ttl{opacity:.6}@media(hover:hover){.hd:hover .ttl{opacity:.75}}
.hd.long h1{font-size:33px!important}
:root[data-look="4"] .hd .tb{margin:0;flex:none}
/* a sliding thumb behind any choice of a few */
.sl{position:relative;isolation:isolate}.sl::before{content:"";position:absolute;z-index:-1;top:3px;bottom:3px;left:3px;width:calc((100% - 6px)/var(--n));border-radius:99px;background:var(--card);box-shadow:0 1px 5px rgba(0,0,0,.14);transform:translateX(calc(var(--i)*100%));transition:transform .38s var(--e)}
.sl.live::before{transition:none}.seg.sl [aria-pressed=true]{background:none;box-shadow:none}
:root[data-t=night] .sl::before{background:#4a443b}
/* books: two pages side by side, moved by the finger */
.pane.books{height:100%;overflow:hidden;display:flex;flex-direction:column;padding:6px 0 0}
.books .seg{margin:0 20px 10px;flex:none}
.pager{flex:1;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;overscroll-behavior:contain;scrollbar-width:none}.pager::-webkit-scrollbar,.bpg::-webkit-scrollbar{display:none}
.bpg{flex:0 0 100%;scroll-snap-align:start;scroll-snap-stop:always;overflow-x:hidden;overflow-y:auto;overscroll-behavior:auto contain;padding:0 20px 36px;scrollbar-width:none}
.bpg h3{margin:16px 12px 4px;font:600 13.5px/1.4 DM,sans-serif;color:var(--muted)}.bpg h3:first-child{margin-top:2px}
.bpg .bk button{display:flex;align-items:center;min-height:48px;transition:background-color .25s,color .25s}
.bpg [data-book][aria-expanded=true]{background:color-mix(in srgb,var(--accent) 13%,transparent);color:var(--accent);font-weight:600}
.bk [data-book][aria-current]{background:none;font-weight:600}
.fold{grid-column:1/-1;display:grid;grid-template-rows:0fr;opacity:0;transition:grid-template-rows .36s var(--e),opacity .28s}.fold.open{grid-template-rows:1fr;opacity:1}.fold>div{overflow:hidden}
.fold .grid{padding:8px 0 12px;grid-template-columns:repeat(6,minmax(0,1fr));gap:6px}.fold .grid button{height:46px;min-height:0;padding:0;justify-content:center;border-radius:13px;font-size:16px;text-align:center}
.fold .grid [aria-current]{background:var(--accent)!important;color:var(--on)}
#sheet{outline:0}
/* the bar: glass you can see, even on a white page */
:root[data-g="1"]{--gt:#f1eee9}:root[data-g="1"][data-t=sepia]{--gt:#efe2c4}:root[data-g="1"][data-t=night]{--gt:#38332c}
:root[data-g="1"] :is(#bar,#back){background:none!important;border-color:color-mix(in srgb,var(--fg) 11%,transparent)!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
/* the blur runs past the edges and is trimmed, so it's even right up to the rim */
:root[data-g="1"] :is(#bar,#back)::before{content:"";position:absolute;z-index:-1;inset:-48px;clip-path:inset(47px round var(--br));background:color-mix(in srgb,var(--gt) 50%,transparent);-webkit-backdrop-filter:blur(9px) saturate(1.5);backdrop-filter:blur(9px) saturate(1.5);pointer-events:none}
:root[data-g="1"] #bar.pick::before{background:color-mix(in srgb,var(--gt) 72%,transparent)}
:root[data-g="1"] #bar :is(.side,.ar,.do button,.x),:root[data-g="1"] #back svg{color:var(--fg)!important}
@media(prefers-reduced-transparency:reduce){:root[data-g="1"] :is(#bar,#back)::before{background:var(--card)}}
:root[data-g="1"][data-hc] :is(#bar,#back)::before{background:var(--card)}
/* the menu */
.acts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:2px 0 22px}
.acts button{display:grid;justify-items:center;gap:7px;font-size:13.5px;font-weight:500;border-radius:18px;padding:2px 0 6px}
.acts i{display:grid;place-items:center;width:100%;height:58px;border-radius:18px;background:color-mix(in srgb,var(--fg) 6%,transparent);font:600 17px/1 DM,sans-serif;transition:transform .25s var(--e),background-color .25s}.acts button:active{background:none}.acts button:active i{transform:scale(.94)}
.acts svg{width:24px;height:24px}.acts .go i{background:var(--accent);color:var(--on)}
.mine{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.card{display:block;width:100%;text-align:left;padding:14px 16px;border-radius:20px;background:color-mix(in srgb,var(--fg) 4.5%,transparent);transition:transform .25s var(--e)}.card:active{transform:scale(.98)}
.mine .card{min-height:132px;display:flex;flex-direction:column}
.card b{display:flex;justify-content:space-between;font-weight:600;font-size:16px}.card b em{font-style:normal;font-weight:500;color:var(--muted)}
.card small{display:block;margin-top:auto;padding-top:12px;font-size:13.5px;font-weight:600;color:var(--accent)}
.card span{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;font:15px/1.4 var(--fb);color:var(--muted)}
.card span[data-h]{border-left:3px solid;padding-left:8px}.card span[data-h=y]{border-color:#F0CF5B}.card span[data-h=g]{border-color:#9CCB8B}.card span[data-h=b]{border-color:#92BFE2}.card span[data-h=p]{border-color:#E8A2B8}.card span[data-h=u]{border-color:#C3A6E6}
.today{display:flex;align-items:center;gap:14px;margin-bottom:10px;padding:0;overflow:hidden}.today:active{transform:none}
.today .a{flex:1;display:flex;align-items:center;gap:14px;text-align:left;padding:14px 0 14px 16px;min-height:78px}.today .a div{min-width:0}.today p{margin:0;font-weight:600;font-size:16px;line-height:1.35}.today u{display:block;text-decoration:none;font-size:14px;color:var(--muted);line-height:1.35}
.ring{flex:none;width:44px;height:44px;border-radius:50%;background:conic-gradient(var(--accent) var(--d),color-mix(in srgb,var(--fg) 12%,transparent) 0);display:grid;place-items:center;font:600 14px/1 DM,sans-serif;-webkit-mask:none}.ring::before{content:"";grid-area:1/1;width:35px;height:35px;border-radius:50%;background:var(--card)}.ring span{grid-area:1/1;font:inherit;color:var(--fg)}
.today .r{flex:none;margin-right:14px;height:44px;padding:0 18px;border-radius:22px;background:var(--accent);color:var(--on);font-weight:600;font-size:15px}
.end{border:0;margin-top:16px;padding:0;justify-content:center;gap:0 18px;font-size:13.5px}.end a{text-decoration:none}
/* Display: the page stays in view so every change can be seen */
#shade.see{opacity:0!important}
.sz{margin:2px 4px 6px}
/* ticking several is not the same as choosing one */
.tr.m svg{opacity:1;border:2px solid var(--line);border-radius:7px;padding:2px;stroke:transparent;stroke-width:3.4}.tr.m[aria-pressed=true]{background:none}.tr.m[aria-pressed=true] svg{background:var(--accent);border-color:var(--accent);stroke:var(--on)}
.tr b{font-weight:600}
</style>
'''
k=s.rindex('</head>',0,s.index('<script>'));s=s[:k]+css+s[k:]
# header
r("""<div class="in"><h1>${B[p.b].n}<span class="sr"> ${p.c}</span></h1><button class="num p" aria-label="Chapter ${p.c}. Choose a chapter">${p.c}</button><button class="tb p" aria-label="${esc(t.n)}. Change translation">${esc(t.a||'Translation')}</button><div class="tx">""","""<div class="in">${hd(p,`<button class="tb p" aria-label="${esc(t.a||'Translation')}, ${esc(t.n)}. Change translation">${esc(t.a||'Translation')}</button>`)}<div class="tx">""")
r("""<div class="in"><h1>${B[p.b].n}</h1><p class="num" style="width:max-content">${p.c}</p></div>""","""<div class="in">${hd(p,'')}</div>""")
r("function drawn(e){","""const hd=(p,x)=>{const n=label(p).replace(/ \\d+$/,'');return`<div class="hd${n.length>12?' long':''}"><h1><button class="ttl" aria-haspopup="dialog" aria-label="${n} ${p.c}. Choose a book or chapter">${n} <i>${p.c}</i></button></h1>${x}</div>`};
function drawn(e){""")
r("e.querySelector('.num').after(b)","e.querySelector('.hd').after(b)")
r("if(e.target.closest('button.num'))return show('chapters',at.b);","if(e.target.closest('.hd'))return show('books');")
r("show('chapters',at.b)","show('books')")
# books panel
cut(" books:{t:()=>'Books'"," search:{t:",""" books:{t:()=>'Books',tall:1,cls:'books',h:()=>`<div class="seg sl" style="--n:2;--i:${+half}"><button data-half="0" aria-pressed="${!half}">Old Testament</button><button data-half="1" aria-pressed="${half}">New Testament</button></div><div class="pager">`+KINDS.map(g=>'<div class="bpg">'+g.map(([n,x,y])=>`<h3>${n}</h3><div class="bk">`+B.slice(x,y+1).map((b,i)=>`<button class="p" data-book="${x+i}"${x+i===at.b?' aria-current="true"':''}${b.c>1?' aria-expanded="false"':''}>${b.n}</button>`).join('')+'</div>').join('')+'</div>').join('')+'</div>'},
""")
r("let half=at.b>38,","""const KINDS=[[['Law',0,4],['History',5,16],['Poetry and wisdom',17,21],['Prophets',22,38]],[['Gospels and Acts',39,43],['Paul’s letters',44,56],['Other letters',57,64],['Prophecy',65,65]]];
/* a book opens its chapters where it stands, and the tapped name stays under the finger */
function unfold(t,b,quick){const pg0=t.closest('.bpg'),old=pg0.querySelector('.fold.open'),was=t.getAttribute('aria-expanded')==='true';
 if(old){old.classList.remove('open');old.inert=true;setTimeout(()=>old.remove(),quick?0:380);pg0.querySelector('[aria-expanded=true]')?.setAttribute('aria-expanded','false')}
 let f;if(!was){t.setAttribute('aria-expanded','true');const l=[...t.parentNode.querySelectorAll('[data-book]')],i=l.indexOf(t);f=document.createElement('div');f.className='fold';f.innerHTML='<div>'+chap(b)+'</div>';(l[i|1]||l.at(-1)).after(f);if(quick)f.style.transition='none';f.offsetHeight;f.classList.add('open')}
 if(quick)return;const y0=t.getBoundingClientRect().top,box=pg0.getBoundingClientRect(),need1=f?t.offsetHeight+f.firstChild.scrollHeight+20:0,want=f?Math.max(box.top+6,Math.min(y0,box.bottom-need1-54)):y0,t0=performance.now(),D=calm.matches?1:380;
 (function hold1(n){const k=Math.min(1,(n-t0)/D),e=1-(1-k)**3;pg0.scrollTop+=t.getBoundingClientRect().top-(y0+(want-y0)*e);if(k<1&&t.isConnected)requestAnimationFrame(hold1)})(t0)}
const flip=(on,smooth)=>{const p=stack.at(-1).e.querySelector('.pager');p.scrollTo({left:on?p.clientWidth:0,behavior:smooth&&!calm.matches?'smooth':'instant'})};
let half=at.b>38,""")
r("else push('chapters',b)}","else unfold(t,b)}")
r("half=d.half==='1';redraw('books')","flip(d.half==='1',1)")
r("const reveal=()=>stack.at(-1)?.e.querySelector('[aria-current]')?.scrollIntoView({block:'center'});","""const reveal=()=>{const s=stack.at(-1);if(s?.k!=='books')return s?.e.querySelector('[aria-current]')?.scrollIntoView({block:'center'});
 half=at.b>38;flip(half);const t=s.e.querySelector('[data-book][aria-current]'),q=t.closest('.bpg');if(B[at.b].c>1)unfold(t,at.b,1);q.scrollTop=t.getBoundingClientRect().top-q.getBoundingClientRect().top-34};
sh.addEventListener('scroll',e=>{const p=e.target;if(!p.classList?.contains('pager'))return;const x=p.scrollLeft/p.clientWidth,g=p.previousElementSibling,on=x>.5;g.classList.add('live');g.style.setProperty('--i',x);if(on!==half){half=on;g.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.half==='1')===on))}},true);
addEventListener('resize',()=>{if(stack.at(-1)?.k==='books')flip(half)});""")
r("e.className='pane '+cls;","e.className='pane '+cls+(V[k].cls?' '+V[k].cls:'');")
r("pu=q&&e.touches.length===1&&!e.target.closest('input[type=range],#grip')?{q,","pu=q&&e.touches.length===1&&!e.target.closest('input[type=range],#grip')?{q:e.target.closest('.bpg')||q,")
# menu
i=s.index(",h:()=>'<div class=\"th\">'+[['paper'");j=s.index(",\n saved:",i);old=s[i:j]
th=old[len(",h:()=>"):old.index("${[['trans'")]+"`"  # themes and size, reused in Display
s=s[:i]+""",h:()=>{const last=f=>saves.filter(f).sort((x,y)=>(y.t||0)-(x.t||0)||saves.indexOf(y)-saves.indexOf(x)),sv=last(e=>e.v.length),nt=last(e=>e.n),pn=PL.find(p=>plans[p.k]!=null),I=d=>`<svg aria-hidden="true" viewBox="0 0 24 24">${d}</svg>`;
  const act=(a,i,n,c='')=>`<button class="p ${c}" ${a}><i>${i}</i>${n}</button>`,card=(k,n,a,s,none)=>`<button class="card" data-push="${k}"><b>${n}<em>${a.length||''}</em></b>${a[0]?`<small>${refs(a[0].v,a[0])}</small><span${k==='saved'&&a[0].h?` data-h="${a[0].h}"`:''}>${esc(s(a[0]))}</span>`:`<span style="margin-top:auto;-webkit-line-clamp:3">${none}</span>`}</button>`;
  let day='';if(pn){const q=due(pn);day=`<div class="card today"><button class="a" data-push="plans" aria-label="Reading plans"><div class="ring" style="--d:${q.day/pn.d*100}%"><span>${q.day}</span></div><div><p>${q.n}</p><u>Day ${q.day} of ${pn.d}</u></div></button><button class="r" data-go="${q.a.b}:${q.a.c}" aria-label="Read ${q.n}">Read</button></div>`}
  else day=`<button class="card" data-push="plans" style="margin-bottom:10px"><b>Start a reading plan<em>${GO}</em></b><span>A few chapters a day, at your pace</span></button>`;
  return`<div class="acts">${act('id="go2"',I('<path d="M7 4v16l13-8z" fill="currentColor" stroke="none"/>'),'Listen','go')+act('data-push="trans"',esc(tr(T).a),'Translation')+act('id="cmpall"',I('<rect x="3" y="4" width="7.500" height="16" rx="2"/><rect x="13.500" y="4" width="7.500" height="16" rx="2"/>'),'Compare')+act('data-push="aids"','<span style="font-size:21px;letter-spacing:-.03em">Aa</span>','Display')}</div>${day}<div class="mine">${card('saved','Saved',sv,said,'Tap a verse to keep it here')+card('notes','Notes',nt,e=>e.n,'Tap a verse, then Note')}</div><div class="end"><a href="https://honest-resources.com" target="_blank" rel="noopener">Made by Honest&nbsp;↗</a><span>${VERSION}</span></div>`}}"""+s[j:]
# plan sums in one place
r("const today=()=>","""const due=p=>{const all=[];for(const[x,y]of p.r)for(let b=x;b<=y;b++)for(let c=1;c<=B[b].c;c++)all.push({b,c});const day=Math.min(p.d,Math.max(1,today()-plans[p.k]+1)),r=all.slice(Math.floor((day-1)*all.length/p.d),Math.floor(day*all.length/p.d)),a=r[0],z=r.at(-1);return{day,a,n:a===z?label(a):a.b===z.b?label(a)+'–'+z.c:label(a)+' to '+label(z)}};
const today=()=>""")
# Display panel
r(" aids:{t:()=>'Layout and reading aids',h:()=>{"," aids:{t:()=>'Display',low:1,h:()=>{")
r("return seg('Font','f'","return "+th+"+seg('Font','f'")
r("""<div class="seg s" role="group\"""","""<div class="seg s sl" style="--n:${o.length};--i:${o.findIndex(x=>x[0]===look[k])}" role="group\"""")
r("look[k]=v;t.parentNode","look[k]=v;t.parentNode.style.setProperty('--i',[...t.parentNode.children].indexOf(t));t.parentNode")
r("[['Body','Garamond']","[['Body','Serif']")
r("m=innerHeight*(V[s.k].tall?.86:.66)","m=innerHeight*(V[s.k].tall?.86:V[s.k].low?.5:.72)")
r("function head(){const s=stack.at(-1),v=V[s.k];","function head(){const s=stack.at(-1),v=V[s.k];shade.classList.toggle('see',!!v.low);")
r('row=t=>`<button class="tr p"','row=t=>`<button class="tr p${one?\'\':\' m\'}"')
r("function hide(){","function hide(){shade.classList.remove('see');")
s=s.replace('--gl:.62;--gb:9px','--gl:.42;--gb:8px').replace('blur(10px) saturate(1.25)','blur(28px) saturate(1.25)').replace('var(--card) 84%,transparent);-webkit','var(--card) 90%,transparent);-webkit')
open('/home/claude/t/mix/index.html','w').write(s)
