"""Original explainer reference exercise. Pillow+CairoSVG+FFmpeg+eSpeak; no downloaded visuals.
Run: python render.py. The Mandarin voice is temporary, not a release voice.
"""
from pathlib import Path
import math, subprocess, wave, io, json, random, os, hashlib
from PIL import Image,ImageDraw,ImageFont
import cairosvg
SOURCE=Path(__file__).resolve().parent
P=Path(os.environ.get("LIFE_LAB_RENDER_OUT",str(SOURCE))).resolve()
voice_dir=os.environ.get("LIFE_LAB_VOICE_DIR")
if voice_dir:
 if P==SOURCE: raise ValueError("Set LIFE_LAB_RENDER_OUT to a new output folder")
 P.mkdir(parents=True,exist_ok=False)
else: P.mkdir(parents=True,exist_ok=True)
W,H=1280,720; FPS=30
PAPER='#f7f2e7'; INK='#253b3b'; TEAL='#286d63'; RUST='#a44c31'; GRAY='#6b7772'; TAN='#dfc5a0'; PALE='#e3e9dd'; WHITE='#fffaf1'
FONT=os.environ.get('LIFE_LAB_FONT_REGULAR','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'); BOLD=os.environ.get('LIFE_LAB_FONT_BOLD','/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')
fonts={}
def font(n,b=False):
 k=(n,b)
 if k not in fonts: fonts[k]=ImageFont.truetype(BOLD if b else FONT,n,index=2)
 return fonts[k]
def txt(d,x,y,s,n=32,c=INK,b=False,anchor='mm'):d.text((x,y),s,font=font(n,b),fill=c,anchor=anchor)
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
def appear(t,a,b=.45):return ease((t-a)/b)
def path(d,fill='none',stroke=INK,sw=3):return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
def rect(x,y,w,h,fill,stroke=INK,rx=3,sw=3):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def circ(x,y,r,fill,stroke=INK,sw=3):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def group(x,y,scale,content):return f'<g transform="translate({x} {y}) scale({scale})">{content}</g>'
def sprite(name,w,h,body):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
 (P/f'{name}.svg').write_text(s);return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert('RGBA')
# A hand-drawn-inspired original character silhouette. Separate poses, consistent coat and face.
def person(pose='think',shirt=TEAL,skin='#efcca4',hair='#263e3b'):
 s=path('M48 159Q68 119 104 120Q145 115 164 150L181 225 153 241 145 201 149 297 103 301 93 235 77 300 32 296 46 200Z',shirt)
 s+=path('M34 297L76 297 76 328 22 328Q13 318 34 309Z',INK)+path('M104 301L149 297 153 327 97 328Q87 319 104 309Z',INK)
 s+=path('M88 102L87 130Q103 145 120 129L122 99',skin)+path('M57 50Q67 17 108 17Q148 19 151 65L145 92Q132 119 103 119Q70 118 59 84Z',skin)
 s+=path('M58 72Q38 31 69 14Q102 -2 132 16Q157 29 157 56L142 57 129 39Q106 63 70 54L67 79Z',hair)
 s+=path('M71 65Q58 57 56 72Q56 86 70 86',skin)+path('M83 66L91 64M115 64L123 66M103 69L100 81 106 84',sw=2.4)
 s+=circ(89,71,2.2,INK,INK,0)+circ(120,71,2.2,INK,INK,0)+path('M95 96Q105 101 116 93',sw=2.5)
 s+=path('M74 135L103 151 131 133M103 151L105 224',stroke='#d5dfcf',sw=2.2)
 if pose=='think':s+=path('M50 150Q30 177 55 209L102 197 99 180 68 185 73 167',shirt)+path('M99 180Q109 169 120 174L129 184Q123 195 102 197Z',skin)+path('M159 150Q180 161 170 189L140 121 123 116Q116 110 124 103L144 108 164 145',skin)
 elif pose=='work':s+=path('M50 150Q25 175 40 202L96 222 105 206 64 183 70 164',shirt)+path('M96 222L115 226 127 219 112 206 105 206Z',skin)+path('M159 151Q180 174 167 204L124 222 113 207 148 181 140 165',shirt)+path('M124 222L107 229 96 222 113 207Z',skin)
 else:s+=path('M50 150Q31 174 40 209L60 218 71 180 76 164',shirt)+path('M60 218L65 240 48 244 39 226 40 209Z',skin)+path('M159 151Q188 170 202 134L216 142Q209 190 177 201L148 179Z',shirt)+path('M202 134Q199 120 208 110L213 99Q220 96 220 112L228 111 232 119 216 142Z',skin)
 return s
