#!/usr/bin/env python3
"""No.001 temporary motion/voice proof. Requires Pillow, FFmpeg, eSpeak, Noto Sans CJK SC. Not production renderer."""
from pathlib import Path
import subprocess as sp, json, tempfile, math, hashlib
from PIL import Image, ImageDraw, ImageFont
W,H=1920,1080
BG='#111C2D'; PANEL='#203047'; WHITE='#F3EDE2'; TEAL='#51C5B4'; GOLD='#E6A35F'; GRAY='#A8B1BA'
OUT=Path(__file__).resolve().parent
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
BOLD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def run(*a): return sp.check_output(a,stderr=sp.STDOUT)
def font(s,b=False): return ImageFont.truetype(BOLD if b else FONT,s,index=2)
def text(d,x,y,s,sz=44,c=WHITE,b=False,anchor='lt'): d.text((x,y),s,font=font(sz,b),fill=c,anchor=anchor)
def rect(d,box,fill=PANEL,outline=None,r=24): d.rounded_rectangle(box,r,fill,outline,width=3)
def canvas(id,title,tag):
 im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
 text(d,120,65,'人生研究所   /   001   /   '+id,28,TEAL,True);text(d,1795,70,'技术样片 · 临时配音',28,GRAY,anchor='rt')
 text(d,120,142,title,72,WHITE,True);d.line((120,248,1800,248),fill=PANEL,width=3)
 text(d,120,836,tag,29,GRAY); return im,d
S={
'S01': [('假设情境：晚上十一点，两个人都还在工作。','同样的三个小时'),('一个完善软件，一个寻找客户。两种努力，验证的东西不同。','一边增加功能，一边接触市场'),('如果努力没有带来回报，你缺少的究竟是哪一环？','问题：下一次努力应该用在哪里？')],
'S08': [('二零二五年，一项研究分析了五千多名客服。','研究样本：5,172 名客服'),('人工智能辅助下，每小时解决的问题数平均增加百分之十五。','平均产出指数：100 → 115'),('但这不是工资增幅。收入如何变化，研究没有给出答案。','产出 ≠ 工资')],
'S09': [('经济回报，可以拆成五个环节。','五环节诊断框架'),('生产、机会、获取、留存、积累。每个环节都可能受限。','生产 → 机会 → 获取 → 留存 → 积累'),('先找证据最弱的一环，同时考虑家庭、制度和风险。','先查瓶颈，再决定下一步')]
}
def draw_scene(id,k,subtitle):
 if id=='S01':
  im,d=canvas(id,'同样努力，为什么回报不同？','假设情境 · 两条路径均不保证成功')
  for i,(x,c,title) in enumerate([(120,TEAL,'完善软件'),(985,GOLD,'寻找客户')]):
   rect(d,(x,285,x+815,765));text(d,x+40,322,title,52,c,True)
   # desk / monitor, deliberately illustrative rather than photorealistic
   rect(d,(x+45,420,x+450,630),BG,r=16);d.line((x+245,630,x+245,680),fill=GRAY,width=8);d.line((x+165,680,x+325,680),fill=GRAY,width=8)
   for j in range(3 if k==0 else 5):
    d.rounded_rectangle((x+70,450+30*j,x+170+(j%3)*78,465+30*j),7,fill=c if (i==0 or j<3) else GRAY)
   d.ellipse((x+530,440,x+700,610),outline=c,width=5);d.line((x+615,525,x+615,475),fill=WHITE,width=5);d.line((x+615,525,x+653,550),fill=WHITE,width=5)
   text(d,x+615,660,'3 小时',39,WHITE,True,'mm')
   if k>=1: text(d,x+40,711,'功能增加' if i==0 else '订单线索',36,c,True)
  if k==2: text(d,960,795,'努力的产出，未必就是经济回报',36,WHITE,True,'mm')
 elif id=='S08':
  im,d=canvas(id,'AI 提高了产出，不等于提高了工资','Brynjolfsson、Li、Raymond · QJE 2025 · DOI: 10.1093/qje/qjae044')
  text(d,145,286,'5,172 名客服人员',48,GOLD,True);text(d,145,352,'每小时解决的问题数（指数）',38,GRAY)
  y=720;d.line((290,y,1310,y),fill=GRAY,width=4)
  for i,(x,v,c,lab) in enumerate([(450,100,GRAY,'基线'),(940,115,TEAL,'AI 辅助后')]):
   if i==1 and k==0:continue
   h=v*2.45;rect(d,(x,y-h,x+210,y),c,r=8);text(d,x+105,y-h-18,str(v),70,c,True,'mb');text(d,x+105,755,lab,36,WHITE,anchor='mt')
  if k>=1:text(d,1550,450,'+15%',105,TEAL,True,'mm')
  if k==2:rect(d,(1390,540,1790,680),PANEL);text(d,1590,610,'不是工资增幅',42,GOLD,True,'mm')
 else:
  im,d=canvas(id,'经济回报链：找出缺少证据的一环','原创教学框架 · 不是经过独立验证的经济学定律')
  data=[('生产','能力 / 产出'),('机会','需求 / 接触'),('获取','合同 / 成交'),('留存','扣除成本'),('积累','长期净资源')]
  for i,(a,b) in enumerate(data):
   x=120+i*340; active=k>=1 or i==0
   rect(d,(x,355,x+300,600),PANEL,TEAL if active else GRAY);text(d,x+150,425,a,58,TEAL if active else GRAY,True,'mm');text(d,x+150,510,b,34,WHITE if active else GRAY,anchor='mm')
   if i<4: d.polygon([(x+309,470),(x+333,485),(x+309,500)],fill=GRAY)
  if k==2:rect(d,(120,660,1800,790),'#3e342e');text(d,960,725,'外部约束：家庭 · 地域 · 制度 · 冲击',48,GOLD,True,'mm')
 # each sentence split into readable lines
 rect(d,(120,906,1800,1035),'#0a1322',r=15)
 lines=[]; s=subtitle
 while len(s)>30: lines.append(s[:30]);s=s[30:]
 lines.append(s)
 for j,line in enumerate(lines):text(d,960,935+j*48,line,39,WHITE,anchor='mt')
 return im

