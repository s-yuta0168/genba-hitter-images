import sys, json, html
from playwright.sync_api import sync_playwright
# usage: make_slides.py slides.json outdir
# slides.json: [{"lines":["..",".."], "accent":"強調する語(任意)"}, ...]
TPL = """<html><body style="margin:0;width:1080px;height:1350px;background:linear-gradient(160deg,#1b2a47,#141E33 60%,#0e1626);font-family:'Noto Sans CJK JP';color:#fff;position:relative;overflow:hidden">
<div style="position:absolute;right:-180px;top:-180px;width:560px;height:560px;border-radius:50%;background:#3b3418"></div>
<div style="position:absolute;left:80px;top:90px;font-size:34px;font-weight:700;color:#F2A900;letter-spacing:.2em">GENBA HITTER</div>
<div style="position:absolute;left:80px;top:150px;width:120px;height:8px;background:#F2A900"></div>
<div style="position:absolute;left:80px;right:80px;top:230px;bottom:260px;display:flex;align-items:center"><div style="font-size:%(fs)spx;font-weight:900;line-height:1.35;white-space:nowrap">%(body)s</div></div>
<div style="position:absolute;left:80px;bottom:110px;font-size:40px;font-weight:700;opacity:.85">ゲンバヒッター ｜ %(n)s / %(t)s</div>
<div style="position:absolute;right:80px;bottom:110px;font-size:40px;color:#F2A900;font-weight:900">%(next)s</div>
</body></html>"""
slides=json.load(open(sys.argv[1])); out=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for i,s in enumerate(slides,1):
        lines=[html.escape(l) for l in s['lines']]
        a=s.get('accent')
        if a: lines=[l.replace(html.escape(a),'<span style="color:#F2A900">%s</span>'%html.escape(a)) for l in lines]
        mx=max(len(l) for l in s['lines'])
        fs=s.get('fs') or (120 if mx<=9 else 104 if mx<=11 else 88 if mx<=13 else 72)
        d=dict(fs=fs,body='<br>'.join(lines),n=i,t=len(slides),next='スワイプ →' if i<len(slides) else '')
        h=TPL
        for k,v in d.items(): h=h.replace('%('+k+')s',str(v))
        pg.set_content(h)
        pg.screenshot(path=f'{out}/{i:02d}.jpg',type='jpeg',quality=82)
    b.close()
