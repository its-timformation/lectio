import re
P='/home/claude/t/mix/index.html';s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
css='''<style>
/* ---------- big screens: the page grows with the window ---------- */
:root{--dz:1}
:root[data-look="4"] .tx{font-size:calc(var(--size)*.95*var(--us)*var(--dz))}
.wide{--ns:calc(42px*var(--dz))!important}.wide .hd{padding-top:64px;margin-bottom:20px}
.wide .hd.long h1{font-size:calc(38px*var(--dz))!important}
#name{display:none}.wide #name{display:inline-flex;position:fixed;z-index:3;left:32px;top:28px;transition:opacity .3s;pointer-events:none}
@media(max-width:1239px){.wide.open #name{opacity:0}}
/* ---------- search ---------- */
.find{position:relative;display:block}.find>svg{position:absolute;left:16px;top:50%;width:20px;margin-top:-12px;color:var(--muted);pointer-events:none}.find #q{padding-left:46px;font-size:calc(18px*var(--us))}
.about{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 20px}.about button{min-height:calc(44px*var(--us));padding:0 16px;border-radius:14px;background:color-mix(in srgb,var(--fg) 5.5%,transparent);font-size:calc(16px*var(--us));font-weight:500}
.rec{display:flex;align-items:center;gap:12px;width:100%;min-height:calc(48px*var(--us));padding:0 4px;text-align:left;border-bottom:1px solid var(--line);font-size:calc(17px*var(--us))}.rec svg{width:18px;color:var(--muted)}
.h4{display:flex;align-items:center;justify-content:space-between;margin:20px 4px 8px;font:600 calc(14px*var(--us))/1.5 var(--fu);color:var(--muted)}.h4:first-child{margin-top:4px}.h4 button{min-height:44px;margin:-10px -8px;padding:0 8px;border-radius:12px;color:var(--accent);font-weight:600}
.goto{display:block;width:100%;text-align:left;margin:2px 0 14px;padding:14px 16px;border-radius:18px;background:color-mix(in srgb,var(--accent) 10%,transparent)}.goto b{display:flex;justify-content:space-between;align-items:center;font:700 calc(20px*var(--us))/1.3 var(--fu);letter-spacing:-.02em}.goto b svg{width:18px;color:var(--accent)}.goto span{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:4;overflow:hidden;margin-top:6px;font:calc(16.500px*var(--us))/1.55 var(--fb)}
.bk1{border-bottom:1px solid var(--line);margin-bottom:4px}.bk1>button{display:flex;justify-content:space-between;align-items:center;width:100%;min-height:calc(52px*var(--us));padding:0 4px;text-align:left;font-size:calc(18px*var(--us));font-weight:600}.bk1 em{font-style:normal;font-weight:400;font-size:calc(15px*var(--us));color:var(--muted)}
.by{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:0 -20px 4px;padding:0 20px 4px}.by::-webkit-scrollbar{display:none}.by button{flex:none;min-height:44px;padding:0 14px;border-radius:14px;border:1px solid var(--line);font-size:calc(15px*var(--us));white-space:nowrap}.by em{font-style:normal;color:var(--muted);margin-left:5px}.by [aria-pressed=true]{background:var(--accent);border-color:var(--accent);color:var(--on)}.by [aria-pressed=true] em{color:inherit}
.wide .by{flex-wrap:wrap;max-height:124px;overflow-y:auto}
.cnt u{text-decoration:none;color:var(--fg);font-weight:600}
#out .row{padding:12px 10px;margin:0 -6px;width:calc(100% + 12px)}
/* step through what you found without opening Search again */
#hits{position:fixed;z-index:4;left:50%;bottom:calc(env(safe-area-inset-bottom) + 88px);display:flex;align-items:center;height:46px;padding:0 3px;border-radius:23px;border:1px solid color-mix(in srgb,var(--fg) 7%,transparent);box-shadow:0 2px 8px rgba(30,20,8,.06),0 12px 36px rgba(30,20,8,.16);opacity:0;visibility:hidden;transform:translate(-50%,14px);transition:opacity .3s,transform .4s var(--e),visibility 0s .3s;font-size:calc(15px*var(--ub));white-space:nowrap}
#hits::before{content:"";position:absolute;z-index:-1;inset:-48px;clip-path:inset(48px round 22px);background:color-mix(in srgb,var(--gt) 72%,transparent);-webkit-backdrop-filter:blur(9px) saturate(1.5);backdrop-filter:blur(9px) saturate(1.5);pointer-events:none}
#hits.up{opacity:1;visibility:visible;transform:translate(-50%,0);transition:opacity .3s,transform .4s var(--e)}
#hits button{height:44px;min-width:44px;border-radius:22px;display:grid;place-items:center}#hits button:disabled{opacity:.3}#hits .m{display:block;padding:0 6px;max-width:190px;overflow:hidden;text-overflow:ellipsis}#hits .m b{font-weight:600}#hits svg{width:20px}
.wide #hits{left:var(--mid)}
@media(prefers-reduced-transparency:reduce){#hits::before{background:var(--card)}}:root[data-hc] #hits::before{background:var(--card)}
</style>
'''
j=s.index('<script>\nconst CONFIG');k=s.rindex('</head>',0,j);s=s[:k]+css+s[k:]
m=re.search(r'<span class="logo">.*?</span>',s,re.S);assert m
logo=m.group(0).replace('<span class="logo">','<span class="logo" id="name" aria-hidden="true">',1)
r('<div id="pop" role="region"',logo+'\n<div id="hits" role="group" aria-label="Search results"></div>\n<div id="pop" role="region"')
# width and size on big screens
r("V1('--w',{narrow:'540px',normal:'640px',wide:'820px'}[look.w]);","V1('--w',(wide?{narrow:'clamp(600px,42vw,760px)',normal:'clamp(680px,52vw,920px)',wide:'clamp(820px,70vw,1280px)'}:{narrow:'540px',normal:'640px',wide:'820px'})[look.w]);V1('--dz',wide?Math.min(1.3,Math.max(1,.65+innerWidth/3200)):1);")
r("finish();place(0)}\nWQ.addEventListener","finish();place(0);style()}\naddEventListener('resize',()=>wide&&style());\nWQ.addEventListener")
r("suit();style();jump(at,begin);","suit();style();jump(at,begin);")
i=s.index(" menu:{high:1,cls:'foot1',t:()=>");s=s.replace(" menu:{high:1,cls:'foot1',t:()=>"," menu:{high:1,cls:'foot1',t:()=>wide?'Menu':",1)
# ---------------- search itself
cut(" search:{t:()=>'Search'","\n",""" search:{t:()=>'Search',tall:1,h:()=>'<div class="stick"><label class="find"><span class="sr">Words, a topic or a place in the Bible</span><svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg><input id="q" type="search" enterkeyhint="search" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Words, or John 3:16"></label></div><div id="out">'+rest()+'</div>'},""")
cut("const rest=()=>recent.length?","\n","""const rest=()=>{const I='<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>';return(recent.length?'<div class="h4">Recent<button data-wipe>Clear</button></div>'+recent.map((q,i)=>`<button class="rec p" data-q="${i}">${I}<span>${esc(q)}</span></button>`).join(''):'')+'<div class="h4">Find a passage about</div><div class="about">'+TOPICS.map((t,i)=>`<button class="p" data-topic="${i}">${t.n}</button>`).join('')+'</div><p class="fine">Put quote marks round words to find them exactly as you type them.</p>'};
/* a few well-known passages for each, chosen by hand: [book, chapter, first verse, last verse] */
const TOPICS=[{n:'Anxiety',w:'anxious anxiety worry worried worrying stress',p:[[49,4,6,7],[39,6,25,27],[59,5,6,7],[18,94,19],[22,41,10]]},{n:'Fear',w:'afraid fear scared frightened',p:[[22,43,1,2],[5,1,9],[18,27,1],[54,1,7],[18,56,3,4]]},{n:'Grief',w:'grief grieving loss mourning bereaved death',p:[[18,34,18],[39,5,4],[42,11,25,26],[51,4,13,14],[65,21,4]]},{n:'Tiredness',w:'tired weary tiredness exhausted rest burnout',p:[[39,11,28,30],[22,40,29,31],[18,23,1,3],[46,12,9],[47,6,9]]},{n:'Forgiveness',w:'forgiveness forgive forgiven guilt shame',p:[[61,1,9],[18,103,11,12],[18,51,1,2],[48,1,7],[22,1,18]]},{n:'Guidance',w:'guidance guide direction decision wisdom',p:[[19,3,5,6],[58,1,5],[18,119,105],[18,32,8],[22,30,21]]},{n:'Hope',w:'hope hopeless despair',p:[[44,15,13],[24,3,22,23],[44,8,28],[59,1,3],[18,42,11]]},{n:'Thankfulness',w:'thankful thanks thankfulness gratitude grateful',p:[[18,100,4,5],[51,5,16,18],[50,3,15,17],[18,107,1],[58,1,17]]},{n:'God’s love',w:'love loved',p:[[42,3,16],[44,8,38,39],[44,5,8],[61,4,9,10],[18,136,1]]}];""")
r("let turnNo=0;","""let turnNo=0;
Object.assign(AL,{'1 jn':61,'2 jn':62,'3 jn':63,'1 pt':59,'2 pt':60,php:49,phlm:56,jdg:6,jgs:6,dt:4,nm:3,lv:2,is:22,ec:20,sos:21,'1 sm':8,'2 sm':9,'1 kgs':10,'2 kgs':11,mt:39,gn:0});
/* "john 3v16", "john 3:16-18" and "1jn 4 9" all find their place */
function spot4(q){q=q.trim().replace(/(\\d)\\s*(?:vv?|verses?)\\.?\\s*(?=\\d)/i,'$1:').replace(/\\bchapter\\b/i,'');const z=q.match(/^(.*\\d\\s*[: .]\\s*(\\d+))\\s*(?:[-–—]|to)\\s*(\\d+)$/i),p=place4(z?z[1]:q);if(p&&z&&p.v&&+z[3]>p.v)p.z=+z[3];return p}
const span4=p=>Array.from({length:Math.min(60,(p.z||p.v)-p.v+1)},(_,i)=>p.v+i);
/* other forms of a word, so forgave also finds forgiven */
const KIN='forgive forgives forgave forgiven forgiving forgiveness|give gives gave given giving|child children|man men|woman women|write writes wrote written writing|speak speaks spoke spoken speaking|know knows knew known knowing|come comes came coming|rise rises rose risen rising arise arose arisen|teach teaches taught teaching|fall falls fell fallen falling|see sees saw seen seeing|go goes went gone going|choose chooses chose chosen choosing|die dies died dying dead death|sing sings sang sung singing|shine shines shone shining|bring brings brought bringing|build builds built building|weep weeps wept weeping|sheep|wife wives|life lives|holy holiness|righteous righteousness|heal heals healed healing|pray prays prayed praying prayer prayers|believe believes believed believing believer believers|anxious anxiety anxieties|afraid fear fears feared'.split('|').map(x=>x.split(' '));
const safe4=x=>x.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&').replace(/'/g,"['’]");
function kin(w){const k=KIN.find(g=>g.includes(w));if(k)return k.join('|');if(w.length<4)return safe4(w)+(/s$/.test(w)?'':'s?');const m=w.match(/^(.*?)(ingly|ings?|edly|ed|eth|est|ies|es|ers?|ness|ly|s|y|e)?$/),st=m[1],suf=m[2]||'';if(st.length<3)return safe4(w);const dbl=/^(ing|ings|ed|er|ers)$/.test(suf)&&/([^aeiousl])\\1$/.test(st)?'(?:'+safe4(st)+'|'+safe4(st.slice(0,-1))+')':safe4(st);return dbl+'(?:e|es|s|y|ies|ied|ed|d|ing|ings|eth|est'+(st.length>3?'|er|ers|ness|ly':'')+')?'}
/* a misspelt word becomes the nearest word the Bible uses */
let vocab;const lexicon=()=>{if(vocab)return vocab;const m=new Map;for(let b=0;b<66;b++)if(books[b])for(const x of index(b))for(const w of x[3].match(/[a-z]+(?:'[a-z]+)?/g)||[])m.set(w,(m.get(w)||0)+1);if(Object.keys(books).length===66)vocab=m;return m};
function apart(a,b,max){if(Math.abs(a.length-b.length)>max)return 9;let p=[],q=Array.from({length:b.length+1},(_,i)=>i),o;for(let i=1;i<=a.length;i++){o=p;p=q;q=[i];let lo=i;for(let j=1;j<=b.length;j++){q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]!==b[j-1]));if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])q[j]=Math.min(q[j],o[j-2]+1);lo=Math.min(lo,q[j])}if(lo>max)return 9}return q[b.length]}
function mend(w){const L4=lexicon();if(w.length<4||L4.has(w))return w;const max=w.length<6?1:2;let best=w,sc=9e9;for(const[x,n]of L4){if(x[0]!==w[0])continue;const d=apart(w,x,max);if(d<=max){const k=d*1e6-n;if(k<sc){sc=k;best=x}}}return best}
let only=-1,found=[],lastQ='',lastTop=0,hits=null;
/* step through the results: the pill above the bar */
function hitbar(){const e=$('hits'),up=!!hits&&!stack.length&&!(sel.size&&!wide)&&!$('bar').classList.contains('off')&&!L.on;e.classList.toggle('up',up);if(!hits)return;const i=hits.i,A1=(d,n,x)=>`<button class="p" data-hit="${d}" aria-label="${n}" ${x?'disabled':''}><svg aria-hidden="true" viewBox="0 0 24 24"><path d="${d<0?'m15 18-6-6 6-6':'m9 18 6-6-6-6'}"/></svg></button>`;
 e.innerHTML=A1(-1,'Previous result',!i)+`<button class="p m" data-hit="0" aria-label="Back to the results"><b>${esc(hits.q)}</b> ${(i+1).toLocaleString('en-GB')} of ${hits.l.length.toLocaleString('en-GB')}</button>`+A1(1,'Next result',i>=hits.l.length-1)+'<button class="p" data-hit="x" aria-label="Close the results"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M18 6 6 18M6 6l12 12"/></svg></button>'}
$('hits').onclick=e=>{const b=e.target.closest('button');if(!b)return;const h=b.dataset.hit;if(h==='x'){hits=null;$('hits').classList.remove('up');return}if(h==='0')return $('bS').click();hits.i+=+h;const[b1,c,v]=hits.l[hits.i];jump({b:b1,c},v);hitbar();$('hits').querySelector(`[data-hit="${h}"]:not(:disabled)`)?.focus({preventScroll:true})};""")
i=s.index("async function look4(keep){");j=s.index("\nconst dark=matchMedia",i)
s=s[:i]+r"""async function look4(keep){const inp=$('q');if(!inp)return;const raw=inp.value.trim(),me=++turnNo,out=$('out');lastQ=raw;if(!keep)only=-1;
 const CH='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="m9 18 6-6-6-6"/></svg>',row=([b,c,v,t],i,hi)=>{let o='',n=0;if(hi)for(const m of t.matchAll(hi)){o+=esc(t.slice(n,m.index))+'<mark>'+esc(m[0])+'</mark>';n=m.index+m[0].length}return`<button class="row p" data-go="${b}:${c}:${v}" data-i="${i}"><b>${label({b,c})}:${v}</b><span>${o+esc(t.slice(n))}</span></button>`};
 if(raw.length<2){out.innerHTML=rest();return}
 const card=p=>{const v=p.v?span4(p):[1,2],sr=have(p)?T:have(p,'web')?'web':'',t=sr?words(p,v,sr):'';if(!sr)load(p.b).then(()=>{if(me===turnNo)look4(1)}).catch(()=>{});return`<button class="goto p" data-first data-go="${p.b}:${p.c}${p.v?':'+p.v+(p.z?':'+p.z:''):''}"><b>${p.v?refs(v,p):label(p)}${CH}</b>${t?`<span>${esc(t)}</span>`:''}</button>`};
 const quoted=/^["“].{2,}/.test(raw),q=raw.replace(/["“”]/g,'').trim(),p=quoted?null:spot4(q);
 if(p?.has){out.innerHTML=card(p);return}
 let h='';const low=plain(q);
 if(!quoted){const n=low.replace(/^([123])\s*/,'$1 '),m=B.map((b,i)=>i).filter(i=>{const x=plain(B[i].n);return x.startsWith(n)||x.replace(/^\d /,'').startsWith(n)}).slice(0,4),al=AL[n];if(al!=null&&!m.includes(al))m.unshift(al);
  h+=m.map((b,i)=>`<div class="bk1"><button class="p" data-peek="${b}" aria-expanded="${m.length===1}">${B[b].n}<em>${B[b].c} chapter${B[b].c>1?'s':''}</em></button>${m.length===1?`<div class="fold open"><div>${chap(b)}</div></div>`:''}</div>`).join('');
  const ti=low.length>3?TOPICS.findIndex(t=>plain(t.n).startsWith(low)||t.w.split(' ').some(x=>x===low||low.length>4&&x.startsWith(low))):-1;if(ti>=0)h+=`<button class="goto p" data-topic="${ti}"><b>Passages about ${TOPICS[ti].n[0]==='G'&&TOPICS[ti].n.includes('’')?TOPICS[ti].n:TOPICS[ti].n.toLowerCase()}${CH}</b></button>`}
 {const m=saves.filter(e=>e.n&&plain(e.n).includes(low)).slice(0,3);if(m.length)h+='<div class="h4">In your notes</div>'+m.map(e=>{const i=Math.max(0,plain(e.n).indexOf(low)-40);return`<button class="row p" data-nid="${saves.indexOf(e)}"><b>${refs(e.v,e)}</b><span>${(i?'…':'')+esc(e.n.slice(i,i+130))}</span></button>`}).join('')}
 let sorry='',web=!far();if(!web){if(q.length<3){out.innerHTML=h;return}if(net.q!==raw||net.s!==T||keep&&net.hits.length<cap){if(!keep)out.innerHTML=h+'<p class="hint">Searching…</p>';try{await ask(raw)}catch(e){web=true;sorry=e?.status===429?'Too many searches just now, so these are':'The '+tr(T).a+' search isn’t working just now, so these are'}if(me!==turnNo)return}}
 if(web&&Object.keys(books).length<66){out.innerHTML=h+'<p class="hint">Opening the whole Bible…</p>';await warm();if(me!==turnNo)return}
 let w=low.match(/[a-z0-9']+/g)||[];if(!w.length){out.innerHTML=h||'<p class="hint">Nothing found.</p>';return}
 const typing=!/\s$/.test(inp.value)&&!quoted;
 const run4=w=>{const X=[],Y=[],ph=new RegExp('\\b'+w.map(safe4).join("[^a-z0-9']+")+'\\b'),ex=w.map(x=>new RegExp('\\b'+safe4(x)+'\\b')),near=w.map((x,i)=>new RegExp('\\b(?:'+kin(x)+(typing&&i===w.length-1&&x.length>2?'|'+safe4(x)+"[a-z']*":'')+')\\b'));let top=0;
  for(let b=0;b<66;b++)if(books[b])for(const x of index(b)){const t=x[3];if(ph.test(t))X.splice(top++,0,[b,...x]);else if(!quoted){if(w.length>1&&ex.every(k=>k.test(t)))X.push([b,...x]);else if(near.every(k=>k.test(t)))Y.push([b,...x])}}return[X,Y]};
 let A=[],Z=[],fixed='';if(!web)A=[...net.hits];else{[A,Z]=run4(w);if(!A.length&&!Z.length&&!quoted){const u=w.map(mend);if(u.join()!==w.join()){w=u;fixed=u.join(' ');[A,Z]=run4(w)}}}
 const every=A.concat(Z),inT=x=>scope==='all'||(scope==='old')===(x[0]<39),per=new Map;every.filter(inT).forEach(x=>per.set(x[0],(per.get(x[0])||0)+1));if(only>=0&&!per.has(only))only=-1;
 const ok=x=>inT(x)&&(only<0||x[0]===only),first=A.filter(ok),rest2=Z.filter(ok),all=first.concat(rest2);found=all;
 const hi=new RegExp(quoted?'\\b'+w.map(safe4).join("[^a-zA-Z0-9]+")+'\\b':'\\b(?:'+w.map((x,i)=>kin(x)+(typing&&i===w.length-1&&x.length>2?'|'+safe4(x)+"[a-z'’]*":'')).join('|')+')\\b','gi');
 const miss=web&&B.some((_,i)=>!books[i]),from1=web&&T!=='web'?(sorry||'These are')+' from the World English Bible. ':'',N0=web||scope!=='all'||only>=0?all.length:net.total,part=!web&&net.more&&(scope!=='all'||only>=0),num=n=>n.toLocaleString('en-GB');
 const say4=all.length?`${num(N0)} verse${N0===1?'':'s'}${part?' so far':''}`:every.length?'None here':quoted?'No verses with exactly those words':'No verses with '+(w.length>1?'those words':'that word');
 if(!every.length&&h&&!quoted){out.innerHTML=h;return}
 h+=(fixed?`<p class="cnt">Showing results for <u>${esc(fixed)}</u></p>`:'')+(every.length?`<div class="seg sl" style="--n:3;--i:${['all','old','new'].indexOf(scope)}">${[['all','All'],['old','Old Testament'],['new','New Testament']].map(([k,n])=>`<button data-w="${k}" aria-pressed="${scope===k}">${n}</button>`).join('')}</div>`+(per.size>1||only>=0?`<div class="by" role="group" aria-label="Choose a book">${[...per].sort((a,b)=>a[0]-b[0]).map(([b,n])=>`<button class="p" data-only="${b}" aria-pressed="${only===b}">${B[b].n}${web?`<em>${num(n)}</em>`:''}</button>`).join('')}</div>`:''):'')
 +`<p class="cnt" role="status">${from1}${say4}${miss?'. Some books didn’t load.':''}</p>`;
 all.slice(0,cap).forEach((x,i)=>{if(i===first.length&&web)h+=`<div class="h4">${first.length?'Similar words':'With similar words'}</div>`;h+=row(x,i,hi)});
 if(all.length>cap||!web&&net.more)h+='<button class="li p" data-more style="justify-content:center">Show more</button>';
 if(miss)warmed=null;const bs=out.querySelector('.by')?.scrollLeft||0;out.innerHTML=h;if(keep){const y=out.querySelector('.by');if(y){y.scrollLeft=bs;const c=y.querySelector('[aria-pressed=true]');if(c&&(c.offsetLeft<y.scrollLeft||c.offsetLeft+c.offsetWidth>y.scrollLeft+y.clientWidth))y.scrollLeft=c.offsetLeft-y.offsetLeft-20;if(c&&wide)y.scrollTop=c.offsetTop-y.offsetTop-4}}else out.closest('.pane').scrollTop=0}
/* a topic opens as a short list of passages */
async function topic(i){const t=TOPICS[i],me=++turnNo,out=$('out');$('q').value='';lastQ='';out.innerHTML='<p class="hint">Opening…</p>';await Promise.all([...new Set(t.p.map(x=>x[0]))].map(b=>load(b).catch(()=>{})));if(me!==turnNo||!$('out'))return;
 found=t.p.map(([b,c,v])=>[b,c,v,'']);out.innerHTML=`<div class="h4">Passages about ${t.n.includes('’')?t.n:t.n.toLowerCase()}<button data-all4>All topics</button></div>`+t.p.map(([b,c,v,z],k)=>{const p={b,c,v,z},a=z?span4(p):[v],sr=have(p)?T:'web';return`<button class="row p" data-go="${b}:${c}:${v}${z?':'+z:''}" data-i="${k}" data-n="${esc(t.n)}"><b>${refs(a,p)}</b><span>${esc(words(p,a,sr))}</span></button>`}).join('')}
"""+s[j:]
# handlers
r("const[b,c,v0]=d.go.split(':').map(Number),v=d.id?saves[+d.id].v:v0;if(stack.at(-1).k==='search')keep($('q').value);","const[b,c,v0,z0]=d.go.split(':').map(Number),v=d.id?saves[+d.id].v:z0?span4({v:v0,z:z0}):v0,hq=$('q')?.value.trim();if(stack.at(-1).k==='search'){if(hq)keep(hq);lastTop=stack.at(-1).e.scrollTop;hits=d.i!=null?{q:d.n||hq.replace(/[\"“”]/g,''),l:found.map(x=>[x[0],x[1],x[2]]),i:+d.i}:null}else hits=null;")
r("way(o)};\n$('back')","if(!hits)way(o);hitbar()};\n$('back')")
r("else if(d.q){$('q').value=recent[+d.q];cap=60;look4()}","else if(d.q){$('q').value=recent[+d.q];cap=60;look4()}else if(d.topic)topic(+d.topic);else if('all4'in d){$('out').innerHTML=rest()}else if(d.only){only=only===+d.only?-1:+d.only;cap=60;look4(1);stack.at(-1).e.scrollTop=0}else if(d.peek){const b=+d.peek;if(B[b].c===1){hits=null;back=null;hide();go({b,c:1})}else{const x=t.nextElementSibling,on=!x?.classList.contains('open');if(on&&!x)t.insertAdjacentHTML('afterend','<div class=\"fold\"><div>'+chap(b)+'</div></div>');const f=t.nextElementSibling;f.offsetHeight;f.classList.toggle('open',on);f.inert=!on;t.setAttribute('aria-expanded',on)}}")
r("else if(d.w){scope=d.w;look4()}","else if(d.w){scope=d.w;only=-1;cap=60;look4(1);stack.at(-1).e.scrollTop=0}")
r("const f=$('out').querySelector('[data-to]');if(f)f.click()","const f=$('out').querySelector('[data-first]');if(f)f.click()")
r("sh.addEventListener('keydown',e=>{if(e.target.id==='q'","sh.addEventListener('keydown',e=>{if(/^Arrow(Down|Up)$/.test(e.key)&&stack.at(-1)?.k==='search'){const l=[...$('out').querySelectorAll('.goto,.bk1>button,.row,.rec')],i=l.indexOf(document.activeElement);if(l.length&&(i>=0||e.target.id==='q')){e.preventDefault();const n=e.key==='ArrowDown'?l[i+1]:i>0?l[i-1]:$('q');n?.focus()}}\n if(e.target.id==='q'")
r("$('bS').onclick=()=>{scope='all';show('search')};","""$('bS').onclick=()=>{const back4=lastQ,y=lastTop;if(!back4){scope='all';only=-1}const o=only;show('search');if(!$('q')||!back4)return;$('q').value=back4;$('q').select();only=o;look4(1).then(()=>{const e=stack.at(-1)?.e;if(e&&$('q')){e.scrollTop=y;if(hits)$('out').querySelector(`[data-i="${hits.i}"]`)?.setAttribute('aria-current','true')}})};""")
r("$('bar').classList.toggle('off',!on);run=0};","$('bar').classList.toggle('off',!on);run=0;hitbar()};")
r("stage.classList.toggle('focus',sel.size>0);if(!sel.size)return;way(null)","stage.classList.toggle('focus',sel.size>0);hitbar();if(!sel.size)return;way(null)")
r("full=false;sh.classList.remove('full');sh.classList.remove('up','drag');","full=false;setTimeout(hitbar);sh.classList.remove('full');sh.classList.remove('up','drag');")
r("root.classList.add('open');stage.inert","root.classList.add('open');hitbar();stage.inert")
open(P,'w').write(s)