def main():
 meta={}
 with tempfile.TemporaryDirectory() as tmp:
  tmp=Path(tmp)
  for id,beats in S.items():
   segments=[]
   for k,(speech,_) in enumerate(beats):
    pic=tmp/f'{id}-{k}.png'; wav=tmp/f'{id}-{k}.wav'; mp=tmp/f'{id}-{k}.mp4';draw_scene(id,k,speech).save(pic)
    run('espeak','-v','zh','-s','175','-w',str(wav),speech)
    duration=float(run('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(wav)).decode().strip())
    sec=max(3.5,duration+0.35)
    run('ffmpeg','-y','-hide_banner','-loglevel','error','-loop','1','-framerate','30','-i',str(pic),'-i',str(wav),'-vf','fade=t=in:st=0:d=0.16,format=yuv420p','-af','apad','-t',str(sec),'-c:v','libx264','-preset','ultrafast','-crf','20','-threads','2','-c:a','aac','-ar','48000','-b:a','96k',str(mp))
    segments.append(mp)
   concat=tmp/'concat.txt';concat.write_text('\n'.join("file '"+str(p)+"'" for p in segments))
   target=OUT/f'{id}-sample.mp4';run('ffmpeg','-y','-hide_banner','-loglevel','error','-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(target))
   info=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',str(target)))
   meta[id]={'duration':float(info['format']['duration']),'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'streams':[{k:s.get(k) for k in ['codec_name','codec_type','width','height','r_frame_rate','sample_rate']} for s in info['streams']]}
   print(id,meta[id],flush=True)
 (OUT/'sample-metadata.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
