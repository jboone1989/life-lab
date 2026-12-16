from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, subprocess, math, json, os, pathlib, zipfile, shutil, io, hashlib
import cairosvg
P=pathlib.Path(__file__).resolve().parent.parent  # episodes/001/project/ppt-demo-v2
EP=P.parents[1]  # episodes/001
REPO=EP.parents[1]
W,H,FPS=1280,720,24
OUT=P
PAGE_MAP=json.loads((P/'shared-assets-page-map.json').read_text(encoding='utf-8'))
if str(PAGE_MAP.get('status','')).startswith('SUPERSEDED'):
    raise RuntimeError('This renderer mapping is superseded (98.66-second demo). Use episodes/001/project/shared-content/storyboard-79s-page-map.json as the current visual baseline; do not render this historical map.')
PAGE_BY_ID={page['page_id']:page for page in PAGE_MAP['pages']}
MANIFEST=json.loads((EP/'visual-assets'/'manifest.json').read_text(encoding='utf-8'))
ASSET_BY_ID={asset['asset_id']:asset for asset in MANIFEST['assets']}

def git_blob_sha(path):
    data=path.read_bytes()
    if path.suffix.lower() in {'.md','.json','.svg','.py','.txt'}:
        data=data.replace(b'\r\n',b'\n')
    return hashlib.sha1(f"blob {len(data)}\0".encode('utf-8')+data).hexdigest()

article_path=REPO/PAGE_MAP['source_article']['path']
content_map_path=REPO/PAGE_MAP['content_map']['path']
if git_blob_sha(article_path)!=PAGE_MAP['source_article']['git_blob_sha']:
    raise RuntimeError('Stale page map: source article Git blob SHA does not match.')
if git_blob_sha(content_map_path)!=PAGE_MAP['content_map']['git_blob_sha']:
    raise RuntimeError('Stale page map: content map Git blob SHA does not match.')

for page in PAGE_MAP['pages']:
    if len(page['asset_ids'])!=len(page['asset_refs']):
        raise RuntimeError(f"Page {page['page_id']} has mismatched asset IDs and paths.")
    for asset_id,asset_ref in zip(page['asset_ids'],page['asset_refs']):
        if asset_id not in ASSET_BY_ID:
            raise RuntimeError(f"Unknown asset ID: {asset_id}")
        if ASSET_BY_ID[asset_id]['master_path']!=asset_ref:
            raise RuntimeError(f"Asset path mismatch for {asset_id}: {asset_ref}")
        master_path=REPO/asset_ref
        if not master_path.is_file():
            raise FileNotFoundError(master_path)
        expected_git_sha=ASSET_BY_ID[asset_id].get('git_blob_sha')
        if expected_git_sha and git_blob_sha(master_path)!=expected_git_sha:
            raise RuntimeError(f"Git blob SHA mismatch for {asset_id}: {asset_ref}")
        expected_sha256=ASSET_BY_ID[asset_id].get('sha256')
        if expected_sha256 and hashlib.sha256(master_path.read_bytes()).hexdigest()!=expected_sha256:
            raise RuntimeError(f"SHA-256 mismatch for {asset_id}: {asset_ref}")

def asset_path(page_id,index=0):
    page=PAGE_BY_ID[page_id]
    return REPO/page['asset_refs'][index]
C={
 'ink':'#172D35','deep':'#10232C','deep2':'#1A3841','cream':'#F4F0E7','paper':'#F8F5EE',
 'muted':'#66777A','teal':'#39796F','teal2':'#8BB7A8','orange':'#C96745','gold':'#DDBB72',
 'white':'#FFFDF8','line':'#D8D5C9','pale':'#E5EEE8','rose':'#F0DDD2','blue':'#9CB9C4'
}
FONTS={}
def font(size,bold=False,serif=False):
    key=(size,bold,serif)
    if key not in FONTS:
        path='/usr/share/fonts/opentype/noto/'+('NotoSerifCJK-' if serif else 'NotoSansCJK-')+('Bold.ttc' if bold else 'Regular.ttc')
        FONTS[key]=ImageFont.truetype(path,size,index=2)
    return FONTS[key]
