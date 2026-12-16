#!/usr/bin/env python3
"""Validate the integrated article in Chromium. Run from any directory with Playwright and Chromium installed."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json,os,base64
root=Path(__file__).resolve().parent.parent
md=(root/'04-article.md').read_text(); blocks=re.split(r'\n\n+',md.strip())
expected=[x.replace('**','') for x in blocks[1:] if not x.startswith(('#','|','- [S','[下载或打印')) and x!='---']
refs=re.findall(r'^- \[(S\d\d)\] \[([^\]]+)\]\((.+)\)$',md,re.M)
table=next(x for x in blocks if x.startswith('|')); rows=[[c.strip() for c in r.strip().strip('|').split('|')] for r in table.splitlines() if not re.match(r'^\|\s*[-:]',r)]
result=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
 for width,height in [(1440,1000),(768,1024),(390,844),(320,720)]:
  page=b.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
  errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
  # Offline browser: resolve exact local image bytes into data URIs for rendering.
  # The generated article itself retains repository-relative image references.
  html=(root/'04-article.html').read_text()
  def embed(m):
   path=m.group(1); payload=base64.b64encode((root/path).read_bytes()).decode()
   mime='image/svg+xml' if path.endswith('.svg') else ('image/webp' if path.endswith('.webp') else 'image/jpeg')
   return f'data-original-src="{path}" src="data:{mime};base64,{payload}"'
  html=re.sub(r'src="(publish/baoyu/assets/[^"\s]+\.jpg|visual-assets/masters/[^"\s]+\.webp|layout/figures/fig-\d+\.svg)"',embed,html)
  page.set_content(html,wait_until='load');page.evaluate('document.fonts.ready')
  data=page.evaluate('''() => ({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,bodyWidth:document.querySelector('.reading').getBoundingClientRect().width,images:[...document.images].map(x=>({path:x.getAttribute('data-original-src'),loaded:x.complete&&x.naturalWidth>0,naturalWidth:x.naturalWidth,width:Math.round(x.getBoundingClientRect().width)})),figures:document.querySelectorAll('figure').length,linksUnresolved:[...document.querySelectorAll('a[href^="#"]')].filter(x=>!document.getElementById(x.getAttribute('href').slice(1))).map(x=>x.getAttribute('href')),overflow:[...document.querySelectorAll('figure, .fig-content, .table-wrap, .flow li, .grid>div, .bar-row, .steps li')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>x.id||x.className)})''')
  actual=page.locator('[data-prose]').all_text_contents(); assert actual==expected, (len(actual),len(expected))
  rr=page.locator('.references li').evaluate_all("els=>els.map(e=>[e.id.slice(4),e.querySelector('a').textContent,e.querySelector('a').getAttribute('href')])")
  assert [list(x) for x in refs]==rr
  rws=page.locator('.table-wrap tr').evaluate_all("rows=>rows.map(r=>[...r.querySelectorAll('th,td')].map(c=>{const d=c.cloneNode(true);d.querySelectorAll('.mobile-label').forEach(n=>n.remove());return d.textContent.trim()}))")
  assert rows==rws
  assert data['scrollWidth']==width and not data['overflow'] and not data['linksUnresolved'] and not errors,data
  assert len(data['images'])==14 and all(x['loaded'] for x in data['images']) and data['figures']==14,data
  data.update({'prose_exact':len(actual),'refs_exact':len(refs),'table_rows_exact':len(rows),'page_errors':errors})
  if width in (1440,390):
   page.screenshot(path=str(root/'layout'/('desktop-cover.jpg' if width==1440 else 'mobile-cover.jpg')),type='jpeg',quality=78)
   for id in ['art-IMG-001-02','art-A02','art-A03','art-A04','fig-04','fig-09','fig-12']:
    page.locator('#'+id).screenshot(path=str(root/'layout'/f'{width}-{id}.jpg'),type='jpeg',quality=78)
  result.append(data);page.close();print(width,'PASS',flush=True)
 b.close()
(root/'layout/browser-qa.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
