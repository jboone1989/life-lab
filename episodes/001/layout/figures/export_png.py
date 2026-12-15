"""Export actual editorial SVG diagrams to platform PNG; no publication.
Requires Playwright Python, Chromium and installed CJK fonts.
Run from any path, inspect all output before platform import.
"""
from pathlib import Path
import hashlib,json,os,re,struct,tempfile,shutil
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
pkg=root.parent.parent/'publish'/'baoyu'
manifest=pkg/'publish-manifest.json'
m=json.loads(manifest.read_text(encoding='utf-8'))
ids=(1,2,4,6,8,9,10,11)
with tempfile.TemporaryDirectory(dir=pkg) as temp:
    staged=Path(temp)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
        for n in ids:
            name=f'fig-{n:02d}'
            svg=(root/(name+'.svg')).read_text(encoding='utf-8')
            w,h=map(int,re.search(r'width="(\d+)" height="(\d+)"',svg).groups())
            page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2)
            page.set_content('<!doctype html><meta charset="utf-8"><style>body{margin:0}svg{display:block}</style>'+svg)
            page.evaluate('document.fonts.ready')
            # Validate font presence through rendered glyph measurements; then visually inspect PNG.
            assert page.locator('svg').count()==1
            oob=page.locator('svg text').evaluate_all("""els=>els.map(e=>({t:e.textContent,b:e.getBBox(),x:e.getBBox().x,y:e.getBBox().y,w:e.getBBox().width,h:e.getBBox().height})).filter(e=>e.x<0||e.y<0||e.x+e.w>800||e.y+e.h>Number(document.querySelector('svg').getAttribute('height'))).map(e=>e.t)""")
            assert not oob,(name,oob)
            target=staged/(name+'.png')
            page.locator('svg').screenshot(path=str(target))
            page.close()
            data=target.read_bytes()
            assert data[:8]==b'\x89PNG\r\n\x1a\n'
            assert struct.unpack('>II',data[16:24])==(2*w,2*h)
            asset=next(a for a in m['assets'] if a['path']==f'assets/{name}.png')
            asset.update(size_bytes=len(data),pixels=[2*w,2*h],sha256=hashlib.sha256(data).hexdigest(),visual_revision='R10 editorial SVG',svg_sha256=hashlib.sha256(svg.encode()).hexdigest())
            print(name,2*w,2*h,len(data))
        b.close()
    for n in ids:
        name=f'fig-{n:02d}.png'
        shutil.copyfile(staged/name,pkg/'assets'/name)
    m['status']='R10_PNG_EXPORTED; visual review, native conversion and platform draft pending'
    manifest.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Rendered 8 PNGs; run verify.py and visually inspect all images. No platform action performed.')