def txt(im,xy,s,size=28,color='ink',bold=False,anchor='la',serif=False,spacing=8):
    d=ImageDraw.Draw(im); d.multiline_text(xy,s,font=font(size,bold,serif),fill=C.get(color,color),anchor=anchor,spacing=spacing)
def rr(im,box,fill='white',outline=None,r=22,width=2):
    ImageDraw.Draw(im).rounded_rectangle(box,radius=r,fill=C.get(fill,fill),outline=C.get(outline,outline) if outline else None,width=width)
def line(im,xy,fill='line',width=3): ImageDraw.Draw(im).line(xy,fill=C.get(fill,fill),width=width,joint='curve')
def circ(im,box,fill='teal',outline=None,width=2): ImageDraw.Draw(im).ellipse(box,fill=C.get(fill,fill),outline=C.get(outline,outline) if outline else None,width=width)
def arrow(im,a,b,color='teal',width=5,head=14):
    d=ImageDraw.Draw(im); d.line([a,b],fill=C.get(color,color),width=width)
    ang=math.atan2(b[1]-a[1],b[0]-a[0]); p1=(b[0]-head*math.cos(ang-.55),b[1]-head*math.sin(ang-.55));p2=(b[0]-head*math.cos(ang+.55),b[1]-head*math.sin(ang+.55))
    d.polygon([b,p1,p2],fill=C.get(color,color))
def gradient(size,top,bottom,horizontal=False):
    w,h=size; a=np.array(tuple(bytes.fromhex(top.lstrip('#'))),dtype=float); b=np.array(tuple(bytes.fromhex(bottom.lstrip('#'))),dtype=float)
    t=np.linspace(0,1,w if horizontal else h)
    arr=np.zeros((h,w,3),dtype=np.uint8)
    for i in range(3):
        vals=(a[i]*(1-t)+b[i]*t).astype(np.uint8)
        if horizontal: arr[:,:,i]=np.tile(vals,(h,1))
        else: arr[:,:,i]=np.tile(vals[:,None],(1,w))
    return Image.fromarray(arr,'RGB').convert('RGBA')
def paper_bg(seed=2):
    base=np.array([244,240,231],dtype=np.int16); rng=np.random.default_rng(seed); noise=rng.normal(0,1.6,(H,W,1)); arr=np.clip(base+noise,0,255).astype(np.uint8)
    im=Image.fromarray(arr,'RGB').convert('RGBA')
    # subtle vignette
    yy,xx=np.mgrid[0:H,0:W]; dist=((xx-W/2)/(W*.8))**2+((yy-H/2)/(H*.9))**2
    shade=np.clip(1-dist*.09,.88,1.0)
    a=np.array(im.convert('RGB')).astype(float); a*=shade[:,:,None]; return Image.fromarray(np.uint8(np.clip(a,0,255)),'RGB').convert('RGBA')
def crop_cover(path,size=(W,H),focus=(.5,.5)):
    im=Image.open(path).convert('RGB'); w,h=im.size; tw,th=size; scale=max(tw/w,th/h); nw,nh=int(w*scale),int(h*scale); im=im.resize((nw,nh),Image.Resampling.LANCZOS)
    x=int((nw-tw)*focus[0]); y=int((nh-th)*focus[1]); x=max(0,min(nw-tw,x)); y=max(0,min(nh-th,y)); return im.crop((x,y,x+tw,y+th)).convert('RGBA')
def darken(im,alpha=105,side='all'):
    overlay=Image.new('RGBA',(W,H),(0,0,0,0)); a=np.zeros((H,W),dtype=np.uint8)
    if side=='right':
        for x in range(W): a[:,x]=int(alpha*max(0,min(1,(x-W*.35)/(W*.55))))
    elif side=='left':
        for x in range(W): a[:,x]=int(alpha*max(0,min(1,(W*.7-x)/(W*.55))))
    else: a[:,:]=alpha
    overlay.putalpha(Image.fromarray(a)); return Image.alpha_composite(im,overlay)