sprites={}
sprites['think']=sprite('person-think',250,345,person('think'))
sprites['work']=sprite('person-work',250,345,person('work'))
sprites['talk']=sprite('person-talk',250,345,person('talk'))
sprites['customer']=sprite('person-customer',250,345,person('talk','#be8d6d','#d6ab84','#5d4438'))
sprites['book']=sprite('book',260,155,path('M8 38Q80 16 130 51Q181 16 252 38L252 135Q181 117 130 148Q75 117 8 135Z',WHITE)+path('M130 51L130 148')+''.join(path(f'M{24 if i<3 else 148} {62+19*(i%3)}Q{74 if i<3 else 192} {49+19*(i%3)} {111 if i<3 else 235} {70+19*(i%3)}',stroke=GRAY,sw=2) for i in range(6)))
sprites['laptop']=sprite('laptop',310,210,rect(24,5,262,165,INK,INK,8)+rect(36,17,238,140,PALE,INK,3,2)+path('M24 170L286 170 304 199Q155 212 6 199Z',TAN)+path('M100 185L210 185',stroke=INK,sw=2)+rect(55,35,63,98,TEAL,TEAL,3,0)+''.join(path(f'M139 {46+i*23}L250 {46+i*23}',stroke=GRAY,sw=5) for i in range(4)))
sprites['contract']=sprite('contract',170,210,rect(12,9,146,190,WHITE,INK,4)+path('M32 40L136 40M32 69L136 69M32 93L111 93M32 117L136 117',stroke=GRAY,sw=3)+path('M32 151L95 151M32 174L121 174',stroke=GRAY,sw=3))
sprites['check']=sprite('check',150,150,circ(75,75,65,PALE,TEAL,4)+path('M38 73L64 98 112 45',stroke=TEAL,sw=12))
sprites['bubble']=sprite('bubble',300,140,path('M25 5H274Q295 5 295 27V97Q295 120 273 120H85L47 137 51 120H25Q5 120 5 97V27Q5 5 25 5Z',WHITE,INK,3))
# Generate an unchanging original paper texture; no flickering noise.
rng=random.Random(31); bg=Image.new('RGB',(W,H),PAPER); dr=ImageDraw.Draw(bg)
for _ in range(20000):
 x=rng.randrange(W);y=rng.randrange(H); dr.point((x,y),fill=rng.choice(['#f3eee3','#f9f5eb','#eee9dc']))
bg=bg.convert('RGBA')
# narration segments; exact audio durations set scene lengths.
segments=[('下班后，你还有两个小时。是继续学习，还是找人验证自己的能力？','同样的两个小时，你会怎么用？'),('你可以学一门课，做一个小项目，再检查质量。这样，你知道自己能不能做好。','学习、实践、检查质量'),('也可以找潜在客户，问他们需要什么、愿不愿意付钱。注意，这还不是成交。','了解需求、询问报价；尚未成交'),('前一种得到能力反馈，后一种得到经济反馈。这两类证据，可以帮助你决定下一步。','两种反馈，帮助决定下一次投入')]
# External voice candidate or explicit legacy reference. No silent fallback.
raw=[]; rate=None
voice_label='eSpeak zh temporary'
manifest=None
if voice_dir:
 voice_dir=Path(voice_dir).resolve()
 manifest=json.loads((voice_dir/'voice-manifest.json').read_text(encoding='utf-8'))
 if manifest.get('audition') or len(manifest['scenes'])!=len(segments): raise ValueError('Need a complete four-scene voice run')
 voice_label=f"{manifest['engine']} sid={manifest['sid']} candidate"
 for i,(text,_) in enumerate(segments):
  record=manifest['scenes'][i]; wav=voice_dir/f'voice-{i}.wav'
  if record['scene']!=i or record['text']!=text or record['sha256']!=hashlib.sha256(wav.read_bytes()).hexdigest(): raise ValueError(f'Voice manifest mismatch scene {i}')
