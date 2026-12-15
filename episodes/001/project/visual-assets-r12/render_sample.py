"""R12 silent motion test, not a formal HyperFrames composition or finished episode.
Requires Pillow, CairoSVG, FFmpeg and Noto Sans CJK SC; no network access.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import cairosvg, subprocess, math, io, os
import export_layers  # derive separate prop images from the same source SVG
P=Path(__file__).resolve().parent
W,H=1920,1080
FPS=30
DURATION=12
BG='#111C2D'; PAPER='#F3EDE2'; TEAL='#51C5B4'; GOLD='#E6A35F'; GRAY='#A8B1BA'
font=os.environ.get('CJK_FONT','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
def f(n):return ImageFont.truetype(font,n,index=2)
fonts={n:f(n) for n in (28,36,42,50,62,76)}
art=Image.open(io.BytesIO(cairosvg.svg2png(url=str(P/'A02-study.svg')))).convert('RGB')
props={k:Image.open(P/'layers'/f'{k}.png').convert('RGBA') for k in ('notebook','laptop')}
def prop(im,k,x,y,w,h,alpha):
 if alpha<=0:return
 obj=props[k].copy();obj.thumbnail((w,h),Image.Resampling.LANCZOS)
 if alpha<1:obj.putalpha(obj.getchannel('A').point(lambda v:int(v*alpha)))
 im.alpha_composite(obj,(x+(w-obj.width)//2,y+(h-obj.height)//2))
def smooth(a,b,t):
 x=max(0,min(1,(t-a)/(b-a)));return x*x*(3-2*x)
def text(d,xy,s,n,color=PAPER,anchor='la'):d.text(xy,s,font=fonts[n],fill=color,anchor=anchor)
def overlay(base,alpha,fn):
 if alpha<=0:return
 lay=Image.new('RGBA',base.size);d=ImageDraw.Draw(lay);fn(d)
 if alpha<1:lay.putalpha(lay.getchannel('A').point(lambda v:int(v*alpha)))
 base.alpha_composite(lay)
def frame(t):
 im=Image.new('RGBA',(W,H),BG);d=ImageDraw.Draw(im)
 text(d,(136,65),'人生研究所  /  001  ·  视觉实验',28,GRAY)
 text(d,(136,132),'同一个周末，两种选择',62)
 # Transition from a wide scene to a compact panel, retaining the same illustration.
 q=smooth(7.0,8.2,t);aw=round(1152-272*q);ah=round(aw*9/16);ax=round(384-248*q);ay=round(245+38*q)
 im.paste(art.resize((aw,ah),Image.Resampling.BICUBIC),(ax,ay));d=ImageDraw.Draw(im)
 def box_on(x1,y1,x2,y2,col,a):
  def draw(dd):
   u=lambda x:round(ax+aw*x/1600);v=lambda y:round(ay+ah*y/900)
   dd.rounded_rectangle((u(x1),v(y1),u(x2),v(y2)),radius=14,outline=col,width=5)
  overlay(im,a,draw)
 b=smooth(1.3,2.0,t)*(1-smooth(7,8.2,t));c=smooth(3.8,4.5,t)*(1-smooth(7,8.2,t))
 box_on(415,703,875,855,TEAL,b);box_on(989,365,1527,738,GOLD,c)
 # The art is full width only during the initial visual question; text stays out of it.
 if q<1:
  overlay(im,b,lambda dd:(dd.rounded_rectangle((478,203,848,245),radius=8,fill=BG),text(dd,(663,223),'继续学习',36,TEAL,'mm')))
  overlay(im,c,lambda dd:(dd.rounded_rectangle((1080,203,1450,245),radius=8,fill=BG),text(dd,(1265,223),'了解岗位需求',36,GOLD,'mm')))
 # Final scene uses the same illustration at left and reveals the decision at right.
 a=smooth(8.1,8.7,t);b=smooth(8.8,9.4,t);c=smooth(10,10.8,t)
 def side(dd):
  text(dd,(1325,285),'继续学习',50,TEAL);text(dd,(1325,352),'还缺什么能力？',42)
  dd.line((1072,422,1780,422),fill='#45566A',width=2)
 overlay(im,a,side);prop(im,'notebook',1072,275,215,135,a)
 def side2(dd):
  text(dd,(1325,454),'了解岗位需求',50,GOLD);text(dd,(1325,522),'现有能力是否匹配？',42)
  dd.line((1072,592,1780,592),fill='#45566A',width=2)
 overlay(im,b,side2);prop(im,'laptop',1072,435,215,148,b)
 def result(dd):
  dd.rounded_rectangle((1072,630,1780,757),radius=12,fill='#243B46');text(dd,(1426,690),'先确认缺少哪种信息',42,PAPER,'mm')
 overlay(im,c,result)
 # Lower subtitle-safe region reserved; no artificial narration.
 d=ImageDraw.Draw(im);text(d,(136,1010),'虚构情境 · 无真实岗位或收入数据 · 无配音动效实验',28,GRAY)
 return im.convert('RGB')
if __name__=='__main__':
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(P/'A02-motion-test.mp4')]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(FPS*DURATION):proc.stdin.write(frame(i/FPS).tobytes())
 proc.stdin.close();assert proc.wait()==0
 for t in [0,3,6,11.8]:frame(t).save(P/f'frame-{t:g}.jpg',quality=90)