def shadow_card(im,box,fill='white',r=22,shadow=(0,10,28,65)):
    x1,y1,x2,y2=box; sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh); d.rounded_rectangle((x1+4,y1+10,x2+4,y2+10),radius=r,fill=(10,25,30,shadow[3])); sh=sh.filter(ImageFilter.GaussianBlur(shadow[2])); im.alpha_composite(sh); rr(im,box,fill,r=r)
def header(im,idx,label,title,dark=False):
    fg='white' if dark else 'ink'; mut='blue' if dark else 'muted'
    txt(im,(58,30),'LIFE LAB',18,'gold' if dark else 'teal',True)
    txt(im,(185,31),'现实 · 认知 · 选择',16,mut)
    txt(im,(1220,31),f'{idx:02d}  /  08',17,mut,True,anchor='ra')
    line(im,[(58,67),(1222,67)],'#45616A' if dark else 'line',1)
    txt(im,(58,91),label.upper(),15,'gold' if dark else 'orange',True)
    txt(im,(58,122),title,42,fg,True,serif=True)
def footer(im,idx,dark=False):
    fg='#8EA2A4' if dark else '#899394'
    txt(im,(60,686),'LIFE LAB  /  财富与选择',14,fg)
    for j in range(8):
        x=1000+j*27; rr(im,(x,691,x+18,695),'gold' if j==idx-1 else ('#49616A' if dark else '#D9D5CA'),r=2)
