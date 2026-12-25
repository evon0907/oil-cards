import sys,json
from playwright.sync_api import sync_playwright
bg,out,zh,en,la,no=sys.argv[1:7]; poem=sys.argv[7].split('/')
cols=''.join(f'<div class="c" style="left:{1052-i*82}px">{l}</div>' for i,l in enumerate(poem))
html=f'''<!doctype html><meta charset="utf-8"><base href="file:///home/claude/cards/"><link rel="stylesheet" href="node_modules/@fontsource/lxgw-wenkai-tc/400.css"><link rel="stylesheet" href="node_modules/@fontsource/lxgw-wenkai-tc/700.css"><link rel="stylesheet" href="node_modules/@fontsource/cormorant-garamond/500-italic.css"><style>
body{{margin:0;width:1200px;height:2000px;position:relative;background:url(art/{bg}) 0 0/1200px 2000px;color:#33231A;font-family:"LXGW WenKai TC"}}
.c{{position:absolute;top:128px;width:60px;font-size:56px;line-height:72px;text-align:center;word-break:break-all;opacity:.94}}
.z{{position:absolute;left:104px;top:1662px;font-size:122px;line-height:1.1;letter-spacing:10px;font-weight:400;opacity:.95}}
.e,.l{{position:absolute;left:110px;font-family:"Cormorant Garamond";font-style:italic;font-weight:500}} .e{{top:1800px;font-size:62px;line-height:1}} .l{{top:1864px;font-size:52px;line-height:1;opacity:.82}}
.s{{position:absolute;left:846px;top:560px;width:60px;height:60px;display:grid;place-items:center;color:#FBEFDC;font-size:38px;line-height:1}}
</style>{cols}<div class="s">{no}</div><div class="z">{zh}</div><div class="e">{en}</div><div class="l">{la}</div>'''
open('/home/claude/cards/art/_c.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1200,'height':2000}); g.goto('file:///home/claude/cards/art/_c.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500); g.screenshot(path=out,type='png'); b.close()
