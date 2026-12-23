P='/home/claude/t/mix/index.html';s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
css='''<style>
/* the footer link: quiet until you reach for it */
.foot1 .end a{margin-left:-12px;padding:0 12px;border-radius:12px;gap:5px;transition:color .2s,background-color .2s}
.foot1 .end .by1{display:inline;min-height:0;color:inherit}.by1 b{font-weight:700;letter-spacing:.01em}
.end a svg{width:15px;height:15px;stroke-width:2;transition:transform .28s var(--e)}
@media(hover:hover){.end a:hover{color:var(--fg);background:color-mix(in srgb,var(--fg) 5%,transparent)}.end a:hover svg{transform:translate(2px,-2px);color:var(--accent)}}
.end a:focus-visible{color:var(--fg);outline:2px solid var(--accent);outline-offset:-2px}
.end a:active{color:var(--fg);background:color-mix(in srgb,var(--fg) 9%,transparent)}.end a:active svg{transform:translate(1px,-1px);color:var(--accent);transition-duration:.08s}
</style>
'''
j=s.index('<script>\nconst CONFIG');k=s.rindex('</head>',0,j);s=s[:k]+css+s[k:]
r('Made by Honest&nbsp;↗</a>','<span class="by1">Built by <b>HONEST.</b></span><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M7 17 17 7M8.500 7H17v8.500"/></svg><span class="sr"> (opens in a new tab)</span></a>')
r("sh.querySelectorAll('button,input,textarea')","sh.querySelectorAll('button,input,textarea,a[href]')")
open(P,'w').write(s)