def layer(): return Image.new('RGBA',(W,H),(0,0,0,0))
def add_label(im,box,text,color='teal',bg='pale',size=20):
    rr(im,box,bg,r=12); txt(im,((box[0]+box[2])//2,(box[1]+box[3])//2),text,size,color,True,anchor='mm')
def photo_panel(im,path,box,focus=(.5,.5),radius=20):
    x1,y1,x2,y2=box; crop=crop_cover(path,(x2-x1,y2-y1),focus); mask=Image.new('L',crop.size,0); ImageDraw.Draw(mask).rounded_rectangle((0,0,crop.width-1,crop.height-1),radius=radius,fill=255); im.paste(crop,(x1,y1),mask)
def svg_panel(im,path,box):
    x1,y1,x2,y2=box
    raw=cairosvg.svg2png(url=str(path),output_width=x2-x1)
    graphic=Image.open(io.BytesIO(raw)).convert('RGBA')
    graphic.thumbnail((x2-x1,y2-y1),Image.Resampling.LANCZOS)
    x=x1+(x2-x1-graphic.width)//2; y=y1+(y2-y1-graphic.height)//2
    im.alpha_composite(graphic,(x,y))

# Stage composition: each page returns background, reveal1, reveal2, and captions.
def make_slide1():
    bg=crop_cover(asset_path('P01'),focus=(.48,.48)); bg=darken(bg,175,'right');
    # dark lower fade
    ov=gradient((W,H),'#0E2028','#0E2028'); ov.putalpha(Image.new('L',(W,H),55)); bg=Image.alpha_composite(bg,ov)
    a=layer(); txt(a,(730,102),'一个十年，',22,'gold',True); txt(a,(730,153),'你留下了什么？',54,'white',True,serif=True)
    b=layer(); txt(b,(730,268),'¥ 960,000',70,'gold',True); txt(b,(734,362),'8,000 元 × 12 个月 × 10 年',23,'white')
    line(b,[(734,415),(1188,415)],'#C5A96F',2); txt(b,(734,452),'累计到手收入，不等于期末财富。',25,'white',True)
    txt(b,(734,536),'第十年，你还有多少选择？',30,'white',True)
    return bg,a,b,["每月到手八千，十年就是九十六万。","十年后，你留下了多少？"]
def make_slide2():
    bg=paper_bg(5); a=layer(); b=layer()
    svg_panel(b,asset_path('P02'),(200,5,1080,645))
    footer(bg,2)
    return bg,a,b,["两个人都月入一万，必要支出却不同。","十年后，累计储蓄可以相差三十六万元。"]
def make_slide3():
    bg=paper_bg(6); a=layer(); b=layer()
    svg_panel(b,asset_path('P03'),(230,5,1050,645))
    footer(bg,3)
    return bg,a,b,["净财富不等于银行卡里的存款。","它是全部资产减去全部负债；还房贷本金时，要同时看现金和债务。"]
def make_slide4():
    bg=crop_cover(asset_path('P04'),focus=(.56,.5)); bg=darken(bg,135,'left')
    # add translucent dark panel left
    panel=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(panel).rounded_rectangle((42,82,652,642),radius=24,fill=(14,34,42,220)); bg=Image.alpha_composite(bg,panel)
    a=layer(); txt(a,(78,112),'03 / 起点与环境',17,'gold',True); txt(a,(78,155),'两份工作，',42,'white',True,serif=True); txt(a,(78,210),'不是人人都能选。',42,'white',True,serif=True)
    b=layer();
    rr(b,(78,314,608,420),'#27444B',r=16); txt(b,(102,333),'工作 A',18,'blue',True); txt(b,(102,366),'工资更高',29,'white',True); txt(b,(574,376),'当下更稳',18,'gold',True,anchor='ra')
    rr(b,(78,440,608,546),'#27444B',r=16); txt(b,(102,459),'工作 B',18,'blue',True); txt(b,(102,492),'少挣 2,000 / 月',29,'white',True); txt(b,(574,502),'可学新技术',18,'gold',True,anchor='ra')
    txt(b,(78,575),'房租、照护和家庭责任，会改变能承担的选择。',17,'white')
    txt(b,(78,614),'示意情境：不是所有人都能承受短期降薪。',15,'#D6D8D1')
    return bg,a,b,["一份工作工资更高，另一份能学到新技术。","但房租和家庭责任，会改变一个人能承担的选择。"]
def make_slide5():
    bg=paper_bg(8); header(bg,5,'04 / 风险缓冲','应急储蓄，买到的是一点时间',False)
    a=layer();
    # two paths timeline
    shadow_card(a,(70,214,600,570),'white',r=20); shadow_card(a,(680,214,1210,570),'white',r=20)
    txt(a,(104,242),'没有应急储蓄',28,'orange',True); txt(a,(714,242),'有应急储蓄',28,'teal',True)
    txt(a,(104,305),'收入中断',20,'muted'); arrow(a,(230,318),(230,376),'orange',4)
    add_label(a,(104,388,550,444),'尽快恢复收入','orange','rose',22)
    txt(a,(104,477),'选择空间容易被账单压缩',20,'muted')
    txt(a,(714,305),'收入中断',20,'muted'); arrow(a,(840,318),(840,376),'teal',4)
    add_label(a,(714,388,1160,444),'搜索 · 比较 · 面试','teal','pale',22)
    txt(a,(714,477),'有机会等待更合适的选择',20,'muted')
    b=layer();
    txt(b,(640,600),'储蓄不保证找到更好的工作，但能降低“必须马上接受”的压力。',20,'ink',True,anchor='ma')
    txt(b,(640,638),'这是选择空间的变化，不是固定的求职时间预测。',15,'muted',anchor='ma')
    footer(bg,5)
    return bg,a,b,["两个人同时失业，应急储蓄会带来什么不同？","它不保证找到好工作，却能让你不必马上接受第一份。"]
def make_slide6():
    bg=paper_bg(9); a=layer(); b=layer()
    svg_panel(b,asset_path('P06'),(370,5,910,645))
    footer(bg,6)
    return bg,a,b,["财富是过去资源变化留下的结果。","它也可能影响下一次选择，但这不是自动发生的循环。"]
def make_slide7():
    bg=paper_bg(10); a=layer(); b=layer()
    svg_panel(b,asset_path('P07'),(240,5,1040,645))
    footer(bg,7)
    return bg,a,b,["一项客服研究发现，AI助手提高了工作效率。","每小时解决的问题数平均增加百分之十五，不等于工资上涨百分之十五。"]
def make_slide8():
    bg=paper_bg(11); a=layer(); b=layer()
    svg_panel(b,asset_path('P08'),(260,5,1020,645))
    footer(bg,8)
    return bg,a,b,["接下来三十天，不必决定未来十年。","算清账、找出瓶颈、做一次低成本尝试，再决定继续还是调整。"]

BUILD=[make_slide1,make_slide2,make_slide3,make_slide4,make_slide5,make_slide6,make_slide7,make_slide8]
NARR=[]

def make_caption(im,s,dark=False):
    # subtitles live on a translucent bottom strip, avoid footer region
    bar=Image.new('RGBA',(W,70),(8,20,25,180 if dark else 150)); im.alpha_composite(bar,(0,H-70))
    txt(im,(W//2,H-36),s,22,'white',True,anchor='mm')

def run(cmd): subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
def tts(text,path):
    run(['espeak','-v','zh','-s','166','-p','43','-a','170','-w',str(path),text])
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def composite(bg,l1,l2,p1,p2):
    im=bg.copy()
    for lay,p in [(l1,p1),(l2,p2)]:
        if p<=0: continue
        x=lay.copy(); x.putalpha(x.getchannel('A').point(lambda a:int(a*p))); im=Image.alpha_composite(im,x)
    return im

def main():
    if not PAGE_MAP.get('render_gate',{}).get('execute_render',False):
        raise RuntimeError('Video rendering is paused: page-map render_gate.execute_render must be true after explicit producer authorization.')
    if os.environ.get('LIFELAB_ALLOW_VIDEO_RENDER')!='1':
        raise RuntimeError('Video rendering requires LIFELAB_ALLOW_VIDEO_RENDER=1 after explicit producer authorization.')
    (P/'tmp').mkdir(exist_ok=True); (P/'pages').mkdir(exist_ok=True); (P/'render-output').mkdir(exist_ok=True)
    silence=P/'tmp'/'silence.wav'
    run(['ffmpeg','-y','-f','lavfi','-i','anullsrc=r=22050:cl=mono','-t','0.32',str(silence)])
    records=[]; clips=[]
    for idx,builder in enumerate(BUILD,1):
        bg,l1,l2,caps=builder()
        stage1=composite(bg,l1,layer(),1,0)
        stage2=composite(bg,l1,l2,1,1)
        dark=(idx in [1,3,4,6,7,8])
        make_caption(stage1,caps[0],dark=dark)
        make_caption(stage2,caps[1],dark=dark)
        p1=P/'pages'/f'{idx:02d}_stage1.jpg'; p2=P/'pages'/f'{idx:02d}_stage2.jpg'
        stage1.convert('RGB').save(p1,quality=94,subsampling=0); stage2.convert('RGB').save(p2,quality=94,subsampling=0)
        stage2.convert('RGB').save(P/'pages'/f'{idx:02d}.png',optimize=True)
        wavs=[]; durs=[]
        for j,say in enumerate(caps):
            wp=P/'tmp'/f'{idx:02d}_{j}.wav'; d=tts(say,wp); wavs.append(wp); durs.append(d)
        voice=P/'tmp'/f'{idx:02d}_voice.wav'
        run(['ffmpeg','-y','-i',str(wavs[0]),'-i',str(silence),'-i',str(wavs[1]),'-filter_complex','[0:a][1:a][2:a]concat=n=3:v=0:a=1,apad','-t',str(max(8.5,sum(durs)+1.0)),str(voice)])
        dur=max(8.5,sum(durs)+1.0); split=min(durs[0]+.25,dur-2.0); fade=.5
        # Create 12 blended stills to reveal the second information layer.
        frame_dir=P/'tmp'/f'slide_{idx:02d}'; frame_dir.mkdir(exist_ok=True)
        p1im=Image.open(p1).convert('RGB'); p2im=Image.open(p2).convert('RGB')
        entries=[]
        first='../pages/'+p1.name; final='../pages/'+p2.name
        entries.append((first,split))
        for k in range(12):
            alpha=(k+1)/12
            blend=Image.blend(p1im,p2im,alpha)
            fp=frame_dir/f'blend_{k:02d}.jpg'; blend.save(fp,quality=90,subsampling=0)
            entries.append((str(fp.relative_to(P/'tmp')),fade/12))
        remain=max(.5,dur-split-fade)
        entries.append((final,remain))
        listfile=P/'tmp'/f'{idx:02d}_frames.txt'
        listfile.write_text(''.join(f"file '{name}'\nduration {seconds:.8f}\n" for name,seconds in entries)+f"file '{final}'\n")
        clip=P/'tmp'/f'{idx:02d}.mp4'; clips.append(clip)
        run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(listfile),'-i',str(voice),
             '-vf','fps=24,format=yuv420p','-map','0:v:0','-map','1:a:0','-af','apad','-t',str(dur),
             '-c:v','libx264','-preset','ultrafast','-crf','20','-threads','2','-c:a','aac','-b:a','128k','-movflags','+faststart',str(clip)])
        page_spec=PAGE_BY_ID[f'P{idx:02d}']
        asset_hashes=[{'asset_id':asset_id,'git_blob_sha':ASSET_BY_ID[asset_id].get('git_blob_sha'),'sha256':ASSET_BY_ID[asset_id].get('sha256')} for asset_id in page_spec['asset_ids']]
        records.append({'page':idx,'page_id':page_spec['page_id'],'content_unit_ids':page_spec['content_unit_ids'],'asset_ids':page_spec['asset_ids'],'asset_refs':page_spec['asset_refs'],'asset_hashes':asset_hashes,'source_article_blob_sha':PAGE_MAP['source_article']['git_blob_sha'],'content_map_blob_sha':PAGE_MAP['content_map']['git_blob_sha'],'duration_s':round(dur,2),'narration':caps,'reveal_after_s':round(split,2),'render_status':'RENDERED_FROM_SHARED_MASTERS'})
        print(f'page {idx}: {dur:.1f}s',flush=True)
    concat=P/'tmp'/'clips.txt'; concat.write_text(''.join(f"file '{c.name}'\n" for c in clips))
    out=OUT/'life_lab_ppt_demo_v2.mp4'
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(out)])
    (P/'storyboard.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
    sheet=Image.new('RGB',(1600,1800),'#101E24')
    for i in range(8):
        im=Image.open(P/'pages'/f'{i+1:02d}.png').resize((800,450),Image.Resampling.LANCZOS)
        sheet.paste(im,((i%2)*800,(i//2)*450))
    sheet.save(OUT/'life_lab_storyboard_v2.jpg',quality=94)
    (P/'render-output'/'README.generated.md').write_text('# Life Lab PPT-style video sample v2\n\n- Source article: episodes/001/04-article.md from jboone1989/life-lab.\n- 8-slide, 16:9 editorial presentation style.\n- Three generated photographic scenes are used once each; factual charts and numbers are typeset separately in code.\n- Each page has two reveal stages, a short dissolve, narration and captions.\n- Voice is local espeak Mandarin TTS; it is synthetic.\n- Numerical examples are labeled as simplified assumptions; the AI study statistic is not presented as wage growth.\n\nRun: python source/render.py (requires Pillow, numpy, CairoSVG, ffmpeg, espeak, Noto CJK fonts). The script reads shared masters from episodes/001/visual-assets/masters and SVG sources from episodes/001/layout/figures. This is a source update only; do not render the paused Demo without renewed authorization.\n',encoding='utf-8')
    zip_path=OUT/'life_lab_ppt_source_v2.zip'
    with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
        for f in P.rglob('*'):
            if f.is_file() and 'tmp' not in f.parts and f != zip_path and f.name not in ('life_lab_ppt_demo_v2.mp4','life_lab_storyboard_v2.jpg'): z.write(f,f.relative_to(OUT))
    print(out,flush=True)
if __name__=='__main__': main()

