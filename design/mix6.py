P='/home/claude/t/mix/index.html';s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
css='''<style>
/* ---------- a lighter page ---------- */
html{-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale}
.tx{font-weight:360}:root[data-t=night] .tx{font-weight:340}:root[data-hc] .tx{font-weight:430}
:root[data-t=paper]:not([data-hc]) .tx{color:#2B2A28}:root[data-t=sepia]:not([data-hc]) .tx{color:#3A2814}
:root[data-look="4"] .in .hd h1{font-weight:620}:root[data-look="4"] .ttl i{font-weight:500}
.tx sup{font-weight:400}
/* ---------- the name has its own strip, apart from the reading ---------- */
#mast{display:none}
.wide #mast{display:block;position:fixed;z-index:3;inset:0 0 auto;height:72px;pointer-events:none;border-bottom:1px solid transparent;transition:border-color .3s}
.wide #mast::before{content:"";position:absolute;inset:0;background:color-mix(in srgb,var(--bg) 84%,transparent);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);opacity:0;transition:opacity .3s}
.wide.under #mast{border-color:color-mix(in srgb,var(--fg) 8%,transparent)}.wide.under #mast::before{opacity:1}
.wide #name{position:absolute;left:32px;top:20px;font-size:26px}.wide #name svg{width:28px;height:28px}
.wide .hd{padding-top:132px;margin-bottom:28px}
.wide .in{padding-bottom:180px}
@media(prefers-reduced-transparency:reduce){.wide #mast::before{background:var(--bg);-webkit-backdrop-filter:none;backdrop-filter:none}}
</style>
'''
j=s.index('<script>\nconst CONFIG');k=s.rindex('</head>',0,j);s=s[:k]+css+s[k:]
i=s.index('<span class="logo" id="name"');e=s.index('</span>',i)+7;s=s[:i]+'<div id="mast">'+s[i:e]+'</div>'+s[e:]
r("wide?Math.min(1.3,Math.max(1,.65+innerWidth/3200)):1","wide?Math.min(1.16,Math.max(1,.8+innerWidth/6000)):1")
r("normal:'clamp(680px,52vw,920px)'","normal:'clamp(660px,47vw,840px)'")
r("V1('--lh',{tight:1.5,normal:1.8,loose:2.15}[look.lh])","V1('--lh',{tight:1.5,normal:wide?1.9:1.8,loose:2.2}[look.lh])")
# the strip shows once text passes under it
r("const y=s.scrollTop,d=y-last;last=y;prog();","const y=s.scrollTop,d=y-last;last=y;prog();root.classList.toggle('under',y>56);")
r("function settle(){","function settle(){root.classList.toggle('under',pg[1].scrollTop>56);")
r("bottom>100);put('spot'","bottom>(wide?134:100));put('spot'")
r("getBoundingClientRect().top-64);prog()","getBoundingClientRect().top-(wide?98:64));prog()")
r("if(t<70||z>innerHeight*.72)","if(t<(wide?90:70)||z>innerHeight*.72)")
open(P,'w').write(s)