for i,(s,_) in enumerate(segments):
 if voice_dir: wav=voice_dir/f'voice-{i}.wav'
 else:
  wav=P/f'voice-{i}.wav';subprocess.run(['espeak','-v','zh','-s','158','-p','43','-w',str(wav),s],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 with wave.open(str(wav),'rb') as f:
  if f.getnchannels()!=1 or f.getsampwidth()!=2 or f.getnframes()==0: raise ValueError('Expected non-empty mono PCM16 WAV')
  if rate is not None and f.getframerate()!=rate: raise ValueError('Mixed sample rates')
  rate=f.getframerate(); samples=f.readframes(f.getnframes()); raw.append(samples)
frames=[]; cursor=0; audio=b''
for data in raw:
 pre=int(rate*.35);post=int(rate*.7); n=pre+len(data)//2+post; nf=math.ceil(n/rate*FPS); length=round(nf*rate/FPS); audio+=b'\x00\x00'*pre+data+b'\x00\x00'*(length-pre-len(data)//2); frames.append(nf)
with wave.open(str(P/'narration-temp.wav'),'wb') as f:f.setparams((1,2,rate,0,'NONE','not compressed'));f.writeframes(audio)
# Render sprites once at needed sizes.
cache={}
def paste(im,key,x,y,w,alpha=1,flip=False,angle=0):
 if alpha<=0:return
 k=(key,w,flip);img=cache.get(k)
 if img is None:
  orig=sprites[key]; img=orig.resize((w,round(orig.height*w/orig.width)),Image.Resampling.LANCZOS)
  if flip:img=img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  cache[k]=img
 if angle:img=img.rotate(angle,Image.Resampling.BICUBIC,expand=True)
 if alpha<.999:img=img.copy();img.putalpha(img.getchannel('A').point(lambda x:round(x*alpha)))
 im.alpha_composite(img,(int(x),int(y)))
def overlay(im,a,fn):
 if a<=0:return
 layer=Image.new('RGBA',(W,H));fn(ImageDraw.Draw(layer))
 if a<.999:layer.putalpha(layer.getchannel('A').point(lambda x:int(x*a)))
 im.alpha_composite(layer)
def line(d,pts,c=INK,w=3):d.line(pts,fill=c,width=w,joint='curve')
def arrow(d,x1,y1,x2,y2,c=INK,w=4):
 line(d,[(x1,y1),(x2,y2)],c,w);a=math.atan2(y2-y1,x2-x1);d.polygon([(x2,y2),(x2-15*math.cos(a-.5),y2-15*math.sin(a-.5)),(x2-15*math.cos(a+.5),y2-15*math.sin(a+.5))],fill=c)
def clock(d,x,y,r,t):
 d.ellipse((x-r,y-r,x+r,y+r),fill=WHITE,outline=INK,width=3)
 for i in range(12):
  a=i*math.pi/6;line(d,[(x+math.sin(a)*(r-9),y-math.cos(a)*(r-9)),(x+math.sin(a)*(r-3),y-math.cos(a)*(r-3))],INK,2)
 a=-.5+t*math.pi*2;line(d,[(x,y),(x+math.sin(a)*(r-12),y-math.cos(a)*(r-12))],RUST,4);line(d,[(x,y),(x-11,y-13)],INK,4)
def frame(i,t,dur):
 u=t/dur;im=bg.copy();d=ImageDraw.Draw(im)
 txt(d,58,33,'人生研究所  /  NO.001',18,GRAY,True,'lm');txt(d,1220,33,'原创表现形式试验',18,GRAY,False,'rm');line(d,[(56,57),(1224,57)],'#c8cec1',1)
 if i==0:
  # Protagonist between two choices; street/window linework gives context, not an info card.
  txt(d,640,102,'下班后的两个小时',40,INK,True)
  d.rounded_rectangle((485,154,797,369),radius=2,fill='#e4e9dc',outline=INK,width=3)
  for x,y,w,h in [(493,237,65,132),(557,199,66,170),(622,248,88,121),(710,205,78,164)]:d.rectangle((x,y,x+w,y+h),fill='#a9b9ad',outline=GRAY,width=1)
  line(d,[(640,154),(640,369)],INK,4);line(d,[(485,260),(797,260)],INK,3)
  clock(d,842,184,40,u);paste(im,'think',515,200,250)
  d=ImageDraw.Draw(im);line(d,[(88,553),(1192,553)],INK,3)
  a=appear(u,.15,.2);b=appear(u,.5,.2)
  paste(im,'book',108+round((1-a)*-55),342,245,a);paste(im,'laptop',895+round((1-b)*55),325,250,b)
  overlay(im,a,lambda q:(txt(q,229,514,'继续学',31,TEAL,True),arrow(q,508,425,385,425,TEAL)))
  overlay(im,b,lambda q:(txt(q,1020,514,'验证需求',31,RUST,True),arrow(q,771,425,870,425,RUST)))
 elif i==1:
  txt(d,640,102,'路径一：检验自己的能力',40,INK,True)
  # Workbench, book and laptop connected to a quality check.
  line(d,[(60,493),(1220,493)],'#c8cec1',2)
  paste(im,'work',170,174,220);paste(im,'book',57,345,225)
  a=appear(u,.23,.15);b=appear(u,.57,.18)
  paste(im,'laptop',460,280,300,a)
  overlay(im,a,lambda q:(arrow(q,397,350,449,350,TEAL),txt(q,610,541,'完成项目',29,TEAL,True)))
  paste(im,'check',1000,294,140,b,angle=(1-b)*-12)
  overlay(im,b,lambda q:(arrow(q,778,350,972,350,TEAL),txt(q,1070,541,'检查质量',29,TEAL,True)))
  txt(ImageDraw.Draw(im),200,541,'学习、练习',29,TEAL,True)
 elif i==2:
  txt(d,640,102,'路径二：检验市场需求',40,INK,True)
  paste(im,'talk',146,230,260);paste(im,'customer',876,230,260,flip=True)
  a=appear(u,.09,.16);b=appear(u,.33,.17);c=appear(u,.7,.15)
  paste(im,'bubble',350,168,258,a);overlay(im,a,lambda q:txt(q,479,214,'你需要什么？',27,INK,True))
  paste(im,'bubble',654,275,258,b,flip=True);overlay(im,b,lambda q:txt(q,783,322,'可以谈谈报价',26,INK,True))
  paste(im,'contract',559,393,108,c);overlay(im,c,lambda q:(txt(q,640,548,'需求线索 ≠ 已经成交',30,RUST,True),line(q,[(493,566),(787,566)],RUST,2)))
 else:
  txt(d,640,102,'努力之后，要看见两种证据',40,INK,True)
  a=appear(u,.08,.17);b=appear(u,.31,.16);c=appear(u,.58,.17)
  paste(im,'check',186,193,145,a);paste(im,'contract',928,175,126,b)
  overlay(im,a,lambda q:(txt(q,260,380,'能力反馈',35,TEAL,True),txt(q,260,422,'能不能做好？',29,INK),line(q,[(260,453),(260,478),(640,478)],TEAL,5)))
  overlay(im,b,lambda q:(txt(q,990,380,'经济反馈',35,RUST,True),txt(q,990,422,'市场是否愿意付钱？',29,INK),line(q,[(990,453),(990,478),(640,478)],RUST,5)))
  overlay(im,c,lambda q:(arrow(q,640,478,640,511,INK,4),q.rounded_rectangle((445,516,835,570),radius=4,fill=INK),txt(q,640,542,'决定下一次投入',32,WHITE,True)))
 d=ImageDraw.Draw(im);line(d,[(56,595),(1224,595)],'#c8cec1',1);txt(d,640,632,segments[i][1],31,INK,True);txt(d,640,674,'假设情境 · 不保证经济回报 · 合成旁白候选' if voice_dir else '假设情境 · 不保证经济回报 · 临时合成旁白',17,GRAY)
 # brief fading entrance for edits, not a static slide transition
 fade=appear(t,0,.22)
 if fade<1:im=Image.blend(bg,im,fade)
 return im.convert('RGB')
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(P/'narration-temp.wav'),'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',str(P/'reference-study.mp4')]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i,n in enumerate(frames):
 for k in range(n):p.stdin.write(frame(i,k/FPS,n/FPS).tobytes())
 frame(i,n/FPS*.9,n/FPS).save(P/f'scene-{i+1}.jpg',quality=93)
p.stdin.close();assert p.wait()==0
(P/'timing.json').write_text(json.dumps({'fps':FPS,'width':W,'height':H,'scene_frames':frames,'duration':sum(frames)/FPS,'narration':segments,'voice':voice_label},ensure_ascii=False,indent=2))
